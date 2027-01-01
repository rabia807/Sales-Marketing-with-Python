"""Reproducible customer churn classification demonstration using synthetic data."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"
OUTPUT_DIR = ROOT / "outputs"
TARGET = "churn"

NUMERIC_FEATURES = [
    "tenure_months",
    "monthly_charges",
    "support_tickets_90d",
    "usage_hours_30d",
    "late_payments_6m",
]
CATEGORICAL_FEATURES = ["contract_type", "autopay"]


def generate_synthetic_data(n_samples: int = 1500, seed: int = 42) -> pd.DataFrame:
    """Create transparent synthetic customer records for demonstration only."""
    if n_samples < 100:
        raise ValueError("n_samples must be at least 100 for a useful demonstration.")

    rng = np.random.default_rng(seed)
    tenure = rng.integers(1, 73, size=n_samples)
    monthly_charges = np.clip(rng.normal(72, 18, size=n_samples), 20, 150)
    support_tickets = np.clip(rng.poisson(1.4, size=n_samples), 0, 9)
    usage_hours = np.clip(rng.normal(24, 9, size=n_samples), 1, 65)
    late_payments = np.clip(rng.poisson(0.65, size=n_samples), 0, 6)
    contract = rng.choice(
        ["Month-to-month", "One year", "Two year"],
        size=n_samples,
        p=[0.56, 0.27, 0.17],
    )
    autopay = rng.choice(["Yes", "No"], size=n_samples, p=[0.64, 0.36])

    # These relationships are intentionally simulated; they are not empirical findings.
    log_odds = (
        -1.65
        + 0.035 * (monthly_charges - 70)
        - 0.035 * (tenure - 24)
        + 0.34 * support_tickets
        + 0.48 * late_payments
        - 0.025 * (usage_hours - 24)
        + 1.10 * (contract == "Month-to-month")
        + 0.35 * (autopay == "No")
    )
    probabilities = 1.0 / (1.0 + np.exp(-log_odds))
    churn = rng.binomial(1, probabilities)

    return pd.DataFrame(
        {
            "tenure_months": tenure,
            "monthly_charges": monthly_charges.round(2),
            "support_tickets_90d": support_tickets,
            "usage_hours_30d": usage_hours.round(2),
            "late_payments_6m": late_payments,
            "contract_type": contract,
            "autopay": autopay,
            TARGET: churn,
        }
    )


def build_model() -> Pipeline:
    """Build a preprocessing and logistic-regression pipeline."""
    preprocessing = ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), NUMERIC_FEATURES),
            (
                "categorical",
                OneHotEncoder(handle_unknown="ignore"),
                CATEGORICAL_FEATURES,
            ),
        ]
    )
    return Pipeline(
        steps=[
            ("preprocessing", preprocessing),
            ("classifier", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )


def calculate_metrics(y_true: pd.Series, y_pred: np.ndarray, y_probability: np.ndarray) -> dict:
    """Return commonly used binary-classification metrics."""
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "precision": float(precision_score(y_true, y_pred, zero_division=0)),
        "recall": float(recall_score(y_true, y_pred, zero_division=0)),
        "f1_score": float(f1_score(y_true, y_pred, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_true, y_probability)),
    }


def run_analysis(n_samples: int = 1500, seed: int = 42) -> dict:
    """Generate data, evaluate a baseline and model, and save reproducible outputs."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    data = generate_synthetic_data(n_samples=n_samples, seed=seed)
    data.to_csv(DATA_DIR / "customer_churn_synthetic.csv", index=False)

    X = data[NUMERIC_FEATURES + CATEGORICAL_FEATURES]
    y = data[TARGET]
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=seed,
        stratify=y,
    )

    baseline = DummyClassifier(strategy="most_frequent")
    baseline.fit(X_train, y_train)
    baseline_predictions = baseline.predict(X_test)
    baseline_probabilities = baseline.predict_proba(X_test)[:, 1]
    baseline_metrics = calculate_metrics(
        y_test, baseline_predictions, baseline_probabilities
    )

    model = build_model()
    model.fit(X_train, y_train)
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]
    model_metrics = calculate_metrics(y_test, predictions, probabilities)

    results = {
        "data_note": "Synthetic demonstration data; not real customer or company records.",
        "random_seed": seed,
        "sample_size": int(len(data)),
        "test_size": int(len(y_test)),
        "churn_rate": float(y.mean()),
        "baseline": baseline_metrics,
        "logistic_regression": model_metrics,
    }
    (OUTPUT_DIR / "evaluation_metrics.json").write_text(
        json.dumps(results, indent=2), encoding="utf-8"
    )

    matrix = confusion_matrix(y_test, predictions, labels=[0, 1])
    fig, ax = plt.subplots(figsize=(5.5, 4.5))
    image = ax.imshow(matrix, cmap="Blues")
    ax.set(
        title="Confusion Matrix — Synthetic Test Data",
        xlabel="Predicted class",
        ylabel="Actual class",
        xticks=[0, 1],
        yticks=[0, 1],
        xticklabels=["Stay", "Churn"],
        yticklabels=["Stay", "Churn"],
    )
    for (row, col), value in np.ndenumerate(matrix):
        ax.text(col, row, str(value), ha="center", va="center")
    fig.colorbar(image, ax=ax, label="Number of records")
    fig.tight_layout()
    fig.savefig(OUTPUT_DIR / "confusion_matrix.png", dpi=160)
    plt.close(fig)

    preprocessor = model.named_steps["preprocessing"]
    classifier = model.named_steps["classifier"]
    feature_names = preprocessor.get_feature_names_out()
    coefficients = pd.DataFrame(
        {"feature": feature_names, "coefficient": classifier.coef_[0]}
    ).sort_values("coefficient", ascending=False)
    coefficients.to_csv(OUTPUT_DIR / "feature_coefficients.csv", index=False)

    print(json.dumps(results, indent=2))
    print(f"Generated files in: {DATA_DIR} and {OUTPUT_DIR}")
    return results


if __name__ == "__main__":
    run_analysis()
