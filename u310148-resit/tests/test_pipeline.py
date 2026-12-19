"""
Tests for the cleaning and training steps, using small hand-made data
so they run without scraping the website or having a trained model.
"""
from pathlib import Path

import pandas as pd

from src.algorithm import evaluate, train_and_evaluate
from src.clean_file import clean_books
from src.robustness import cv_accuracy, seed_accuracies

FIXTURE = Path(__file__).parent / "fixtures" / "books_small.csv"


def test_clean_removes_missing_duplicates_and_invalid_labels():
    df = pd.DataFrame({
        "title": ["  A  ", "A", None, "B", "C"],
        "label": ["Travel", "Travel", "Travel", "Default", "Travel "],
    })
    cleaned = clean_books(df, min_books=1)
    # " A " is stripped so it duplicates "A"; None and "Default" are dropped
    assert sorted(cleaned["title"]) == ["A", "C"]
    assert set(cleaned["label"]) == {"Travel"}


def test_clean_drops_small_categories():
    df = pd.DataFrame({
        "title": [f"t{i}" for i in range(6)],
        "label": ["Big"] * 5 + ["Tiny"],
    })
    cleaned = clean_books(df, min_books=5)
    assert set(cleaned["label"]) == {"Big"}


def _toy_books():
    travel = [f"journey across the mountains part {i}" for i in range(10)]
    poetry = [f"poems of love and the moon volume {i}" for i in range(10)]
    return pd.DataFrame({"title": travel + poetry, "label": ["Travel"] * 10 + ["Poetry"] * 10})


def test_training_is_reproducible_with_seed():
    df = _toy_books()
    _, acc1, _ = train_and_evaluate(df, seed=42)
    _, acc2, _ = train_and_evaluate(df, seed=42)
    assert acc1 == acc2


def test_model_learns_obvious_pattern():
    model, acc, _ = train_and_evaluate(_toy_books())
    assert acc >= 0.75
    assert model.predict(["poems of the moon"])[0] == "Poetry"


def test_clean_drops_empty_and_duplicate_titles():
    df = pd.DataFrame({
        "title": ["Same", "Same", "", "  ", "Other"],
        "label": ["Poetry", "Travel", "Poetry", "Poetry", "Poetry"],
    })
    cleaned = clean_books(df, min_books=1)
    # "Same" is listed in two categories, only the first one is kept; empty titles are dropped
    assert sorted(cleaned["title"]) == ["Other", "Same"]


def test_evaluate_reports_metrics_and_a_baseline():
    _, metrics, _ = evaluate(_toy_books())
    assert set(metrics) == {"accuracy", "macro_f1", "baseline_accuracy"}
    assert all(0 <= value <= 1 for value in metrics.values())
    # two equal classes: always guessing one of them is right half of the time
    assert metrics["baseline_accuracy"] == 0.5


def test_robustness_runs_every_seed():
    df = pd.read_csv(FIXTURE)
    results = seed_accuracies(df, seeds=[0, 1, 2])
    assert list(results["seed"]) == [0, 1, 2]
    assert len(results) == 3
    assert results["accuracy"].between(0, 1).all()
    # Two runs give exactly the same table
    assert results.equals(seed_accuracies(df, seeds=[0, 1, 2]))


def test_cv_accuracy_is_repeatable():
    df = pd.read_csv(FIXTURE)
    first = cv_accuracy(df, n_splits=3, n_repeats=2)
    assert first.loc[0, "n_scores"] == 6
    assert 0 <= first.loc[0, "mean_accuracy"] <= 1
    assert first.equals(cv_accuracy(df, n_splits=3, n_repeats=2))
