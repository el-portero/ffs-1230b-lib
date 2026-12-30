PYTHON ?= python3
VENV = .venv

.PHONY: install build test lint

install:
	$(PYTHON) -m venv $(VENV)
	$(VENV)/bin/python -m pip install --upgrade pip
	$(VENV)/bin/python -m pip install -e '.[dev]'

build:
	$(VENV)/bin/python -m pip wheel --no-deps -w dist .

test:
	$(VENV)/bin/python -B -m pytest

lint:
	$(VENV)/bin/ruff check .
	$(VENV)/bin/ruff format --check .
