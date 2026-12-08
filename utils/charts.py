"""All Plotly figures used by the pages, in one place.

Pages call these functions and pass the result to st.plotly_chart. Keeping
the figure code here means the pages stay short and all charts share the
same colours and style.
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# Plotly Express docs: https://plotly.com/python/plotly-express/
# Map: go.Scattermap, basemap tiles from CARTO on OpenStreetMap data (no API key needed).
# Layout reworked with Claude (Anthropic) on 2026-12-08: light Plotly theme,
# colours from THEME, light carto-positron basemap.

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.constants import BADGE_COLOURS, CITIES, THEME

PRIMARY = THEME["accent"]      # single-series / highlight colour (dark lake blue)
MUTED = THEME["muted_mark"]    # "other" / reference marks
TEXT = THEME["text"]
TEXT_MUTED = THEME["text_muted"]
GRID = THEME["grid"]
SURFACE = THEME["surface"]
FONT = "Inter, system-ui, -apple-system, Segoe UI, sans-serif"
# Several lines in one chart (stay-length curve): fixed order, checked for
# colour-blind separation on white. The first one is the app's accent.
SERIES = [PRIMARY, "#F47230", "#00B894", "#F2A600", "#EE7FAC", "#6A4CE2"]
FEATURE_LABELS = {
    "has_free_weights": "Free weights",
    "has_machines": "Machines",
    "weekly_hours": "Opening hours per week",
    "is_chain": "Chain (vs independent)",
    "competitors_1km": "Other gyms within 1 km",
    "city": "City",
    "dist_centre_km": "Distance to main station",
    "has_sauna": "Sauna",
    "has_classes": "Group classes",
    "is_24_7": "Open 24/7",
    "is_crossfit": "CrossFit box",
    "is_premium_or_women": "Premium / women-only",
}


def _style(fig: go.Figure, height: int = 380) -> go.Figure:
    """Shared light layout: white background, faint grid, compact margins."""
    fig.update_layout(height=height, margin=dict(l=10, r=24, t=48, b=10),
                      template="plotly_white",
                      plot_bgcolor=SURFACE, paper_bgcolor=SURFACE,
                      font=dict(family=FONT, color=TEXT, size=13),
                      title_font=dict(family=FONT, size=16, color=TEXT, weight=600),
                      hoverlabel=dict(bgcolor=SURFACE, font_color=TEXT, bordercolor=THEME["border"],
                                      font_family=FONT, namelength=-1),
                      legend_title_text="")
    fig.update_xaxes(showgrid=True, gridcolor=GRID, zeroline=False, linecolor=THEME["border"],
                     tickfont_color=TEXT_MUTED, title_font_color=TEXT_MUTED)
    # ticklabelstandoff: room between the axis and its labels (city names etc.)
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False, linecolor=THEME["border"],
                     tickfont_color=TEXT_MUTED, title_font_color=TEXT_MUTED, ticklabelstandoff=10)
    fig.update_xaxes(ticklabelstandoff=4)
    return fig


def gym_map(results: pd.DataFrame, city: str, user_lat: float, user_lon: float,
            extra_osm: list[dict] | None = None) -> go.Figure:
    """Map of ranked gyms coloured by value badge, plus the user's location.

    Grey dots = gyms OpenStreetMap knows about but that are not in our price
    dataset (from the live Overpass API, if reachable).
    """
    fig = go.Figure()
    if extra_osm:
        fig.add_trace(go.Scattermap(
            lat=[g["lat"] for g in extra_osm], lon=[g["lon"] for g in extra_osm],
            mode="markers", marker=dict(size=8, color="#8C959C", opacity=0.7),
            name="Other gyms (OSM, no price data)",
            text=[g["name"] for g in extra_osm], hoverinfo="text"))
    for label, colour in BADGE_COLOURS.items():
        sub = results[results["value_label"] == label]
        if sub.empty:
            continue
        fig.add_trace(go.Scattermap(
            lat=sub["lat"], lon=sub["lon"], mode="markers",
            marker=dict(size=14, color=colour, opacity=0.95), name=label,
            text=[f"<b>{n}</b><br>{o}: {c:.0f} CHF for your stay<br>{t:.0f} min away"
                  for n, o, c, t in zip(sub["name"], sub["best_option"],
                                        sub["total_cost_chf"], sub["travel_min"])],
            hoverinfo="text"))
    fig.add_trace(go.Scattermap(
        lat=[user_lat], lon=[user_lon], mode="markers",
        marker=dict(size=20, color=PRIMARY, symbol="circle"),
        name="You are staying here", text=["You are staying here"], hoverinfo="text"))
    # carto-positron: a free light basemap (CARTO, built on OpenStreetMap data)
    # that matches the app's light theme. No API key needed.
    fig.update_layout(
        map=dict(style="carto-positron", center=dict(lat=user_lat, lon=user_lon),
                 zoom=CITIES[city]["zoom"]),
        height=540, margin=dict(l=0, r=0, t=0, b=0), paper_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT, color=TEXT),
        hoverlabel=dict(bgcolor=SURFACE, font_color=TEXT, bordercolor=THEME["border"],
                        namelength=-1),   # never cut a name short ("You are stay...")
        legend=dict(orientation="h", yanchor="top", y=0.99, xanchor="left", x=0.01,
                    bgcolor="rgba(255,255,255,0.92)", bordercolor=THEME["border"], borderwidth=1,
                    font=dict(color=TEXT)))
    return fig


def cost_options_bar(options: list[dict]) -> go.Figure:
    """Horizontal bar chart: total cost of each access option for the stay."""
    df = pd.DataFrame(options).sort_values("total_chf", ascending=False)
    colours = [PRIMARY if i == len(df) - 1 else MUTED for i in range(len(df))]
    fig = go.Figure(go.Bar(
        x=df["total_chf"], y=df["option"], orientation="h", marker_color=colours,
        text=[f"{v:.0f} CHF" for v in df["total_chf"]], textposition="outside",
        customdata=df["detail"], hovertemplate="%{y}: %{x:.0f} CHF<br>%{customdata}<extra></extra>"))
    fig.update_layout(title="Total cost for your stay (cheapest highlighted)", xaxis_title="CHF")
    fig.update_xaxes(range=[0, df["total_chf"].max() * 1.25])
    return _style(fig, height=110 + 45 * len(df))


def real_vs_fair_scatter(gyms: pd.DataFrame, highlight_id: str | None = None) -> go.Figure:
    """Scatter of real monthly price vs. model fair price, one dot per gym.

    Dots below the diagonal are cheaper than the model expects (good value).
    """
    df = gyms[gyms["monthly_price_chf"].notna() & gyms["fair_price_chf"].notna()].copy()
    fig = px.scatter(df, x="fair_price_chf", y="monthly_price_chf", color="value_label",
                     color_discrete_map=BADGE_COLOURS, hover_name="name",
                     hover_data={"city": True, "fair_price_chf": ":.0f",
                                 "monthly_price_chf": ":.0f", "value_label": False},
                     labels={"fair_price_chf": "Fair price predicted by model (CHF/month)",
                             "monthly_price_chf": "Real price (CHF/month)"})
    fig.update_traces(marker=dict(size=10, line=dict(width=1, color=SURFACE)))
    lo = min(df["fair_price_chf"].min(), df["monthly_price_chf"].min()) * 0.9
    hi = max(df["fair_price_chf"].max(), df["monthly_price_chf"].max()) * 1.05
    fig.add_trace(go.Scatter(x=[lo, hi], y=[lo, hi], mode="lines", name="Real = fair",
                             line=dict(color="#8C959C", dash="dash", width=2)))
    if highlight_id is not None and highlight_id in set(df["gym_id"]):
        h = df[df["gym_id"] == highlight_id].iloc[0]
        fig.add_trace(go.Scatter(x=[h["fair_price_chf"]], y=[h["monthly_price_chf"]],
                                 mode="markers+text", text=["this gym"], textposition="top center",
                                 marker=dict(size=22, color="rgba(0,0,0,0)",
                                             line=dict(width=3, color=PRIMARY)),
                                 name="This gym"))
    fig.update_layout(title="Real vs. fair price (below the line = cheaper than expected)",
                      legend=dict(orientation="h", y=-0.18))   # below: no cut-off on the right
    return _style(fig, height=470)


def feature_importance_bar(importances: dict[str, float]) -> go.Figure:
    """Which features the Random Forest relies on most."""
    df = pd.DataFrame({"feature": [FEATURE_LABELS.get(k, k) for k in importances],
                       "importance": list(importances.values())}).sort_values("importance")
    fig = go.Figure(go.Bar(x=df["importance"], y=df["feature"], orientation="h",
                           marker_color=PRIMARY,
                           hovertemplate="%{y}: %{x:.1%}<extra></extra>"))
    fig.update_layout(title="Feature importance (Random Forest)", xaxis_tickformat=".0%")
    return _style(fig, height=420)


def ridge_coefficients_bar(coefs: dict[str, float]) -> go.Figure:
    """Ridge coefficients: CHF/month effect of each feature."""
    df = pd.DataFrame({"feature": list(coefs), "chf": list(coefs.values())})
    df["feature"] = df["feature"].apply(
        lambda f: "City: " + f.split("_", 1)[1] if f.startswith("city_") else FEATURE_LABELS.get(f, f))
    df = df.sort_values("chf")
    fig = go.Figure(go.Bar(x=df["chf"], y=df["feature"], orientation="h",
                           marker_color=[BADGE_COLOURS["Pricey"] if v > 0 else BADGE_COLOURS["Good value"]
                                         for v in df["chf"]],
                           hovertemplate="%{y}: %{x:+.1f} CHF/month<extra></extra>"))
    fig.update_layout(title="Ridge: effect on monthly price (CHF)", xaxis_title="CHF per month")
    return _style(fig, height=440)


def model_comparison_bar(results: dict) -> go.Figure:
    """Mean absolute error of each model under both validation schemes."""
    rows = []
    for model, r in results.items():
        rows.append({"model": model, "validation": "Unseen brands (GroupKFold)",
                     "MAE": r["grouped_cv"]["MAE"]})
        rows.append({"model": model, "validation": "Random split (KFold)",
                     "MAE": r["random_cv"]["MAE"]})
    df = pd.DataFrame(rows)
    fig = px.bar(df, x="model", y="MAE", color="validation", barmode="group", text="MAE",
                 color_discrete_sequence=[PRIMARY, MUTED],
                 labels={"MAE": "Mean absolute error (CHF/month)", "model": ""})
    fig.update_traces(texttemplate="%{text:.1f}", textposition="outside")
    # Legend above the bars: below them it collided with the tilted model
    # names on narrow screens.
    fig.update_layout(title="Prediction error: lower is better",
                      legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0))
    fig = _style(fig, height=440)
    fig.update_layout(margin=dict(l=10, r=24, t=96, b=10), title_y=0.97)  # title, then legend
    return fig


def compare_cost_bar(rows: pd.DataFrame) -> go.Figure:
    """Compare page: cheapest total cost of each selected gym (winner highlighted)."""
    cheapest = rows["total_cost_chf"].min()
    colours = [PRIMARY if v == cheapest else MUTED for v in rows["total_cost_chf"]]
    fig = go.Figure(go.Bar(x=rows["name"], y=rows["total_cost_chf"], marker_color=colours,
                           text=[f"{v:.0f} CHF" for v in rows["total_cost_chf"]],
                           textposition="outside",
                           customdata=rows["best_option"],
                           hovertemplate="%{x}<br>%{y:.0f} CHF via %{customdata}<extra></extra>"))
    fig.update_layout(title="Cheapest total cost for your stay", yaxis_title="CHF")
    fig.update_yaxes(range=[0, rows["total_cost_chf"].max() * 1.2])
    return _style(fig)


def price_distribution(gyms: pd.DataFrame) -> go.Figure:
    """Model doc chart: monthly prices per city (one dot per gym)."""
    df = gyms[gyms["monthly_price_chf"].notna()]
    fig = px.strip(df, x="city", y="monthly_price_chf", hover_name="name",
                   color_discrete_sequence=[PRIMARY],
                   labels={"monthly_price_chf": "CHF per month (12-month basis)", "city": ""})
    fig.update_layout(title="Published monthly prices in our dataset")
    return _style(fig, height=360)


def city_overview(gyms: pd.DataFrame, selected: str | None = None) -> go.Figure:
    """Home page: monthly price range per city (min-max line, median dot).

    Clickable: the Home page listens to selections and switches the city.
    """
    df = gyms[gyms["monthly_price_chf"].notna() & (gyms["in_model_scope"] == 1)]
    agg = (df.groupby("city")["monthly_price_chf"]
             .agg(["min", "median", "max", "count"]).reset_index())
    agg["label"] = agg["city"].map(lambda c: CITIES.get(c, {}).get("label", c))
    agg = agg.sort_values("median")
    fig = go.Figure()
    for r in agg.itertuples():
        fig.add_trace(go.Scatter(x=[r.min, r.max], y=[r.label, r.label], mode="lines",
                                 line=dict(color=MUTED, width=6), hoverinfo="skip",
                                 showlegend=False))
    colours = [PRIMARY if c == selected else SURFACE for c in agg["city"]]
    fig.add_trace(go.Scatter(
        x=agg["median"], y=agg["label"], mode="markers", showlegend=False,
        marker=dict(size=16, color=colours, line=dict(width=2, color=PRIMARY)),
        customdata=agg[["city", "min", "max", "count"]].to_numpy(),
        hovertemplate=("<b>%{y}</b><br>median %{x:.0f} CHF/month<br>"
                       "range %{customdata[1]:.0f}-%{customdata[2]:.0f} CHF<br>"
                       "%{customdata[3]} gyms with a price<extra>click to pick</extra>")))
    fig.update_layout(title=None,
                      xaxis_title="CHF per month · dot = median, bar = cheapest to priciest",
                      clickmode="event+select", dragmode=False)
    fig = _style(fig, height=430)
    fig.update_layout(margin=dict(l=10, r=24, t=16, b=10))   # no title, so no space for one
    return fig


def stay_length_curve(curves: dict[str, list[tuple[int, float]]], current_days: int) -> go.Figure:
    """Gym details: total cost of each access option for every stay length.

    Shows where one option overtakes another (e.g. when a 10-entry card stops
    being cheaper than a monthly pass). The vertical line is the user's stay.
    """
    fig = go.Figure()
    for i, (name, pts) in enumerate(curves.items()):
        fig.add_trace(go.Scatter(x=[d for d, _ in pts], y=[c for _, c in pts], mode="lines",
                                 name=name, line=dict(width=3, color=SERIES[i % len(SERIES)],
                                                      shape="hv"),
                                 hovertemplate=name + ": %{y:.0f} CHF for %{x} days<extra></extra>"))
    fig.add_vline(x=current_days, line=dict(color=TEXT_MUTED, dash="dot", width=1),
                  annotation_text=f"your stay: {current_days} days",
                  annotation_font_color=TEXT_MUTED, annotation_position="top left")
    fig.update_layout(title="How the cheapest option changes with the length of your stay",
                      xaxis_title="Days in town", yaxis_title="Total CHF",
                      legend=dict(orientation="h", y=-0.2), hovermode="x unified")
    # Headroom above the highest line, so the "your stay" label doesn't sit on it,
    # and a little room on the right, so the last tick label (180) isn't cut.
    top = max(c for pts in curves.values() for _, c in pts)
    fig.update_yaxes(range=[0, top * 1.18])
    last = max(d for pts in curves.values() for d, _ in pts)
    fig.update_xaxes(range=[0, last + 4])
    return _style(fig, height=440)
