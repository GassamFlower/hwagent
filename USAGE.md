# hwagent 使用指南

> 面向三种变化：**项目形态**（Web/APP/3D/IoT…）、**项目状态**（想法/烂尾/半成品/黑盒/健康）、**开发平台**（通用/Codex/Claude Code）。
> 不为每种组合新建流程。三个轴各自独立回答，组合起来就是用法。

---

## 三轴总览

| 轴 | 问什么 | 决定什么 | 真源文件 |
|---|---|---|---|
| 状态 | 项目处于 0–4 哪一类 | 从哪条 route 起步 | `README.md` 状态表 → `references/routes-index.md` |
| 形态 | 主形态/子形态是什么 | 加载哪些专项控制点 | `templates/形态附录-控制点.md` |
| 平台 | 在哪个 AI 宿主里跑 | 用哪个入口挂载 + 验证命令 | `adapters/` |

三者正交：状态不改门禁标准，形态不减通用控制点，平台不改内核规则。

---

## 轴一：按状态选起点

| 状态 | 特征 | 起步 route | 首要动作 |
|---|---|---|---|
| 0 纯想法 | 没代码没文档 | 立项引导 | `skills/01-brainstorming` → `02-product-validation`，先追问不写码 |
| 1 烂尾 | 有代码跑不起来 | 调试救援 | 先恢复稳定版，再定位根因（`skills/18-systematic-debugging`） |
| 2 半成品 | 能跑但残缺 | 接手与真源整理 | 补缺失模块与文档，走 `templates/接手项目第一天操作清单.md` |
| 3 黑盒 | 能跑但没文档 | 接手与真源整理 | 用 `references/truth-resolution.md` 反推真源，先只读 |
| 4 健康 | 能跑且有文档 | 状态与过门 | 查 `templates/PROJECT_STATUS.md`，按四门禁继续 |

多数"已完成项目"实际是状态 3（黑盒），先按黑盒处理。

---

## 轴二：按形态补控制点

1. 立项门先填 `templates/形态附录-控制点.md` 第 0 节「形态画像」：主形态、子形态/依赖、终端版本、发布渠道、敏感点、验收环境、外部阻塞项。
2. 按主形态对照对应段：Web 后台 / 官网 H5 / APP / 小程序 / 桌面 / 后端 API / SDK / 数据AI / 3D 实时渲染 / IoT。
3. 复合项目按"主形态 + 子形态附录"叠加，先做一条纵切闭环再扩模块。
4. 每个专项控制点必须落三样：**真源文档位置 + 验收指标口径 + 证据**。缺任一项按未过门处理。

快速判定（附录第 12 节）：范围冻结 + 契约唯一 + 基线可测 + 闭环证据 + 回滚可执行，才算把握住。

---

## 轴三：按平台挂载

| 平台 | 入口 | 验证命令 |
|---|---|---|
| 通用对话层 | `SKILL.md` 直接挂载，`description` 是唯一发现面 | `python scripts/validate_manifest.py`、`python scripts/validate_structure.py` |
| Codex | `adapters/codex.md` | 同上，用 `python` |
| Claude Code | `adapters/claude-code.md` | 同上 |

不在表内的平台：到 `adapters/README.md` 登记入口文件与验证命令，单点挂载，不复制内核、不新建第二套门禁。

任何 hook / 会话续接能力必须在该宿主实测后才算通过——声明存在不算通过。外部 skill 按 `templates/外部技能选型清单.md` 评估，不整包叠加。

---

## 组合示例

以"数字孪生平台方案（3D + IoT + Web，状态 0，在 Claude Code 中）"为例：

1. 挂载 `SKILL.md`，按 `adapters/claude-code.md` 连入口，跑两个校验脚本确认结构完整。
2. 状态 0 → route 选「立项引导」，`01-brainstorming` 先追问；真实用户证据、MVP 边界、外部阻塞项（样本/授权/硬件/真机）未就绪不宣称可验收。
3. 形态画像填 3D 实时渲染 + IoT + Web 后台 → 叠加附录第 2、7、10、11 节控制点：资产来源授权、坐标系与资产流水线、FPS/加载/内存基线、设备点位清单与协议、控制指令权限。
4. 按 `SKILL.md` 启动协议定任务深度；方案级决策是 D2/D3，先做计划前评审再锁定。
5. 过门证据写进 `templates/PROJECT_STATUS.md` 的验证记录表，未运行的命令写明原因。

---

## 全程固定的四件事

- **动手前**：`references/routes-index.md` 选 route，只加载证据支撑的 lens，不按名词出现就加载。
- **宣布完成前**：`references/evidence-ledger.md` 定证据等级，做 fresh verification，无证据标未验证。
- **改规则后**：`references/truth-resolution.md` 判真源，改真源再同步派生，最后跑校验脚本。
- **模型换代后**：按 `references/skill-lifecycle.md` 跑 golden task 对照，只保留带来可测收益的 skill；内核不追新。

> 一句话：**状态定起点，形态定控制点，平台定入口；收尾靠证据和真源。**
