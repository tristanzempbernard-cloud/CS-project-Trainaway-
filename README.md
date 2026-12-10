# TrainAway

**Locate the best-value gym for a brief visit to one of Switzerland's ten biggest cities**
(Zürich, Geneva, Basel, Lausanne, Bern, Winterthur, Lucerne, St. Gallen, Lugano, Biel).
HSG "Fundamentals and Methods of Computer Science" group project, 2026.

Anyone spending several days or weeks in a Swiss city (exchange students, interns, business
travellers, tourists) usually wants to keep up their workout routine, yet gym rates are spread out
over many websites in varying formats. TrainAway addresses two main concerns:

1. **Which gym, and which way of paying for access, gives me what I need while keeping my total spend for the stay as low as possible?**
   (cost optimiser + ranking)
2. **Does this gym charge a reasonable amount for what it offers?** (our own machine-learning "fair price" model)

Gym operators can flip the fair-price perspective around: to check if their own rates match those
of similar gyms.

---

## Run it

Requires **Python 3.12 or newer** (tested with Python 3.13).

```bash
python -m venv .venv && source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

The SQLite database `trainaway.db` gets generated automatically during the first launch, using
`data/gyms_prices.csv`. The trained model (`ml/model.pkl`, `ml/metrics.json`) ships with the
project; should it be absent, the app trains it at startup. You can also retrain via the command line:

```bash
python -m ml.price_model      # prints cross-validated metrics
python -m pytest -q tests     # 12 tests: cost optimiser, fees, parsers, badge rule, facility states, user prices
```

**Deploy on Streamlit Community Cloud:** upload this directory to a GitHub repository, then head
over to share.streamlit.io and select *New app*, pointing it at your repository with `app.py` as the
main file. No secrets or API keys are required. Keep in mind that on Streamlit Cloud the SQLite file
gets wiped each time the app restarts, meaning any prices submitted by users won't persist (which
works fine for a demo).

## How the app is organised

Every piece of logic sits inside `data/`, `ml/` and `utils/`. Pages are just for display.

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
static/                 background photo (credit under Data sources)
docs/                   app screenshots
```

## Data sources

| Source | Used for | Notes |
|---|---|---|
| Gym websites (gathered with help from AI, a sample checked by hand against the source URLs, 4 and 6 Dec 2026) | Prices (day pass, 10-entry, 1 month, 12-month contract, annual, sign-up fee), amenities | 165 out of 248 gyms show a price. Of those, 163 list a monthly or annual rate (the other 2 only publish a day pass). Each row includes its source URL. For facilities: 1 means the gym confirms it, 0 means it is not on the gym's own list, blank means we do not know. |
| [OpenStreetMap](https://www.openstreetmap.org) via [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) | Gym list (`leisure=fitness_centre`), coordinates, opening hours; extra gyms on the map | The gym list was pulled once and cleaned (yoga studios, pilates spaces, physio clinics and dojos removed). A live query runs on the Find page with a 7-day cache. Free, no key needed. © OpenStreetMap contributors (ODbL). |
| Chains' own studio directories | Branches absent from OSM (Activ Fitness, PureGym, update, EVO, NonStop, Fitnesspark, Let's Go) | Studios that had not opened yet are left out. |
| Nominatim (OSM geocoder) | Coordinates for chain branches absent from OSM | Looked up once using the street address. |
| [transport.opendata.ch](https://transport.opendata.ch/docs.html) | Finding places, public-transport journey times | Free, no key needed. Tested live on 4 Dec 2026. |
| SQLite | Gym records, user-submitted prices, API cache | `data/db.py` |
| [Unsplash](https://unsplash.com/photos/uYnHRrm63uo) | Background photo (`static/background.jpg`) | "Modern gym with treadmills and large windows" by Aalo Lens, Unsplash License. |

**If an API goes down** the app stays functional: answers come from the SQLite cache, travel times
fall back to a distance-based estimate, and the gym map simply shows no additional OSM gyms.

**Known gaps:** 83 gyms publish no price at all; Lugano (6 gyms total) and Lucerne (12) are sparse
because few gyms in those cities list prices online; Kieser only shares a recommended price; chain
locations mostly charge the same rate everywhere, except Activ Fitness (3 price categories) and
PureGym (price set per gym). Only gyms inside each city's own municipality appear in the listing.

## How the cost for a stay is calculated

The app evaluates every published pricing option for each gym and selects the lowest-cost one. The
options are day passes multiplied by the number of sessions, 10-entry cards (or a combination of
those cards with day passes), 1-month passes multiplied by the months of the stay, a 12-month
contract where you cover all 12 payments even if you leave early, or an annual pass paid in full up
front. A published sign-up fee is only added to plans billed monthly. In our data, every sign-up
fee belongs to monthly billing (NonStop, PureGym, EVO, Let's Go). The CHF 70 charge from
Fitnesspark is only an admin fee for splitting the annual pass payment into monthly instalments, so
we leave it out. Prices entered via *Add a price* are only used for gyms without any published
price. These entries carry a "user-submitted" label and never override a price taken from the
gym's own website.

## The machine-learning model (fair price)

- **Target:** the actual monthly price on a 12-month basis (annual fee divided by 12, otherwise the
  12-month contract rate, otherwise the flexible monthly rate).
- **Features:** distance to the main station, number of other gyms within 1 km, opening hours per
  week, whether it is a chain, free weights, machines, classes, sauna, 24/7 access, CrossFit,
  premium/women-only, city.
- **Data:** 157 gyms with open gym access and a known price, from 32 brands across 10 cities
  (studios and martial-arts schools were left out since they charge per session rather than for
  open gym access). Monthly prices fall between 39 and 186 CHF (average 74). Lugano contributes
  just 2 gyms to the training data and Lucerne 6, so both samples are small.
- **Facility data:** each flag is marked 1 when the gym confirms it, 0 when the gym's own facility
  list does not include it, or left blank if unknown. The model reads blanks as 0, while the app
  keeps track of the difference and displays ✓ / ✗ / ? accordingly.
- **Models:** city-average baseline (any model needs to beat this benchmark), Ridge regression,
  Random Forest. The two ML models run in scikit-learn pipelines, so imputation and scaling are
  learned on the training folds only, which prevents data leakage.
- **Validation:** GroupKFold grouped by brand makes sure no chain appears in training and testing
  at the same time, since chains charge the same price at every location; random 5-fold KFold
  results are also included for comparison.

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
  Forest features: free weights (0.40), opening hours (0.12), chain (0.10), 24/7 (0.09), distance (0.08).
- **Limits:** for about 60 % of gyms sauna and pool are unknown; independents often list no
  facilities, so some small gyms look more basic than they are. Gyms we know too little about (no
  price and no facility information) are not rated.
- The value badge uses each gym's **out-of-fold** prediction, so a gym is never judged by a model
  that saw its own brand. It is a hint, not a verdict.

All numbers come from `ml/metrics.json`, computed by the code from the real data. Retrain and print
fresh numbers with `python -m ml.price_model`.

## Interface

The design uses a bright, understated look: a top navigation bar with rounded menu buttons, white
header cards on all pages, compact stat tiles, a single dark blue accent colour, and Inter as the
only typeface. There is a personal note on the home page, a clickable city chart, preset stay
lengths, a "quick answer" card, sortable results shown as cards in a 3-column grid with facility
chips, and on each gym page a curve of cost against stay length. Map basemap: CARTO Positron.
Background photo: "Modern gym with treadmills and large windows" by Aalo Lens on
[Unsplash](https://unsplash.com/photos/uYnHRrm63uo) (Unsplash License).

## Contribution matrix

| Area | Files | Team member(s) | Team work | Claude (AI assistant) |
|---|---|---|---|---|
| Problem, scope | `README.md` | Tristan, Dominik, Fabian, Adrian (all main) | Selected the concept and defined the scope together | Provided feedback and drafted the proposal |
| Data collection & database | `data/gyms_prices.csv`, `data/db.py` | Tristan (main); Dominik, Fabian, Adrian (supporting) | Specified which fields to gather, spot-checked rows against source URLs, checked the schema | Visited gym sites, OpenStreetMap and local.ch, logged prices alongside their source URLs; wrote draft database code |
| APIs | `data/transport_api.py`, `data/osm_api.py` | Tristan (main); Fabian (supporting) | Looked over the implementation and tested the fallback | Wrote draft code and ran live API checks |
| Cost optimiser & ranking | `utils/cost_optimizer.py`, `utils/scoring.py` | Tristan | Set the rules (a contract counts as a full year, ranking weights) | Wrote draft code |
| ML model | `ml/features.py`, `ml/price_model.py` | Tristan | Chose the target variable, feature set, grouped cross-validation and what gets reported | Wrote draft code and added explanations |
| Pages & charts | `app.py`, `views/`, `utils/charts.py`, `utils/ui.py` | Fabian | Designed layouts, tested functionality, wrote the wording | Drafted code and CSS |
| Tests | `tests/test_core.py` | Tristan, Dominik, Fabian, Adrian (all main) | Went through the test suite and ran it | Wrote draft tests |
| Review & documentation | `README.md`, code comments | Dominik | Reviewed the code and documentation for the submission | Drafted documentation |
| Presentation | – | Dominik | Prepares and presents the project and answers questions in the Q&A | – |
| Video | – (video uploaded separately) | Adrian | Edited the script, recorded footage, added the voice-over | Wrote a first draft of the script |

## Use of AI

- **Tool:** Claude (Anthropic), via claude.ai, December 2026.
- **Data:** Claude visited each gym's own website (plus OpenStreetMap and local.ch, both only for
  building the gym list). It logged prices, facilities and opening hours together with the source
  URL and collection date for each row. The rules: no guessed or invented values, promotional rates
  not used as the main price, and missing information left blank. We checked a sample of rows
  against their source URLs; the app shows where each price came from, and users can add prices
  that are missing.
- **Code and documentation:** Claude wrote the first drafts of both, then the team reviewed,
  tested and edited them. Every source file has a comment at the top saying so, apart from the
  empty `__init__.py` files.
- **Not used for:** picking the topic, or inventing data or results. The code computes all model
  metrics directly from the real data.
- **Reflection:** The biggest time savings came from collecting prices and routine scaffolding like
  Streamlit layout, Plotly charts and SQLite helpers. The model evaluation needed careful oversight
  though: a random split made the model look much better (Ridge MAE 14.6) than the split by brand,
  where Ridge scored 20.3 against 21.0 for the baseline.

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
| 8 | 4-minute video | Uploaded separately to Canvas |
