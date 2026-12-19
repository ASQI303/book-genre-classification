"""
Checks that the pipeline outputs look sane, so a run that finishes without an error
but produces a wrong result is still caught.
Run with: python -m src.check_outputs   (or `make check`)
"""
import sys
from pathlib import Path

import pandas as pd

BOOKS_PATH = Path("data/processed/books_clean.csv")
METRICS_PATH = Path("results/metrics.csv")
REQUIRED_COLUMNS = ["title", "label"]
METRIC_COLUMNS = ["accuracy", "macro_f1", "baseline_accuracy"]
MIN_ROWS = 400


def check_books(path=BOOKS_PATH, min_rows=MIN_ROWS):
    """Check the cleaned books table: it exists, has title and label, enough rows and 2+ labels."""
    path = Path(path)
    if not path.exists():
        raise AssertionError(f"{path} does not exist (run the scraper and cleaning first)")
    df = pd.read_csv(path)
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise AssertionError(f"{path} is missing columns: {missing}")
    if len(df) < min_rows:
        raise AssertionError(f"{path} has {len(df)} rows, expected at least {min_rows}")
    if df["label"].nunique() <= 1:
        raise AssertionError(f"{path} has only one label, a model cannot learn from that")
    return df


def check_metrics(path=METRICS_PATH):
    """Check that results/metrics.csv holds accuracy, macro_f1 and baseline_accuracy in [0, 1]."""
    path = Path(path)
    if not path.exists():
        raise AssertionError(f"{path} does not exist (run training first)")
    df = pd.read_csv(path)
    missing = [c for c in METRIC_COLUMNS if c not in df.columns]
    if missing or df.empty:
        raise AssertionError(f"{path} is missing metrics: {missing}")
    values = {c: float(df[c].iloc[0]) for c in METRIC_COLUMNS}
    for name, value in values.items():
        if not 0 <= value <= 1:
            raise AssertionError(f"{name} {value} is not between 0 and 1")
    return values


if __name__ == "__main__":
    try:
        check_books()
        check_metrics()
    except AssertionError as error:
        print(f"check failed: {error}")
        sys.exit(1)
    print("checks ok")
