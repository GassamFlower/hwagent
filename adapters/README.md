# Adapters（宿主适配层）

> 可移植内核是 `SKILL.md` + `references/` + `scripts/` + `skills/` + `templates/` + `内功心法/`，保持宿主中立。
> 本目录只放各宿主的入口说明，不复制内核规则，不承载路由真源，不产生第二套门禁。

## 宿主状态

| 宿主 | 入口文件 | 脚本命令 | 状态 |
|---|---|---|---|
| 通用（任意对话层） | `SKILL.md` | `python scripts/validate_manifest.py` | 可用；本知识库的默认形态 |
| Codex | `adapters/codex.md` | `python scripts/validate_manifest.py` | 入口说明；hook/插件为可选增强 |
| Claude Code | `adapters/claude-code.md` | `python scripts/validate_manifest.py` | 入口说明；hook/插件为可选增强 |

## 边界

- 本目录不声明任何未被实测的宿主行为（hook 硬拦截、fresh-session、会话续接）为已通过
- 外部插件/hook 属于可选增强，按 `templates/外部技能选型清单.md` 评估；不并入内核
- 各宿主只做"把内核挂到入口"的适配，不改真源、不改门禁口径、不改路由表
- 新宿主接入时，在此表登记入口文件与验证命令，并在 `manifest.json` 的 `adapters` 段登记
