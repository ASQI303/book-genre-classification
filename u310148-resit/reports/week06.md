# 📅 Week 6: Web deployment & model serving

## 🛠️ 1. What I Built

- **Summary**: This week I learnt about web deployment and model serving. 
- **Key Tools Used**: FastAPI, uvicorn, pydantic.
- **Artifact Location**:
  - [deployment/api.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/deployment/api.py) and [deployment/app.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/deployment/app.py): my week 6 practical work.
  - [src/app.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/src/app.py): the API for my final book-category model (see Exploration).
- **How to Run** (from the repo root, after `make all`, which trains the model):
  ```bash
  uvicorn src.app:app --reload
  ```
  Then open http://127.0.0.1:8000/docs and send a title to `POST /predict`. On 8 Nov 2026, `{"title": "Collected Poems"}` returned `{"title":"Collected Poems","predicted_category":"Poetry"}`.

## 🔍 2. My Exploration

- **What I Investigated Further** *(added during the resit)*: In week 6 itself I didn't go beyond the workbook. Later I applied it to my own portfolio project: [src/app.py](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/src/app.py) serves my own book-category model instead of the workbook's, and I added a [Dockerfile](https://gitlab.uvt.nl/rmd/2026-fall/u310148/-/blob/resit/Dockerfile) so the API runs in a container, because I wanted to show that I had also learned Docker.

## 🤖 3. Use of GenAI

- **What I Asked It To Do**: I did not use GenAI for this I did everythin as written in workook and it worked.
  *During the resit:* I asked a GenAI assistant to connect the API to my final book-category model and make it handle bad input.
- **What I Got and Did With It**: I did not use GenAI.
  *During the resit:* it made [src/app.py](../src/app.py) load the model on the first request, added a `/health` endpoint, made `/predict` return error 422 when a title has no usable words, and added tests in `tests/test_app.py` (commit `65c9cec`). It also fixed `deployment/app.py` and `deployment/api.py` (`ad60bb6`) and made the Dockerfile run as a non-root user with a health check (`f3292ba`). I kept these after the tests passed and `/predict` returned a category for a test title.
- **Risks or Misuses You Noticed**: There was nothing ambigious. 
  *During the resit:* GenAI added more than the workbook asked for (lazy loading, a health check), so I had to read and understand that code before keeping it. The Docker changes could not be built where they were written, so I still have to check `make build` myself.

### AI–Reproducibility Connection

- How did your GenAI use (or non-use) affect the reproducibility of your work
  this week?
  I did not use GenAI. Because I followed the workbook, there is no generated code to check, and anyone can reproduce it with the run guide above.
- Would the generated code need extra documentation or verification before
  someone else could rely on it?
  No
  *During the resit:* the API code written with GenAI is checked by `tests/test_app.py`, which runs in CI, so someone else does not have to trust it blindly.

### This Week's Trade-off

- **Efficiency vs. learning**: I did not use GenAI for this. I didn't use GenAI because the workbook steps worked as written. It probably took a bit longer, but I understood each step myself.
- **If you chose not to use GenAI for something**: I chose not to use GenAI for the week 6 practical itself, so I understood each FastAPI step before using GenAI to extend it during the resit.

### Responsible Use

- What did you do to make sure you *understood* the output rather than just
  used it?
  I tried to implement it into my porfolio project. To check I understood FastAPI, I applied it to my own portfolio project by serving my book-category model in `src/app.py`, instead of only running the workbook example.

## 💬 4. Reflection

- How did this week's work support reproducibility or deployment?
Fast API does not directly help in reproducibility but it helps in checking the model.
*Looking back during the resit:* My goal was a reproducible pipeline, not the best algorithm. FastAPI doesn't make the results reproducible by itself, but it makes the model easy to check: anyone can send a title to `/predict` and get the same JSON answer without running my scripts.
- What was most confusing, or most interesting?
Nothing was confusing everything was straight forward.
- If someone else opened your repo today, what would help them use this part?
Should be understandable. 
