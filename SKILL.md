---
name: hwagent
description: "Use when the user wants AI to advance a software or digital project in Chinese — from idea and intake through architecture, implementation, verification, release and iteration. Decide what to do, what counts as done, and where the boundaries are; enforce the four gates, ten judgment principles, form-specific controls, Owner Map and fresh verification before any completion claim."
---

# hwagent · 单一顶层 Skill

## 核心契约

本 Skill 是项目推进的单一顶层 owner。它不替代业务项目真源，而是规定 AI 如何读取真源、按规模分级、按门禁推进、留下证据、把结论写回真源。

六条结果目标：

1. 先建立当前真源，再动手
2. 一个概念一处真源，冲突先解决
3. 成本随任务规模与风险按比例投入
4. 严格按授权范围与已确认计划执行
5. 完成声明前必须有新鲜验证与独立审查
6. 把多 owner 的长期结论写回真源，不留在对话里

默认用中文。对用户只说人话；内部 route、D0–D3、测试级别等工作标签只在高风险升级、冲突或用户要求审计轨迹时出现。

## 发现面（selector）

`description` 是发现依据，不是关键词表。判断顺序：

- 想不清做什么、新项目新模块 → 立项引导
- 已知项目状态/风险、问下一步 → 状态与过门
- 接手陌生/半烂尾项目 → 接手与真源整理
- 明确要求改/加/修/接/配/继续项目行为 → 实现执行
- 明确报错、测试失败、边界不明 → 调试救援；重复失败升级到架构诊断
- 选型、前端/后端/数据库骨架 → 形态与选型 / 架构设计
- 审计、安全、代码检查 → 安全审查 / 代码审查
- 验证、准备宣布完成 → 验证与完成
- 部署、发布、回滚 → 发布上线
- 模型升级、skill 过期、现场提示词更优 → Skill 复验与淘汰

精确映射见 `references/routes-index.md`（唯一 owner）。

## 快速路径（D0 / 有界 D1）

满足全部条件时走快速路径：

- 单 owner、目标与变换已固定、无新共享契约
- 不触碰受保护 lane，无外部/破坏/Git 推送效果
- 无真源冲突

做法：

1. 直接读目标文件、最近调用方、`git status`
2. 只改唯一语义 owner，最小实现，不做包装层、兼容 shim、`xxx2` 复制分叉
3. 按项目现有测试姿态验证；若改动 HTTP 路由/处理器/中间件/鉴权/CLI/页面入口，跑本地边界验证
4. 同一症状连续 3 次修复失败 → 停止补丁，升级到调试救援/架构诊断
5. 报告只给：验证结果、改动文件、新鲜验证输出、未验证清单

一旦出现跨 owner 契约、受保护 lane、基础不匹配、多交付并行或长期真源，退出快速路径，进入启动协议。

## 启动协议

1. 确认项目范围与授权边界；加载 `references/execution-core.md` 一次
2. 运行 `python scripts/validate_manifest.py` 检查资产索引完整，再查 `references/routes-index.md`，选一条主 route 加零个或多个证据支撑的条件 lens
3. 读最小当前真源：受影响 owner、近邻消费方、活跃真源、Git/运行时状态、阻塞项
4. 用 `references/task-depth.md` 定级 D0–D3；D2/D3 且含至少两个独立交付时，先给并行决策与理由，不等用户点名
5. 只按证据激活 `references/risk-and-guardrails.md` 的 lane；按 `references/evidence-ledger.md` 定证据级别；按 lane 定授权
6. D2/D3 或受保护 D1：先完成合并、证据与前提台账、必要探针、调研、UI/UX、三方校准与计划前评审，再呈现计划；计划锁定后按阶段写回；执行中真证据推翻前提时触发计划失效刹车；自测通过后跑独立只读交叉审计，再交用户验收
7. 只加载该 route/操作/深度/证据/效果/lane 需要的 owner 文档
8. 在范围内执行；收集新鲜验证；按真源写回触发点更新；把已验证与未验证分开

## 执行定律

- 先路由后行动，先 owner 后打补丁，跨 owner 实施前先锁定计划
- 真源冲突或外部可执行性问题 → `references/truth-resolution.md`
- 首次或重大变更基础 → 按立项门流程给唯一技术推荐
- 意图模糊 → 给基于证据的人话选项并推荐一个；只有改变范围/成本/风险/不可逆效果时才等确认
- 每次实现变更都要定测试级别；严格 TDD 用于受保护 lane、新共享契约或声明严格策略
- 每次代码/配置/数据/发布变更都做轻量安全影响检查
- Bug 修复要有复现、失败边界、一条证据支撑假设；3 次失败停手
- 没有新鲜验证就不宣称完成。禁止 TODO 桩、假数据、未接线入口、兼容 shim、`xxx2` 复制分叉
- 指令优先级：宿主系统层级 > 用户显式授权 > 项目规则 > 本 Skill 默认

## 与其他 owner 的关系

- 本文件是顶层发现与协议 owner，不复制路由表、门禁标准、skill 正文
- route → 资产映射：`references/routes-index.md`（唯一 owner）
- 门禁标准：`templates/门禁卡-*.md`（唯一 owner）
- skill 方法论正文：`skills/*.md`（唯一 owner）
- skill 元数据与复验淘汰：`references/skill-lifecycle.md`（唯一 owner）
- 判断依据：`内功心法/P01`–`P10`（唯一 owner）
- 机器索引：`manifest.json`（资产清单，非路由真源）

## 验证命令

- `python scripts/validate_manifest.py`
- `python scripts/validate_structure.py`

本宿主用 `python`，`python3` 不可用。脚本未通过则修复后再推进。
