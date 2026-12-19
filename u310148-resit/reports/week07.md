# Week 7: Polish & final submission

My final portfolio is [README.md](../README.md). This report lists where each part of it is and what I did in week 7 and for the resit.

## Where to find each part of the portfolio

- **Snapshot**: the stage list and the "Structure" paragraph under "Technical overview" in the README.
- **How to try it**: "How to run" in the README: `make all`, then `make api`.
- **Why these pieces matter**: "Reproducibility, replicability and robustness" and "How each tool helps someone else" in the README.
- **Deep-dives**: "Deep-dives beyond the practicals" in the README and the Exploration sections of [week05.md](week05.md) and [week06.md](week06.md).
- **Peer feedback**: "Changes after peer feedback" in the README.
- **GenAI Literacy Synthesis**: "GenAI Literacy Synthesis" in the README, which revises my week 4 draft position.
- **What next**: "Next steps" in the README.

## What I did in week 7 and the resit

- Rewrote the README as the final portfolio and tested its "How to run" commands on a fresh clone.
- Made `make all` run the whole pipeline (environment, scraping, cleaning, training, robustness check, tests, demo) with one command.
- Added tests that run without internet or a trained model, a robustness check over five train/test splits, and GitLab CI that runs the tests on every push.
- Cleaned the repo: removed the Anaconda installer and duplicate files, moved old exercises to `exercises/`, documented the data in [data/README.md](../data/README.md) and added [CITATION.cff](../CITATION.cff).
- All commits for the resit start with `Re #4` and are on the `resit` branch.
