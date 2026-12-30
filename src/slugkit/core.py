"""Text helpers: slugify, is_slug, unslugify and truncate_words."""

from __future__ import annotations

import re
import unicodedata

_NON_ALNUM = re.compile(r"[^a-z0-9]+")
_SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def _strip_separator(text: str, separator: str) -> str:
    """Remove repeated copies of separator from both ends of text."""
    if not separator:
        return text
    while text.startswith(separator):
        text = text[len(separator) :]
    while text.endswith(separator):
        text = text[: -len(separator)]
    return text


def slugify(text: str, max_length: int | None = None, separator: str = "-") -> str:
    """Turn text into a URL slug.

    Accents are folded to ASCII (characters with no ASCII form are dropped), the text is
    lower-cased, and every run of characters other than a-z and 0-9 becomes one
    separator (a hyphen by default). Separators at both ends are removed. When
    max_length is given, the slug is cut to at most that many characters and never ends
    in the separator. A max_length below 1 raises ValueError.
    """
    if max_length is not None and max_length < 1:
        raise ValueError("max_length must be at least 1")
    folded = (
        unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    )
    slug = _strip_separator(_NON_ALNUM.sub(separator, folded.lower()), separator)
    if max_length is not None:
        slug = _strip_separator(slug[:max_length], separator)
    return slug


def is_slug(text: str) -> bool:
    """Return True when text is a non-empty slug as slugify makes it by default.

    A slug is lower-case ASCII letters and digits in groups joined by single hyphens,
    with no hyphen at either end.
    """
    return _SLUG.fullmatch(text) is not None


def unslugify(slug: str) -> str:
    """Turn a slug back into words: hyphens become spaces and each word is capitalised."""
    return " ".join(word.capitalize() for word in slug.split("-") if word)


def truncate_words(text: str, count: int) -> str:
    """Return the first count whitespace-separated words, joined by single spaces.

    A count at or above the number of words returns all the words, 0 returns "", and a
    negative count raises ValueError.
    """
    if count < 0:
        raise ValueError("count must not be negative")
    return " ".join(text.split()[:count])
