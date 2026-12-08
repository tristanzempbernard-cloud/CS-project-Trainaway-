# TrainAway 🏋️

**Find the best-value gym for a short stay in one of Switzerland's ten largest cities**
(Zürich, Geneva, Basel, Lausanne, Bern, Winterthur, Lucerne, St. Gallen, Lugano, Biel).
HSG "Fundamentals and Methods of Computer Science" group project, 2026.

People staying in a Swiss city for a few days or weeks (exchange students, interns, business
travellers, tourists) want to keep training, but gym prices are scattered across dozens of websites
in different formats. TrainAway answers two questions:

1. **Which gym, and which access option, gives me what I need at the lowest total cost for my stay?**
   (cost optimiser + ranking)
2. **Is this gym's price fair for what it offers?** (our own machine-learning "fair price" model)

A gym owner can use the fair-price view the other way round: to see whether their price is in line
with comparable gyms.

---

## Run it

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The SQLite database `trainaway.db` is created automatically on first start from
`data/gyms_prices.csv`. The trained model (`ml/model.pkl`, `ml/metrics.json`) is included; if it is
missing, the app trains it on start. To retrain from the command line:

```bash
python -m ml.price_model      # prints cross-validated metrics
python -m pytest -q tests     # 12 tests: cost optimiser, fees, parsers, badge rule, facility states, user prices
```

**Deploy on Streamlit Community Cloud:** push this folder to a GitHub repository, then on
share.streamlit.io choose *New app*, the repository and `app.py` as the main file. No secrets or API
keys are needed. Note: on Streamlit Cloud the SQLite file is reset when the app restarts, so
user-submitted prices are not permanent there (fine for a demo).

## How the app is organised

Pages only display things; all logic lives in `data/`, `ml/` and `utils/`.

```
app.py                  top menu (Home · Find a gym · Compare · Add a price) – the entry point
views/
  0_Home.py             plan your stay, quick answer, best-value gyms, city comparison
  1_Find_a_Gym.py       short form + "Find my gym" → List | Map | Table, live travel times
  2_Gym_Details.py      (opens from a gym card) cost per option, "How fair is this price?", sources
  3_Compare.py          2–3 gyms side by side
  4_Add_a_Price.py      add a price (writes to SQLite) + "What TrainAway knows right now" with retrain
data/
  gyms_prices.csv       248 gyms in 10 cities, collected with AI assistance, sample spot-checked against source URLs (source URL + date per row)
  db.py                 ALL SQL: tables gyms, user_prices, api_cache, meta
  transport_api.py      transport.opendata.ch: place search + travel times (cached, fallback)
  osm_api.py            OpenStreetMap Overpass: other gyms nearby (cached, fallback)
ml/
  features.py           target (monthly price) + features, shared by DB, model and pages
  price_model.py        baseline vs Ridge vs Random Forest, GroupKFold CV, save, predict
  model.pkl, metrics.json
utils/
  constants.py          every setting in one place (cities, thresholds, weights)
  cost_optimizer.py     cheapest access option for a stay (pure functions)
  scoring.py            filters + ranking score
  geo.py                distances, travel-time estimate, opening-hours parser
  charts.py             all Plotly figures
  ui.py                 page setup, caching, small display helpers
tests/test_core.py      automated tests
static/                 background photo (licence in static/README.md)
docs/                   app screenshots; video_brief.md and video_script.md are team notes for the video
```

## Data sources

| Source | Used for | Notes |
|---|---|---|
| Gym websites (collected with AI assistance, sample spot-checked against source URLs, 4 and 6 Dec 2026) | Prices (day pass, 10-entry, 1 month, 12-month contract, annual, sign-up fee), facilities | 165 of 248 gyms publish a price, 163 of them a monthly or annual price (2 publish only a day pass). Source URL per row. Facilities: 1 = gym says yes, 0 = not in the gym's own list, blank = unknown. |
| [OpenStreetMap](https://www.openstreetmap.org) via [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) | Gym list (`leisure=fitness_centre`), coordinates, opening hours; extra gyms on the map | Gym list pulled once and cleaned (yoga, pilates, physio, dojo removed); live query on the Find page, cached 7 days. Free, no key. © OpenStreetMap contributors (ODbL). |
| Chains' own studio lists | Gyms missing in OSM (Activ Fitness, PureGym, update, EVO, NonStop, Fitnesspark, Let's Go) | Studios that were not open yet are left out. |
| Nominatim (OSM geocoder) | Coordinates for chain studios that are not in OSM | Looked up once from the street address. |
| [transport.opendata.ch](https://transport.opendata.ch/docs.html) | Place search, public-transport travel times | Free, no key. Tested live on 4 Dec 2026. |
| SQLite | Gyms, user-submitted prices, API cache | `data/db.py` |

**If an API is down** the app keeps working: answers are cached in SQLite, travel times fall back
to an estimate from distance, and the gym map simply shows no extra OSM gyms.

**Known gaps:** 83 gyms publish no price; Lugano (6 gyms in total) and Lucerne (12) are thin because
few gyms there publish prices online; Kieser only publishes a recommended price; chain gyms mostly
charge the same price everywhere, except Activ Fitness (3 price categories) and PureGym (price per
gym). Only gyms inside each city's own municipality are listed.

## How the cost for a stay is calculated

For each gym the app prices every option it publishes and picks the cheapest: day passes ×
sessions; 10-entry cards (or cards + day passes); 1-month passes × months of the stay; a 12-month
contract (you pay all 12 months even if you leave early); an annual pass paid up front. A
published sign-up fee is added to the monthly-billed options only: in our data every sign-up fee
belongs to monthly billing (NonStop, PureGym, EVO, Let's Go), and Fitnesspark's CHF 70 is an
admin fee only for paying the annual pass in monthly instalments, so it is not used. A price
submitted through *Add a price* is used only for a gym that publishes no price, is labelled
"user-submitted", and never replaces a price from the gym's website.

## The machine-learning model (fair price)

- **Target:** real monthly price on a 12-month basis (annual ÷ 12, else 12-month contract rate,
  else flexible monthly price).
- **Features:** distance to main station, other gyms within 1 km, opening hours per week, chain,
  free weights, machines, classes, sauna, 24/7, CrossFit, premium/women-only, city.
- **Data:** 157 gyms with open gym access and a known price, 32 brands, 10 cities (studios and
  martial-arts schools excluded because they sell sessions). Prices range from 39 to 186 CHF/month
  (mean 74). Lugano (2 gyms in the training data) and Lucerne (6) are thin.
- **Facility data:** each flag is 1 (the gym says it has it), 0 (the gym's own facility list does not
  include it) or blank (unknown). The model treats unknown as 0; the app keeps the difference and
  shows ✓ / ✗ / ? accordingly.
- **Models:** city-average baseline (a model is only useful if it beats it), Ridge regression,
  Random Forest. Both models run in scikit-learn pipelines, so imputation and scaling are learned on
  the training folds only (no leakage).
- **Validation:** GroupKFold by brand (a chain is never in train and test at the same time, because
  chains charge the same price everywhere); random 5-fold KFold reported for comparison.

| Model | MAE unseen brands (CHF/month) | R² unseen brands | MAE random split | R² random split |
|---|---|---|---|---|
| Baseline (city average) | 21.0 | −0.22 | 19.4 | −0.12 |
| **Ridge regression** (used) | **20.3** | −0.18 | 14.6 | 0.24 |
| Random Forest | 21.6 | −0.32 | 11.1 | 0.42 |

**How to read the results**
- **Used in the app:** Ridge regression (lowest error on unseen brands). On brands it has never seen
  it is off by about 20 CHF/month vs 21 for the baseline, only about **3 %** better. Pricing a new
  brand from its features alone is hard with 32 brands; the negative R² shows that a few unusual
  brands dominate the errors (Indigo 154, Kieser 125, discountfit 39 CHF/month).
- **Random split:** the models look much better (Random Forest 43 % better than the baseline)
  because they partly learn each chain's price from its other locations. That is why the split by
  brand is the main test.
- **Without the chain feature** the unseen-brand error rises (Ridge 20.5, Random Forest 20.9).
- **Coefficients, read with care:** "free weights" gets −31 CHF mainly because Kieser, an expensive
  machine-only chain, lists no free weights; "chain" −15 CHF; "24/7" −8 CHF. Most important Random
  Forest features: free weights (0.40), opening hours (0.12), chain (0.10), 24/7 (0.09),
  distance (0.08).
- **Limits:** for about 60 % of gyms sauna and pool are unknown; independents often list no
  facilities, so some small gyms look more basic than they are. Gyms we know too little about (no
  price and no facility information) are not rated.
- The value badge uses each gym's **out-of-fold** prediction, so a gym is never judged by a model
  that saw its own brand. It is a hint, not a verdict.

All numbers come from `ml/metrics.json`, computed by the code from the real data. Retrain and print
fresh numbers with `python -m ml.price_model`.

## Interface

Light, calm theme: a menu bar with rounded menu items at the top, a white
header card on every page, small stat tiles, one dark blue accent colour and Inter as the only font.
A personal note on the home page, clickable city chart, stay-length presets, a "quick answer" card,
sortable results as cards in a 3-column grid with facility chips, and a cost-vs-stay-length curve on
each gym page. Map basemap: CARTO Positron. Background photo: "Modern gym with treadmills and large windows" by
Aalo Lens on [Unsplash](https://unsplash.com/photos/uYnHRrm63uo) (Unsplash License).

## Contribution matrix

| Area | Files | Team member(s) | Team work | Claude (AI assistant) |
|---|---|---|---|---|
| Problem, scope | `README.md` | [Name] | Chose the idea and scope, final decisions | Feedback, proposal draft |
| Data collection | `data/gyms_prices.csv` | [Name] | Defined what to collect, spot-checked rows against source URLs | Browsed gym websites, OpenStreetMap and local.ch and recorded prices with source URLs |
| Database | `data/db.py` | [Name] | Reviewed schema, tested | Draft code |
| APIs | `data/transport_api.py`, `data/osm_api.py` | [Name] | Reviewed, tested fallback | Draft code, live API test |
| Cost optimiser & ranking | `utils/cost_optimizer.py`, `utils/scoring.py` | [Name] | Decided rules (contract = full year, ranking weights) | Draft code |
| ML model | `ml/features.py`, `ml/price_model.py` | [Name] | Decided target, features, grouped CV, reporting | Draft code, explanations |
| Pages & charts | `app.py`, `views/`, `utils/charts.py`, `utils/ui.py` | [Name] | Design, testing, wording | Draft code and CSS |
| Tests | `tests/test_core.py` | [Name] | Reviewed and ran | Draft tests |
| Video | `docs/video_script.md` | [Name] | Script edits, recording, voice-over | Script draft |

*(Fill in the names and adjust the wording so it matches what each person actually did.)*

## Use of AI

- **Tool:** Claude (Anthropic), via claude.ai, December 2026.
- **Data:** Claude browsed each gym's website (and OpenStreetMap and local.ch for the gym list) and
  recorded prices, facilities and opening hours with the source URL and date for every row. Rules:
  no estimated or invented values, promo prices not used as the main price, blanks for unknown
  values. A sample was spot-checked against the source URLs; the app shows every price's source,
  and users can add missing prices.
- **Code and documentation:** drafted with Claude, reviewed, tested and edited by the team. Each
  source file (except the empty `__init__.py` files) says so in a comment at the top.
- **Not used for:** choosing the project, inventing data or results. All model metrics are computed
  by the code from the real data.
- **Reflection:** AI saved most time on collecting prices and on boilerplate (Streamlit layout,
  Plotly charts, SQLite helpers). It needed close supervision on the model evaluation: a random
  split made the model look much better (MAE 14.6 for Ridge) than the split by brand (20.3 vs 21.0
  for the baseline).

## Requirement checklist (course brief)

| # | Requirement | Where |
|---|---|---|
| 1 | Clear problem | Home page, this README |
| 2 | API and/or database | `data/transport_api.py`, `data/osm_api.py`, `data/db.py` (SQLite, incl. user submissions) |
| 3 | Visualisations | Map coloured by value; cost-per-option bar chart; real vs fair scatter; feature importance; Ridge coefficients; model vs baseline chart; compare chart |
| 4 | User interaction | Find inputs (location, stay, sessions, facilities, budget, travel time), live travel button, compare, add-a-price form (used in the ranking at once), retrain button on the Add a price page |
| 5 | Own ML model | `ml/price_model.py`, metrics and reading in this README |
| 6 | Commented code | File headers (purpose, AI note, sources), docstrings, "why" comments |
| 7 | Contributions | Contribution matrix and use of AI in this README, shown in the video |
| 8 | 4-minute video | Uploaded separately; script and shot list in `docs/video_script.md` |
