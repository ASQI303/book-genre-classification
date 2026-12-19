# Evidence from a fresh-clone run

These files are the outputs of one full run on 18 Nov 2026 (about 18:56, Europe/Amsterdam). I cloned the `resit` branch into an empty folder, created a new virtual environment and ran the steps of `make all` (scrape, clean, train, robustness, check, tests, demo) against the live website books.toscrape.com. All 38 tests passed and `make check` printed `checks ok`.

- `metrics.csv`: accuracy, macro F1 and the baseline accuracy (always guessing the most common category) on the test set of 91 books (20% of 451).
- `robustness.csv`: the accuracy for five different seeds of the train/test split.
- `cv_summary.csv`: mean and standard deviation of the accuracy over repeated 5-fold cross-validation (3 repeats, 15 scores).

The numbers in the README come from these files. The test set is small (91 books for 33 categories), so one book more or less changes the accuracy by about one percentage point. The data comes from a live website, so a later run can give slightly different numbers.
