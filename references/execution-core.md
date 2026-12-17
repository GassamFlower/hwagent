# Execution Core（实现执行核心唯一 owner）

> 实现类任务的通用执行骨架。具体环节的方法论在 `skills/*.md`，本文件规定顺序、约束与闭环。
> route 为"实现执行"、operation 为 implement 时加载本文件一次。

## 执行顺序

1. **确认当前真源**：受影响 owner、近邻消费方、活跃规则、Git/运行时状态、阻塞项；冲突走 `references/truth-resolution.md`
2. **固定任务约定**（P06）：输入、来源范围、输出位置、必须满足项、禁止项、尝试与工具调用上限
3. **定级与映射**：用 `references/task-depth.md` 定 D0–D3；D2/D3 写 Owner Map 到 `templates/PROJECT_STATUS.md`
4. **计划锁定**：D2/D3 或受保护 D1 先做计划前评审，确认后再实施
5. **单点实现**：只改唯一语义 owner，最小实现；不造包装层、兼容 shim、`xxx2` 复制分叉
6. **测试门**：按 `references/evidence-ledger.md` 定级别；受保护 lane/新共享契约用严格 TDD
7. **新鲜验证**：重跑受影响检查，采集当前这次改动的证据
8. **独立审查**：D2/D3 或受保护 D1 走 `skills/13-requesting-code-review.md` 与独立只读交叉审计
9. **写回真源**：规则变更、踩坑、真源改动按 `references/truth-resolution.md` 写回
10. **收尾报告**：结果、改动文件、新鲜验证输出、未验证清单

## 约束

- 文档定规则，代码照文档写；规则要改先改文档，改完核文档
- 同一症状修复 3 次失败 → 停止补丁，回到 owner/架构诊断
- 禁止 mock、假数据、绕过验证的 workaround
- 禁止用程序化方式改代码；禁止手写 parser 解析成熟文件格式
- 每次代码/配置/数据/发布变更做轻量安全影响检查
- 没有新鲜验证不宣称完成
- 排除项保留：用户点名不做的事，后续宽泛措辞不自动解除

## 技能映射（方法论真源在 skills/）

| 环节 | 用哪个 skill |
|---|---|
| 产品讨论 / 需求验证 | `skills/01-brainstorming.md`、`skills/02-product-validation.md` |
| 功能分解 / 计划 | `skills/03-project-breakdown.md`、`skills/04-writing-plans.md` |
| 前端 / 数据库 / 接口 / 后端骨架 | `skills/05`–`skills/08` |
| 浏览器 / 安全 / 测试 / 代码审查 | `skills/09`–`skills/13` |
| 部署 / 合规 / 完成验证 / 迭代 | `skills/14`–`skills/17` |
| 调试（全程随时） | `skills/18-systematic-debugging.md` |

## 并行判断

D2/D3 且含至少两个独立交付时，先探测宿主能力，再主动给出并行决策与理由。
未探测不是"不可行"；不把独立实现范围直接交给子 agent 当作替代。
