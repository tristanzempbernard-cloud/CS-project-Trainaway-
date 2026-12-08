"""Single source of truth for settings used across TrainAway.

Every number that a page or a model depends on lives here, so it can be
changed in one place and explained in the Q&A without searching the code.
If you wonder "why 15 %?" or "why these cities?", the answer is in a
comment next to the value.
"""

# Sources:
# Coordinates of the main stations come from transport.opendata.ch
# (/v1/locations), checked on 4 Dec 2026 (Zurich, Bern, St. Gallen) and
# 6 Dec 2026 (the seven cities added then).
# Built with Claude (Anthropic) AI assistance during development
# Colours (THEME, BADGE_STYLES) for the light layout reworked with Claude on 2026-12-08.

from pathlib import Path

# Paths
# Path(__file__).parent.parent is the project root, wherever it is deployed.
ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"
ML_DIR = ROOT_DIR / "ml"
DB_PATH = ROOT_DIR / "trainaway.db"
CSV_PATH = DATA_DIR / "gyms_prices.csv"
MODEL_PATH = ML_DIR / "model.pkl"
METRICS_PATH = ML_DIR / "metrics.json"

# Cities covered by our hand-collected dataset
# The ten most populous Swiss cities (Swiss Federal Statistical Office).
# Ordered by population so the dropdown starts with the biggest city.
# The "centre" is the main railway station. We use it for the feature
# "distance to the city centre" because almost every traveller arrives there.
CITIES = {
    "Zurich": {"label": "Zürich", "centre": (47.378176, 8.540212), "zoom": 12.0},
    "Geneva": {"label": "Genève", "centre": (46.210212, 6.142455), "zoom": 12.6},
    "Basel": {"label": "Basel", "centre": (47.547413, 7.589560), "zoom": 12.6},
    "Lausanne": {"label": "Lausanne", "centre": (46.516793, 6.629091), "zoom": 12.8},
    "Bern": {"label": "Bern", "centre": (46.948825, 7.439136), "zoom": 12.3},
    "Winterthur": {"label": "Winterthur", "centre": (47.500333, 8.723818), "zoom": 12.8},
    "Lucerne": {"label": "Luzern", "centre": (47.050176, 8.310180), "zoom": 13.0},
    "St. Gallen": {"label": "St. Gallen", "centre": (47.423180, 9.369775), "zoom": 12.5},
    "Lugano": {"label": "Lugano", "centre": (46.005502, 8.946996), "zoom": 13.3},
    "Biel": {"label": "Biel/Bienne", "centre": (47.132895, 7.242910), "zoom": 13.2},
}

# A few places a traveller is likely to stay near. Used as quick picks in the
# "Where are you staying?" box, so the app also works when the
# transport.opendata.ch place search is unreachable.
LANDMARKS = {
    "Zurich": {
        "Zürich HB (main station)": (47.378176, 8.540212),
        "ETH / University (Zentrum)": (47.376600, 8.547700),
        "Oerlikon station": (47.411529, 8.544115),
        "Zürich Altstetten station": (47.391361, 8.488925),
        "Stadelhofen station": (47.366700, 8.548400),
        "Enge station": (47.364213, 8.531400),
        "Hardbrücke station": (47.385200, 8.517100),
    },
    "Bern": {
        "Bern station": (46.948825, 7.439136),
        "University of Bern (Unitobler)": (46.953500, 7.430200),
        "Wankdorf station": (46.967200, 7.465700),
        "Bümpliz Nord station": (46.943700, 7.393300),
        "Bern Wyleregg": (46.958700, 7.448000),
    },
    "Geneva": {
        "Genève Cornavin (main station)": (46.210212, 6.142455),
        "Uni Mail (University of Geneva)": (46.195116, 6.140937),
        "Plainpalais": (46.198038, 6.142815),
        "Genève-Eaux-Vives station": (46.201446, 6.166566),
    },
    "Basel": {
        "Basel SBB (main station)": (47.547413, 7.589560),
        "Barfüsserplatz (old town)": (47.554591, 7.589057),
        "Universitätsspital / University": (47.561557, 7.585868),
    },
    "Lausanne": {
        "Lausanne station": (46.516793, 6.629091),
        "Lausanne-Flon": (46.520799, 6.630339),
        "Ouchy-Olympique (lake)": (46.507470, 6.626638),
    },
    "Winterthur": {
        "Winterthur HB (main station)": (47.500333, 8.723818),
        "Technikum (ZHAW)": (47.497790, 8.729334),
        "Winterthur Grüze station": (47.498755, 8.751055),
    },
    "Lucerne": {
        "Luzern station": (47.050176, 8.310180),
        "Schwanenplatz (old town)": (47.053255, 8.308895),
    },
    "Lugano": {
        "Lugano station": (46.005502, 8.946996),
        "Lugano Centro": (46.005983, 8.952448),
        "Università (USI)": (46.011573, 8.957398),
    },
    "Biel": {
        "Biel/Bienne station": (47.132895, 7.242910),
        "Zentralplatz": (47.136800, 7.246727),
    },
    "St. Gallen": {
        "St. Gallen station": (47.423180, 9.369775),
        "University of St. Gallen (HSG)": (47.431540, 9.375000),
        "St. Gallen Marktplatz": (47.425900, 9.376500),
        "St. Gallen St. Fiden station": (47.430800, 9.399000),
        "St. Gallen Winkeln station": (47.405200, 9.317600),
    },
}

# Facilities
# Column name in the CSV and the label shown to the user.
# In the data 1 = the gym says it has it, 0 = the gym's own facility list is
# shown and this is not on it, blank = unknown (see data/gyms_raw_NOTES).
FACILITIES = {
    "free_weights": "Free weights",
    "machines": "Machines",
    "classes": "Group classes",
    "sauna": "Sauna",
    "pool": "Pool",
    "open_24_7": "Open 24/7",
}

# Machine-learning settings
# Gym types the price model is trained on. Boutique studios and martial-arts
# schools sell *sessions*, not open gym access, so their "monthly price" is
# not comparable and would confuse the model.
MODEL_GYM_TYPES_PREFIX = ("gym", "crossfit")

# A gym is called "good value" if its real price is at least 15 % below the
# fair price the model predicts, and "pricey" if 15 % above. Smaller gaps are
# treated as normal variation. Honest caveat: the model's typical error on
# unseen brands is larger than 15 % (see docs/about_and_model.md), so the badge is a hint
# for the user, not a verdict.
VALUE_THRESHOLD = 0.15

RANDOM_STATE = 42          # makes every training run reproducible
CV_FOLDS = 5               # 5-fold CV: standard choice for small datasets

# Ranking weights (Find page). They must add up to 1.
# Price matters most for travellers on a budget; travel time second;
# the value badge is a tie-breaker between similarly priced gyms.
RANK_WEIGHTS = {"cost": 0.5, "travel": 0.3, "value": 0.2}

# Travel-time estimate used when the live API is not used / unreachable
# Rule of thumb for Swiss cities: walk 5 km/h; trams/buses average ~18 km/h
# including stops, plus ~6 min for walking to the stop and waiting.
WALK_KMH = 5.0
TRANSIT_KMH = 18.0
TRANSIT_OVERHEAD_MIN = 6.0
WALK_ONLY_BELOW_KM = 1.0

# Number of top results for which we ask transport.opendata.ch for real
# travel times. Kept small because each gym is one API call.
LIVE_TRAVEL_TOP_N = 8
API_TIMEOUT_S = 8

# Look & feel: every colour of the app in one place
# Light, calm theme (layout reworked on 8 Dec 2026). utils/ui.py turns THEME
# into CSS variables and utils/charts.py uses it for Plotly. The same hex
# values are repeated in .streamlit/config.toml, because TOML can't import Python.
THEME = {
    "bg": "#F6F7F8",           # page background
    "surface": "#FFFFFF",      # cards, header, tiles
    "text": "#14201C",         # main text
    "text_muted": "#6B756F",   # captions, sub-lines (4.5:1 on the page background)
    # Captions that sit right on the page (over the background photo): darker,
    # so they stay readable on light parts of the photo (8:1 on white).
    "text_caption": "#3E4A44",
    "border": "#E4E8E4",       # hairlines around cards and under the menu
    # Accent: dark lake blue. Buttons, active menu item, highlighted bars.
    # 10.3:1 contrast with white text (WCAG AAA).
    "accent": "#1E4361",
    "accent_hover": "#16334A",
    "accent_tint": "#E6EDF3",  # light background for the active menu item
    # Signal: muted teal-green for "good" things (Good value badge, cheapest).
    "signal": "#2A9D8F",
    "signal_text": "#1F6F66",  # 5.2:1 on signal_tint
    "signal_tint": "#E3F3F0",
    "muted_mark": "#C9D0D6",   # "other" bars and reference lines in charts
    "grid": "#EDF0ED",         # chart grid lines
}

# Colours (value badge) reused by charts and the map. Mid-tone so the dots
# stand out on the light map; good vs. pricey stays apart for red-green colour
# blindness. Each badge also carries its text, so colour is never the only signal.
BADGE_COLOURS = {
    "Good value": THEME["signal"],
    "Fair price": "#E9A23B",
    "Pricey": "#C8443A",
    "Estimate only": "#9AA3AA",
    "Not rated": "#C5CBD0",
}
# Badge pills in the text: (text colour, light background). All pairs have
# at least 5:1 contrast.
BADGE_STYLES = {
    "Good value": (THEME["signal_text"], THEME["signal_tint"]),
    "Fair price": ("#8A5A0B", "#FBF0DC"),
    "Pricey": ("#A3352C", "#FBE8E5"),
    "Estimate only": ("#55606A", "#EDF0F2"),
    "Not rated": ("#55606A", "#EDF0F2"),
}
