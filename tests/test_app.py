"""
Tests for the FastAPI app. The real model is replaced by the small fixture model (see conftest.py),
so they run without `make train`.
"""
import pytest
from fastapi.testclient import TestClient

import src.app


@pytest.fixture
def client(bp, monkeypatch):
    monkeypatch.setattr(src.app, "get_predictor", lambda: bp)
    return TestClient(src.app.app)


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_known_title_returns_label(client):
    response = client.post("/predict", json={"title": "Poems of the Night"})
    assert response.status_code == 200
    assert response.json() == {"title": "Poems of the Night", "predicted_category": "Poetry"}


def test_blank_title_returns_422(client):
    response = client.post("/predict", json={"title": "   "})
    assert response.status_code == 422


def test_title_without_known_words_returns_422(client):
    response = client.post("/predict", json={"title": "!!!"})
    assert response.status_code == 422
