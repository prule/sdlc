# engineering-rules

The engineering rules that projects load into their own `AGENTS.md`. This repo follows them too: `rules/core.md`, `rules/security.md`, `rules/operations.md`, `rules/testing.md`, `rules/docs.md` and `rules/python.md`.

## Tasks

- `./run setup`: `uv sync --locked` and register `.githooks`. Needs uv 0.13.17 (`pipx install uv==0.13.17`) and shellcheck.
- `./run test`: format (ruff, mdformat), then check. `./run verify` checks without rewriting; CI and the pre-push hook run it.

## Conventions

- `./run` calls `uv run` directly, as `python.md` says; tool settings live in `pyproject.toml`.
- `scripts/check_rules.py` checks every file in `rules/`. `security.md`, `operations.md`, `testing.md`, `docs.md`, `data.md`, `stack.md`, `subsystems.md`, `electron.md` and `app.md` fill no roles. A stack file needs a `## Tools` section with one `- **<role>**:` line per role in `core.md`.
- `./run verify` always runs everything here: it takes 5 seconds, and it checks the Markdown in `rules/`. Projects call `scripts/light-checks.sh` from their vendored copy, so keep it compatible with macOS's Bash 3.2.
- Before adding or editing a rule, read "Writing a rule" in `README.md`.
- Each rules file has a word budget (1,200 for `core.md`, 350 for `jvm.md`, 300 for each other file). Cut words before raising a budget.
- A blank line between two bullets makes mdformat space out the whole list. Keep lists tight.

## Never edit

- `uv.lock` by hand.
