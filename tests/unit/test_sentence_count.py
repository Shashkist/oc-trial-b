import pytest

from textstats import sentence_count


def test_counts_sentences_ending_with_each_mark() -> None:
    assert sentence_count("A. B! C?") == 3


@pytest.mark.parametrize("text", ["Wait...", "Really?!"])
def test_a_run_of_end_marks_ends_one_sentence(text: str) -> None:
    assert sentence_count(text) == 1


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("One. Two", 2),
        ("Just words", 1),
    ],
)
def test_trailing_text_without_an_end_mark_counts_as_one_more(
    text: str, expected: int
) -> None:
    assert sentence_count(text) == expected


@pytest.mark.parametrize("text", ["", "   \n\t ", "...", "!?."])
def test_empty_whitespace_and_end_mark_only_text_has_no_sentences(
    text: str,
) -> None:
    assert sentence_count(text) == 0
