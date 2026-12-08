"""Compare page: 2-3 gyms side by side for the user's stay.

The user picks gyms here or with "+ Compare" on the Find page. We show the
cheapest total cost for the stay as a bar chart and a side-by-side table of
prices, fair price, facilities and travel time.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card,
# light theme.

import pandas as pd
import streamlit as st

from utils.charts import compare_cost_bar
from utils.constants import CITIES, FACILITIES
from utils.cost_optimizer import cheapest_option
from utils.geo import estimate_travel_min, haversine_km
from utils.ui import chf, facility_state, footer, get_gyms, get_trip, page_header, setup_page

setup_page("Compare", ":material/compare_arrows:")
gyms = get_gyms()
trip = get_trip()
st.session_state.setdefault("compare_ids", [])

page_header("Compare gyms side by side",
            f"For your trip: {trip.stay_days} days, {trip.sessions} sessions, "
            f"staying near {trip.place_name}.")

labels = {r.gym_id: f"{r.name} ({CITIES[r.city]['label']})" for r in gyms.itertuples()}
# The widget keeps its own state under a fixed key. A `default` that changes
# on every rerun would make Streamlit treat it as a new widget, which drops
# the user's next pick and closes the dropdown. Streamlit forgets widget state
# when the user leaves the page, so we refill it from compare_ids (which the
# Find page's "+ Compare" button also fills) whenever it is missing.
if "compare_pick" not in st.session_state:
    st.session_state["compare_pick"] = [g for g in st.session_state["compare_ids"]
                                        if g in labels][:3]
chosen = st.multiselect("Choose 2 or 3 gyms", list(labels), key="compare_pick",
                        format_func=labels.get, max_selections=3)
st.session_state["compare_ids"] = list(chosen)

if len(chosen) < 2:
    st.info("Pick at least two gyms (or use '+ Compare' on the Find page).")
    footer()
    st.stop()

rows = []
for gid in chosen:
    g = gyms[gyms["gym_id"] == gid].iloc[0].to_dict()
    best = cheapest_option(g, trip.stay_days, trip.sessions, g["fair_price_chf"])
    travel = (estimate_travel_min(haversine_km(trip.lat, trip.lon, g["lat"], g["lon"]))
              if pd.notna(g["lat"]) else None)
    rows.append({
        "name": g["name"],
        "total_cost_chf": best["total_chf"] if best else None,
        "best_option": (best["option"] + (" (estimate)" if best["is_estimate"] else "")) if best else "no price",
        "monthly_price_chf": g["monthly_price_chf"],
        "fair_price_chf": g["fair_price_chf"],
        "value_label": g["value_label"],
        "travel_min": travel,
        **{label: {"yes": "✓", "no": "✗", "unknown": "?"}[facility_state(g, col)]
           for col, label in FACILITIES.items()},
    })
table = pd.DataFrame(rows)

priced = table[table["total_cost_chf"].notna()]
if not priced.empty:
    st.plotly_chart(compare_cost_bar(priced), width="stretch")
    winner = priced.sort_values("total_cost_chf").iloc[0]
    st.success(f"Cheapest for your stay: **{winner['name']}**, {chf(winner['total_cost_chf'])} "
               f"via {winner['best_option']}.")

# Transposed table: one column per gym reads more naturally for 2-3 items.
display = table.set_index("name").rename(columns={
    "total_cost_chf": "Total for your stay (CHF)", "best_option": "Cheapest option",
    "monthly_price_chf": "Real price CHF/month", "fair_price_chf": "Fair price CHF/month",
    "value_label": "Value badge", "travel_min": "Travel time (min, estimate)"})
for col in ["Total for your stay (CHF)", "Real price CHF/month", "Fair price CHF/month",
            "Travel time (min, estimate)"]:
    display[col] = display[col].apply(lambda v: "–" if pd.isna(v) else f"{v:.0f}")
st.dataframe(display.T, width="stretch", height=36 * (len(display.columns) + 1) + 4)
st.caption("✓ = the gym says it offers this · ✗ = the gym's own facility list doesn't include it "
           "· ? = the gym doesn't say.")

footer()
