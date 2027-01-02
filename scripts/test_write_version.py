import json
import os
import re
import subprocess
from pathlib import Path

import pytest

SCRIPT = Path(__file__).with_name("write-version.sh")
IDENTITY = ["-c", "user.name=t", "-c", "user.email=t@example.com"]


def git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *IDENTITY, *args], cwd=repo, check=True, capture_output=True)


def run_script(
    cwd: Path, *args: str, env_overrides: dict[str, str] | None = None
) -> subprocess.CompletedProcess[str]:
    env = {
        k: v
        for k, v in os.environ.items()
        if k
        not in (
            "GIT_DIR",
            "GIT_INDEX_FILE",
            "GIT_WORK_TREE",
            "GIT_PREFIX",
            "CF_PAGES_COMMIT_SHA",
            "GITHUB_SHA",
        )
    }
    if env_overrides:
        env.update(env_overrides)
    return subprocess.run(
        [SCRIPT, *args], cwd=cwd, env=env, capture_output=True, text=True
    )


@pytest.fixture
def repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    # A git hook sets these, and they would point the test's git at the real repo.
    for name in ("GIT_DIR", "GIT_INDEX_FILE", "GIT_WORK_TREE", "GIT_PREFIX"):
        monkeypatch.delenv(name, raising=False)
    git(tmp_path, "init", "-b", "main")
    (tmp_path / "README.md").write_text("# test\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-m", "initial")
    return tmp_path


def test_reads_version_from_package_json_and_commit_from_git(repo: Path) -> None:
    (repo / "package.json").write_text('{\n  "name": "app",\n  "version": "1.2.3"\n}\n')
    git(repo, "add", "package.json")
    git(repo, "commit", "-m", "add package")

    out = repo / "dist" / "version.json"
    result = run_script(repo, str(out))
    assert result.returncode == 0, result.stderr

    data = json.loads(out.read_text())
    assert data["version"] == "1.2.3"
    assert re.fullmatch(r"[0-9a-f]{7,}", data["commit"])
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", data["builtAt"])


def test_reads_version_from_version_txt(repo: Path) -> None:
    (repo / "version.txt").write_text("  2.4.0 \n")
    out = repo / "public" / "version.json"

    result = run_script(repo, "public/version.json")
    assert result.returncode == 0, result.stderr

    data = json.loads(out.read_text())
    assert data["version"] == "2.4.0"
    assert data["commit"].endswith("-dirty") is False


def test_reads_version_from_git_tag_when_no_file(repo: Path) -> None:
    git(repo, "tag", "v0.9.0")
    out = repo / "version.json"

    result = run_script(repo, "version.json")
    assert result.returncode == 0, result.stderr

    data = json.loads(out.read_text())
    assert data["version"] == "v0.9.0"
    assert re.fullmatch(r"[0-9a-f]{7,}", data["commit"])


def test_falls_back_to_ci_sha_outside_git(tmp_path: Path) -> None:
    out = tmp_path / "dist" / "version.json"
    result = run_script(
        tmp_path,
        "dist/version.json",
        env_overrides={"CF_PAGES_COMMIT_SHA": "abcdef1234567890"},
    )
    assert result.returncode == 0, result.stderr

    data = json.loads(out.read_text())
    assert data["version"] == ""
    assert data["commit"] == "abcdef1"


def test_marks_dirty_working_tree(repo: Path) -> None:
    (repo / "README.md").write_text("modified\n")
    result = run_script(repo, "version.json")
    assert result.returncode == 0, result.stderr

    data = json.loads((repo / "version.json").read_text())
    assert data["commit"].endswith("-dirty")


def test_missing_argument_exits_2(tmp_path: Path) -> None:
    result = run_script(tmp_path)
    assert result.returncode == 2
    assert "usage:" in result.stderr
