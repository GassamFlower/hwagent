# Codex 适配

## 入口

把 `SKILL.md` 作为顶层 skill 说明挂到 Codex 的 skill 发现位置；`description` 是唯一发现面。
加载后按 `references/routes-index.md` 选 route，按 `SKILL.md` 的启动协议执行。

## 验证命令

```text
python scripts/validate_manifest.py
python scripts/validate_structure.py
```

本宿主用 `python`（3.13.9），`python3` 不可用。

## 可选增强（不并入内核）

- guardrails 类 hook（危险 Git、敏感文件、排除目标硬拦截）与会话续接插件属于外部可选增强
- 按 `templates/外部技能选型清单.md` 评估，写清用途、前置条件、禁止项、证据
- hook 是否真的生效、fresh-session 是否真的保留证据，必须在本宿主实测后才算通过；声明存在不算通过
- 不因为引入 hook 就放宽 `references/risk-and-guardrails.md` 的硬约束

## 不做什么

- 不把 Codex 专有路径/产品名写进 `SKILL.md` 或 `references/*.md` 可移植内核
- 不在本目录复制路由表、门禁标准或 skill 正文
