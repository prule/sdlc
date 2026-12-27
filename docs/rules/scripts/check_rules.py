"""Check that the rules files follow the agreed format.

Errors fail the build: structure, word budget, vague words, and a stack file that does not fill every role core.md lists.
Warnings only report: a rule that names no file, command, path or number (judged by a reviewer).

    python3 scripts/check_rules.py [rules/*.md ...]
"""

import re
import sys
from pathlib import Path

# The always-loaded layer stays about 1,000 words: core plus one stack file.
CORE = "core.md"
# Loaded by every repo next to core.md, so they fill no roles.
NO_ROLES = {
    CORE,
    "security.md",
    "operations.md",
    "testing.md",
    "docs.md",
    "data.md",
    "stack.md",
    "subsystems.md",
    "electron.md",
    "app.md",
}
WORD_BUDGET = {CORE: 1200, "jvm.md": 350}
STACK_WORD_BUDGET = 300

# Hedges and summaries that the evals showed agents ignore. Rules say must, never or prefer.
VAGUE = re.compile(
    r"\b(should|consider|try|ideally|where appropriate|as appropriate|as an? roles?|as roles)\b|\be\.g\.|\betc\b",
    re.IGNORECASE,
)
CONCRETE = re.compile(r"`|\d")
# core.md lists the roles; every stack file names a tool for each, so no role is left abstract.
ROLES_HEADING = "## Roles every stack file fills"
ROLE = re.compile(r"^- \*\*([a-z-]+)\*\*:", re.MULTILINE)


def check(name: str, text: str) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for one rules file, each a list of 'name:line: message'."""
    errors: list[str] = []
    warnings: list[str] = []
    lines = text.splitlines()

    def err(n: int, msg: str) -> None:
        errors.append(f"{name}:{n}: {msg}")

    # Stack files continue core.md, so they may start straight at a '## ' section.
    if not lines or not lines[0].startswith(("# ", "## ")):
        err(1, "the file must start with a '# ' title or a '## ' section")
    section, bullets = None, 0
    for n, line in enumerate(lines, 1):
        if n > 1 and line.startswith("# "):
            err(n, "only one '# ' title per file")
        elif line.startswith("## "):
            if section and not bullets:
                err(section, "section has no rules")
            section, bullets = n, 0
        elif line.startswith("- "):
            if not section:
                err(n, "a rule must sit under a '## ' section")
            bullets += 1
            if not CONCRETE.search(line):
                warnings.append(
                    f"{name}:{n}: names no file, command, path or number: {line[2:60]}..."
                )
        elif line.strip() and section:
            err(n, "under a section, write rules only as '- ' bullets")
        if m := VAGUE.search(line):
            err(
                n,
                f"vague word '{m.group(0)}': write must, never or prefer, and name the artefact",
            )
    if section and not bullets:
        err(section, "section has no rules")
    if not section:
        err(1, "the file has no '## ' sections")

    words = len(text.split())
    budget = WORD_BUDGET.get(name, STACK_WORD_BUDGET)
    if words > budget:
        err(1, f"{words} words, over the budget of {budget}")
    return errors, warnings


def required_roles(core_text: str) -> list[str]:
    """The roles listed under ROLES_HEADING in core.md."""
    _, found, rest = core_text.partition(ROLES_HEADING + "\n")
    return ROLE.findall(rest.split("\n## ")[0]) if found else []


def check_roles(name: str, text: str, required: list[str]) -> list[str]:
    """Errors for a stack file that misses a role, repeats one or names one core.md does not list."""
    found: list[str] = ROLE.findall(text)
    errors = [
        f"{name}: no '- **{r}**:' line for the {r} role"
        for r in required
        if r not in found
    ]
    errors += [
        f"{name}: the {r} role appears more than once"
        for r in sorted(set(found))
        if found.count(r) > 1
    ]
    errors += [
        f"{name}: '{r}' is not a role in core.md"
        for r in sorted(set(found) - set(required))
    ]
    return errors


def main(args: list[str]) -> int:
    """Check the given rules files, or every file in rules/; return 1 if any has an error."""
    paths = [Path(a) for a in args] or sorted(
        Path(__file__).resolve().parent.parent.glob("rules/*.md")
    )
    errors: list[str] = []
    warnings: list[str] = []
    files = {p.name: p.read_text() for p in paths}
    for name, text in files.items():
        e, w = check(name, text)
        errors += e
        warnings += w
    if CORE in files:
        required = required_roles(files[CORE])
        if not required:
            errors.append(f"core.md: no roles under '{ROLES_HEADING}'")
        for name, text in files.items():
            if name not in NO_ROLES:
                errors += check_roles(name, text, required)
    for w in warnings:
        print(f"warning: {w}")
    for e in errors:
        print(f"error: {e}", file=sys.stderr)
    print(f"{len(paths)} files, {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
