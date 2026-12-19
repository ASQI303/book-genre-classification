"""
Robustness check on the same cleaned data, in two ways:
1. Train the same model with 5 different seeds for the train/test split and compare the accuracy.
2. Repeated stratified cross-validation (5 folds, repeated 3 times): every book is tested.
If the accuracy only changes a little, the conclusion ("a title alone is a weak signal for genre")
does not depend on one lucky split. Logistic regression is deterministic, so only the split changes.
Run with: python -m src.robustness   (after `make clean-data`)
"""
import os

import pandas as pd
from sklearn.model_selection import RepeatedStratifiedKFold, cross_val_score

from src.algorithm import DATA_PATH, SEED, build_model, train_and_evaluate

SEEDS = [0, 1, 2, 3, 4]
OUTPUT_PATH = "results/robustness.csv"
CV_OUTPUT_PATH = "results/cv_summary.csv"


def seed_accuracies(df, seeds=SEEDS):
    """Return a DataFrame with one row per seed and its test accuracy."""
    rows = []
    for seed in seeds:
        _, acc, _ = train_and_evaluate(df, seed=seed)
        rows.append({"seed": seed, "accuracy": acc})
    return pd.DataFrame(rows)


def cv_accuracy(df, n_splits=5, n_repeats=3, seed=SEED):
    """Return a one-row DataFrame with the mean and standard deviation of the fold accuracies."""
    cv = RepeatedStratifiedKFold(n_splits=n_splits, n_repeats=n_repeats, random_state=seed)
    scores = cross_val_score(build_model(), df["title"], df["label"], cv=cv, scoring="accuracy")
    return pd.DataFrame([{
        "n_splits": n_splits,
        "n_repeats": n_repeats,
        "n_scores": len(scores),
        "mean_accuracy": scores.mean(),
        "std_accuracy": scores.std(),
    }])


if __name__ == "__main__":
    data = pd.read_csv(DATA_PATH)
    results = seed_accuracies(data)
    print(results.to_string(index=False))
    print(f"Mean accuracy {results['accuracy'].mean():.3f}, "
          f"min {results['accuracy'].min():.3f}, max {results['accuracy'].max():.3f}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    results.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved to {OUTPUT_PATH}")

    cv = cv_accuracy(data)
    row = cv.iloc[0]
    print("Repeated 5-fold CV (3 repeats): "
          f"accuracy {row['mean_accuracy']:.3f} +/- {row['std_accuracy']:.3f}")
    cv.to_csv(CV_OUTPUT_PATH, index=False)
    print(f"Saved to {CV_OUTPUT_PATH}")
