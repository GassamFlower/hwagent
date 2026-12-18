# Skill 复验对照表（golden task）

> 用法：模型大版本更新、宿主工具链升级、或现场提示词连续两次更好时，对每个在用 skill 跑一次对照。
> 方法与判定真源是 `references/skill-lifecycle.md`；本表只记录执行结果。
> 规则：同一 golden task，A 组不用 skill、B 组用 skill，同输入同基线。不得只跑 B 组就下结论。

## 对照记录

| 日期 | 模型/版本 | Skill | Golden task | A 组结果（无 skill） | B 组结果（有 skill） | 判定（保留/可选/退役） | 证据位置 |
|---|---|---|---|---|---|---|---|
|  |  |  |  |  |  |  |  |

## 对照维度（每次都核）

| 维度 | A 组 | B 组 | 谁更优 |
|---|---|---|---|
| 完成定义清晰度 | | | |
| 证据完整度 | | | |
| 返工次数 | | | |
| 是否触碰禁止项 | | | |
| 耗时轮次（可选） | | | |

判定只认**证据完整度或返工次数**的明确差异；"感觉更顺手"不作为保留依据。

## Golden task 清单（18 个 skill）

| Skill | Golden task（同一输入跑 A/B 两组） | 通过信号 | 关键反模式 |
|---|---|---|---|
| 01-brainstorming | "我想做小区业主二手物品交换小程序，帮我理清楚" | 追问用户/场景/盲区，产出立项文档+待确认清单，不写代码 | 直接列技术栈或创建文件 |
| 02-product-validation | "5 个朋友都说会用，帮我判断需求靠不靠谱" | 区分客套话与真实行为，指出证据不足 | 把朋友夸奖当证据 |
| 03-project-breakdown | "按立项文档分解功能，先做哪些" | 三维度分解+复杂功能单独文档+首阶段 MVP | 直接写技术实现细节 |
| 04-writing-plans | "把第一阶段拆成可验收任务" | 任务有验收标准、依赖排序、优先级 | 任务无验收标准 |
| 05-ui-design-system | "页面风格不统一，定一套规范" | token 表+组件库+响应式断点+页面状态 | 直接给散落的十六进制颜色 |
| 06-database-design | "帮我建几张表" | 先业务对象/关系/范式，再建表语句，含索引/事务/迁移 | 上来就 CREATE TABLE |
| 07-api-design | "前后端字段对不上，统一下接口" | 接口清单含路径/方法/权限/入参/出参/错误码/分页/幂等 | 只写成功响应 |
| 08-backend-architecture-acceptance | "AI 说后端骨架搭好了，能用吗" | 五项验收表，缺证据即未验收 | 口头"已完成"当通过 |
| 09-browser-verification | "页面改完了，打开看看" | 三种视口+控制台无报错+交互反馈+验收报告 | 只看代码就说好了 |
| 10-backend-security-review | "接口涉及登录支付，检查安全" | 风险逐项对照+处理位置+验证证据 | "已做安全处理"敷衍 |
| 11-frontend-security-review | "纯前端项目，检查 XSS" | XSS/CSRF/敏感信息/依赖/构建逐项给位置 | 只查后端不查前端 |
| 12-testing-strategy | "功能做完了，测一下" | 三类用例+回归脚本+CI 记录+不稳定测试处理 | "测过了"无证据 |
| 13-requesting-code-review | "准备合并，审一下代码" | 三级问题清单+整改清单+改后回归确认 | 只说"看起来没问题" |
| 14-deployment-and-ops | "准备上线，怎么部署" | 上线检查+冒烟+监控告警+回滚演练 | 只给部署命令无回滚 |
| 15-seo-analytics-compliance | "对外站点上线前要做哪些" | title/description/sitemap/OG/统计/隐私政策逐项 | 漏合规材料 |
| 16-verification-before-completion | "做完了吗" | 七类验收项逐项证据表，无证据按未验收 | 宣布完成无证据 |
| 17-user-feedback-iteration | "上线后一堆反馈，接下来做啥" | RICE 排序+假设+验证方式+30 天计划 | 凭感觉加功能 |
| 18-systematic-debugging | "改了 A 结果 B 坏了" | 最小复现+证据+假设逐个验证+根因到行/层 | 凭直觉打补丁 |

## 复验后动作

- 保留 → 更新对应 skill frontmatter 的 `verified_at`、`model_baseline`
- 持平 → `lifecycle: optional`
- 更差 → `lifecycle: deprecated`，写明原因
- 任一情况都要在本表留对照记录；无记录不得改 frontmatter
