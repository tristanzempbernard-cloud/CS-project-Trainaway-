"""Shared Streamlit utilities: page setup, look & feel, cached data, small widgets.

Each page begins by calling `setup_page(...)` and pulls its data from
`get_gyms()`. All caching and custom CSS sit in this module, so the pages
don't each repeat it.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Streamlit caching: https://docs.streamlit.io/develop/concepts/architecture/caching
# Custom CSS via st.markdown(unsafe_allow_html=True): Streamlit docs + community
# forum examples. Font: Inter (Google Fonts), SIL Open Font License.

import html

import pandas as pd
import streamlit as st

from data.db import apply_user_prices, community_monthly_prices, init_db, load_gyms
from ml.price_model import add_fair_prices, evaluate_and_train, load_metrics, load_model
from utils.constants import BADGE_STYLES, CITIES, FACILITIES, ROOT_DIR, THEME
from utils.scoring import Trip

# One accent colour, used sparingly (buttons, active menu item, highlights).
ACCENT = THEME["accent"]

# Look & feel
# Every colour comes from THEME (utils/constants.py) as a CSS variable, so
# changing one value updates it everywhere. Should Google Fonts fail to load,
# the browser simply uses the system font.
_CSS_VARS = "\n".join(f"    --ta-{k.replace('_', '-')}: {v};" for k, v in THEME.items())
_CSS = """
<style>
:root {
""" + _CSS_VARS + """
    --ta-radius-card: 20px;
    --ta-radius-header: 26px;
    --ta-shadow: 0 1px 2px rgba(20, 32, 28, 0.04), 0 8px 24px rgba(20, 32, 28, 0.05);
    --ta-font: 'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif;
}
html, body, .stApp, .stMarkdown, p, li, label, button, input, textarea {
    font-family: var(--ta-font);
}
h1, h2, h3, h4 { font-family: var(--ta-font) !important; letter-spacing: -0.02em; color: var(--ta-text); }
.block-container { padding: 5.5rem 2rem 4rem 2rem; max-width: 1280px; }
/* One spacing unit (16 px) between all blocks, rows and cards */
[data-testid="stVerticalBlock"] { gap: 1rem; }
/* Streamlit pulls every markdown block 16 px up (to swallow the margin of a
   last paragraph). Our own HTML blocks have no such margin, so undo it;
   otherwise the gap below them shrinks to almost nothing. */
[data-testid="stMarkdownContainer"]:has(> .ta-header, > .ta-note, > .ta-stats, > .ta-card-body) {
    margin-bottom: 0;
}
h2, h3 { margin-top: 1.4rem !important; }
footer { visibility: hidden; }
[data-testid="stAppDeployButton"], [data-testid="stMainMenu"] { display: none; }

/* Top menu: a white bar with a thin line below, menu items as rounded pills */
header[data-testid="stHeader"] {
    background: rgba(255, 255, 255, 0.94); backdrop-filter: blur(6px);
    border-bottom: 1px solid var(--ta-border);
}
[data-testid="stTopNav"] { gap: 0.35rem; }
a[data-testid="stTopNavLink"] {
    border-radius: 999px; padding: 0.35rem 0.95rem; color: var(--ta-text-muted);
    transition: background .12s ease, color .12s ease;
}
a[data-testid="stTopNavLink"] p { font-weight: 500; }
a[data-testid="stTopNavLink"]:hover { background: var(--ta-bg); color: var(--ta-text); }
a[data-testid="stTopNavLink"][aria-current="page"] { background: var(--ta-accent-tint); }
a[data-testid="stTopNavLink"][aria-current="page"] p { font-weight: 650; color: var(--ta-accent); }
a[data-testid="stTopNavLink"][aria-current="page"] [data-testid="stIconMaterial"] { color: var(--ta-accent); }

/* Page header: white card, big bold title, short grey line below */
.ta-header {
    background: var(--ta-surface); border: 1px solid var(--ta-border);
    border-radius: var(--ta-radius-header); box-shadow: var(--ta-shadow);
    padding: 2rem 2.25rem;
}
.ta-header h1 { font-size: 2.6rem; line-height: 1.1; font-weight: 750; margin: 0 0 0.5rem 0;
                padding: 0; }
.ta-header p { color: var(--ta-text-muted); font-size: 1.05rem; line-height: 1.55;
               max-width: 760px; margin: 0; }
.ta-header [data-testid="stHeaderActionElements"] { display: none; }

/* A short note from the team */
.ta-note {
    background: var(--ta-surface); border: 1px solid var(--ta-border);
    border-radius: var(--ta-radius-card); padding: 1rem 1.25rem; color: var(--ta-text);
}
.ta-note b { color: var(--ta-text); }

/* Captions (st.caption) sit on the page, partly over the background photo:
   use the darker caption colour instead of Streamlit's light grey
   (Streamlit also makes captions 40 % transparent; undo that). */
[data-testid="stCaptionContainer"] { opacity: 1 !important; }
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
    color: var(--ta-text-caption) !important;
}
/* Section titles (### in section()) */
h3 { font-size: 1.45rem !important; font-weight: 700 !important; }

/* Stat tiles: small white tiles, big number, small label below */
.ta-stats { display: grid; grid-template-columns: repeat(var(--n), minmax(0, 1fr)); gap: 1rem; }
.ta-stat { background: var(--ta-surface); border: 1px solid var(--ta-border);
           border-radius: 16px; padding: 1rem 1.25rem; }
.ta-stat .n { font-size: 1.75rem; font-weight: 700; color: var(--ta-text); line-height: 1.2; }
.ta-stat .l { color: var(--ta-text-muted); font-size: 0.85rem; margin-top: 0.15rem; }

/* Cards: bordered containers made with card(), and forms */
div[class*="st-key-ta-card"], [data-testid="stForm"] {
    background: var(--ta-surface); border: 1px solid var(--ta-border) !important;
    border-radius: var(--ta-radius-card) !important; box-shadow: var(--ta-shadow);
    padding: 1.5rem;
}
div[class*="st-key-ta-card"] h3 { margin-top: 0.2rem !important; }

/* Charts and the map sit in the same white, rounded frame as the cards */
[data-testid="stPlotlyChart"] {
    background: var(--ta-surface); border: 1px solid var(--ta-border);
    border-radius: var(--ta-radius-card); padding: 0.5rem 0.75rem; overflow: hidden;
}

/* Number row at the bottom of a result card: cost / travel / score */
/* Result card: title (max. 2 lines), badge + option, then three equal number
   columns. Cards in one row get the same height and the number row sits at
   the bottom, so numbers and buttons line up across the row. */
[data-testid="stColumn"]:has([class*="st-key-ta-card"]) > [data-testid="stVerticalBlock"] { height: 100%; }
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-ta-card"]) { flex: 1 1 auto; }
[class*="st-key-ta-card"] > [data-testid="stElementContainer"]:has(.ta-card-body) { flex: 1 1 auto; }
[data-testid="stElementContainer"]:has(> [data-testid="stMarkdown"] .ta-card-body) [data-testid="stMarkdown"],
[data-testid="stMarkdown"]:has(.ta-card-body) > div,
[data-testid="stMarkdownContainer"]:has(> .ta-card-body) { height: 100%; }
.ta-card-body { display: flex; flex-direction: column; height: 100%; }
.ta-card-title { font-weight: 650; font-size: 1.05rem; line-height: 1.4;
                 display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical;
                 overflow: hidden; }
.ta-rank { color: var(--ta-text-muted); font-weight: 600; margin-right: 0.35rem; }
.ta-card-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 0.5rem;
                margin: 0.6rem 0 1rem 0; min-height: 1.6rem; color: var(--ta-text-muted);
                font-size: 0.88rem; }
.ta-kpis { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 0.75rem;
           margin-top: auto; padding-top: 1rem; border-top: 1px solid var(--ta-border); }
.ta-kpis b { display: block; font-size: 1.15rem; font-weight: 650; color: var(--ta-text);
             line-height: 1.3; white-space: nowrap; }
.ta-kpis span { display: block; font-size: 0.8rem; color: var(--ta-text-muted); margin-top: 0.15rem; }

/* Facility chips: ✓ has it, ✗ doesn't, ? unknown */
.ta-chip { display: inline-block; padding: 2px 10px; margin: 2px 4px 2px 0; border-radius: 999px;
           font-size: 0.8rem; border: 1px solid var(--ta-border); background: var(--ta-surface); }
.ta-chip.yes { background: var(--ta-signal-tint); color: var(--ta-signal-text);
               border-color: transparent; }
.ta-chip.no  { color: var(--ta-text-muted); text-decoration: line-through; }
.ta-chip.unk { color: var(--ta-text-muted); border-style: dashed; }

/* Value badge: dark text on a light tint */
.ta-badge { display: inline-block; padding: 2px 10px; border-radius: 999px; font-size: 0.78rem;
            font-weight: 600; white-space: nowrap; vertical-align: middle; }

/* Buttons and metrics */
.stButton > button, .stLinkButton > a, .stFormSubmitButton > button { font-weight: 600 !important; }
[data-testid="stMetricValue"] { font-size: 1.9rem; }
[data-testid="stMetricValue"] > div { white-space: normal !important; }
/* Let pills and segmented controls wrap instead of being cut off */
[data-testid="stButtonGroup"] > div { flex-wrap: wrap !important; overflow-x: visible !important;
                                     row-gap: 0.4rem; }
/* Narrow screens: less padding, smaller titles */
@media (max-width: 640px) {
    .block-container { padding-left: 1rem; padding-right: 1rem; padding-top: 4.5rem; }
    .ta-header { padding: 1.4rem 1.25rem; border-radius: 20px; }
    .ta-header h1 { font-size: 1.9rem; }
    div[class*="st-key-ta-card"], [data-testid="stForm"] { padding: 1.1rem; }
    .ta-stats { grid-template-columns: minmax(0, 1fr); }
    [data-testid="stPlotlyChart"] { padding: 0.25rem; border-radius: 16px; }
}
</style>
"""


# Optional background photo
# Drop exactly ONE image into static/ called background.jpg (or .jpeg / .png / .webp).
# Streamlit exposes that folder at app/static/ (enableStaticServing in
# .streamlit/config.toml). A translucent overlay in the page colour sits on
# top of the photo to keep text, cards and charts legible. No file = plain grey page.
_BG_NAMES = ["background.jpg", "background.jpeg", "background.png", "background.webp"]
_BG_VEIL = "rgba(246, 247, 248, 0.80), rgba(246, 247, 248, 0.94)"   # THEME["bg"], top -> bottom


def _background_css() -> str:
    """CSS rules for the background photo, or '' when static/ holds none."""
    found = next((n for n in _BG_NAMES if (ROOT_DIR / "static" / n).is_file()), None)
    if not found:
        return ""
    return f"""
<style>
.stApp {{
    background: linear-gradient({_BG_VEIL}), url("app/static/{found}") center / cover fixed;
}}
[data-testid="stAppViewContainer"], [data-testid="stMain"] {{ background: transparent; }}
/* Phones handle 'fixed' badly: let the photo scroll with the page there */
@media (max-width: 640px) {{ .stApp {{ background-attachment: scroll; }} }}
</style>
"""


def setup_page(title: str, icon: str = ":material/fitness_center:") -> None:
    """Page configuration, CSS, and a check that the database and model exist.

    st.set_page_config has to be the very first Streamlit call on each page.
    """
    # Browser tab title + icon and use the full screen width
    st.set_page_config(page_title=f"{title} · TrainAway", page_icon=icon, layout="wide")
    st.markdown(_CSS + _background_css(), unsafe_allow_html=True)
    _bootstrap()


def page_header(title: str, subtitle: str | None = None) -> None:
    """A white card holding the page heading: large bold title with a short grey line underneath.

    The subtitle can include basic HTML (such as <b>), so we skip escaping it.
    """
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    st.markdown(f"<div class='ta-header'><h1>{html.escape(title)}</h1>{sub}</div>",
                unsafe_allow_html=True)


def section(title: str, caption: str | None = None) -> None:
    """Start a spacious section with a title and an optional grey caption."""
    st.markdown(f"### {title}")
    if caption:
        st.caption(caption)


def card(key: str):
    """Render a white card using a bordered container. The key assigns it a CSS class."""
    return st.container(border=True, key=f"ta-card-{key}")


def card_html(title: str, kpis: list[tuple[str, str]], badge: str = "", meta: str = "",
              rank: int | None = None) -> str:
    """HTML markup for the body of a result card: title, badge with grey meta text, number row.

    `badge` arrives as ready-made HTML (badge_html); everything else gets escaped here.
    """
    num = f"<span class='ta-rank'>{rank}.</span>" if rank is not None else ""
    meta_html = f"<span>{html.escape(meta)}</span>" if meta else ""
    return (f"<div class='ta-card-body'>"
            f"<div class='ta-card-title' title='{html.escape(title)}'>{num}{html.escape(title)}</div>"
            f"<div class='ta-card-meta'>{badge}{meta_html}</div>"
            f"{kpi_row(kpis)}</div>")


def kpi_row(items: list[tuple[str, str]]) -> str:
    """HTML for the number row at the bottom of a card: [(value, label), ...]."""
    cells = "".join(f"<div><b>{html.escape(v)}</b><span>{html.escape(label)}</span></div>"
                    for v, label in items)
    return f"<div class='ta-kpis'>{cells}</div>"


def stat_tiles(items: list[tuple[str, str]]) -> None:
    """A strip of small white tiles: [(number, label), ...]. Large figure, label beneath.

    One CSS grid rather than st.columns, so every tile gets the same height.
    """
    tiles = "".join(f"<div class='ta-stat'><div class='n'>{n}</div><div class='l'>{label}</div></div>"
                    for n, label in items)
    st.markdown(f"<div class='ta-stats' style='--n:{len(items)}'>{tiles}</div>",
                unsafe_allow_html=True)


@st.cache_resource(show_spinner="Starting up: getting the database and model ready…")
def _bootstrap() -> bool:
    """Runs once per server start: sets up the database and trains the model if it is missing.

    We use cache_resource rather than cache_data because this is a side effect
    that must happen exactly once and be shared by all users of the deployed app.
    """
    init_db()
    if load_model() is None or load_metrics() is None:
        evaluate_and_train(load_gyms(), community_monthly_prices())
    return True


@st.cache_data(show_spinner=False)
def get_gyms() -> pd.DataFrame:
    """Every gym with its fair price and value badge. Stays cached until cleared.

    When a gym doesn't publish a price, the newest user-submitted one is used, if there is one.
    """
    return add_fair_prices(apply_user_prices(load_gyms()), load_model(), load_metrics())


@st.cache_data(show_spinner=False)
def get_metrics() -> dict | None:
    """Model metrics read from ml/metrics.json (cached)."""
    return load_metrics()


def refresh_data() -> None:
    """Clear the cached data once the DB or the model has changed."""
    get_gyms.clear()
    get_metrics.clear()


def get_trip() -> Trip:
    """The user's trip settings, available to every page through session_state."""
    if "trip" not in st.session_state:
        st.session_state["trip"] = Trip()
    return st.session_state["trip"]


def trip_widget(widget, label: str, trip: Trip, attr: str, key: str, **kwargs):
    """Show a widget tied to one trip setting, so the chosen value sticks.

    Every widget gets a fixed key and reads its value from session_state. Without
    a key, Streamlit rebuilds a widget whose default has changed, so a slider would
    snap back after the user lets go. If another page or a preset changed the
    trip, the widget is updated to match before it is drawn.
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
    """Switch the trip to another city and reset the place to that city's main station."""
    from utils.constants import LANDMARKS
    if city != trip.city:
        trip.city = city
        trip.place_name, (trip.lat, trip.lon) = next(iter(LANDMARKS[city].items()))


def badge_html(label: str) -> str:
    """Compact pill with text: dark lettering on a light tint (colour is never the only signal)."""
    fg, bg = BADGE_STYLES.get(label, BADGE_STYLES["Not rated"])
    return (f"<span class='ta-badge' style='color:{fg};background:{bg}'>"
            f"{html.escape(str(label))}</span>")


def facility_state(gym: dict | pd.Series, col: str) -> str:
    """Return 'yes', 'no' or 'unknown' for one facility of one gym."""
    known = gym.get(f"{col}_known", 1)
    if gym.get(col) == 1:
        return "yes"
    return "no" if known == 1 else "unknown"


def facility_chips(gym: dict | pd.Series) -> str:
    """HTML chips for every facility: ✓ available, ✗ not available, ? unknown."""
    out = []
    for col, label in FACILITIES.items():
        state = facility_state(gym, col)
        cls, mark = {"yes": ("yes", "✓"), "no": ("no", "✗"), "unknown": ("unk", "?")}[state]
        out.append(f"<span class='ta-chip {cls}' title='{state}'>{mark} {label}</span>")
    return "".join(out)


def facilities_text(gym: dict | pd.Series) -> str:
    """A list such as 'Free weights · Sauna · …' of the facilities a gym is known to have."""
    have = [label for col, label in FACILITIES.items() if gym.get(col) == 1]
    return " · ".join(have) if have else "No facility information"


def city_label(city: str) -> str:
    return CITIES.get(city, {}).get("label", city)


def chf(value, decimals: int = 0) -> str:
    """Show a number in CHF, or '–' when it is missing."""
    if value is None or pd.isna(value):
        return "–"
    return f"{value:,.{decimals}f} CHF".replace(",", "'")   # Swiss thousands separator


def footer() -> None:
    """Attribution shown at the foot of every page."""
    st.divider()
    st.caption("Prices and facilities sourced from each gym's own website (collected on 4 and 6 "
               "Dec 2026, with a source link for every gym). Map data © OpenStreetMap "
               "contributors, map tiles © CARTO. Travel times via transport.opendata.ch. Group "
               "project for the HSG Fundamentals and Methods of Computer Science course, built "
               "with AI assistance.")
