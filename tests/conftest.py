"""
Shared test setup. The `bp` fixture trains a small model on tests/fixtures/books_small.csv,
so tests that need a BookPredictor run without scraping or `make train`.
"""
from pathlib import Path

import joblib
import pandas as pd
import pytest

from src.algorithm import build_model
from src.predict import BookPredictor

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture(scope="session")
def bp(tmp_path_factory):
    df = pd.read_csv(FIXTURES / "books_small.csv")
    model = build_model().fit(df["title"], df["label"])
    path = tmp_path_factory.mktemp("model") / "book_classifier.joblib"
    joblib.dump(model, path)
    return BookPredictor(model_path=str(path))
