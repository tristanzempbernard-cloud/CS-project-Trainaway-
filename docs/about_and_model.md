# TrainAway: about the project and the model

This document holds the background that used to be on the app's "About & model" page: the
problem, the data, the fair-price model with its honest metrics, and the contribution and
GenAI declaration. Numbers are from the model trained on 6 Dec 2026 (`ml/metrics.json`).
To retrain and print fresh numbers: `python -m ml.price_model`.

## Problem

People who stay in one of the ten biggest Swiss cities (Zürich, Geneva, Basel, Lausanne,
Bern, Winterthur, Lucerne, St. Gallen, Lugano, Biel/Bienne) for a few days or weeks (exchange students, interns,
business travellers, tourists) want to keep training. Gym prices are published in
different formats on dozens of websites. Short-stay options are often hidden, so people
either **overpay** (e.g. a 12-month contract for a 6-week stay) or choose a gym that
**lacks what they need** or is far away.

### The decisions TrainAway supports
1. *Which gym and which access option gives me what I need at the lowest total cost for my stay?*
   → cost optimiser + ranking (Find, Details, Compare pages)
2. *Is this gym's price fair for what it offers?* → our own fair-price regression model
   (value badge, real-vs-fair chart)

**How the cost is calculated:** every published option is priced for the stay and the
cheapest wins. A sign-up fee is added only to monthly-billed options (all published fees belong
to monthly billing). A user-submitted price is used only for gyms that publish none, and is
labelled "user-submitted".

Secondary users: a gym owner can use the fair-price view to see whether their price is
in line with comparable gyms.

## Data and APIs

- **Gyms:** 248 in ten cities. **With a published price:** 165, of which 163 publish a monthly or annual price (2 publish only a day pass).

| Source | What we use it for | How |
|---|---|---|
| **OpenStreetMap / Overpass API** | List of gyms (`leisure=fitness_centre`) with coordinates and opening hours; extra gyms on the map | Gym list pulled once and cleaned (yoga, pilates, physio, dojo removed); live query on the Find page, cached 7 days |
| **Chains' own studio lists** | Gyms missing in OSM (Activ Fitness, PureGym, update, EVO, NonStop, Fitnesspark, Let's Go) | Read from each chain's website; studios that are not open yet were left out |
| **Gym websites** (collected with AI assistance, sample spot-checked against source URLs) | Day-pass, 10-entry, monthly, contract and annual prices; facilities | Zürich, Bern, St. Gallen on 4 Dec 2026; the other 7 cities and a facility re-check of every chain studio on 6 Dec 2026. **Source URL saved for every price** (`data/gyms_prices.csv`) |
| **Nominatim (OSM geocoder)** | Coordinates for chain studios that are not in OSM | Looked up once from the street address |
| **transport.opendata.ch API** | Place search and real public-transport travel times | Live on demand, cached in SQLite; estimate from distance if unreachable |
| **SQLite database** (`trainaway.db`) | Tables `gyms`, `user_prices`, `api_cache`, `meta` | All SQL in `data/db.py` |

**Facilities have three states:** ✓ the gym says it has it · ✗ the gym's own facility list is
shown and it is *not* on it · ? the gym doesn't say. We never guess.

**Known gaps:** 85 gyms publish no price; Lugano (6 gyms) and Lucerne (12) are thin because few
gyms there publish prices online; Kieser only publishes a recommended price; chain gyms mostly
charge the same price everywhere, except Activ Fitness (3 price categories) and PureGym (price
per gym). Only gyms inside each city's own municipality are listed. Full collection notes:
`data/gyms_raw_NOTES.md` in the project files.

## Fair-price model

**Target (y):** a gym's real monthly price on a 12-month basis (annual price ÷ 12, or the
12-month contract rate, or, as a last resort, the flexible monthly price).
**Features (X):** distance to the main station, number of other gyms within 1 km, opening hours
per week, chain vs. independent, free weights, machines, group classes, sauna, 24/7, CrossFit,
premium/women-only, city. Each facility flag also gets a "known" flag, so unknown is not read as "no".
**Data:** 157 gyms with open gym access and a known price, from 32 brands (studios and
martial-arts schools excluded because they sell sessions). Prices range from 39 to 186 CHF/month
(mean 74).

### How we test it
- **Baseline:** predict the average price of the gym's city. A model is only useful if it beats this.
- **Ridge regression** and **Random Forest**, each in a scikit-learn pipeline so imputation and
  scaling are learned on the training folds only (no leakage).
- **Main test: GroupKFold by brand.** Chains charge the same price everywhere, so with a random
  split the model could just "remember" the chain price. Each brand is kept entirely in training
  or in test. A random 5-fold split is shown for comparison.

| Model | MAE unseen brands (CHF/month) | R² unseen brands | MAE random split | R² random split |
|---|---|---|---|---|
| Baseline (city average) | 21.0 | −0.22 | 19.4 | −0.12 |
| **Ridge regression** (used) | **20.3** | −0.18 | 14.6 | 0.24 |
| Random Forest | 21.6 | −0.32 | 11.1 | 0.42 |

### Honest reading
- **Used in the app:** Ridge regression (lowest error on unseen brands).
- On unseen brands it is off by about 20 CHF/month vs 21 for the baseline: only about **3 %**
  better. Pricing a new brand from its features alone is hard with 32 brands; the negative R²
  shows a few unusual brands dominate the errors (Indigo 154, Kieser 125, discountfit 39 CHF/month).
- **With 7 more cities (6 Dec 2026)** the model learns from 157 gyms instead of 71. The
  random-split error dropped (about 12 → 11 CHF), but on unseen brands the gap to the baseline
  shrank (it was 13 % on the 3-city data): most new gyms are studios of chains we already had.
  More independent gyms would help more than more chain studios.
- **Without the chain feature** the unseen-brand error rises (Ridge 20.5, Random Forest 20.9).
- **Coefficients, read with care:** "free weights" gets −31 CHF mainly because the most expensive
  chain, Kieser, is machine-only; "chain" −15 CHF; "24/7" −8 CHF. Most important Random Forest
  features: free weights (0.40), opening hours (0.12), chain (0.10), 24/7 (0.09), distance (0.08).
- **Design change we report:** a "number of facilities" count was dropped because it is the sum of
  the facility flags (on the 3-city data, unseen-brand error went from about 21 to 19 CHF).
- **Gyms we know too little about are not rated** (no price and no facility information).
- **Facility data is better, not complete:** every chain studio was re-checked on 6 Dec 2026;
  independents often list nothing, so some small gyms still look more basic than they are.
- The value badge is therefore a **hint**, not a verdict: it uses each gym's *out-of-fold*
  prediction, made without seeing that gym's brand.

## Contributions and use of AI
### Contribution matrix
See `docs/contributions_and_ai.md` for who did what. Code was written with help from an AI
assistant (see below).

| Task | Team | AI assistant (Claude) |
|---|---|---|
| Problem definition & proposal | ✅ lead | feedback on scope |
| Data collection (prices, facilities) | ✅ checked samples, owns dataset | browsed gym websites, OSM, chain studio lists and local.ch |
| Database & APIs (`data/`) | ✅ review, testing | draft code |
| Cost optimiser & ranking (`utils/`) | ✅ design decisions, testing | draft code |
| ML model (`ml/`) | ✅ choice of target, features, evaluation | draft code, explanations |
| Streamlit pages (`views/`, `app.py`), light theme | ✅ design direction, testing | draft code and CSS |
| Documentation & video | ✅ script, recording, voice-over | script draft |

### Use of generative AI (declaration)
- **Tool:** Claude (Anthropic).
- **Data collection:** the price dataset was collected **with AI assistance**: Claude
  browsed the gyms' websites, OpenStreetMap and local.ch and recorded prices *with the source
  URL for each row*. No price was estimated or invented.
- **Code:** all files were drafted with AI assistance; each file says so in its header.
- **What AI did not do:** decide the project, invent data or metrics. All metrics shown in
  the app are computed from the real data.
- **Reflection:** AI saved most time on boilerplate (Streamlit layout, Plotly charts) and on
  collecting prices. It needed close supervision on the ML evaluation: a random split would
  have looked much better than the honest grouped split.
