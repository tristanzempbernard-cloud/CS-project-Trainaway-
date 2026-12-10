"""A client for the Swiss public-transport API at transport.opendata.ch.

TrainAway uses it for two things:
  1. search_places("Zürich HB")  returns the coordinates of where the user stays
  2. travel_minutes(from, to)    returns the door-to-door public-transport time

The API is free and needs no key. Every answer gets cached in SQLite
(data/db.py, table api_cache). If the API is unreachable, the functions
return None and the caller falls back to an estimate (utils/geo.py), so the
app never crashes because of the network.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# API documentation: https://transport.opendata.ch/docs.html
# Tested live on 4 Dec 2026: /v1/locations?query=Bern%20Bahnhof and
# /v1/connections?from=47.3769,8.5417&to=47.413208,8.552111 (coordinates are
# accepted directly; "duration" looks like "00d00:21:00" and includes walking).

from datetime import timedelta

import requests

from data.db import cache_get, cache_put
from utils.constants import API_TIMEOUT_S

BASE_URL = "https://transport.opendata.ch/v1"
HEADERS = {"User-Agent": "TrainAway student project (HSG FCS course)"}


def _get_json(path: str, params: dict) -> dict | None:
    """Make a GET request to a JSON endpoint; return None on any network or HTTP error."""
    try:
        resp = requests.get(f"{BASE_URL}/{path}", params=params,
                            headers=HEADERS, timeout=API_TIMEOUT_S)
        resp.raise_for_status()
        return resp.json()
    except (requests.RequestException, ValueError):
        # ValueError covers a body that is not valid JSON.
        return None


def parse_duration(text: str | None) -> float | None:
    """Turn the API's '00d00:21:00' format into minutes (21.0)."""
    if not text:
        return None
    try:
        days, clock = text.split("d")
        h, m, s = (int(x) for x in clock.split(":"))
        return int(days) * 1440 + h * 60 + m + s / 60
    except ValueError:
        return None


def search_places(query: str) -> list[dict]:
    """Search for stations or addresses that match a text, e.g. 'Bern Wankdorf'.

    Returns a list of {"name", "lat", "lon"}, or an empty list if nothing
    matches or the API is down. Note: this API calls latitude "x" and
    longitude "y".
    """
    query = query.strip()
    if not query:
        return []
    key = f"places:{query.lower()}"
    data = cache_get(key, max_age=timedelta(days=30))
    if data is None:
        data = _get_json("locations", {"query": query})
        if data is not None:
            cache_put(key, data)
        else:
            data = cache_get(key) or {}   # stale cache is better than nothing
    places = []
    for st in data.get("stations", []):
        coord = st.get("coordinate") or {}
        if coord.get("x") and coord.get("y") and st.get("name"):
            places.append({"name": st["name"], "lat": coord["x"], "lon": coord["y"]})
    return places


def travel_minutes(from_lat: float, from_lon: float,
                   to_lat: float, to_lon: float) -> float | None:
    """The quickest public-transport time (walking included) in minutes, or None.

    We request the next 3 connections and keep the shortest, since the very
    next departure might be a slow one. Results stay cached for 7 days per
    rounded coordinate pair (rounding to ~100 m lets nearby starting points
    share the cache).
    """
    frm = f"{from_lat:.4f},{from_lon:.4f}"
    to = f"{to_lat:.4f},{to_lon:.4f}"
    key = f"conn:{round(from_lat, 3)},{round(from_lon, 3)}->{round(to_lat, 3)},{round(to_lon, 3)}"
    cached = cache_get(key, max_age=timedelta(days=7))
    if cached is not None:
        return cached.get("minutes")

    data = _get_json("connections", {
        "from": frm, "to": to, "limit": 3,
        "fields[]": ["connections/duration"],
    })
    if data is None:
        stale = cache_get(key)
        return stale.get("minutes") if stale else None

    minutes = [parse_duration(c.get("duration")) for c in data.get("connections", [])]
    minutes = [m for m in minutes if m is not None]
    best = min(minutes) if minutes else None
    cache_put(key, {"minutes": best})
    return best
