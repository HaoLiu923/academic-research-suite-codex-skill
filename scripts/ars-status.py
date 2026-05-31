#!/usr/bin/env python3
"""Print the ARS source status used by the Codex skill."""

from __future__ import annotations

from pathlib import Path
import subprocess


SKILL_ROOT = Path(__file__).resolve().parents[1]
SOURCE = SKILL_ROOT / "references" / "source"
SKILL_NAMES = [
    "deep-research",
    "academic-paper",
    "academic-paper-reviewer",
    "academic-pipeline",
]


def run_git(args: list[str]) -> str:
    try:
        return subprocess.check_output(
            ["git", *args],
            cwd=SOURCE,
            text=True,
            stderr=subprocess.STDOUT,
        ).strip()
    except Exception as exc:  # pragma: no cover - diagnostic helper
        return f"unavailable: {exc}"


def main() -> int:
    print(f"ARS source: {SOURCE}")
    if not SOURCE.exists():
        print("status: missing")
        print("hint: run scripts/bootstrap-source.sh from the skill directory")
        return 1

    missing = [name for name in SKILL_NAMES if not (SOURCE / name / "SKILL.md").is_file()]
    if missing:
        print("missing SKILL.md:", ", ".join(missing))
        return 1

    print("status: ok")
    print("commit:", run_git(["rev-parse", "--short", "HEAD"]))
    print("branch:", run_git(["branch", "--show-current"]))
    print("shallow:", run_git(["rev-parse", "--is-shallow-repository"]))
    print("skills:", ", ".join(SKILL_NAMES))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
