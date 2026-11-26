# 数据模型：实体、声明与来源

> 状态：v0.1 草案
> 对应 Schema：[`schema/entry.schema.json`](../schema/entry.schema.json)
> 种子数据：[`data/seed.jsonl`](../data/seed.jsonl)

## 1. 设计目标

Mark 的数据模型服务于一个很窄的目标：**让“有趣的数字/年份/日期”可被引用、可被检索、可被连接，并且不把不同历法和不同可信度混在一起。**

因此：

- 一条内容不是一段自由文本，而是一个实体加若干条 claim；
- 每条 claim 都有来源，来源保留 URL、发布者、许可与访问日期；
- 时间不是字符串，而是带历法、精度和区间的时间对象；
- 中文是主文本，英文是可选的第二语言；
- 数据文件可以逐条审阅、逐行 diff、直接生成 JSON/SQLite。

## 2. 三层结构

```text
Entry（实体）
  ├─ Claim（可核验声明）
  │    └─ Source（来源）
  └─ Relation（关联到其他 Entry）
```

### Entry

一个可被单独访问的页面或数据对象。它回答“这是什么”，并提供摘要、分类、时间和关联。

### Claim

一条可以被来源支持或反驳的陈述。摘要可以综合多条 claim，但 claim 是引用与审核的最小单位。

### Source

一个可访问的来源记录。它不是“参考文献字符串”，而是带 URL、发布者、标题、许可、访问日期的结构化对象。

## 3. 实体类型

| `kind` | 用途 | ID 示例 | 关键字段 |
|---|---|---|---|
| `number` | 整数、常数、特殊数 | `num:1729` | `canonical` |
| `year` | 有历史意义的年份 | `year:1969` | `temporal` |
| `date` | 每年重复的月日 | `date:07-20` | `temporal` |
| `event` | 有明确时间范围的事件 | `event:apollo-11-landing` | `temporal` |
| `period` | 有争议边界的时期 | `period:renaissance` | `temporal` |
| `observance` | 节日、节气、纪念日 | `observance:qingming` | `temporal` |

`kind` 是互斥的。一个对象可以同时具有数学、历史和文化面向，但只能有一个主类型。跨类型关系用 `related` 表达，不靠重复条目。

## 4. ID 规则

```text
<kind>:<slug>
```

- 全部小写；
- 只允许 `a-z`、`0-9`、`.`、`_`、`-`；
- 一旦发布，ID 不再改变；
- 标题可以改，ID 不能改；
- 同一实体的不同语言版本共用同一个 ID。

示例：

```text
num:42
num:1729
year:1066
date:02-29
event:apollo-11-landing
observance:qingming
```

### 为什么不用纯数字 ID

`42` 既可能是数字，也可能是年份、页码或编号。前缀让类型在 URL、搜索和关联中保持明确；slug 让事件与节日在数据中可读。

## 5. 本地化文本

```json
{
  "zh": "最小的非平凡出租车数。",
  "en": "The smallest nontrivial taxicab number."
}
```

规则：

- `zh` 必填；
- `en` 可选，但面向开源协作时建议补齐；
- 不把两种语言拼在同一个字符串里；
- 摘要写自己的话，不复制来源原文；
- 专有名词保留原文，例如 Ramanujan、Apollo 11。

## 6. 时间模型

时间是最容易出错的部分。`temporal` 不是普通的日期字符串，而是：

```json
{
  "calendar": "gregorian",
  "start": "1969-07-20",
  "precision": "day",
  "timezone": "UTC"
}
```

### 6.1 字段

| 字段 | 必填 | 说明 |
|---|---:|---|
| `calendar` | 是 | `gregorian`、`julian`、`chinese-lunisolar`、`hijri`、`mixed`、`other` |
| `start` | 是 | 年份、月日或完整日期 |
| `end` | 否 | 区间结束；点事件省略 |
| `precision` | 是 | `year`、`month-day`、`day`、`interval`、`unknown` |
| `timezone` | 否 | 仅在有明确时刻时使用，例如 `UTC` |

`start` / `end` 的允许格式：

```text
YYYY
MM-DD
YYYY-MM-DD
-YYYY
```

其中 `-YYYY` 表示公元前的年份，例如 `-0044`。不要把“约”“早期”“中叶”硬塞进字符串；这类信息放到 claim 的 `statement` 或 `notes`，并在未来版本增加 `approximation` 字段。

### 6.2 精度

| 精度 | 示例 | 含义 |
|---|---|---|
| `year` | `1969` | 只知道年份 |
| `month-day` | `07-20` | 每年重复的月日，不含年份 |
| `day` | `1969-07-20` | 具体一日 |
| `interval` | `04-04` 到 `04-06` | 日期范围，例如清明 |
| `unknown` | — | 不应发布为已验证条目 |

### 6.3 历法

- 1582 年以前的欧洲日期，默认要判断是否使用儒略历；
- 中国农历、节气使用 `chinese-lunisolar`，不要伪装成 `gregorian`；
- 同一事件若同时有公历与农历日期，保留两条 claim，不把两个日期塞进一个 `start`；
- 对只有“年份”的古代事件，不要为了排序补一个假的具体日期。

## 7. Claim 与 Source

### 7.1 Claim

```json
{
  "id": "num:1729:taxicab",
  "statement": {
    "zh": "1729 是最小的非平凡出租车数，可以写成两组正立方数之和。",
    "en": "1729 is the smallest nontrivial taxicab number: it is the sum of two positive cubes in two ways."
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
```

规则：

- claim ID 建议 `<entry-id>:<slug>`；
- 一个 claim 只表达一个可判断真假的陈述；
- 不要把“事实 + 解释 + 评价”混成一段；
- `verified` 表示来源足以支持该陈述，不表示真理；
- 历史争议、来源冲突或学界分歧使用 `disputed`，并在 `notes` 中说明。

### 7.2 置信度

| 值 | 使用场景 |
|---|---|
| `verified` | 有权威来源直接支持，或可由定义/计算复核 |
| `consensus` | 多来源一致，但没有单一权威表述 |
| `disputed` | 来源冲突、边界有争议，或存在不同统计口径 |

### 7.3 Source

| 字段 | 必填 | 说明 |
|---|---:|---|
| `url` | 是 | 必须是 `https://` |
| `publisher` | 是 | 机构或站点名，例如 OEIS Foundation |
| `title` | 否 | 页面标题 |
| `license` | 是 | 例如 `CC BY-SA 4.0`、`MIT`、`Citation only` |
| `accessed` | 是 | `YYYY-MM-DD` |

不要把来源主页当作具体条目来源。能链到具体序列、条目、公告或 API 响应，就不要只链首页。

## 8. 关联、标签与状态

### 8.1 `related`

`related` 只放稳定 ID，不放 URL：

```json
"related": ["year:1969", "date:07-20", "event:apollo-11-landing"]
```

规则：

- 关联必须能在目标条目中找到；
- 不建立“同一天出生”这类无解释的弱关联；
- 关联应该能被一句话说明，例如“同一事件的不同粒度”；
- 每条边都应有语义，宁可少连，不要制造噪音。

### 8.2 `tags`

标签用于检索，不用于表达分类体系。使用小写英文 kebab-case，例如：

```text
taxicab-number
ramanujan
leap-day
spaceflight
```

### 8.3 `status`

| 状态 | 含义 |
|---|---|
| `draft` | 有结构，但来源、措辞或关联未完成 |
| `verified` | 通过校验与人工复核，可发布 |

首版只发布 `verified`。`draft` 可以进入 PR，但不进入公开构建。

## 9. 校验与发布

### 9.1 当前校验

`scripts/validate.py` 检查：

- JSONL 可解析；
- ID 唯一且符合模式；
- `kind`、`facets`、`confidence` 在枚举内；
- 标题、摘要、claim、来源齐全；
- 来源 URL 为 HTTPS，访问日期格式正确；
- 时间格式与精度匹配；
- `related` 指向已存在条目；
- 至少一条 claim；
- 所有条目 `status` 与 `updated` 合法。

后续增加：

- JSON Schema 完整校验（引入 `jsonschema` 或保持零依赖手写）；
- 来源域名 allowlist；
- 链接可用性检查；
- 重复内容检测；
- 许可兼容性检查；
- 生成 `dist/entries.json` 与 `dist/entries.sqlite`。

### 9.2 版本

- 数据版本遵循 SemVer；
- 新增条目 = minor；
- 修正事实/来源 = patch；
- 破坏字段结构 = major；
- 每次发布生成 changelog，列出新增、修正、删除和来源变更。

### 9.3 文件布局

```text
data/
  seed.jsonl
  numbers.jsonl      # 后续按类型拆分
  years.jsonl
  dates.jsonl
  events.jsonl
  observances.jsonl
dist/
  entries.json
  entries.sqlite
```

在条目少于 500 条时，单一 `seed.jsonl` 足够；超过后再拆分，避免过早复杂化。

## 10. 设计取舍

### 为什么不是一张大宽表

数字、年份、日期和事件的字段差异很大。宽表会导致大量空列，也会让来源和 claim 被迫塞进 JSON 字符串。实体 + claim 的结构更适合异构知识。

### 为什么不直接复制 Wikitext

Wikitext 包含模板、引用格式和编辑历史，不适合作为产品数据源。解析后的结构化字段更稳定，也更容易做许可隔离。

### 为什么不给每条 claim 存全文快照

首版只存 URL、标题、访问日期和许可。全文快照会引入存储、版权与更新问题；等有明确需求再为关键来源增加摘录。

### 为什么中文必填

目标用户包含中文读者；如果中文摘要只是英文的机器翻译，条目会立刻失去可读性。英文可以后补，中文必须先写清楚。
