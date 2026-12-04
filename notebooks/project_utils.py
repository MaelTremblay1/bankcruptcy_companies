from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    average_precision_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "american_bankruptcy.csv.zip"
OUTPUT_DIR = PROJECT_DIR / "outputs"
RANDOM_STATE = 42
TARGET = "failed"
FEATURES = [f"X{i}" for i in range(1, 19) if i != 16] + [
    "return_on_assets",
    "debt_to_assets",
    "current_ratio",
]


def load_split(name):
    data = pd.read_csv(OUTPUT_DIR / f"{name}.csv", float_precision="round_trip")
    return data[FEATURES], data[TARGET]


def build_model(family, params):
    if family == "Dummy":
        return DummyClassifier(**params)
    if family == "Logistic Regression":
        return make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000, **params))
    if family == "Random Forest":
        return RandomForestClassifier(random_state=RANDOM_STATE, n_jobs=2, **params)
    if family == "Gradient Boosting":
        return GradientBoostingClassifier(random_state=RANDOM_STATE, **params)
    raise ValueError(f"Unknown model family: {family}")


def evaluate(y_true, predictions, scores):
    return {
        "Average precision": average_precision_score(y_true, scores),
        "ROC-AUC": roc_auc_score(y_true, scores),
        "Precision": precision_score(y_true, predictions, zero_division=0),
        "Recall": recall_score(y_true, predictions, zero_division=0),
        "F1": f1_score(y_true, predictions, zero_division=0),
        "Accuracy": accuracy_score(y_true, predictions),
    }
