"""Cost optimiser: finds the lowest-cost way to access a gym for a given stay.

This is plain arithmetic rather than machine learning. We take every access
option a gym lists (day pass, 10-entry card, 1-month pass, 12-month contract,
annual pass), work out the TOTAL cost for the user's whole stay and pick the
cheapest. Pure functions with no Streamlit in them, so they are
straightforward to unit test.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.

import math

import pandas as pd

# turns a CSV cell into a number
def _num(value) -> float | None:
    """Return the value as a float, or None for blanks and NaN (blank means not offered)."""
    if value is None or (isinstance(value, float) and math.isnan(value)) or pd.isna(value):
        return None
    return float(value)

# Example: 21 days at 3 sessions a week -> 3 * 21 / 7 = 9 sessions
def total_sessions(stay_days: int, sessions_per_week: float) -> int:
    """The number of training sessions the user plans during the stay (at least 1)."""
    return max(1, round(sessions_per_week * stay_days / 7))


def access_options(gym: dict, stay_days: int, sessions: int,
                   fair_monthly: float | None = None) -> list[dict]:
    """Return every way to train at this gym during the stay, each with its total cost.

    Each entry is a dict with option, total_chf, detail and is_estimate.
    For memberships billed monthly (1-month pass, 12-month contract) we add
    the one-off sign-up fee. An annual pass paid up front does NOT get it: in
    our data every published sign-up fee belongs to monthly billing (e.g.
    NonStop, PureGym), and day passes and 10-entry cards never have one.
    Prices that came from a user submission carry the is_user flag.
    If the gym publishes no price at all but a model estimate exists, a single
    clearly marked estimate option is returned instead.
    """
    day = _num(gym.get("day_pass_chf"))
    ten = _num(gym.get("ten_entry_chf"))
    month = _num(gym.get("one_month_chf"))
    contract = _num(gym.get("monthly_on_12m_contract_chf"))
    annual = _num(gym.get("annual_chf"))
    signup = _num(gym.get("signup_fee_chf")) or 0.0
    months_needed = max(1, math.ceil(stay_days / 30))
    options: list[dict] = []

    if day is not None:
        options.append({"option": "Day passes", "total_chf": sessions * day,
                        "detail": f"{sessions} × {day:.0f} CHF", "is_estimate": False})

    if ten is not None:
        # Buy enough cards to cover every session, or combine cards with day
        # passes for the remaining sessions, whichever costs less.
        full_cards = math.ceil(sessions / 10)
        best = (full_cards * ten, f"{full_cards} card(s) × {ten:.0f} CHF")
        if day is not None:
            n, rest = divmod(sessions, 10)
            mixed = n * ten + rest * day
            if mixed < best[0]:
                best = (mixed, f"{n} card(s) + {rest} day pass(es)")
        options.append({"option": "10-entry cards", "total_chf": best[0],
                        "detail": best[1], "is_estimate": False})

    if month is not None:
        options.append({"option": "1-month passes",
                        "total_chf": months_needed * month + signup,
                        "detail": f"{months_needed} × {month:.0f} CHF"
                                  + (f" + {signup:.0f} sign-up" if signup else ""),
                        "is_estimate": False})

    if contract is not None:
        # A 12-month contract must be paid for all 12 months even if you leave.
        options.append({"option": "12-month contract",
                        "total_chf": 12 * contract + signup,
                        "detail": f"12 × {contract:.0f} CHF (you pay the full year)"
                                  + (f" + {signup:.0f} sign-up" if signup else ""),
                        "is_estimate": False})

    if annual is not None:
        options.append({"option": "Annual pass", "total_chf": annual,
                        "detail": f"{annual:.0f} CHF up front", "is_estimate": False})

    if not options and fair_monthly is not None and not pd.isna(fair_monthly):
        options.append({"option": "Estimated monthly (model)",
                        "total_chf": months_needed * fair_monthly,
                        "detail": f"{months_needed} × ~{fair_monthly:.0f} CHF (no published price)",
                        "is_estimate": True})

    from_user = bool(gym.get("price_from_user", False))
    for opt in options:
        opt["is_user"] = from_user and not opt["is_estimate"]
        if opt["is_user"]:
            opt["detail"] += ", user-submitted price"
        opt["total_chf"] = round(opt["total_chf"], 2)
        opt["per_session_chf"] = round(opt["total_chf"] / sessions, 2)
    return sorted(options, key=lambda o: o["total_chf"])


def cheapest_option(gym: dict, stay_days: int, sessions: int,
                    fair_monthly: float | None = None) -> dict | None:
    """Return the lowest-cost access option for the stay, or None when no price is available."""
    options = access_options(gym, stay_days, sessions, fair_monthly)
    return options[0] if options else None
