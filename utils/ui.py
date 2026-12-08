"""Shared Streamlit helpers: page setup, look & feel, cached data, small widgets.

Every page starts with `setup_page(...)` and gets its data from
`get_gyms()`. Caching and all custom CSS live here so pages don't repeat it.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Streamlit caching: https://docs.streamlit.io/develop/concepts/architecture/caching
# Custom CSS via st.markdown(unsafe_allow_html=True): Streamlit docs + community
# forum examples. Fonts: Google Fonts (Fraunces, Work Sans), SIL Open Font License.

import html

import pandas as pd
import streamlit as st

from data.db import apply_user_prices, community_monthly_prices, init_db, load_gyms
from ml.price_model import add_fair_prices, evaluate_and_train, load_metrics, load_model
from utils.constants import BADGE_COLOURS, CITIES, FACILITIES
from utils.scoring import Trip

# One accent colour, used sparingly (buttons, highlights, the cheapest bar).
ACCENT = "#FF8A3D"

# Look & feel
# Custom CSS for fonts, colours and cards. If Google Fonts can't load, the
# browser falls back to system fonts.
_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;0,9..144,700;1,9..144,500&family=Work+Sans:wght@400;500;600&display=swap');

html, body, [class*="css"], .stMarkdown, .stText, p, li, label {
    font-family: 'Work Sans', system-ui, -apple-system, sans-serif;
}
h1, h2, h3, h4 {
    font-family: 'Fraunces', Georgia, serif !important;
    letter-spacing: -0.01em;
}
h1 { font-weight: 700 !important; }
.block-container { padding-top: 4.2rem; padding-bottom: 4rem; max-width: 1180px; }
/* More air between blocks and around section titles */
[data-testid="stVerticalBlock"] { gap: 1.25rem; }
h2, h3 { margin-top: 1.6rem !important; }
/* Top menu bar: hide the Deploy button and give the links some room */
[data-testid="stAppDeployButton"], [data-testid="stMainMenu"] { display: none; }
header[data-testid="stHeader"] { background: rgba(17,18,20,0.92); backdrop-filter: blur(6px); }
/* Section label above a section title */
.ta-section { color: #FF8A3D; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.14em;
              text-transform: uppercase; margin: 2.2rem 0 -0.8rem 0; }

/* Small all-caps line above a title */
.ta-kicker {
    color: #FF8A3D; font-size: 0.78rem; font-weight: 600;
    letter-spacing: 0.14em; text-transform: uppercase; margin-bottom: -0.4rem;
}
.ta-sub { color: #A9A49B; font-size: 1.05rem; margin-top: -0.4rem; }

/* Hero block on the home page */
.ta-hero {
    border-radius: 22px; padding: 2.2rem 2.4rem 2rem 2.4rem; margin-bottom: 1.2rem;
    background:
      radial-gradient(1200px 300px at -10% -40%, rgba(255,138,61,0.22), transparent 60%),
      radial-gradient(700px 260px at 110% 140%, rgba(61,220,151,0.10), transparent 60%),
      #17191D;
    border: 1px solid rgba(255,255,255,0.06);
}
.ta-hero h1 { font-size: 2.9rem; line-height: 1.05; margin: 0.2rem 0 0.6rem 0; }
.ta-hero em { color: #FF8A3D; font-style: italic; }
.ta-hero p { color: #CFCAC1; font-size: 1.08rem; max-width: 720px; }

/* A handwritten-style note from the author */
.ta-note {
    border-left: 3px solid #FF8A3D; padding: 0.9rem 1.1rem; margin: 0.6rem 0 1rem 0;
    background: rgba(255,138,61,0.06); border-radius: 0 12px 12px 0; color: #DDD8CF;
}
.ta-note b { color: #ECE8E1; }

/* Stat tiles */
.ta-stat { background: #1C1E23; border: 1px solid rgba(255,255,255,0.06);
           border-radius: 16px; padding: 0.9rem 1.1rem; }
.ta-stat .n { font-family: 'Fraunces', Georgia, serif; font-size: 2rem; font-weight: 700; color: #ECE8E1; }
.ta-stat .l { color: #A9A49B; font-size: 0.85rem; }

/* Facility chips: ✓ has it, ✗ doesn't, ? unknown */
.ta-chip { display: inline-block; padding: 2px 10px; margin: 2px 4px 2px 0; border-radius: 999px;
           font-size: 0.8rem; border: 1px solid rgba(255,255,255,0.12); }
.ta-chip.yes { background: rgba(61,220,151,0.12); color: #7BE8B8; border-color: rgba(61,220,151,0.35); }
.ta-chip.no  { background: transparent; color: #7C7F87; text-decoration: line-through; }
.ta-chip.unk { background: transparent; color: #A9A49B; border-style: dashed; }

/* Value badge */
.ta-badge { padding: 2px 10px; border-radius: 999px; font-size: 0.8rem; font-weight: 600;
            color: #111214; white-space: nowrap; }

/* Bordered containers as soft cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border-radius: 16px !important; border-color: rgba(255,255,255,0.08) !important;
    transition: transform .12s ease, border-color .12s ease;
}
div[data-testid="stVerticalBlockBorderWrapper"]:hover {
    border-color: rgba(255,138,61,0.45) !important;
}
/* Rank number on result cards */
.ta-rank { font-family: 'Fraunces', Georgia, serif; color: #FF8A3D; font-size: 1.5rem;
           font-weight: 700; margin-right: 0.35rem; }

/* Buttons: rounder, a bit bolder */
.stButton > button, .stLinkButton > a, .stFormSubmitButton > button {
    border-radius: 999px !important; font-weight: 600 !important;
}
[data-testid="stMetricValue"] { font-family: 'Fraunces', Georgia, serif; font-size: 1.9rem; }
/* Let pills and segmented controls wrap instead of being cut off */
[data-testid="stButtonGroup"] > div { flex-wrap: wrap !important; overflow-x: visible !important;
                                     row-gap: 0.4rem; }
/* Long gym names in metrics: smaller and allowed to wrap */
[data-testid="stMetricValue"] > div { white-space: normal !important; }
footer { visibility: hidden; }
</style>
"""


def setup_page(title: str, icon: str = "🏋️") -> None:
    """Page config + CSS + make sure the database and model exist.

    st.set_page_config must be the first Streamlit call on every page.
    """
    # Browser tab title + icon and use the full screed width
    st.set_page_config(page_title=f"{title} · TrainAway", page_icon=icon, layout="wide")
    st.markdown(_CSS, unsafe_allow_html=True)
    _bootstrap()


def page_header(kicker: str, title: str, subtitle: str | None = None) -> None:
    """Consistent page heading: small orange kicker, serif title, grey subtitle."""
    st.markdown(f"<div class='ta-kicker'>{html.escape(kicker)}</div>", unsafe_allow_html=True)
    st.title(title)
    if subtitle:
        st.markdown(f"<div class='ta-sub'>{subtitle}</div>", unsafe_allow_html=True)


def section(label: str, title: str, caption: str | None = None) -> None:
    """A spacious section start: small orange label, title, optional caption."""
    st.markdown(f"<div class='ta-section'>{html.escape(label)}</div>", unsafe_allow_html=True)
    st.markdown(f"### {title}")
    if caption:
        st.caption(caption)


def stat_tiles(items: list[tuple[str, str]]) -> None:
    """Row of big-number tiles: [(number, label), ...]."""
    cols = st.columns(len(items))
    for col, (n, label) in zip(cols, items):
        col.markdown(f"<div class='ta-stat'><div class='n'>{n}</div><div class='l'>{label}</div></div>",
                     unsafe_allow_html=True)


@st.cache_resource(show_spinner="Warming up: preparing database and model…")
def _bootstrap() -> bool:
    """Runs once per server start: create the DB, train the model if missing.

    cache_resource (not cache_data) because this is a side effect we want
    exactly once, shared by all users of the deployed app.
    """
    init_db()
    if load_model() is None or load_metrics() is None:
        evaluate_and_train(load_gyms(), community_monthly_prices())
    return True


@st.cache_data(show_spinner=False)
def get_gyms() -> pd.DataFrame:
    """All gyms with fair price and value badge. Cached until cleared.

    Gyms that publish no price use the newest user-submitted price, if any.
    """
    return add_fair_prices(apply_user_prices(load_gyms()), load_model(), load_metrics())


@st.cache_data(show_spinner=False)
def get_metrics() -> dict | None:
    """Model metrics from ml/metrics.json (cached)."""
    return load_metrics()


def refresh_data() -> None:
    """Clear cached data after the DB or the model changed."""
    get_gyms.clear()
    get_metrics.clear()


def get_trip() -> Trip:
    """The user's trip settings, shared by all pages via session_state."""
    if "trip" not in st.session_state:
        st.session_state["trip"] = Trip()
    return st.session_state["trip"]


def trip_widget(widget, label: str, trip: Trip, attr: str, key: str, **kwargs):
    """Show a widget bound to one trip setting, so it keeps its value.

    Each widget gets a fixed key and reads its value from session_state. Without a key,
    Streamlit rebuilds a widget whose default value changed, which made the sliders jump
    back after you let go. If another page or a preset changed the trip, the widget is
    updated to match before it is drawn.
    """
    value = getattr(trip, attr)
    seen_key = f"_{key}_last"  # the trip value this widget last wrote
    changed_elsewhere = st.session_state.get(seen_key) != value
    if key not in st.session_state or changed_elsewhere:
        st.session_state[key] = value
    result = widget(label, key=key, **kwargs)
    setattr(trip, attr, result)
    st.session_state[seen_key] = result
    return result


def set_city(trip: Trip, city: str) -> None:
    """Switch the trip to another city and reset the place to its main station."""
    from utils.constants import LANDMARKS
    if city != trip.city:
        trip.city = city
        trip.place_name, (trip.lat, trip.lon) = next(iter(LANDMARKS[city].items()))


def badge_html(label: str) -> str:
    """A small coloured pill with text (colour is never the only signal)."""
    colour = BADGE_COLOURS.get(label, "#8A8F98")
    return f"<span class='ta-badge' style='background:{colour}'>{html.escape(str(label))}</span>"


def facility_state(gym: dict | pd.Series, col: str) -> str:
    """'yes', 'no' or 'unknown' for one facility of one gym."""
    known = gym.get(f"{col}_known", 1)
    if gym.get(col) == 1:
        return "yes"
    return "no" if known == 1 else "unknown"


def facility_chips(gym: dict | pd.Series) -> str:
    """HTML chips for all facilities: ✓ has it, ✗ doesn't, ? unknown."""
    out = []
    for col, label in FACILITIES.items():
        state = facility_state(gym, col)
        cls, mark = {"yes": ("yes", "✓"), "no": ("no", "✗"), "unknown": ("unk", "?")}[state]
        out.append(f"<span class='ta-chip {cls}' title='{state}'>{mark} {label}</span>")
    return "".join(out)


def facilities_text(gym: dict | pd.Series) -> str:
    """'Free weights · Sauna · …' for the facilities a gym is known to have."""
    have = [label for col, label in FACILITIES.items() if gym.get(col) == 1]
    return " · ".join(have) if have else "No facility information"


def city_label(city: str) -> str:
    return CITIES.get(city, {}).get("label", city)


def chf(value, decimals: int = 0) -> str:
    """Format a number as CHF, or '–' if missing."""
    if value is None or pd.isna(value):
        return "–"
    return f"{value:,.{decimals}f} CHF".replace(",", "'")   # Swiss thousands separator


def footer() -> None:
    """Data credits shown at the bottom of every page."""
    st.divider()
    st.caption("Prices and facilities from each gym's own website "
               "(4 and 6 Dec 2026, source link per gym). Map data © OpenStreetMap contributors, "
               "map tiles © CARTO. Travel times: transport.opendata.ch. "
               "HSG Fundamentals of Computer Science group project, built with AI assistance.")
