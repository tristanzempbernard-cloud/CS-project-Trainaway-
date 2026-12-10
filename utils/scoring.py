"""Orders gyms for one traveller by applying filters, travel time, cost and value.

Takes the user's inputs (where they stay, how long, how often, which
facilities they need, budget) and produces a ranked table. The page just
shows what comes out.
"""

# Sources:
# Min-max normalisation: course unit FCS-BWL-08 (Data Science 1).
# Built with Claude (Anthropic) AI assistance during development 

from dataclasses import dataclass, field

import numpy as np
import pandas as pd

from utils.constants import RANK_WEIGHTS
from utils.cost_optimizer import cheapest_option, total_sessions
from utils.geo import estimate_travel_min, haversine_km


@dataclass
class Trip:
# Everything the user tells us about their stay (kept in session state).
    city: str = "Zurich"
    place_name: str = "Zürich HB (main station)"
    lat: float = 47.378176
    lon: float = 8.540212
    stay_days: int = 21
    sessions_per_week: float = 3.0
    facilities: list[str] = field(default_factory=list)
    budget_chf: float = 250.0
    max_travel_min: int = 30
    include_estimates: bool = True

    @property
    def sessions(self) -> int:
        return total_sessions(self.stay_days, self.sessions_per_week)


def _minmax_good_low(values: pd.Series) -> pd.Series:
# Scale to 0..1 where the LOWEST value gets 1 (cheap / close = good).
    lo, hi = values.min(), values.max()
    if pd.isna(lo) or hi == lo:
        return pd.Series(1.0, index=values.index)
    return 1 - (values - lo) / (hi - lo)


def rank_gyms(gyms: pd.DataFrame, trip: Trip,
              live_minutes: dict[str, float] | None = None) -> pd.DataFrame:
    """Return the gyms in the trip's city that pass all filters, best match first.

    Adds the fields distance_km, travel_min, travel_source, best_option,
    total_cost_chf, cost_is_estimate and score (0-100).
    live_minutes maps each gym_id to real public-transport minutes (if fetched).
    """
    df = gyms[(gyms["city"] == trip.city) & gyms["lat"].notna()].copy()

    # 1) Required facilities: the gym must be KNOWN to have each one.
    for col in trip.facilities:
        df = df[df[col] == 1]

    # 2) Travel time: live value if we have it, otherwise the estimate.
    df["distance_km"] = [haversine_km(trip.lat, trip.lon, a, b) for a, b in zip(df["lat"], df["lon"])]
    df["travel_min"] = df["distance_km"].apply(estimate_travel_min)
    df["travel_source"] = "estimate"
    if live_minutes:
        live = df["gym_id"].map(live_minutes)
        has_live = live.notna()
        df.loc[has_live, "travel_min"] = live[has_live]
        df.loc[has_live, "travel_source"] = "live (SBB timetable)"
    df = df[df["travel_min"] <= trip.max_travel_min]

    # 3) Cheapest access option for this stay.
    best = [cheapest_option(row, trip.stay_days, trip.sessions, row.get("fair_price_chf"))
            for row in df.to_dict("records")]
    df["best_option"] = [b["option"] if b else None for b in best]
    df["best_detail"] = [b["detail"] if b else None for b in best]
    df["total_cost_chf"] = [b["total_chf"] if b else np.nan for b in best]
    df["cost_is_estimate"] = [b["is_estimate"] if b else False for b in best]
    df = df[df["total_cost_chf"].notna()]
    if not trip.include_estimates:
        df = df[~df["cost_is_estimate"]]
    df = df[df["total_cost_chf"] <= trip.budget_chf]
    if df.empty:
        return df

    # 4) Score: weighted mix of cost, travel time and value for money.
    cost_score = _minmax_good_low(df["total_cost_chf"])
    travel_score = _minmax_good_low(df["travel_min"])
    # Value: 30 % below fair price = 1, 30 % above = 0, unknown = 0.5
    value_score = (0.5 - df["value_gap_pct"].clip(-30, 30) / 60).fillna(0.5)
    df["score"] = (100 * (RANK_WEIGHTS["cost"] * cost_score
                          + RANK_WEIGHTS["travel"] * travel_score
                          + RANK_WEIGHTS["value"] * value_score)).round(0)
    return df.sort_values(["score", "total_cost_chf"], ascending=[False, True]).reset_index(drop=True)
    # Highest score first; if two scores are equal, the cheaper gym wins
