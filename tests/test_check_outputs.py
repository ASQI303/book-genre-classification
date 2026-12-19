"""
Tests for the output check, using the small files in tests/fixtures/
(no internet, no trained model).
"""
from pathlib import Path

import pandas as pd
import pytest

from src.check_outputs import check_books, check_metrics

FIXTURES = Path(__file__).parent / "fixtures"


def test_check_books_accepts_fixture_when_row_limit_is_small():
    df = check_books(FIXTURES / "books_small.csv", min_rows=10)
    assert list(df.columns) == ["title", "label"]


def test_check_books_rejects_too_few_rows():
    with pytest.raises(AssertionError):
        check_books(FIXTURES / "books_small.csv", min_rows=400)


def test_check_books_rejects_missing_file(tmp_path):
    with pytest.raises(AssertionError):
        check_books(tmp_path / "nope.csv", min_rows=1)


def test_check_books_rejects_missing_columns_and_single_label(tmp_path):
    no_label = tmp_path / "no_label.csv"
    pd.DataFrame({"title": ["a", "b"]}).to_csv(no_label, index=False)
    with pytest.raises(AssertionError):
        check_books(no_label, min_rows=1)

    one_label = tmp_path / "one_label.csv"
    one = pd.DataFrame({"title": ["a", "b"], "label": ["Travel", "Travel"]})
    one.to_csv(one_label, index=False)
    with pytest.raises(AssertionError):
        check_books(one_label, min_rows=1)


def test_check_metrics_accepts_fixture():
    expected = {"accuracy": 0.2, "macro_f1": 0.1, "baseline_accuracy": 0.05}
    assert check_metrics(FIXTURES / "metrics_small.csv") == expected


def test_check_metrics_rejects_accuracy_outside_0_and_1(tmp_path):
    bad = tmp_path / "metrics.csv"
    row = {"accuracy": 1.5, "macro_f1": 0.1, "baseline_accuracy": 0.05}
    pd.DataFrame([row]).to_csv(bad, index=False)
    with pytest.raises(AssertionError):
        check_metrics(bad)


def test_check_metrics_rejects_missing_metric(tmp_path):
    bad = tmp_path / "metrics.csv"
    pd.DataFrame([{"accuracy": 0.2}]).to_csv(bad, index=False)
    with pytest.raises(AssertionError):
        check_metrics(bad)
