# Bestandsaufnahme: Metadaten und erklärende Texte (Grundlage für Aufgabe 3)

> Review-Hilfsdatei. **Vor dem Merge in `main` wieder löschen.** Hier wird nichts gekürzt oder umformuliert, nur erfasst und markiert.

- **Erfasster Stand:** Branch `review-fabian`, Commit `448c2316491915a945c76c41b55b876f33b72073` (2026-12-08 17:28:38 UTC)
- **Parallel laufende Sessions** (Textkorrekturen, Layout, Vorgängerprojekt-Verweise) können Zeilennummern und Texte inzwischen verändert haben. Vor dem Kürzen die Stelle per Suche nach dem Originaltext wiederfinden, nicht nur über die Zeilennummer.

## Kurzanleitung zum Lesen

- Jede Textstelle hat: `Datei:Zeile(n)` · Kategorie · Wortzahl · Art, darunter die Markierung und den Originaltext wörtlich.
- **Kategorien:** 1 = Markdown-/Textdokument (pro Abschnitt), 2 = AI-note-/Kopfkommentar, 3 = Docstring, 4 = Kommentarblock (ab 2 Zeilen) oder Einzelkommentar ab ~15 Wörtern, 5 = sichtbarer UI-Text (ab 6 Wörtern einzeln gelistet), 6 = sonstige Metadaten (Config-Kommentare, requirements, Testdatei-Docstrings).
- **Markierungen:** "lang" = deutlich ausführlicher als nötig · "redundant mit X" = gleicher Inhalt anderswo · "veraltet/widersprüchlich?" = passt nicht zum Code oder zu anderen Texten · "AI-typisch" = Werbesprache, Floskeln, Emojis, Eyebrow-Labels · leer = unauffällig. Zusätzlich vereinzelt "abweichendes Format" bei AI-Kopfkommentaren.
- **AI-note-Header (Kat. 2)** sind gesondert gekennzeichnet: **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- **Wortzahl:** Anzahl Leerzeichen-getrennter Tokens mit mindestens einem Buchstaben oder einer Ziffer, inklusive `#`/`"""`-freier Inhalte; Platzhalter wie `{trip.stay_days}` zählen als ein Wort. Markdown-Tabellen und Code-Beispiele in Doku-Abschnitten sind mitgezählt.
- **Kurze technische Kommentare** (1 Zeile, unter ~15 Wörtern) und **kurze UI-Strings** (unter 6 Wörtern: Buttons, Feldlabels, Seitentitel) sind nur gezählt (Spalten "kurz" in der Dateitabelle), nicht einzeln gelistet.
- Die Gliederung pro Datei folgt den Gruppen Doku, App/Views, Utils, Data/ML, Tests, Config. Am Ende: größte Kürzungskandidaten und inhaltliche Widersprüche.

## Gesamtstatistik

### Pro Kategorie (einzeln gelistete Stellen)

| Kat. | Beschreibung | Stellen | Wörter |
|---|---|---:|---:|
| 1 | Markdown-/Textdokument | 39 | 6'563 |
| 2 | AI-note-/Kopfkommentar | 18 | 533 |
| 3 | Docstring | 97 | 3'039 |
| 4 | Kommentarblock / langer Kommentar | 40 | 1'123 |
| 5 | Sichtbarer UI-Text | 60 | 1'127 |
| 6 | Sonstige Metadaten | 7 | 130 |
| | **Summe** | **261** | **12'515** |
| | Nur gezählt: kurze Kommentare | 98 | 719 |
| | Nur gezählt: kurze UI-Strings (inkl. Seitentitel) | 58 | 161 |

### Pro Datei

| Gruppe | Datei | Stellen | Wörter | davon Kat. 1/2/3/4/5/6 (Wörter) | kurze Kommentare (Anz./Wörter) | kurze UI-Strings (Anz./Wörter) |
|---|---|---:|---:|---|---|---|
| Doku | `README.md` | 10 | 1473 | 1473/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/about_and_model.md` | 9 | 1281 | 1281/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/contributions_and_ai.md` | 2 | 530 | 530/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/proposal.md` | 8 | 1267 | 1267/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/video_brief.md` | 8 | 1284 | 1284/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/video_script.md` | 1 | 614 | 614/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `static/README.md` | 1 | 114 | 114/0/0/0/0/0 | 0/0 | 0/0 |
| App/Views | `app.py` | 3 | 175 | 0/11/149/15/0/0 | 1/11 | 5/10 |
| App/Views | `views/0_Home.py` | 16 | 594 | 0/45/138/42/369/0 | 6/54 | 9/27 |
| App/Views | `views/1_Find_a_Gym.py` | 19 | 325 | 0/40/72/29/184/0 | 6/54 | 14/38 |
| App/Views | `views/2_Gym_Details.py` | 19 | 405 | 0/29/63/50/263/0 | 9/84 | 12/41 |
| App/Views | `views/3_Compare.py` | 7 | 190 | 0/25/48/64/53/0 | 1/12 | 2/7 |
| App/Views | `views/4_Add_a_Price.py` | 16 | 350 | 0/38/58/51/203/0 | 2/11 | 13/32 |
| Utils | `utils/__init__.py` | 1 | 6 | 0/0/6/0/0/0 | 0/0 | 0/0 |
| Utils | `utils/charts.py` | 17 | 355 | 0/44/224/87/0/0 | 7/44 | 0/0 |
| Utils | `utils/constants.py` | 16 | 565 | 0/48/57/460/0/0 | 12/63 | 0/0 |
| Utils | `utils/cost_optimizer.py` | 7 | 233 | 0/14/202/17/0/0 | 3/34 | 0/0 |
| Utils | `utils/geo.py` | 6 | 206 | 0/24/182/0/0/0 | 4/30 | 0/0 |
| Utils | `utils/scoring.py` | 3 | 83 | 0/17/66/0/0/0 | 8/90 | 0/0 |
| Utils | `utils/ui.py` | 27 | 577 | 0/57/397/79/44/0 | 5/33 | 3/6 |
| Data/ML | `data/__init__.py` | 1 | 6 | 0/0/6/0/0/0 | 0/0 | 0/0 |
| Data/ML | `data/db.py` | 18 | 476 | 0/19/412/34/11/0 | 6/35 | 0/0 |
| Data/ML | `data/osm_api.py` | 5 | 185 | 0/26/143/16/0/0 | 1/7 | 0/0 |
| Data/ML | `data/transport_api.py` | 6 | 215 | 0/38/177/0/0/0 | 2/15 | 0/0 |
| Data/ML | `ml/__init__.py` | 1 | 7 | 0/0/7/0/0/0 | 0/0 | 0/0 |
| Data/ML | `ml/features.py` | 8 | 274 | 0/14/167/93/0/0 | 10/55 | 0/0 |
| Data/ML | `ml/price_model.py` | 18 | 581 | 0/30/465/86/0/0 | 9/50 | 0/0 |
| Tests | `tests/test_core.py` | 3 | 73 | 0/14/0/0/0/59 | 6/37 | 0/0 |
| Config | `.streamlit/config.toml` | 4 | 59 | 0/0/0/0/0/59 | 0/0 | 0/0 |
| Config | `requirements.txt` | 1 | 12 | 0/0/0/0/0/12 | 0/0 | 0/0 |

### Pro Gruppe

| Gruppe | Stellen | Wörter | Anteil |
|---|---:|---:|---:|
| Doku | 39 | 6'563 | 52% |
| App/Views | 80 | 2'039 | 16% |
| Utils | 77 | 2'025 | 16% |
| Data/ML | 57 | 1'744 | 14% |
| Tests | 3 | 73 | 1% |
| Config | 5 | 71 | 1% |

### Markierungen

| Markierung | Stellen | Wörter |
|---|---:|---:|
| lang | 23 | 4'341 |
| redundant mit … | 43 | 5'447 |
| veraltet/widersprüchlich? | 31 | 4'455 |
| AI-typisch | 13 | 1'311 |
| abweichendes Format (AI-Header) | 4 | 95 |
| unauffällig (leer) | 176 | 4'023 |

Hinweis: Eine Stelle kann mehrere Markierungen tragen.

### Nicht erfasst bzw. nicht vorhanden

- **Kein** `pyproject.toml`/`setup.py`/`setup.cfg`, **keine** Notebooks, **keine** `.rst`-Dateien.
- **Daten-Begleitdateien:** keine vorhanden. `data/gyms_raw_NOTES.md` wird an drei Stellen referenziert (`docs/about_and_model.md`, `ml/features.py`, `utils/constants.py`), liegt aber nicht im Repo.
- **`data/gyms_prices.csv`:** enthält Freitext-Spalten `price_notes` und `facility_source` (pro Gym, Rohdaten, nicht Doku). Nicht in die Statistik aufgenommen; Umfang siehe Abschnitt Data/ML.
- **`ml/metrics.json`:** einziger Text ist der Wert von `cv` ("GroupKFold(5) by brand; KFold(5) shown for comparison"), wird vom Code erzeugt.
- **`docs/review/layout/`, `docs/screenshots/`:** nur Bilder. `.gitignore`: keine Kommentare.
- SQL-Kommentare innerhalb des `executescript`-Strings in `data/db.py` (`-- CSV column name …`, `-- JSON text`) gelten als Code.
- Plotly-Diagrammtitel, Achsen- und Legendenbeschriftungen in `utils/charts.py` sind kurz (max. ~10 Wörter) und nicht gesondert gelistet.

## Textstellen pro Datei

### Gruppe: Doku

#### `README.md` (10 Stellen, 1473 Wörter)

**`README.md:1–15`** · Kat. 1 · 114 Wörter · Abschnitt: TrainAway 🏋️

- Markierung: AI-typisch (Emoji im Titel); redundant mit `docs/about_and_model.md` (Problem), `app.py`-Docstring, `views/0_Home.py`-Docstring, `docs/proposal.md` §1

````text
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
````

**`README.md:17–26`** · Kat. 1 · 101 Wörter · Abschnitt: Proposal and what changed since

- Markierung: –

````text
## Proposal and what changed since

The original proposal (4 Dec 2026) is in [`docs/proposal.md`](docs/proposal.md). What changed:
- **Scope:** 10 cities instead of 2–3 (248 gyms; 165 publish a price, 163 of them a monthly or annual price).
- **Model:** the proposal's "number of facilities" feature was replaced by the individual facility
  flags (it is their sum), and each flag now has three states (yes / no / unknown).
- **Evaluation:** grouped cross-validation by brand was added as the main test, because chains
  charge the same price everywhere.
- **Not built:** climbing as a facility (too few gyms publish it) and user ratings (only prices
  can be submitted).
````

**`README.md:28–48`** · Kat. 1 · 134 Wörter · Abschnitt: Run it

- Markierung: –

````text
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
````

**`README.md:50–80`** · Kat. 1 · 208 Wörter · Abschnitt: How the app is organised

- Markierung: veraltet/widersprüchlich? (`docs/` wird als "video script, contribution matrix and GenAI declaration" beschrieben, enthält aber auch proposal, about_and_model, video_brief, review/, screenshots; "Data & model" panel heißt in der App "What TrainAway knows right now")

````text
## How the app is organised

Pages only display things; all logic lives in `data/`, `ml/` and `utils/`.

```
app.py                  top menu (Home · Find a gym · Compare · Add a price) – the entry point
views/
  0_Home.py             plan your stay, quick answer, best-value gyms, city comparison
  1_Find_a_Gym.py       short form + "Find my gym" → List | Map | Table, live travel times
  2_Gym_Details.py      (opens from a gym card) cost per option, "How fair is this price?", sources
  3_Compare.py          2–3 gyms side by side
  4_Add_a_Price.py      add a price (writes to SQLite) + "Data & model" panel with retrain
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
docs/                   video script, contribution matrix and GenAI declaration
```
````

**`README.md:82–92`** · Kat. 1 · 159 Wörter · Abschnitt: Data sources

- Markierung: redundant mit `docs/about_and_model.md` (Data and APIs); "collected with AI assistance" steht in derselben Tabellenzelle zweimal

````text
## Data sources

| Source | Used for | Notes |
|---|---|---|
| Gym websites and chain studio lists (collected with AI assistance, sample spot-checked against source URLs, 4 and 6 Dec 2026) | Prices (day pass, 10-entry, 1 month, 12-month contract, annual, sign-up fee), facilities | 165 of 248 gyms publish a price, 163 of them a monthly or annual price (2 publish only a day pass). Source URL per row. **Collected with AI assistance** (see below). Facilities: 1 = gym says yes, 0 = not in the gym's own list, blank = unknown. |
| [OpenStreetMap](https://www.openstreetmap.org) via [Overpass API](https://wiki.openstreetmap.org/wiki/Overpass_API) | Gym list (`leisure=fitness_centre`), coordinates, opening hours; extra gyms on the map | Free, no key. © OpenStreetMap contributors (ODbL). |
| [transport.opendata.ch](https://transport.opendata.ch/docs.html) | Place search, public-transport travel times | Free, no key. Tested live on 4 Dec 2026. |
| SQLite | Gyms, user-submitted prices, API cache | `data/db.py` |

**If an API is down** the app keeps working: answers are cached in SQLite, travel times fall back
to an estimate from distance, and the gym map simply shows no extra OSM gyms.
````

**`README.md:94–103`** · Kat. 1 · 135 Wörter · Abschnitt: How the cost for a stay is calculated

- Markierung: redundant mit `utils/cost_optimizer.py` (Docstring `access_options`) und `docs/about_and_model.md` ("How the cost is calculated")

````text
## How the cost for a stay is calculated

For each gym the app prices every option it publishes and picks the cheapest: day passes ×
sessions; 10-entry cards (or cards + day passes); 1-month passes × months of the stay; a 12-month
contract (you pay all 12 months even if you leave early); an annual pass paid up front. A
published sign-up fee is added to the monthly-billed options only: in our data every sign-up fee
belongs to monthly billing (NonStop, PureGym, EVO, Let's Go), and Fitnesspark's CHF 70 is an
admin fee only for paying the annual pass in monthly instalments, so it is not used. A price
submitted through *Add a price* is used only for a gym that publishes no price, is labelled
"user-submitted", and never replaces a price from the gym's website.
````

**`README.md:105–133`** · Kat. 1 · 330 Wörter · Abschnitt: The machine-learning model (fair price)

- Markierung: lang; redundant mit `docs/about_and_model.md` (Fair-price model, How we test it, Honest reading; Tabelle identisch); veraltet/widersprüchlich? (Modell bekomme ein `*_known`-Flag: steht nicht in `ml/features.ALL_FEATURES`; Begründung "new regional brands" widerspricht about_and_model "most new gyms are studios of chains we already had"); AI-typisch ("Honest reading")

````text
## The machine-learning model (fair price)

- **Target:** real monthly price on a 12-month basis (annual ÷ 12, else 12-month contract rate,
  else flexible monthly price).
- **Features:** distance to main station, other gyms within 1 km, opening hours per week, chain,
  free weights, machines, classes, sauna, 24/7, CrossFit, premium/women-only, city.
- **Data:** 157 gyms with open gym access and a known price, 32 brands, 10 cities (studios and
  martial-arts schools excluded because they sell sessions). Lugano (2) and Lucerne (6) are thin.
- **Facility data:** each flag is 1 (the gym says it has it), 0 (the gym's own facility list does not
  include it) or blank (unknown). The model fills unknown with 0 and also gets a `*_known` flag, so
  "unknown" is not mistaken for "no". The app shows ✓ / ✗ / ? accordingly.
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
Ridge was 13 % better than the baseline; adding seven cities brought in new regional brands whose
prices the features cannot explain, so the honest gap shrank. The biggest remaining limitation is
facility data: for about 60 % of gyms sauna and pool are still unknown. The value badge uses each
gym's out-of-fold prediction, so a gym is never judged by a model that saw its own brand. All
numbers are computed from the real data; `docs/about_and_model.md` explains them; retrain with `python -m ml.price_model`.
````

**`README.md:135–142`** · Kat. 1 · 95 Wörter · Abschnitt: Interface

- Markierung: AI-typisch (Design-Beschreibung "Light, calm theme"); redundant mit `docs/contributions_and_ai.md` Punkt 4 und `static/README.md` (Foto-Credit doppelt)

````text
## Interface

Light, calm theme (reworked on 8 Dec 2026): a menu bar with rounded menu items at the top, a white
header card on every page, small stat tiles, one dark blue accent colour and Inter as the only font.
A personal note on the home page, clickable city chart, stay-length presets, a "quick answer" card,
sortable results as cards in a 3-column grid with facility chips, and a cost-vs-stay-length curve on
each gym page. Map basemap: CARTO Positron. Background photo: "Modern gym with treadmills and large windows" by
Aalo Lens on [Unsplash](https://unsplash.com/photos/uYnHRrm63uo) (Unsplash License).
````

**`README.md:144–153`** · Kat. 1 · 83 Wörter · Abschnitt: Contributions and use of generative AI

- Markierung: redundant mit `docs/contributions_and_ai.md` und `docs/about_and_model.md` (GenAI declaration); veraltet/widersprüchlich? ("Every source file has a short AI note": `app.py`, `data/db.py`, `utils/constants.py`, `utils/scoring.py` haben stattdessen "Built/Build with Claude" unter Sources, die `__init__.py` gar keinen)

````text
## Contributions and use of generative AI

Every source file has a short AI note at the top, following the brief's rule that AI-generated
code must be cited in the source code.

See `docs/contributions_and_ai.md` for the contribution
matrix and the full GenAI declaration. In short:
- **Claude (Anthropic)** helped draft the code; every file header says so.
- **The price dataset was collected with AI assistance:** Claude browsed the gyms' websites,
  OpenStreetMap and local.ch and recorded each price with its source URL. No price was invented.
````

**`README.md:155–166`** · Kat. 1 · 114 Wörter · Abschnitt: Requirement checklist (course brief)

- Markierung: veraltet/widersprüchlich? (Req. 6 "File headers (purpose, owner, AI note, sources)": kein Header nennt einen Owner; Req. 7 verweist auf zwei verschiedene Contribution-Matrizen)

````text
## Requirement checklist (course brief)

| # | Requirement | Where |
|---|---|---|
| 1 | Clear problem | Home page, `docs/about_and_model.md`, this README |
| 2 | API and/or database | `data/transport_api.py`, `data/osm_api.py`, `data/db.py` (SQLite, incl. user submissions) |
| 3 | Visualisations | Map coloured by value; cost-per-option bar chart; real vs fair scatter; feature importance; Ridge coefficients; model vs baseline chart; compare chart |
| 4 | User interaction | Find inputs (location, stay, sessions, facilities, budget, travel time), live travel button, compare, add-a-price form (used in the ranking at once), retrain button on the Add a price page |
| 5 | Own ML model | `ml/price_model.py`, metrics in `docs/about_and_model.md` |
| 6 | Commented code | File headers (purpose, owner, AI note, sources), docstrings, "why" comments |
| 7 | Contributions | `docs/about_and_model.md`, `docs/contributions_and_ai.md` |
| 8 | 4-minute video | Script and shot list in `docs/video_script.md` |
````

#### `docs/about_and_model.md` (9 Stellen, 1281 Wörter)

**`docs/about_and_model.md:1–6`** · Kat. 1 · 59 Wörter · Abschnitt: TrainAway: about the project and the model

- Markierung: –

````text
# TrainAway: about the project and the model

This document holds the background that used to be on the app's "About & model" page: the
problem, the data, the fair-price model with its honest metrics, and the contribution and
GenAI declaration. Numbers are from the model trained on 6 Dec 2026 (`ml/metrics.json`).
To retrain and print fresh numbers: `python -m ml.price_model`.
````

**`docs/about_and_model.md:8–15`** · Kat. 1 · 80 Wörter · Abschnitt: Problem

- Markierung: redundant mit README-Intro, `docs/proposal.md` §1, `app.py`- und `views/0_Home.py`-Docstring

````text
## Problem

People who stay in one of the ten biggest Swiss cities (Zürich, Geneva, Basel, Lausanne,
Bern, Winterthur, Lucerne, St. Gallen, Lugano, Biel/Bienne) for a few days or weeks (exchange students, interns,
business travellers, tourists) want to keep training. Gym prices are published in
different formats on dozens of websites. Short-stay options are often hidden, so people
either **overpay** (e.g. a 12-month contract for a 6-week stay) or choose a gym that
**lacks what they need** or is far away.
````

**`docs/about_and_model.md:17–29`** · Kat. 1 · 119 Wörter · Abschnitt: The decisions TrainAway supports

- Markierung: redundant mit README Z. 11–13 und README "How the cost for a stay is calculated"

````text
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
````

**`docs/about_and_model.md:31–51`** · Kat. 1 · 298 Wörter · Abschnitt: Data and APIs

- Markierung: lang; redundant mit README "Data sources"; veraltet/widersprüchlich? ("85 gyms publish no price": 248 − 165 = 83; verweist auf `data/gyms_raw_NOTES.md`, die nicht im Repo liegt; Nominatim fehlt in der README-Quellentabelle)

````text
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
````

**`docs/about_and_model.md:53–62`** · Kat. 1 · 109 Wörter · Abschnitt: Fair-price model

- Markierung: redundant mit README ML-Abschnitt; veraltet/widersprüchlich? ("Each facility flag also gets a known flag": Modell nutzt keine `*_known`-Features)

````text
## Fair-price model

**Target (y):** a gym's real monthly price on a 12-month basis (annual price ÷ 12, or the
12-month contract rate, or, as a last resort, the flexible monthly price).
**Features (X):** distance to the main station, number of other gyms within 1 km, opening hours
per week, chain vs. independent, free weights, machines, group classes, sauna, 24/7, CrossFit,
premium/women-only, city. Each facility flag also gets a "known" flag, so unknown is not read as "no".
**Data:** 157 gyms with open gym access and a known price, from 32 brands (studios and
martial-arts schools excluded because they sell sessions). Prices range from 39 to 186 CHF/month
(mean 74).
````

**`docs/about_and_model.md:64–76`** · Kat. 1 · 121 Wörter · Abschnitt: How we test it

- Markierung: redundant mit README Z. 116–124 (Tabelle identisch) und `ml/price_model.py`-Docstring (Evaluation)

````text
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
````

**`docs/about_and_model.md:78–97`** · Kat. 1 · 278 Wörter · Abschnitt: Honest reading

- Markierung: lang; widersprüchlich mit README Z. 128–130 (Begründung für kleineren Abstand zur Baseline); AI-typisch ("Honest reading")

````text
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
````

**`docs/about_and_model.md:99–112`** · Kat. 1 · 100 Wörter · Abschnitt: Contributions and use of AI

- Markierung: redundant mit `docs/contributions_and_ai.md` (zweite Matrix mit anderer Struktur); AI-typisch (✅-Emojis)

````text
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
````

**`docs/about_and_model.md:114–124`** · Kat. 1 · 117 Wörter · Abschnitt: Use of generative AI (declaration)

- Markierung: redundant mit `docs/contributions_and_ai.md` (GenAI declaration) und README "Contributions and use of generative AI"

````text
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
````

#### `docs/contributions_and_ai.md` (2 Stellen, 530 Wörter)

**`docs/contributions_and_ai.md:1–20`** · Kat. 1 · 178 Wörter · Abschnitt: Contribution matrix and GenAI declaration

- Markierung: veraltet/offen (Platzhalter "[Name]" noch nicht ausgefüllt); redundant mit `docs/about_and_model.md` (Contribution matrix)

````text
# Contribution matrix and GenAI declaration

## Contribution matrix

The matrix shows who did what, including the AI assistant. Replace [Name] with the team member(s)
responsible for each area.

| Area | Files | Team member(s) | Team work | Claude (AI assistant) |
|---|---|---|---|---|
| Problem, proposal, scope | `README.md`, `docs/proposal.md` | [Name] | Chose the idea and scope, final decisions | Feedback, proposal draft |
| Data collection | `data/gyms_prices.csv` | [Name] | Defined what to collect, spot-checked rows against source URLs | Browsed gym websites, OpenStreetMap and local.ch and recorded prices with source URLs |
| Database | `data/db.py` | [Name] | Reviewed schema, tested | Draft code |
| APIs | `data/transport_api.py`, `data/osm_api.py` | [Name] | Reviewed, tested fallback | Draft code, live API test |
| Cost optimiser & ranking | `utils/cost_optimizer.py`, `utils/scoring.py` | [Name] | Decided rules (contract = full year, ranking weights) | Draft code |
| ML model | `ml/features.py`, `ml/price_model.py` | [Name] | Decided target, features, grouped CV, honest reporting | Draft code, explanations |
| Pages & charts | `app.py`, `views/`, `utils/charts.py`, `utils/ui.py` | [Name] | Design, testing, wording | Draft code; layout rework on 2026-12-08 (light theme) |
| Tests | `tests/test_core.py` | [Name] | Reviewed and ran | Draft tests |
| Video | `docs/video_script.md` | [Name] | Script edits, recording, voice-over | Script draft |

*(Fill in the names and adjust the wording so it matches what each person actually did.)*
````

**`docs/contributions_and_ai.md:22–51`** · Kat. 1 · 352 Wörter · Abschnitt: GenAI declaration

- Markierung: lang (Punkt 4 Layout-Rework allein ~80 Wörter); redundant mit `docs/about_and_model.md` (Declaration) und README

````text
## GenAI declaration

**Tool used:** Claude (Anthropic), via claude.ai, in December 2026.

**What it was used for**
1. **Data collection.** Claude browsed each gym's website (and OpenStreetMap and local.ch for the gym
   list) and recorded prices, facilities and opening hours, saving the source URL and date for every
   row. Rules given: no estimated or invented values, promo prices not used as the main price,
   blanks for unknown values. A sample was spot-checked against the source URLs.
2. **Code.** Claude drafted the code of every file. Each file has a short AI note at the top.
3. **Documentation.** README, this file and the video script were drafted with Claude and edited by the team.
4. **Layout rework (8 Dec 2026).** After review, Claude reworked the look of the app: light theme,
   a menu bar with rounded menu items, a white header card on every page, stat tiles, result cards in a
   3-column grid, one dark blue accent colour, Inter as the only font, light charts and map, and an
   optional background photo (any picture placed in `static/`). Files:
   `.streamlit/config.toml`, `utils/ui.py`, `utils/charts.py`, `utils/constants.py` (colours only) and
   the layout code in `views/`. No change to data, calculations or the model. The AI notes of these
   files say so as well.

**What it was not used for:** choosing the project, inventing data, or inventing results. All model
metrics are computed by the code from the real data and shown live in the app.

**Reflection**
- *Where AI helped most:* collecting prices and facility lists for ~250 gyms in ten cities from scattered websites (4 and 6 Dec 2026), and boilerplate (Streamlit
  layout, Plotly charts, SQLite helpers).
- *Where it needed supervision:* the evaluation. A random train/test split made the model look much
  better (MAE 14.6 for Ridge, 11.1 for Random Forest) than the honest split by brand (Ridge MAE 20.3 vs baseline 21.0), because chains charge the same price
  everywhere. We report the honest number as the main result.
- *Risks we managed:* AI-collected data can contain mistakes, so every price keeps its source URL and
  the app shows it; users can add corrections through the "Add a price" form.
````

#### `docs/proposal.md` (8 Stellen, 1267 Wörter)

**`docs/proposal.md:1–5`** · Kat. 1 · 28 Wörter · Abschnitt: Main Proposal: TrainAway, a gym finder for travellers in Switzerland

- Markierung: veraltet (historisches Dokument vom 4 Dec, Abweichungen in README "what changed" erklärt)

````text
# Main Proposal: TrainAway, a gym finder for travellers in Switzerland

*Draft, 4 Dec 2026. Followed by a mapping to the 8 graded requirements and a proposed app structure.*

---
````

**`docs/proposal.md:7–10`** · Kat. 1 · 134 Wörter · Abschnitt: 1. What is the managerial / consumer problem being solved? Which decis

- Markierung: redundant mit README-Intro und `docs/about_and_model.md` (Problem)

````text
## 1. What is the managerial / consumer problem being solved? Which decision is supported by analytics?

- **Problem:** People staying in a Swiss city for a few days or weeks (students on exchange, interns, business travellers, tourists) want to keep training. Gym prices and access options vary a lot: day passes, 10-entry passes, 1-month memberships, or nothing at all for short stays. The information is scattered across dozens of websites, so people either overpay (buying a membership for 8 sessions) or pick a gym that lacks what they need, or is far from where they stay.
- **Decision supported:** *Which gym, and which access option, gives me the equipment I need for the lowest total cost for my stay?* As a second, analytics-based question: *Is this gym's price fair for what it offers, compared with similar gyms?*
````

**`docs/proposal.md:12–21`** · Kat. 1 · 196 Wörter · Abschnitt: 2. What is the data used for this project?

- Markierung: veraltet (2–3 Städte, ~100–150 Gyms, Ratings; historisch)

````text
## 2. What is the data used for this project?

- **Data sources:**
  - **OpenStreetMap via the Overpass API** (free, no key). Gives every gym tagged `leisure=fitness_centre` in Switzerland, with name, brand/chain, coordinates and often opening hours and website.
  - **transport.opendata.ch** (free, no key). Gives public-transport travel time from where the user stays to each gym.
  - **Our own hand-collected dataset** (CSV, loaded into SQLite). Prices and facilities for about 100–150 gyms in 2–3 cities, taken from gym websites, with the source URL and date saved for every row.
  - **SQLite database** that stores gyms, prices, facilities and user-submitted ratings and prices.
- **Key data points:** day-pass, 10-entry, 1-month and annual prices; facilities (free weights, machines, classes, pool, sauna, climbing, 24/7 access); opening hours; chain vs. independent; coordinates; distance to the nearest train station; number of competing gyms within 1 km (computed from OSM); travel time from the user's location.

> **Honest note on effort:** no API provides gym prices or equipment, so the price table must be built by hand. With 5 members collecting about 25–30 gyms each, expect roughly 2–3 hours per person. That is realistic before 10 Dec only if collection starts right away and the scope stays at 2–3 cities.
````

**`docs/proposal.md:23–48`** · Kat. 1 · 405 Wörter · Abschnitt: 3. What is the modelling approach for solving the problem?

- Markierung: lang; veraltet ("number of facilities"-Feature, "About page", Fitpass; historisch)

````text
## 3. What is the modelling approach for solving the problem?

**ML part: a "fair price" model (supervised regression with real labels)**

- **Target (y):** the gym's **monthly membership price** in CHF. This is a real, published number, so the labels are not invented by our own rules. The day-pass price could be used as a second target where enough gyms publish one.
- **Features (X):**
  - Facilities: number of facilities, and flags for pool, sauna, classes, climbing, 24/7 access.
  - Opening hours per week (from OSM or the gym's website).
  - Chain vs. independent, and premium vs. budget chain.
  - City; distance to the city centre; distance to the nearest station.
  - Competition: number of other gyms within 1 km (from OSM).
- **Models:**
  - **Baseline:** predict the average price of the city. Every model must beat it.
  - **Linear regression (Ridge) with cross-validation:** simple, and its coefficients are easy to explain, e.g. "a pool adds about X CHF per month".
  - **Random Forest regressor:** captures interactions such as "pool plus city centre", and shows feature importances.
- **Evaluation:** 5-fold cross-validation because the dataset is small. We report MAE in CHF for the baseline vs. Ridge vs. Random Forest, and show the results on the About page.
- **How the model is used in the app:** for each gym, compare the **real price with the predicted fair price**. A gym that is much cheaper than predicted gets a "good value" badge, and the gap feeds into the ranking. The app can also estimate the price of gyms whose price we couldn't find, clearly marked as an estimate.
- **Risk to address in the Q&A:** some chains charge the same price everywhere, so the model may mostly learn the brand. Mitigations: include independent gyms on purpose, report the result with and without the "chain" feature, and discuss it honestly.

**Non-ML part: the cost optimiser (a calculation, not ML)**

- For the user's stay length and number of planned sessions, compute the total cost of each option (day passes × sessions, 10-entry passes, 1-month membership, Fitpass-type multi-gym passes if included) and pick the cheapest.

**Optional extra (only if time allows):** K-means clustering of gyms by facilities and price into types such as "budget box", "full-service club" and "specialist", shown as labels on the map. This is not the main ML component, because it has no target to evaluate against.

**Ideas considered and rejected:** predicting how crowded a gym is (no free data with real labels) and using Google ratings (no free API).
````

**`docs/proposal.md:50–55`** · Kat. 1 · 110 Wörter · Abschnitt: 4. How will the app improve decision-making?

- Markierung: –

````text
## 4. How will the app improve decision-making?

- **Impact:** in one screen the user enters where they stay, how long, how many sessions and what they need. They get a ranked list and a map of gyms with the **total price for their stay**, the **cheapest access option**, the **travel time**, and a **value-for-money score** from our model.
- **Benefits:** avoids overpaying on the wrong pass, saves research time, and makes prices comparable across gyms that publish them in different ways. The fair-price model also shows which gyms are over- or under-priced for what they offer, which is useful for consumers and, in the other direction, for a gym owner setting prices.

---
````

**`docs/proposal.md:57–68`** · Kat. 1 · 200 Wörter · Abschnitt: Mapping to the 8 graded requirements

- Markierung: veraltet (About-Seite, Owner pro Modul; historisch); redundant mit README Requirement checklist

````text
## Mapping to the 8 graded requirements

| # | Requirement | How TrainAway meets it |
|---|---|---|
| 1 | Clear problem | Section 1 is stated on the landing page and in the video's first 30 seconds |
| 2 | API and/or database | Overpass (OSM) and transport.opendata.ch APIs, plus a SQLite database of gyms, prices and facilities, and user submissions |
| 3 | Visualisation | Map of gyms coloured by value score; bar chart of total cost per access option; "real vs. fair price" scatter plot; feature-importance chart; model vs. baseline error chart |
| 4 | User interaction | Inputs for location, stay length, sessions, required facilities and budget; compare 2–3 gyms; a form to **add a gym price you found** (adds data to the database) |
| 5 | Own ML model | Fair-price regression: Ridge and Random Forest vs. a city-average baseline, with cross-validation, real labels, and metrics shown in the app |
| 6 | Comments | A file header (purpose, owner, AI note), docstrings, "why" comments, inline source citations |
| 7 | Contributions | An owner per module and a contribution matrix on the About page and in the video, plus a slide reflecting on GenAI use |
| 8 | 4-minute video | Problem (30 s), demo of one traveller's journey (2 min), model vs. baseline (40 s), team and AI use (30 s). Own voice-over |
````

**`docs/proposal.md:70–95`** · Kat. 1 · 112 Wörter · Abschnitt: App structure

- Markierung: veraltet (`pages/`, `4_About.py`; historisch)

````text
## App structure

```
trainaway/
├── app.py                     # landing page: problem + "find my gym"
├── README.md                  # how to run, data sources, team, AI use
├── requirements.txt
├── data/
│   ├── db.py                  # all SQL: gyms, prices, facilities, user_submissions
│   ├── osm_api.py             # Overpass: gym locations, brand, opening hours
│   ├── transport_api.py       # transport.opendata.ch: travel times
│   └── gyms_prices.csv        # hand-collected prices + facilities (source URL + date per row)
├── ml/
│   ├── price_model.py         # features, CV, baseline vs Ridge vs RF, save, predict
│   ├── model.pkl
│   └── metrics.json
├── pages/
│   ├── 1_Find_Gym.py          # inputs -> ranked list + map
│   ├── 2_Gym_Detail.py        # access-option costs, real vs fair price, facilities
│   ├── 3_Compare.py           # 2-3 gyms side by side
│   └── 4_About.py             # problem, sources, model metrics, contribution matrix
└── utils/
    ├── constants.py           # facility list, ranking weights, defaults
    ├── cost_optimizer.py      # cheapest access option for a stay (pure functions)
    └── scoring.py             # combines value score, travel time, facility match
```
````

**`docs/proposal.md:97–104`** · Kat. 1 · 82 Wörter · Abschnitt: Suggested next steps

- Markierung: veraltet (erledigt); AI-typisch (Chat-Artefakt "(I can draft it)")

````text
## Suggested next steps

1. Pick 2–3 cities and agree on one CSV template for collecting gym data (I can draft it).
2. Split gyms between team members and collect prices from websites, saving the URL and date for each.
3. Pull OSM gyms for those cities and join them with the collected prices.
4. Train the baseline and both models first, then build the pages around them.

**Sources (to verify with one live test call each):** [Overpass / OSM fitness-centre tag](https://wiki.openstreetmap.org/wiki/Tag:leisure%3Dfitness_centre), [transport.opendata.ch docs](https://transport.opendata.ch/docs.html).
````

#### `docs/video_brief.md` (8 Stellen, 1284 Wörter)

**`docs/video_brief.md:1–3`** · Kat. 1 · 30 Wörter · Abschnitt: TrainAway: brief for the video and the Q&A

- Markierung: –

````text
# TrainAway: brief for the video and the Q&A

Something to share with the team. Who does which part is up to you: replace [Member A] to [Member E] with names.
````

**`docs/video_brief.md:5–11`** · Kat. 1 · 130 Wörter · Abschnitt: Dates and rules (from the course brief)

- Markierung: –

````text
## Dates and rules (from the course brief)

- **Upload by Thu 10 Dec 2026, 23:59, to Canvas.** Upload the video, the source code (zip) and **one** declaration of authorship for the group. Links to YouTube or GitHub alone are not enough.
- **Fri 11 Dec:** the video is shown in your exercise group, followed by a Q&A. Attendance is mandatory. Anyone who can't come must sort it out with the tutor in advance.
- **Video: 4:00 maximum.** It must cover the problem, a demo, the contributions of each member and a reflection on the use of GenAI.
- **The voice-over must be real voices**, not AI-generated (TTS).
- **AI must appear on the list of aids in the video** (one slide is enough), and the AI-generated code is cited in each source file (already done).
````

**`docs/video_brief.md:13–21`** · Kat. 1 · 137 Wörter · Abschnitt: Setup before recording (15 min)

- Markierung: –

````text
## Setup before recording (15 min)

1. Unzip `TrainAway.zip`, create the environment and install: `python -m venv .venv`, then `.venv/bin/pip install -r requirements.txt` (on Windows: `.venv\Scripts\pip ...`).
2. Start the app with `streamlit run app.py` and open http://localhost:8501 at about 125 % browser zoom.
3. **Network check on the network you will record on:**
   - The map on Find shows streets. If it's empty, the map tiles are blocked; switch networks or use a hotspot.
   - Find, then **Get live public-transport times**: the times change to real ones. If they don't, the app falls back to estimates. Say that in the video rather than hiding it.
4. Close other tabs and turn on Do Not Disturb. Record with QuickTime, OBS or Zoom, screen plus microphone.
5. Do a dry run with a timer. If you run over, cut the Compare scene first.
````

**`docs/video_brief.md:23–37`** · Kat. 1 · 436 Wörter · Abschnitt: Shot list (target 3:50)

- Markierung: lang; redundant mit `docs/video_script.md` (zweite Shotlist mit anderen Zeiten, Ziel 3:50 vs. 4:00); veraltet ("Scroll slowly over the hero": Hero-Block wurde durch Header-Card ersetzt; "open the Data & model panel": Abschnitt heißt "What TrainAway knows right now")

````text
## Shot list (target 3:50)

| Time | Who speaks | Screen and what to click | What to say (in your own words) |
|---|---|---|---|
| 0:00–0:30 | [Member A] | **Home**. Scroll slowly over the hero and the "Plan your stay" box. | The problem. You are in Zürich for six weeks and want to train. Gyms publish prices in different ways (day pass, 10-entry card, month, 12-month contract). TrainAway answers two questions: which gym and pass is cheapest for *this* stay, and is the price fair for what the gym offers? |
| 0:30–0:50 | [Member A] | **Home**. Click a city on the city chart. | The data. 248 gyms in Switzerland's ten largest cities, from OpenStreetMap. Prices come from each gym's own website and were collected with AI help, each with its source link. Everything sits in a SQLite database. Live travel times come from the transport.opendata.ch API. |
| 0:50–1:40 | [Member B] | **Find a gym**. Pick Zürich, set the location near ETH, 42 days, 3 sessions a week, "Must have" Free weights. Open "More filters" and set the budget to 300. Click **Find my gym**. | You tell the app where you stay, how long and how often you train. It compares every pass at every gym for the whole stay. Point at the top card: for six weeks, monthly passes beat a 12-month contract. |
| 1:40–2:00 | [Member B] | **Map** tab, then **Get live public-transport times**. | Green means cheaper than the model expects, red means more expensive. The travel times are now real public-transport times. |
| 2:00–2:20 | [Member C] | Click **Details** on one gym. Show the cost chart and the source link. | All options for this stay in one chart, plus where each price comes from. |
| 2:20–2:30 | [Member C] | (Optional, cut if over time.) Click **Compare** on two gyms. | Two gyms side by side. |
| 2:30–3:15 | [Member D] | On the Details page: **How fair is this price?** Then **Add a price**: submit one example price, open the **Data & model** panel and click **Retrain model**. | The model, see "Key numbers" below. Users can add prices because no API publishes them. A new price is validated, stored, used right away for gyms without a price, and the model can be retrained on it. |
| 3:15–3:45 | [Member E] | Slide or screen with the **contribution matrix** (`docs/contributions_and_ai.md`), then the **list of aids** slide. | Who did what. AI (Claude) was used as an aid: it helped collect the prices and drafted code, which is cited in every file. Reflection: it saved the most time on boilerplate and data collection, and needed the most checking on the model evaluation. |
| 3:45–3:55 | [Member A] | **Home** | Close: "TrainAway: keep training while you travel, without overpaying." |

The longer voice-over text is in `docs/video_script.md`.
````

**`docs/video_brief.md:39–45`** · Kat. 1 · 117 Wörter · Abschnitt: Key numbers to say

- Markierung: redundant mit README/about_and_model (Zahlen konsistent)

````text
## Key numbers to say

- 248 gyms, 10 cities, 165 with a published price (163 with a monthly or annual price). The model learns from 157 gyms of 32 brands.
- Three models: a city-average baseline, Ridge regression and a Random Forest.
- **Test on brands the model has never seen** (GroupKFold by brand): Ridge has a mean absolute error (MAE) of **20.3 CHF/month vs 21.0** for the baseline, about **3 % better**. The fair price is a rough hint, about ±20 CHF/month.
- On a normal random split, Ridge reaches MAE 14.6 and the Random Forest 11.1. That looks better, but it is not honest (see Q&A).
- Ridge coefficients: chains are about 15 CHF/month cheaper, 24/7 gyms about 8 CHF cheaper.
````

**`docs/video_brief.md:47–51`** · Kat. 1 · 46 Wörter · Abschnitt: Slide: list of aids

- Markierung: –

````text
## Slide: list of aids

- Claude (Anthropic), via claude.ai, Dec 2026: data collection from gym websites (with source links), code drafts (cited in each file), documentation drafts.
- Python libraries: Streamlit, pandas, scikit-learn, Plotly, SQLite.
- Data and APIs: OpenStreetMap (Overpass), transport.opendata.ch, CARTO map tiles, the gyms' own websites.
````

**`docs/video_brief.md:53–79`** · Kat. 1 · 349 Wörter · Abschnitt: Likely Q&A questions

- Markierung: lang; veraltet/widersprüchlich? ("Kieser Training (10 of 16)": in den Trainingsdaten 12 Gyms ohne free_weights = 1, davon 10 Kieser; "gyms without free weights" sind in der CSV durchweg "unbekannt", kein Gym hat free_weights = 0; "ranks the gyms by … the facilities you need": Facilities sind in `utils/scoring.py` ein Filter, kein Score-Bestandteil)

````text
## Likely Q&A questions

Everyone should be able to answer these. Split them so each person owns two or three.

**Why is the model only 3 % better than the baseline?**
We test it on chains it has never seen, which is the hard and honest case. Prices depend a lot on brand strategy, which our features don't capture. We say so openly. The fair price is a hint, not a verdict.

**Why GroupKFold by brand instead of a random split?**
A chain charges the same price in every branch. With a random split, other branches of the same chain sit in the training data, so the model just remembers the price. That's why the random split looks better (MAE 14.6 instead of 20.3).

**Your biggest coefficient says gyms *without* free weights cost 31 CHF more. Why?**
Most of those gyms are Kieser Training (10 of 16), an expensive machine-only concept. The coefficient picks up the brand, not the equipment. It's a good example of why you should read coefficients carefully.

**How does the cost calculation work?**
For each gym, every pass type is priced for the whole stay. The sign-up fee is added only to monthly-billed options. The app then picks the cheapest option per gym and ranks the gyms by cost, travel time, value and the facilities you need.

**Where does the data come from, and how do you know it is correct?**
From each gym's own website, collected with AI help on 4 and 6 Dec 2026, with the source link stored for every price. Unknown facilities stay unknown rather than guessed. Users can add missing prices.

**What happens if the API is down?**
Travel times fall back to an estimate based on straight-line distance, and API answers are cached in SQLite.

**What would you improve next?**
More complete facility data (sauna and pool are unknown for about 60 % of gyms), more gyms in Lugano and Lucerne, and deploying the app online.

**What did the AI do, and what did you do?**
Answer from the contribution matrix. Every member should be able to explain the part they own.
````

**`docs/video_brief.md:81–86`** · Kat. 1 · 39 Wörter · Abschnitt: Before uploading

- Markierung: –

````text
## Before uploading

- Fill in the names in `docs/contributions_and_ai.md`.
- Sign the declaration of authorship (one for the group).
- Check the video length (≤ 4:00) and that every voice is a real one.
- Upload the video, `TrainAway.zip` and the declaration to Canvas.
````

#### `docs/video_script.md` (1 Stellen, 614 Wörter)

**`docs/video_script.md:1–20`** · Kat. 1 · 614 Wörter · Abschnitt: Video script and shot list (max. 4:00)

- Markierung: lang (längste Einzelstelle im Repo); redundant mit `docs/video_brief.md` Shotlist; veraltet/widersprüchlich? ("+ Compare": Button heißt "Compare")

````text
# Video script and shot list (max. 4:00)

Record the screen with the app running (`streamlit run app.py`), browser at about 125 % zoom.
The voice-over must be your own voice. Times are targets; keep the total under 4:00.

| Time | Screen | Voice-over (say it in your own words) |
|---|---|---|
| **0:00–0:30** Problem | Home page | "Imagine you start an internship in Zürich for six weeks. You want to keep training, but every gym publishes prices differently: day passes, 10-entry cards, monthly passes, 12-month contracts. Most people either sign a year-long contract they don't need or spend an evening comparing websites. TrainAway answers two questions: which gym and which pass is cheapest for *my* stay, and is that gym's price actually fair for what it offers?" |
| **0:30–0:50** Data | Find page + `docs/about_and_model.md` (Data) | "Our data: 248 gyms in Switzerland's ten largest cities from OpenStreetMap, with prices collected from each gym's own website (with AI help), every one with its source link. Everything is stored in a SQLite database. Live travel times come from the transport.opendata.ch API." |
| **0:50–2:10** Demo | Find a gym | Set: Zürich, staying near ETH, 42 days, 3 sessions/week, must have *Free weights*, budget 300. "You tell the app where you stay, how long, how often you train and what you need." Show the ranked list: "For 18 sessions in six weeks it compares every option at every gym: here two monthly passes beat a 12-month contract by several hundred francs." Click **Get live public-transport times**: "These are now real public-transport times." Point at the map colours: "Green means cheaper than our model expects, red means more expensive." Click **+ Compare** on two gyms, then **Details** on one. |
| | Gym details | "Here are all options for this stay in one chart, the real price next to the fair price from our model, and the source of every price." |
| | Compare | "And two or three gyms side by side." |
| | Add a price | "No API publishes gym prices, so users can add a price they found. It's validated and stored in the database. For a gym with no published price it counts in the ranking right away, marked as user-submitted, and the model can be retrained on it." Submit one example price. |
| **2:10–3:20** ML model | Gym details → "How fair is this price?", then Add a price → "Data & model" (press Retrain) | "Our own model predicts a fair monthly price from location, competition, opening hours, facilities and whether the gym is a chain. We compare a city-average baseline, Ridge regression and a Random Forest." Show the results table: "Important: chains charge the same price everywhere, so a random split lets the model just memorise chain prices. We therefore test on brands the model has never seen. There, Ridge beats the baseline by only about 3 percent. On a random split the models look much better, but that's not honest." Show the coefficients: "Chains are about 15 francs a month cheaper, 24/7 gyms about 8. Our biggest limitation is incomplete facility data, which is the next thing we'd improve." |
| **3:20–3:50** Team & AI | `docs/about_and_model.md` (Contributions) | Show the contribution matrix. "This is who did what in our team. We used Claude as an aid: it helped collect the prices from websites, every price with its source, and drafted code, which is cited in every source file. The AI was most useful for boilerplate and data collection; it needed the most supervision on the model evaluation." |
| **3:50–4:00** Close | Home page | "TrainAway: keep training while you travel, without overpaying. Thank you." |

**Tips:** do one dry run with a timer; cut the Compare step first if you are over time. Make sure
the live travel-time button works on your network before recording (if not, the app shows
estimates, and you can say so).
````

#### `static/README.md` (1 Stellen, 114 Wörter)

**`static/README.md:1–16`** · Kat. 1 · 114 Wörter · Abschnitt: Background photo (optional)

- Markierung: widersprüchlich? ("A calm photo with little detail works best (sky, mountains, fog)" vs. aktuelles Gym-Foto mit Laufbändern); redundant mit `utils/ui.py` Z. 182–186, `.streamlit/config.toml` Z. 27 und README "Interface" (Credit)

````text
# Background photo (optional)

Put one picture here named `background.jpg` (or `.jpeg`, `.png`, `.webp`).
The app shows it behind every page, under a light veil so text stays readable.
Without a file the page simply stays light grey.

- Size: about 1920 px wide, JPG or WebP, ideally under 500 KB (it loads on every visit).
- A calm photo with little detail works best (sky, mountains, fog).
- Use a picture you may use (own photo, or Unsplash / Pexels licence) and name its
  source in the README credits.

Code: `_background_css()` in `utils/ui.py`; serving is switched on in
`.streamlit/config.toml` (`enableStaticServing = true`).

Current photo: "Modern gym with treadmills and large windows" by Aalo Lens on Unsplash
(Unsplash License): https://unsplash.com/photos/uYnHRrm63uo
````

### Gruppe: App/Views

#### `app.py` (3 Stellen, 175 Wörter)

_1 kurze Kommentare (11 Wörter) nur gezählt; 5 kurze UI-Strings (10 Wörter) nur gezählt._

**`app.py:1–18`** · Kat. 3 · 149 Wörter · Docstring Modul

- Markierung: lang (Problem-Absatz im Entry-Point); redundant mit `views/0_Home.py`-Docstring (Problem-Block fast wortgleich), README-Intro, about_and_model "Problem"

````text
"""TrainAway: find the best-value gym for a short stay in a Swiss city.

Entry point of the Streamlit app. Run it with:   streamlit run app.py

This file only defines the navigation (which pages exist, their titles and
icons) and then runs the page the user selected. Each page is a file in
views/ and contains only display code; the logic lives in data/, ml/ and
utils/.

Problem
    Travellers, exchange students and interns staying a few days or weeks in
    one of the ten biggest Swiss cities want to keep training. Prices are scattered
    across dozens of websites in different formats (day pass, 10-entry card,
    monthly, annual), so people overpay or pick a gym that lacks what they
    need. TrainAway answers: "Which gym, and which access option, gives me
    what I need at the lowest total cost for my stay?" and "Is this gym's
    price fair for what it offers?"
"""
````

**`app.py:20–22`** · Kat. 2 · 11 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix wie in den anderen Dateien); Tippfehler "Build" (Aufgabe 1)

````text
# Sources:
# st.navigation: https://docs.streamlit.io/develop/api-reference/navigation/st.navigation
# Build with Claude (Anthropic) AI assistance during development
````

**`app.py:27–32`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 27: st.Page title: Home
Z. 28: st.Page title: Find a gym
Z. 29: st.Page title: Compare
Z. 30: st.Page title: Add a price
Z. 32: st.Page title: Gym details
````

**`app.py:31`** · Kat. 4 · 15 Wörter · Kommentarblock

- Markierung: –

````text
# hidden = not in the menu; you only reach it by clicking "Details" on a gym
````

#### `views/0_Home.py` (16 Stellen, 594 Wörter)

_6 kurze Kommentare (54 Wörter) nur gezählt; 9 kurze UI-Strings (27 Wörter) nur gezählt._

**`views/0_Home.py:1–16`** · Kat. 3 · 138 Wörter · Docstring Modul

- Markierung: lang; redundant mit `app.py`-Docstring (Problem-Absatz fast wortgleich)

````text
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
````

**`views/0_Home.py:18–24`** · Kat. 2 · 45 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: Layout-Historie im Header ("header card instead of the hero block …")

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly selection events in Streamlit:
# https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card instead of
# the hero block, section titles without labels, white cards with a number row.
````

**`views/0_Home.py:37`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 37: setup_page → Browser-Tab: Home · TrainAway
````

**`views/0_Home.py:44–47`** · Kat. 5 · 49 Wörter · UI: page_header()

- Markierung: lang; AI-typisch (Slogan-Titel, Ich-Form "I'll work out", "actually fair")

````text
New city, same routine. Without overpaying for it.
Tell me how long you're in town and how often you want to train. I'll work out which gym, and which pass, costs you the least, how far it is from where you sleep, and whether the price is actually fair.
````

**`views/0_Home.py:50–60`** · Kat. 5 · 56 Wörter · UI: markdown()

- Markierung: AI-typisch (Werbeton: "Gym websites love 12-month contracts", "the calculator we'd want to use ourselves"); redundant mit Header-Unterzeile und Expander "How TrainAway works"

````text
<div class="ta-note">
<b>Why we built this.</b> Gym websites love 12-month contracts and tuck their short-stay
prices away. If you're only in town for a few weeks, that is exactly the number you need.
So we collected every price from the gyms' own websites, with its source, and built the
calculator we'd want to use ourselves.
</div>
````

**`views/0_Home.py:62–66`** · Kat. 5 · 23 Wörter · UI: stat_tiles()

- Markierung: lang (Tile-Label mit 9 Wörtern); redundant mit Expander "How TrainAway works" (AI-Erfassung, Spot-Check)

````text
gyms in the 10 biggest Swiss cities
with a monthly or annual price, collected with AI assistance and spot-checked
prices added by users
````

**`views/0_Home.py:81–82`** · Kat. 4 · 23 Wörter · Kommentarblock

- Markierung: –

````text
# Apply a preset only at the moment it is clicked, so typing a custom
# number afterwards is not overwritten on the next rerun.
````

**`views/0_Home.py:96–97`** · Kat. 4 · 19 Wörter · Kommentarblock

- Markierung: –

````text
# 2) Instant answer for the chosen city
# Same trip, but without budget / travel / facility filters: the plain cheapest price.
````

**`views/0_Home.py:100`** · Kat. 5 · 7 Wörter · UI: section()

- Markierung: –

````text
The cheapest way to train in {city_label(trip.city)}
````

**`views/0_Home.py:103`** · Kat. 5 · 10 Wörter · UI: write()

- Markierung: –

````text
No gym with a published price in this city yet.
````

**`views/0_Home.py:107–113`** · Kat. 5 · 20 Wörter · UI: markdown()

- Markierung: –

````text
For **{trip.stay_days} days** and **{trip.sessions} sessions**: **{cheapest['name']}** with *{cheapest['best_option'].lower()}*, **{chf(cheapest['total_cost_chf'])}** in total (about {chf(cheapest['total_cost_chf'] / max(trip.sessions, 1), 2)} per session). &nbsp;{badge_html(cheapest['value_label'])}
````

**`views/0_Home.py:114`** · Kat. 5 · 10 Wörter · UI: caption()

- Markierung: –

````text
Travel time, facilities and budget come on the next page.
````

**`views/0_Home.py:116–117`** · Kat. 5 · 11 Wörter · UI: metric()

- Markierung: –

````text
A typical gym here would cost you
you save {chf(median - cheapest['total_cost_chf'])}
````

**`views/0_Home.py:120–121`** · Kat. 5 · 24 Wörter · UI: section()

- Markierung: AI-typisch (zugespitzter Titel)

````text
Gyms in {city_label(trip.city)} cheaper than they should be
Real monthly price clearly below the fair price our model predicts for a gym like it.
````

**`views/0_Home.py:125`** · Kat. 5 · 13 Wörter · UI: caption()

- Markierung: –

````text
No gym in this city is clearly below its fair price right now.
````

**`views/0_Home.py:141–142`** · Kat. 5 · 16 Wörter · UI: section()

- Markierung: –

````text
What a month of gym costs, city by city
Click a city to switch to it.
````

**`views/0_Home.py:154–168`** · Kat. 5 · 130 Wörter · UI: markdown()

- Markierung: lang; redundant mit README "Data sources"/ML-Abschnitt und den Stat-Tiles darüber

````text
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
````

#### `views/1_Find_a_Gym.py` (19 Stellen, 325 Wörter)

_6 kurze Kommentare (54 Wörter) nur gezählt; 14 kurze UI-Strings (38 Wörter) nur gezählt._

**`views/1_Find_a_Gym.py:1–9`** · Kat. 3 · 72 Wörter · Docstring Modul

- Markierung: veraltet/widersprüchlich? ("simplified on 6 Dec", "light cards": Layout am 8 Dec erneut umgebaut; "List | Map tabs": es gibt drei Tabs List | Map | Table)

````text
"""Find page: the user describes their stay and gets a ranked list + map.

Layout (simplified on 6 Dec): a short form
with the basics and one big "Find my gym" button; budget, travel time and
estimates sit under "More filters". Results use the full width, with
List | Map tabs, and light cards that open the details page.
All logic is in utils/scoring.py and utils/cost_optimizer.py; this page
only collects inputs and displays results.
"""
````

**`views/1_Find_a_Gym.py:11–14`** · Kat. 2 · 40 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: Layout-Historie im Header

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card, form in a
# white card, result cards in a 3-column grid with a cost / travel / score row.
````

**`views/1_Find_a_Gym.py:26`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 26: setup_page → Browser-Tab: Find a gym · TrainAway
````

**`views/1_Find_a_Gym.py:32–33`** · Kat. 5 · 18 Wörter · UI: page_header()

- Markierung: AI-typisch (Ich-Form "I'll find")

````text
Where will you train?
Tell me about your stay. I'll find the cheapest way to train near you.
````

**`views/1_Find_a_Gym.py:53–54`** · Kat. 5 · 11 Wörter · UI: text_input()

- Markierung: –

````text
Address, hotel area or stop
e.g. Zürich Hardplatz or Bern Bärenplatz
````

**`views/1_Find_a_Gym.py:63–64`** · Kat. 5 · 16 Wörter · UI: warning()

- Markierung: –

````text
No match found, or the place search is unreachable right now. Use 'Pick a place' instead.
````

**`views/1_Find_a_Gym.py:78–82`** · Kat. 5 · 23 Wörter · UI: trip_widget()

- Markierung: –

````text
Must have
Only gyms known to offer this. Where a gym doesn't say, we don't guess, so this can hide some good gyms.
````

**`views/1_Find_a_Gym.py:85`** · Kat. 5 · 6 Wörter · UI: expander()

- Markierung: –

````text
More filters: budget, travel time, estimates
````

**`views/1_Find_a_Gym.py:87–88`** · Kat. 5 · 6 Wörter · UI: trip_widget()

- Markierung: –

````text
Budget for the whole stay (CHF)
````

**`views/1_Find_a_Gym.py:91–92`** · Kat. 5 · 7 Wörter · UI: trip_widget()

- Markierung: –

````text
Include gyms without published prices (model estimate)
````

**`views/1_Find_a_Gym.py:94`** · Kat. 5 · 7 Wörter · UI: caption()

- Markierung: –

````text
{trip.sessions} sessions in {trip.stay_days} days, from {trip.place_name}.
````

**`views/1_Find_a_Gym.py:111–112`** · Kat. 5 · 21 Wörter · UI: warning()

- Markierung: –

````text
No gym matches all your filters. Try a higher budget, a longer travel time or fewer required facilities (under More filters).
````

**`views/1_Find_a_Gym.py:118–120`** · Kat. 5 · 13 Wörter · UI: segmented_control()

- Markierung: redundant mit Caption Z. 205–206 und `utils/constants.py` Z. 138–141

````text
Sort by
Best match = 50 % cost, 30 % travel time, 20 % value for money.
````

**`views/1_Find_a_Gym.py:163–164`** · Kat. 4 · 29 Wörter · Kommentarblock

- Markierung: –

````text
# Live travel times: one API call per gym, so only for the top results and
# only when the user asks (keeps the page fast and the API load small).
````

**`views/1_Find_a_Gym.py:165–166`** · Kat. 5 · 8 Wörter · UI: button()

- Markierung: –

````text
Get live public-transport times for the top {LIVE_TRAVEL_TOP_N}
````

**`views/1_Find_a_Gym.py:174`** · Kat. 5 · 11 Wörter · UI: warning()

- Markierung: –

````text
The timetable API did not answer. Showing estimated travel times instead.
````

**`views/1_Find_a_Gym.py:180`** · Kat. 5 · 9 Wörter · UI: toggle()

- Markierung: –

````text
Also show other gyms from OpenStreetMap (no price data)
````

**`views/1_Find_a_Gym.py:187`** · Kat. 5 · 8 Wörter · UI: caption()

- Markierung: –

````text
OpenStreetMap (Overpass API) is not reachable right now.
````

**`views/1_Find_a_Gym.py:189`** · Kat. 5 · 6 Wörter · UI: caption()

- Markierung: –

````text
{len(extra)} extra gyms from OpenStreetMap ({status}).
````

**`views/1_Find_a_Gym.py:205–206`** · Kat. 5 · 14 Wörter · UI: caption()

- Markierung: redundant mit Sort-by-Tooltip Z. 118–120

````text
Ranking score = 50 % cost, 30 % travel time, 20 % value for money (weights in utils/constants.py).
````

#### `views/2_Gym_Details.py` (19 Stellen, 405 Wörter)

_9 kurze Kommentare (84 Wörter) nur gezählt; 12 kurze UI-Strings (41 Wörter) nur gezählt._

**`views/2_Gym_Details.py:1–7`** · Kat. 3 · 63 Wörter · Docstring Modul

- Markierung: –

````text
"""Gym details: every access option for the user's stay + real vs. fair price.

Opened from the Find page ("Details") or by choosing a gym in the box at
the top. Shows the cost of each access option for the current trip, the
model's fair price with the value badge, facilities, opening hours, the
source of the price, and prices submitted by other users.
"""
````

**`views/2_Gym_Details.py:9–12`** · Kat. 2 · 29 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card, section
# titles without labels, light theme.
````

**`views/2_Gym_Details.py:25`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 25: setup_page → Browser-Tab: Gym details · TrainAway
````

**`views/2_Gym_Details.py:32`** · Kat. 5 · 14 Wörter · UI: page_header()

- Markierung: –

````text
Look closer
Every access option for your stay, the fair price and the sources.
````

**`views/2_Gym_Details.py:56`** · Kat. 5 · 6 Wörter · UI: section()

- Markierung: –

````text
What your stay would cost here
````

**`views/2_Gym_Details.py:57–58`** · Kat. 4 · 24 Wörter · Kommentarblock

- Markierung: –

````text
# A local slider: play with the stay length without going back to Find.
# It writes to the shared trip, so the other pages follow.
````

**`views/2_Gym_Details.py:59–60`** · Kat. 5 · 11 Wörter · UI: trip_widget()

- Markierung: –

````text
Days in town
Drag to see when another pass becomes cheaper.
````

**`views/2_Gym_Details.py:61–62`** · Kat. 5 · 9 Wörter · UI: caption()

- Markierung: –

````text
{trip.stay_days} days at {trip.sessions_per_week} sessions a week = {trip.sessions} sessions.
````

**`views/2_Gym_Details.py:65–66`** · Kat. 4 · 26 Wörter · Kommentarblock

- Markierung: –

````text
# Answer first, then chart and table in full width (side by side the table
# was cut off and the two blocks never had the same height).
````

**`views/2_Gym_Details.py:68–69`** · Kat. 5 · 11 Wörter · UI: success()

- Markierung: –

````text
**Cheapest: {best['option']}**  
{chf(best['total_chf'])} in total ({best['detail']}), i.e. {chf(best['per_session_chf'], 2)} per session.
````

**`views/2_Gym_Details.py:85`** · Kat. 5 · 17 Wörter · UI: warning()

- Markierung: –

````text
No price information for this gym yet. Found one? Add it on the 'Add a price' page.
````

**`views/2_Gym_Details.py:88–90`** · Kat. 5 · 32 Wörter · UI: section()

- Markierung: redundant mit README Z. 109–110 (Feature-Liste)

````text
How fair is this price?
A regression model predicts what a gym like this one usually costs per month, from its location, competition, opening hours, facilities and whether it is a chain.
````

**`views/2_Gym_Details.py:94`** · Kat. 5 · 6 Wörter · UI: metric()

- Markierung: –

````text
Fair price predicted by our model
````

**`views/2_Gym_Details.py:97–98`** · Kat. 5 · 7 Wörter · UI: metric()

- Markierung: –

````text
Value for money
{gym['value_gap_pct']} % vs. fair price
````

**`views/2_Gym_Details.py:101–102`** · Kat. 5 · 22 Wörter · UI: info()

- Markierung: –

````text
This is a studio / martial-arts school that sells sessions rather than open gym access, so our fair-price model does not cover it.
````

**`views/2_Gym_Details.py:104–105`** · Kat. 5 · 28 Wörter · UI: info()

- Markierung: –

````text
This gym publishes no price. The fair price is the model's estimate of what a gym like this usually costs, so treat it as a rough guide only.
````

**`views/2_Gym_Details.py:110–115`** · Kat. 5 · 69 Wörter · UI: caption()

- Markierung: lang; AI-typisch ("Honest accuracy"); redundant mit `utils/constants.py` Z. 128–132; veraltet/widersprüchlich? (letzter Satz "comes from a model that did not see its brand" gilt nicht für Gyms ohne Preis: dort nutzt `add_fair_prices` das finale Modell; Caption erscheint auch bei Studios außerhalb des Modells)

````text
Honest accuracy: on gym brands it has never seen, the model is off by about ±{model_mae} CHF/month on average, only a little better than simply using the city average (±{base_mae}). So the badge is a hint, not a verdict: Good value = more than {VALUE_THRESHOLD} below the fair price, Pricey = more than {VALUE_THRESHOLD} above. The fair price for this gym comes from a model that did not see its brand.
````

**`views/2_Gym_Details.py:127–128`** · Kat. 5 · 8 Wörter · UI: markdown()

- Markierung: –

````text
**From {trip.place_name}:** {d} km, about {estimate_travel_min(d)} min (estimate)
````

**`views/2_Gym_Details.py:138–139`** · Kat. 5 · 15 Wörter · UI: markdown()

- Markierung: –

````text
**Price used:** submitted by a user (this gym publishes no price). See the submissions below.
````

**`views/2_Gym_Details.py:149–150`** · Kat. 5 · 8 Wörter · UI: page_link()

- Markierung: –

````text
Found a price for this gym? Add it →
````

#### `views/3_Compare.py` (7 Stellen, 190 Wörter)

_1 kurze Kommentare (12 Wörter) nur gezählt; 2 kurze UI-Strings (7 Wörter) nur gezählt._

**`views/3_Compare.py:1–6`** · Kat. 3 · 48 Wörter · Docstring Modul

- Markierung: veraltet? ("+ Compare": Button heißt "Compare")

````text
"""Compare page: 2-3 gyms side by side for the user's stay.

The user picks gyms here or with "+ Compare" on the Find page. We show the
cheapest total cost for the stay as a bar chart and a side-by-side table of
prices, fair price, facilities and travel time.
"""
````

**`views/3_Compare.py:8–11`** · Kat. 2 · 25 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card,
# light theme.
````

**`views/3_Compare.py:22`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 22: setup_page → Browser-Tab: Compare · TrainAway
````

**`views/3_Compare.py:27–29`** · Kat. 5 · 15 Wörter · UI: page_header()

- Markierung: –

````text
Compare gyms side by side
For your trip: {trip.stay_days} days, {trip.sessions} sessions, staying near {trip.place_name}.
````

**`views/3_Compare.py:32–36`** · Kat. 4 · 64 Wörter · Kommentarblock

- Markierung: lang (Bug-Erklärung)

````text
# The widget keeps its own state under a fixed key. A `default` that changes
# on every rerun would make Streamlit treat it as a new widget, which drops
# the user's next pick and closes the dropdown. Streamlit forgets widget state
# when the user leaves the page, so we refill it from compare_ids (which the
# Find page's "+ Compare" button also fills) whenever it is missing.
````

**`views/3_Compare.py:45`** · Kat. 5 · 12 Wörter · UI: info()

- Markierung: veraltet? ("'+ Compare'": Button heißt "Compare")

````text
Pick at least two gyms (or use '+ Compare' on the Find page).
````

**`views/3_Compare.py:72–73`** · Kat. 5 · 8 Wörter · UI: success()

- Markierung: –

````text
Cheapest for your stay: **{winner['name']}**, {chf(winner['total_cost_chf'])} via {winner['best_option']}.
````

**`views/3_Compare.py:84–85`** · Kat. 5 · 18 Wörter · UI: caption()

- Markierung: redundant mit about_and_model Z. 44–45 und README "Data sources" (Facility-Zustände)

````text
✓ = the gym says it offers this · ✗ = the gym's own facility list doesn't include it · ? = the gym doesn't say.
````

#### `views/4_Add_a_Price.py` (16 Stellen, 350 Wörter)

_2 kurze Kommentare (11 Wörter) nur gezählt; 13 kurze UI-Strings (32 Wörter) nur gezählt._

**`views/4_Add_a_Price.py:1–6`** · Kat. 3 · 47 Wörter · Docstring Modul

- Markierung: redundant mit Docstring `data/db.apply_user_prices` und README

````text
"""Add-a-price page: users report a gym price they found (writes to SQLite).

No API publishes gym prices, so users can add them here. Submissions are
checked, saved in user_prices and shown on the gym's page. They only fill in
gyms without a published price, never replace one.
"""
````

**`views/4_Add_a_Price.py:8–13`** · Kat. 2 · 38 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# st.form: https://docs.streamlit.io/develop/api-reference/execution-flow/st.form
# Layout reworked with Claude (Anthropic) on 2026-12-08: header card, form with a
# full-width accent button, section titles without labels, light theme.
````

**`views/4_Add_a_Price.py:26`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 26: setup_page → Browser-Tab: Add a price · TrainAway
````

**`views/4_Add_a_Price.py:29–31`** · Kat. 5 · 36 Wörter · UI: page_header()

- Markierung: AI-typisch ("help the next traveller")

````text
Add a gym price you found
Saw a price on a gym's website or at the front desk? Add it here and help the next traveller. Gyms <b>without</b> a published price in our data benefit most.
````

**`views/4_Add_a_Price.py:36–37`** · Kat. 5 · 26 Wörter · UI: caption()

- Markierung: –

````text
{missing} gyms in {city_label(city)} still have no price. A price you add for one of them is used in the ranking right away, marked as user-submitted.
````

**`views/4_Add_a_Price.py:42`** · Kat. 4 · 15 Wörter · Kommentarblock

- Markierung: –

````text
# A form submits all fields at once, so the page doesn't rerun on every keystroke.
````

**`views/4_Add_a_Price.py:47`** · Kat. 5 · 7 Wörter · UI: text_input()

- Markierung: –

````text
Where did you see it? (link, optional)
````

**`views/4_Add_a_Price.py:48`** · Kat. 5 · 8 Wörter · UI: text_input()

- Markierung: –

````text
Note (optional)
e.g. student price, promo until March
````

**`views/4_Add_a_Price.py:60–62`** · Kat. 5 · 30 Wörter · UI: success()

- Markierung: lang

````text
Thanks! Saved {amount} CHF ({ptype_label}) for {labels[gym_id].split('  ·')[0]}. If this gym had no published price, it now counts in the ranking. Retrain the model below to learn from it too.
````

**`views/4_Add_a_Price.py:80–81`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: veraltet/widersprüchlich? ("Data & model": Abschnitt heißt "What TrainAway knows right now"; "prices are hand-collected" vs. AI-Erfassung)

````text
# Data & model: what the app knows, and a retrain button (no data-fetch
# button: prices are hand-collected)
````

**`views/4_Add_a_Price.py:82–83`** · Kat. 5 · 19 Wörter · UI: section()

- Markierung: –

````text
What TrainAway knows right now
Retrain the fair-price model after users have added prices for gyms that publish none.
````

**`views/4_Add_a_Price.py:89`** · Kat. 3 · 11 Wörter · Docstring def _mae

- Markierung: –

````text
    """(model MAE, baseline MAE) on unseen brands, from a metrics dict."""
````

**`views/4_Add_a_Price.py:97–103`** · Kat. 5 · 12 Wörter · UI: stat_tiles()

- Markierung: –

````text
gyms in the database
with a monthly or annual price
user-submitted prices
````

**`views/4_Add_a_Price.py:105–107`** · Kat. 5 · 24 Wörter · UI: caption()

- Markierung: –

````text
Last trained {metrics['trained_at'].replace('T', ' ')} on {metrics['n_rows']} gyms from {metrics['n_brands']} brands ({metrics['n_community_rows']} prices from users). Error = average miss on gym brands the model has never seen.
````

**`views/4_Add_a_Price.py:113–115`** · Kat. 5 · 19 Wörter · UI: success()

- Markierung: –

````text
Retrained on {new['n_rows']} gyms ({new['n_community_rows']} from users). {new['best_model']}: ±{new_mae[0]} CHF/month on unseen brands, vs ±{new_mae[1]} for the city-average baseline.
````

**`views/4_Add_a_Price.py:116–117`** · Kat. 4 · 20 Wörter · Kommentarblock

- Markierung: –

````text
# Model charts: how the fair-price model was evaluated and what it learned.
# The figures are built in utils/charts.py from ml/metrics.json.
````

**`views/4_Add_a_Price.py:119–120`** · Kat. 5 · 22 Wörter · UI: section()

- Markierung: –

````text
How good is the fair-price model?
Error of each model on unseen brands vs. a random split, and what drives the price.
````

### Gruppe: Utils

#### `utils/__init__.py` (1 Stellen, 6 Wörter)

**`utils/__init__.py:1`** · Kat. 3 · 6 Wörter · Docstring Modul

- Markierung: –

````text
"""Shared helpers used by several pages."""
````

#### `utils/charts.py` (17 Stellen, 355 Wörter)

_7 kurze Kommentare (44 Wörter) nur gezählt._

**`utils/charts.py:1–6`** · Kat. 3 · 39 Wörter · Docstring Modul

- Markierung: –

````text
"""All Plotly figures used by the pages, in one place.

Pages call these functions and pass the result to st.plotly_chart. Keeping
the figure code here means the pages stay short and all charts share the
same colours and style.
"""
````

**`utils/charts.py:8–14`** · Kat. 2 · 44 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: veraltet/widersprüchlich? ("Map tiles: OpenStreetMap … via px.scatter_map": Code nutzt `go.Scattermap` mit carto-positron, so auch die Zusatzzeile im selben Header)

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly Express docs: https://plotly.com/python/plotly-express/
# Map tiles: OpenStreetMap (no API key needed), via px.scatter_map.
# Layout reworked with Claude (Anthropic) on 2026-12-08: light Plotly theme,
# colours from THEME, light carto-positron basemap.
````

**`utils/charts.py:29–30`** · Kat. 4 · 22 Wörter · Kommentarblock

- Markierung: –

````text
# Several lines in one chart (stay-length curve): fixed order, checked for
# colour-blind separation on white. The first one is the app's accent.
````

**`utils/charts.py:49`** · Kat. 3 · 9 Wörter · Docstring def _style

- Markierung: –

````text
    """Shared light layout: white background, faint grid, compact margins."""
````

**`utils/charts.py:69–73`** · Kat. 3 · 33 Wörter · Docstring def gym_map

- Markierung: –

````text
    """Map of ranked gyms coloured by value badge, plus the user's location.

    Grey dots = gyms OpenStreetMap knows about but that are not in our price
    dataset (from the live Overpass API, if reachable).
    """
````

**`utils/charts.py:96–97`** · Kat. 4 · 20 Wörter · Kommentarblock

- Markierung: –

````text
# carto-positron: a free light basemap (CARTO, built on OpenStreetMap data)
# that matches the app's light theme. No API key needed.
````

**`utils/charts.py:112`** · Kat. 3 · 12 Wörter · Docstring def cost_options_bar

- Markierung: –

````text
    """Horizontal bar chart: total cost of each access option for the stay."""
````

**`utils/charts.py:125–128`** · Kat. 3 · 25 Wörter · Docstring def real_vs_fair_scatter

- Markierung: –

````text
    """Scatter of real monthly price vs. model fair price, one dot per gym.

    Dots below the diagonal are cheaper than the model expects (good value).
    """
````

**`utils/charts.py:154`** · Kat. 3 · 8 Wörter · Docstring def feature_importance_bar

- Markierung: –

````text
    """Which features the Random Forest relies on most."""
````

**`utils/charts.py:165`** · Kat. 3 · 7 Wörter · Docstring def ridge_coefficients_bar

- Markierung: –

````text
    """Ridge coefficients: CHF/month effect of each feature."""
````

**`utils/charts.py:179`** · Kat. 3 · 10 Wörter · Docstring def model_comparison_bar

- Markierung: –

````text
    """Mean absolute error of each model under both validation schemes."""
````

**`utils/charts.py:191–192`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: –

````text
# Legend above the bars: below them it collided with the tilted model
# names on narrow screens.
````

**`utils/charts.py:201`** · Kat. 3 · 11 Wörter · Docstring def compare_cost_bar

- Markierung: –

````text
    """Compare page: cheapest total cost of each selected gym (winner highlighted)."""
````

**`utils/charts.py:215`** · Kat. 3 · 11 Wörter · Docstring def price_distribution

- Markierung: –

````text
    """Model doc chart: monthly prices per city (one dot per gym)."""
````

**`utils/charts.py:225–228`** · Kat. 3 · 22 Wörter · Docstring def city_overview

- Markierung: –

````text
    """Home page: monthly price range per city (min-max line, median dot).

    Clickable: the Home page listens to selections and switches the city.
    """
````

**`utils/charts.py:256–260`** · Kat. 3 · 37 Wörter · Docstring def stay_length_curve

- Markierung: –

````text
    """Gym details: total cost of each access option for every stay length.

    Shows where one option overtakes another (e.g. when a 10-entry card stops
    being cheaper than a monthly pass). The vertical line is the user's stay.
    """
````

**`utils/charts.py:273–274`** · Kat. 4 · 29 Wörter · Kommentarblock

- Markierung: –

````text
# Headroom above the highest line, so the "your stay" label doesn't sit on it,
# and a little room on the right, so the last tick label (180) isn't cut.
````

#### `utils/constants.py` (16 Stellen, 565 Wörter)

_12 kurze Kommentare (63 Wörter) nur gezählt._

**`utils/constants.py:1–7`** · Kat. 3 · 57 Wörter · Docstring Modul

- Markierung: lang

````text
"""Single source of truth for settings used across TrainAway.

Every number that a page or a model depends on lives here, so it can be
changed in one place and explained in the Q&A without searching the code.
If you wonder "why 15 %?" or "why these cities?", the answer is in a
comment next to the value.
"""
````

**`utils/constants.py:9–14`** · Kat. 2 · 48 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix)

````text
# Sources:
# Coordinates of the main stations come from transport.opendata.ch
# (/v1/locations), checked on 4 Dec 2026 (Zurich, Bern, St. Gallen) and
# 6 Dec 2026 (the seven cities added then).
# Built with Claude (Anthropic) AI assistance during development
# Colours (THEME, BADGE_STYLES) for the light layout reworked with Claude on 2026-12-08.
````

**`utils/constants.py:18–19`** · Kat. 4 · 10 Wörter · Kommentarblock

- Markierung: –

````text
# Paths
# Path(__file__).parent.parent is the project root, wherever it is deployed.
````

**`utils/constants.py:28–32`** · Kat. 4 · 51 Wörter · Kommentarblock

- Markierung: veraltet/widersprüchlich? ("hand-collected" vs. "collected with AI assistance")

````text
# Cities covered by our hand-collected dataset
# The ten most populous Swiss cities (Swiss Federal Statistical Office).
# Ordered by population so the dropdown starts with the biggest city.
# The "centre" is the main railway station. We use it for the feature
# "distance to the city centre" because almost every traveller arrives there.
````

**`utils/constants.py:46–48`** · Kat. 4 · 33 Wörter · Kommentarblock

- Markierung: –

````text
# A few places a traveller is likely to stay near. Used as quick picks in the
# "Where are you staying?" box, so the app also works when the
# transport.opendata.ch place search is unreachable.
````

**`utils/constants.py:109–112`** · Kat. 4 · 41 Wörter · Kommentarblock

- Markierung: veraltet (verweist auf `data/gyms_raw_NOTES`, nicht im Repo)

````text
# Facilities
# Column name in the CSV and the label shown to the user.
# In the data 1 = the gym says it has it, 0 = the gym's own facility list is
# shown and this is not on it, blank = unknown (see data/gyms_raw_NOTES).
````

**`utils/constants.py:122–125`** · Kat. 4 · 33 Wörter · Kommentarblock

- Markierung: –

````text
# Machine-learning settings
# Gym types the price model is trained on. Boutique studios and martial-arts
# schools sell *sessions*, not open gym access, so their "monthly price" is
# not comparable and would confuse the model.
````

**`utils/constants.py:128–132`** · Kat. 4 · 60 Wörter · Kommentarblock

- Markierung: redundant mit `views/2_Gym_Details.py` Z. 110–115 und about_and_model "Honest reading"; AI-typisch ("Honest caveat")

````text
# A gym is called "good value" if its real price is at least 15 % below the
# fair price the model predicts, and "pricey" if 15 % above. Smaller gaps are
# treated as normal variation. Honest caveat: the model's typical error on
# unseen brands is larger than 15 % (see docs/about_and_model.md), so the badge is a hint
# for the user, not a verdict.
````

**`utils/constants.py:138–140`** · Kat. 4 · 31 Wörter · Kommentarblock

- Markierung: widersprüchlich? ("the value badge is a tie-breaker" bei 20 % Gewicht im Score)

````text
# Ranking weights (Find page). They must add up to 1.
# Price matters most for travellers on a budget; travel time second;
# the value badge is a tie-breaker between similarly priced gyms.
````

**`utils/constants.py:143–145`** · Kat. 4 · 36 Wörter · Kommentarblock

- Markierung: redundant mit Docstring `utils/geo.estimate_travel_min`

````text
# Travel-time estimate used when the live API is not used / unreachable
# Rule of thumb for Swiss cities: walk 5 km/h; trams/buses average ~18 km/h
# including stops, plus ~6 min for walking to the stop and waiting.
````

**`utils/constants.py:151–152`** · Kat. 4 · 22 Wörter · Kommentarblock

- Markierung: –

````text
# Number of top results for which we ask transport.opendata.ch for real
# travel times. Kept small because each gym is one API call.
````

**`utils/constants.py:156–159`** · Kat. 4 · 44 Wörter · Kommentarblock

- Markierung: redundant mit `.streamlit/config.toml` Z. 1–3

````text
# Look & feel: every colour of the app in one place
# Light, calm theme (layout reworked on 8 Dec 2026). utils/ui.py turns THEME
# into CSS variables and utils/charts.py uses it for Plotly. The same hex
# values are repeated in .streamlit/config.toml, because TOML can't import Python.
````

**`utils/constants.py:165–166`** · Kat. 4 · 25 Wörter · Kommentarblock

- Markierung: –

````text
# Captions that sit right on the page (over the background photo): darker,
# so they stay readable on light parts of the photo (8:1 on white).
````

**`utils/constants.py:169–170`** · Kat. 4 · 17 Wörter · Kommentarblock

- Markierung: –

````text
# Accent: dark lake blue. Buttons, active menu item, highlighted bars.
# 10.3:1 contrast with white text (WCAG AAA).
````

**`utils/constants.py:182–184`** · Kat. 4 · 41 Wörter · Kommentarblock

- Markierung: –

````text
# Colours (value badge) reused by charts and the map. Mid-tone so the dots
# stand out on the light map; good vs. pricey stays apart for red-green colour
# blindness. Each badge also carries its text, so colour is never the only signal.
````

**`utils/constants.py:192–193`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: –

````text
# Badge pills in the text: (text colour, light background). All pairs have
# at least 5:1 contrast.
````

#### `utils/cost_optimizer.py` (7 Stellen, 233 Wörter)

_3 kurze Kommentare (34 Wörter) nur gezählt._

**`utils/cost_optimizer.py:1–7`** · Kat. 3 · 61 Wörter · Docstring Modul

- Markierung: –

````text
"""Cost optimiser: the cheapest way to access a gym for a given stay.

This is a plain calculation, not machine learning. For each access option a
gym publishes (day pass, 10-entry card, 1-month pass, 12-month contract,
annual pass) we compute the TOTAL cost for the user's stay and pick the
cheapest. Pure functions, no Streamlit, so they are easy to test.
"""
````

**`utils/cost_optimizer.py:9–10`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`utils/cost_optimizer.py:18`** · Kat. 3 · 11 Wörter · Docstring def _num

- Markierung: –

````text
    """Return value as float, or None for blanks/NaN (blank = not offered)."""
````

**`utils/cost_optimizer.py:25`** · Kat. 3 · 13 Wörter · Docstring def total_sessions

- Markierung: –

````text
    """How many times the user will train during the stay (at least 1)."""
````

**`utils/cost_optimizer.py:31–41`** · Kat. 3 · 104 Wörter · Docstring def access_options

- Markierung: lang; redundant mit README "How the cost for a stay is calculated" (Sign-up-Fee-Regel)

````text
    """List every way to train at this gym during the stay, with total cost.

    Each option is a dict: option, total_chf, detail, is_estimate.
    The one-off sign-up fee is added to the monthly-billed memberships (1-month
    pass, 12-month contract). It is NOT added to an annual pass paid up front:
    in our data every published sign-up fee belongs to monthly billing
    (e.g. NonStop, PureGym), and day passes and 10-entry cards never have one.
    A price that came from a user submission is marked with is_user.
    If the gym publishes no price at all, and a model estimate exists, one
    clearly marked estimate option is returned instead.
    """
````

**`utils/cost_optimizer.py:56–57`** · Kat. 4 · 17 Wörter · Kommentarblock

- Markierung: –

````text
# Either buy enough cards to cover everything, or cards + day passes
# for the remainder - whichever is cheaper.
````

**`utils/cost_optimizer.py:105`** · Kat. 3 · 13 Wörter · Docstring def cheapest_option

- Markierung: –

````text
    """Return the cheapest access option for this stay, or None if no price."""
````

#### `utils/geo.py` (6 Stellen, 206 Wörter)

_4 kurze Kommentare (30 Wörter) nur gezählt._

**`utils/geo.py:1–5`** · Kat. 3 · 37 Wörter · Docstring Modul

- Markierung: –

````text
"""Small geography helpers: distances, travel-time estimate, opening hours.

These are pure functions (no Streamlit, no database), so they are easy to
test on their own and are used both by the ML features and by the pages.
"""
````

**`utils/geo.py:7–11`** · Kat. 2 · 24 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai), 4-6 Dec 2026,
# from our project proposal and prompts.
# Sources:
# Haversine formula: https://en.wikipedia.org/wiki/Haversine_formula
# Opening-hours syntax: https://wiki.openstreetmap.org/wiki/Key:opening_hours
````

**`utils/geo.py:24–29`** · Kat. 3 · 44 Wörter · Docstring def haversine_km

- Markierung: lang (Lehrbuch-Begründung)

````text
    """Return the straight-line distance between two points in kilometres.

    We use the haversine formula because the earth is round: a simple
    Pythagoras on degrees would be wrong by ~30 % at Swiss latitudes,
    since one degree of longitude is shorter than one degree of latitude.
    """
````

**`utils/geo.py:39–44`** · Kat. 3 · 44 Wörter · Docstring def estimate_travel_min

- Markierung: –

````text
    """Rough door-to-door travel time in minutes from a straight-line distance.

    This is the fallback when we don't (or can't) ask transport.opendata.ch.
    Short trips are walked; longer ones use tram/bus at an average speed plus
    a fixed overhead for walking to the stop and waiting.
    """
````

**`utils/geo.py:57`** · Kat. 3 · 11 Wörter · Docstring def _days_in_rule

- Markierung: –

````text
    """Count how many weekdays a rule like 'Mo-Fr' or 'Sa,Su' covers."""
````

**`utils/geo.py:74–80`** · Kat. 3 · 46 Wörter · Docstring def weekly_open_hours

- Markierung: –

````text
    """Convert an OSM-style opening_hours string into hours open per week.

    Handles the patterns that appear in our dataset, e.g.
    'Mo-Fr 06:00-22:00; Sa,Su 08:00-20:00' or '24/7'. Returns None when the
    text cannot be understood, so the ML pipeline can impute it instead of
    trusting a wrong number.
    """
````

#### `utils/scoring.py` (3 Stellen, 83 Wörter)

_8 kurze Kommentare (90 Wörter) nur gezählt._

**`utils/scoring.py:1–5`** · Kat. 3 · 36 Wörter · Docstring Modul

- Markierung: –

````text
"""Ranks gyms for one traveller: filters, travel time, cost and value.

Turns the user's inputs (where they stay, how long, how often, what they
need, budget) into a ranked table. The page only displays the result.
"""
````

**`utils/scoring.py:7–9`** · Kat. 2 · 17 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix)

````text
# Sources:
# Min-max normalisation: course unit FCS-BWL-08 (Data Science 1).
# Built with Claude (Anthropic) AI assistance during development
````

**`utils/scoring.py:50–55`** · Kat. 3 · 30 Wörter · Docstring def rank_gyms

- Markierung: –

````text
    """Return gyms in the trip's city that pass the filters, best first.

    Adds: distance_km, travel_min, travel_source, best_option, total_cost_chf,
    cost_is_estimate, score (0-100).
    live_minutes maps gym_id to real public-transport minutes (if fetched).
    """
````

#### `utils/ui.py` (27 Stellen, 577 Wörter)

_5 kurze Kommentare (33 Wörter) nur gezählt; 3 kurze UI-Strings (6 Wörter) nur gezählt._

**`utils/ui.py:1–5`** · Kat. 3 · 34 Wörter · Docstring Modul

- Markierung: –

````text
"""Shared Streamlit helpers: page setup, look & feel, cached data, small widgets.

Every page starts with `setup_page(...)` and gets its data from
`get_gyms()`. Caching and all custom CSS live here so pages don't repeat it.
"""
````

**`utils/ui.py:7–14`** · Kat. 2 · 57 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: längster Kopfkommentar (Font-Lizenz, Layout-Historie)

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Streamlit caching: https://docs.streamlit.io/develop/concepts/architecture/caching
# Custom CSS via st.markdown(unsafe_allow_html=True): Streamlit docs + community
# forum examples. Font: Inter (Google Fonts), SIL Open Font License.
# Layout reworked with Claude (Anthropic) on 2026-12-08: light theme, top
# menu as pills, header card, stat tiles, result cards, colours from THEME.
````

**`utils/ui.py:29–32`** · Kat. 4 · 32 Wörter · Kommentarblock

- Markierung: –

````text
# Look & feel
# All colours come from THEME (utils/constants.py) as CSS variables, so a
# colour is changed in one place. If Google Fonts can't load, the browser
# falls back to the system font.
````

**`utils/ui.py:182–186`** · Kat. 4 · 47 Wörter · Kommentarblock

- Markierung: redundant mit `static/README.md` und `.streamlit/config.toml` Z. 27

````text
# Optional background photo
# Put ONE picture into static/ named background.jpg (or .jpeg / .png / .webp).
# Streamlit serves that folder at app/static/ (enableStaticServing in
# .streamlit/config.toml). A light veil in the page colour lies over the photo
# so text, cards and charts stay readable. No file there = plain grey page.
````

**`utils/ui.py:192`** · Kat. 3 · 10 Wörter · Docstring def _background_css

- Markierung: –

````text
    """CSS for the background photo, or '' if static/ holds none."""
````

**`utils/ui.py:209–212`** · Kat. 3 · 20 Wörter · Docstring def setup_page

- Markierung: –

````text
    """Page config + CSS + make sure the database and model exist.

    st.set_page_config must be the first Streamlit call on every page.
    """
````

**`utils/ui.py:220–223`** · Kat. 3 · 26 Wörter · Docstring def page_header

- Markierung: –

````text
    """Page heading in a white card: big bold title, short grey line below.

    The subtitle may contain simple HTML (e.g. <b>), so it is not escaped.
    """
````

**`utils/ui.py:230`** · Kat. 3 · 9 Wörter · Docstring def section

- Markierung: –

````text
    """A spacious section start: title and optional grey caption."""
````

**`utils/ui.py:237`** · Kat. 3 · 12 Wörter · Docstring def card

- Markierung: –

````text
    """A white card (bordered container). The key gives it a CSS class."""
````

**`utils/ui.py:243–246`** · Kat. 3 · 23 Wörter · Docstring def card_html

- Markierung: –

````text
    """HTML body of a result card: title, badge + grey meta text, number row.

    `badge` is ready-made HTML (badge_html); everything else is escaped here.
    """
````

**`utils/ui.py:256`** · Kat. 3 · 13 Wörter · Docstring def kpi_row

- Markierung: –

````text
    """HTML for the number row at the bottom of a card: [(value, label), ...]."""
````

**`utils/ui.py:263–266`** · Kat. 3 · 24 Wörter · Docstring def stat_tiles

- Markierung: –

````text
    """Row of small white tiles: [(number, label), ...]. Big number, label below.

    One CSS grid instead of st.columns, so all tiles get the same height.
    """
````

**`utils/ui.py:273`** · Kat. 5 · 6 Wörter · UI: show_spinner

- Markierung: –

````text
Warming up: preparing database and model…
````

**`utils/ui.py:275–279`** · Kat. 3 · 34 Wörter · Docstring def _bootstrap

- Markierung: –

````text
    """Runs once per server start: create the DB, train the model if missing.

    cache_resource (not cache_data) because this is a side effect we want
    exactly once, shared by all users of the deployed app.
    """
````

**`utils/ui.py:288–291`** · Kat. 3 · 23 Wörter · Docstring def get_gyms

- Markierung: –

````text
    """All gyms with fair price and value badge. Cached until cleared.

    Gyms that publish no price use the newest user-submitted price, if any.
    """
````

**`utils/ui.py:297`** · Kat. 3 · 5 Wörter · Docstring def get_metrics

- Markierung: –

````text
    """Model metrics from ml/metrics.json (cached)."""
````

**`utils/ui.py:302`** · Kat. 3 · 10 Wörter · Docstring def refresh_data

- Markierung: –

````text
    """Clear cached data after the DB or the model changed."""
````

**`utils/ui.py:308`** · Kat. 3 · 10 Wörter · Docstring def get_trip

- Markierung: –

````text
    """The user's trip settings, shared by all pages via session_state."""
````

**`utils/ui.py:315–321`** · Kat. 3 · 65 Wörter · Docstring def trip_widget

- Markierung: lang (Bug-Historie "which made the sliders jump back")

````text
    """Show a widget bound to one trip setting, so it keeps its value.

    Each widget gets a fixed key and reads its value from session_state. Without a key,
    Streamlit rebuilds a widget whose default value changed, which made the sliders jump
    back after you let go. If another page or a preset changed the trip, the widget is
    updated to match before it is drawn.
    """
````

**`utils/ui.py:334`** · Kat. 3 · 14 Wörter · Docstring def set_city

- Markierung: –

````text
    """Switch the trip to another city and reset the place to its main station."""
````

**`utils/ui.py:342`** · Kat. 3 · 17 Wörter · Docstring def badge_html

- Markierung: –

````text
    """A small pill with text: dark text on a light tint (colour is never the only signal)."""
````

**`utils/ui.py:349`** · Kat. 3 · 10 Wörter · Docstring def facility_state

- Markierung: –

````text
    """'yes', 'no' or 'unknown' for one facility of one gym."""
````

**`utils/ui.py:357`** · Kat. 3 · 9 Wörter · Docstring def facility_chips

- Markierung: –

````text
    """HTML chips for all facilities: ✓ has it, ✗ doesn't, ? unknown."""
````

**`utils/ui.py:367`** · Kat. 3 · 12 Wörter · Docstring def facilities_text

- Markierung: –

````text
    """'Free weights · Sauna · …' for the facilities a gym is known to have."""
````

**`utils/ui.py:377`** · Kat. 3 · 8 Wörter · Docstring def chf

- Markierung: –

````text
    """Format a number as CHF, or '–' if missing."""
````

**`utils/ui.py:384`** · Kat. 3 · 9 Wörter · Docstring def footer

- Markierung: –

````text
    """Data credits shown at the bottom of every page."""
````

**`utils/ui.py:386–389`** · Kat. 5 · 38 Wörter · UI: caption()

- Markierung: veraltet/widersprüchlich? (Kursname "HSG Fundamentals of Computer Science" vs. README "Fundamentals and Methods of Computer Science")

````text
Prices and facilities from each gym's own website (4 and 6 Dec 2026, source link per gym). Map data © OpenStreetMap contributors, map tiles © CARTO. Travel times: transport.opendata.ch. HSG Fundamentals of Computer Science group project, built with AI assistance.
````

### Gruppe: Data/ML

#### `data/__init__.py` (1 Stellen, 6 Wörter)

**`data/__init__.py:1`** · Kat. 3 · 6 Wörter · Docstring Modul

- Markierung: –

````text
"""Data layer: database and API clients."""
````

#### `data/db.py` (18 Stellen, 476 Wörter)

_6 kurze Kommentare (35 Wörter) nur gezählt._

**`data/db.py:1–15`** · Kat. 3 · 101 Wörter · Docstring Modul

- Markierung: redundant mit README Z. 64 und about_and_model (Tabellenliste); veraltet/widersprüchlich? ("hand-collected prices" vs. README "collected with AI assistance")

````text
"""SQLite database layer for TrainAway. ALL SQL of the project lives here.

The pages and the model don't write SQL themselves, they call the functions
below, so the schema stays in one place.

Tables
    gyms         one row per gym: hand-collected prices + facilities from
                 data/gyms_prices.csv, plus derived features (ml/features.py)
    user_prices  prices submitted by app users through the "Add a price" form
    api_cache    raw JSON answers from external APIs, so the app keeps working
                 (and stays fast) when an API is slow or down
    meta         small key/value store (e.g. fingerprint of the loaded CSV)

The file trainaway.db is created automatically on first start.
"""
````

**`data/db.py:17–20`** · Kat. 2 · 19 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix)

````text
# Sources:
# sqlite3 usage follows the course unit "Databases" (FCS-BWL-07) and
# https://docs.python.org/3/library/sqlite3.html
# Built with Claude (Anthropic) AI assistance during development
````

**`data/db.py:43–44`** · Kat. 4 · 19 Wörter · Kommentarblock

- Markierung: –

````text
# Plausibility limits (CHF) for user submissions. They block typos like
# "7990" instead of "799" without rejecting real premium clubs.
````

**`data/db.py:56–61`** · Kat. 3 · 35 Wörter · Docstring def get_conn

- Markierung: lang

````text
    """Open a connection, commit on success, always close.

    A context manager (`with get_conn() as conn:`) guarantees the file is
    closed even if an error happens halfway, which avoids "database is
    locked" errors on Streamlit Cloud.
    """
````

**`data/db.py:62`** · Kat. 4 · 15 Wörter · Kommentarblock

- Markierung: –

````text
#timeout = 10: wait up to 10s if another user is writing at the same moment
````

**`data/db.py:72`** · Kat. 3 · 14 Wörter · Docstring def _csv_fingerprint

- Markierung: –

````text
    """MD5 of the CSV file, used to notice when the data file was edited."""
````

**`data/db.py:77–81`** · Kat. 3 · 39 Wörter · Docstring def init_db

- Markierung: –

````text
    """Create the tables (if missing) and (re)load the gym CSV if it changed.

    Safe to call on every app start: it does nothing when the database is
    already up to date. User submissions are never deleted by a reload.
    """
````

**`data/db.py:127`** · Kat. 3 · 10 Wörter · Docstring def load_gyms

- Markierung: –

````text
    """Return all gyms (optionally of one city) as a DataFrame."""
````

**`data/db.py:138`** · Kat. 3 · 14 Wörter · Docstring def get_gym

- Markierung: –

````text
    """Return one gym as a dict, or None if the id does not exist."""
````

**`data/db.py:147`** · Kat. 3 · 11 Wörter · Docstring def validate_price

- Markierung: –

````text
    """Return an error message if the price looks implausible, else None."""
````

**`data/db.py:150`** · Kat. 5 · 11 Wörter · UI: Fehlermeldung an Nutzer

- Markierung: –

````text
That looks unusual: we accept {low}–{high} CHF for this price type.
````

**`data/db.py:156–160`** · Kat. 3 · 31 Wörter · Docstring def add_user_price

- Markierung: –

````text
    """Store a price a user found. Returns the new row id.

    Parameters are passed with '?' placeholders, never pasted into the SQL
    string, which protects against SQL injection from the form fields.
    """
````

**`data/db.py:175`** · Kat. 3 · 10 Wörter · Docstring def load_user_prices

- Markierung: –

````text
    """Return user submissions joined with the gym name, newest first."""
````

**`data/db.py:189–195`** · Kat. 3 · 59 Wörter · Docstring def apply_user_prices

- Markierung: redundant mit README Z. 101–103, about_and_model Z. 25–28, `views/4_Add_a_Price.py`-Docstring

````text
    """Use user-submitted prices for gyms that publish no price at all.

    Rule: a submitted price never overrides a price with a source on the
    gym's website. It only fills in a gym where every price column is empty,
    using the newest submission of each price type. Such gyms get
    price_from_user = True so the app can label the price "user-submitted".
    """
````

**`data/db.py:213–218`** · Kat. 3 · 36 Wörter · Docstring def community_monthly_prices

- Markierung: –

````text
    """Monthly-equivalent price per gym computed from user submissions.

    Only the newest submission of each price type counts. The same rule as
    for published prices (ml/features.monthly_price) is applied, so community
    prices are comparable with the hand-collected ones.
    """
````

**`data/db.py:234–238`** · Kat. 3 · 39 Wörter · Docstring def cache_get

- Markierung: –

````text
    """Return a cached API answer, or None if missing or older than max_age.

    With max_age=None any age is accepted. That is what we use as a fallback
    when the live API fails: an old answer is better than none.
    """
````

**`data/db.py:253`** · Kat. 3 · 7 Wörter · Docstring def cache_put

- Markierung: –

````text
    """Store an API answer (any JSON-serialisable object)."""
````

**`data/db.py:262`** · Kat. 3 · 6 Wörter · Docstring def db_stats

- Markierung: veraltet (es gibt keine About-Seite mehr)

````text
    """Row counts for the About page."""
````

#### `data/osm_api.py` (5 Stellen, 185 Wörter)

_1 kurze Kommentare (7 Wörter) nur gezählt._

**`data/osm_api.py:1–11`** · Kat. 3 · 94 Wörter · Docstring Modul

- Markierung: lang; veraltet/widersprüchlich? ("Our hand-collected dataset only covers gyms whose prices we could check": Datensatz enthält 83 Gyms ohne Preis; "hand-collected" vs. AI-Erfassung)

````text
"""Client for OpenStreetMap's Overpass API: all gyms around a location.

Our hand-collected dataset only covers gyms whose prices we could check.
OpenStreetMap knows more fitness centres. On the map we show those extra
gyms as grey dots, so the user sees the full picture ("there are also these
gyms, but we have no prices for them").

Overpass is free and needs no key, but public servers are sometimes busy.
We therefore try two servers, cache answers in SQLite for 7 days, and fall
back to an older cached answer (or nothing) if both fail.
"""
````

**`data/osm_api.py:13–18`** · Kat. 2 · 26 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Overpass QL: https://wiki.openstreetmap.org/wiki/Overpass_API/Overpass_QL
# Tag used:    https://wiki.openstreetmap.org/wiki/Tag:leisure%3Dfitness_centre
# Data (c) OpenStreetMap contributors, ODbL.
````

**`data/osm_api.py:34`** · Kat. 3 · 11 Wörter · Docstring def _query

- Markierung: –

````text
    """Send an Overpass QL query to the first server that answers."""
````

**`data/osm_api.py:46–51`** · Kat. 3 · 38 Wörter · Docstring def gyms_around

- Markierung: –

````text
    """Return OSM fitness centres within radius_m of a point.

    Returns (gyms, status) where status is "live", "cache" or "unavailable",
    so the page can tell the user where the data came from.
    Each gym is {"name", "lat", "lon", "osm_id"}.
    """
````

**`data/osm_api.py:57–58`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: –

````text
# 'nwr' = nodes, ways and relations; 'out center' gives a single point
# for buildings drawn as areas.
````

#### `data/transport_api.py` (6 Stellen, 215 Wörter)

_2 kurze Kommentare (15 Wörter) nur gezählt._

**`data/transport_api.py:1–11`** · Kat. 3 · 74 Wörter · Docstring Modul

- Markierung: –

````text
"""Client for the Swiss public-transport API transport.opendata.ch.

Two uses in TrainAway:
  1. search_places("Zürich HB")  gives the coordinates of where the user stays
  2. travel_minutes(from, to)    gives the door-to-door public-transport time

The API is free and needs no key. Every answer is cached in SQLite
(data/db.py, table api_cache). If the API is unreachable, the functions
return None and the caller falls back to an estimate (utils/geo.py), so the
app never crashes because of the network.
"""
````

**`data/transport_api.py:13–19`** · Kat. 2 · 38 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# API documentation: https://transport.opendata.ch/docs.html
# Tested live on 4 Dec 2026: /v1/locations?query=Bern%20Bahnhof and
# /v1/connections?from=47.3769,8.5417&to=47.413208,8.552111 (coordinates are
# accepted directly; "duration" looks like "00d00:21:00" and includes walking).
````

**`data/transport_api.py:33`** · Kat. 3 · 12 Wörter · Docstring def _get_json

- Markierung: –

````text
    """GET a JSON endpoint; return None on any network or HTTP problem."""
````

**`data/transport_api.py:45`** · Kat. 3 · 8 Wörter · Docstring def parse_duration

- Markierung: –

````text
    """Convert the API's '00d00:21:00' format into minutes (21.0)."""
````

**`data/transport_api.py:57–61`** · Kat. 3 · 33 Wörter · Docstring def search_places

- Markierung: –

````text
    """Find stations/addresses matching a text, e.g. 'Bern Wankdorf'.

    Returns a list of {"name", "lat", "lon"}; empty if nothing found or the
    API is down. Note: the API calls latitude "x" and longitude "y".
    """
````

**`data/transport_api.py:83–89`** · Kat. 3 · 50 Wörter · Docstring def travel_minutes

- Markierung: –

````text
    """Fastest public-transport time (incl. walking) in minutes, or None.

    We ask for the next 3 connections and keep the shortest, because the very
    next departure can be a slow one. Results are cached for 7 days per
    rounded coordinate pair (rounding to ~100 m makes nearby starts share
    the cache).
    """
````

#### `ml/__init__.py` (1 Stellen, 7 Wörter)

**`ml/__init__.py:1`** · Kat. 3 · 7 Wörter · Docstring Modul

- Markierung: –

````text
"""Machine-learning code: features and the fair-price model."""
````

#### `ml/features.py` (8 Stellen, 274 Wörter)

_10 kurze Kommentare (55 Wörter) nur gezählt._

**`ml/features.py:1–6`** · Kat. 3 · 41 Wörter · Docstring Modul

- Markierung: –

````text
"""Turns the raw gym table into model-ready features and the price target.

Kept separate from the model file so that the database loader, the model and
the pages all derive features in exactly the same way (one definition = no
training/serving mismatch).
"""
````

**`ml/features.py:8–9`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`ml/features.py:25–27`** · Kat. 4 · 37 Wörter · Kommentarblock

- Markierung: veraltet ("Pool is left out (only 1 gym)": CSV hat 8 Gyms mit pool = 1)

````text
# One flag per facility instead of a "number of facilities" count: the
# count would be a sum of these same flags (collinear), which makes the
# Ridge coefficients impossible to read. Pool is left out (only 1 gym).
````

**`ml/features.py:42–50`** · Kat. 3 · 67 Wörter · Docstring def monthly_price

- Markierung: veraltet ("most common, 61 gyms": CSV hat 126 Gyms mit annual_chf; verweist auf nicht vorhandene `gyms_raw_NOTES.md`)

````text
    """Return the gym's monthly-equivalent price on a 12-month commitment.

    Gyms publish prices in different ways, so we pick ONE consistent
    definition for the target (as recommended in gyms_raw_NOTES.md):
      1. annual price / 12            (most common, 61 gyms)
      2. monthly rate on a 12-month contract
      3. flexible 1-month price        (last resort, slightly too high)
    The second value says which rule was used, so it is transparent in the app.
    """
````

**`ml/features.py:61–64`** · Kat. 3 · 24 Wörter · Docstring def enrich

- Markierung: –

````text
    """Add all derived columns (target + features) to the raw gym table.

    Called once when the CSV is loaded into SQLite. Returns a new DataFrame.
    """
````

**`ml/features.py:72–73`** · Kat. 4 · 22 Wörter · Kommentarblock

- Markierung: –

````text
# --- Brand: chain name, or the gym itself for independents -----------
# Used for GroupKFold, so the same chain is never in train AND test.
````

**`ml/features.py:77–79`** · Kat. 4 · 34 Wörter · Kommentarblock

- Markierung: (stimmt mit dem Code überein; die Doku-Stellen, die ein `*_known`-Modellfeature behaupten, widersprechen diesem Kommentar)

````text
# --- Facility flags: 1 = has it, 0 = gym's own list says no, blank = unknown.
# The model treats unknown like "not known to have" (fillna(0)). The
# *_known column keeps the difference so the pages can show ✓ / ✗ / ?.
````

**`ml/features.py:113–117`** · Kat. 3 · 35 Wörter · Docstring def competitors_within

- Markierung: –

````text
    """Count the OTHER gyms in our dataset within `radius_km` of each gym.

    Uses our own gym list (not a live OSM query), so the numbers stay the
    same even when the Overpass API is down.
    """
````

#### `ml/price_model.py` (18 Stellen, 581 Wörter)

_9 kurze Kommentare (50 Wörter) nur gezählt._

**`ml/price_model.py:1–30`** · Kat. 3 · 228 Wörter · Docstring Modul

- Markierung: lang; redundant mit `docs/about_and_model.md` (How we test it) und README ML-Abschnitt

````text
"""The "fair price" model: what SHOULD a gym cost per month, given what it offers?

Question answered
    Given a gym's location, facilities, opening hours and whether it is a
    chain, what monthly price would be typical? Comparing a gym's real price
    with this "fair price" tells the user whether it is good value.

Target (y)   monthly-equivalent price on a 12-month commitment, in CHF
             (real published prices, see ml/features.monthly_price).
Features (X) see ml/features.ALL_FEATURES.

Models compared (all inside scikit-learn pipelines, so pre-processing is
learned on the training folds only, so there is no data leakage):
    1. Baseline      : average price of the gym's city (every model must beat it)
    2. Ridge         : linear regression with L2 penalty; coefficients are
                       easy to explain ("a sauna adds ~X CHF/month")
    3. Random Forest : many decision trees; captures interactions and gives
                       feature importances

Evaluation
    Chains charge the same price everywhere (e.g. all 11 Activ Fitness studios
    in Zurich cost 799/yr). With a normal random K-fold split, other studios
    of the same chain sit in the training data and the model can simply
    "remember" the chain price - that would overstate accuracy. We therefore
    use GroupKFold with the BRAND as group: a chain is either completely in
    the training folds or completely in the test fold. The random K-fold
    result is also reported, to show how big that effect is.

Run from the project root:  python -m ml.price_model
"""
````

**`ml/price_model.py:32–38`** · Kat. 2 · 30 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# scikit-learn docs: Pipeline/ColumnTransformer
#   https://scikit-learn.org/stable/modules/compose.html
# GroupKFold: https://scikit-learn.org/stable/modules/cross_validation.html#group-k-fold
# Course reference: FCS-BWL-08 Data Science 1 (train/test split, baseline).
````

**`ml/price_model.py:63`** · Kat. 3 · 13 Wörter · Docstring def city_mean_baseline

- Markierung: –

````text
    """Baseline: predict the average price of the gym's city in the training folds."""
````

**`ml/price_model.py:73–77`** · Kat. 3 · 35 Wörter · Docstring def _preprocessor

- Markierung: –

````text
    """Impute + scale numbers, keep 0/1 flags as they are, one-hot the city.

    Binary flags are NOT scaled on purpose: then a Ridge coefficient for
    'has_sauna' reads directly as "CHF per month for having a sauna".
    """
````

**`ml/price_model.py:90`** · Kat. 3 · 6 Wörter · Docstring def build_models

- Markierung: (UI-Spinner in `views/4_Add_a_Price.py` sagt "Cross-validating three models", Baseline mitgezählt)

````text
    """Return the two candidate models (untrained)."""
````

**`ml/price_model.py:99–100`** · Kat. 4 · 17 Wörter · Kommentarblock

- Markierung: veraltet ("with ~70 rows": aktuell 157 Trainingszeilen laut `ml/metrics.json`)

````text
# Shallow trees + min 3 samples per leaf: with ~70 rows, deep
# trees would memorise individual gyms (overfitting).
````

**`ml/price_model.py:111–116`** · Kat. 3 · 45 Wörter · Docstring def training_data

- Markierung: –

````text
    """Select the rows the model learns from.

    * only gym types with open gym access (studios sell sessions, see constants)
    * only gyms with a known price. Published prices win; a price submitted by
      a user is used only for a gym that has no published price.
    """
````

**`ml/price_model.py:127`** · Kat. 3 · 8 Wörter · Docstring def _scores

- Markierung: –

````text
    """MAE, RMSE, R² and MAPE, rounded for display."""
````

**`ml/price_model.py:139–142`** · Kat. 3 · 20 Wörter · Docstring def evaluate_and_train

- Markierung: –

````text
    """Cross-validate all models, train the best one on all data, save both.

    Returns the metrics dict (also written to ml/metrics.json).
    """
````

**`ml/price_model.py:174–176`** · Kat. 4 · 34 Wörter · Kommentarblock

- Markierung: redundant mit Docstring `add_fair_prices` und Modul-Docstring

````text
# Fair price of each priced gym = prediction from the fold where its
# brand was NOT in the training data (out-of-fold). That is the honest
# answer to "what would a gym like this normally cost?".
````

**`ml/price_model.py:209`** · Kat. 3 · 7 Wörter · Docstring def _feature_names

- Markierung: –

````text
    """Readable names of the columns after pre-processing."""
````

**`ml/price_model.py:215`** · Kat. 3 · 9 Wörter · Docstring def _importances

- Markierung: –

````text
    """Random-forest importances, with the one-hot city columns added up."""
````

**`ml/price_model.py:224`** · Kat. 3 · 11 Wörter · Docstring def _ridge_coefficients

- Markierung: –

````text
    """Ridge coefficients in CHF/month (per 1 std. dev. for numeric features)."""
````

**`ml/price_model.py:231`** · Kat. 3 · 12 Wörter · Docstring def load_model

- Markierung: –

````text
    """Load the saved model bundle, or None if it was never trained."""
````

**`ml/price_model.py:239`** · Kat. 3 · 6 Wörter · Docstring def load_metrics

- Markierung: –

````text
    """Load ml/metrics.json, or None if missing."""
````

**`ml/price_model.py:247`** · Kat. 3 · 12 Wörter · Docstring def value_label

- Markierung: –

````text
    """Turn real vs. fair price into the badge shown in the app."""
````

**`ml/price_model.py:261–268`** · Kat. 3 · 53 Wörter · Docstring def add_fair_prices

- Markierung: –

````text
    """Add fair_price_chf, value_gap_pct and value_label columns to a gym table.

    * priced gyms: out-of-fold prediction from metrics.json (honest, see above)
    * gyms without a published price: prediction of the final model, shown
      as an estimate only
    * studios / martial arts (out of model scope), or gyms we know too
      little about: no fair price ("Not rated")
    """
````

**`ml/price_model.py:280–282`** · Kat. 4 · 35 Wörter · Kommentarblock

- Markierung: –

````text
# Estimate unpriced gyms only if we know something about them: a gym
# with no facility information and no location would be outside the
# data the model learned from, and its "estimate" would be a guess.
````

#### `data/gyms_prices.csv` (Freitext-Spalten, nicht in der Statistik)

- Kat. 6 (Rohdaten) · `price_notes`: 248 Zeilen, 3'110 Wörter (max. 42 pro Zeile), gemischt Deutsch/Englisch, z. B. "Kategorie 2 abo (98 studios); 799 prepaid/yr or 70/mo on 12-month contract; chip 10; no day pass published; Swiss Fit 1400/yr". Wird auf der Detailseite als "Notes:" angezeigt (`views/2_Gym_Details.py`).
- Kat. 6 (Rohdaten) · `facility_source`: 175 Zeilen, 1'568 Wörter (max. 22), z. B. "Studio page facility icons (activfitness.ch, 6 Dec 2026): Ausdauertraining;Dampfbad;…". Wird als "Facilities checked:" angezeigt.
- Markierung: keine Kürzung empfohlen (Quellenbelege); nur Hinweis, dass diese Texte sichtbar sind und deutsch-englisch gemischt.

#### `ml/metrics.json`

- Kat. 6 · 8 Wörter · Wert von `cv`, vom Code erzeugt. Markierung: –

````text
"cv": "GroupKFold(5) by brand; KFold(5) shown for comparison"
````

### Gruppe: Tests

#### `tests/test_core.py` (3 Stellen, 73 Wörter)

_6 kurze Kommentare (37 Wörter) nur gezählt._

**`tests/test_core.py:1–6`** · Kat. 6 · 44 Wörter · Docstring Modul

- Markierung: –

````text
"""Small automated tests for the pure logic (no Streamlit, no network).

Run from the project root:  python -m pytest -q
They check the calculations a grader is most likely to question: the cost
optimiser, the opening-hours parser, the price target and the badge rule.
"""
````

**`tests/test_core.py:8–9`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`tests/test_core.py:74`** · Kat. 6 · 15 Wörter · Docstring def test_facility_three_states

- Markierung: –

````text
    """1 = has it, 0 = the gym's list says no, blank = unknown (kept apart in *_known)."""
````

### Gruppe: Config

#### `.streamlit/config.toml` (4 Stellen, 59 Wörter)

**`.streamlit/config.toml:1–3`** · Kat. 6 · 28 Wörter · Kommentar

- Markierung: redundant mit `utils/constants.py` Z. 156–159

````text
# Light, calm theme (layout reworked with Claude on 2026-12-08).
# Same colours as THEME in utils/constants.py: light grey page, white cards,
# dark green-black text and one dark lake-blue accent.
````

**`.streamlit/config.toml:17`** · Kat. 6 · 11 Wörter · Kommentar

- Markierung: –

````text
# Inter from Google Fonts; utils/ui.py adds a system-font fallback in CSS.
````

**`.streamlit/config.toml:27`** · Kat. 6 · 12 Wörter · Kommentar

- Markierung: redundant mit `utils/ui.py` Z. 182–186 und `static/README.md`

````text
# Serves the static/ folder at app/static/ (used for the optional background photo).
````

**`.streamlit/config.toml:31`** · Kat. 6 · 8 Wörter · Inline-Kommentar

- Markierung: –

````text
toolbarMode = "minimal"   # no Deploy button or developer menu
````

#### `requirements.txt` (1 Stellen, 12 Wörter)

**`requirements.txt:1`** · Kat. 6 · 12 Wörter · Kommentar

- Markierung: –

````text
# Same versions as the local .venv (Python 3.13), so ml/model.pkl loads cleanly
````

## AI-note-Header im Überblick

**Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.** Die einzelnen Header stehen oben bei den Dateien (Kat. 2). Hier nur die Formate:

| Format der Zeile | Dateien |
|---|---|
| `# AI note: code drafted with Claude (Anthropic, claude.ai)` + `# from our project proposal and prompts.` | `views/0_Home.py`, `views/1_Find_a_Gym.py`, `views/2_Gym_Details.py`, `views/3_Compare.py`, `views/4_Add_a_Price.py`, `utils/charts.py`, `utils/cost_optimizer.py`, `utils/geo.py` (mit Datum „4-6 Dec 2026“), `utils/ui.py`, `data/osm_api.py`, `data/transport_api.py`, `ml/features.py`, `ml/price_model.py`, `tests/test_core.py` (14) |
| `# Built with Claude (Anthropic) AI assistance during development` (unter „Sources:“) | `data/db.py`, `utils/constants.py`, `utils/scoring.py` (3) |
| `# Build with Claude …` (Tippfehler) | `app.py` (1) |
| kein Header | `data/__init__.py`, `ml/__init__.py`, `utils/__init__.py` (je ein Docstring mit einer Zeile) |
| Zusatzzeilen „Layout reworked with Claude (Anthropic) on 2026-12-08: …“ | alle fünf `views/`, `utils/ui.py`, `utils/charts.py`; in `utils/constants.py` und `.streamlit/config.toml` als Kurzvariante |

Summe Kat. 2: 18 Header, 533 Wörter. Längster Header: `utils/ui.py` (57 Wörter), dann `utils/constants.py` (48), `views/0_Home.py` (45), `utils/charts.py` (44).

## Größte Kürzungskandidaten (nach Wortzahl und Redundanz)

Wörter = Summe der beteiligten Stellen laut Inventar. „Kern“ = die Stelle, die bei einer Zusammenlegung am ehesten bleibt (nur Hinweis, keine Entscheidung).

| # | Kandidat | Stellen | Wörter | Warum |
|---:|---|---|---:|---|
| 1 | **Zwei Shotlists für das Video** | `docs/video_script.md:1–20` (614), `docs/video_brief.md:23–37` (436) | 1'050 | Gleicher Ablauf zweimal, mit abweichenden Zeiten (Ziel 3:50 vs. 4:00; Demo 0:50–2:30 vs. 0:50–2:10). Einzelstelle `video_script.md` ist die längste im Repo. |
| 2 | **Modellbeschreibung fünffach** | README `105–133` (330), about_and_model `53–62` (109), `64–76` (121), `78–97` (278), `ml/price_model.py:1–30` (228) | 1'066 | Ziel, Features, Daten, GroupKFold-Begründung und dieselbe Ergebnistabelle stehen in README und about_and_model; Evaluation zusätzlich im Modul-Docstring. |
| 3 | **GenAI-Erklärung dreifach** | `docs/contributions_and_ai.md:22–51` (352), about_and_model `114–124` (117), README `144–153` (83) | 552 | Gleiche Aussagen (Datenerfassung mit Claude, Code-Drafts, „no price was invented“, Reflexion zur Evaluation). |
| 4 | **Datenquellen doppelt** | about_and_model `31–51` (298), README `82–92` (159) | 457 | Zwei Quellentabellen mit gleichem Inhalt; about_and_model zusätzlich „Known gaps“. |
| 5 | **Problemstellung fünffach** | `app.py:1–18` (149), `views/0_Home.py:1–16` (138), `docs/proposal.md:7–10` (134), README `1–15` (114), about_and_model `8–15` (80) | 615 | Der Problem-Absatz in `app.py` und `views/0_Home.py` ist fast wortgleich; ein Entry-Point-Docstring braucht ihn nicht. |
| 6 | **Q&A-Liste im Video-Brief** | `docs/video_brief.md:53–79` | 349 | Lang; enthält zwei sachliche Fehler (siehe W6, W20). |
| 7 | **Proposal** (nur falls das Team es nicht als Originaldokument belassen will) | `docs/proposal.md` gesamt, größte Stelle §3 `23–48` (405) | 1'267 | Historisch und an vielen Stellen überholt; README „what changed“ deckt die Abweichungen ab. |
| 8 | **Home-Seite: vier Erklärtexte übereinander** | `views/0_Home.py` Header `44–47` (49), Notiz `50–60` (56), Stat-Tiles `62–66` (23), Expander `154–168` (130) | 258 | Dieselbe Botschaft (Preise von Gym-Websites, mit Quelle, AI-gestützt) dreimal auf einer Seite; Werbeton in Header und Notiz. |
| 9 | **Kostenregel dreifach** | README `94–103` (135), about_and_model `17–29` (119), `utils/cost_optimizer.py:31–41` (104) | 358 | Sign-up-Fee-Regel und User-Preis-Regel jeweils vollständig erklärt. |
| 10 | **Contribution-Matrix doppelt** | `docs/contributions_and_ai.md:3–20` (173), about_and_model `100–112` (95) | 268 | Zwei Matrizen mit unterschiedlicher Struktur (eine mit Platzhaltern [Name], eine mit ✅). |
| 11 | **README „How the app is organised“** | README `50–80` | 208 | Dateibaum mit Beschreibungen, die die Modul-Docstrings wiederholen; teils veraltet (W13, W25). |
| 12 | **Value-Badge-Vorbehalt dreifach** | `views/2_Gym_Details.py:110–115` (69), `utils/constants.py:128–132` (60), about_and_model „Honest reading“ (anteilig) | 129+ | Gleiche Aussage „Hint, not a verdict“; die UI-Caption ist mit 69 Wörtern der längste sichtbare Einzeltext nach dem Home-Expander. |
| 13 | **Lange Modul-Docstrings in `data/`** | `data/db.py:1–15` (101), `data/osm_api.py:1–11` (94), `data/transport_api.py:1–11` (74) | 269 | Tabellenliste in db.py steht auch in README/about_and_model; osm_api erklärt Server-Fallback ausführlich. |
| 14 | **Bug-Historie in Kommentaren/Docstrings** | `utils/ui.py:315–321` (65), `views/3_Compare.py:32–36` (64), `views/2_Gym_Details.py:65–66` (26), `data/db.py:56–61` (35) | 190 | Erklären, welcher frühere Fehler behoben wurde, statt was der Code tut. |
| 15 | **Layout-Historie in AI-Headern und Find-Docstring** | Zusatzzeilen in 7 Headern, `views/1_Find_a_Gym.py:1–9` (72) | ~150 | Header: Kursregel, nur nach Rücksprache. Der Find-Docstring ist zudem veraltet (W15). |

Zusätzlich auffällig: „honest“/„Honest“ kommt 17-mal vor (README 2, about_and_model 3, contributions 3, proposal 2, video_brief 2, video_script 1, `ml/price_model.py` 2, `utils/constants.py` 1, `views/2_Gym_Details.py` 1, sichtbar in der App als „Honest accuracy:“).

## Inhaltliche Widersprüche zwischen Texten (bzw. Text vs. Code/Daten)

Geprüft gegen `data/gyms_prices.csv` und `ml/metrics.json` im erfassten Stand.

| # | Thema | Stelle A | Stelle B / Fakt | Befund |
|---:|---|---|---|---|
| W1 | Gyms ohne Preis | about_and_model `31–51`: „85 gyms publish no price“ | README/about: 248 Gyms, 165 mit Preis; CSV: 83 ohne Preis | **85 ist falsch, richtig 83.** |
| W2 | `*_known` als Modell-Feature | README `113–115` („also gets a `*_known` flag“), about_and_model `53–62` („Each facility flag also gets a known flag“) | `ml/features.py`: `ALL_FEATURES` enthält keine `*_known`-Spalte; Kommentar `ml/features.py:77–79`: *_known nur für die Anzeige | **Doku behauptet ein Feature, das das Modell nicht nutzt.** |
| W3 | Warum der Abstand zur Baseline schrumpfte | README `128–130`: „new regional brands whose prices the features cannot explain“ | about_and_model `78–97`: „most new gyms are studios of chains we already had“ | Zwei unterschiedliche Begründungen. |
| W4 | Wie die Preise erhoben wurden | „hand-collected“: `data/db.py:1–15`, `utils/constants.py:28–32`, `data/osm_api.py:1–11`, `views/4_Add_a_Price.py:80–81`, `docs/proposal.md` | „collected with AI assistance“: README, about_and_model, contributions, Home-Stat-Tile und Expander | Begriff im Code veraltet gegenüber der Doku. |
| W5 | Herkunft des fairen Preises | `views/2_Gym_Details.py:110–115`: „The fair price for this gym comes from a model that did not see its brand.“ | `ml/price_model.py:261–268`: Gyms ohne Preis bekommen die Vorhersage des finalen Modells (alle Marken gesehen) | Satz stimmt nur für Gyms mit Preis, wird aber für alle angezeigt. |
| W6 | Kieser und „ohne freie Gewichte“ | `docs/video_brief.md:53–79`: „Kieser Training (10 of 16)“; about_and_model: „free weights −31 CHF … Kieser is machine-only“ | Trainingsdaten: 12 Gyms ohne free_weights = 1, davon 10 Kieser. In der CSV hat kein Gym free_weights = 0, alle 12 sind „unbekannt“ (blank → 0) | „16“ falsch; der Koeffizient misst „nicht als vorhanden bekannt“, nicht „ohne“. |
| W7 | Anzahl Gyms mit Jahrespreis | `ml/features.py:42–50`: „annual price / 12 (most common, 61 gyms)“ | CSV: 126 Gyms mit `annual_chf` | Zahl vom 3-Städte-Stand. |
| W8 | Pool | `ml/features.py:25–27`: „Pool is left out (only 1 gym)“ | CSV: 8 Gyms mit pool = 1 | Zahl veraltet (Begründung „zu wenige“ hält evtl. noch). |
| W9 | Datenumfang im Modell-Kommentar | `ml/price_model.py:99–100`: „with ~70 rows“ | `ml/metrics.json`: `n_rows` 157 | Veraltet. |
| W10 | About-Seite | `data/db.py:262` („Row counts for the About page“), `ml/features.py:17` (Kurzkommentar „so the About page can explain them“) | `docs/about_and_model.md`: Inhalt „used to be on the app's About & model page“; keine About-Seite in `app.py` | Verweise auf eine entfernte Seite. |
| W11 | Datennotizen | about_and_model `31–51`, `ml/features.py:42–50`, `utils/constants.py:109–112` verweisen auf `data/gyms_raw_NOTES(.md)` | Datei nicht im Repo | Toter Verweis. |
| W12 | Kursname | `utils/ui.py:386–389` (Footer): „HSG Fundamentals of Computer Science“ | README `1–15`: „Fundamentals and Methods of Computer Science“ | Unterschiedlicher Name. |
| W13 | Name des Modell-Abschnitts | README `50–80` („Data & model“ panel), `docs/video_brief.md:23–37`, `views/4_Add_a_Price.py:80–81` | App-Überschrift: „What TrainAway knows right now“ (`views/4_Add_a_Price.py:82`) | Alter Name in Doku und Kommentar. |
| W14 | Compare-Button | „+ Compare“: `views/3_Compare.py:1–6`, `views/3_Compare.py:45`, `docs/video_script.md` | Button-Label in `views/1_Find_a_Gym.py`: „Compare“ (Icon „add“) | Label veraltet. |
| W15 | Find-Seite | `views/1_Find_a_Gym.py:1–9`: „List \| Map tabs“, „simplified on 6 Dec“, „light cards“ | Code: drei Tabs List \| Map \| Table; Layout am 8 Dec erneut umgebaut | Docstring veraltet. |
| W16 | Home-Hero | `docs/video_brief.md:23–37`: „Scroll slowly over the hero“ | `views/0_Home.py:18–24`: „header card instead of the hero block“ | Veraltet. |
| W17 | Zeitplan des Videos | `docs/video_brief.md`: Ziel 3:50, Demo 0:50–2:30, Modell 2:30–3:15, Team 3:15–3:45 | `docs/video_script.md`: Demo 0:50–2:10, Modell 2:10–3:20, Team 3:20–3:50 | Zwei Zeitpläne. |
| W18 | Owner in Datei-Headern | README `155–166`, Req. 6: „File headers (purpose, owner, AI note, sources)“ | Kein Header nennt einen Owner | Behauptung stimmt nicht. |
| W19 | „Jede Datei hat eine AI note“ | README `144–153`, `docs/contributions_and_ai.md` | 4 Dateien nutzen „Built/Build with …“, 3 `__init__.py` ohne Header (siehe Überblick oben) | Formulierung nur sinngemäß erfüllt. |
| W20 | Rolle von Value und Facilities im Ranking | `utils/constants.py:138–140`: „value badge is a tie-breaker“; `docs/video_brief.md:53–79`: „ranks the gyms by cost, travel time, value and the facilities you need“ | `RANK_WEIGHTS` value = 0.2 (kein Tie-Breaker); Facilities sind in `utils/scoring.py` ein Filter, kein Score-Anteil | Zwei ungenaue Beschreibungen. |
| W21 | Kartenkacheln | `utils/charts.py:8–14` (Header): „Map tiles: OpenStreetMap (no API key needed), via px.scatter_map“ | Code und Zusatzzeile im selben Header: `go.Scattermap`, Basemap carto-positron | Header widerspricht sich selbst. |
| W22 | Hintergrundfoto | `static/README.md`: „A calm photo with little detail works best (sky, mountains, fog)“ | README/`static/README.md`: aktuelles Foto „Modern gym with treadmills and large windows“ | Empfehlung passt nicht zur Wahl. |
| W23 | Anzahl Modelle | `ml/price_model.py:90`: „the two candidate models“ | Spinner `views/4_Add_a_Price.py`: „Cross-validating three models…“; video_brief: „Three models“ | Baseline mal mitgezählt, mal nicht. |
| W24 | Umfang des eigenen Datensatzes | `data/osm_api.py:1–11`: „Our hand-collected dataset only covers gyms whose prices we could check“ | CSV: 83 der 248 Gyms ohne Preis | Veraltet. |
| W25 | Inhalt von `docs/` | README `50–80`: „docs/ video script, contribution matrix and GenAI declaration“ | `docs/` enthält außerdem proposal, about_and_model, video_brief, review/, screenshots/ | Unvollständig. |
| W26 | Dünne Städte | README `105–133`: „Lugano (2) and Lucerne (6) are thin“ | about_and_model `31–51`: „Lugano (6 gyms) and Lucerne (12)“ | Beide Zahlen stimmen (Trainingszeilen vs. alle Gyms), sind aber nicht so bezeichnet und lesen sich als Widerspruch. |

**Geprüft und konsistent** (keine Aktion nötig): 248 Gyms / 165 mit Preis / 163 mit Monats- oder Jahrespreis; 157 Trainingszeilen, 32 Marken; MAE-Tabelle (21.0 / 20.3 / 21.6 und 19.4 / 14.6 / 11.1) und R²; „about 3 % better“ (3.2 %); „Random Forest 43 % better“ (42.7 %); Ablation ohne `is_chain` (20.5 / 20.9); Koeffizienten (−31 / −15 / −8) und Importances (0.40 / 0.12 / 0.10 / 0.09 / 0.08); „all 11 Activ Fitness studios in Zurich“; „12 tests“; „about 60 %“ unbekannt bei Sauna/Pool (62 % / 65 %); Erhebungsdaten 4 und 6 Dec 2026; „Thu 10 Dec 2026“ ist ein Donnerstag.
