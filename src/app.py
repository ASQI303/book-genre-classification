"""
By using FastAPI web services we can access our machine learning model through web services
"""
from functools import lru_cache

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from src.predict import BookPredictor

# Create the FastAPI application.
app = FastAPI(title="Book Category Predictor")


@lru_cache(maxsize=1)
def get_predictor():
    """Load the trained model on first use, so importing this file needs no models/."""
    return BookPredictor()


# Define the input data
class Book(BaseModel):
    title: str


@app.get("/health")
def health():
    return {"status": "ok"}


# Create the prediction endpoint
@app.post("/predict")
def predict_book(book: Book):
    try:
        category = get_predictor().predict(book.title)
    except ValueError as error:
        # An empty title, or a title without any known word, is a problem with the input
        raise HTTPException(status_code=422, detail=str(error))

    return {
        "title": book.title,
        "predicted_category": category
    }
