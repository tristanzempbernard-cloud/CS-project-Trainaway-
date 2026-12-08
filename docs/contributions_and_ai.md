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

## GenAI declaration

**Tool used:** Claude (Anthropic), via claude.ai, in December 2026.

**What it was used for**
1. **Data collection.** Claude browsed each gym's website (and OpenStreetMap and local.ch for the gym
   list) and recorded prices, facilities and opening hours, saving the source URL and date for every
   row. Rules given: no estimated or invented values, promo prices not used as the main price,
   blanks for unknown values. A sample was spot-checked against the source URLs.
2. **Code.** Claude drafted the code of every file. Each source file cites this in a comment at the top (the empty `__init__.py` package files excepted).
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
