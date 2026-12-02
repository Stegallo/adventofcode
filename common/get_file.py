from __future__ import annotations

import os

import requests


def _session_cookie() -> str:
    """AoC session cookie, from $AOC_SESSION or a local (git-ignored) secret.py."""
    token = os.environ.get("AOC_SESSION")
    if token:
        return token
    try:
        from secret import SESSION

        return SESSION
    except ImportError:
        return ""


def pull_file(year: str, day: str):
    S = requests.Session()
    S.headers["User-Agent"] = "github.com/stegallo"
    URL = "https://adventofcode.com/{:d}/day/{:d}/{:s}"
    YEAR, DAY = int(year), int(day)
    S.cookies.set("session", _session_cookie())
    r = S.get(URL.format(YEAR, DAY, "input"))
    with open(f"y_{YEAR}/input_day{DAY}.txt", "w") as f:
        f.write(r.text)


def submit_answer(year: int, day: int, level: int, answer: object) -> str:
    """Submit one answer to AoC and return a short outcome string.

    Never retries: a wrong or rate-limited response is simply reported. Submit
    only real (non --test) runs, and only answers you believe are correct.
    """
    S = requests.Session()
    S.headers["User-Agent"] = "github.com/stegallo"
    S.cookies.set("session", _session_cookie())
    r = S.post(
        f"https://adventofcode.com/{int(year)}/day/{int(day)}/answer",
        data={"level": int(level), "answer": str(answer)},
    )
    text = r.text.lower()
    if "that's the right answer" in text:
        return "correct"
    if "not the right answer" in text:
        hint = next((w for w in ("too high", "too low") if w in text), "")
        return f"wrong {hint}".strip()
    if "answer too recently" in text:
        return "rate-limited"
    if "already complete" in text or "did you already" in text:
        return "already-solved"
    return "unknown"
