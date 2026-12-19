# Privacy-Aware Prompt Processing Framework

A gateway that finds sensitive data in prompts and retrieved documents, masks it before it
reaches a language model, and restores it only for people who are allowed to see it.

Built with Python, FastAPI, pytest and Docker. See `docs/` for the project abstract and literature review.

## Run

    pip install -r requirements.txt
    uvicorn app.main:app --reload
    pytest

## Status

Week 1 done: entity detection (`app/detector.py`), masking (`app/masker.py`), `/health` and `/detect`.
See `PROJECT_WEEKLY_ROADMAP.md`.
