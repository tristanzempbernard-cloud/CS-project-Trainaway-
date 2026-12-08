"""Find page: the user describes their stay and gets a ranked list + map.

Layout (simplified on 6 Dec, inspired by last year's project): a short form
with the basics and one big "Find my gym" button; budget, travel time and
estimates sit under "More filters". Results use the full width, with
List | Map tabs, and light cards that open the details page.
All logic is in utils/scoring.py and utils/cost_optimizer.py; this page
only collects inputs and displays results.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card, form in a
# white card, result cards in a 3-column grid with a cost / travel / score row.

import html

import streamlit as st

from data.osm_api import gyms_around
from data.transport_api import search_places, travel_minutes
from utils.charts import gym_map
from utils.constants import CITIES, FACILITIES, LANDMARKS, LIVE_TRAVEL_TOP_N
from utils.scoring import rank_gyms
from utils.ui import (trip_widget, badge_html, card, chf, city_label, footer, get_gyms, get_trip,
                      kpi_row, page_header, section, set_city, setup_page)

setup_page("Find a gym", ":material/search:")
gyms = get_gyms()
trip = get_trip()
st.session_state.setdefault("live_minutes", {})
st.session_state.setdefault("compare_ids", [])

page_header("Where will you train?",
            "Tell me about your stay. I'll find the cheapest way to train near you.")

# 1) The basics (one short form) + "More filters"
with card("form"):
    col_a, col_b = st.columns(2, gap="large")
    with col_a:
        city_keys = list(CITIES)
        city = st.selectbox("City", city_keys, index=city_keys.index(trip.city),
                            format_func=city_label)
        set_city(trip, city)   # a new city resets the location to its main station

        mode = st.radio("Where are you staying?", ["Pick a place", "Search an address or stop"],
                        horizontal=True)
        if mode == "Pick a place":
            names = list(LANDMARKS[city])
            idx = names.index(trip.place_name) if trip.place_name in names else 0
            place = st.selectbox("Place", names, index=idx)
            trip.place_name = place
            trip.lat, trip.lon = LANDMARKS[city][place]
        else:
            query = st.text_input("Address, hotel area or stop",
                                  placeholder="e.g. Zürich Hardplatz or Bern Bärenplatz")
            if query:
                found = search_places(query)
                if found:
                    choice = st.selectbox("Matches (from transport.opendata.ch)",
                                          [p["name"] for p in found])
                    p = next(p for p in found if p["name"] == choice)
                    trip.place_name, trip.lat, trip.lon = p["name"], p["lat"], p["lon"]
                else:
                    st.warning("No match found, or the place search is unreachable right now. "
                               "Use 'Pick a place' instead.")

    with col_b:
        presets = {"Weekend": (3, 2), "2 weeks": (14, 3), "1 month": (30, 3), "Semester": (120, 3)}
        preset = st.segmented_control("Quick presets", list(presets), default=None, key="find_preset")
        if preset and st.session_state.get("_last_preset") != preset:
            trip.stay_days, trip.sessions_per_week = presets[preset]
        st.session_state["_last_preset"] = preset
        trip.sessions_per_week = int(trip.sessions_per_week)
        trip.budget_chf = int(min(trip.budget_chf, 3000))
        trip_widget(st.slider, "Length of stay (days)", trip, "stay_days", "find_days",
                    min_value=1, max_value=180)
        trip_widget(st.slider, "Training sessions per week", trip, "sessions_per_week",
                    "find_sessions", min_value=1, max_value=7)
        trip_widget(st.pills, "Must have", trip, "facilities", "find_facilities",
                    options=list(FACILITIES), selection_mode="multi",
                    format_func=lambda c: FACILITIES[c],
                    help="Only gyms known to offer this. Where a gym doesn't say, "
                         "we don't guess, so this can hide some good gyms.")
        trip.facilities = trip.facilities or []

    with st.expander("More filters: budget, travel time, estimates"):
        c1, c2 = st.columns(2, gap="large")
        trip_widget(c1.number_input, "Budget for the whole stay (CHF)", trip, "budget_chf",
                    "find_budget", min_value=10, max_value=3000, step=10)
        trip_widget(c2.slider, "Max. travel time (min)", trip, "max_travel_min", "find_travel",
                    min_value=5, max_value=60)
        trip_widget(st.checkbox, "Include gyms without published prices (model estimate)", trip,
                    "include_estimates", "find_estimates")

    st.caption(f"{trip.sessions} sessions in {trip.stay_days} days, from {trip.place_name}.")
    if st.button("Find my gym", type="primary", icon=":material/search:", width="stretch"):
        st.session_state["searched"] = True

# Results appear after the first click and then follow every change live.
if not st.session_state.get("searched"):
    footer()
    st.stop()

# 2) Ranking
live_key = (round(trip.lat, 4), round(trip.lon, 4))
live = st.session_state["live_minutes"].get(live_key, {})
results = rank_gyms(gyms, trip, live)

section(f"{len(results)} gyms match your stay" if not results.empty
        else "No gym matches yet")
if results.empty:
    st.warning("No gym matches all your filters. Try a higher budget, a longer travel time "
               "or fewer required facilities (under More filters).")
    footer()
    st.stop()

# Let the user decide what "best" means: re-sorts the same results.
s1, s2 = st.columns([3, 2], gap="large")
sort_by = s1.segmented_control(
    "Sort by", ["Best match", "Cheapest", "Closest", "Best value"], default="Best match",
    key="sort_by", help="Best match = 50 % cost, 30 % travel time, 20 % value for money.")
n_show = s2.select_slider("Show", options=[6, 12, 24], value=6, key="n_show",
                          format_func=lambda n: f"top {n}")
sort_cols = {"Cheapest": ("total_cost_chf", True), "Closest": ("travel_min", True),
             "Best value": ("value_gap_pct", True), "Best match": ("score", False)}
col, asc = sort_cols.get(sort_by or "Best match")
results = results.sort_values(col, ascending=asc, na_position="last").reset_index(drop=True)

tab_list, tab_map, tab_table = st.tabs(["List", "Map", "Table"])

with tab_list:
    # 3 cards per row; Streamlit stacks the columns on narrow screens.
    shown = results.head(n_show)
    for start in range(0, len(shown), 3):
        grid = st.columns(3, gap="medium")
        for col, (i, row) in zip(grid, shown.iloc[start:start + 3].iterrows()):
            with col, card(f"res_{row['gym_id']}"):
                est = (" · estimate" if row["cost_is_estimate"]
                       else " · user-submitted" if row.get("price_from_user") else "")
                st.markdown(
                    f"<div class='ta-card-title'><span class='ta-rank'>{i + 1}.</span>"
                    f"{html.escape(str(row['name']))}</div>"
                    f"<div style='margin:0.35rem 0'>{badge_html(row['value_label'])}</div>"
                    f"<div class='ta-card-sub'>{html.escape(str(row['best_option']))}{est}</div>"
                    + kpi_row([(chf(row["total_cost_chf"]), "for your stay"),
                               (f"{row['travel_min']:.0f} min", f"travel ({row['travel_source']})"),
                               (f"{row['score']:.0f}", "score / 100")]),
                    unsafe_allow_html=True)
                b1, b2 = st.columns(2)
                if b1.button("Details", key=f"d_{row['gym_id']}", icon=":material/arrow_forward:",
                             width="stretch"):
                    st.session_state["selected_gym"] = row["gym_id"]
                    st.switch_page("views/2_Gym_Details.py")
                in_cmp = row["gym_id"] in st.session_state["compare_ids"]
                if b2.button("In compare" if in_cmp else "Compare", key=f"c_{row['gym_id']}",
                             icon=":material/check:" if in_cmp else ":material/add:", width="stretch",
                             disabled=in_cmp or len(st.session_state["compare_ids"]) >= 3):
                    st.session_state["compare_ids"].append(row["gym_id"])
                    st.rerun()
    if st.session_state["compare_ids"]:
        st.page_link("views/3_Compare.py",
                     label=f"Compare {len(st.session_state['compare_ids'])} selected gym(s) →",
                     icon=":material/compare_arrows:")

    # Live travel times: one API call per gym, so only for the top results and
    # only when the user asks (keeps the page fast and the API load small).
    if st.button(f"Get live public-transport times for the top {LIVE_TRAVEL_TOP_N}",
                 icon=":material/train:"):
        with st.spinner("Asking transport.opendata.ch…"):
            new = dict(live)
            for row in results.head(LIVE_TRAVEL_TOP_N).itertuples():
                minutes = travel_minutes(trip.lat, trip.lon, row.lat, row.lon)
                if minutes is not None:
                    new[row.gym_id] = minutes
        if len(new) == len(live):
            st.warning("The timetable API did not answer. Showing estimated travel times instead.")
        else:
            st.session_state["live_minutes"][live_key] = new
            st.rerun()

with tab_map:
    show_osm = st.toggle("Also show other gyms from OpenStreetMap (no price data)")
    extra = []
    if show_osm:
        osm, status = gyms_around(trip.lat, trip.lon, radius_m=3000)
        known = set(gyms["osm_id"].dropna())
        extra = [g for g in osm if g["osm_id"] not in known]
        if status == "unavailable":
            st.caption("OpenStreetMap (Overpass API) is not reachable right now.")
        else:
            st.caption(f"{len(extra)} extra gyms from OpenStreetMap ({status}).")
    st.plotly_chart(gym_map(results, trip.city, trip.lat, trip.lon, extra), width="stretch")

with tab_table:
    st.dataframe(
        results[["name", "total_cost_chf", "best_option", "travel_min", "value_label",
                 "monthly_price_chf", "fair_price_chf", "score"]],
        hide_index=True, width="stretch",
        column_config={
            "name": "Gym", "total_cost_chf": st.column_config.NumberColumn("Total CHF", format="%.0f"),
            "best_option": "Cheapest option",
            "travel_min": st.column_config.NumberColumn("Travel min", format="%.0f"),
            "value_label": "Value", "score": "Score",
            "monthly_price_chf": st.column_config.NumberColumn("Real CHF/month", format="%.0f"),
            "fair_price_chf": st.column_config.NumberColumn("Fair CHF/month", format="%.0f"),
        })
    st.caption("Ranking score = 50 % cost, 30 % travel time, 20 % value for money "
               "(weights in utils/constants.py).")

footer()
