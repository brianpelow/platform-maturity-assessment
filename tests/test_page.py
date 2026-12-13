"""Checks on the published page. Run in CI on every change."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
PAGE = ROOT / "index.html"
TEXT = PAGE.read_text(encoding="utf-8")


def _script() -> str:
    return TEXT[TEXT.rindex("<script>") + len("<script>") : TEXT.rindex("</script>")]


def test_page_is_pure_ascii() -> None:
    """Non-ASCII literals have corrupted this file before; entities cannot."""
    assert not sorted({c for c in TEXT if ord(c) > 127})


def test_page_structure() -> None:
    for tag in ("<!DOCTYPE html>", "<html", "</html>", "<script", "</script>"):
        assert tag in TEXT
    assert TEXT.count("<script") == TEXT.count("</script>")


def test_script_parses() -> None:
    node = shutil.which("node")
    if not node:
        pytest.skip("node not installed")
    subprocess.run(
        [node, "-e", "new Function(require('fs').readFileSync(0, 'utf8'))"],
        input=_script(),
        text=True,
        check=True,
    )


def test_no_credentials_in_the_page() -> None:
    for pattern in (r"sk-[A-Za-z0-9-]{16,}", r"AKIA[0-9A-Z]{16}", r"ghp_[A-Za-z0-9]{20,}",
                    r"Bearer [A-Za-z0-9._-]{20,}"):
        assert not re.search(pattern, TEXT), pattern


NUMBER_WORDS = {
    "twenty": 20, "twenty-one": 21, "twenty-two": 22, "twenty-three": 23, "twenty-four": 24,
    "twenty-five": 25, "twenty-six": 26, "twenty-seven": 27, "twenty-eight": 28,
    "twenty-nine": 29, "thirty": 30, "five": 5, "six": 6, "seven": 7,
}


def _domains() -> str:
    script = _script()
    return script[script.index("const DOMAINS") : script.index("const LEVEL_NAMES")]


def test_headline_counts_match_the_questions() -> None:
    """The page once said twenty questions while asking twenty-three."""
    hero = re.search(r"([A-Za-z-]+) domains\. ([A-Za-z-]+) questions\.", TEXT)
    assert hero, "headline not found"
    domains, questions = (NUMBER_WORDS[w.lower()] for w in hero.groups())
    assert _domains().count("{ text:") == questions
    assert _domains().count("questions: [") == domains


def test_readme_counts_match_the_page() -> None:
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    n = _domains().count("{ text:")
    assert f"across {n} questions" in readme


def test_answers_never_leave_the_browser() -> None:
    """Scoring is client-side (ADR 0001): no fetch, no XHR, no beacons."""
    script = _script()
    for call in ("fetch(", "XMLHttpRequest", "sendBeacon", "WebSocket("):
        assert call not in script, call


def test_every_recommendation_links_to_a_portfolio_repo() -> None:
    urls = re.findall(r"url: '([^']+)'", _script())
    assert urls and all(u.startswith("https://github.com/brianpelow/") for u in urls)
