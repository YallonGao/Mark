# Mark

[![validate](https://github.com/YallonGao/Mark/actions/workflows/validate.yml/badge.svg)](https://github.com/YallonGao/Mark/actions/workflows/validate.yml)

> 把值得记住的数字、年份与日期，连成一张有出处的知识地图。

**仓库**：<https://github.com/YallonGao/Mark>

**Mark** 是一个引用优先（citation-first）、中英双语的数字与时间知识库。它不追求穷举所有数字或历史事件，而是回答三个问题：

1. 这个数字、年份或日期为什么值得记住？
2. 证据在哪里，可信度如何？
3. 它和哪些人、事、时间或概念相连？

当前状态：**pre-alpha / 调研完成**。仓库已包含调研文档、数据规范、校验脚本和一组种子条目；网站与公开 API 尚未实现。

## 为什么做

现有的数字资料、历史日期资料和节假日资料都很成熟，但彼此割裂：

- OEIS 擅长整数序列，却不负责历史语境；
- On This Day、timeanddate 擅长“这一天发生了什么”，却不是开放数据；
- Nager.Date、holiday-cn 擅长节假日，但不回答“为什么这一天值得记住”；
- Wikidata 有结构化底座，却缺少面向普通读者的策展层。

Mark 的差异化不是“更多”，而是**更少但更可信**：用统一的数据模型，把有意思的数字与时间点组织成可引用、可检索、可关联的条目。

## 项目原则

- **来源先行**：没有可核验来源的条目不得标记为 `verified`。
- **策展而非穷举**：先做 100 条高质量条目，而不是复制一个数据库。
- **事实与表达分离**：保留事实与出处，用自己的语言撰写摘要；不搬运受版权保护的文案。
- **授权兼容**：只接入许可清晰的来源；对禁止抓取或禁止 AI 使用的站点只做外链。
- **时间要带语境**：区分公历、儒略历、中国农历/节气、历史纪年与日期精度。
- **中文优先，双语可读**：中文是主展示语言，英文用于开放协作与检索。

## 仓库结构

```text
.
├─ README.md
├─ CONTRIBUTING.md
├─ DATA_LICENSE.md
├─ docs/
│  ├─ research.md          # 竞品、数据源、授权与产品调研
│  └─ data-model.md        # 实体、声明、时间与引用模型
├─ data/
│  └─ seed.jsonl           # 可直接运行的种子条目
├─ schema/
│  └─ entry.schema.json    # JSON Schema 2020-12
└─ scripts/
   └─ validate.py          # 无第三方依赖的数据校验
```

## 快速开始

需要 Python 3.11+。

```bash
python scripts/validate.py
```

校验内容包括：ID 唯一性、必填字段、实体类型、时间格式、声明来源、关联引用和置信度。

## 数据长什么样

```json
{
  "id": "num:1729",
  "kind": "number",
  "canonical": "1729",
  "title": { "zh": "1729", "en": "1729" },
  "summary": {
    "zh": "最小的非平凡出租车数，也是 Ramanujan 故事的数字入口。",
    "en": "The smallest nontrivial taxicab number and a doorway into the Ramanujan story."
  },
  "facets": ["mathematics", "history"],
  "claims": [
    {
      "id": "num:1729:taxicab",
      "statement": {
        "zh": "1729 可以写成两组正立方数之和，是最小的非平凡出租车数。",
        "en": "1729 is the smallest nontrivial taxicab number: it is the sum of two positive cubes in two different ways."
      },
      "sources": [
        {
          "url": "https://en.wikipedia.org/wiki/1729_(number)",
          "publisher": "Wikipedia",
          "title": "1729 (number)",
          "license": "CC BY-SA 4.0",
          "accessed": "2026-11-26"
        }
      ],
      "confidence": "verified"
    }
  ],
  "tags": ["taxicab-number", "ramanujan"],
  "related": ["num:42"],
  "status": "verified",
  "updated": "2026-11-26"
}
```

完整规范见 [`docs/data-model.md`](docs/data-model.md) 与 [`schema/entry.schema.json`](schema/entry.schema.json)。

## 调研结论

完整的竞品、数据源和授权分析见 [`docs/research.md`](docs/research.md)。核心判断：

- 市场存在成熟但割裂的供给，缺少“数字—年份—日期”统一、引用优先的开源策展层。
- 最有价值的切入点是**跨域关联 + 来源透明 + 中文/双历语境**，不是全量数据。
- 首批数据应以 Wikimedia、Wikidata、OEIS、Nager.Date、holiday-cn 等许可清晰的来源为底座。
- On This Day、Mathigon、Numbermatics、Number Gossip 等站点适合做体验参考，不应抓取或批量复制。

## 路线图

- [x] 竞品与数据源调研
- [x] 数据模型与 JSON Schema
- [x] 种子条目与校验脚本
- [ ] 100 条策展条目（数字 30 / 年份 25 / 日期 25 / 事件 10 / 节日 10）
- [ ] 静态网站：今日卡片、实体页、搜索、来源面板
- [ ] 生成 JSON 与 SQLite 分发文件
- [ ] 每周链接检查与来源变更审计

## 贡献

欢迎补充来源清晰的条目、修正事实或改进数据模型。开始之前请阅读 [`CONTRIBUTING.md`](CONTRIBUTING.md)。

## 授权

- 代码与脚本：[MIT](LICENSE)
- 本项目原创数据与文档：[CC BY 4.0](DATA_LICENSE.md)
- 上游来源各自保留原有许可；条目内 `sources[].license` 必须如实记录。

> 本项目不隶属于 OEIS、Wikimedia、Nager.Date 或其他被引用项目。

---

**English summary.** Mark is a citation-first, bilingual knowledge base of notable numbers, years, dates and the events that connect them. It is a curated notability layer, not an exhaustive almanac. The repository currently contains research, a JSON data model, seed entries and a dependency-free validator.
