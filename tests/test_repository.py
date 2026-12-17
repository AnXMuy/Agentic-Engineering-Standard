from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def test_required_project_directories_exist() -> None:
    for directory in (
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
    ):
        assert (PROJECT_ROOT / directory).is_dir()


def test_agent_entrypoint_points_to_workflow() -> None:
    content = (PROJECT_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    assert "docs/agent-workflow.md" in content


def test_local_skill_router_and_manifest_exist() -> None:
    assert (PROJECT_ROOT / "skills/agentic-workflow/SKILL.md").is_file()
    assert (PROJECT_ROOT / "skills/MANIFEST.md").is_file()
    assert list((PROJECT_ROOT / "skills/vendor").rglob("SKILL.md"))
