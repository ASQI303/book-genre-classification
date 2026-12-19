"""
Unit tests for the BookPredictor class, using the small model from the `bp` fixture in conftest.py.
"""
import pytest


def test_prediction_returns_a_string(bp):
    result = bp.predict("A Brief History of Time")
    assert isinstance(result, str)
    assert result != ""


def test_prediction_on_fixture_titles(bp):  # The model is deterministic: exact labels are known.
    assert bp.predict("Poems of the Night") == "Poetry"
    assert bp.predict("A Journey Through Italy") == "Travel"
    assert bp.predict("Medieval History") == "History"


def test_empty_title(bp):  # Make sure that a blank title is not accepted.
    with pytest.raises(ValueError, match="Book title cannot be empty"):
        bp.predict("   ")


def test_title_without_known_words(bp):  # No word of "!!!" was seen in training.
    with pytest.raises(ValueError, match="seen in training"):
        bp.predict("!!!")


def test_title_that_is_not_text(bp):
    with pytest.raises(ValueError):
        bp.predict(None)
