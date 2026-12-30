"""slugkit: turn text into URL slugs, using only the standard library."""

from slugkit.core import is_slug, slugify, truncate_words, unslugify

__version__ = "0.1.0"

__all__ = ["__version__", "is_slug", "slugify", "truncate_words", "unslugify"]
