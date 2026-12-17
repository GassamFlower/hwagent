# Task Depth（任务分级唯一 owner）

> 按"需要多少新的语义判断与 owner 协调"定级，不按文件数、代码量、风险、紧急度或名词是否听上去技术。
> 风险、证据、效果、授权是独立维度，不叠加进深度；它们由 `risk-and-guardrails.md`、`evidence-ledger.md` 各自负责。

## 决策顺序

1. 从 `routes-index.md` 选一条主 route 与 operation
2. 写清请求结果与明确排除项；用户点名排除的目标，后续"全部改"不能自动解除
3. 读能定位语义 owner 的最小当前真源
4. 定级 D0 / D1 / D2 / D3
5. 只用证据激活 `risk-and-guardrails.md` 的 lane
6. 从 `evidence-ledger.md` 选测试/证据级别；非实现类用 route 证据
7. 按 lane 与授权定下一步动作
8. D2/D3 且含至少两个独立交付时，先探测宿主能力并主动给出并行决策与理由，不等用户点名

## D0–D3

| 深度 | 使用条件 | 最大默认治理 |
|---|---|---|
| D0 | 已固定契约的直接复述、确定性渲染或机械执行；无新语义判断。目标与变换都已固定的精确改动可为 D0 | 精确目标、直接操作、按比例读回或现有检查 |
| D1 | 单语义 owner、单一有界结果、契约已定、无新共享判断 | 相关 owner 与近邻消费方、结果/非目标、一条证据决策、定向验证 |
| D2 | 多个语义 owner 需对一个结果达成一致，或在现有基础上设计一条新的共享契约/流程 | 精简 Owner Map、验收/非目标、契约方向、受影响证据图、只在漂移会发生时写最小持久真源 |
| D3 | 基础或 ownership 拓扑变化、新的程序依赖顺序本身要设计、或新的架构/技术栈/库/认证/部署模型要决定 | 明确基础决策、持久真源、分阶段执行、集成验收与停止条件 |

选择能诚实交付结果的最低深度。

## 深度不变量

- 文件数不决定深度：确定性的批量改写可为 D1；两文件改动可为 D2
- 风险不抬高深度：一行生产权限改动仍是 D1，但要带严格风险、测试、授权与恢复控制
- D0 是单 owner 工作的严格机械子集。"把这个值从 A 改成 B"可为 D0；在已定 owner 内定位行为修复通常是 D1
- 最终集成或验收门本身不构成 `ordered_dependencies: true`，也不自动把稳定的多 owner 结果从 D2 抬到 D3
- 紧急度不改变深度
- D0/D1 不自动授权广泛审计；除非结果要求或证据支持的 owner 冲突
- D2 不自动要求并行模式或阶段文档
- D3 不授权实现、外部写入、Git 历史改写或发布

## Owner 拓扑（只在当前决策需要的字段）

```text
semantic_owners
owner_count
joint_contract_required
shared_writable_surface
mechanical_execution
new_foundation_judgment
contracts_stable
ordered_dependencies
integration_gate_defined
coordination_benefit_positive
```

- 数语义 owner，不数文件、目录、框架、角色或工具。组件与其同处测试通常同一 owner
- `contracts_stable` 描述语义/产品契约，不描述写入者是否安全隔离；写入者重叠单列在 `shared_writable_surface`
- `mechanical_execution` 仅当目标与变换都已固定、无新行为选择时为 true
- 每个需要"并行"判断的场景，必须先探测宿主能力；未探测不是 false，不得据此下"不可行"结论

## 升级条件（退出快速路径）

出现任一情况即升级：跨 owner 契约、受保护 lane、基础不匹配、多交付并行、需要长期真源、同一症状修复 3 次仍失败。
升级后按 `SKILL.md` 启动协议走计划前评审与独立审计闭环。
