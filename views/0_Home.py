"""Home page of TrainAway: a personal intro, a city picker and a 10-second estimate.

Problem
    Travellers, exchange students and interns staying a few days or weeks in
    one of the ten biggest Swiss cities want to keep training. Prices are
    scattered across dozens of websites in different formats (day pass,
    10-entry card, monthly, annual), so people overpay or pick a gym that
    lacks what they need. TrainAway answers: "Which gym, and which access
    option, gives me what I need at the lowest total cost for my stay?" and
    "Is this gym's price fair for what it offers?"

Interactive parts on this page
    * city pills and a clickable price chart, both set the city for the trip
    * stay presets (weekend / 2 weeks / ...) that fill in the trip settings
    * an instant "cheapest option in this city for your stay" answer
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly selection events in Streamlit:
# https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card instead of
# the hero block, section titles without labels, white cards with a number row.

import html
from dataclasses import replace

import streamlit as st

from data.db import db_stats
from utils.charts import city_overview
from utils.constants import CITIES
from utils.scoring import rank_gyms
from utils.ui import (trip_widget, badge_html, card, chf, city_label, footer, get_gyms, get_metrics,
                      get_trip, kpi_row, page_header, section, set_city, setup_page, stat_tiles)

setup_page("Home", ":material/home:")
gyms = get_gyms()
metrics = get_metrics()
stats = db_stats()
trip = get_trip()

# Header card + a short personal note
page_header("New city, same routine. Without overpaying for it.",
            "Tell me how long you're in town and how often you want to train. I'll work out which "
            "gym, and which pass, costs you the least, how far it is from where you sleep, and "
            "whether the price is actually fair.")

# Short note from the team
st.markdown(
    """
<div class="ta-note">
<b>Why we built this.</b> Gym websites love 12-month contracts and tuck their short-stay
prices away. If you're only in town for a few weeks, that is exactly the number you need.
So we collected every price from the gyms' own websites, with its source, and built the
calculator we'd want to use ourselves.
</div>
""",
    unsafe_allow_html=True,
)

stat_tiles([
    (str(stats["gyms"]), "gyms in the 10 biggest Swiss cities"),
    (str(stats["priced_gyms"]), "with a monthly or annual price, collected with AI assistance and spot-checked"),
    (str(stats["user_prices"]), "prices added by users"),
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
    # Apply a preset only at the moment it is clicked, so typing a custom
    # number afterwards is not overwritten on the next rerun.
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

# 2) Instant answer for the chosen city
# Same trip, but without budget / travel / facility filters: the plain cheapest price.
quick = replace(trip, budget_chf=1e9, max_travel_min=999, facilities=[], include_estimates=False)
results = rank_gyms(gyms, quick)
section(f"The cheapest way to train in {city_label(trip.city)}")
with card("quick"):
    if results.empty:
        st.write("No gym with a published price in this city yet.")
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
        a.caption("Travel time, facilities and budget come on the next page.")
        median = results["total_cost_chf"].median()
        b.metric("A typical gym here would cost you", chf(median),
                 delta=f"you save {chf(median - cheapest['total_cost_chf'])}", delta_color="off")

# 3) Best value right now: gyms clearly cheaper than the model expects
section(f"Gyms in {city_label(trip.city)} cheaper than they should be",
        "Real monthly price clearly below the fair price our model predicts for a gym like it.")
good = gyms[(gyms["city"] == trip.city) & (gyms["value_label"] == "Good value")
            & gyms["monthly_price_chf"].notna()].sort_values("value_gap_pct").head(3)
if good.empty:
    st.caption("No gym in this city is clearly below its fair price right now.")
else:
    cols = st.columns(3, gap="large")
    for col, row in zip(cols, good.itertuples()):
        with col, card(f"best_{row.gym_id}"):
            st.markdown(f"<div class='ta-card-title'>{html.escape(row.name)}</div>"
                        f"<div style='margin-top:0.35rem'>{badge_html(row.value_label)}</div>"
                        + kpi_row([(chf(row.monthly_price_chf), "per month"),
                                   (chf(row.fair_price_chf), "fair price"),
                                   (f"{row.value_gap_pct:+.0f} %", "vs. fair price")]),
                        unsafe_allow_html=True)
            if st.button("Details", key=f"home_d_{row.gym_id}", icon=":material/arrow_forward:",
                         width="stretch"):
                st.session_state["selected_gym"] = row.gym_id
                st.switch_page("views/2_Gym_Details.py")

# 4) Compare cities (click a dot to switch city)
section("What a month of gym costs, city by city",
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
