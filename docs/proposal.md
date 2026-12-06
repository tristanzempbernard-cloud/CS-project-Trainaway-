# Main Proposal: TrainAway, a gym finder for travellers in Switzerland

*Draft, 4 Dec 2026. Written in the same format as the example proposal, followed by a mapping to the 8 graded requirements and an app structure modelled on last year's project.*

---

## 1. What is the managerial / consumer problem being solved? Which decision is supported by analytics?

- **Problem:** People staying in a Swiss city for a few days or weeks (students on exchange, interns, business travellers, tourists) want to keep training. Gym prices and access options vary a lot: day passes, 10-entry passes, 1-month memberships, or nothing at all for short stays. The information is scattered across dozens of websites, so people either overpay (buying a membership for 8 sessions) or pick a gym that lacks what they need, or is far from where they stay.
- **Decision supported:** *Which gym, and which access option, gives me the equipment I need for the lowest total cost for my stay?* As a second, analytics-based question: *Is this gym's price fair for what it offers, compared with similar gyms?*

## 2. What is the data used for this project?

- **Data sources:**
  - **OpenStreetMap via the Overpass API** (free, no key). Gives every gym tagged `leisure=fitness_centre` in Switzerland, with name, brand/chain, coordinates and often opening hours and website.
  - **transport.opendata.ch** (free, no key). Gives public-transport travel time from where the user stays to each gym.
  - **Our own hand-collected dataset** (CSV, loaded into SQLite). Prices and facilities for about 100–150 gyms in 2–3 cities, taken from gym websites, with the source URL and date saved for every row.
  - **SQLite database** that stores gyms, prices, facilities and user-submitted ratings and prices.
- **Key data points:** day-pass, 10-entry, 1-month and annual prices; facilities (free weights, machines, classes, pool, sauna, climbing, 24/7 access); opening hours; chain vs. independent; coordinates; distance to the nearest train station; number of competing gyms within 1 km (computed from OSM); travel time from the user's location.

> **Honest note on effort:** no API provides gym prices or equipment, so the price table must be built by hand. With 5 members collecting about 25–30 gyms each, expect roughly 2–3 hours per person. That is realistic before 10 Dec only if collection starts right away and the scope stays at 2–3 cities.

## 3. What is the modelling approach for solving the problem?

**ML part: a "fair price" model (supervised regression with real labels)**

- **Target (y):** the gym's **monthly membership price** in CHF. This is a real, published number, so the labels are not invented by our own rules (last year's group's weak point). The day-pass price could be used as a second target where enough gyms publish one.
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

## 4. How will the app improve decision-making?

- **Impact:** in one screen the user enters where they stay, how long, how many sessions and what they need. They get a ranked list and a map of gyms with the **total price for their stay**, the **cheapest access option**, the **travel time**, and a **value-for-money score** from our model.
- **Benefits:** avoids overpaying on the wrong pass, saves research time, and makes prices comparable across gyms that publish them in different ways. The fair-price model also shows which gyms are over- or under-priced for what they offer, which is useful for consumers and, in the other direction, for a gym owner setting prices.

---

## Mapping to the 8 graded requirements

| # | Requirement | How TrainAway meets it |
|---|---|---|
| 1 | Clear problem | Section 1 is stated on the landing page and in the video's first 30 seconds |
| 2 | API and/or database | Overpass (OSM) and transport.opendata.ch APIs, plus a SQLite database of gyms, prices and facilities, and user submissions |
| 3 | Visualisation | Map of gyms coloured by value score; bar chart of total cost per access option; "real vs. fair price" scatter plot; feature-importance chart; model vs. baseline error chart |
| 4 | User interaction | Inputs for location, stay length, sessions, required facilities and budget; compare 2–3 gyms; a form to **add a gym price you found** (adds data to the database) |
| 5 | Own ML model | Fair-price regression: Ridge and Random Forest vs. a city-average baseline, with cross-validation, real labels, and metrics shown in the app |
| 6 | Comments | Last year's style: a file header (purpose, owner, AI note), docstrings, "why" comments, inline source citations |
| 7 | Contributions | An owner per module and a contribution matrix on the About page and in the video, plus a slide reflecting on GenAI use |
| 8 | 4-minute video | Problem (30 s), demo of one traveller's journey (2 min), model vs. baseline (40 s), team and AI use (30 s). Own voice-over |

## App structure (modelled on last year's project, smaller)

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

## Suggested next steps

1. Pick 2–3 cities and agree on one CSV template for collecting gym data (I can draft it).
2. Split gyms between team members and collect prices from websites, saving the URL and date for each.
3. Pull OSM gyms for those cities and join them with the collected prices.
4. Train the baseline and both models first, then build the pages around them.

**Sources (to verify with one live test call each):** [Overpass / OSM fitness-centre tag](https://wiki.openstreetmap.org/wiki/Tag:leisure%3Dfitness_centre), [transport.opendata.ch docs](https://transport.opendata.ch/docs.html).
