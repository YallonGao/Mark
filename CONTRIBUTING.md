# 贡献指南

Mark 接受三类贡献：**新条目**、**来源与事实修正**、**模型与工具改进**。

## 开始之前

- 先搜索是否已有相同实体，避免重复 ID；
- 阅读 [`docs/data-model.md`](docs/data-model.md)；
- 运行 `python scripts/validate.py`，确认当前数据通过；
- 对争议事实先开 Issue，不要直接改结论。

## 新条目检查清单

- [ ] 实体符合 `number` / `year` / `date` / `event` / `period` / `observance` 之一；
- [ ] ID 唯一、稳定、全小写；
- [ ] 中文标题与摘要可独立阅读；
- [ ] 至少一条 claim，每条 claim 至少一个来源；
- [ ] 来源 URL 指向具体页面，不是搜索结果或首页；
- [ ] 来源的 `license` 与 `accessed` 如实填写；
- [ ] 时间条目的 `calendar` 与 `precision` 明确；
- [ ] 关联只连有解释的实体；
- [ ] 运行 `python scripts/validate.py` 通过。

## 来源规则

### 可以直接接入

- Wikidata（CC0）
- Wikimedia / Wikipedia（CC BY-SA 4.0，需署名）
- Nager.Date、holiday-cn、lunar-javascript（MIT）
- PeriodO（公共领域）
- OpenHistoricalMap（默认 CC0，注意个别要素例外）

### 可以引用，不要批量复制

- OEIS（CC BY-SA 4.0）
- MathWorld、NASA（按各自使用条款）
- 维基百科（CC BY-SA 4.0）

### 只外链，不抓取

- On This Day
- Mathigon
- Number Gossip
- What's Special About This Number?
- Numbermatics
- timeanddate

如果不确定某个来源是否允许复用，**不要入库**。在 PR 中说明即可。

## 写作规则

- 摘要 40–120 个汉字，先给结论，再给最小必要背景；
- 一条 claim 只表达一个事实；
- 不写“据说”“众所周知”这类无法核验的措辞；
- 不把相关关系写成因果关系；
- 不复制来源的整段文字；
- 数字、日期、专有名词保持可检索的原始写法。

## AI 辅助

可以使用 AI 辅助整理线索、翻译或检查结构，但：

- 提交者必须亲自核对来源；
- 不得把模型输出直接标为 `verified`；
- 不得用 AI 批量改写受版权保护的文本；
- 由 AI 生成的条目在 PR 描述中注明。

## 提交流程

1. Fork 仓库并创建分支：`entry/1729`、`fix/qingming-date`；
2. 修改 `data/seed.jsonl`；
3. 运行 `python scripts/validate.py`；
4. 提交 PR，说明来源、改动原因和不确定点；
5. 维护者检查事实、授权与措辞后合并。

## 事实争议

如果两个可靠来源冲突：

- 把 `confidence` 改为 `disputed`；
- 在 `notes` 中列出冲突；
- 不要选一个“看起来更对”的版本静默覆盖另一个；
- 必要时拆成两条 claim。

## 行为准则

讨论事实，不攻击人。对来源、措辞和方法提出具体意见；不接受骚扰、歧视或泄露他人隐私的内容。
