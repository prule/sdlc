## Tools

- **build**: uv, with `pyproject.toml`, a committed `uv.lock` and Python pinned in `.python-version`. `./run` calls `uv run ruff`, `uv run pyright` and `uv run pytest`; their settings live in `pyproject.toml`.
- **format**: `ruff format`.
- **markdown**: `mdformat` with `mdformat-gfm`, pinned in the dev group.
- **lint**: `ruff check` with the `F` and `B` rule sets as errors.
- **null-safety**: pyright in `strict` mode; narrow every `X | None` before use.
- **coverage**: pytest-cov writing `coverage.xml`.

## Python

- Type hints on every function signature. No `Any`; take `object` and narrow.
- Parse external data (JSON, environment, CLI arguments) into a dataclass or Pydantic model at the boundary; no raw `dict` past it.
- Never a bare `except:`, and never `except Exception: pass`.
- Paths are `pathlib.Path`. `subprocess` takes a list of arguments, never `shell=True`.
- A standalone script declares its Python version and pinned dependencies in an inline `# /// script` block (PEP 723) and runs with `uv run`. Once another module imports it, it moves into the package with tests.
