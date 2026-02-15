# AGENTS

## Development Workflow

This repository uses a strict quality workflow. Treat code health checks as required, not optional.

1. Make focused, small changes.
2. Run quality checks locally before committing.
3. Commit regularly in small batches with clear commit messages.
4. Keep the branch in a consistently releasable state.

## Tooling and Command Style

- Use `uv` for Python-related commands.
- Prefer running tools through `uv run ...`.

Common commands:

```bash
uv run ruff check src tests
uv run ruff format src tests
uv run pydoclint --style google src tests
uv run mypy src tests
uv run pylint -rn -sn src tests
uv run pytest -q
```

## Hooks

Pre-commit and pre-push hooks are configured in `.pre-commit-config.yaml` and are expected to pass.

- Pre-commit hooks run:
  - `ruff check --fix`
  - `ruff format`
  - `pydoclint`
- Pre-push hooks run:
  - `pylint`
  - `mypy`
  - `pytest`

Install hooks if needed:

```bash
uv run pre-commit install
```

## Linting and Type-Checking Policy

Linting and type-checking are strict by design.

- Resolve issues in code instead of suppressing them.
- Do not add ignore flags or bypass options to make checks pass.
- Do not weaken rule sets without explicit approval.
- Avoid adding `noqa`, `type: ignore`, or linter disable comments unless there is a strong, documented reason and reviewer approval.
- Strongly prefer concrete, precise types over `Any`.
- Treat `Any` as a last resort and require clear justification before introducing it.

## Change Quality Expectations

- Prefer clear, explicit code over clever shortcuts.
- Add or update tests with behavioral changes.
- Keep docs in sync with behavior and tooling changes.
- If a check fails, fix the root cause before proceeding.

## Maintaining This File

Treat `AGENTS.md` as a living workflow document.

- Update this file progressively as the project evolves.
- Reflect new conventions, tooling changes, and quality expectations promptly.
- Prefer small, regular edits to this file over large infrequent rewrites.
