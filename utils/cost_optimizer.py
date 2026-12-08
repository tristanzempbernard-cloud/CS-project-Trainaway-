"""Cost optimiser: the cheapest way to access a gym for a given stay.

This is a plain calculation, not machine learning. For each access option a
gym publishes (day pass, 10-entry card, 1-month pass, 12-month contract,
annual pass) we compute the TOTAL cost for the user's stay and pick the
cheapest. Pure functions, no Streamlit, so they are easy to test.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.

import math

import pandas as pd

# turns a CSV cell into a number
def _num(value) -> float | None:
    """Return value as float, or None for blanks/NaN (blank = not offered)."""
    if value is None or (isinstance(value, float) and math.isnan(value)) or pd.isna(value):
        return None
    return float(value)

# Example: 21 days at 3 sessions a week -> 3 * 21 / 7 = 9 sessions
def total_sessions(stay_days: int, sessions_per_week: float) -> int:
    """How many times the user will train during the stay (at least 1)."""
    return max(1, round(sessions_per_week * stay_days / 7))


def access_options(gym: dict, stay_days: int, sessions: int,
                   fair_monthly: float | None = None) -> list[dict]:
    """List every way to train at this gym during the stay, with total cost.

    Each option is a dict: option, total_chf, detail, is_estimate.
    The one-off sign-up fee is added to the monthly-billed memberships (1-month
    pass, 12-month contract). It is NOT added to an annual pass paid up front:
    in our data every published sign-up fee belongs to monthly billing
    (e.g. NonStop, PureGym), and day passes and 10-entry cards never have one.
    A price that came from a user submission is marked with is_user.
    If the gym publishes no price at all, and a model estimate exists, one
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
        # Either buy enough cards to cover everything, or cards + day passes
        # for the remainder - whichever is cheaper.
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
    """Return the cheapest access option for this stay, or None if no price."""
    options = access_options(gym, stay_days, sessions, fair_monthly)
    return options[0] if options else None
