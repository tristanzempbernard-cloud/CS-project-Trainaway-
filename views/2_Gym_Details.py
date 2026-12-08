"""Gym details: every access option for the user's stay + real vs. fair price.

Opened from the Find page ("Details") or by choosing a gym in the box at
the top. Shows the cost of each access option for the current trip, the
model's fair price with the value badge, facilities, opening hours, the
source of the price, and prices submitted by other users.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card, section
# titles without labels, light theme.

import pandas as pd
import streamlit as st

from data.db import PRICE_TYPES, load_user_prices
from utils.charts import cost_options_bar, real_vs_fair_scatter, stay_length_curve
from utils.constants import CITIES, VALUE_THRESHOLD
from utils.cost_optimizer import access_options, total_sessions
from utils.geo import estimate_travel_min, haversine_km
from utils.ui import (trip_widget, badge_html, chf, facility_chips, footer, get_gyms, get_metrics,
                      get_trip, page_header, section, setup_page)

setup_page("Gym details", ":material/fitness_center:")
gyms = get_gyms()
trip = get_trip()

metrics = get_metrics()

st.page_link("views/1_Find_a_Gym.py", label="Back to your results", icon=":material/arrow_back:")
page_header("Look closer", "Every access option for your stay, the fair price and the sources.")

# Gym chooser: default = the gym clicked on the Find page.
labels = {r.gym_id: f"{r.name} ({CITIES[r.city]['label']})" for r in gyms.itertuples()}
ids = list(labels)
# Nothing clicked yet: start with the cheapest priced gym in the trip's city.
in_city = gyms[(gyms["city"] == trip.city) & gyms["monthly_price_chf"].notna()]
fallback = in_city.sort_values("monthly_price_chf")["gym_id"].iloc[0] if not in_city.empty else ids[0]
default = st.session_state.get("selected_gym", fallback)
gym_id = st.selectbox("Gym", ids, index=ids.index(default) if default in ids else 0,
                      format_func=labels.get)
st.session_state["selected_gym"] = gym_id
# Turn NaN into None so the checks below work.
gym = {k: (None if isinstance(v, float) and pd.isna(v) else v)
       for k, v in gyms[gyms["gym_id"] == gym_id].iloc[0].to_dict().items()}

st.markdown(f"## {gym['name']} &nbsp; {badge_html(gym['value_label'])}", unsafe_allow_html=True)
st.markdown(facility_chips(gym), unsafe_allow_html=True)
postcode = f"{int(gym['postcode'])}" if gym.get("postcode") is not None else None
address = ", ".join(x for x in [gym.get("address"), postcode] if x)
st.caption(f"{gym['gym_type'].capitalize()} · {'Chain: ' + gym['chain'] if gym['chain'] else 'Independent'}"
           f" · {CITIES[gym['city']]['label']}" + (f" · {address}" if address else ""))

# Access options for the current trip
section("What your stay would cost here")
# A local slider: play with the stay length without going back to Find.
# It writes to the shared trip, so the other pages follow.
trip_widget(st.slider, "Days in town", trip, "stay_days", "detail_days",
            min_value=1, max_value=180, help="Drag to see when another pass becomes cheaper.")
st.caption(f"{trip.stay_days} days at {trip.sessions_per_week:g} sessions a week = "
           f"{trip.sessions} sessions.")
options = access_options(gym, trip.stay_days, trip.sessions, gym["fair_price_chf"])
if options:
    # Answer first, then chart and table in full width (side by side the table
    # was cut off and the two blocks never had the same height).
    best = options[0]
    st.success(f"**Cheapest: {best['option']}**  \n{chf(best['total_chf'])} in total "
               f"({best['detail']}), i.e. {chf(best['per_session_chf'], 2)} per session.")
    st.plotly_chart(cost_options_bar(options), width="stretch")
    st.dataframe(pd.DataFrame(options)[["option", "total_chf", "per_session_chf", "detail"]],
                 hide_index=True, width="stretch",
                 column_config={"option": "Option",
                                "total_chf": st.column_config.NumberColumn("Total CHF", format="%.0f"),
                                "per_session_chf": st.column_config.NumberColumn("CHF/session", format="%.2f"),
                                "detail": "How"})
    # Cost of every option for every stay length from 1 to 180 days.
    curves: dict[str, list[tuple[int, float]]] = {}
    for days in range(1, 181):
        for o in access_options(gym, days, total_sessions(days, trip.sessions_per_week),
                                gym["fair_price_chf"]):
            curves.setdefault(o["option"], []).append((days, o["total_chf"]))
    st.plotly_chart(stay_length_curve(curves, trip.stay_days), width="stretch")
else:
    st.warning("No price information for this gym yet. Found one? Add it on the 'Add a price' page.")

# How fair is this price?  (the ML model, shown where it matters)
section("How fair is this price?",
        "A regression model predicts what a gym like this one usually costs per month, "
        "from its location, competition, opening hours, facilities and whether it is a chain.")
c1, c2, c3 = st.columns(3, gap="large")
c1.metric("Real price (CHF/month, 12-month basis)", chf(gym["monthly_price_chf"]),
          help=f"Calculated as: {gym['price_basis']}" if gym["price_basis"] else None)
c2.metric("Fair price predicted by our model", chf(gym["fair_price_chf"]))
if gym["value_gap_pct"] is not None:
    # delta_color="inverse": a negative gap (cheaper than fair) is shown in green.
    c3.metric("Value for money", gym["value_label"], delta_color="inverse",
              delta=f"{gym['value_gap_pct']:+.0f} % vs. fair price")

if gym["in_model_scope"] != 1:
    st.info("This is a studio / martial-arts school that sells sessions rather than open gym "
            "access, so our fair-price model does not cover it.")
elif pd.isna(gym["monthly_price_chf"]):
    st.info("This gym publishes no price. The fair price is the model's estimate of what a gym "
            "like this usually costs, so treat it as a rough guide only.")
if metrics:
    res = metrics["results"]
    model_mae = res[metrics["best_model"]]["grouped_cv"]["MAE"]
    base_mae = res["Baseline (city average)"]["grouped_cv"]["MAE"]
    st.caption(
        f"Honest accuracy: on gym brands it has never seen, the model is off by about "
        f"±{model_mae:.0f} CHF/month on average, only a little better than simply using the "
        f"city average (±{base_mae:.0f}). So the badge is a hint, not a verdict: Good value = more "
        f"than {VALUE_THRESHOLD:.0%} below the fair price, Pricey = more than {VALUE_THRESHOLD:.0%} "
        f"above. For gyms with a published price, the fair price comes from a model that did not "
        f"see the gym's brand.")
st.plotly_chart(real_vs_fair_scatter(gyms, gym_id), width="stretch")

# Facts
section("Where, when and sources")
f1, f2 = st.columns(2)
with f1:
    if gym.get("facility_source"):
        st.markdown(f"**Facilities checked:** {gym['facility_source']}")
    st.markdown(f"**Opening hours:** {gym['opening_hours'] or 'unknown'}")
    if gym["lat"] is not None and gym["city"] == trip.city:
        d = haversine_km(trip.lat, trip.lon, gym["lat"], gym["lon"])
        st.markdown(f"**From {trip.place_name}:** {d:.1f} km, about "
                    f"{estimate_travel_min(d):.0f} min (estimate)")
with f2:
    if gym["website"]:
        st.markdown(f"**Website:** [{gym['website']}]({gym['website']})")
    if gym["price_source_url"]:
        st.markdown(f"**Price source:** [{gym['price_source_url']}]({gym['price_source_url']}) "
                    f"(checked {gym['date_collected']})")
    if gym["price_notes"]:
        st.markdown(f"**Notes:** {gym['price_notes']}")
    if gym.get("price_from_user"):
        st.markdown("**Price used:** submitted by a user (this gym publishes no price). "
                    "See the submissions below.")

# Community prices + where this gym sits among all gyms
subs = load_user_prices(gym_id)
if not subs.empty:
    section("Prices reported by users")
    names = {v: k for k, v in PRICE_TYPES.items()}
    subs["price_type"] = subs["price_type"].map(names)
    st.dataframe(subs[["submitted_at", "price_type", "amount_chf", "source_url", "note"]],
                 hide_index=True, width="stretch")
st.page_link("views/4_Add_a_Price.py", label="Found a price for this gym? Add it →",
             icon=":material/add_circle:")

footer()
