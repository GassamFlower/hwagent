"""校验产品化重构后的结构完整：顶层入口、owner 文档、脚本、适配层、路由链接闭合、skill 元数据。

fast-fail：发现第一个问题就地报错并以非 0 退出，不捕获、不 fallback。
运行：python scripts/validate_structure.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED = [
    "SKILL.md",
    "README.md",
    "USAGE.md",
    "INDEX.md",
    "AGENTS.md",
    "manifest.json",
    "references/routes-index.md",
    "references/task-depth.md",
    "references/risk-and-guardrails.md",
    "references/evidence-ledger.md",
    "references/truth-resolution.md",
    "references/gate-protocol.md",
    "references/execution-core.md",
    "references/skill-lifecycle.md",
    "templates/Skill复验对照表.md",
    "scripts/validate_manifest.py",
    "scripts/validate_structure.py",
    "adapters/README.md",
    "adapters/codex.md",
    "adapters/claude-code.md",
]

errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def fail():
    for err in errors:
        print(f"FAIL: {err}")
    raise SystemExit(1)


def main():
    for rel in REQUIRED:
        path = ROOT / rel
        require(path.is_file(), f"缺失文件：{rel}")
        if path.is_file():
            require(path.stat().st_size > 0, f"空文件：{rel}")

    skill = ROOT / "SKILL.md"
    if skill.is_file():
        text = skill.read_text(encoding="utf-8")
        require(text.startswith("---\n"), "SKILL.md 缺少 frontmatter")
        require("name: hwagent" in text, "SKILL.md frontmatter 缺少 name: hwagent")
        require("description:" in text, "SKILL.md frontmatter 缺少 description")
        require("references/routes-index.md" in text, "SKILL.md 未指向路由唯一 owner")

    skills_dir = ROOT / "skills"
    if skills_dir.is_dir():
        for skill_path in sorted(skills_dir.glob("*.md")):
            if skill_path.name == "README.md":
                continue
            text = skill_path.read_text(encoding="utf-8")
            for field in ("verified_at:", "model_baseline:", "lifecycle:"):
                require(field in text, f"{skill_path.name} frontmatter 缺少 {field}（口径见 references/skill-lifecycle.md）")

    routes = ROOT / "references" / "routes-index.md"
    if routes.is_file():
        route_text = routes.read_text(encoding="utf-8")
        for target in re.findall(r"`((?:skills|templates|references|adapters|scripts|内功心法)/[^`]+?\.md)`", route_text):
            target = target.split("（")[0]
            if "*" in target:
                continue
            require((ROOT / target).is_file(), f"routes-index.md 引用了不存在的资产：{target}")

    readme = ROOT / "README.md"
    if readme.is_file():
        readme_text = readme.read_text(encoding="utf-8")
        require("SKILL.md" in readme_text, "README.md 未指向顶层 SKILL 入口")

    if errors:
        fail()

    print("validate_structure: PASS")
    print(f"  required_files={len(REQUIRED)}")


if __name__ == "__main__":
    main()
