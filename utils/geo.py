"""Lightweight geography utilities: distances, travel-time estimate, opening hours.

These are pure functions (no Streamlit, no database), which makes them easy
to test in isolation; both the ML features and the pages use them.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai), 4-6 Dec 2026,
# from our project proposal and prompts.
# Sources:
# Haversine formula: https://en.wikipedia.org/wiki/Haversine_formula
# Opening-hours syntax: https://wiki.openstreetmap.org/wiki/Key:opening_hours

import math
import re

from utils.constants import (
    TRANSIT_KMH, TRANSIT_OVERHEAD_MIN, WALK_KMH, WALK_ONLY_BELOW_KM,
)

EARTH_RADIUS_KM = 6371.0


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Calculate the straight-line distance between two points in kilometres.

    The haversine formula is needed because the earth is round: plain
    Pythagoras on degrees would be off by roughly 30 % at Swiss latitudes,
    since one degree of longitude covers less ground than one of latitude.
    """
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)
    a = (math.sin(d_phi / 2) ** 2
         + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * math.asin(math.sqrt(a))


def estimate_travel_min(distance_km: float) -> float:
    """Estimate a rough door-to-door travel time in minutes from a straight-line distance.

    Acts as the fallback whenever we don't (or can't) ask transport.opendata.ch.
    Short distances are walked; longer ones use tram or bus at an average
    speed, plus a fixed allowance for getting to the stop and waiting.
    """
    if distance_km < WALK_ONLY_BELOW_KM:
        return distance_km / WALK_KMH * 60
    return TRANSIT_OVERHEAD_MIN + distance_km / TRANSIT_KMH * 60


# Opening hours to hours per week
DAYS = ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"]
_TIME_RANGE = re.compile(r"(\d{1,2}):(\d{2})\s*-\s*(\d{1,2}):(\d{2})")
_DAY_TOKEN = re.compile(r"\b(Mo|Tu|We|Th|Fr|Sa|Su)(?:\s*-\s*(Mo|Tu|We|Th|Fr|Sa|Su))?\b")


def _days_in_rule(rule: str) -> int:
    """Count how many days of the week a rule such as 'Mo-Fr' or 'Sa,Su' covers."""
    days: set[str] = set()
    for start, end in _DAY_TOKEN.findall(rule):
        i = DAYS.index(start)
        j = DAYS.index(end) if end else i
        # A range can wrap around the week, e.g. 'Fr-Mo'.
        k = i
        while True:
            days.add(DAYS[k])
            if k == j:
                break
            k = (k + 1) % 7
    # No day given at all (e.g. '06:00-23:00') means every day.
    return len(days) if days else 7


def weekly_open_hours(text: str | None) -> float | None:
    """Turn an OSM-style opening_hours string into the number of hours open per week.

    Recognises the patterns found in our dataset, e.g.
    'Mo-Fr 06:00-22:00; Sa,Su 08:00-20:00' or '24/7'. Returns None when the
    text cannot be parsed, so the ML pipeline can impute the value rather
    than trusting a wrong number.
    """
    if not isinstance(text, str) or not text.strip():
        return None
    if "24/7" in text:
        return 168.0
    total = 0.0
    found_any = False
    for rule in text.split(";"):
        ranges = _TIME_RANGE.findall(rule)
        if not ranges:
            continue
        found_any = True
        hours_per_day = 0.0
        for h1, m1, h2, m2 in ranges:
            start = int(h1) + int(m1) / 60
            end = int(h2) + int(m2) / 60
            if end <= start:          # e.g. 06:00-00:00 closes after midnight
                end += 24
            hours_per_day += end - start
        total += hours_per_day * _days_in_rule(rule)
    return round(min(total, 168.0), 1) if found_any else None
