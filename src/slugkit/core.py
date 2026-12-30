"""The slugify function."""

from __future__ import annotations

import re
import unicodedata

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(text: str, max_length: int | None = None) -> str:
    """Turn text into a URL slug.

    Accents are folded to ASCII (characters with no ASCII form are dropped), the text is
    lower-cased, and every run of characters other than a-z and 0-9 becomes one hyphen.
    Hyphens at both ends are removed. When max_length is given, the slug is cut to at
    most that many characters and never ends in a hyphen. A max_length below 1 raises
    ValueError.
    """
    if max_length is not None and max_length < 1:
        raise ValueError("max_length must be at least 1")
    folded = (
        unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    )
    slug = _NON_ALNUM.sub("-", folded.lower()).strip("-")
    if max_length is not None:
        slug = slug[:max_length].rstrip("-")
    return slug
