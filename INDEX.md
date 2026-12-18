# hwagent · 总索引与唯一真源注册表

> 本文件回答两个问题：
> 1. 「某个东西在哪？」→ 第一节目录地图
> 2. 「某个概念的唯一真源是哪份文件？其他文件能改它吗？」→ 第二节真源注册表
>
> **规则**：同一概念只允许一处真源；其余位置一律写链接或引用，禁止复制正文。
> 改知识前先找到真源再改；找不到真源的内容视为孤儿，先登记到第四节「待收敛清单」。
> README 负责「这是什么 + 怎么用」，本文件负责「什么在哪 + 谁是权威」。

---

## 一、目录地图（什么在哪）

| 目录/文件 | 装什么 | 什么时候用 |
|---|---|---|
| `SKILL.md` | 单一顶层 owner：发现面、快速路径、启动协议、执行定律 | **AI 入口**：对话层挂载 skill 时 |
| `README.md` | 两层分工、日常用法、场景→原则速查、命名/门禁/状态 | **人读入口**：第一次打开先读 |
| `USAGE.md` | 三轴用法：状态/形态/平台如何组合使用 | **使用指南**：按形态或状态选做法时翻 |
| `INDEX.md`（本文件） | 目录地图 + 真源注册表 | **导航**：不确定某概念真源时翻 |
| `AGENTS.md` | agent 行为与沟通规则 | 复制到业务项目做宪法底稿时 |
| `STYLE.md` | 语言与输出风格 | 需要拟人化对话时按需加载 |
| `manifest.json` | 能力索引：入口/owner/脚本/适配/skills/门禁/模板 | 工具发现能力、校验脚本读取时 |
| `references/` | 8 份单一 owner 文档：路由/分级/风险/证据/真源/门禁/执行/skill 生命周期 | AI 按 route 与 lens 按需加载 |
| `scripts/` | 2 个校验脚本（python 驱动，fast-fail） | 结构/索引变更后验证 |
| `adapters/` | 宿主适配层（通用/Codex/Claude Code） | 接入新宿主时 |
| `skills/` | 18 个 Skill 方法论（给 AI 的规则），入口 `skills/README.md` | 项目启动时导入到项目 |
| `templates/` | 4 张门禁卡 + PROJECT_STATUS + 12 份模板/清单 | 建工作台、过门禁时 |
| `内功心法/` | 判断层：10 条第一性原理 P01–P10 + 自带 manifest | 门禁卡和 skill 没覆盖的新判断 |

执行层与判断层之外的内容未随骨架迁移；原 Vibe_Coding 的已移除资产清单见其 README 与 Git 历史，本骨架不维护。

---

## 二、真源注册表（概念 → 唯一真源 → 消费方）

> 「消费方」列指该概念的派生表达。派生内容可引用、可展示，不允许改真源之外的副本。
> 派生处与真源不一致时，以真源为准并修正派生。

| 概念 | 唯一真源 | 派生 / 消费方 |
|---|---|---|
| **顶层推进协议**（发现面/快速路径/启动协议/执行定律） | `SKILL.md` | `adapters/*.md`（只挂载不复制）、`README.md` 入口说明 |
| **route / operation / lens / 加载映射** | `references/routes-index.md` | `SKILL.md` 发现面、`manifest.json` 的 `references` 摘要、`scripts/validate_structure.py` |
| **任务分级 D0–D3** | `references/task-depth.md` | `SKILL.md` 启动协议、`references/execution-core.md` |
| **风险 lane 与硬约束** | `references/risk-and-guardrails.md`、`AGENTS.md`（治理规则真源） | `SKILL.md` 执行定律、`adapters/*.md` |
| **证据等级 / fresh verification / 台账** | `references/evidence-ledger.md` | `templates/PROJECT_STATUS.md` 验证记录、`references/gate-protocol.md` |
| **真源冲突解决与反哺** | `references/truth-resolution.md`、`INDEX.md`（注册表） | `templates/项目减负清理清单.md`、`templates/PROJECT_STATUS.md` 变更记录 |
| **门禁推进协议**（标准在门禁卡） | `references/gate-protocol.md`；过门标准在 `templates/门禁卡-*.md` | `README.md` 门禁速查、`templates/PROJECT_STATUS.md` |
| **实现执行核心** | `references/execution-core.md` | `skills/*.md`（方法论正文）、`references/task-depth.md` |
| **能力索引与结构校验** | `manifest.json`、`scripts/validate_manifest.py`、`scripts/validate_structure.py` | 各入口与适配层的登记 |
| **skill 元数据与复验淘汰**（verified_at / model_baseline / lifecycle） | `references/skill-lifecycle.md` | 18 个 `skills/*.md` frontmatter、`templates/Skill复验对照表.md`、`scripts/validate_structure.py` |
| **5 条核心心法** | `内功心法/02-驭AI/P05-补齐AI的五种默认.md` | `AGENTS.md` 规则、各 Skill 的原则段；原 README「核心心法」已并入判断层 |
| **判断原则**（10 条 P01–P10） | `内功心法/01-立心/`、`02-驭AI/`、`03-成事/` 各 `Pxx` 文件 | `内功心法/00-总纲.md`、`内功心法/manifest.json`、README「遇到新情况翻哪条」 |
| **判断原则大白话手册** | 派生、只读：`内功心法/大白话手册.md` | 真源是各 `Pxx`；不作为 AI 规则、不进 manifest |
| **项目状态判断**（状态 0-4） | README「四道门禁与项目状态」 | `templates/接手项目第一天操作清单.md` |
| **四道门禁的过门标准 / 验收清单** | `templates/门禁卡-*.md` | README「四道门禁与项目状态」概览、`templates/PROJECT_STATUS.md` 验收清单 |
| **形态专项控制点（Web/APP/小程序/桌面/后端/SDK/数据AI/3D/IoT）** | `templates/形态附录-控制点.md` | `templates/门禁卡-*.md`（按形态勾选）；`templates/README.md` |
| **外部 skill 选型与适配边界** | `templates/外部技能选型清单.md` | `templates/门禁卡-架构门.md`/`业务门.md`/`上线门.md`（证据记录）；`templates/README.md` |
| **PROJECT_STATUS 的结构与维护** | `templates/PROJECT_STATUS.md` | README「12 个模板速查」原说明已移除，以模板本身为准 |
| **需求验证与 PRD** | `skills/product-validation.md` | `templates/立项文档PRD模板.md`、`templates/门禁卡-立项门.md` |
| **界面设计规范** | `skills/ui-design-system.md` | `templates/门禁卡-架构门.md`「前端骨架」 |
| **接口设计** | `skills/api-design.md` | `templates/API接口清单模板.md`、`templates/门禁卡-架构门.md`「后端骨架」 |
| **数据库运行期规则**（索引 / 事务 / 迁移 / 备份） | `skills/database-design.md` | `templates/门禁卡-架构门.md`「数据库设计」 |
| **认证、密钥、跨域、限流** | `skills/backend-security-review.md` | `templates/门禁卡-业务门.md`「安全审查」 |
| **测试自动分层** | `skills/testing-strategy.md` | `templates/门禁卡-业务门.md`「业务模块开发」 |
| **部署与运维** | `skills/deployment-and-ops.md` | `templates/上线检查清单.md`、`templates/门禁卡-上线门.md` |
| **SEO、统计与合规** | `skills/seo-analytics-compliance.md` | `templates/门禁卡-上线门.md`「SEO 与运营」 |
| **上线后反馈与迭代** | `skills/user-feedback-iteration.md` | `templates/上线后30天迭代计划.md`、`templates/PROJECT_STATUS.md`「上线后指标」 |
| **Skill 方法论**（18 个，AI 规则） | `skills/*.md`（每技能一份） | `skills/README.md`（索引）、`manifest.json` |
| **模板文件本身** | `templates/` | 使用者复制到项目 |

---

## 三、口径速查（改文档前先对表）

| 维度 | 权威口径 | 说明 |
|---|---|---|
| 顶层入口 | **1 个**：`SKILL.md` | 单一 owner；adapter 只挂载不复制协议 |
| 使用指南 | **1 份**：`USAGE.md` | 三轴用法；同步 `INDEX.md` 与 `manifest.json` 的 `core.usage` |
| owner 文档数量 | **8 份** | 以 `references/` 实际文件为准；同步 `INDEX.md` 注册表与 `manifest.json` |
| 校验脚本数量 | **2 个** | 以 `scripts/` 实际文件为准；命令写在 `manifest.json` |
| 宿主适配数量 | **3 份**（通用 + Codex + Claude Code） | 以 `adapters/` 实际文件为准；新宿主先登记再接入 |
| Skill 数量 | **18 个** | 以 `skills/` 实际文件为准；新增或退役时同步 `skills/README.md` 与顶层 `manifest.json` |
| Skill 排序 | 以顶层 `manifest.json` 的 `skills[].order` 为准 | `skills/README.md` 有门禁归位图，`templates/README.md` 有模板排序表 |
| 门禁数量 | **4 道**（立项 / 架构 / 业务 / 上线） | 以 `templates/门禁卡-*.md` 为准，README 只做速查 |
| 状态数量 | **5 种**（0 纯想法 / 1 烂尾 / 2 半成品 / 3 黑盒 / 4 健康） | 以 README「四道门禁与项目状态」为准 |
| 门禁指标数量 | 以 `templates/门禁卡-*.md` 为准 | 不再在多处登记数字，避免同步负担 |
| 判断原则数量 | **10 条**（P01–P10） | 以 `内功心法/manifest.json` 为准，README 的场景表是速查 |

已移除口径：生成器 stage 1-15 编号、14 阶段模型，未随骨架迁移，原库 Git 历史可查。

a-r 文档前缀命名仍在使用：四张门禁卡底部的「文档命名」是唯一真源，项目文档统一放业务项目 `docs/`，宪法 `AGENT_CONSTITUTION.md` 除外。

---

## 四、待收敛清单（先登记不解决）

暂无。上一次登记的「阶段编号模型未统一」已随 `companion/`、`docs/` 归档关闭。

---

## 五、给维护者的检查清单（每次提交前）

- [ ] 改的是真源吗？若改的是派生副本 → 停，改真源再同步。
- [ ] 引用的概念和注册表口径一致吗？（Skill 数量、门禁数量、状态数量、原则数量）
- [ ] 新增文件在目录地图里有位置吗？没位置 = 不该加。
- [ ] 新规则是否标了使用场景？没标 = 不入库。
- [ ] 判断层新原则是否先在一个完整项目验证过？没验证 = 只记踩坑，不升级为 Pxx。
- [ ] 连续两个季度零引用的资产是否该从工作区移除？
