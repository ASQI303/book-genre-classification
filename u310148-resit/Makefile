# Book-category predictor: scrape -> clean -> train -> check -> test, then (optionally) serve in Docker.
# From a clean clone:  make all      (needs Python 3.11+ with venv, and internet access to books.toscrape.com)
# On Ubuntu/WSL, first run: sudo apt install -y python3-pip python3-venv
.PHONY: all install scrape clean-data train robustness check test demo api build run clean

VENV_DIR := .venv
PYTHON := $(VENV_DIR)/bin/python
STAMP := $(VENV_DIR)/.installed
IMAGE_NAME = book-category-api
PORT = 8000

# The full reproducible pipeline, in order
all: install scrape clean-data train robustness check test demo

# Step 0: create the virtual environment and install the pinned dependencies into it.
# The stamp file records that this is done, so every step below also works on a fresh clone
# and the install only repeats when requirements.txt changes.
$(STAMP): requirements.txt
	python3 -m venv $(VENV_DIR)
	$(PYTHON) -m pip install -r requirements.txt
	touch $@

install: $(STAMP)

# Step 1: scrape book titles and categories into data/processed/books.csv
scrape: $(STAMP)
	$(PYTHON) -m src.scraper

# Step 2: clean the dataset (drop missing, duplicate and tiny categories) into data/processed/books_clean.csv
clean-data: $(STAMP)
	$(PYTHON) -m src.clean_file

# Step 3: train the model (seeded), save models/book_classifier.joblib and results/metrics.csv
train: $(STAMP)
	$(PYTHON) -m src.algorithm

# Step 3b: robustness check, 5 split seeds and repeated cross-validation (results/robustness.csv, results/cv_summary.csv)
robustness: $(STAMP)
	$(PYTHON) -m src.robustness

# Step 3c: check the outputs (enough rows and labels, metrics between 0 and 1)
check: $(STAMP)
	$(PYTHON) -m src.check_outputs

# Step 4: run the unit tests
test: $(STAMP)
	$(PYTHON) -m pytest -q

# Step 5: a tiny demo prediction with the trained model
demo: $(STAMP)
	$(PYTHON) -c "from src.predict import BookPredictor; t='A Brief History of Time'; print(t, '->', BookPredictor().predict(t))"

# Serve the API locally on http://localhost:$(PORT)/docs (after `make train`)
api: $(STAMP)
	$(PYTHON) -m uvicorn src.app:app --port $(PORT)

# Build and run the API in Docker. build runs the whole data chain first, because the image copies the trained model.
build: scrape clean-data train
	docker build -t $(IMAGE_NAME) .

run:
	docker run --rm -p $(PORT):8000 $(IMAGE_NAME)

# Remove everything the pipeline generates (the virtual environment stays)
clean:
	rm -rf data/processed models results/metrics.csv results/robustness.csv results/cv_summary.csv
