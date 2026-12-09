# TrainAway: brief for the video and the Q&A

Something to share with the team. Who does which part is up to you: replace [Member A] to [Member E] with names.

## Dates and rules (from the course brief)

- **Upload by Thu 10 Dec 2026, 23:59, to Canvas.** Upload the video, the source code (zip) and **one** declaration of authorship for the group. Links to YouTube or GitHub alone are not enough.
- **Fri 11 Dec:** the video is shown in your exercise group, followed by a Q&A. Attendance is mandatory. Anyone who can't come must sort it out with the tutor in advance.
- **Video: 4:00 maximum.** It must cover the problem, a demo, the contributions of each member and a reflection on the use of GenAI.
- **The voice-over must be real voices**, not AI-generated (TTS).
- **AI must appear on the list of aids in the video** (one slide is enough), and the AI-generated code is cited in each source file (already done).

## Setup before recording (15 min)

1. Unzip `TrainAway.zip`, create the environment and install: `python -m venv .venv`, then `.venv/bin/pip install -r requirements.txt` (on Windows: `.venv\Scripts\pip ...`).
2. Start the app with `streamlit run app.py` and open http://localhost:8501 at about 125 % browser zoom.
3. **Network check on the network you will record on:**
   - The map on Find shows streets. If it's empty, the map tiles are blocked; switch networks or use a hotspot.
   - Find, then **Get live public-transport times**: the times change to real ones. If they don't, the app falls back to estimates. Say that in the video rather than hiding it.
4. Close other tabs and turn on Do Not Disturb. Record with QuickTime, OBS or Zoom, screen plus microphone.
5. Do a dry run with a timer. If you run over, cut the Compare scene first.

## Shot list (target 3:50)

| Time | Who speaks | Screen and what to click | What to say (in your own words) |
|---|---|---|---|
| 0:00–0:30 | [Member A] | **Home**. Scroll slowly over the header card and the "Plan your stay" box. | The problem. You are in Zürich for six weeks and want to train. Gyms publish prices in different ways (day pass, 10-entry card, month, 12-month contract). TrainAway answers two questions: which gym and pass is cheapest for *this* stay, and is the price fair for what the gym offers? |
| 0:30–0:50 | [Member A] | **Home**. Click a city on the city chart. | The data. 248 gyms in Switzerland's ten largest cities, mainly from OpenStreetMap. Prices come from each gym's own website and were collected with AI help, each with its source link. Everything sits in a SQLite database. Live travel times come from the transport.opendata.ch API. |
| 0:50–1:40 | [Member B] | **Find a gym**. Pick Zürich, set the location near ETH, 42 days, 3 sessions a week, "Must have" Free weights. Open "More filters" and set the budget to 300. Click **Find my gym**. | You tell the app where you stay, how long and how often you train. It compares every pass at every gym for the whole stay. Point at the top card: for six weeks, monthly passes beat a 12-month contract. |
| 1:40–2:00 | [Member B] | **List** tab: click **Get live public-transport times**, then switch to the **Map** tab. | The travel times are now real public-transport times. Teal means cheaper than our model expects, red means more expensive, amber is about right. |
| 2:00–2:20 | [Member C] | Click **Details** on one gym. Show the cost chart and the source link. | All options for this stay in one chart, plus where each price comes from. |
| 2:20–2:30 | [Member C] | (Optional, cut if over time.) Click **Compare** on two gyms. | Two gyms side by side. |
| 2:30–3:15 | [Member D] | On the Details page: **How fair is this price?** Then **Add a price**: submit one example price, scroll to **What TrainAway knows right now** and click **Retrain model**. | The model, see "Key numbers" below. Users can add prices because no API publishes them. A new price is validated, stored, used right away for gyms without a price, and the model can be retrained on it. |
| 3:15–3:45 | [Member E] | Slide or screen with the **contribution matrix** (README), then the **list of aids** slide. | Who did what. AI (Claude) was used as an aid: it helped collect the prices and drafted code, which is cited in every file. Reflection: it saved the most time on boilerplate and data collection, and needed the most checking on the model evaluation. |
| 3:45–3:55 | [Member A] | **Home** | Close: "TrainAway: keep training while you travel, without overpaying." |

The longer voice-over text is in `docs/video_script.md`.

## Key numbers to say

- 248 gyms, 10 cities, 165 with a published price (163 with a monthly or annual price). The model learns from 157 gyms of 32 brands.
- Three models: a city-average baseline, Ridge regression and a Random Forest.
- **Test on brands the model has never seen** (GroupKFold by brand): Ridge has a mean absolute error (MAE) of **20.3 CHF/month vs 21.0** for the baseline, about **3 % better**. The fair price is a rough hint, about ±20 CHF/month.
- On a normal random split, Ridge reaches MAE 14.6 and the Random Forest 11.1. That looks better, but it overstates the accuracy (see Q&A).
- Ridge coefficients: chains are about 15 CHF/month cheaper, 24/7 gyms about 8 CHF cheaper.

## Slide: list of aids

- Claude (Anthropic), via claude.ai, Dec 2026: data collection from gym websites (with source links), code drafts (cited in each file), documentation drafts.
- Python libraries: Streamlit, pandas, scikit-learn, Plotly, SQLite.
- Data and APIs: OpenStreetMap (Overpass), Nominatim (OSM geocoder), local.ch, transport.opendata.ch, CARTO map tiles, the gyms' own websites.
- Background photo: "Modern gym with treadmills and large windows" by Aalo Lens on Unsplash (Unsplash License).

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

## Before uploading

- Fill in the names in the contribution matrix in `README.md`.
- The source-code zip needs the code, `data/`, `ml/`, `static/`, `.streamlit/`, `requirements.txt` and
  `README.md`. These team notes (`docs/video_brief.md`, `docs/video_script.md`) and `docs/review/`
  are not part of the submission.
- Sign the declaration of authorship (one for the group).
- Check the video length (≤ 4:00) and that every voice is a real one.
- Upload the video, `TrainAway.zip` and the declaration to Canvas.
