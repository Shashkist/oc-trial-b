"""Small text statistics helpers."""

import re

_END_MARK_RUN = re.compile(r"[.!?]+")


def word_count(text: str) -> int:
    """Return the number of whitespace-separated words in ``text``."""
    return len(text.split())


def sentence_count(text: str) -> int:
    """Return the number of sentences in ``text``.

    A sentence ends with a run of ``.``, ``!`` or ``?``; a run such as ``...``
    or ``?!`` ends a single sentence. Text left over after the last end mark
    counts as one more sentence. Empty or whitespace-only text, and text made
    only of end marks, has no sentences.
    """
    count = 0
    previous_end = 0
    for match in _END_MARK_RUN.finditer(text):
        if text[previous_end : match.start()].strip():
            count += 1
        previous_end = match.end()
    if text[previous_end:].strip():
        count += 1
    return count
