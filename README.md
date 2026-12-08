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

---

## Proposal and what changed since

The original proposal (4 Dec 2026) is in [`docs/proposal.md`](docs/proposal.md). What changed:
- **Scope:** 10 cities instead of 2–3 (248 gyms; 165 publish a price, 163 of them a monthly or annual price).
- **Model:** the proposal's "number of facilities" feature was replaced by the individual facility
  flags (it is their sum), and each flag now has three states (yes / no / unknown).
- **Evaluation:** grouped cross-validation by brand was added as the main test, because chains
  charge the same price everywhere.
- **Not built:** climbing as a facility (too few gyms publish it) and user ratings (only prices
  can be submitted).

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
docs/                   proposal, project and model background, video brief and script, contribution matrix
                        and GenAI declaration, screenshots
```

## Data sources

| Source | Used for | Notes |
|---|---|---|
| Gym websites and chain studio lists (collected with AI assistance, sample spot-checked against source URLs, 4 and 6 Dec 2026) | Prices (day pass, 10-entry, 1 month, 12-month contract, annual, sign-up fee), facilities | 165 of 248 gyms publish a price, 163 of them a monthly or annual price (2 publish only a day pass). Source URL per row. **Collected with AI assistance** (see below). Facilities: 1 = gym says yes, 0 = not in the gym's own list, blank = unknown. |
| [OpenStreetMap](https://www.openstreetmap.org) via [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) | Gym list (`leisure=fitness_centre`), coordinates, opening hours; extra gyms on the map | Free, no key. © OpenStreetMap contributors (ODbL). |
| [transport.opendata.ch](https://transport.opendata.ch/docs.html) | Place search, public-transport travel times | Free, no key. Tested live on 4 Dec 2026. |
| SQLite | Gyms, user-submitted prices, API cache | `data/db.py` |

**If an API is down** the app keeps working: answers are cached in SQLite, travel times fall back
to an estimate from distance, and the gym map simply shows no extra OSM gyms.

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
  martial-arts schools excluded because they sell sessions). Lugano (2 gyms in the training data) and Lucerne (6) are thin.
- **Facility data:** each flag is 1 (the gym says it has it), 0 (the gym's own facility list does not
  include it) or blank (unknown). The model treats unknown as 0; the app keeps the difference and
  shows ✓ / ✗ / ? accordingly.
- **Models:** city-average baseline, Ridge regression, Random Forest (scikit-learn pipelines).
- **Validation:** GroupKFold by brand (a chain is never in train and test at the same time, because
  chains charge the same price everywhere); random 5-fold KFold reported for comparison.

| Model | MAE unseen brands (CHF/month) | R² unseen brands | MAE random split | R² random split |
|---|---|---|---|---|
| Baseline (city average) | 21.0 | −0.22 | 19.4 | −0.12 |
| **Ridge regression** (used) | **20.3** | −0.18 | 14.6 | 0.24 |
| Random Forest | 21.6 | −0.32 | 11.1 | 0.42 |

**Honest reading:** on brands it has never seen, Ridge is only about 3 % better than the city-average
baseline. On a random split the models look much better (Random Forest 43 % better) because they
partly learn each chain's price from its other locations. On the first, 3-city dataset (71 gyms)
Ridge was 13 % better than the baseline; most gyms from the seven added cities are studios of
chains already in the data, so they add little new information about unseen brands and the honest gap shrank. The biggest remaining limitation is
facility data: for about 60 % of gyms sauna and pool are still unknown. The value badge uses each
gym's out-of-fold prediction, so a gym is never judged by a model that saw its own brand. All
numbers are computed from the real data; `docs/about_and_model.md` explains them; retrain with `python -m ml.price_model`.

## Interface

Light, calm theme (reworked on 8 Dec 2026): a menu bar with rounded menu items at the top, a white
header card on every page, small stat tiles, one dark blue accent colour and Inter as the only font.
A personal note on the home page, clickable city chart, stay-length presets, a "quick answer" card,
sortable results as cards in a 3-column grid with facility chips, and a cost-vs-stay-length curve on
each gym page. Map basemap: CARTO Positron. Background photo: "Modern gym with treadmills and large windows" by
Aalo Lens on [Unsplash](https://unsplash.com/photos/uYnHRrm63uo) (Unsplash License).

## Contributions and use of generative AI

Every source file (except the empty `__init__.py` package files) cites the AI assistance in a comment at the top, following the brief's rule that AI-generated
code must be cited in the source code.

See `docs/contributions_and_ai.md` for the contribution
matrix and the full GenAI declaration. In short:
- **Claude (Anthropic)** helped draft the code; every file header says so.
- **The price dataset was collected with AI assistance:** Claude browsed the gyms' websites,
  OpenStreetMap and local.ch and recorded each price with its source URL. No price was invented.

## Requirement checklist (course brief)

| # | Requirement | Where |
|---|---|---|
| 1 | Clear problem | Home page, `docs/about_and_model.md`, this README |
| 2 | API and/or database | `data/transport_api.py`, `data/osm_api.py`, `data/db.py` (SQLite, incl. user submissions) |
| 3 | Visualisations | Map coloured by value; cost-per-option bar chart; real vs fair scatter; feature importance; Ridge coefficients; model vs baseline chart; compare chart |
| 4 | User interaction | Find inputs (location, stay, sessions, facilities, budget, travel time), live travel button, compare, add-a-price form (used in the ranking at once), retrain button on the Add a price page |
| 5 | Own ML model | `ml/price_model.py`, metrics in `docs/about_and_model.md` |
| 6 | Commented code | File headers (purpose, AI note, sources), docstrings, "why" comments |
| 7 | Contributions | `docs/about_and_model.md`, `docs/contributions_and_ai.md` |
| 8 | 4-minute video | Script and shot list in `docs/video_script.md` |
