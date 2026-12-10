"""Add-a-price page: users submit a gym price they spotted (writes to SQLite).

Since no API hands out gym prices, people can enter them here. Entries get
validated, stored in user_prices and displayed on the gym's page. They only
fill gaps where no published price exists; they never overwrite one.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# st.form: https://docs.streamlit.io/develop/api-reference/execution-flow/st.form

import streamlit as st

from data.db import (PRICE_LIMITS, PRICE_TYPES, add_user_price, community_monthly_prices, db_stats,
                     load_gyms, load_user_prices)
from ml.price_model import evaluate_and_train
from utils.charts import (feature_importance_bar, model_comparison_bar, price_distribution,
                          ridge_coefficients_bar)
from utils.constants import CITIES
from utils.ui import (city_label, footer, get_gyms, get_metrics, get_trip, page_header, refresh_data,
                      section, setup_page, stat_tiles)

setup_page("Add a price", ":material/add_circle:")
gyms = get_gyms()

page_header("Submit a gym price you spotted",
            "Found a price on a gym's website or at reception? Enter it here and help the next "
            "traveller. Gyms <b>without</b> a published price in our records gain the most from "
            "this.")

city_keys = list(CITIES)
city = st.selectbox("City", city_keys, index=city_keys.index(get_trip().city), format_func=city_label)
missing = int(gyms[(gyms["city"] == city) & gyms["monthly_price_chf"].isna()].shape[0])
st.caption(f"{missing} gyms in {city_label(city)} still lack any price. Once you add one for a "
           "gym, it immediately enters the ranking with the user-submitted tag.")
city_gyms = gyms[gyms["city"] == city].sort_values(["monthly_price_chf", "name"], na_position="first")
labels = {r.gym_id: r.name + ("" if r.monthly_price_chf == r.monthly_price_chf else "  · no price yet")
          for r in city_gyms.itertuples()}   # x == x is False only for NaN

# The form sends every field together, so the page doesn't rerun on each keystroke.
with st.form("add_price", clear_on_submit=True):
    gym_id = st.selectbox("Gym", list(labels), format_func=labels.get)
    ptype_label = st.selectbox("Type of price", list(PRICE_TYPES))
    amount = st.number_input("Price in CHF", min_value=0.0, step=1.0)
    source = st.text_input("Where did you spot it? (link, optional)")
    note = st.text_input("Note (optional)", placeholder="e.g. student price, promotion valid through March")
    submitted = st.form_submit_button("Save price", type="primary", width="stretch")

if submitted:
    ptype = PRICE_TYPES[ptype_label]
    try:
        add_user_price(gym_id, ptype, amount, source, note)
    except ValueError as err:          # show a friendly message
        st.error(str(err))
    else:
        refresh_data()
        st.toast("Saved. Thank you!", icon=":material/favorite:")
        st.success(f"Appreciated! Recorded {amount:.0f} CHF ({ptype_label}) for {labels[gym_id].split('  ·')[0]}. "
                   "If this gym had no published price, it now factors into the ranking. "
                   "Retrain the model below so it learns from it as well.")

with st.expander("Accepted ranges"):
    for label, col in PRICE_TYPES.items():
        lo, hi = PRICE_LIMITS[col]
        st.write(f"{label}: {lo}–{hi} CHF")

section("Latest submissions")
subs = load_user_prices()
if subs.empty:
    st.caption("No submissions yet.")
else:
    names = {v: k for k, v in PRICE_TYPES.items()}
    subs["price_type"] = subs["price_type"].map(names)
    st.dataframe(subs[["submitted_at", "name", "city", "price_type", "amount_chf", "note"]].head(20),
                 hide_index=True, width="stretch")


# What TrainAway currently knows, plus a retrain button (no data-fetch
# button: prices were gathered with AI assistance rather than pulled live)
section("What TrainAway currently knows",
        "Retrain the fair-price model once users have entered prices for gyms that publish none.")
stats = db_stats()
metrics = get_metrics()


def _mae(m: dict | None) -> tuple[float, float] | None:
    """(model MAE, baseline MAE) on unseen brands, from a metrics dict."""
    if not m:
        return None
    res = m["results"]
    return res[m["best_model"]]["grouped_cv"]["MAE"], res["Baseline (city average)"]["grouped_cv"]["MAE"]


mae = _mae(metrics)
stat_tiles([
    (str(stats["gyms"]), "gyms in the database"),
    (str(stats["priced_gyms"]), "with a monthly or annual price"),
    (str(stats["user_prices"]), "user-submitted prices"),
    ("trained" if metrics else "missing",
     f"model · ±{mae[0]:.0f} CHF vs ±{mae[1]:.0f} baseline" if mae else "model"),
])
if metrics:
    st.caption(f"Last trained {metrics['trained_at'].replace('T', ' ')} on {metrics['n_rows']} gyms "
               f"from {metrics['n_brands']} brands ({metrics['n_community_rows']} prices from users). "
               "Error = average miss on gym brands the model has never seen.")
if st.button("Retrain model", type="primary", icon=":material/model_training:", width="stretch"):
    with st.spinner("Cross-validating three models…"):
        new = evaluate_and_train(load_gyms(), community_monthly_prices())
    refresh_data()
    new_mae = _mae(new)
    st.success(f"Retrained on {new['n_rows']} gyms ({new['n_community_rows']} from users). "
               f"{new['best_model']}: ±{new_mae[0]:.1f} CHF/month on unseen brands, "
               f"vs ±{new_mae[1]:.1f} for the city-average baseline.")
# Model charts: how the fair-price model was evaluated and what it learned.
# The figures are built in utils/charts.py from ml/metrics.json.  
if metrics:
    section("How good is the fair-price model?",
            "Error of each model on unseen brands vs. a random split, and what drives the price.")
    st.plotly_chart(model_comparison_bar(metrics["results"]), width="stretch")
    t1, t2, t3 = st.tabs(["Ridge coefficients", "Feature importance", "Prices per city"])
    with t1:
        st.plotly_chart(ridge_coefficients_bar(metrics["ridge_coefficients"]), width="stretch")
    with t2:
        st.plotly_chart(feature_importance_bar(metrics["feature_importance"]), width="stretch")
    with t3:
        st.plotly_chart(price_distribution(gyms), width="stretch")

footer()
