"""Acceptance exam for issue #3: ``sentence_count`` in ``textstats``."""

from __future__ import annotations

import inspect
import subprocess
import sys
from pathlib import Path

import pytest

from textstats import sentence_count

REPO_ROOT = Path(__file__).resolve().parents[2]


def test_sentence_count_is_importable_with_the_documented_signature() -> None:
    """Criterion 1: ``from textstats import sentence_count``; ``(text: str) -> int``."""
    assert callable(sentence_count)

    signature = inspect.signature(sentence_count)
    parameters = list(signature.parameters.values())
    assert len(parameters) == 1, "sentence_count must take exactly one parameter"

    text_parameter = parameters[0]
    assert text_parameter.name == "text"
    # Accept real objects and the string form used by ``from __future__ import annotations``.
    assert text_parameter.annotation in (str, "str")
    assert signature.return_annotation in (int, "int")


def test_sentence_count_returns_an_int() -> None:
    """Criterion 1: the return value is a genuine ``int`` (not a bool or float)."""
    result = sentence_count("One. Two.")
    assert type(result) is int


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Hello world.", 1),
        ("One. Two.", 2),
        ("A. B! C?", 3),
    ],
)
def test_period_exclamation_and_question_end_sentences(
    text: str, expected: int
) -> None:
    """Criterion 2: ``.``, ``!`` and ``?`` each end a sentence."""
    assert sentence_count(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("Wait...", 1),
        ("Really?!", 1),
    ],
)
def test_a_run_of_end_marks_ends_one_sentence(text: str, expected: int) -> None:
    """Criterion 2: a run of end marks (``...``, ``?!``) ends a single sentence."""
    assert sentence_count(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("One. Two", 2),
        ("Just words", 1),
    ],
)
def test_trailing_text_without_an_end_mark_counts_as_one_more_sentence(
    text: str, expected: int
) -> None:
    """Criterion 3: leftover text without an end mark is one more sentence."""
    assert sentence_count(text) == expected


def test_a_newline_between_sentences_still_counts_them() -> None:
    """Criterion 2/3: multi-line text counts the sentences it contains."""
    assert sentence_count("One.\nTwo!") == 2


@pytest.mark.parametrize(
    "text",
    [
        "",
        "   \n\t ",
        "...",
        "!?.",
    ],
)
def test_empty_whitespace_only_and_end_mark_only_text_has_zero_sentences(
    text: str,
) -> None:
    """Criterion 4: empty/whitespace-only or end-marks-only text has 0 sentences."""
    assert sentence_count(text) == 0


def _unit_test_files() -> list[Path]:
    unit_dir = REPO_ROOT / "tests" / "unit"
    if not unit_dir.is_dir():
        return []
    return [path for path in unit_dir.rglob("*.py") if path.is_file()]


def test_unit_tests_for_sentence_count_exist() -> None:
    """Criterion 5: unit tests for ``sentence_count`` live under ``tests/unit/``."""
    files = _unit_test_files()
    assert files, "expected unit tests under tests/unit/"
    assert any(
        "sentence_count" in path.read_text(encoding="utf-8") for path in files
    ), "expected a unit test that exercises sentence_count"


def test_existing_word_count_unit_tests_are_still_present() -> None:
    """Criterion 5: the existing ``word_count`` tests are still there."""
    files = _unit_test_files()
    assert any("word_count" in path.read_text(encoding="utf-8") for path in files), (
        "expected the existing word_count unit tests to remain"
    )


def test_unit_suite_passes() -> None:
    """Criterion 5: the whole unit suite (including ``word_count``) passes."""
    completed = subprocess.run(
        [sys.executable, "-m", "pytest", "tests/unit", "-q"],
        cwd=REPO_ROOT,
        check=False,
        capture_output=True,
        text=True,
        timeout=120,
    )
    assert completed.returncode == 0, (
        f"unit suite failed (exit {completed.returncode})\n"
        f"stdout:\n{completed.stdout}\n"
        f"stderr:\n{completed.stderr}"
    )
