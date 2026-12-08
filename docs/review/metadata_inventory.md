# Bestandsaufnahme: Metadaten und erklärende Texte (Grundlage für Aufgabe 3)

> Review-Hilfsdatei. **Vor dem Merge in `main` wieder löschen.** Hier wird nichts gekürzt oder umformuliert, nur erfasst und markiert.

- **Erfasster Stand:** Branch `review-fabian`, Commit `3ca0d907e992a54867a5c8da81e2cf58acfec018` (2026-12-08 18:58:57 UTC)
- **Update:** Neu erstellt nach Aufgabe 3 (Kürzung redundanter Texte und der Änderungshistorie, Commit `3ca0d90`). Texte, Zeilennummern, Wortzahlen und Markierungen entsprechen diesem Stand; was umgesetzt wurde, steht am Ende. Frühere Fassungen: `448c231` (erste Erfassung), `5b51e0d` (nach W1–W26).
- **Parallel laufende Sessions** (Textkorrekturen, Layout, Vorgängerprojekt-Verweise) können Zeilennummern und Texte inzwischen verändert haben. Vor dem Kürzen die Stelle per Suche nach dem Originaltext wiederfinden, nicht nur über die Zeilennummer.

## Kurzanleitung zum Lesen

- Jede Textstelle hat: `Datei:Zeile(n)` · Kategorie · Wortzahl · Art, darunter die Markierung und den Originaltext wörtlich.
- **Kategorien:** 1 = Markdown-/Textdokument (pro Abschnitt), 2 = AI-note-/Kopfkommentar, 3 = Docstring, 4 = Kommentarblock (ab 2 Zeilen) oder Einzelkommentar ab ~15 Wörtern, 5 = sichtbarer UI-Text (ab 6 Wörtern einzeln gelistet), 6 = sonstige Metadaten (Config-Kommentare, requirements, Testdatei-Docstrings).
- **Markierungen:** "lang" = deutlich ausführlicher als nötig · "redundant mit X" = gleicher Inhalt anderswo · "veraltet/widersprüchlich?" = passt nicht zum Code oder zu anderen Texten · "AI-typisch" = Werbesprache, Floskeln, Emojis, Eyebrow-Labels · leer = unauffällig. Zusätzlich vereinzelt "abweichendes Format" bei AI-Kopfkommentaren.
- **AI-note-Header (Kat. 2)** sind gesondert gekennzeichnet: **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- **Wortzahl:** Anzahl Leerzeichen-getrennter Tokens mit mindestens einem Buchstaben oder einer Ziffer, inklusive `#`/`"""`-freier Inhalte; Platzhalter wie `{trip.stay_days}` zählen als ein Wort. Markdown-Tabellen und Code-Beispiele in Doku-Abschnitten sind mitgezählt.
- **Kurze technische Kommentare** (1 Zeile, unter ~15 Wörtern) und **kurze UI-Strings** (unter 6 Wörtern: Buttons, Feldlabels, Seitentitel) sind nur gezählt (Spalten "kurz" in der Dateitabelle), nicht einzeln gelistet.
- Die Gliederung pro Datei folgt den Gruppen Doku, App/Views, Utils, Data/ML, Tests, Config. Am Ende: AI-Header-Überblick, Umsetzung von Aufgabe 3 und Status der Widersprüche.

## Gesamtstatistik

### Pro Kategorie (einzeln gelistete Stellen)

| Kat. | Beschreibung | Stellen | Wörter |
|---|---|---:|---:|
| 1 | Markdown-/Textdokument | 21 | 4'230 |
| 2 | AI-note-/Kopfkommentar | 18 | 379 |
| 3 | Docstring | 97 | 2'889 |
| 4 | Kommentarblock / langer Kommentar | 40 | 1'110 |
| 5 | Sichtbarer UI-Text | 60 | 1'132 |
| 6 | Sonstige Metadaten | 7 | 124 |
| | **Summe** | **243** | **9'864** |
| | Nur gezählt: kurze Kommentare | 98 | 718 |
| | Nur gezählt: kurze UI-Strings (inkl. Seitentitel) | 58 | 161 |

### Pro Datei

| Gruppe | Datei | Stellen | Wörter | davon Kat. 1/2/3/4/5/6 (Wörter) | kurze Kommentare (Anz./Wörter) | kurze UI-Strings (Anz./Wörter) |
|---|---|---:|---:|---|---|---|
| Doku | `README.md` | 10 | 1924 | 1924/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/video_brief.md` | 9 | 1569 | 1569/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `docs/video_script.md` | 1 | 620 | 620/0/0/0/0/0 | 0/0 | 0/0 |
| Doku | `static/README.md` | 1 | 117 | 117/0/0/0/0/0 | 0/0 | 0/0 |
| App/Views | `app.py` | 3 | 101 | 0/11/75/15/0/0 | 1/11 | 5/10 |
| App/Views | `views/0_Home.py` | 16 | 487 | 0/21/55/42/369/0 | 6/54 | 9/27 |
| App/Views | `views/1_Find_a_Gym.py` | 19 | 296 | 0/14/69/29/184/0 | 6/54 | 14/38 |
| App/Views | `views/2_Gym_Details.py` | 19 | 383 | 0/14/63/40/266/0 | 9/84 | 12/41 |
| App/Views | `views/3_Compare.py` | 7 | 179 | 0/14/48/64/53/0 | 1/12 | 2/7 |
| App/Views | `views/4_Add_a_Price.py` | 16 | 334 | 0/17/58/56/203/0 | 2/11 | 13/32 |
| Utils | `utils/__init__.py` | 1 | 6 | 0/0/6/0/0/0 | 0/0 | 0/0 |
| Utils | `utils/charts.py` | 17 | 343 | 0/32/224/87/0/0 | 7/44 | 0/0 |
| Utils | `utils/constants.py` | 16 | 531 | 0/25/57/449/0/0 | 12/63 | 0/0 |
| Utils | `utils/cost_optimizer.py` | 7 | 233 | 0/14/202/17/0/0 | 3/34 | 0/0 |
| Utils | `utils/geo.py` | 6 | 206 | 0/24/182/0/0/0 | 4/30 | 0/0 |
| Utils | `utils/scoring.py` | 3 | 83 | 0/17/66/0/0/0 | 8/90 | 0/0 |
| Utils | `utils/ui.py` | 27 | 558 | 0/35/398/79/46/0 | 5/33 | 3/6 |
| Data/ML | `data/__init__.py` | 1 | 6 | 0/0/6/0/0/0 | 0/0 | 0/0 |
| Data/ML | `data/db.py` | 18 | 486 | 0/19/422/34/11/0 | 6/35 | 0/0 |
| Data/ML | `data/osm_api.py` | 5 | 183 | 0/26/141/16/0/0 | 1/7 | 0/0 |
| Data/ML | `data/transport_api.py` | 6 | 215 | 0/38/177/0/0/0 | 2/15 | 0/0 |
| Data/ML | `ml/__init__.py` | 1 | 7 | 0/0/7/0/0/0 | 0/0 | 0/0 |
| Data/ML | `ml/features.py` | 8 | 274 | 0/14/163/97/0/0 | 10/54 | 0/0 |
| Data/ML | `ml/price_model.py` | 18 | 585 | 0/30/470/85/0/0 | 9/50 | 0/0 |
| Tests | `tests/test_core.py` | 3 | 73 | 0/14/0/0/0/59 | 6/37 | 0/0 |
| Config | `.streamlit/config.toml` | 4 | 53 | 0/0/0/0/0/53 | 0/0 | 0/0 |
| Config | `requirements.txt` | 1 | 12 | 0/0/0/0/0/12 | 0/0 | 0/0 |

### Pro Gruppe

| Gruppe | Stellen | Wörter | Anteil |
|---|---:|---:|---:|
| Doku | 21 | 4'230 | 43% |
| App/Views | 80 | 1'780 | 18% |
| Utils | 77 | 1'960 | 20% |
| Data/ML | 57 | 1'756 | 18% |
| Tests | 3 | 73 | 1% |
| Config | 5 | 65 | 1% |

### Markierungen

| Markierung | Stellen | Wörter |
|---|---:|---:|
| lang | 14 | 2'281 |
| redundant mit … | 26 | 2'665 |
| veraltet/widersprüchlich? | 1 | 146 |
| AI-typisch | 7 | 410 |
| abweichendes Format (AI-Header) | 4 | 72 |
| unauffällig (leer) | 198 | 5'339 |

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

#### `README.md` (10 Stellen, 1924 Wörter)

**`README.md:1–18`** · Kat. 1 · 137 Wörter · Abschnitt: TrainAway 🏋️

- Markierung: AI-typisch (Emoji im Titel)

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

A gym owner can use the fair-price view the other way round: to see whether their price is in line
with comparable gyms.

---
````

**`README.md:20–40`** · Kat. 1 · 134 Wörter · Abschnitt: Run it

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

**`README.md:42–73`** · Kat. 1 · 220 Wörter · Abschnitt: How the app is organised

- Markierung: –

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
````

**`README.md:75–92`** · Kat. 1 · 272 Wörter · Abschnitt: Data sources

- Markierung: –

````text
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
````

**`README.md:94–103`** · Kat. 1 · 135 Wörter · Abschnitt: How the cost for a stay is calculated

- Markierung: redundant mit `utils/cost_optimizer.py` (Docstring `access_options`; Code-Kommentar, bleibt)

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

**`README.md:105–149`** · Kat. 1 · 484 Wörter · Abschnitt: The machine-learning model (fair price)

- Markierung: (enthält jetzt die Inhalte aus dem gelöschten `docs/about_and_model.md`)

````text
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
````

**`README.md:151–158`** · Kat. 1 · 90 Wörter · Abschnitt: Interface

- Markierung: AI-typisch (Design-Beschreibung "Light, calm theme"); redundant mit `static/README.md` (Foto-Credit)

````text
## Interface

Light, calm theme: a menu bar with rounded menu items at the top, a white
header card on every page, small stat tiles, one dark blue accent colour and Inter as the only font.
A personal note on the home page, clickable city chart, stay-length presets, a "quick answer" card,
sortable results as cards in a 3-column grid with facility chips, and a cost-vs-stay-length curve on
each gym page. Map basemap: CARTO Positron. Background photo: "Modern gym with treadmills and large windows" by
Aalo Lens on [Unsplash](https://unsplash.com/photos/uYnHRrm63uo) (Unsplash License).
````

**`README.md:160–174`** · Kat. 1 · 146 Wörter · Abschnitt: Contribution matrix

- Markierung: veraltet/offen (Platzhalter "[Name]" noch nicht ausgefüllt)

````text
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
````

**`README.md:176–191`** · Kat. 1 · 178 Wörter · Abschnitt: Use of AI

- Markierung: –

````text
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
````

**`README.md:193–204`** · Kat. 1 · 128 Wörter · Abschnitt: Requirement checklist (course brief)

- Markierung: –

````text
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
````

#### `docs/video_brief.md` (9 Stellen, 1569 Wörter)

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

**`docs/video_brief.md:23–37`** · Kat. 1 · 439 Wörter · Abschnitt: Shot list (target 3:50)

- Markierung: lang; redundant mit `docs/video_script.md` (zweite Shotlist; abweichende Zeitpläne bewusst belassen)

````text
## Shot list (target 3:50)

| Time | Who speaks | Screen and what to click | What to say (in your own words) |
|---|---|---|---|
| 0:00–0:30 | [Member A] | **Home**. Scroll slowly over the header card and the "Plan your stay" box. | The problem. You are in Zürich for six weeks and want to train. Gyms publish prices in different ways (day pass, 10-entry card, month, 12-month contract). TrainAway answers two questions: which gym and pass is cheapest for *this* stay, and is the price fair for what the gym offers? |
| 0:30–0:50 | [Member A] | **Home**. Click a city on the city chart. | The data. 248 gyms in Switzerland's ten largest cities, from OpenStreetMap. Prices come from each gym's own website and were collected with AI help, each with its source link. Everything sits in a SQLite database. Live travel times come from the transport.opendata.ch API. |
| 0:50–1:40 | [Member B] | **Find a gym**. Pick Zürich, set the location near ETH, 42 days, 3 sessions a week, "Must have" Free weights. Open "More filters" and set the budget to 300. Click **Find my gym**. | You tell the app where you stay, how long and how often you train. It compares every pass at every gym for the whole stay. Point at the top card: for six weeks, monthly passes beat a 12-month contract. |
| 1:40–2:00 | [Member B] | **Map** tab, then **Get live public-transport times**. | Green means cheaper than the model expects, red means more expensive. The travel times are now real public-transport times. |
| 2:00–2:20 | [Member C] | Click **Details** on one gym. Show the cost chart and the source link. | All options for this stay in one chart, plus where each price comes from. |
| 2:20–2:30 | [Member C] | (Optional, cut if over time.) Click **Compare** on two gyms. | Two gyms side by side. |
| 2:30–3:15 | [Member D] | On the Details page: **How fair is this price?** Then **Add a price**: submit one example price, scroll to **What TrainAway knows right now** and click **Retrain model**. | The model, see "Key numbers" below. Users can add prices because no API publishes them. A new price is validated, stored, used right away for gyms without a price, and the model can be retrained on it. |
| 3:15–3:45 | [Member E] | Slide or screen with the **contribution matrix** (README), then the **list of aids** slide. | Who did what. AI (Claude) was used as an aid: it helped collect the prices and drafted code, which is cited in every file. Reflection: it saved the most time on boilerplate and data collection, and needed the most checking on the model evaluation. |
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
- On a normal random split, Ridge reaches MAE 14.6 and the Random Forest 11.1. That looks better, but it overstates the accuracy (see Q&A).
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

**`docs/video_brief.md:53–79`** · Kat. 1 · 358 Wörter · Abschnitt: Likely Q&A questions

- Markierung: lang

````text
## Likely Q&A questions

Everyone should be able to answer these. Split them so each person owns two or three.

**Why is the model only 3 % better than the baseline?**
We test it on chains it has never seen, which is the hard and realistic case. Prices depend a lot on brand strategy, which our features don't capture. We say so openly. The fair price is a hint, not a verdict.

**Why GroupKFold by brand instead of a random split?**
A chain charges the same price in every branch. With a random split, other branches of the same chain sit in the training data, so the model just remembers the price. That's why the random split looks better (MAE 14.6 instead of 20.3).

**Your biggest coefficient says gyms not known to have free weights cost 31 CHF more. Why?**
Of the 12 such gyms in the training data, 10 are Kieser Training, an expensive machine-only concept. The coefficient picks up the brand, not the equipment. It's a good example of why you should read coefficients carefully.

**How does the cost calculation work?**
For each gym, every pass type is priced for the whole stay. The sign-up fee is added only to monthly-billed options. The app then picks the cheapest option per gym, drops gyms without the facilities you need and ranks the rest by cost, travel time and value.

**Where does the data come from, and how do you know it is correct?**
From each gym's own website, collected with AI help on 4 and 6 Dec 2026, with the source link stored for every price. Unknown facilities stay unknown rather than guessed. Users can add missing prices.

**What happens if the API is down?**
Travel times fall back to an estimate based on straight-line distance, and API answers are cached in SQLite.

**What would you improve next?**
More complete facility data (sauna and pool are unknown for about 60 % of gyms), more gyms in Lugano and Lucerne, and deploying the app online.

**What did the AI do, and what did you do?**
Answer from the contribution matrix. Every member should be able to explain the part they own.
````

**`docs/video_brief.md:81–99`** · Kat. 1 · 243 Wörter · Abschnitt: Notes for the reflection on the development process

- Markierung: (neu: Entwicklungsprozess aus README/about_and_model hierher verschoben, nur für das Video)

````text
## Notes for the reflection on the development process

Not in the README on purpose (the submission describes the final state); use these in the video.

- **Scope grew:** the proposal (4 Dec) planned 2–3 cities and about 100–150 gyms collected by hand
  by the team. We ended with 248 gyms in 10 cities, collected with AI assistance and spot-checked.
- **Evaluation changed:** grouped cross-validation by brand was added as the main test once we saw
  that chains charge the same price everywhere and a random split overstated the accuracy.
- **Model gap shrank with more data:** on the first 3-city dataset (71 gyms) Ridge was 13 % better
  than the baseline; with 7 more cities (157 gyms) only about 3 %. Most new gyms are studios of chains
  we already had, so they add little about unseen brands. More independent gyms would help more.
- **Feature design:** the planned "number of facilities" feature was dropped because it is the sum of
  the facility flags (collinear). On the 3-city data, the unseen-brand error went from about 21 to
  19 CHF. Each facility now has three states (yes / no / unknown).
- **Facility data:** every chain studio was re-checked on 6 Dec; independents often list nothing.
- **Not built:** climbing as a facility (too few gyms publish it) and user ratings (only prices can
  be submitted).
- **Layout:** after a review, the app was moved to a light theme with a top menu, header cards and
  result cards (8 Dec), and redundant texts were cut.
````

**`docs/video_brief.md:101–109`** · Kat. 1 · 69 Wörter · Abschnitt: Before uploading

- Markierung: –

````text
## Before uploading

- Fill in the names in the contribution matrix in `README.md`.
- The source-code zip needs the code, `data/`, `ml/`, `static/`, `.streamlit/`, `requirements.txt` and
  `README.md`. These team notes (`docs/video_brief.md`, `docs/video_script.md`) and `docs/review/`
  are not part of the submission.
- Sign the declaration of authorship (one for the group).
- Check the video length (≤ 4:00) and that every voice is a real one.
- Upload the video, `TrainAway.zip` and the declaration to Canvas.
````

#### `docs/video_script.md` (1 Stellen, 620 Wörter)

**`docs/video_script.md:1–20`** · Kat. 1 · 620 Wörter · Abschnitt: Video script and shot list (max. 4:00)

- Markierung: lang (längste Einzelstelle im Repo); redundant mit `docs/video_brief.md` Shotlist

````text
# Video script and shot list (max. 4:00)

Record the screen with the app running (`streamlit run app.py`), browser at about 125 % zoom.
The voice-over must be your own voice. Times are targets; keep the total under 4:00.

| Time | Screen | Voice-over (say it in your own words) |
|---|---|---|
| **0:00–0:30** Problem | Home page | "Imagine you start an internship in Zürich for six weeks. You want to keep training, but every gym publishes prices differently: day passes, 10-entry cards, monthly passes, 12-month contracts. Most people either sign a year-long contract they don't need or spend an evening comparing websites. TrainAway answers two questions: which gym and which pass is cheapest for *my* stay, and is that gym's price actually fair for what it offers?" |
| **0:30–0:50** Data | Find page + README (Data sources) | "Our data: 248 gyms in Switzerland's ten largest cities from OpenStreetMap, with prices collected from each gym's own website (with AI help), every one with its source link. Everything is stored in a SQLite database. Live travel times come from the transport.opendata.ch API." |
| **0:50–2:10** Demo | Find a gym | Set: Zürich, staying near ETH, 42 days, 3 sessions/week, must have *Free weights*, budget 300. "You tell the app where you stay, how long, how often you train and what you need." Show the ranked list: "For 18 sessions in six weeks it compares every option at every gym: here two monthly passes beat a 12-month contract by several hundred francs." Click **Get live public-transport times**: "These are now real public-transport times." Point at the map colours: "Green means cheaper than our model expects, red means more expensive." Click **Compare** on two gyms, then **Details** on one. |
| | Gym details | "Here are all options for this stay in one chart, the real price next to the fair price from our model, and the source of every price." |
| | Compare | "And two or three gyms side by side." |
| | Add a price | "No API publishes gym prices, so users can add a price they found. It's validated and stored in the database. For a gym with no published price it counts in the ranking right away, marked as user-submitted, and the model can be retrained on it." Submit one example price. |
| **2:10–3:20** ML model | Gym details → "How fair is this price?", then Add a price → "What TrainAway knows right now" (press Retrain) | "Our own model predicts a fair monthly price from location, competition, opening hours, facilities and whether the gym is a chain. We compare a city-average baseline, Ridge regression and a Random Forest." Show the results table: "Important: chains charge the same price everywhere, so a random split lets the model just memorise chain prices. We therefore test on brands the model has never seen. There, Ridge beats the baseline by only about 3 percent. On a random split the models look much better, but that overstates the accuracy." Show the coefficients: "Chains are about 15 francs a month cheaper, 24/7 gyms about 8. Our biggest limitation is incomplete facility data, which is the next thing we'd improve." |
| **3:20–3:50** Team & AI | README (Contribution matrix) | Show the contribution matrix. "This is who did what in our team. We used Claude as an aid: it helped collect the prices from websites, every price with its source, and drafted code, which is cited in every source file. The AI was most useful for boilerplate and data collection; it needed the most supervision on the model evaluation." |
| **3:50–4:00** Close | Home page | "TrainAway: keep training while you travel, without overpaying. Thank you." |

**Tips:** do one dry run with a timer; cut the Compare step first if you are over time. Make sure
the live travel-time button works on your network before recording (if not, the app shows
estimates, and you can say so).
````

#### `static/README.md` (1 Stellen, 117 Wörter)

**`static/README.md:1–16`** · Kat. 1 · 117 Wörter · Abschnitt: Background photo (optional)

- Markierung: redundant mit `utils/ui.py` Z. 182–186, `.streamlit/config.toml` Z. 27 und README "Interface" (Credit)

````text
# Background photo (optional)

Put one picture here named `background.jpg` (or `.jpeg`, `.png`, `.webp`).
The app shows it behind every page, under a light veil so text stays readable.
Without a file the page simply stays light grey.

- Size: about 1920 px wide, JPG or WebP, ideally under 500 KB (it loads on every visit).
- A calm photo with little detail works best, so text on top stays readable.
- Use a picture you may use (own photo, or Unsplash / Pexels licence) and name its
  source in the README credits.

Code: `_background_css()` in `utils/ui.py`; serving is switched on in
`.streamlit/config.toml` (`enableStaticServing = true`).

Current photo: "Modern gym with treadmills and large windows" by Aalo Lens on Unsplash
(Unsplash License): https://unsplash.com/photos/uYnHRrm63uo
````

### Gruppe: App/Views

#### `app.py` (3 Stellen, 101 Wörter)

_1 kurze Kommentare (11 Wörter) nur gezählt; 5 kurze UI-Strings (10 Wörter) nur gezählt._

**`app.py:1–9`** · Kat. 3 · 75 Wörter · Docstring Modul

- Markierung: –

````text
"""TrainAway: find the best-value gym for a short stay in a Swiss city.

Entry point of the Streamlit app. Run it with:   streamlit run app.py

This file only defines the navigation (which pages exist, their titles and
icons) and then runs the page the user selected. Each page is a file in
views/ and contains only display code; the logic lives in data/, ml/ and
utils/. The problem and the approach are described in README.md.
"""
````

**`app.py:11–13`** · Kat. 2 · 11 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix)

````text
# Sources:
# st.navigation: https://docs.streamlit.io/develop/api-reference/navigation/st.navigation
# Built with Claude (Anthropic) AI assistance during development
````

**`app.py:18–23`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 18: st.Page title: Home
Z. 19: st.Page title: Find a gym
Z. 20: st.Page title: Compare
Z. 21: st.Page title: Add a price
Z. 23: st.Page title: Gym details
````

**`app.py:22`** · Kat. 4 · 15 Wörter · Kommentarblock

- Markierung: –

````text
# hidden = not in the menu; you only reach it by clicking "Details" on a gym
````

#### `views/0_Home.py` (16 Stellen, 487 Wörter)

_6 kurze Kommentare (54 Wörter) nur gezählt; 9 kurze UI-Strings (27 Wörter) nur gezählt._

**`views/0_Home.py:1–7`** · Kat. 3 · 55 Wörter · Docstring Modul

- Markierung: –

````text
"""Home page of TrainAway: a personal intro, a city picker and a 10-second estimate.

Interactive parts on this page
    * city pills and a clickable price chart, both set the city for the trip
    * stay presets (weekend / 2 weeks / ...) that fill in the trip settings
    * an instant "cheapest option in this city for your stay" answer
"""
````

**`views/0_Home.py:9–13`** · Kat. 2 · 21 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly selection events in Streamlit:
# https://docs.streamlit.io/develop/api-reference/charts/st.plotly_chart
````

**`views/0_Home.py:26`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 26: setup_page → Browser-Tab: Home · TrainAway
````

**`views/0_Home.py:33–36`** · Kat. 5 · 49 Wörter · UI: page_header()

- Markierung: lang; AI-typisch (Slogan-Titel, Ich-Form "I'll work out", "actually fair")

````text
New city, same routine. Without overpaying for it.
Tell me how long you're in town and how often you want to train. I'll work out which gym, and which pass, costs you the least, how far it is from where you sleep, and whether the price is actually fair.
````

**`views/0_Home.py:39–49`** · Kat. 5 · 56 Wörter · UI: markdown()

- Markierung: AI-typisch (Werbeton: "Gym websites love 12-month contracts", "the calculator we'd want to use ourselves"); redundant mit Header-Unterzeile und Expander "How TrainAway works"

````text
<div class="ta-note">
<b>Why we built this.</b> Gym websites love 12-month contracts and tuck their short-stay
prices away. If you're only in town for a few weeks, that is exactly the number you need.
So we collected every price from the gyms' own websites, with its source, and built the
calculator we'd want to use ourselves.
</div>
````

**`views/0_Home.py:51–55`** · Kat. 5 · 23 Wörter · UI: stat_tiles()

- Markierung: lang (Tile-Label mit 9 Wörtern); redundant mit Expander "How TrainAway works" (AI-Erfassung, Spot-Check)

````text
gyms in the 10 biggest Swiss cities
with a monthly or annual price, collected with AI assistance and spot-checked
prices added by users
````

**`views/0_Home.py:70–71`** · Kat. 4 · 23 Wörter · Kommentarblock

- Markierung: –

````text
# Apply a preset only at the moment it is clicked, so typing a custom
# number afterwards is not overwritten on the next rerun.
````

**`views/0_Home.py:85–86`** · Kat. 4 · 19 Wörter · Kommentarblock

- Markierung: –

````text
# 2) Instant answer for the chosen city
# Same trip, but without budget / travel / facility filters: the plain cheapest price.
````

**`views/0_Home.py:89`** · Kat. 5 · 7 Wörter · UI: section()

- Markierung: –

````text
The cheapest way to train in {city_label(trip.city)}
````

**`views/0_Home.py:92`** · Kat. 5 · 10 Wörter · UI: write()

- Markierung: –

````text
No gym with a published price in this city yet.
````

**`views/0_Home.py:96–102`** · Kat. 5 · 20 Wörter · UI: markdown()

- Markierung: –

````text
For **{trip.stay_days} days** and **{trip.sessions} sessions**: **{cheapest['name']}** with *{cheapest['best_option'].lower()}*, **{chf(cheapest['total_cost_chf'])}** in total (about {chf(cheapest['total_cost_chf'] / max(trip.sessions, 1), 2)} per session). &nbsp;{badge_html(cheapest['value_label'])}
````

**`views/0_Home.py:103`** · Kat. 5 · 10 Wörter · UI: caption()

- Markierung: –

````text
Travel time, facilities and budget come on the next page.
````

**`views/0_Home.py:105–106`** · Kat. 5 · 11 Wörter · UI: metric()

- Markierung: –

````text
A typical gym here would cost you
you save {chf(median - cheapest['total_cost_chf'])}
````

**`views/0_Home.py:109–110`** · Kat. 5 · 24 Wörter · UI: section()

- Markierung: AI-typisch (zugespitzter Titel)

````text
Gyms in {city_label(trip.city)} cheaper than they should be
Real monthly price clearly below the fair price our model predicts for a gym like it.
````

**`views/0_Home.py:114`** · Kat. 5 · 13 Wörter · UI: caption()

- Markierung: –

````text
No gym in this city is clearly below its fair price right now.
````

**`views/0_Home.py:130–131`** · Kat. 5 · 16 Wörter · UI: section()

- Markierung: –

````text
What a month of gym costs, city by city
Click a city to switch to it.
````

**`views/0_Home.py:143–157`** · Kat. 5 · 130 Wörter · UI: markdown()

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

#### `views/1_Find_a_Gym.py` (19 Stellen, 296 Wörter)

_6 kurze Kommentare (54 Wörter) nur gezählt; 14 kurze UI-Strings (38 Wörter) nur gezählt._

**`views/1_Find_a_Gym.py:1–9`** · Kat. 3 · 69 Wörter · Docstring Modul

- Markierung: –

````text
"""Find page: the user describes their stay and gets a ranked list + map.

Layout: a short form with the basics and one big "Find my gym" button;
budget, travel time and estimates sit under "More filters". Results use the
full width, with List | Map | Table tabs, and result cards that open the
details page.
All logic is in utils/scoring.py and utils/cost_optimizer.py; this page
only collects inputs and displays results.
"""
````

**`views/1_Find_a_Gym.py:11–12`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`views/1_Find_a_Gym.py:24`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 24: setup_page → Browser-Tab: Find a gym · TrainAway
````

**`views/1_Find_a_Gym.py:30–31`** · Kat. 5 · 18 Wörter · UI: page_header()

- Markierung: AI-typisch (Ich-Form "I'll find")

````text
Where will you train?
Tell me about your stay. I'll find the cheapest way to train near you.
````

**`views/1_Find_a_Gym.py:51–52`** · Kat. 5 · 11 Wörter · UI: text_input()

- Markierung: –

````text
Address, hotel area or stop
e.g. Zürich Hardplatz or Bern Bärenplatz
````

**`views/1_Find_a_Gym.py:61–62`** · Kat. 5 · 16 Wörter · UI: warning()

- Markierung: –

````text
No match found, or the place search is unreachable right now. Use 'Pick a place' instead.
````

**`views/1_Find_a_Gym.py:76–80`** · Kat. 5 · 23 Wörter · UI: trip_widget()

- Markierung: –

````text
Must have
Only gyms known to offer this. Where a gym doesn't say, we don't guess, so this can hide some good gyms.
````

**`views/1_Find_a_Gym.py:83`** · Kat. 5 · 6 Wörter · UI: expander()

- Markierung: –

````text
More filters: budget, travel time, estimates
````

**`views/1_Find_a_Gym.py:85–86`** · Kat. 5 · 6 Wörter · UI: trip_widget()

- Markierung: –

````text
Budget for the whole stay (CHF)
````

**`views/1_Find_a_Gym.py:89–90`** · Kat. 5 · 7 Wörter · UI: trip_widget()

- Markierung: –

````text
Include gyms without published prices (model estimate)
````

**`views/1_Find_a_Gym.py:92`** · Kat. 5 · 7 Wörter · UI: caption()

- Markierung: –

````text
{trip.sessions} sessions in {trip.stay_days} days, from {trip.place_name}.
````

**`views/1_Find_a_Gym.py:109–110`** · Kat. 5 · 21 Wörter · UI: warning()

- Markierung: –

````text
No gym matches all your filters. Try a higher budget, a longer travel time or fewer required facilities (under More filters).
````

**`views/1_Find_a_Gym.py:116–118`** · Kat. 5 · 13 Wörter · UI: segmented_control()

- Markierung: redundant mit Caption Z. 205–206 und `utils/constants.py` Z. 138–141

````text
Sort by
Best match = 50 % cost, 30 % travel time, 20 % value for money.
````

**`views/1_Find_a_Gym.py:161–162`** · Kat. 4 · 29 Wörter · Kommentarblock

- Markierung: –

````text
# Live travel times: one API call per gym, so only for the top results and
# only when the user asks (keeps the page fast and the API load small).
````

**`views/1_Find_a_Gym.py:163–164`** · Kat. 5 · 8 Wörter · UI: button()

- Markierung: –

````text
Get live public-transport times for the top {LIVE_TRAVEL_TOP_N}
````

**`views/1_Find_a_Gym.py:172`** · Kat. 5 · 11 Wörter · UI: warning()

- Markierung: –

````text
The timetable API did not answer. Showing estimated travel times instead.
````

**`views/1_Find_a_Gym.py:178`** · Kat. 5 · 9 Wörter · UI: toggle()

- Markierung: –

````text
Also show other gyms from OpenStreetMap (no price data)
````

**`views/1_Find_a_Gym.py:185`** · Kat. 5 · 8 Wörter · UI: caption()

- Markierung: –

````text
OpenStreetMap (Overpass API) is not reachable right now.
````

**`views/1_Find_a_Gym.py:187`** · Kat. 5 · 6 Wörter · UI: caption()

- Markierung: –

````text
{len(extra)} extra gyms from OpenStreetMap ({status}).
````

**`views/1_Find_a_Gym.py:203–204`** · Kat. 5 · 14 Wörter · UI: caption()

- Markierung: redundant mit Sort-by-Tooltip Z. 118–120

````text
Ranking score = 50 % cost, 30 % travel time, 20 % value for money (weights in utils/constants.py).
````

#### `views/2_Gym_Details.py` (19 Stellen, 383 Wörter)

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

**`views/2_Gym_Details.py:9–10`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`views/2_Gym_Details.py:23`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 23: setup_page → Browser-Tab: Gym details · TrainAway
````

**`views/2_Gym_Details.py:30`** · Kat. 5 · 14 Wörter · UI: page_header()

- Markierung: –

````text
Look closer
Every access option for your stay, the fair price and the sources.
````

**`views/2_Gym_Details.py:54`** · Kat. 5 · 6 Wörter · UI: section()

- Markierung: –

````text
What your stay would cost here
````

**`views/2_Gym_Details.py:55–56`** · Kat. 4 · 24 Wörter · Kommentarblock

- Markierung: –

````text
# A local slider: play with the stay length without going back to Find.
# It writes to the shared trip, so the other pages follow.
````

**`views/2_Gym_Details.py:57–58`** · Kat. 5 · 11 Wörter · UI: trip_widget()

- Markierung: –

````text
Days in town
Drag to see when another pass becomes cheaper.
````

**`views/2_Gym_Details.py:59–60`** · Kat. 5 · 9 Wörter · UI: caption()

- Markierung: –

````text
{trip.stay_days} days at {trip.sessions_per_week} sessions a week = {trip.sessions} sessions.
````

**`views/2_Gym_Details.py:63`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: –

````text
# Answer first, then chart and table in full width, so the table is not cut off.
````

**`views/2_Gym_Details.py:65–66`** · Kat. 5 · 11 Wörter · UI: success()

- Markierung: –

````text
**Cheapest: {best['option']}**  
{chf(best['total_chf'])} in total ({best['detail']}), i.e. {chf(best['per_session_chf'], 2)} per session.
````

**`views/2_Gym_Details.py:82`** · Kat. 5 · 17 Wörter · UI: warning()

- Markierung: –

````text
No price information for this gym yet. Found one? Add it on the 'Add a price' page.
````

**`views/2_Gym_Details.py:85–87`** · Kat. 5 · 32 Wörter · UI: section()

- Markierung: redundant mit README Z. 109–110 (Feature-Liste)

````text
How fair is this price?
A regression model predicts what a gym like this one usually costs per month, from its location, competition, opening hours, facilities and whether it is a chain.
````

**`views/2_Gym_Details.py:91`** · Kat. 5 · 6 Wörter · UI: metric()

- Markierung: –

````text
Fair price predicted by our model
````

**`views/2_Gym_Details.py:94–95`** · Kat. 5 · 7 Wörter · UI: metric()

- Markierung: –

````text
Value for money
{gym['value_gap_pct']} % vs. fair price
````

**`views/2_Gym_Details.py:98–99`** · Kat. 5 · 22 Wörter · UI: info()

- Markierung: –

````text
This is a studio / martial-arts school that sells sessions rather than open gym access, so our fair-price model does not cover it.
````

**`views/2_Gym_Details.py:101–102`** · Kat. 5 · 28 Wörter · UI: info()

- Markierung: –

````text
This gym publishes no price. The fair price is the model's estimate of what a gym like this usually costs, so treat it as a rough guide only.
````

**`views/2_Gym_Details.py:107–113`** · Kat. 5 · 72 Wörter · UI: caption()

- Markierung: lang; redundant mit `utils/constants.py` Z. 125–129 (Value-Badge-Vorbehalt)

````text
Accuracy: on gym brands it has never seen, the model is off by about ±{model_mae} CHF/month on average, only a little better than simply using the city average (±{base_mae}). So the badge is a hint, not a verdict: Good value = more than {VALUE_THRESHOLD} below the fair price, Pricey = more than {VALUE_THRESHOLD} above. For gyms with a published price, the fair price comes from a model that did not see the gym's brand.
````

**`views/2_Gym_Details.py:125–126`** · Kat. 5 · 8 Wörter · UI: markdown()

- Markierung: –

````text
**From {trip.place_name}:** {d} km, about {estimate_travel_min(d)} min (estimate)
````

**`views/2_Gym_Details.py:136–137`** · Kat. 5 · 15 Wörter · UI: markdown()

- Markierung: –

````text
**Price used:** submitted by a user (this gym publishes no price). See the submissions below.
````

**`views/2_Gym_Details.py:147–148`** · Kat. 5 · 8 Wörter · UI: page_link()

- Markierung: –

````text
Found a price for this gym? Add it →
````

#### `views/3_Compare.py` (7 Stellen, 179 Wörter)

_1 kurze Kommentare (12 Wörter) nur gezählt; 2 kurze UI-Strings (7 Wörter) nur gezählt._

**`views/3_Compare.py:1–6`** · Kat. 3 · 48 Wörter · Docstring Modul

- Markierung: –

````text
"""Compare page: 2-3 gyms side by side for the user's stay.

The user picks gyms here or with "Compare" on the Find page. We show the
cheapest total cost for the stay as a bar chart and a side-by-side table of
prices, fair price, facilities and travel time.
"""
````

**`views/3_Compare.py:8–9`** · Kat. 2 · 14 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
````

**`views/3_Compare.py:20`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 20: setup_page → Browser-Tab: Compare · TrainAway
````

**`views/3_Compare.py:25–27`** · Kat. 5 · 15 Wörter · UI: page_header()

- Markierung: –

````text
Compare gyms side by side
For your trip: {trip.stay_days} days, {trip.sessions} sessions, staying near {trip.place_name}.
````

**`views/3_Compare.py:30–34`** · Kat. 4 · 64 Wörter · Kommentarblock

- Markierung: –

````text
# The widget keeps its own state under a fixed key. A `default` that changes
# on every rerun would make Streamlit treat it as a new widget, which drops
# the user's next pick and closes the dropdown. Streamlit forgets widget state
# when the user leaves the page, so we refill it from compare_ids (which the
# Find page's "Compare" button also fills) whenever it is missing.
````

**`views/3_Compare.py:43`** · Kat. 5 · 12 Wörter · UI: info()

- Markierung: –

````text
Pick at least two gyms (or use 'Compare' on the Find page).
````

**`views/3_Compare.py:70–71`** · Kat. 5 · 8 Wörter · UI: success()

- Markierung: –

````text
Cheapest for your stay: **{winner['name']}**, {chf(winner['total_cost_chf'])} via {winner['best_option']}.
````

**`views/3_Compare.py:82–83`** · Kat. 5 · 18 Wörter · UI: caption()

- Markierung: redundant mit about_and_model Z. 44–45 und README "Data sources" (Facility-Zustände)

````text
✓ = the gym says it offers this · ✗ = the gym's own facility list doesn't include it · ? = the gym doesn't say.
````

#### `views/4_Add_a_Price.py` (16 Stellen, 334 Wörter)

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

**`views/4_Add_a_Price.py:8–11`** · Kat. 2 · 17 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# st.form: https://docs.streamlit.io/develop/api-reference/execution-flow/st.form
````

**`views/4_Add_a_Price.py:24`** · Kat. 5 · Seitentitel (kurz, nur gezählt)

- Markierung: –

````text
Z. 24: setup_page → Browser-Tab: Add a price · TrainAway
````

**`views/4_Add_a_Price.py:27–29`** · Kat. 5 · 36 Wörter · UI: page_header()

- Markierung: AI-typisch ("help the next traveller")

````text
Add a gym price you found
Saw a price on a gym's website or at the front desk? Add it here and help the next traveller. Gyms <b>without</b> a published price in our data benefit most.
````

**`views/4_Add_a_Price.py:34–35`** · Kat. 5 · 26 Wörter · UI: caption()

- Markierung: –

````text
{missing} gyms in {city_label(city)} still have no price. A price you add for one of them is used in the ranking right away, marked as user-submitted.
````

**`views/4_Add_a_Price.py:40`** · Kat. 4 · 15 Wörter · Kommentarblock

- Markierung: –

````text
# A form submits all fields at once, so the page doesn't rerun on every keystroke.
````

**`views/4_Add_a_Price.py:45`** · Kat. 5 · 7 Wörter · UI: text_input()

- Markierung: –

````text
Where did you see it? (link, optional)
````

**`views/4_Add_a_Price.py:46`** · Kat. 5 · 8 Wörter · UI: text_input()

- Markierung: –

````text
Note (optional)
e.g. student price, promo until March
````

**`views/4_Add_a_Price.py:58–60`** · Kat. 5 · 30 Wörter · UI: success()

- Markierung: lang

````text
Thanks! Saved {amount} CHF ({ptype_label}) for {labels[gym_id].split('  ·')[0]}. If this gym had no published price, it now counts in the ranking. Retrain the model below to learn from it too.
````

**`views/4_Add_a_Price.py:78–79`** · Kat. 4 · 21 Wörter · Kommentarblock

- Markierung: –

````text
# What TrainAway knows right now, and a retrain button (no data-fetch
# button: prices were collected with AI assistance, not fetched live)
````

**`views/4_Add_a_Price.py:80–81`** · Kat. 5 · 19 Wörter · UI: section()

- Markierung: –

````text
What TrainAway knows right now
Retrain the fair-price model after users have added prices for gyms that publish none.
````

**`views/4_Add_a_Price.py:87`** · Kat. 3 · 11 Wörter · Docstring def _mae

- Markierung: –

````text
    """(model MAE, baseline MAE) on unseen brands, from a metrics dict."""
````

**`views/4_Add_a_Price.py:95–101`** · Kat. 5 · 12 Wörter · UI: stat_tiles()

- Markierung: –

````text
gyms in the database
with a monthly or annual price
user-submitted prices
````

**`views/4_Add_a_Price.py:103–105`** · Kat. 5 · 24 Wörter · UI: caption()

- Markierung: –

````text
Last trained {metrics['trained_at'].replace('T', ' ')} on {metrics['n_rows']} gyms from {metrics['n_brands']} brands ({metrics['n_community_rows']} prices from users). Error = average miss on gym brands the model has never seen.
````

**`views/4_Add_a_Price.py:111–113`** · Kat. 5 · 19 Wörter · UI: success()

- Markierung: –

````text
Retrained on {new['n_rows']} gyms ({new['n_community_rows']} from users). {new['best_model']}: ±{new_mae[0]} CHF/month on unseen brands, vs ±{new_mae[1]} for the city-average baseline.
````

**`views/4_Add_a_Price.py:114–115`** · Kat. 4 · 20 Wörter · Kommentarblock

- Markierung: –

````text
# Model charts: how the fair-price model was evaluated and what it learned.
# The figures are built in utils/charts.py from ml/metrics.json.
````

**`views/4_Add_a_Price.py:117–118`** · Kat. 5 · 22 Wörter · UI: section()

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

#### `utils/charts.py` (17 Stellen, 343 Wörter)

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

**`utils/charts.py:8–12`** · Kat. 2 · 32 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: –

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly Express docs: https://plotly.com/python/plotly-express/
# Map: go.Scattermap, basemap tiles from CARTO on OpenStreetMap data (no API key needed).
````

**`utils/charts.py:27–28`** · Kat. 4 · 22 Wörter · Kommentarblock

- Markierung: –

````text
# Several lines in one chart (stay-length curve): fixed order, checked for
# colour-blind separation on white. The first one is the app's accent.
````

**`utils/charts.py:47`** · Kat. 3 · 9 Wörter · Docstring def _style

- Markierung: –

````text
    """Shared light layout: white background, faint grid, compact margins."""
````

**`utils/charts.py:67–71`** · Kat. 3 · 33 Wörter · Docstring def gym_map

- Markierung: –

````text
    """Map of ranked gyms coloured by value badge, plus the user's location.

    Grey dots = gyms OpenStreetMap knows about but that are not in our price
    dataset (from the live Overpass API, if reachable).
    """
````

**`utils/charts.py:94–95`** · Kat. 4 · 20 Wörter · Kommentarblock

- Markierung: –

````text
# carto-positron: a free light basemap (CARTO, built on OpenStreetMap data)
# that matches the app's light theme. No API key needed.
````

**`utils/charts.py:110`** · Kat. 3 · 12 Wörter · Docstring def cost_options_bar

- Markierung: –

````text
    """Horizontal bar chart: total cost of each access option for the stay."""
````

**`utils/charts.py:123–126`** · Kat. 3 · 25 Wörter · Docstring def real_vs_fair_scatter

- Markierung: –

````text
    """Scatter of real monthly price vs. model fair price, one dot per gym.

    Dots below the diagonal are cheaper than the model expects (good value).
    """
````

**`utils/charts.py:152`** · Kat. 3 · 8 Wörter · Docstring def feature_importance_bar

- Markierung: –

````text
    """Which features the Random Forest relies on most."""
````

**`utils/charts.py:163`** · Kat. 3 · 7 Wörter · Docstring def ridge_coefficients_bar

- Markierung: –

````text
    """Ridge coefficients: CHF/month effect of each feature."""
````

**`utils/charts.py:177`** · Kat. 3 · 10 Wörter · Docstring def model_comparison_bar

- Markierung: –

````text
    """Mean absolute error of each model under both validation schemes."""
````

**`utils/charts.py:189–190`** · Kat. 4 · 16 Wörter · Kommentarblock

- Markierung: –

````text
# Legend above the bars: below them it collided with the tilted model
# names on narrow screens.
````

**`utils/charts.py:199`** · Kat. 3 · 11 Wörter · Docstring def compare_cost_bar

- Markierung: –

````text
    """Compare page: cheapest total cost of each selected gym (winner highlighted)."""
````

**`utils/charts.py:213`** · Kat. 3 · 11 Wörter · Docstring def price_distribution

- Markierung: –

````text
    """Model doc chart: monthly prices per city (one dot per gym)."""
````

**`utils/charts.py:223–226`** · Kat. 3 · 22 Wörter · Docstring def city_overview

- Markierung: –

````text
    """Home page: monthly price range per city (min-max line, median dot).

    Clickable: the Home page listens to selections and switches the city.
    """
````

**`utils/charts.py:254–258`** · Kat. 3 · 37 Wörter · Docstring def stay_length_curve

- Markierung: –

````text
    """Gym details: total cost of each access option for every stay length.

    Shows where one option overtakes another (e.g. when a 10-entry card stops
    being cheaper than a monthly pass). The vertical line is the user's stay.
    """
````

**`utils/charts.py:271–272`** · Kat. 4 · 29 Wörter · Kommentarblock

- Markierung: –

````text
# Headroom above the highest line, so the "your stay" label doesn't sit on it,
# and a little room on the right, so the last tick label (180) isn't cut.
````

#### `utils/constants.py` (16 Stellen, 531 Wörter)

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

**`utils/constants.py:9–12`** · Kat. 2 · 25 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: abweichendes Format (kein "AI note:"-Präfix)

````text
# Sources:
# Coordinates of the main stations come from transport.opendata.ch
# (/v1/locations), checked on 4 and 6 Dec 2026.
# Built with Claude (Anthropic) AI assistance during development
````

**`utils/constants.py:16–17`** · Kat. 4 · 10 Wörter · Kommentarblock

- Markierung: –

````text
# Paths
# Path(__file__).parent.parent is the project root, wherever it is deployed.
````

**`utils/constants.py:26–30`** · Kat. 4 · 54 Wörter · Kommentarblock

- Markierung: –

````text
# Cities covered by our dataset (collected with AI assistance)
# The ten most populous Swiss cities (Swiss Federal Statistical Office).
# Ordered by population so the dropdown starts with the biggest city.
# The "centre" is the main railway station. We use it for the feature
# "distance to the city centre" because almost every traveller arrives there.
````

**`utils/constants.py:44–46`** · Kat. 4 · 33 Wörter · Kommentarblock

- Markierung: –

````text
# A few places a traveller is likely to stay near. Used as quick picks in the
# "Where are you staying?" box, so the app also works when the
# transport.opendata.ch place search is unreachable.
````

**`utils/constants.py:107–110`** · Kat. 4 · 39 Wörter · Kommentarblock

- Markierung: –

````text
# Facilities
# Column name in the CSV and the label shown to the user.
# In the data 1 = the gym says it has it, 0 = the gym's own facility list is
# shown and this is not on it, blank = unknown.
````

**`utils/constants.py:120–123`** · Kat. 4 · 33 Wörter · Kommentarblock

- Markierung: –

````text
# Machine-learning settings
# Gym types the price model is trained on. Boutique studios and martial-arts
# schools sell *sessions*, not open gym access, so their "monthly price" is
# not comparable and would confuse the model.
````

**`utils/constants.py:126–130`** · Kat. 4 · 59 Wörter · Kommentarblock

- Markierung: redundant mit `views/2_Gym_Details.py` (Caption "Accuracy: …")

````text
# A gym is called "good value" if its real price is at least 15 % below the
# fair price the model predicts, and "pricey" if 15 % above. Smaller gaps are
# treated as normal variation. Caveat: the model's typical error on
# unseen brands is larger than 15 % (see README.md), so the badge is a hint
# for the user, not a verdict.
````

**`utils/constants.py:136–138`** · Kat. 4 · 26 Wörter · Kommentarblock

- Markierung: –

````text
# Ranking weights (Find page). They must add up to 1.
# Price matters most for travellers on a budget; travel time second;
# value for money counts least.
````

**`utils/constants.py:141–143`** · Kat. 4 · 36 Wörter · Kommentarblock

- Markierung: redundant mit Docstring `utils/geo.estimate_travel_min`

````text
# Travel-time estimate used when the live API is not used / unreachable
# Rule of thumb for Swiss cities: walk 5 km/h; trams/buses average ~18 km/h
# including stops, plus ~6 min for walking to the stop and waiting.
````

**`utils/constants.py:149–150`** · Kat. 4 · 22 Wörter · Kommentarblock

- Markierung: –

````text
# Number of top results for which we ask transport.opendata.ch for real
# travel times. Kept small because each gym is one API call.
````

**`utils/constants.py:154–157`** · Kat. 4 · 38 Wörter · Kommentarblock

- Markierung: redundant mit `.streamlit/config.toml` Z. 1–3

````text
# Look & feel: every colour of the app in one place
# Light, calm theme. utils/ui.py turns THEME
# into CSS variables and utils/charts.py uses it for Plotly. The same hex
# values are repeated in .streamlit/config.toml, because TOML can't import Python.
````

**`utils/constants.py:163–164`** · Kat. 4 · 25 Wörter · Kommentarblock

- Markierung: –

````text
# Captions that sit right on the page (over the background photo): darker,
# so they stay readable on light parts of the photo (8:1 on white).
````

**`utils/constants.py:167–168`** · Kat. 4 · 17 Wörter · Kommentarblock

- Markierung: –

````text
# Accent: dark lake blue. Buttons, active menu item, highlighted bars.
# 10.3:1 contrast with white text (WCAG AAA).
````

**`utils/constants.py:180–182`** · Kat. 4 · 41 Wörter · Kommentarblock

- Markierung: –

````text
# Colours (value badge) reused by charts and the map. Mid-tone so the dots
# stand out on the light map; good vs. pricey stays apart for red-green colour
# blindness. Each badge also carries its text, so colour is never the only signal.
````

**`utils/constants.py:190–191`** · Kat. 4 · 16 Wörter · Kommentarblock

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

#### `utils/ui.py` (27 Stellen, 558 Wörter)

_5 kurze Kommentare (33 Wörter) nur gezählt; 3 kurze UI-Strings (6 Wörter) nur gezählt._

**`utils/ui.py:1–5`** · Kat. 3 · 34 Wörter · Docstring Modul

- Markierung: –

````text
"""Shared Streamlit helpers: page setup, look & feel, cached data, small widgets.

Every page starts with `setup_page(...)` and gets its data from
`get_gyms()`. Caching and all custom CSS live here so pages don't repeat it.
"""
````

**`utils/ui.py:7–12`** · Kat. 2 · 35 Wörter · Kopfkommentar (AI note / Sources)

- **Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.**
- Markierung: längster Kopfkommentar (Quellen inkl. Font-Lizenz)

````text
# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Streamlit caching: https://docs.streamlit.io/develop/concepts/architecture/caching
# Custom CSS via st.markdown(unsafe_allow_html=True): Streamlit docs + community
# forum examples. Font: Inter (Google Fonts), SIL Open Font License.
````

**`utils/ui.py:27–30`** · Kat. 4 · 32 Wörter · Kommentarblock

- Markierung: –

````text
# Look & feel
# All colours come from THEME (utils/constants.py) as CSS variables, so a
# colour is changed in one place. If Google Fonts can't load, the browser
# falls back to the system font.
````

**`utils/ui.py:180–184`** · Kat. 4 · 47 Wörter · Kommentarblock

- Markierung: redundant mit `static/README.md` und `.streamlit/config.toml` Z. 27

````text
# Optional background photo
# Put ONE picture into static/ named background.jpg (or .jpeg / .png / .webp).
# Streamlit serves that folder at app/static/ (enableStaticServing in
# .streamlit/config.toml). A light veil in the page colour lies over the photo
# so text, cards and charts stay readable. No file there = plain grey page.
````

**`utils/ui.py:190`** · Kat. 3 · 10 Wörter · Docstring def _background_css

- Markierung: –

````text
    """CSS for the background photo, or '' if static/ holds none."""
````

**`utils/ui.py:207–210`** · Kat. 3 · 20 Wörter · Docstring def setup_page

- Markierung: –

````text
    """Page config + CSS + make sure the database and model exist.

    st.set_page_config must be the first Streamlit call on every page.
    """
````

**`utils/ui.py:218–221`** · Kat. 3 · 26 Wörter · Docstring def page_header

- Markierung: –

````text
    """Page heading in a white card: big bold title, short grey line below.

    The subtitle may contain simple HTML (e.g. <b>), so it is not escaped.
    """
````

**`utils/ui.py:228`** · Kat. 3 · 9 Wörter · Docstring def section

- Markierung: –

````text
    """A spacious section start: title and optional grey caption."""
````

**`utils/ui.py:235`** · Kat. 3 · 12 Wörter · Docstring def card

- Markierung: –

````text
    """A white card (bordered container). The key gives it a CSS class."""
````

**`utils/ui.py:241–244`** · Kat. 3 · 23 Wörter · Docstring def card_html

- Markierung: –

````text
    """HTML body of a result card: title, badge + grey meta text, number row.

    `badge` is ready-made HTML (badge_html); everything else is escaped here.
    """
````

**`utils/ui.py:254`** · Kat. 3 · 13 Wörter · Docstring def kpi_row

- Markierung: –

````text
    """HTML for the number row at the bottom of a card: [(value, label), ...]."""
````

**`utils/ui.py:261–264`** · Kat. 3 · 24 Wörter · Docstring def stat_tiles

- Markierung: –

````text
    """Row of small white tiles: [(number, label), ...]. Big number, label below.

    One CSS grid instead of st.columns, so all tiles get the same height.
    """
````

**`utils/ui.py:271`** · Kat. 5 · 6 Wörter · UI: show_spinner

- Markierung: –

````text
Warming up: preparing database and model…
````

**`utils/ui.py:273–277`** · Kat. 3 · 34 Wörter · Docstring def _bootstrap

- Markierung: –

````text
    """Runs once per server start: create the DB, train the model if missing.

    cache_resource (not cache_data) because this is a side effect we want
    exactly once, shared by all users of the deployed app.
    """
````

**`utils/ui.py:286–289`** · Kat. 3 · 23 Wörter · Docstring def get_gyms

- Markierung: –

````text
    """All gyms with fair price and value badge. Cached until cleared.

    Gyms that publish no price use the newest user-submitted price, if any.
    """
````

**`utils/ui.py:295`** · Kat. 3 · 5 Wörter · Docstring def get_metrics

- Markierung: –

````text
    """Model metrics from ml/metrics.json (cached)."""
````

**`utils/ui.py:300`** · Kat. 3 · 10 Wörter · Docstring def refresh_data

- Markierung: –

````text
    """Clear cached data after the DB or the model changed."""
````

**`utils/ui.py:306`** · Kat. 3 · 10 Wörter · Docstring def get_trip

- Markierung: –

````text
    """The user's trip settings, shared by all pages via session_state."""
````

**`utils/ui.py:313–319`** · Kat. 3 · 66 Wörter · Docstring def trip_widget

- Markierung: –

````text
    """Show a widget bound to one trip setting, so it keeps its value.

    Each widget gets a fixed key and reads its value from session_state. Without a key,
    Streamlit rebuilds a widget whose default value changed, so a slider would jump back
    after the user lets go. If another page or a preset changed the trip, the widget is
    updated to match before it is drawn.
    """
````

**`utils/ui.py:332`** · Kat. 3 · 14 Wörter · Docstring def set_city

- Markierung: –

````text
    """Switch the trip to another city and reset the place to its main station."""
````

**`utils/ui.py:340`** · Kat. 3 · 17 Wörter · Docstring def badge_html

- Markierung: –

````text
    """A small pill with text: dark text on a light tint (colour is never the only signal)."""
````

**`utils/ui.py:347`** · Kat. 3 · 10 Wörter · Docstring def facility_state

- Markierung: –

````text
    """'yes', 'no' or 'unknown' for one facility of one gym."""
````

**`utils/ui.py:355`** · Kat. 3 · 9 Wörter · Docstring def facility_chips

- Markierung: –

````text
    """HTML chips for all facilities: ✓ has it, ✗ doesn't, ? unknown."""
````

**`utils/ui.py:365`** · Kat. 3 · 12 Wörter · Docstring def facilities_text

- Markierung: –

````text
    """'Free weights · Sauna · …' for the facilities a gym is known to have."""
````

**`utils/ui.py:375`** · Kat. 3 · 8 Wörter · Docstring def chf

- Markierung: –

````text
    """Format a number as CHF, or '–' if missing."""
````

**`utils/ui.py:382`** · Kat. 3 · 9 Wörter · Docstring def footer

- Markierung: –

````text
    """Data credits shown at the bottom of every page."""
````

**`utils/ui.py:384–387`** · Kat. 5 · 40 Wörter · UI: caption()

- Markierung: –

````text
Prices and facilities from each gym's own website (4 and 6 Dec 2026, source link per gym). Map data © OpenStreetMap contributors, map tiles © CARTO. Travel times: transport.opendata.ch. HSG Fundamentals and Methods of Computer Science group project, built with AI assistance.
````

### Gruppe: Data/ML

#### `data/__init__.py` (1 Stellen, 6 Wörter)

**`data/__init__.py:1`** · Kat. 3 · 6 Wörter · Docstring Modul

- Markierung: –

````text
"""Data layer: database and API clients."""
````

#### `data/db.py` (18 Stellen, 486 Wörter)

_6 kurze Kommentare (35 Wörter) nur gezählt._

**`data/db.py:1–15`** · Kat. 3 · 104 Wörter · Docstring Modul

- Markierung: redundant mit README Z. 64 (Tabellenliste)

````text
"""SQLite database layer for TrainAway. ALL SQL of the project lives here.

The pages and the model don't write SQL themselves, they call the functions
below, so the schema stays in one place.

Tables
    gyms         one row per gym: prices + facilities (collected with AI assistance) from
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

**`data/db.py:213–218`** · Kat. 3 · 39 Wörter · Docstring def community_monthly_prices

- Markierung: –

````text
    """Monthly-equivalent price per gym computed from user submissions.

    Only the newest submission of each price type counts. The same rule as
    for published prices (ml/features.monthly_price) is applied, so community
    prices are comparable with the ones collected with AI assistance.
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

**`data/db.py:262`** · Kat. 3 · 10 Wörter · Docstring def db_stats

- Markierung: –

````text
    """Row counts for the Home and Add a price pages."""
````

#### `data/osm_api.py` (5 Stellen, 183 Wörter)

_1 kurze Kommentare (7 Wörter) nur gezählt._

**`data/osm_api.py:1–11`** · Kat. 3 · 92 Wörter · Docstring Modul

- Markierung: lang

````text
"""Client for OpenStreetMap's Overpass API: all gyms around a location.

Our dataset (collected with AI assistance) lists 248 gyms.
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

_10 kurze Kommentare (54 Wörter) nur gezählt._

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

**`ml/features.py:25–27`** · Kat. 4 · 41 Wörter · Kommentarblock

- Markierung: –

````text
# One flag per facility instead of a "number of facilities" count: the
# count would be a sum of these same flags (collinear), which makes the
# Ridge coefficients impossible to read. Pool is left out (only 7 gyms in the training data).
````

**`ml/features.py:42–50`** · Kat. 3 · 63 Wörter · Docstring def monthly_price

- Markierung: –

````text
    """Return the gym's monthly-equivalent price on a 12-month commitment.

    Gyms publish prices in different ways, so we pick ONE consistent
    definition for the target:
      1. annual price / 12            (most common, 126 gyms)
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

- Markierung: –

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

#### `ml/price_model.py` (18 Stellen, 585 Wörter)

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

**`ml/price_model.py:90`** · Kat. 3 · 12 Wörter · Docstring def build_models

- Markierung: –

````text
    """Return the two candidate ML models (untrained); the baseline is computed separately."""
````

**`ml/price_model.py:99–100`** · Kat. 4 · 17 Wörter · Kommentarblock

- Markierung: –

````text
# Shallow trees + min 3 samples per leaf: with ~160 rows, deep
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

**`ml/price_model.py:174–176`** · Kat. 4 · 33 Wörter · Kommentarblock

- Markierung: redundant mit Docstring `add_fair_prices` und Modul-Docstring

````text
# Fair price of each priced gym = prediction from the fold where its
# brand was NOT in the training data (out-of-fold). That is the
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

**`ml/price_model.py:261–268`** · Kat. 3 · 52 Wörter · Docstring def add_fair_prices

- Markierung: –

````text
    """Add fair_price_chf, value_gap_pct and value_label columns to a gym table.

    * priced gyms: out-of-fold prediction from metrics.json (see above)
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

#### `.streamlit/config.toml` (4 Stellen, 53 Wörter)

**`.streamlit/config.toml:1–3`** · Kat. 6 · 22 Wörter · Kommentar

- Markierung: redundant mit `utils/constants.py` Z. 156–159

````text
# Light, calm theme.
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

**Kursregel: bleibt erhalten, höchstens straffen nach Rücksprache.** Nach Rücksprache (Aufgabe 3) sind nur die Zeilen zur Layout-Historie („Layout reworked with Claude … 2026-12-08“) entfernt; die AI-note-Zeilen selbst bleiben, obwohl die Offenlegung im Code laut Uni nicht mehr verlangt ist.

| Format der Zeile | Dateien |
|---|---|
| `# AI note: code drafted with Claude (Anthropic, claude.ai)` + `# from our project proposal and prompts.` | `views/0_Home.py`, `views/1_Find_a_Gym.py`, `views/2_Gym_Details.py`, `views/3_Compare.py`, `views/4_Add_a_Price.py`, `utils/charts.py`, `utils/cost_optimizer.py`, `utils/geo.py` (mit Datum „4-6 Dec 2026“), `utils/ui.py`, `data/osm_api.py`, `data/transport_api.py`, `ml/features.py`, `ml/price_model.py`, `tests/test_core.py` (14) |
| `# Built with Claude (Anthropic) AI assistance during development` (unter „Sources:“) | `app.py`, `data/db.py`, `utils/constants.py`, `utils/scoring.py` (4) |
| kein Header | `data/__init__.py`, `ml/__init__.py`, `utils/__init__.py` (je ein einzeiliger Docstring) |

Summe Kat. 2: 18 Header, 379 Wörter (vorher 537).

## Umsetzung Aufgabe 3: was gekürzt wurde

Commit `3ca0d90`. Abgabe = Code + `README.md` (+ `static/README.md` für die Bildlizenz). `docs/video_brief.md` und `docs/video_script.md` sind Team-Notizen fürs Video und gehören nicht ins Canvas-Zip (steht so in `docs/video_brief.md` unter „Before uploading“).

| Vorher | Nachher |
|---|---|
| 12'580 Wörter in 261 Stellen | **9'864 Wörter in 243 Stellen** (−2'716, −22 %) |
| 7 Markdown-Dateien (README, about_and_model, contributions_and_ai, proposal, video_brief, video_script, static/README) | 4 (README, video_brief, video_script, static/README) |
| README 1'480 + about_and_model 1'276 + contributions_and_ai 537 + proposal 1'267 Wörter | README 1'924 Wörter (enthält alles Relevante der drei gelöschten Dateien) |
| Kat. 2 (AI-Header) 537 Wörter | 379 Wörter |

### Status der Kürzungskandidaten

| # | Kandidat | Status |
|---:|---|---|
| 1 | Zwei Shotlists fürs Video | **offen, bewusst belassen** (Team-Notizen, nicht Teil der Abgabe) |
| 2 | Modellbeschreibung fünffach | **erledigt:** eine Fassung im README-Abschnitt „The machine-learning model“ (Ziel, Features, Daten, Validierung, Tabelle, „How to read the results“); `about_and_model.md` gelöscht. Der Docstring von `ml/price_model.py` bleibt als Code-Kommentar (Kriterium 6). |
| 3 | GenAI-Erklärung dreifach | **erledigt:** ein kurzer Abschnitt „Use of AI“ in der README; die beiden anderen Fassungen mit den Dateien gelöscht. |
| 4 | Datenquellen doppelt | **erledigt:** eine Tabelle in der README, ergänzt um Chain-Studio-Listen, Nominatim, OSM-Bereinigung und „Known gaps“. |
| 5 | Problemstellung fünffach | **erledigt:** bleibt in README und auf der Home-Seite; `app.py`-Docstring verweist auf die README, Problem-Block im `views/0_Home.py`-Docstring entfernt. |
| 6 | Q&A-Liste im Video-Brief | offen (Team-Notiz) |
| 7 | Proposal | **erledigt:** `docs/proposal.md` gelöscht, README-Abschnitt „Proposal and what changed since“ entfernt. |
| 8 | Home-Seite: vier Erklärtexte | offen (Werbeton gehört zu Aufgabe 2, Layout/Werbesprache) |
| 9 | Kostenregel dreifach | **teilweise:** jetzt nur noch README + Docstring `access_options` (bleibt als Code-Kommentar). |
| 10 | Contribution-Matrix doppelt | **erledigt:** eine Matrix in der README (Platzhalter „[Name]“ noch ausfüllen). |
| 11 | README „How the app is organised“ | offen, bewusst belassen (Orientierung für die Dozenten) |
| 12 | Value-Badge-Vorbehalt | **teilweise:** über about_and_model weggefallen; UI-Caption und `constants.py`-Kommentar bleiben (Nutzer bzw. Code). |
| 13 | Lange Modul-Docstrings in `data/` | offen, bewusst belassen (gut kommentierter Code) |
| 14 | Bug-Historie in Kommentaren | **erledigt:** in `utils/ui.py` (`trip_widget`) und `views/2_Gym_Details.py` auf das „Warum“ reduziert; der Compare-Kommentar erklärt ein Streamlit-Verhalten und bleibt. |
| 15 | Layout-Historie | **erledigt:** Zeilen in 6 Headern (die siebte, `views/0_Home.py`, hatte Fabian schon entfernt), `utils/constants.py` (Header und THEME-Kommentar), `.streamlit/config.toml`. |
| – | „honest“ (17×) | **erledigt:** 0 Vorkommen in Code und README; in den Video-Notizen durch „realistic“ bzw. „overstates the accuracy“ ersetzt. |
| – | Änderungshistorie allgemein | **erledigt:** „reworked on 8 Dec“, 3-Städte-Geschichte, „the seven cities added then“, „used to be on the About page“ usw. entfernt. Die Notizen zum Entwicklungsprozess stehen jetzt in `docs/video_brief.md` („Notes for the reflection on the development process“) für die Reflexion im Video. **Erhebungsdaten** der Preise (4 und 6 Dec 2026) bleiben als Quellenangabe. |

## Widersprüche W1–W26

Behoben in Commit `5b51e0d` (W17, die Video-Zeitpläne, bewusst belassen). Die Detailtabelle aus der vorherigen Fassung dieses Dokuments bezog sich zum Teil auf die inzwischen gelöschten Dateien `docs/about_and_model.md`, `docs/contributions_and_ai.md` und `docs/proposal.md`; sie steht in der Git-Historie (Commit `2665360`). Die geprüften Zahlen (248 / 165 / 163 Gyms, 157 Trainingszeilen, 32 Marken, MAE-Tabelle, 3 % bzw. 43 %, Ablation, Koeffizienten, Importances) sind in der neuen README unverändert übernommen.

**Noch offen (Markierungen im Inventar):** Platzhalter „[Name]“ in der Contribution-Matrix der README; Emoji im README-Titel; Werbeton auf der Home-Seite (Aufgabe 2).
