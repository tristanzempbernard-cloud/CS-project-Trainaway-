"""TrainAway landing page: a personal intro, a city choice and a 10-second cost estimate.

Interactive parts on this page
    * picking a city pill or tapping the price chart changes the city of the trip
    * preset stay lengths (a weekend away, 2 weeks, ...) fill in the trip settings
    * an immediate answer: the cheapest option in the chosen city for your stay
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly selection events in Streamlit:
# https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart

from dataclasses import replace

import streamlit as st

from data.db import db_stats
from utils.charts import city_overview
from utils.constants import CITIES
from utils.scoring import rank_gyms
from utils.ui import (trip_widget, badge_html, card, card_html, chf, city_label, footer, get_gyms,
                      get_metrics, get_trip, page_header, section, set_city, setup_page, stat_tiles)

setup_page("Home", ":material/home:")
gyms = get_gyms()
metrics = get_metrics()
stats = db_stats()
trip = get_trip()

# Header card + a short personal note
page_header("Different city, same workout schedule. No need to pay extra for it.",
            "Share how long you're staying and how often you train. I'll work out which gym and "
            "which pass cost you the least, measure the distance to where you sleep, and check "
            "whether the price is actually fair.")

# Short note from the team
st.markdown(
    """
<div class="ta-note">
<b>The reason behind this tool.</b> Gym websites like to lock people into 12-month contracts
and hide the rates for short visits. When your stay lasts just a few weeks, that hidden number
is what actually matters. So we gathered every price straight from the gyms' own websites,
noting where each one came from, and built the calculator we would want to use ourselves.
</div>
""",
    unsafe_allow_html=True,
)

stat_tiles([
    (str(stats["gyms"]), "gyms in Switzerland's 10 largest cities"),
    (str(stats["priced_gyms"]), "with a monthly or yearly rate, gathered with AI help and spot-checked by hand"),
    (str(stats["user_prices"]), "prices submitted directly by users"),
])

# 1) Plan your stay: city, stay length, one button
section("Plan your stay")
with card("plan"):
    city_keys = list(CITIES)
    picked = st.pills("Where are you heading?", city_keys, default=trip.city,
                      format_func=city_label, key="home_city")
    if picked and picked != trip.city:
        set_city(trip, picked)

    presets = {"A weekend": (3, 2), "Two weeks": (14, 3), "A month": (30, 3),
               "A semester": (120, 3), "Custom": None}
    preset = st.segmented_control("How long are you staying?", list(presets), default=None,
                                  key="home_preset")
    # Set the preset value only at the moment the user clicks it. That way a
    # number typed in by hand is not replaced on the next rerun.
    if preset and presets[preset] and st.session_state.get("_home_last_preset") != preset:
        trip.stay_days, trip.sessions_per_week = presets[preset]
    st.session_state["_home_last_preset"] = preset
    c1, c2 = st.columns(2, gap="large")
    trip.sessions_per_week = int(trip.sessions_per_week)
    trip_widget(c1.number_input, "Days in town", trip, "stay_days", "home_days",
                min_value=1, max_value=180)
    trip_widget(c2.number_input, "Sessions per week", trip, "sessions_per_week", "home_sessions",
                min_value=1, max_value=7)
    if st.button("Find my gym", type="primary", icon=":material/search:", width="stretch"):
        st.session_state["searched"] = True
        st.switch_page("views/1_Find_a_Gym.py")

# 2) Quick result for the selected city
# Uses the same trip, but skips all filters (budget, travel time, facilities)
# to show just the lowest price.
quick = replace(trip, budget_chf=1e9, max_travel_min=999, facilities=[], include_estimates=False)
results = rank_gyms(gyms, quick)
section(f"The lowest-cost way to train in {city_label(trip.city)}")
with card("quick"):
    if results.empty:
        st.write("This city has no gyms listing their prices at the moment.")
    else:
        cheapest = results.sort_values("total_cost_chf").iloc[0]
        a, b = st.columns([3, 2], gap="large")
        a.markdown(
            f"For **{trip.stay_days} days** and **{trip.sessions} sessions**: "
            f"**{cheapest['name']}** with *{cheapest['best_option'].lower()}*, "
            f"**{chf(cheapest['total_cost_chf'])}** in total "
            f"(about {chf(cheapest['total_cost_chf'] / max(trip.sessions, 1), 2)} per session). "
            f"&nbsp;{badge_html(cheapest['value_label'])}",
            unsafe_allow_html=True)
        a.caption("Travel time, amenities and budget can be set on the next page.")
        median = results["total_cost_chf"].median()
        b.metric("At a typical gym here you would pay", chf(median),
                 delta=f"a saving of {chf(median - cheapest['total_cost_chf'])}", delta_color="off")

# 3) Best value right now: gyms clearly cheaper than the model expects
section(f"Underpriced gyms in {city_label(trip.city)}",
        "Actual monthly rate well below what our model considers a fair price for a comparable gym.")
good = gyms[(gyms["city"] == trip.city) & (gyms["value_label"] == "Good value")
            & gyms["monthly_price_chf"].notna()].sort_values("value_gap_pct").head(3)
if good.empty:
    st.caption("At the moment, no gym in this city charges noticeably less than its fair price.")
else:
    cols = st.columns(3, gap="medium")
    for col, row in zip(cols, good.itertuples()):
        with col, card(f"best_{row.gym_id}"):
            st.markdown(card_html(row.name, badge=badge_html(row.value_label), meta="12-month basis",
                                  kpis=[(chf(row.monthly_price_chf), "per month"),
                                        (chf(row.fair_price_chf), "fair price"),
                                        (f"{row.value_gap_pct:+.0f} %", "vs. fair price")]),
                        unsafe_allow_html=True)
            if st.button("Details", key=f"home_d_{row.gym_id}", icon=":material/arrow_forward:",
                         width="stretch"):
                st.session_state["selected_gym"] = row.gym_id
                st.switch_page("views/2_Gym_Details.py")

# 4) Compare cities (click a dot to switch city)
section("Monthly gym costs, broken down by city",
        "Click a city to switch to it.")
event = st.plotly_chart(city_overview(gyms, trip.city), on_select="rerun",
                        selection_mode="points", key="city_chart", width="stretch")
# A click on a dot selects that city (customdata[0] is the city key).
pts = (event or {}).get("selection", {}).get("points", []) if event else []
if pts:
    clicked = pts[0].get("customdata", [None])[0]
    if clicked in CITIES and clicked != trip.city:
        set_city(trip, clicked)
        st.rerun()

with st.expander("How TrainAway works"):
    st.markdown(
        f"""
- **Data:** {stats['gyms']} gyms from OpenStreetMap and the chains' own studio lists, with prices
  and facilities collected with AI assistance from each gym's website (source link saved for every
  gym, a sample spot-checked against the source URLs),
  stored in a SQLite database.
- **APIs:** live public-transport times from *transport.opendata.ch*; extra gyms from
  OpenStreetMap's *Overpass* API. If an API is down, TrainAway uses cached answers or estimates.
- **Cost optimiser:** for every gym it adds up day passes, 10-entry cards, monthly passes,
  contracts and annual passes for your stay and picks the cheapest.
- **Fair-price model:** a regression model trained on {metrics['n_rows'] if metrics else '–'} real gym
  prices predicts what a gym *like this one* usually costs. Much cheaper than predicted →
  **Good value**; much more expensive → **Pricey**. How accurate it is: see the project documentation.
"""
    )

footer()
