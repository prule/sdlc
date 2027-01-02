import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("light-checks.sh")
IDENTITY = ["-c", "user.name=t", "-c", "user.email=t@example.com"]


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *IDENTITY, *args], cwd=repo, check=True, capture_output=True)


def commit(repo: Path) -> None:
    git(repo, "add", "-A")
    git(repo, "commit", "-m", "change")


def write(repo: Path, *paths: str) -> None:
    for path in paths:
        (repo / path).parent.mkdir(parents=True, exist_ok=True)
        (repo / path).write_text("changed\n")


def is_light(repo: Path, *args: str) -> bool:
    return (
        subprocess.run([SCRIPT, *args], cwd=repo, capture_output=True).returncode == 0
    )


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    # A git hook sets these, and they would point the test's git at the real repo.
    for name in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_PREFIX"):
        monkeypatch.delenv(name, raising=False)
    git(tmp_path, "init", "-b", "main")
    for path in ("README.md", "src/app.ts"):
        (tmp_path / path).parent.mkdir(exist_ok=True)
        (tmp_path / path).write_text("one\ntwo\nthree\n")
    commit(tmp_path)
    git(tmp_path, "update-ref", "refs/remotes/origin/main", "HEAD")
    return tmp_path


@pytest.mark.parametrize(
    "paths",
    [
        ["README.md"],
        ["docs/a new ünicode.md"],
        [".github/workflows/ci.yml"],
        ["portfolio.json"],
        ["README.md", ".github/workflows/ci.yaml", "portfolio.json"],
        ["build/icon.svg", "build/icon.png", "build/icon.ico", "build/icon.icns"],
        ["docs/a.jpg", "docs/b.jpeg", "docs/c.webp"],
    ],
)
def test_docs_images_and_workflows_are_light(repo: Path, paths: list[str]) -> None:
    write(repo, *paths)
    assert is_light(repo)
    commit(repo)
    assert is_light(repo)


@pytest.mark.parametrize(
    "path",
    [
        "src/app.ts",
        "run",
        "package.json",
        "nested/portfolio.json",
        ".github/scripts/build.sh",
        "notes.md.ts",
        "icon.svg.ts",
        "png",
    ],
)
def test_any_other_file_needs_every_check(repo: Path, path: str) -> None:
    write(repo, "README.md", "build/icon.png", path)
    assert not is_light(repo)
    commit(repo)
    assert not is_light(repo)


def test_no_changes_need_every_check(repo: Path) -> None:
    assert not is_light(repo)


def test_code_renamed_to_markdown_needs_every_check(repo: Path) -> None:
    git(repo, "mv", "src/app.ts", "app.md")
    commit(repo)
    assert not is_light(repo)


def test_deleted_code_needs_every_check(repo: Path) -> None:
    git(repo, "rm", "src/app.ts")
    commit(repo)
    assert not is_light(repo)


def test_committed_code_undone_on_disk_needs_every_check(repo: Path) -> None:
    write(repo, "src/app.ts", "README.md")
    commit(repo)
    git(repo, "checkout", "origin/main", "--", "src/app.ts")
    assert not is_light(repo)


def test_a_missing_origin_main_needs_every_check(repo: Path) -> None:
    git(repo, "update-ref", "-d", "refs/remotes/origin/main")
    write(repo, "README.md")
    assert not is_light(repo)


@pytest.mark.parametrize("path", ["content/post.md", "content/photo.png"])
def test_a_path_matching_the_regex_needs_every_check(repo: Path, path: str) -> None:
    write(repo, "README.md", path)
    assert is_light(repo)
    assert is_light(repo, "^src/")
    assert not is_light(repo, "^content/")


def test_a_bad_regex_needs_every_check(repo: Path) -> None:
    write(repo, "README.md")
    assert not is_light(repo, "(")
