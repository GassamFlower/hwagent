# Claude Code 适配

## 入口

把 `SKILL.md` 作为 skill 说明挂到 Claude Code 的 skill 发现位置；`description` 是唯一发现面。
项目宪法仍以 `AGENTS.md` 为底稿；`SKILL.md` 只提供推进协议，不替代项目宪法。

## 验证命令

```text
python scripts/validate_manifest.py
python scripts/validate_structure.py
```

## 可选增强（不并入内核）

- 权限allowlist、settings 钩子属于外部可选增强，按 `templates/外部技能选型清单.md` 评估
- 任何 hook 或续接行为必须在本宿主实测后才算通过；未实测标"未验证 + 原因"
- 不因引入宿主能力就放宽 `references/risk-and-guardrails.md` 的硬约束

## 不做什么

- 不把 Claude Code 专有路径/产品名写进可移植内核
- 不在本目录复制路由表、门禁标准或 skill 正文
- 不覆盖 `AGENTS.md` 的治理规则；适配层只挂载，不改规则
