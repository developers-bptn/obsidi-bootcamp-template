"""Lab 1: your first API.

Run it:   uv run uvicorn app.main:app --reload
Check it: uv run pytest tests/test_lab1_api.py
"""
from fastapi import FastAPI

app = FastAPI(title="Bootcamp API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.get("/greet")
def greet(name: str = "") -> dict:
    """TODO (lab 1): return {"message": "Hello, <name>!"}.

    Rules:
    - If name is missing or only spaces, greet "friend".
    - Trim spaces around the name.
    - Names longer than 50 characters: answer with HTTP 422 (use fastapi.HTTPException).
    """
    raise NotImplementedError("Lab 1: implement /greet")
