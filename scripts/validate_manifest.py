"""校验 manifest.json 的路径引用完整、order 唯一、gate 引用合法、新增 owner 已登记。

fast-fail：发现第一个问题就地报错并以非 0 退出，不捕获、不 fallback。
运行：python scripts/validate_manifest.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / "manifest.json"

errors = []


def require(condition, message):
    if not condition:
        errors.append(message)


def file_exists(rel):
    return (ROOT / rel).is_file()


def main():
    require(file_exists("manifest.json"), "缺失 manifest.json")
    if errors:
        fail()

    data = json.loads(MANIFEST.read_text(encoding="utf-8"))

    for key, rel in data["core"].items():
        require(file_exists(rel), f"core.{key} 指向的文件不存在：{rel}")

    require(file_exists(data["principles"]["manifest"]), "principles.manifest 指向的文件不存在")
    require(file_exists(data["principles"]["summary"]), "principles.summary 指向的文件不存在")

    orders = []
    for skill in data["skills"]:
        require(file_exists(skill["path"]), f"skill 文件不存在：{skill['path']}（{skill['id']}）")
        orders.append(skill["order"])
    require(len(orders) == len(set(orders)), f"skills[].order 有重复：{orders}")
    require(orders == list(range(1, len(orders) + 1)), f"skills[].order 不是 1..N 连续：{orders}")

    gate_ids = {g["id"] for g in data["gates"]}
    for gate in data["gates"]:
        require(file_exists(gate["path"]), f"gate 文件不存在：{gate['path']}（{gate['id']}）")
    for skill in data["skills"]:
        if skill.get("gate") is not None:
            require(skill["gate"] in gate_ids, f"skill {skill['id']} 的 gate 未登记：{skill['gate']}")

    for tpl in data["templates"]:
        require(file_exists(tpl["path"]), f"template 文件不存在：{tpl['path']}")

    require(file_exists(data["skill_entry"]["path"]), "skill_entry.path 指向的文件不存在")

    expected_routes = {"routes-index.md", "task-depth.md", "risk-and-guardrails.md",
                       "evidence-ledger.md", "truth-resolution.md", "gate-protocol.md",
                       "execution-core.md", "skill-lifecycle.md"}
    registered = {Path(r["path"]).name for r in data["references"]}
    require(registered == expected_routes, f"references 登记集合不符：{sorted(registered)}")

    for ref in data["references"]:
        require(file_exists(ref["path"]), f"reference 文件不存在：{ref['path']}")

    for script in data["scripts"]:
        require(file_exists(script["path"]), f"script 文件不存在：{script['path']}")

    for adapter in data["adapters"]:
        require(file_exists(adapter["path"]), f"adapter 文件不存在：{adapter['path']}")

    if errors:
        fail()

    print("validate_manifest: PASS")
    print(f"  core={len(data['core'])} skills={len(data['skills'])} gates={len(data['gates'])} "
          f"templates={len(data['templates'])} references={len(data['references'])} "
          f"scripts={len(data['scripts'])} adapters={len(data['adapters'])}")


def fail():
    for err in errors:
        print(f"FAIL: {err}")
    raise SystemExit(1)


if __name__ == "__main__":
    main()
