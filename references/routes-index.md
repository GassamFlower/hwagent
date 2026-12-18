# Routes Registry（路由唯一 owner）

> 本文件是 route / operation / 条件 lens / 加载映射的唯一 owner。
> `SKILL.md` 只描述发现意图，不复制本表；`manifest.json` 是资产索引，不承载路由真源。
> route 名是内部语义标识，不是用户命令，也不是关键词触发器。先按请求结果与当前证据选一条主 route，再按证据加条件 lens；条件子句里出现的文件不是默认加载。

## 主工作流路由

| Route | Purpose / 操作规则 | Operation → 交付 | 加载 |
|---|---|---|---|
| 状态与过门 | 审计已理解项目的状态、风险与下一步安全动作，不建立新接手基线 | audit → audit | 基础：`templates/PROJECT_STATUS.md`、`references/gate-protocol.md`。门禁位置判不出时加 `templates/门禁卡-*.md`；证据不全时加 `templates/接手项目第一天操作清单.md`；形态专项未勾时加 `templates/形态附录-控制点.md` |
| 接手与真源整理 | 为接手、半搭建或未知项目建立只读优先的安全延续基线 | takeover → audit、handoff | 基础：`templates/接手项目第一天操作清单.md`、`references/truth-resolution.md`、`内功心法/00-总纲.md`；需要阶段定位时加 `references/gate-protocol.md`；要写审计报告时加 `templates/项目复盘模板.md` |
| 立项引导 | 在选基础前澄清用户、首个可用闭环、MVP、非目标、数据对象、约束与验收 | intake → decision、design | 基础：`skills/01-brainstorming.md`、`skills/02-product-validation.md`、`templates/立项文档PRD模板.md`；形态与阻塞项加 `templates/形态附录-控制点.md`；真源冲突加 `references/truth-resolution.md` |
| 分解与计划 | 把已确认项目或复杂功能拆成功能项与大阶段，不发明需求 | decompose → design | 基础：`skills/03-project-breakdown.md`、`skills/04-writing-plans.md`、`templates/模块清单模板.md` |
| 形态与选型 | 给一个证据支撑的形态/框架/架构/技术栈组合，或判断外部 skill 是否引入 | decide → decision、design | 基础：`templates/形态附录-控制点.md`、`templates/外部技能选型清单.md`、`templates/门禁卡-立项门.md`（技术选型段） |
| 架构设计 | 定义或校验前端基础、接口契约、数据库规则、后端边界与最小可运行骨架 | foundation → design、implementation、verification | 基础：`skills/05-ui-design-system.md`、`skills/06-database-design.md`、`skills/07-api-design.md`、`skills/08-backend-architecture-acceptance.md`、`templates/门禁卡-架构门.md`、`templates/API接口清单模板.md` |
| 实现执行 | 从当前真源出发做新增、修改、修复、重构、配置、测试与继续推进 | implement → implementation、verification、direct_artifact | 基础：`references/execution-core.md`、`references/task-depth.md`；按 owner 加载对应 `skills/*.md`；D2/D3 加 `references/gate-protocol.md`、`references/evidence-ledger.md`、`templates/PROJECT_STATUS.md`（Owner Map） |
| 调试救援 | 用复现、证据、owner 诊断和最小已证修复处理重复失败或未知失败边界 | rescue → diagnosis、implementation | 基础：`skills/18-systematic-debugging.md`、`references/task-depth.md`、`skills/12-testing-strategy.md`、`references/evidence-ledger.md`；受保护 lane 加 `references/risk-and-guardrails.md` |
| 验证与完成 | 定测试级别、跑验证、在宣布完成前核对证据，阻止无证据完成 | verification → verification | 基础：`skills/12-testing-strategy.md`、`skills/16-verification-before-completion.md`、`references/evidence-ledger.md`；前端入口改动加 `skills/09-browser-verification.md` |
| 安全审查 | 对后端/前端/数据与权限做只读安全核查，不擅自放行 | audit → audit | 基础：`skills/10-backend-security-review.md`、`skills/11-frontend-security-review.md`、`templates/外部技能选型清单.md`（安全项）；需整改时另走实现执行 |
| 代码审查 | 在合并、提交或上线前从独立视角检查风险 | audit → audit | 基础：`skills/13-requesting-code-review.md`、`references/evidence-ledger.md` |
| 发布上线 | 部署、冒烟、监控、回滚、合规、统计与上线后迭代安排 | release → implementation、verification | 基础：`skills/14-deployment-and-ops.md`、`skills/15-seo-analytics-compliance.md`、`templates/上线检查清单.md`、`templates/门禁卡-上线门.md`、`templates/上线后30天迭代计划.md` |
| 真源整理 | 修复真源根、索引、活跃/过期边界、ownership 与压缩，不把文档当代码真源 | organize → audit、direct_artifact | 基础：`references/truth-resolution.md`、`templates/项目减负清理清单.md`、`INDEX.md` |
| Skill 复验与淘汰 | 模型换代或现场提示词更优时，用 golden task 对照决定 skill 去留，只替换方法层不动内核 | lifecycle → audit、direct_artifact | 基础：`references/skill-lifecycle.md`、`templates/Skill复验对照表.md`、`skills/README.md` |

## 条件 lens（按证据加载，不是独立入口）

| Lens | 何时加载 | 加载什么 |
|---|---|---|
| 形态 lens | 主形态非 Web 后台、多形态叠加、含端侧/设备/3D/数据资产时 | `templates/形态附录-控制点.md` 对应形态段 |
| 风险 lens | 触到不可逆动作或受保护 lane 时 | `references/risk-and-guardrails.md` |
| 证据 lens | 涉及验证、完成声明、发布结论或真源冲突时 | `references/evidence-ledger.md` |
| 外部技能 lens | 考虑引入外部 skill 时 | `templates/外部技能选型清单.md` |
| Owner lens | D2/D3、多模块或跨形态协作时 | `templates/PROJECT_STATUS.md` 的 Owner Map 段 |
| 判断 lens | 清单没覆盖、需要判断该不该做/什么算做完/边界在哪时 | `内功心法/00-总纲.md` 与对应 `P01`–`P10` |

## 加载纪律

- 一次只选一条主 route；条件 lens 必须由证据支撑，不能凭名词出现就加载
- 路由表是本文件唯一真源；`SKILL.md`、`README.md`、`manifest.json`、宿主 adapter 不得复制本表
- 路由或 lens 契约变更时，必须同时更新本文件、`manifest.json` 的 `routes` 摘要与校验脚本的期望集合
- route 名稳定不变；改名视为契约变更，需要走真源登记
