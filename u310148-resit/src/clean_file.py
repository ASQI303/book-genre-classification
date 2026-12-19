"""
Cleans the scraped book data so the model only sees usable titles and categories.
It reads data/processed/books.csv (the scraper's output, left untouched)
and writes data/processed/books_clean.csv.
Run with: python -m src.clean_file
"""
from pathlib import Path

import pandas as pd

RAW_PATH = Path("data/processed/books.csv")
CLEAN_PATH = Path("data/processed/books_clean.csv")
INVALID_LABELS = ["Add a comment", "Default"]
MIN_BOOKS_PER_CATEGORY = 5


def clean_books(df, min_books=MIN_BOOKS_PER_CATEGORY):
    """Return a cleaned copy of the scraped books table (columns: title, label)."""
    # Remove missing values
    df = df.dropna(subset=["title", "label"]).copy()

    # Clean text
    df["title"] = df["title"].str.strip()
    df["label"] = df["label"].str.strip()

    # Remove empty titles and labels (they are not NaN, but they carry no information)
    df = df[(df["title"] != "") & (df["label"] != "")]

    # Remove invalid categories
    df = df[~df["label"].isin(INVALID_LABELS)]

    # Remove duplicate books: a title can be listed in two categories, keep the first one only
    df = df.drop_duplicates(subset="title")

    # Keep only categories with at least `min_books` books
    category_counts = df["label"].value_counts()
    valid_categories = category_counts[category_counts >= min_books].index
    return df[df["label"].isin(valid_categories)]


if __name__ == "__main__":
    # Load the scraped data, clean it, and save it to a new file (the input is not overwritten)
    df = clean_books(pd.read_csv(RAW_PATH))
    CLEAN_PATH.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_PATH, index=False)

    # Display results
    print(f"Books after cleaning: {len(df)}")
    print(f"Number of categories: {df['label'].nunique()}")
    print("\nBooks per category:")
    print(df["label"].value_counts())
