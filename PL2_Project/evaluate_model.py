"""Standalone reproducible evaluation script for the F1 finish-position regression model.

Computes exact held-out validation R2, MAE, RMSE, and standardized feature
coefficients on modern-era (2010+) Grand Prix race data using the same feature
pipeline as ``Dashboard/pages/5_Predictive_Analytics.py``.
"""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

DASHBOARD_DIR = Path(__file__).resolve().parent / "Dashboard"
sys.path.insert(0, str(DASHBOARD_DIR))

import data_loader as dl  # noqa: E402


def evaluate() -> dict[str, float]:
    results = dl.get_results_merged()
    driver_standings = dl.load_csv("driver_standings.csv")

    df = results.sort_values(by=["year", "round", "positionOrder"]).copy()
    df["driver_experience"] = df.groupby("driverId").cumcount()
    df["driver_form"] = (
        df.groupby("driverId")["positionOrder"].shift(1).rolling(3, min_periods=1).mean()
    )
    df["driver_form"] = df["driver_form"].fillna(df["grid"])

    driver_standings["points"] = pd.to_numeric(driver_standings["points"])
    driver_standings["raceId"] = pd.to_numeric(driver_standings["raceId"])
    driver_standings["driverId"] = pd.to_numeric(driver_standings["driverId"])
    driver_standings["prev_points"] = (
        driver_standings.groupby("driverId")["points"].shift(1).fillna(0)
    )

    df = df.merge(
        driver_standings[["raceId", "driverId", "prev_points"]],
        on=["raceId", "driverId"],
        how="left",
    )
    df["prev_points"] = df["prev_points"].fillna(0)

    features = ["grid", "driver_experience", "driver_form", "prev_points"]
    model_df = df[df["year"] >= 2010].dropna(subset=["positionOrder", *features])

    X = model_df[features]
    y = model_df["positionOrder"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = LinearRegression()
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    metrics = {
        "train_rows": int(len(X_train)),
        "test_rows": int(len(X_test)),
        "r2": float(r2_score(y_test, y_pred)),
        "mae": float(mean_absolute_error(y_test, y_pred)),
        "rmse": float(np.sqrt(mean_squared_error(y_test, y_pred))),
    }

    print("Formula 1 Finish-Position Regression (2010+ Modern Era, 80/20 split)")
    print(f"Train rows : {metrics['train_rows']}")
    print(f"Test rows  : {metrics['test_rows']}")
    print(f"R2 Score   : {metrics['r2']:.4f}")
    print(f"MAE        : {metrics['mae']:.2f} positions")
    print(f"RMSE       : {metrics['rmse']:.2f} positions")
    print("\nLinear Coefficients:")
    for feat, coef in zip(features, model.coef_):
        print(f"  {feat:<18s}: {coef:+.4f}")

    return metrics


if __name__ == "__main__":
    evaluate()
