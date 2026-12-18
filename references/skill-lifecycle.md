# Skill Lifecycle（skill 元数据与复验淘汰唯一 owner）

> 模型会更新，skill 是某时间点写的。本文件规定 skill 的元数据口径、何时复验、怎么判定去留。
> 判断层（P01–P10）、四门禁、真源纪律是内核，不随模型退役；只复验和替换**方法层**的 skill。

## 元数据字段（真源在各 `skills/*.md` frontmatter）

| 字段 | 取值 | 含义 |
|---|---|---|
| `verified_at` | 日期 或 `"未复验"` | 最后一次 golden task 对照通过的日期 |
| `model_baseline` | 模型/版本标识 或 `"未标注"` | 通过复验时所在的模型能力基线 |
| `lifecycle` | `active` / `optional` / `deprecated` | 默认加载 / 按需加载 / 退役 |

新 skill 入库时三个字段必填；未做过对照的一律 `verified_at: "未复验"`、`model_baseline: "未标注"`、`lifecycle: active`，禁止填猜测日期或版本。

## 何时触发复验

- 模型大版本更新（主版本或能力代际变化）
- 宿主工具链升级改变了 skill 依赖的行为
- 同一场景连续两次现场提示词效果明显好于 skill
- 季度盘点发现某 skill 连续两季零引用

## 复验方法（golden task 对照）

用 `templates/Skill复验对照表.md`。同一 golden task 跑两组：

- A 组：不加载该 skill，只用现场提示词
- B 组：加载该 skill，按其规则执行

两组用同一输入、同一基线版本、同一验收口径。对照维度：完成定义清晰度、证据完整度、返工次数、是否触碰禁止项、耗时轮次。

## 判定规则

- B 组在**证据完整度或返工次数**上明确更优 → 保留，更新 `verified_at` 与 `model_baseline` 为本次实测值
- 两组持平 → `lifecycle: optional`，从默认加载降为按需
- B 组更差 → `lifecycle: deprecated`，从默认加载移除，写明退役原因
- 不得因"它一直都在"而保留；也不得因一次现场好提示词就立刻退役，先走对照

## 假设层处理

skill 里关于"模型默认缺陷"的描述（如 P05 五种默认）是对某代模型的画像，不是永恒前提。复验时逐条问：这个假设在当前模型上还成立吗？不成立的条目改为"需验证的检查项"或删除，不硬套。

## 反哺与退役

- 现场提示词更好 → 按 `references/truth-resolution.md` 写进 `PROJECT_STATUS.md` 踩坑/规则变更记录，验证过两个完整项目再升级进 skill
- 退役的 skill 不删文件，改 `lifecycle: deprecated` 并在文件头写明退役原因，保留可追溯
- 每次判定结果写进对照表，作为 `verified_at` 的依据；无对照记录不得改 `verified_at`

## 与内核的关系

复验只动方法层，不动判断层、门禁标准、真源纪律。内核不过时，所以不需要"追新版本"；过时的只是步骤和模型假设，按本文件替换即可。
