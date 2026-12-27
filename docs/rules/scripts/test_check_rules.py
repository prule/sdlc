from pathlib import Path

import pytest

from check_rules import check, check_roles, main, required_roles

GOOD = "# Rules\n\nIntro.\n\n## Every repo\n\n- Commit `renovate.json`.\n"


def test_a_well_formed_file_passes() -> None:
    assert check("web.md", GOOD) == ([], [])


def test_a_stack_file_may_start_at_a_section() -> None:
    assert check("web.md", "## Web\n\n- Use `pnpm`.\n") == ([], [])


def test_a_file_must_start_with_a_heading() -> None:
    errors, _ = check("web.md", "Intro.\n\n## Web\n\n- Use `pnpm`.\n")
    assert "must start with" in errors[0]


def test_only_one_title_per_file() -> None:
    errors, _ = check("web.md", GOOD + "# Another\n")
    assert "only one" in errors[0]


def test_a_rule_outside_a_section_fails() -> None:
    errors, _ = check("web.md", "# Rules\n\n- Use `pnpm`.\n\n## Web\n\n- Use `pnpm`.\n")
    assert "under a '## ' section" in errors[0]


def test_prose_under_a_section_fails() -> None:
    errors, _ = check("web.md", GOOD + "Some prose.\n")
    assert "bullets" in errors[0]


def test_an_empty_section_fails() -> None:
    errors, _ = check("web.md", GOOD + "\n## Empty\n")
    assert "no rules" in errors[0]


def test_a_vague_word_fails() -> None:
    errors, _ = check("web.md", GOOD + "- You should add a linter, e.g. oxlint.\n")
    assert len(errors) == 1
    assert "'should'" in errors[0]


def test_a_retry_is_not_a_try() -> None:
    assert check("web.md", GOOD + "- Retry `GET` only.\n")[0] == []


def test_going_over_the_word_budget_fails() -> None:
    errors, _ = check("web.md", GOOD + "- `x` " + "word " * 300 + "\n")
    assert "over the budget of 300" in errors[0]


def test_core_has_a_bigger_budget() -> None:
    assert check("core.md", GOOD + "- `x` " + "word " * 300 + "\n")[0] == []


def test_a_rule_with_no_artefact_only_warns() -> None:
    errors, warnings = check("web.md", GOOD + "- Keep it simple.\n")
    assert errors == []
    assert "names no file" in warnings[0]


def test_core_lists_the_roles_under_its_heading() -> None:
    core = "## Roles every stack file fills\n\n- **lint**: a linter.\n- **format**: a formatter.\n\n## Next\n\n- **other**: x.\n"
    assert required_roles(core) == ["lint", "format"]


def test_a_stack_file_that_fills_every_role_passes() -> None:
    assert (
        check_roles(
            "web.md",
            "- **lint**: oxlint.\n- **format**: Prettier.\n",
            ["lint", "format"],
        )
        == []
    )


def test_a_missing_role_fails() -> None:
    errors = check_roles("web.md", "- **lint**: oxlint.\n", ["lint", "format"])
    assert errors == ["web.md: no '- **format**:' line for the format role"]


def test_a_repeated_or_unknown_role_fails() -> None:
    errors = check_roles(
        "web.md", "- **lint**: a.\n- **lint**: b.\n- **docs**: c.\n", ["lint"]
    )
    assert len(errors) == 2


def test_the_rules_files_in_this_repo_pass() -> None:
    assert main([]) == 0


def test_a_core_with_no_roles_fails(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    core = tmp_path / "core.md"
    core.write_text(GOOD)
    assert main([str(core)]) == 1
    assert "no roles under" in capsys.readouterr().err


def test_cross_cutting_files_need_no_roles_but_a_stack_file_does(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    (tmp_path / "core.md").write_text(
        "## Roles every stack file fills\n\n- **lint**: `x`.\n"
    )
    cross_cutting = [
        "security.md",
        "operations.md",
        "testing.md",
        "docs.md",
        "data.md",
        "stack.md",
        "subsystems.md",
        "electron.md",
        "app.md",
    ]
    for name in [*cross_cutting, "web.md"]:
        (tmp_path / name).write_text(GOOD)
    assert main([str(p) for p in sorted(tmp_path.iterdir())]) == 1
    err = capsys.readouterr().err
    assert "web.md: no '- **lint**:'" in err
    for name in cross_cutting:
        assert name not in err
