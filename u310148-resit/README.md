# Introduction

This portfolio describes a machine learning pipeline I built. It scrapes book data, cleans it and trains a model that predicts a book's category from its title. It has a `BookPredictor` class, pytest tests, a FastAPI API and a Docker container, automated with Git and a Makefile.

# Technical overview

`make all` runs stages 0 to 5 in order, including 3b and 3c.

**Stage 0. Environment**  
Installs the pinned dependencies  
Command: `make install`  
Artifacts: [requirements.txt](requirements.txt)

**Stage 1. Data collection**  
Scrapes titles and categories from [books.toscrape.com](https://books.toscrape.com)  
Command: `make scrape`  
Artifacts: [scraper.py](src/scraper.py), [data README](data/README.md)

**Stage 2. Cleaning**  
Writes `books_clean.csv`: no missing, empty or duplicate titles, no invalid labels, no category under five books  
Command: `make clean-data`  
Artifacts: [clean_file.py](src/clean_file.py)

**Stage 3a. Training**  
80/20 split (`random_state=42`), TF-IDF + logistic regression; saves the model and `results/metrics.csv` (accuracy, macro F1, baseline)  
Command: `make train`  
Artifacts: [algorithm.py](src/algorithm.py)

**Stage 3b. Robustness**  
5 split seeds, plus repeated 5-fold cross-validation  
Command: `make robustness`  
Artifacts: [robustness.py](src/robustness.py)

**Stage 3c. Output check**  
Checks `books_clean.csv` (columns, at least 400 rows, 2+ labels) and that the metrics are between 0 and 1  
Command: `make check`  
Artifacts: [check_outputs.py](src/check_outputs.py)

**Stage 4. Testing**  
Unit tests on small fixture files (no internet or trained model); GitLab CI runs them on every push  
Command: `make test`  
Artifacts: [tests/](tests/), [.gitlab-ci.yml](.gitlab-ci.yml)

**Stage 5. Demo**  
Predicts the category of one example title  
Command: `make demo`  
Artifacts: [predict.py](src/predict.py)

**Stage 6. API**  
FastAPI endpoint `POST /predict`  
Command: `make api`  
Artifacts: [app.py](src/app.py)

**Stage 7. Container**  
Packages API, code and trained model into a Docker image  
Command: `make build`, `make run`  
Artifacts: [Dockerfile](Dockerfile)

Structure: `src/` (pipeline plus older exercises), `tests/`, `data/`, `reports/`, `exercises/`, `deployment/` (week 6 demo), `scripts/`, `keys/`. [exercises/README.md](exercises/README.md) lists the older exercises.

## Text features and their limits

Only the title is used, as TF-IDF features from the default `TfidfVectorizer` (lowercase, single words, no stop-word list; see `build_model`). The vocabulary comes from the training split only. Unseen words give no signal, so `BookPredictor` raises an error for a title with no known words. The titles are English; I did not test other languages.

# How to run

Requirements: Python 3.11+ with `pip` and `venv`, `make`, and internet access (Docker only for the last step). On Ubuntu or WSL, first install pip and venv (needs `sudo`):

```bash
sudo apt install -y python3-pip python3-venv
make all
```

`make install` creates a virtual environment in `.venv`. Numbers from my fresh-clone run on 18 Nov 2026 ([docs/evidence/](docs/evidence/)): 517 books scraped, 451 kept in 33 categories (91 in the test set). Accuracy 0.198, macro F1 0.101, baseline (always the most common category) 0.044. All 38 tests passed.

To try the API, run `make api` and open http://localhost:8000/docs. For Docker, run `make build` (it scrapes, cleans and trains first) and `make run` (on Linux you may need `sudo`). A plain `docker build .` fails on a fresh clone, because `models/` is git-ignored.

# Reproducibility, replicability and robustness

- **Reproducibility:** the same data and code give the same result. `make all` runs every step, `requirements.txt` pins the packages, and the train/test split uses `random_state=42` (logistic regression is deterministic, so its own `random_state` has no effect). [tests/test_pipeline.py](tests/test_pipeline.py) checks that training twice gives the same accuracy. The weak spot is the live website, so [data/README.md](data/README.md) records the counts, date and a checksum of my run.
- **Replicability:** the same method gives a similar result on new data. A scraper rerun on another day should again give accuracy near 20%.
- **Robustness:** the conclusion holds when I change analysis choices on the same data. [src/robustness.py](src/robustness.py) trains the same model with five seeds for the split. On my run of 18 Nov 2026 the accuracy ranged from 0.154 to 0.209 (mean 0.180), and repeated 5-fold cross-validation gave 0.183 ± 0.032. This check only changes the split. The result is noisy (91 test books) but far above the 0.044 baseline. I have not tested other classifiers, features or data.

## How each tool helps someone else

- **Version control** → git history and the `resit` branch. **Automation** → `Makefile`. **Environment** → `requirements.txt`, `Dockerfile`.
- **Verification** → `tests/`, `src/check_outputs.py`, `.gitlab-ci.yml`. **Determinism** → `random_state=42` in `src/algorithm.py`.
- **Robustness** → `src/robustness.py`. **Provenance** → [data/README.md](data/README.md).

**Link to the course.** These choices follow the lectures: Git for version control, a Makefile for automation, a virtual environment and pinned `requirements.txt`, pytest for testing, Docker for containers, and fixed seeds for determinism. [data/README.md](data/README.md) records the source and license of the data (provenance), and GitLab CI reruns the tests in a clean container.

# Critical Reflection

## Challenges

1. **Building in Linux.** It makes a project more reproducible, but coding with `nano` was harder than in an IDE.
2. **Understanding the code.** I had to understand the code GenAI helped me write, not copy it.
3. **Data cleaning.** I found invalid labels, missing values and tiny categories, and accuracy was only about 20%.
4. **Automating the pipeline.** Connecting all stages in one Makefile was hard (file names, paths, Docker permissions).

## Deep-dives beyond the practicals

I also made my own programs:
- **Week 1:** the same change in three branches (VS Code, terminal, GitLab web interface), merged into `main` (merge commit [b90ca2a](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/commit/b90ca2a), [week 1 report](reports/week01.md)).
- **Week 2:** my Git workflow as Makefile targets (commits [9c6262b](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/commit/9c6262b), [0ceba19](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/commit/0ceba19); later replaced by the pipeline Makefile) and [scripts/automation.sh](scripts/automation.sh) (commit [879284d](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/commit/879284d), still here) ([week 2 report](reports/week02.md)).
- **Week 3:** a text analyzer class and its tests (commit [f176311](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/commit/f176311), [src/textanalyzer.py](src/textanalyzer.py), [tests/test_analyzer.py](tests/test_analyzer.py)).

## Trade-offs

- **Simple model vs. accuracy.** I chose TF-IDF with logistic regression because the goal is a reproducible pipeline, not the best algorithm, and I can explain it. The cost is about 20% accuracy across 33 categories.
- **Live website vs. a saved snapshot.** I wanted live data. The cost is that a rerun can give different data and accuracy if the site changes, so [data/README.md](data/README.md) records the counts and a checksum of my run.
- **Docker vs. a virtual environment.** A container runs the same anywhere, but Docker needed `sudo` for me, and the image needs the trained model, so `make build` runs the data chain first.

## Strengths and limits

**Strong:** one command rebuilds everything.

**Thin:**
- Accuracy is only about 20%: a pipeline demo, not a useful model.
- The scraper only reads the first page of each category.
- If the live website changes, `make all` gives different results or fails, so the CI `pipeline` job (which scrapes the live site) is allowed to fail; only `unit-tests` must pass.

## Changes after peer feedback

My week 4 reviewer (u263423) suggested:
- *Fix the typo in the `src.texanalyser` command and check every README command.* I replaced them with one `make all` and tested "How to run" on a fresh clone.
- *Explain the problems I hit and how I solved them.* I rewrote my week 5 and 6 reflections.
- *Document which GenAI suggestions I accepted or rejected.* See the synthesis below.

## GenAI Literacy Synthesis

**Task patterns.** I mostly asked GenAI about errors and setup: "no module named source" (week 3), Docker permission errors (week 4, it suggested `sudo`), and data provenance (week 5). For my final pipeline it wrote the cleaning script, the FastAPI app and my Makefiles, and helped with scraping, TF-IDF, tests and Docker. I wrote the `BookPredictor` class, week 4, the week 5 scraping code and the week 6 workbook without GenAI. In the resit an AI assistant made the commits marked `Re #4`; it found problems I had missed, such as `requirements.txt` being saved in UTF-16, which pip on Linux can't read. Some prompts are in the GenAI sections of my weekly reports (weeks 1 to 5), but I did not save most prompts, and none for the final pipeline; that gap is a lesson in itself. The resit cases are in [reports/genai_log.md](reports/genai_log.md).

**Key limitations encountered.** In week 3 the code it suggested for my text analyzer was more advanced than what we had covered, so I rewrote it with simple loops ([src/textanalyzer.py](src/textanalyzer.py)). In the final pipeline the scraper saved one file name while the training script expected another, so I fixed the names by hand and changed the code and CSV several times before the model trained. I cannot trust GenAI without checking it.

A concrete example from the resit: the AI assistant rewrote my `Makefile` so that `make install` creates the virtual environment, using a variable `VENV` (`$(VENV)/bin/python`). In WSL I got `make: *** No rule to make target '/bin/python', needed by 'install'.  Stop.` because `VENV` was empty there. We renamed it to `VENV_DIR := .venv` and then it worked. Before that, `make install` failed with `/usr/bin/python3: No module named pip`, because a fresh Ubuntu in WSL has no pip; the fix was `sudo apt install -y python3-pip python3-venv`, now in "How to run". I only found both because I ran the command myself.

**Trade-off analysis.** GenAI saved me a lot of time on setup and errors, such as the `sudo` fix for Docker, the `pip` fix and the Makefile rewrite. But this only counted when I checked the result: the Makefile change looked finished, yet the `VENV` bug was only fixed because I ran `make install` in WSL and read the error. With code it was the same: the week 3 text analyzer it suggested was too advanced for me, and in the final pipeline the scraper and training script used different file names. I only learned when I simplified or fixed the code myself. So the trade-off is speed against understanding. My stance is to use GenAI for setup problems, errors and explanations, where a wrong answer shows up as soon as I run it, and to keep the code I have to explain, because I cannot defend code I do not understand. This stance can fail when an error is silent. The Makefile change only failed on a different machine (WSL), and a wrong result that still runs, like a file-name or data mistake that still trains a model, gives no error. So running the code is not enough: I also need tests and a check of the outputs.

**Principles I would keep.** I only keep code I can explain line by line. If something is more advanced than I understand, I rewrite it or leave it out. I also do not trust code only because it runs.

**Future intentions.** In my next projects I will use GenAI to simplify concepts and to ask the quick questions that pop into my head, and keep writing the main work myself. I also plan to keep a short log of my prompts for important work, because I did not save most of mine.

## Next steps

1. **Save a dated copy of the data**, so results can be reproduced even if the website changes. This comes first, because it fixes the biggest weakness.
2. **Scrape every page of each category**, not just the first.
3. **Add the book description as a feature**, since the title alone says little.
4. **Test other classifiers** (for example naive Bayes), to see whether the weak result is about the data or my model.
