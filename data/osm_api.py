"""A client for OpenStreetMap's Overpass API that fetches every gym around a location.

Our dataset (collected with AI assistance) lists 248 gyms.
OpenStreetMap knows more fitness centres. On the map we show those extra
gyms as grey dots, so the user sees the full picture ("there are also these
gyms, but we have no prices for them").

Overpass is free and needs no key, but public servers are sometimes busy.
We therefore try two servers, cache answers in SQLite for 7 days, and fall
back to an older cached answer (or nothing) if both fail.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Overpass QL: https://wiki.openstreetmap.org/wiki/Overpass_API/Overpass_QL
# Tag used:    https://wiki.openstreetmap.org/wiki/Tag:leisure%3Dfitness_centre
# Data (c) OpenStreetMap contributors, ODbL.

from datetime import timedelta

import requests

from data.db import cache_get, cache_put

OVERPASS_SERVERS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.private.coffee/api/interpreter",
]
HEADERS = {"User-Agent": "TrainAway student project (HSG FCS course)"}


def _query(ql: str) -> dict | None:
    """Send an Overpass QL query and use the first server that answers."""
    for url in OVERPASS_SERVERS:
        try:
            resp = requests.post(url, data={"data": ql}, headers=HEADERS, timeout=25)
            resp.raise_for_status()
            return resp.json()
        except (requests.RequestException, ValueError):
            continue
    return None


def gyms_around(lat: float, lon: float, radius_m: int = 3000) -> tuple[list[dict], str]:
    """Return OSM fitness centres within radius_m of a point.

    Returns (gyms, status) where status is "live", "cache" or "unavailable",
    so the page can tell the user where the data came from.
    Each gym is {"name", "lat", "lon", "osm_id"}.
    """
    key = f"osm:{round(lat, 3)},{round(lon, 3)},{radius_m}"
    cached = cache_get(key, max_age=timedelta(days=7))
    if cached is not None:
        return cached, "cache"

    # 'nwr' stands for nodes, ways and relations; 'out center' gives a single
    # point even for buildings that are drawn as areas.
    ql = (f'[out:json][timeout:25];nwr["leisure"="fitness_centre"]'
          f'(around:{radius_m},{lat},{lon});out center tags;')
    data = _query(ql)
    if data is None:
        stale = cache_get(key)
        return (stale, "cache") if stale is not None else ([], "unavailable")

    gyms = []
    for el in data.get("elements", []):
        el_lat = el.get("lat") or (el.get("center") or {}).get("lat")
        el_lon = el.get("lon") or (el.get("center") or {}).get("lon")
        if el_lat is None or el_lon is None:
            continue
        gyms.append({
            "name": (el.get("tags") or {}).get("name", "Unnamed gym"),
            "lat": el_lat, "lon": el_lon,
            "osm_id": f"{el['type'][0]}{el['id']}",   # same format as our CSV, e.g. n2211167499
        })
    cache_put(key, gyms)
    return gyms, "live"
