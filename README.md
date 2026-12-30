# slugkit

`slugkit` turns text into URL slugs. It is a Python library that uses only the
standard library at runtime, so every project gets the same slug for the same title.

## Usage

```python
from slugkit import slugify

slugify("Hello, World!")  # "hello-world"
slugify("  Café   au lait  ")  # "cafe-au-lait"
slugify("a" * 200, max_length=50)  # 50 characters, never ends in a hyphen
```

Accents are folded to ASCII and characters with no ASCII form are dropped. The text is
lower-cased, and every run of characters other than letters and digits (underscores
included) becomes one hyphen. Empty or punctuation-only text gives `""`.

`max_length` cuts the slug to at most that many characters and removes a trailing
hyphen left by the cut. A `max_length` below 1 raises `ValueError`.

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
