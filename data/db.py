"""SQLite database layer for TrainAway. Every bit of SQL in the project lives here.

Pages and the model never build queries themselves; they call the functions
below, so the schema stays in one place.

Tables
    gyms         one row per gym: prices and facilities (collected with AI assistance)
                 from data/gyms_prices.csv, plus derived features (ml/features.py)
    user_prices  prices that app users submitted through the "Add a price" form
    api_cache    raw JSON answers from external APIs, so the app keeps working
                 (and stays fast) when an API is slow or down
    meta         small key/value store (e.g. the fingerprint of the loaded CSV)

The file trainaway.db gets created automatically on first start.
"""

# Sources:
# sqlite3 usage follows the course unit "Databases" (FCS-BWL-07) and
# https://docs.python.org/3/library/sqlite3.html
# Built with Claude (Anthropic) AI assistance during development

import hashlib
import json
import sqlite3
from contextlib import contextmanager
from datetime import datetime, timedelta
from typing import Iterator

import pandas as pd

from ml.features import enrich, monthly_price
from utils.constants import CSV_PATH, DB_PATH

# Price types a user may submit, mapped to the CSV column they correspond to.
PRICE_TYPES = {
    "Day pass": "day_pass_chf",
    "10-entry card": "ten_entry_chf",
    "1 month (no contract)": "one_month_chf",
    "Monthly rate on 12-month contract": "monthly_on_12m_contract_chf",
    "Annual (paid up front)": "annual_chf",
}

# Plausibility limits (CHF) for user submissions. They catch typos such as
# "7990" instead of "799" while still accepting genuine premium clubs.
PRICE_LIMITS = {
    "day_pass_chf": (5, 80),
    "ten_entry_chf": (40, 600),
    "one_month_chf": (20, 500),
    "monthly_on_12m_contract_chf": (15, 400),
    "annual_chf": (150, 4000),
}


@contextmanager
def get_conn() -> Iterator[sqlite3.Connection]:
    """Open a connection, commit if everything succeeds, and always close it.

    Using a context manager (`with get_conn() as conn:`) means the file gets
    closed even when an error happens halfway, which prevents "database is
    locked" errors on Streamlit Cloud.
    """
    # timeout = 10: if another user is writing at that moment, wait up to 10s
    conn = sqlite3.connect(DB_PATH, timeout=10)
    try:
        yield conn
        conn.commit()
    finally:
        conn.close()


def _csv_fingerprint() -> str:
    """MD5 hash of the CSV file, used to spot when the data file has been edited."""
    return hashlib.md5(CSV_PATH.read_bytes()).hexdigest()


def init_db() -> None:
    """Create any tables that are missing and (re)load the gym CSV if it has changed.

    Safe to call at every app start: if the database is already up to date,
    nothing happens. A reload never deletes user submissions.
    """
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS user_prices (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                gym_id       TEXT NOT NULL,
                price_type   TEXT NOT NULL,      -- CSV column name, e.g. annual_chf
                amount_chf   REAL NOT NULL,
                source_url   TEXT,
                note         TEXT,
                submitted_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS api_cache (
                cache_key  TEXT PRIMARY KEY,
                payload    TEXT NOT NULL,        -- JSON text
                fetched_at TEXT NOT NULL
            );
            CREATE TABLE IF NOT EXISTS meta (
                key   TEXT PRIMARY KEY,
                value TEXT
            );
            """
        )
        row = conn.execute("SELECT value FROM meta WHERE key='csv_md5'").fetchone()
        has_gyms = conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='gyms'"
        ).fetchone()

    fingerprint = _csv_fingerprint()
    if has_gyms and row and row[0] == fingerprint:
        return  # already loaded this exact CSV

    raw = pd.read_csv(CSV_PATH)
    gyms = enrich(raw)
    with get_conn() as conn:
        # to_sql with if_exists="replace" rebuilds the gyms table in one go.
        gyms.to_sql("gyms", conn, if_exists="replace", index=False)
        conn.execute("CREATE UNIQUE INDEX IF NOT EXISTS idx_gyms_id ON gyms(gym_id)")
        conn.execute(
            "INSERT OR REPLACE INTO meta(key, value) VALUES ('csv_md5', ?)", (fingerprint,)
        )


# Reading gyms
def load_gyms(city: str | None = None) -> pd.DataFrame:
    """Fetch all gyms as a DataFrame (optionally only those of one city)."""
    query = "SELECT * FROM gyms"
    params: tuple = ()
    if city:
        query += " WHERE city = ?"
        params = (city,)
    with get_conn() as conn:
        return pd.read_sql_query(query + " ORDER BY name", conn, params=params)


def get_gym(gym_id: str) -> dict | None:
    """Look up one gym by id and return it as a dict, or None if that id does not exist."""
    with get_conn() as conn:
        conn.row_factory = sqlite3.Row
        row = conn.execute("SELECT * FROM gyms WHERE gym_id = ?", (gym_id,)).fetchone()
    return dict(row) if row else None


# User-submitted prices
def validate_price(price_type: str, amount: float) -> str | None:
    """Check whether the price looks implausible: return an error message if so, otherwise None."""
    low, high = PRICE_LIMITS[price_type]
    if not low <= amount <= high:
        return f"That looks unusual: we accept {low}–{high} CHF for this price type."
    return None


def add_user_price(gym_id: str, price_type: str, amount: float,
                   source_url: str = "", note: str = "") -> int:
    """Save a price a user found and return the id of the new row.

    Values go in through '?' placeholders and are never pasted into the SQL
    string, which stops SQL injection from the form fields.
    """
    error = validate_price(price_type, amount)
    if error:
        raise ValueError(error)
    with get_conn() as conn:
        cur = conn.execute(
            "INSERT INTO user_prices (gym_id, price_type, amount_chf, source_url, note, submitted_at)"
            " VALUES (?, ?, ?, ?, ?, ?)",
            (gym_id, price_type, float(amount), source_url.strip(), note.strip(),
             datetime.now().isoformat(timespec="seconds")),
        )
        return int(cur.lastrowid)


def load_user_prices(gym_id: str | None = None) -> pd.DataFrame:
    """List user submissions together with the gym name, newest first."""
    query = (
        "SELECT u.*, g.name, g.city FROM user_prices u "
        "LEFT JOIN gyms g ON g.gym_id = u.gym_id"
    )
    params: tuple = ()
    if gym_id:
        query += " WHERE u.gym_id = ?"
        params = (gym_id,)
    with get_conn() as conn:
        return pd.read_sql_query(query + " ORDER BY u.submitted_at DESC", conn, params=params)


def apply_user_prices(gyms: pd.DataFrame) -> pd.DataFrame:
    """Fall back to user-submitted prices for gyms that publish no price at all.

    Rule: a submitted price never replaces a price with a source on the gym's
    website. It only fills in a gym where every price column is blank, using
    the newest submission of each price type. Those gyms get
    price_from_user = True so the app can label the price "user-submitted".
    """
    gyms = gyms.copy()
    gyms["price_from_user"] = False
    subs = load_user_prices()
    if subs.empty:
        return gyms
    price_cols = list(PRICE_TYPES.values())
    no_price = gyms[price_cols].isna().all(axis=1)
    latest = subs.sort_values("submitted_at").groupby(["gym_id", "price_type"])["amount_chf"].last()
    for (gym_id, ptype), amount in latest.items():
        mask = no_price & (gyms["gym_id"] == gym_id)
        if mask.any() and ptype in price_cols:
            gyms.loc[mask, ptype] = amount
            gyms.loc[mask, "price_from_user"] = True
    return gyms


def community_monthly_prices() -> dict[str, float]:
    """Monthly-equivalent price per gym, worked out from user submissions only.

    Only the newest submission of each price type counts. The same rule as for
    published prices (ml/features.monthly_price) applies, so community prices
    can be compared directly with the ones collected with AI assistance.
    """
    subs = load_user_prices()
    result: dict[str, float] = {}
    if subs.empty:
        return result
    latest = subs.sort_values("submitted_at").groupby(["gym_id", "price_type"]).last()
    for gym_id, grp in latest.groupby(level=0):
        row = {ptype: amt for (_, ptype), amt in grp["amount_chf"].items()}
        value, _ = monthly_price(pd.Series(row))
        if value is not None:
            result[gym_id] = value
    return result


# API cache
def cache_get(key: str, max_age: timedelta | None = None) -> object | None:
    """Return a cached API answer, or None if there is none or it is older than max_age.

    max_age=None accepts answers of any age. We use that as a fallback when the
    live API call fails, since an old answer beats getting nothing at all.
    """
    with get_conn() as conn:
        row = conn.execute(
            "SELECT payload, fetched_at FROM api_cache WHERE cache_key = ?", (key,)
        ).fetchone()
    if not row:
        return None
    if max_age is not None:
        age = datetime.now() - datetime.fromisoformat(row[1])
        if age > max_age:
            return None
    return json.loads(row[0])


def cache_put(key: str, payload: object) -> None:
    """Write an API answer to the cache (any JSON-serialisable object)."""
    with get_conn() as conn:
        conn.execute(
            "INSERT OR REPLACE INTO api_cache (cache_key, payload, fetched_at) VALUES (?, ?, ?)",
            (key, json.dumps(payload), datetime.now().isoformat(timespec="seconds")),
        )


def db_stats() -> dict[str, int]:
    """Row counts used by the Home page and the Add a price page."""
    with get_conn() as conn:
        return {
            "gyms": conn.execute("SELECT COUNT(*) FROM gyms").fetchone()[0],
            "priced_gyms": conn.execute(
                "SELECT COUNT(*) FROM gyms WHERE monthly_price_chf IS NOT NULL").fetchone()[0],
            "user_prices": conn.execute("SELECT COUNT(*) FROM user_prices").fetchone()[0],
            "cached_api_answers": conn.execute("SELECT COUNT(*) FROM api_cache").fetchone()[0],
        }
