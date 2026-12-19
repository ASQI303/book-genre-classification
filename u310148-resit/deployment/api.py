"""
Week 6 practical API. It now serves the final book-category model by reusing the app in src/app.py.
Run with: uvicorn deployment.api:app   (after `make train`)
"""
from src.app import app  # noqa: F401
