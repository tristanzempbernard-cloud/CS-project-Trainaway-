"""The "fair price" model: what SHOULD a gym cost per month, given what it offers?

Question answered
    If you know a gym's location, facilities, opening hours and whether it
    belongs to a chain, what monthly fee would be typical? Putting the real
    price next to this "fair price" shows the user whether the gym is good value.

Target (y)   monthly-equivalent price on a 12-month commitment, in CHF
             (taken from real published prices, see ml/features.monthly_price).
Features (X) all columns in ml/features.ALL_FEATURES.

Models compared (all wrapped in scikit-learn pipelines, so pre-processing
learns from the training folds only and there is no data leakage):
    1. Baseline      : average price of the gym's city (every model must beat it)
    2. Ridge         : linear regression with L2 penalty; coefficients are
                       easy to explain ("a sauna adds ~X CHF/month")
    3. Random Forest : many decision trees; captures interactions and gives
                       feature importances

Evaluation
    Chains charge the same price at every site (e.g. all 11 Activ Fitness
    studios in Zurich cost 799/yr). A normal random K-fold split would put
    other studios of the same chain into the training data, and the model
    could simply "remember" the chain price, which would overstate accuracy.
    So we use GroupKFold with the BRAND as group: a chain sits either entirely
    in the training folds or entirely in the test fold. The random K-fold
    score is reported as well, to show how big that effect is.

Run from the project root:  python -m ml.price_model
"""

# AI note: code drafted with Claude (Anthropic, claude.ai)
# from our project proposal and prompts.
# Sources:
# scikit-learn docs: Pipeline/ColumnTransformer
#   https://scikit-learn.org/stable/modules/compose.html
# GroupKFold: https://scikit-learn.org/stable/modules/cross_validation.html#group-k-fold
# Course reference: FCS-BWL-08 Data Science 1 (train/test split, baseline).

import json
import pickle
from datetime import datetime

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor
from sklearn.impute import SimpleImputer
from sklearn.linear_model import RidgeCV
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import GroupKFold, KFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from ml.features import (
    ALL_FEATURES, BINARY_FEATURES, CATEGORICAL_FEATURES, NUMERIC_FEATURES, TARGET,
)
from utils.constants import CV_FOLDS, METRICS_PATH, MODEL_PATH, RANDOM_STATE, VALUE_THRESHOLD


def city_mean_baseline(df, y, cv, groups=None):
    """Baseline: for each gym, predict the average price of its city in the training folds."""
    pred = np.zeros(len(df))
    for train, test in cv.split(df, y, groups):
        means = pd.Series(y[train]).groupby(df["city"].iloc[train].values).mean()
        pred[test] = df["city"].iloc[test].map(means).fillna(y[train].mean())
    return pred


# Pipelines
def _preprocessor(features: list[str]) -> ColumnTransformer:
    """Fill in and scale the numbers, leave the 0/1 flags untouched, one-hot the city.

    Binary flags stay unscaled on purpose: that way a Ridge coefficient for
    'has_sauna' reads directly as "CHF per month for having a sauna".
    """
    num = [f for f in NUMERIC_FEATURES if f in features]
    binary = [f for f in BINARY_FEATURES if f in features]
    cat = [f for f in CATEGORICAL_FEATURES if f in features]
    return ColumnTransformer([
        ("num", Pipeline([("impute", SimpleImputer(strategy="median")),
                          ("scale", StandardScaler())]), num),
        ("bin", "passthrough", binary),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat),
    ])


def build_models(features: list[str] = ALL_FEATURES) -> dict[str, object]:
    """Hand back the two candidate ML models, untrained; the baseline is computed elsewhere."""
    return {
        "Ridge regression": Pipeline([
            ("prep", _preprocessor(features)),
            # RidgeCV picks the penalty strength by internal cross-validation.
            ("model", RidgeCV(alphas=np.logspace(-2, 3, 30))),
        ]),
        "Random Forest": Pipeline([
            ("prep", _preprocessor(features)),
            # Shallow trees with at least 3 samples per leaf: with ~160 rows, deeper
            # trees would just memorise individual gyms (overfitting).
            ("model", RandomForestRegressor(n_estimators=300, max_depth=5,
                                            min_samples_leaf=3,
                                            random_state=RANDOM_STATE)),
        ]),
    }


# Data
def training_data(gyms: pd.DataFrame,
                  community_prices: dict[str, float] | None = None) -> pd.DataFrame:
    """Filter down to the rows the model learns from.

    * only gym types with open gym access (studios sell sessions, see constants)
    * only gyms with a known price. Published prices take priority; a price a
      user submitted only fills in for a gym without a published price.
    """
    df = gyms[gyms["in_model_scope"] == 1].copy()
    df["price_origin"] = np.where(df[TARGET].notna(), "published", None)
    if community_prices:
        missing = df[TARGET].isna() & df["gym_id"].isin(community_prices)
        df.loc[missing, TARGET] = df.loc[missing, "gym_id"].map(community_prices)
        df.loc[missing, "price_origin"] = "community"
    return df[df[TARGET].notna()].reset_index(drop=True)


def _scores(y_true, y_pred) -> dict[str, float]:
    """MAE, RMSE, R² and MAPE, rounded before they are shown."""
    return {
        "MAE": round(float(mean_absolute_error(y_true, y_pred)), 2),
        "RMSE": round(float(np.sqrt(mean_squared_error(y_true, y_pred))), 2),
        "R2": round(float(r2_score(y_true, y_pred)), 3),
        "MAPE_%": round(float(np.mean(np.abs((y_true - y_pred) / y_true)) * 100), 1),
    }


# Training + evaluation
def evaluate_and_train(gyms: pd.DataFrame,
                       community_prices: dict[str, float] | None = None) -> dict:
    """Cross-validate every model, fit the best one on all the data, save both.

    Returns the metrics dict (which is also written to ml/metrics.json).
    """
    df = training_data(gyms, community_prices)
    X, y, groups = df[ALL_FEATURES], df[TARGET].to_numpy(), df["brand"]
    n_groups = groups.nunique()
    grouped_cv = GroupKFold(n_splits=min(CV_FOLDS, n_groups))
    random_cv = KFold(n_splits=CV_FOLDS, shuffle=True, random_state=RANDOM_STATE)

    results = {"Baseline (city average)": {
        "grouped_cv": _scores(y, city_mean_baseline(df, y, grouped_cv, groups)),
        "random_cv": _scores(y, city_mean_baseline(df, y, random_cv)),
    }}
    oof = {}
    for name, model in build_models().items():
        pred_grouped = cross_val_predict(model, X, y, cv=grouped_cv, groups=groups)
        pred_random = cross_val_predict(model, X, y, cv=random_cv)
        results[name] = {
            "grouped_cv": _scores(y, pred_grouped),
            "random_cv": _scores(y, pred_random),
        }
        oof[name] = pred_grouped

    # --- Ablation: does the model only learn "chain = cheap"? -----------
    no_chain = [f for f in ALL_FEATURES if f != "is_chain"]
    ablation = {}
    for name, model in build_models(no_chain).items():
        pred = cross_val_predict(model, df[no_chain], y, cv=grouped_cv, groups=groups)
        ablation[name] = _scores(y, pred)

    # --- Pick the best real model by grouped MAE --------------------------
    best_name = min(build_models(), key=lambda k: results[k]["grouped_cv"]["MAE"])
    best_model = clone(build_models()[best_name]).fit(X, y)

    # Fair price of each priced gym = the prediction from the fold that left its
    # brand out of the training data (out-of-fold). That answers "what would a gym
    # like this normally cost?".
    oof_best = oof[best_name]
    fair = {gid: round(float(p), 2) for gid, p in zip(df["gym_id"], oof_best)}

    metrics = {
        "trained_at": datetime.now().isoformat(timespec="seconds"),
        "n_rows": int(len(df)),
        "n_brands": int(n_groups),
        "n_community_rows": int((df["price_origin"] == "community").sum()),
        "rows_per_city": df["city"].value_counts().to_dict(),
        "target_mean": round(float(y.mean()), 2),
        "target_min": round(float(y.min()), 2),
        "target_max": round(float(y.max()), 2),
        "cv": f"GroupKFold({grouped_cv.n_splits}) by brand; KFold({CV_FOLDS}) shown for comparison",
        "results": results,
        "ablation_without_is_chain": ablation,
        "best_model": best_name,
        "feature_importance": _importances(best_model if best_name == "Random Forest"
                                           else clone(build_models()["Random Forest"]).fit(X, y)),
        "ridge_coefficients": _ridge_coefficients(clone(build_models()["Ridge regression"]).fit(X, y)),
        "oof_fair_price": fair,
        "oof_actual": {gid: round(float(v), 2) for gid, v in zip(df["gym_id"], y)},
    }

    with open(MODEL_PATH, "wb") as f:
        pickle.dump({"model": best_model, "name": best_name,
                     "features": ALL_FEATURES, "trained_at": metrics["trained_at"]}, f)
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2, ensure_ascii=False)
    return metrics


def _feature_names(pipe: Pipeline) -> list[str]:
    """Human-readable names of the columns once pre-processing is done."""
    names = pipe.named_steps["prep"].get_feature_names_out()
    return [n.split("__", 1)[1] for n in names]   # drop the 'num__' prefix


def _importances(rf_pipe: Pipeline) -> dict[str, float]:
    """Random-forest feature importances, with the one-hot city columns summed into one value."""
    imp: dict[str, float] = {}
    for name, value in zip(_feature_names(rf_pipe), rf_pipe.named_steps["model"].feature_importances_):
        key = "city" if name.startswith("city_") else name
        imp[key] = imp.get(key, 0) + float(value)
    return dict(sorted(((k, round(v, 4)) for k, v in imp.items()), key=lambda kv: -kv[1]))


def _ridge_coefficients(ridge_pipe: Pipeline) -> dict[str, float]:
    """Ridge coefficients in CHF/month (per 1 std. dev. for numeric features)."""
    coefs = ridge_pipe.named_steps["model"].coef_
    return {n: round(float(c), 2) for n, c in zip(_feature_names(ridge_pipe), coefs)}


# Using the model in the app
def load_model() -> dict | None:
    """Load the saved model bundle, or None if it has never been trained."""
    if not MODEL_PATH.exists():
        return None
    with open(MODEL_PATH, "rb") as f:
        return pickle.load(f)


def load_metrics() -> dict | None:
    """Read ml/metrics.json, or return None if the file does not exist."""
    if not METRICS_PATH.exists():
        return None
    with open(METRICS_PATH, encoding="utf-8") as f:
        return json.load(f)


def value_label(real: float | None, fair: float | None) -> str:
    """Turn real vs. fair price into the badge shown in the app."""
    if fair is None or pd.isna(fair):
        return "Not rated"
    if real is None or pd.isna(real):
        return "Estimate only"
    gap = (real - fair) / fair
    if gap <= -VALUE_THRESHOLD:
        return "Good value"
    if gap >= VALUE_THRESHOLD:
        return "Pricey"
    return "Fair price"


def add_fair_prices(gyms: pd.DataFrame, bundle: dict | None, metrics: dict | None) -> pd.DataFrame:
    """Add three columns to a gym table: fair_price_chf, value_gap_pct and value_label.

    * gyms with a published price: out-of-fold prediction from metrics.json (see above)
    * gyms without a published price: output of the final model, shown only
      as an estimate
    * studios / martial arts (outside the model's scope), or gyms we know too
      little about: no fair price ("Not rated")
    """
    df = gyms.copy()
    df["fair_price_chf"] = np.nan
    if bundle is None or metrics is None:
        df["value_gap_pct"] = np.nan
        df["value_label"] = "Not rated"
        return df

    in_scope = df["in_model_scope"] == 1
    oof = metrics.get("oof_fair_price", {})
    df.loc[in_scope, "fair_price_chf"] = df.loc[in_scope, "gym_id"].map(oof)

    # Only estimate unpriced gyms if we know something about them: a gym with no
    # facility information and no location lies outside the data the model was
    # trained on, so any "estimate" would be pure guesswork.
    enough_info = (df["n_facilities"] > 0) & df["lat"].notna()
    need = in_scope & df["fair_price_chf"].isna() & enough_info
    if need.any():
        preds = bundle["model"].predict(df.loc[need, bundle["features"]])
        df.loc[need, "fair_price_chf"] = np.round(preds, 2)

    df["value_gap_pct"] = (df["monthly_price_chf"] - df["fair_price_chf"]) / df["fair_price_chf"] * 100
    df["value_label"] = [value_label(r, f) for r, f in zip(df["monthly_price_chf"], df["fair_price_chf"])]
    return df


if __name__ == "__main__":
    # Train from the command line: loads the DB (creating it if needed).
    from data.db import community_monthly_prices, init_db, load_gyms

    init_db()
    m = evaluate_and_train(load_gyms(), community_monthly_prices())
    print(f"Trained on {m['n_rows']} gyms from {m['n_brands']} brands. Best: {m['best_model']}")
    for model_name, r in m["results"].items():
        print(f"  {model_name:26s} grouped MAE {r['grouped_cv']['MAE']:6.2f}  R2 {r['grouped_cv']['R2']:6.3f}"
              f" | random MAE {r['random_cv']['MAE']:6.2f}  R2 {r['random_cv']['R2']:6.3f}")
    print("  Without is_chain:", m["ablation_without_is_chain"])
    print("  Importances:", m["feature_importance"])
