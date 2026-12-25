# Obsidi Bootcamp labs

Hands-on labs for the Obsidi full-stack and AI bootcamp. Your course page links here.

## Start here (Day 0)

1. Click **Use this template** at the top of this page and create the copy **in your own GitHub account** (not an organization), and make it **Public** so your instructor can open it. This keeps your coding workspace free. Do not add a payment card to GitHub for this course.
2. In your copy, click **Code, then Codespaces, then Create codespace**. Wait for it to finish building.
3. Run the setup check and **paste all of its output into the Day 0 page on the course site**:

   ```bash
   python3 check_setup.py
   ```

   Everything should say `PASS`. If something says `FAIL`, the line under it tells you how to fix it. Run it again.

Working on your own computer instead? Install Python 3.11+, Git, Node 20+ and [uv](https://docs.astral.sh/uv/), clone your copy, then run `uv sync` and `python3 check_setup.py` (on Windows: `py check_setup.py`).

## Looking after your free hours

A Codespace stops by itself after a while, but stop it yourself when you finish (Codespaces menu, then Stop). Your free allowance is limited each month.

## The labs

| Lab | File to edit | Check yourself |
|---|---|---|
| 1. Your first API | `app/main.py` | `uv run pytest tests/test_lab1_api.py` |

See all at once: `uv run python scripts/grade.py`. Every time you push your work, GitHub runs the same tests (the **Actions** tab shows a table).

Do not edit the files in `tests/`. A new copy shows red in the Actions tab until you finish the labs; that is expected.

## Handing in

When your tests pass, paste your repository link (and, if asked, a short note) on the lab's course page.

## Running the API

```bash
uv run uvicorn app.main:app --reload
```

Open the forwarded port 8000 and try `/health` and `/greet?name=Ada`.
