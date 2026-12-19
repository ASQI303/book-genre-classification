# Week 5 scraping exercise

My first scraping version: `fetch_data.py` downloads three category pages, `scrape_books.py` turns the saved HTML into `data/processed/week5_books.csv`, and `clean_books.py` writes `data/processed/week5_books_clean.csv` and a SQLite file. Run them from the repository root, for example `python exercises/week05-scraping/fetch_data.py`.

They are not part of `make all`. Their output files start with `week5_`, so they do not overwrite the pipeline's `books.csv` and `books_clean.csv`.
