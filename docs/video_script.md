# Video script and shot list (max. 4:00)

Record the screen with the app running (`streamlit run app.py`), browser at about 125 % zoom.
The voice-over must be your own voice. Times are targets; keep the total under 4:00.

| Time | Screen | Voice-over (say it in your own words) |
|---|---|---|
| **0:00–0:30** Problem | Home page | "Imagine you start an internship in Zürich for six weeks. You want to keep training, but every gym publishes prices differently: day passes, 10-entry cards, monthly passes, 12-month contracts. Most people either sign a year-long contract they don't need or spend an evening comparing websites. TrainAway answers two questions: which gym and which pass is cheapest for *my* stay, and is that gym's price actually fair for what it offers?" |
| **0:30–0:50** Data | Find page + README (Data sources) | "Our data: 248 gyms in Switzerland's ten largest cities, mainly from OpenStreetMap, with prices collected from each gym's own website (with AI help), every one with its source link. Everything is stored in a SQLite database. Live travel times come from the transport.opendata.ch API." |
| **0:50–2:10** Demo | Find a gym | Set: Zürich, staying near ETH, 42 days, 3 sessions/week, must have *Free weights*, budget 300. "You tell the app where you stay, how long, how often you train and what you need." Show the ranked list: "For 18 sessions in six weeks it compares every option at every gym: here two monthly passes beat a 12-month contract by several hundred francs." In the **List** tab, click **Get live public-transport times**: "These are now real public-transport times." Then open the **Map** tab and point at the colours: "Teal means cheaper than our model expects, red means more expensive, amber is about right." Click **Compare** on two gyms, then **Details** on one. |
| | Gym details | "Here are all options for this stay in one chart, the real price next to the fair price from our model, and the source of every price." |
| | Compare | "And two or three gyms side by side." |
| | Add a price | "No API publishes gym prices, so users can add a price they found. It's validated and stored in the database. For a gym with no published price it counts in the ranking right away, marked as user-submitted, and the model can be retrained on it." Submit one example price. |
| **2:10–3:20** ML model | Gym details → "How fair is this price?", then Add a price → "What TrainAway knows right now" (press Retrain) | "Our own model predicts a fair monthly price from location, competition, opening hours, facilities and whether the gym is a chain. We compare a city-average baseline, Ridge regression and a Random Forest." Show the results table: "Important: chains charge the same price everywhere, so a random split lets the model just memorise chain prices. We therefore test on brands the model has never seen. There, Ridge beats the baseline by only about 3 percent. On a random split the models look much better, but that overstates the accuracy." Show the coefficients: "Chains are about 15 francs a month cheaper, 24/7 gyms about 8. Our biggest limitation is incomplete facility data, which is the next thing we'd improve." |
| **3:20–3:50** Team & AI | README (Contribution matrix) | Show the contribution matrix. "This is who did what in our team. We used Claude as an aid: it helped collect the prices from websites, every price with its source, and drafted code, which is cited in every source file. The AI was most useful for boilerplate and data collection; it needed the most supervision on the model evaluation." |
| **3:50–4:00** Close | Home page | "TrainAway: keep training while you travel, without overpaying. Thank you." |

**Tips:** do one dry run with a timer; cut the Compare step first if you are over time. Make sure
the live travel-time button works on your network before recording (if not, the app shows
estimates, and you can say so).
