from __future__ import annotations

import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = (
    "README.md",
    "AGENTS.md",
    "CONTRIBUTING.md",
    "CODE_REVIEW.md",
    "SECURITY.md",
    "docs/README.md",
    "scripts/README.md",
    "scripts/project_env.sh",
    "scripts/validate_repository",
    "skills/README.md",
    "skills/MANIFEST.md",
    "skills/agentic-workflow/SKILL.md",
    "pyproject.toml",
    "LICENSE",
)
REQUIRED_DIRECTORIES = (
    "configs",
    "data",
    "docs",
    "prompts",
    "schemas",
    "scripts",
    "src",
    "tests",
    "tmp",
    "tools",
    "skills",
)


def main() -> int:
    missing_files = [
        path for path in REQUIRED_FILES if not (PROJECT_ROOT / path).is_file()
    ]
    missing_directories = [
        path for path in REQUIRED_DIRECTORIES if not (PROJECT_ROOT / path).is_dir()
    ]
    if missing_files or missing_directories:
        if missing_files:
            print(f"Missing files: {', '.join(missing_files)}", file=sys.stderr)
        if missing_directories:
            print(
                f"Missing directories: {', '.join(missing_directories)}",
                file=sys.stderr,
            )
        return 1

    for schema_path in (PROJECT_ROOT / "schemas").glob("*.json"):
        json.loads(schema_path.read_text(encoding="utf-8"))
    if not list((PROJECT_ROOT / "skills/vendor").rglob("SKILL.md")):
        print("No vendored skills found", file=sys.stderr)
        return 1
    print(f"Repository structure is valid: {PROJECT_ROOT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
