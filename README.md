# Python + uv Boilerplate

A minimal starter template for Python projects using:

- `uv` for environment and dependency management
- `pytest` for tests
- `ruff` for linting/formatting
- `mypy` for static typing
- `pylint` and `pydoclint` for additional code quality checks
- `pre-commit` hooks for local quality gates

## Requirements

- Python `3.14+`
- [`uv`](https://docs.astral.sh/uv/)

## Quick Start

```bash
# install dependencies (including dev tools)
uv sync --all-groups

# run the example app
uv run python -m project_name.main

# run tests
uv run pytest -q
```

## Project Layout

```text
.
├── pyproject.toml              # project metadata + tool config
├── .pre-commit-config.yaml     # local hooks
├── src/
│   └── project_name/
│       ├── __init__.py
│       └── main.py             # example application code
└── tests/
    └── test_main.py            # example pytest test
```

## Example Code Included

- `src/project_name/main.py`
  - `build_greeting(name: str) -> str`: simple pure function to demonstrate testable logic.
  - `main()`: tiny CLI-style entrypoint.
- `tests/test_main.py`
  - A minimal test validating that `build_greeting` trims whitespace.

## Common Commands (uv)

```bash
# add a runtime dependency
uv add requests

# add a dev dependency
uv add --dev pytest

# run lint/format/type checks/tests
uv run ruff check src tests
uv run ruff format src tests
uv run mypy src tests
uv run pylint src tests
uv run pytest -q
```

## Pre-commit Hooks

This repo is configured with local hooks in `.pre-commit-config.yaml`:

- Pre-commit: `ruff check --fix`, `ruff format`, `pydoclint`
- Pre-push: `pylint`, `mypy`, `pytest`

Install and use:

```bash
uv run pre-commit install
uv run pre-commit run --all-files
```

## Mypy and Pydantic

`pyproject.toml` keeps a commented `pydantic.mypy` plugin entry in `[tool.mypy]` because Pydantic is commonly used.
Uncomment it when you add `pydantic` to your dependencies.

## Using This As a Template

After creating a new project from this repository, update:

1. Rename `src/project_name/` to your actual package name.
2. Update `[project].name`, `description`, and other metadata in `pyproject.toml`.
3. Replace the example code in `src/project_name/main.py` with your application logic.
4. Replace `tests/test_main.py` with tests for your real behavior.
5. Update this `README.md` to describe your project instead of the starter setup.

## License

MIT (see `LICENSE`).
