# slugkit

`slugkit` turns text into URL slugs. It is a Python library that uses only the
standard library at runtime, so every project gets the same slug for the same title.

## Usage

The public API is `slugify`, `is_slug`, `unslugify` and `truncate_words`.

### `slugify(text, max_length=None, separator="-")`

```python
from slugkit import slugify

slugify("Hello, World!")  # "hello-world"
slugify("  Café   au lait  ")  # "cafe-au-lait"
slugify("a" * 200, max_length=50)  # 50 characters, never ends in a hyphen
slugify("Hello World", separator="_")  # "hello_world"
```

Accents are folded to ASCII and characters with no ASCII form are dropped. The text is
lower-cased, and every run of characters other than letters and digits (underscores
included) becomes one separator. Empty or punctuation-only text gives `""`.

`max_length` cuts the slug to at most that many characters and removes a trailing
separator left by the cut. A `max_length` below 1 raises `ValueError`, also when a
`separator` is given.

`separator` is the string that replaces each run of other characters. It defaults to a
hyphen. It is never left at the start or the end of the slug, nor after the
`max_length` cut.

### `is_slug(text)`

```python
from slugkit import is_slug

is_slug("hello-world")  # True
is_slug("Hello World")  # False
```

Returns `True` when the text is a non-empty slug in the shape `slugify` makes with the
default separator: lower-case ASCII letters and digits in groups joined by single
hyphens, with no hyphen at either end. `""`, `"-a"` and `"a--b"` give `False`.

### `unslugify(slug)`

```python
from slugkit import unslugify

unslugify("hello-world")  # "Hello World"
unslugify("the-2nd-time")  # "The 2nd Time"
```

Splits on hyphens, ignores empty parts, capitalises each word and joins the words with
single spaces. It cannot restore the original text, only a readable title.

### `truncate_words(text, count)`

```python
from slugkit import truncate_words

truncate_words("one two three four", 2)  # "one two"
```

Returns the first `count` words, where words are separated by any whitespace, joined by
single spaces. A `count` at or above the number of words returns all the words, `0`
returns `""`, and a negative `count` raises `ValueError`.

Command line:

```sh
python -m slugkit "Hello, World!"                 # prints hello-world
python -m slugkit --max-length 5 "Hello, World!"  # prints hello
```

It exits 0 (even when the slug is empty), and exits 2 on a usage error such as a
missing text or a `--max-length` below 1.

## Requirements

- python3 3.9 or later, with the `venv` module
- GNU make

## Development

```sh
make install   # creates .venv and installs slugkit in editable mode with pytest and ruff
make build     # builds a wheel into dist/
make test      # runs the pytest suite
make lint      # runs ruff check and ruff format --check
```

## CI

`.github/workflows/ci.yml` runs on every push and pull request. On Python 3.9 and 3.13
it runs `make install`, `make build`, `make lint` and `make test`.
