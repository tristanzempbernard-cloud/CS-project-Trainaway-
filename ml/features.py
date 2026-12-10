"""Converts the raw gym table into model-ready features and the price target.

Kept apart from the model file so that the database loader, the model and
the pages all build features in exactly the same way (a single definition
means no training/serving mismatch).
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.

import numpy as np
import pandas as pd

from utils.constants import CITIES, FACILITIES, MODEL_GYM_TYPES_PREFIX
from utils.geo import haversine_km, weekly_open_hours

# Columns the model sees, grouped by how the pipeline pre-processes them.
NUMERIC_FEATURES = [
    "dist_centre_km",    # central gyms pay higher rent
    "competitors_1km",   # more gyms nearby, more pressure on prices
    "weekly_hours",      # longer opening hours cost more staff/energy
]
BINARY_FEATURES = [
    "is_chain",          # chains are usually cheaper
    # One flag per facility rather than a "number of facilities" tally: the count
    # would just be the sum of these same flags (collinear), which makes the Ridge
    # coefficients unreadable. Pool is left out (only 7 gyms in the training data).
    "has_free_weights",
    "has_machines",
    "has_classes",
    "has_sauna",
    "is_24_7",
    "is_crossfit",       # coached boxes charge for coaching
    "is_premium_or_women",  # "gym (premium)" / women-only positioning
]
CATEGORICAL_FEATURES = ["city"]
ALL_FEATURES = NUMERIC_FEATURES + BINARY_FEATURES + CATEGORICAL_FEATURES
TARGET = "monthly_price_chf"


def monthly_price(row: pd.Series) -> tuple[float | None, str | None]:
    """Return the gym's monthly-equivalent price on a 12-month commitment.

    Gyms advertise prices in different ways, so we settle on ONE consistent
    definition for the target:
      1. annual price / 12            (most common, 126 gyms)
      2. monthly rate on a 12-month contract
      3. flexible 1-month price        (last resort, slightly too high)
    The second value says which rule applied, which keeps it transparent in the app.
    """
    if pd.notna(row.get("annual_chf")):
        return round(row["annual_chf"] / 12, 2), "annual / 12"
    if pd.notna(row.get("monthly_on_12m_contract_chf")):
        return float(row["monthly_on_12m_contract_chf"]), "12-month contract rate"
    if pd.notna(row.get("one_month_chf")):
        return float(row["one_month_chf"]), "flexible 1-month price"
    return None, None


def enrich(df: pd.DataFrame) -> pd.DataFrame:
    """Append every derived column (target plus features) to the raw gym table.

    Called once when the CSV is loaded into SQLite. Returns a new DataFrame.
    """
    df = df.copy()

    # --- Target ----------------------------------------------------------
    prices = df.apply(monthly_price, axis=1, result_type="expand")
    df["monthly_price_chf"] = pd.to_numeric(prices[0], errors="coerce")
    df["price_basis"] = prices[1]

    # --- Brand: chain name, or the gym itself for independents -----------
    # GroupKFold groups by this field, so one chain never ends up in train AND test.
    df["brand"] = df["chain"].fillna(df["name"])
    df["is_chain"] = (df["chain_or_independent"] == "chain").astype(int)

    # --- Facility flags: 1 = has it, 0 = gym's own list says no, blank = unknown.
    # Missing values are filled with zero (fillna(0)), so the model reads them as
    # "not known to have". The *_known column keeps the difference so the pages
    # can show ✓ / ✗ / ?.
    for col in FACILITIES:
        num = pd.to_numeric(df[col], errors="coerce")
        df[f"{col}_known"] = num.notna().astype(int)
        df[col] = num.fillna(0).astype(int)
    df["n_facilities"] = df[list(FACILITIES)].sum(axis=1)
    df["has_free_weights"] = df["free_weights"]
    df["has_machines"] = df["machines"]
    df["has_classes"] = df["classes"]
    df["has_sauna"] = df["sauna"]
    df["is_24_7"] = df["open_24_7"]

    gtype = df["gym_type"].fillna("").str.lower()
    df["is_crossfit"] = gtype.str.contains("crossfit").astype(int)
    df["is_premium_or_women"] = gtype.str.contains("premium|women").astype(int)
    df["in_model_scope"] = gtype.str.startswith(MODEL_GYM_TYPES_PREFIX).astype(int)

    # --- Opening hours per week (None if unknown, imputed later) -
    df["weekly_hours"] = df["opening_hours"].apply(weekly_open_hours)
    df.loc[df["is_24_7"] == 1, "weekly_hours"] = 168.0

    # --- Location features -----------------------------------------------
    def dist_centre(r):
        if pd.isna(r["lat"]) or r["city"] not in CITIES:
            return np.nan
        c_lat, c_lon = CITIES[r["city"]]["centre"]
        return round(haversine_km(r["lat"], r["lon"], c_lat, c_lon), 3)

    df["dist_centre_km"] = df.apply(dist_centre, axis=1)
    df["competitors_1km"] = competitors_within(df, radius_km=1.0)
    return df


def competitors_within(df: pd.DataFrame, radius_km: float = 1.0) -> pd.Series:
    """Count how many OTHER gyms in our dataset lie within `radius_km` of each gym.

    We use our own gym list instead of a live OSM query, so the numbers stay
    the same even when the Overpass API is down.
    """
    coords = df[["lat", "lon"]].to_numpy()
    counts = []
    for i, (lat, lon) in enumerate(coords):
        if np.isnan(lat):
            counts.append(np.nan)
            continue
        n = 0
        for j, (lat2, lon2) in enumerate(coords):
            if i != j and not np.isnan(lat2) and haversine_km(lat, lon, lat2, lon2) <= radius_km:
                n += 1
        counts.append(n)
    return pd.Series(counts, index=df.index, dtype="float")
