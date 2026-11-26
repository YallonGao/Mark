# 数字、年份与日期知识库：竞品与数据源调研

> 调研日期：2026-11-26
> 调研对象：以“有趣的数字、年份、日期”为核心的知识产品、开放数据与 GitHub 项目
> 结论用途：决定 Mark 是否值得做、做什么、从哪里取数、如何合法发布

## 0. 结论先行

**值得做，但不能做成“另一个 OEIS”或“另一个历史上的今天”。**

现有供给已经非常强，但强在不同方向：

- 数字侧有 OEIS、Mathigon、Number Gossip、Numbermatics 等，偏数学解释；
- 日期侧有 On This Day、timeanddate、Wikimedia、MuffinLabs 等，偏历史事件；
- 日历侧有 Nager.Date、holiday-cn、chinese-calendar、lunar-javascript 等，偏可用性；
- 结构化底座有 Wikidata、PeriodO、OpenHistoricalMap，偏机器可读。

缺口不在“数据量”，而在**跨域连接、来源透明、中文语境和可复用格式**。因此 Mark 应定位为：

> 一个引用优先、双语、可机器读取的“数字与时间策展层”，用统一条目连接数字、年份、日期、事件与节日。

首批不做全量。以 100 条高质量条目验证需求，再逐步扩展。所有条目必须有来源；历史类事实优先两条独立来源；无法确认授权的内容只外链，不搬运。

## 1. 问题定义

### 1.1 用户真正会问什么

- “1729 为什么有名？”
- “7 月 20 日除了登月还发生过什么？”
- “1989 年为什么常被单独提起？”
- “清明为什么每年日期不一样？”
- “给我一个适合课堂导入的数字/日期故事，要能查到出处。”
- “有没有 JSON，可以把这些条目用在我的项目里？”

### 1.2 本项目的范围

Mark 的核心对象是：

| 类型 | 例子 | 说明 |
|---|---|---|
| `number` | 42、1729、6174、π | 整数、常数、特殊数列中的位置 |
| `year` | 1066、1969、1989 | 有历史意义的年份 |
| `date` | 02-29、07-20、11-09 | 每年重复的月日，不等同于某个具体年份 |
| `event` | Apollo 11 登月、柏林墙开放 | 有明确时间范围的历史事件 |
| `period` | 文艺复兴、冷战 | 有争议边界的时期 |
| `observance` | 清明、闰日 | 节日、节气、纪念日 |

每条内容不是一个“冷知识字符串”，而是：

- 一个稳定 ID；
- 一个可读摘要；
- 一条或多条可核验声明（claim）；
- 每条声明对应来源、许可、访问日期与置信度；
- 与其他实体的关系。

### 1.3 不在首期范围

- 复制 OEIS 全量序列；
- 抓取 On This Day、timeanddate 等保留版权站点的全文；
- 做完整的世界历史年表；
- 做万年历、黄历、算命或运势；
- 做实时新闻聚合；
- 用未标注来源的模型生成内容直接发布。

## 2. 调研方法

本次调研采用三种证据：

1. **GitHub 检索**：按 `numbersapi`、`number facts`、`on-this-day`、`chinese-calendar`、`holiday-cn`、`lunar-javascript` 等关键词检索仓库，并核对仓库 README、License、Star 数与最近更新时间。
2. **官网直接核验**：用浏览器打开 OEIS、Mathigon、Number Gossip、On This Day、timeanddate、Wikimedia API、Wikidata、PeriodO、OpenHistoricalMap、Nager.Date 等页面，记录页面可见内容与授权声明。核验日期均为 2026-11-26。
3. **接口抽样**：对 Wikimedia On This Day 与 MuffinLabs 的 11 月 26 日数据做结构化抽样，确认字段、条数与许可。

限制：

- 这是产品与数据源调研，不是系统性学术综述；
- 搜索结果会受地区、登录状态与排序影响；
- 部分站点对自动访问返回 403（如 Numbermatics、LOC），因此只把它们作为“存在与定位”的证据，不把未能直接阅读的内容写成确定事实；
- Star 数、接口状态、许可条款都可能变化，进入开发前应再次核验。

## 3. 竞品地图

### 3.1 直接面向读者的产品

| 产品 | 核心对象 | 形态与强项 | 数据/API | 授权观察 | 对 Mark 的意义 |
|---|---|---|---|---|---|
| **OEIS** | 整数序列 | 402,003 条序列；权威、可检索、可引用 | 网站、数据下载、第三方工具 | CC BY-SA 4.0 [R1][R2] | 数字事实的权威底座；不做替代品，做“语境层” |
| **Mathigon: Almanac of Interesting Numbers** | 数字、常数、分数 | 可缩放数字线，把数学、文化、历史事实放在同一界面 | 未见公开数据接口 | 未见明确开放数据许可 [R3] | 交互与叙事体验的直接标杆；只做外链 |
| **Number Gossip** | 整数类型与性质 | 按数字查询；解释定义、前十个例子、10000 以下计数 | 网页查询 | 未见明确开放许可 [R4] | 教学解释结构值得借鉴；不批量复制 |
| **What's Special About This Number?** | 0–9999 的单个事实 | 极简、可扫读，每个数字一句话 | 单页 HTML | 未见明确许可 [R5] | 证明“一句话数字钩子”有长期需求 |
| **Numbermatics** | 整数的因数、除数与属性 | 每个数字一个详情页，适合搜索意图 | 网页 | 未确认；本次直接访问被 403 [R6] | 搜索型产品的参照；不作为数据源 |
| **On This Day** | 历史事件、出生、死亡、婚礼等 | 编辑化“历史上的今天”，内容面广 | 未见公开 API | 明确保留权利；禁止自动访问与 AI/ML 使用 [R8][R9] | 需求验证与栏目设计参考；绝不抓取 |
| **timeanddate: On This Day** | 每日历史事件 | 与时间、日历、时区工具结合 | 站点有 API 入口，未核验条款 [R10] | 按保留版权处理 | 说明“日期工具 + 内容”可以形成高频入口 |
| **Wikimedia On This Day** | 精选事件、出生、死亡、节日 | 免费 JSON，按日返回，结构化程度高 | REST API [R11] | 文本 CC BY-SA 4.0 [R12] | 最适合做首期历史日期底座 |
| **Wikidata** | 实体、陈述、限定符、引用 | 机器可读知识图谱，适合实体解析与跨库连接 | SPARQL、API、dump | 结构化数据 CC0 [R14] | 做 ID、关系与多语言标签的底座 |

### 3.2 数据基础设施与 GitHub 项目

| 项目 | 覆盖 | 交付形式 | 许可 | 观察 |
|---|---|---|---|---|
| **MuffinLabs Today in History** | 事件、出生、死亡、节日 | JSON API | CC BY-SA 3.0 [R13] | 维基解析层；11 月 26 日抽样含 53 条事件、259 条出生、111 条死亡、40 条节日/纪念日 |
| **Nager.Date** | 200+ 国家/地区公共假日 | REST API、.NET、Docker | MIT [R17] | 约 1.4k stars；支持国家与一级行政区，不支持城市级；部分伊斯兰节日因看月而不收录 |
| **holiday-cn** | 中国法定节假日 | JSON、ICS | MIT [R19] | 约 2.3k stars；自动抓取国务院公告，仓库含 2007–2027 年数据 |
| **chinese-calendar** | 中国工作日/节假日判断 | Python 包 | MIT [R18] | 约 1.4k stars；README 声明支持 2004–2027 年 |
| **lunar-javascript** | 公历、农历、节气、干支、节日 | JavaScript 库 | MIT [R20] | 约 1.8k stars；适合做双历转换与节气显示 |
| **PeriodO** | 学术时期/时代定义 | JSON、Turtle、CSV | 公共领域 [R15] | 解决“文艺复兴从哪年开始”这类边界争议 |
| **OpenHistoricalMap** | 历史地理数据 | 地图、导出、API | 数据默认 CC0，个别要素另有许可 [R16] | 可做“地点—时间”图层，不是事件库 |
| **PrintNow/TodayInHistory** | 中文“历史上的今天” | JSON、MySQL | MIT [R21] | 约 97 stars；数据来自中文维基，采集于 2020 年，适合研究字段结构，不适合作为实时底座 |

### 3.3 一个关键的反例

**Numbers API** 常出现在“免费数字事实 API”清单里，但本次访问 `https://numbersapi.com/` 与 `https://numbersapi.com/42` 均返回 404；第三方目录仍把它描述为可用的 trivia/math/date/year API [R7]。

这说明两件事：

1. “有文档”不等于“服务仍可用”；
2. 依赖单一免费 API 是产品风险，不是架构捷径。

因此 Mark 不把 Numbers API 作为依赖；如果未来恢复，也只能作为补充来源，不能作为唯一事实源。

## 4. 对比矩阵

### 4.1 功能覆盖

| 能力 | OEIS | Mathigon | On This Day | Wikimedia | Wikidata | Nager.Date | Mark（目标） |
|---|---:|---:|---:|---:|---:|---:|---:|
| 数字事实 | 强 | 强 | 无 | 弱 | 中 | 无 | 中 |
| 年份/日期事件 | 无 | 弱 | 强 | 强 | 强 | 无 | 中 |
| 节假日/双历 | 无 | 无 | 弱 | 弱 | 中 | 强 | 中 |
| 结构化 API | 中 | 无 | 无 | 强 | 强 | 强 | 强 |
| 来源可追溯 | 强 | 弱 | 中 | 中 | 强 | 中 | 强 |
| 跨域关联 | 弱 | 弱 | 弱 | 弱 | 强 | 无 | 强 |
| 中文语境 | 弱 | 弱 | 弱 | 中 | 中 | 中 | 强 |
| 开放许可 | 强 | 未确认 | 否 | 强 | 强 | 强 | 强 |

### 4.2 竞争位置

```text
                  高结构 / 高可复用
                         ▲
                         │
              Wikidata   │   Mark（目标）
              OEIS       │
                         │
  低叙事 ◄───────────────┼───────────────► 高叙事
                         │
              Nager.Date │   On This Day
              holiday-cn │   Mathigon
                         │   Number Gossip
                         ▼
                  低结构 / 低可复用
```

这张图不是精确评分，只表达战略空位：**高叙事、高结构、可复用的交叉区域仍然空着。**

## 5. 关键发现

### 5.1 供给成熟，但被产品边界切碎

数字产品通常只回答“这个数在数学上有什么性质”；日期产品通常只回答“这一天发生了什么”；节假日产品只回答“哪天放假”。用户要在三者之间手动跳转，且每个站点的引用格式不同。

Mark 的机会不是把三者都做全，而是做**跨域的最小连接层**：

- 1729 → 数学 → Ramanujan → 1918 年的医院对话；
- 1969 → Apollo 11 → 07-20 → “人类首次登月”；
- 1989 → 11-09 → 柏林墙 → 冷战结束；
- 清明 → 节气 → 公历 4 月 4–6 日 → 中国家庭祭祀。

### 5.2 “有趣”是编辑判断，不是数据字段

OEIS 的“有趣”是数学重要性；On This Day 的“有趣”是编辑选择；Mathigon 的“有趣”是跨学科惊喜。三者没有统一标准。

因此 Mark 需要自己的选题 rubric，而不是简单按热度排序。建议每条候选至少满足三项：

1. 有一个可复述的“反常识点”；
2. 能指向一个稳定来源；
3. 能与另一个实体建立关系；
4. 不依赖当天新闻；
5. 适合用 80–150 字解释清楚。

### 5.3 授权是产品架构的一部分

本次调研中，授权差异直接决定了能做什么：

- **可接入**：Wikidata（CC0）、Wikimedia（CC BY-SA 4.0）、MuffinLabs（CC BY-SA 3.0）、Nager.Date（MIT）、holiday-cn（MIT）、lunar-javascript（MIT）、PeriodO（公共领域）、OpenHistoricalMap（默认 CC0）。
- **可引用但不宜批量复制**：OEIS（CC BY-SA 4.0，需署名与相同方式共享）。
- **只可外链**：On This Day 明确禁止自动访问和 AI/ML 使用；Mathigon、Number Gossip、Erich Friedman、Numbermatics 未见明确开放数据许可。
- **需人工核验**：LOC 的 Today in History 是权威编辑内容，但本次直接访问被 403；可作为人工查阅来源，不应先做自动采集。

这要求数据模型必须能记录 `sources[].license`，并在构建时区分“可再分发”和“仅引用”。

### 5.4 日期不是一种数据类型，而是多种时间观

同一个“日期”至少可能指：

- 公历的某一日；
- 儒略历的某一日；
- 中国农历的某月某日；
- 节气对应的太阳黄经时刻；
- 某个政权、王朝或文化的纪年；
- 只有年份、只有月份、或只有“约”的精度；
- 一个区间，而不是一个点。

清明就是典型例子：它是中国传统阴阳合历中的节气/节日，公历日期通常在 4 月 4–6 日之间，而不是固定的 4 月 5 日 [R22]。如果数据模型只有 `date` 字符串，这类内容一定会出错。

### 5.5 中文与双历是明显空位

英文世界的 On This Day 产品很少认真处理中国农历、节气和调休；中文“历史上的今天”项目又多为维基镜像或静态快照。与此同时，`holiday-cn`、`chinese-calendar`、`lunar-javascript` 的高关注度说明中文日期工具存在真实需求。

Mark 可以用“公历日期 + 农历/节气注记 + 来源”的方式，做出英文产品难以复制的本地化体验。

### 5.6 免费 API 的可用性被高估

Numbers API 的 404 是一个具体提醒：免费接口可能无声消失。任何依赖外部 API 的字段都应：

- 缓存快照；
- 记录抓取时间；
- 保留原始 URL；
- 有降级路径；
- 在 CI 中做定期可用性检查。

### 5.7 现有 GitHub 项目多为“展示层”或“工具层”

GitHub 上 `on-this-day` 相关仓库数量很多，但抽样看到的项目多为：

- 调用维基或第三方 API 的前端；
- 把维基页面解析成 JSON 的脚本；
- 单一语言的日历/节假日库；
- 个人练习项目。

这并不贬低它们，但说明“统一模型 + 来源治理 + 跨域策展”仍是空位。

## 6. 产品定位

### 6.1 一句话

**Mark 是一个引用优先的数字与时间策展库：每条冷知识都能追溯到来源，并能沿数字、年份、日期和事件之间的链接继续探索。**

### 6.2 目标用户

| 用户 | 需求 | Mark 提供的价值 |
|---|---|---|
| 好奇的普通读者 | 今天看点什么有意思的 | 每日卡片、短解释、继续探索 |
| 教师/学生 | 课堂钩子、可核查的案例 | 多来源、时间线、概念链接 |
| 写作者/研究者 | 快速找到可引用的素材 | 来源面板、访问日期、置信度 |
| 开发者 | 可直接使用的结构化内容 | JSON/JSONL、稳定 ID、Schema |
| 中文用户 | 公历与农历/节气的对应 | 双历注记、节日解释、来源 |

### 6.3 不做什么

- 不做“全网最全数字库”；
- 不做“每日新闻历史版”；
- 不做无出处的 AI 冷知识生成器；
- 不做需要登录、付费墙或抓取规避的内容；
- 不把“相关”误写成“因果”。

### 6.4 差异化

1. **Citation-first**：来源不是页脚装饰，而是数据模型的一等公民。
2. **Cross-domain**：一个条目可以同时属于数学、历史、日历和文化。
3. **Bilingual + dual-calendar**：中文主叙述，英文可读；支持农历/节气注记。
4. **Static-first**：先做可下载数据与静态站点，不先做复杂后端。
5. **Curated scarcity**：100 条好条目胜过 100 万条无上下文记录。

## 7. 数据源策略

### 7.1 分级

| 层级 | 定义 | 来源 | 使用方式 |
|---|---|---|---|
| **A. 可接入底座** | 许可清晰、结构稳定 | Wikidata、Wikimedia、Nager.Date、holiday-cn、lunar-javascript、PeriodO、OpenHistoricalMap | 可自动同步字段；保留署名与许可 |
| **B. 可引用权威** | 权威但需控制引用方式 | OEIS、MathWorld、NASA、Wikipedia | 事实与短引用；不批量搬运表达 |
| **C. 只做外链** | 许可不明或明确禁止 | On This Day、Mathigon、Number Gossip、Erich Friedman、Numbermatics、timeanddate | 只链接；不抓取、不复刻编排 |

### 7.2 来源选择原则

- 能拿到原始来源时，优先原始来源（NASA、国务院公告、CERN）。
- 能用 CC0 时优先 CC0（Wikidata、PeriodO、OHM），减少共享义务。
- 使用 CC BY-SA 内容时，单独标记该条目的许可，不把它混入 CC BY 4.0 的原创数据集。
- 对“历史事件日期”至少保留一条权威参考；对争议事件增加第二来源。
- 对数学事实优先 OEIS/MathWorld 或可复算的定义；对纯计算事实记录计算方法。
- 不把维基百科当作唯一来源，尤其是近代政治、战争与人物条目。

### 7.3 建议的首批来源组合

| 内容 | 主来源 | 辅来源 | 备注 |
|---|---|---|---|
| 整数/序列事实 | OEIS | MathWorld / Wikipedia | OEIS 需署名与相同方式共享 |
| 年份/日期事件 | Wikimedia On This Day | Wikipedia 条目 | 保留页面链接与访问日期 |
| 实体标签/关系 | Wikidata | Wikipedia | 用 QID 做跨语言锚点 |
| 公共假日 | Nager.Date | 官方公告 | 不覆盖城市级 |
| 中国节假日 | holiday-cn | 国务院公告 | 以公告文件为准 |
| 农历/节气 | lunar-javascript | 天文/百科资料 | 标注计算方法与历法 |
| 历史时期 | PeriodO | 学术参考 | 允许多种边界定义 |
| 历史地点 | OpenHistoricalMap | 历史地图/研究 | 作为可选图层 |

## 8. MVP 定义

### 8.1 范围

首版目标：**100 条已审核条目**。

| 类型 | 数量 | 例子 |
|---|---:|---|
| 数字 | 30 | 0、1、2、42、1729、6174、π、e |
| 年份 | 25 | 1066、1453、1666、1969、1989、2000 |
| 日期 | 25 | 02-29、04-01、07-20、11-09、12-31 |
| 事件 | 10 | Apollo 11、柏林墙开放、Web 诞生 |
| 节日/节气 | 10 | 清明、冬至、闰日、国际博物馆日 |

不要求每个数字都对应一个年份，也不要求每个日期都有事件。宁可少，不要用弱关联填充。

### 8.2 功能

1. **今日卡片**：按当前月日展示一条数字、一条日期、一条事件。
2. **实体页**：数字/年份/日期/事件详情，含摘要、声明、来源、相关条目。
3. **搜索**：按数字、年份、月日、关键词检索。
4. **来源面板**：显示发布者、标题、URL、许可、访问日期、置信度。
5. **数据下载**：`entries.json`、`entries.jsonl`，后续增加 SQLite。
6. **双语字段**：中文必填，英文可选但首版建议覆盖 80%。

### 8.3 验收指标

- 100% 条目至少 1 条来源；
- 历史类声明 80% 以上有 2 条独立来源；
- 0 条来自禁止抓取站点的正文；
- 100% 条目通过 Schema 与 ID 校验；
- 发布时 95% 以上外链可访问；
- 中文摘要可独立阅读，不依赖英文；
- 任一页面可在 3 次点击内到达来源。

### 8.4 非目标

- 用户账户、评论、投稿后台；
- 实时新闻；
- 全量节假日；
- 个性化推荐；
- 原生 App。

## 9. 技术方案

### 9.1 架构

```text
来源适配器（人工/半自动）
        │
        ▼
原始快照（URL、抓取时间、许可）
        │
        ▼
规范化 claim / entity
        │
        ▼
人工审核（来源、措辞、关联）
        │
        ▼
data/*.jsonl（唯一事实源）
        │
        ├── validate.py
        ├── dist/entries.json
        ├── dist/entries.sqlite
        └── 静态站点（Astro / 任意 SSG）
```

### 9.2 技术选择

- **数据格式**：JSONL 为 canonical，便于逐行 diff 与合并。
- **校验**：Python 标准库脚本，零依赖，CI 可直接运行。
- **站点**：Astro + Pagefind 或同等静态方案；不先引入数据库服务。
- **API**：首版用静态 JSON；需要查询参数时再加轻量边缘函数。
- **搜索**：构建时生成索引；中文分词可后置。
- **部署**：GitHub Pages / Cloudflare Pages 均可；先保证数据可下载。

### 9.3 CI

每次 PR 运行：

1. JSON Schema 校验；
2. ID 唯一性与关联完整性；
3. 日期/历法格式校验；
4. 来源 URL 基本格式与许可字段检查；
5. 每周定时检查外链状态（不与 PR 阻塞绑定）。

## 10. 路线图

| 阶段 | 时间 | 交付 |
|---|---|---|
| P0 调研 | 已完成 | 本文件、数据模型、种子数据 |
| P1 数据底座 | 1 周 | Schema 定稿、来源适配器、30 条条目 |
| P2 内容扩展 | 2 周 | 100 条条目、双语覆盖、来源复核 |
| P3 静态站点 | 2 周 | 今日页、实体页、搜索、来源面板 |
| P4 分发 | 1 周 | JSON/SQLite 下载、README、发布说明 |
| P5 运营 | 持续 | 每周链接检查、每月主题策展、贡献者流程 |

首个公开版本建议命名为 `v0.1.0`，明确标注“策展样本，不完整”。

## 11. 授权与合规

### 11.1 建议许可

| 资产 | 许可 | 理由 |
|---|---|---|
| 代码/脚本 | MIT | 最低摩擦，便于复用 |
| 原创数据/文档 | CC BY 4.0 | 允许广泛使用，同时要求署名 |
| 上游衍生文本 | 逐条标记，通常 CC BY-SA | 避免把共享义务隐藏起来 |
| 上游事实/链接 | 按来源条款 | 事实本身通常不受版权保护，但表达与编排可能受保护 |

### 11.2 操作规则

1. 不复制整段维基/ OEIS 文本；用自己的话写摘要。
2. 不抓取 On This Day；其条款明确禁止自动访问与 AI/ML 使用。
3. 不把 Mathigon、Number Gossip、Erich Friedman 的内容做成镜像。
4. 引用 OEIS 序列时保留 `https://oeis.org/Axxxxxx` 链接与署名。
5. 引用维基内容时保留条目链接、访问日期与 CC BY-SA 4.0 标记。
6. 对“事实/表达/编排”的区分做记录，遇到不确定的许可就不入库。
7. 接受 DMCA/删除请求，并保留更正记录。

### 11.3 需要避免的误区

- “事实不受版权保护”不等于“可以复制整页编排”。
- “CC BY-SA”不等于“可以不加署名”。
- “公开可访问”不等于“允许自动采集”。
- “API 免费”不等于“服务稳定”。
- “模型知道”不等于“有来源”。

## 12. 风险与对策

| 风险 | 影响 | 对策 |
|---|---|---|
| 来源许可不清 | 无法发布或被投诉 | 只入 A/B 级来源；逐条记录许可 |
| 链接失效/内容漂移 | 引用不可复核 | 保存快照、访问日期；每周检查 |
| 历史叙述争议 | 信任受损 | 多来源、标注争议、避免单一定论 |
| 日期/历法错误 | 核心数据错误 | 显式 `calendar` 与 `precision`；双历人工复核 |
| 范围膨胀 | 长期无法上线 | 100 条 MVP；非目标写死 |
| 与 OEIS 同质化 | 无差异化 | 不做全量序列；主攻跨域与语境 |
| 免费 API 停服 | 数据缺口 | 缓存、降级、可替换适配器 |
| AI 生成错误 | 事实污染 | 人工审核；来源缺失即拒绝 |
| 中文来源质量参差 | 本地化不可信 | 优先官方公告与学术来源；维基做辅源 |

## 13. 结论

### 13.1 Go

建议以 **100 条引用优先的跨域条目** 启动，先发布数据与静态站点，不先做平台。最早应验证的三件事：

1. 用户是否会为“有出处的冷知识”停留，而不是只看一句话；
2. 跨域关联是否真的带来更长的探索路径；
3. 中文/双历语境是否形成英文产品无法替代的价值。

### 13.2 No-Go

不建议做以下方向：

- 全量数字百科；
- 全量历史事件库；
- 靠抓取维基/商业站点填充的内容站；
- 没有来源的 AI 自动生成冷知识；
- 先做复杂后端和用户系统。

### 13.3 待决问题

1. 首发只做中文，还是中英双语同时上线？
2. 数据许可采用 CC BY 4.0，还是为了兼容维基/OEIS 直接采用 CC BY-SA 4.0？
3. “年份”条目是否允许强叙事（例如“1989 年”），还是只做中性事实？
4. 首发是否包含中国节假日/节气，还是留到 v0.2？
5. 站点域名与部署位置。

## 14. 参考资料

所有链接均在 2026-11-26 尝试核验；无法直接访问的已在表中注明，条款与页面内容可能变化。

| 编号 | 来源 | URL | 用途 |
|---|---|---|---|
| R1 | OEIS 首页 | https://oeis.org/ | 序列数量与站点定位 |
| R2 | OEIS End-User License Agreement | https://oeis.org/wiki/The_OEIS_End-User_License_Agreement | CC BY-SA 4.0 |
| R3 | Mathigon, Almanac of Interesting Numbers | https://mathigon.org/almanac/ | 数字交互体验 |
| R4 | Number Gossip | https://www.tanyakhovanova.com/Numbers/numbers.html | 数字类型与教学解释 |
| R5 | What's Special About This Number? | https://erich-friedman.github.io/numbers.html | 0–9999 单词条事实 |
| R6 | Numbermatics | https://numbermatics.com/ | 单数字属性页；直接访问被 403 |
| R7 | Numbers API（本次核验 404） | https://numbersapi.com/ | 免费 API 可用性反例 |
| R8 | On This Day | https://www.onthisday.com/ | 历史日期产品 |
| R9 | On This Day Terms of Use | https://www.onthisday.com/terms.php | 禁止自动访问与 AI/ML 使用 |
| R10 | timeanddate, On This Day | https://www.timeanddate.com/on-this-day/ | 日期工具型产品 |
| R11 | Wikimedia On This Day API（11 月 26 日样例） | https://api.wikimedia.org/feed/v1/wikipedia/en/onthisday/all/11/26 | 结构化历史日期数据 |
| R12 | Wikipedia, July 20 | https://en.wikipedia.org/wiki/July_20 | 文本许可与日期条目样例 |
| R13 | MuffinLabs Today in History | https://history.muffinlabs.com/ | JSON API 与 CC BY-SA 3.0 |
| R14 | Wikidata, Q42 | https://www.wikidata.org/wiki/Q42 | 结构化声明、引用与 CC0 |
| R15 | PeriodO | https://perio.do/ | 学术时期 gazetteer |
| R16 | OpenHistoricalMap Copyright | https://www.openhistoricalmap.org/copyright | 数据许可与例外 |
| R17 | Nager.Date | https://github.com/nager/Nager.Date | 200+ 国家节假日、MIT |
| R18 | chinese-calendar | https://github.com/liriansu-opus/chinese-calendar | 中国工作日/节假日、MIT |
| R19 | holiday-cn | https://github.com/NateScarlet/holiday-cn | 中国法定节假日 JSON、MIT |
| R20 | lunar-javascript | https://github.com/6tail/lunar-javascript | 农历/节气/节日、MIT |
| R21 | PrintNow/TodayInHistory | https://github.com/PrintNow/TodayInHistory | 中文维基镜像与字段样例 |
| R22 | Wikipedia, Qingming | https://en.wikipedia.org/wiki/Qingming | 清明日期范围与双历背景 |
| R23 | NASA, Apollo 11 | https://www.nasa.gov/mission/apollo-11/ | 任务、乘员与发射日期 |
| R24 | Wolfram MathWorld, Kaprekar's Constant | https://mathworld.wolfram.com/KaprekarsConstant.html | 6174 的定义与 7 步上界 |
| R25 | Wikipedia, 1729 (number) | https://en.wikipedia.org/wiki/1729_(number) | 出租车数与 Ramanujan 故事 |
| R26 | Library of Congress, Today in History | https://www.loc.gov/research-centers/main/researcher-resources/today-in-history/?c=100 | 权威编辑来源；本次访问被 403 |
