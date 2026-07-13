# 读懂 Python：从 PEP 看语言设计

作者：加菲假肥 / create0818@163.com

项目主页：https://github.com/RichardCao/pep-python-book

版本：电子书预发布版

生成日期：2026-07-13

本书面向已经写过 Python、也愿意顺着语言设计往里多看几步的读者。它从 PEP 出发，读语言特性的来路、取舍、版本边界和工程后果。

# 前言

很多人学 Python，会从语法、标准库、框架和项目经验开始。这样学当然有效。写过一段时间后，另一些问题会慢慢冒出来。

为什么 `with` 要设计成上下文管理协议？为什么生成器后来能通向协程？为什么类型提示进入了动态语言，却没有变成运行时检查？为什么打包工具会围着 `pyproject.toml`、wheel、metadata 这些东西转？为什么一个看起来顺手的语法会被拒绝？

这些问题很难只靠教程回答。教程会告诉我们怎么写，PEP 会留下更早的一层记录：问题怎么被提出，方案怎么被讨论，哪些地方让步了，哪些地方被推迟，哪些方案没能进入语言。

本书的读者最好已经有一些 Python 基础。你不必熟悉 CPython 内部，也不必读过很多规范。只要你写过函数、类、装饰器、包管理，见过类型标注和异步代码，就能顺着这些章节往下读。

这本书不按 PEP 编号完整扫一遍。那样更像索引，读起来会很累。这里选出 50 个单元，按学习路径重新排布：先学怎么读 PEP，再看控制流、导入、运行时、类型系统、打包、治理和失败方案。每一章关心一个问题：这个 PEP 改变了 Python 的哪一块经验？

读的时候可以慢一点。遇到代码，先运行或至少在脑子里走一遍。遇到版本边界，留意它说的是历史 PEP、现行文档，还是今天工具链里的实际规则。遇到 Rejected、Withdrawn、Superseded，也别急着跳过。失败方案常常比成功方案更能暴露语言的压力点。

我希望这本书提供的是一种读 Python 的角度。PEP 不适合当资料卡背下来。顺着它读，我们能看见语言设计里的约束：旧代码、教学成本、工具兼容、实现复杂度、生态迁移，还有开发者每天写代码时能不能少踩一点坑。

如果某一章让你重新理解了一个已经用过很久的特性，这本书就起作用了。

# 目录

## 第一部分：读 PEP 之前

这一部分先处理读法。PEP 不是普通教程，它同时包含历史、流程、规范、争议和被放弃的方案。读者先知道 PEP 怎么工作，再去看 Pythonic、代码风格、文档字符串和兼容性，后面读语法、类型和打包时会少很多误会。

- 第 1 章 读 PEP 的方法：`pep-book/final/book/chapters/01-how-to-read-a-pep.md`
- 第 2 章 PEP 1：PEP 怎么工作：`pep-book/final/book/chapters/02-pep-1-purpose-and-guidelines.md`
- 第 3 章 PEP 20：Pythonic 是怎样被说出来的：`pep-book/final/book/chapters/03-pep-20-pythonic.md`
- 第 4 章 PEP 8：代码风格为什么是协作接口：`pep-book/final/book/chapters/04-pep-8-style-guide.md`
- 第 5 章 PEP 257：文档字符串的长期习惯：`pep-book/final/book/chapters/05-pep-257-docstring.md`
- 第 6 章 PEP 387：兼容性如何约束语言演进：`pep-book/final/book/chapters/06-pep-387-backwards-compatibility.md`

## 第二部分：控制流与语言表达

这一部分从生成器开始。Python 很多语言特性都在解决一个朴素问题：代码如何表达运行过程。生成器、上下文管理器、装饰器、字符串插值、赋值表达式、位置参数、模式匹配和异常组，看起来分散，背后都在调整“意图”和“控制流”的距离。

- 第 7 章 PEP 255：生成器让状态留在函数里：`pep-book/final/book/chapters/07-pep-255-simple-generators.md`
- 第 8 章 PEP 342：生成器开始接收值和异常：`pep-book/final/book/chapters/08-pep-342-enhanced-generators.md`
- 第 9 章 PEP 343：with 语句和清理协议：`pep-book/final/book/chapters/09-pep-343-with-statement.md`
- 第 10 章 PEP 380：yield from 怎样拆生成器：`pep-book/final/book/chapters/10-pep-380-yield-from.md`
- 第 11 章 PEP 318：装饰器把包装放回声明处：`pep-book/final/book/chapters/11-pep-318-decorators.md`
- 第 12 章 PEP 498：f-string 为什么会赢：`pep-book/final/book/chapters/12-pep-498-f-strings.md`
- 第 13 章 PEP 572：海象表达式的争议和边界：`pep-book/final/book/chapters/13-pep-572-assignment-expressions.md`
- 第 14 章 PEP 570：位置专用参数怎样保护 API：`pep-book/final/book/chapters/14-pep-570-positional-only.md`
- 第 15 章 PEP 634/635/636：结构化模式匹配：`pep-book/final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md`
- 第 16 章 PEP 654：异常组和并发失败：`pep-book/final/book/chapters/16-pep-654-exception-groups.md`

## 第三部分：模块、导入与运行时

这一部分转向 Python 程序运行起来之后的样子。模块如何被找到、被创建、被执行；字符串如何在内部表示；async 代码如何保存上下文；GIL 的变化会怎样影响并发直觉。这些主题不总是出现在业务代码里，却会决定工具、框架和库的边界。

- 第 17 章 PEP 302：import hook 的旧入口：`pep-book/final/book/chapters/17-pep-302-import-hooks.md`
- 第 18 章 PEP 328：绝对导入与相对导入：`pep-book/final/book/chapters/18-pep-328-absolute-relative-imports.md`
- 第 19 章 PEP 420：namespace package 怎样拆开包：`pep-book/final/book/chapters/19-pep-420-namespace-packages.md`
- 第 20 章 PEP 451：ModuleSpec 让导入过程有了对象：`pep-book/final/book/chapters/20-pep-451-modulespec.md`
- 第 21 章 PEP 393：灵活字符串表示：`pep-book/final/book/chapters/21-pep-393-flexible-string-representation.md`
- 第 22 章 PEP 492：async 和 await 成为语法：`pep-book/final/book/chapters/22-pep-492-async-await.md`
- 第 23 章 PEP 525/530：异步生成器与异步推导式：`pep-book/final/book/chapters/23-pep-525-530-async-generators-comprehensions.md`
- 第 24 章 PEP 567：contextvars 和 async 上下文：`pep-book/final/book/chapters/24-pep-567-contextvars.md`
- 第 25 章 PEP 703：可选 GIL 与 free-threaded Python：`pep-book/final/book/chapters/25-pep-703-optional-gil.md`

## 第四部分：类型系统的扩张

Python 的类型系统不是一次设计完成的。它从类型提示开始，逐步加入变量注解、Protocol、内建泛型、TypedDict、Union 语法、ParamSpec、可变长泛型、Self 和新的类型参数语法。读这一部分时，要同时看语言、类型检查器和规范迁移。

- 第 26 章 PEP 484：类型提示：`pep-book/final/book/chapters/26-pep-484-type-hints.md`
- 第 27 章 PEP 526：变量注解：`pep-book/final/book/chapters/27-pep-526-variable-annotations.md`
- 第 28 章 PEP 544：Protocol 和结构化子类型：`pep-book/final/book/chapters/28-pep-544-protocols.md`
- 第 29 章 PEP 585：内建集合也能写泛型：`pep-book/final/book/chapters/29-pep-585-builtin-generics.md`
- 第 30 章 PEP 589：TypedDict：`pep-book/final/book/chapters/30-pep-589-typeddict.md`
- 第 31 章 PEP 604：Union 类型的 `|` 写法：`pep-book/final/book/chapters/31-pep-604-union-types.md`
- 第 32 章 PEP 612：ParamSpec 和装饰器类型：`pep-book/final/book/chapters/32-pep-612-paramspec.md`
- 第 33 章 PEP 646：可变长泛型：`pep-book/final/book/chapters/33-pep-646-variadic-generics.md`
- 第 34 章 PEP 673：Self 类型：`pep-book/final/book/chapters/34-pep-673-self-type.md`
- 第 35 章 PEP 695：类型参数语法：`pep-book/final/book/chapters/35-pep-695-type-parameter-syntax.md`

## 第五部分：打包、构建与项目元数据

打包主题容易让人烦躁，因为它不像语法那样马上可见。可是一个 Python 项目怎样声明环境、怎样构建 wheel、怎样写依赖、怎样暴露元数据、怎样做 editable install，都会影响库作者和使用者的日常体验。这一部分把这些规则放到同一张图里看。

- 第 36 章 PEP 405：venv 和项目环境：`pep-book/final/book/chapters/36-pep-405-venv.md`
- 第 37 章 PEP 427：wheel 格式：`pep-book/final/book/chapters/37-pep-427-wheel.md`
- 第 38 章 PEP 440/508：版本号与依赖说明：`pep-book/final/book/chapters/38-pep-440-508-version-dependency-specifiers.md`
- 第 39 章 PEP 517/518：构建后端和 pyproject.toml：`pep-book/final/book/chapters/39-pep-517-518-build-backend-pyproject.md`
- 第 40 章 PEP 621：项目元数据：`pep-book/final/book/chapters/40-pep-621-project-metadata.md`
- 第 41 章 PEP 660：editable install 的现代接口：`pep-book/final/book/chapters/41-pep-660-editable-install.md`
- 第 42 章 PEP 668：externally managed environment：`pep-book/final/book/chapters/42-pep-668-externally-managed-environment.md`
- 第 43 章 PEP 723：脚本内联元数据：`pep-book/final/book/chapters/43-pep-723-inline-script-metadata.md`
- 第 44 章 PEP 735/751：依赖组与 lock file：`pep-book/final/book/chapters/44-pep-735-751-dependency-groups-lock-file.md`

## 第六部分：发布节奏、治理与生态边界

语言特性不会自己进入 Python。谁能做决定，版本怎样发布，兼容期如何安排，规范从 PEP 迁到哪里，这些机制会影响每个库、工具和项目。读完这一部分，再回头看前面的语法和打包章节，会更容易理解那些看似保守的决定。

- 第 45 章 PEP 13：Python 治理机制：`pep-book/final/book/chapters/45-pep-13-python-governance.md`
- 第 46 章 PEP 602：年度发布周期：`pep-book/final/book/chapters/46-pep-602-annual-release-cycle.md`

## 第七部分：失败的 PEP 也值得读

Accepted PEP 告诉我们 Python 选择了什么。Rejected、Withdrawn、Superseded PEP 会留下另一种材料：哪些想法被否掉，哪些方案后来换了形式，哪些问题在当时找不到合适的代价结构。本部分不追求补全失败列表，只练一种读法。

- 第 47 章 Rejected PEP 怎么读：`pep-book/final/book/chapters/47-rejected-peps-how-to-read.md`
- 第 48 章 Superseded PEP 怎么读：`pep-book/final/book/chapters/48-superseded-peps-how-to-read.md`
- 第 49 章 Withdrawn PEP 怎么读：`pep-book/final/book/chapters/49-withdrawn-peps-how-to-read.md`
- 第 50 章 第一批失败语法方案复盘：`pep-book/final/book/chapters/50-first-rejected-syntax-peps-review.md`

# 第一部分：读 PEP 之前

这一部分先处理读法。PEP 不是普通教程，它同时包含历史、流程、规范、争议和被放弃的方案。读者先知道 PEP 怎么工作，再去看 Pythonic、代码风格、文档字符串和兼容性，后面读语法、类型和打包时会少很多误会。

## 第 1 章 读 PEP 的方法

### 1. 本节位置

本书不把 PEP 当语法教程读。

语法教程负责回答“这段代码怎么写”。PEP 更适合回答另一组问题：这个特性为什么要进 Python？旧方案卡在哪里？哪些设计被否掉？留下来的规则牺牲了什么？

读者已经有 Python 基础时，PEP 的价值会变得明显。它不再是“官方补充材料”，而是一批带时间戳的设计记录。

本节先给出一套读法。后面的语言特性、类型系统、打包规范和治理流程，都沿用这套读法。

### 2. PEP 和官方文档的分工

PEP、官方文档、生态规范不是同一类材料。

| 材料 | 适合解决的问题 | 例子 |
| --- | --- | --- |
| PEP | 为什么这样设计，讨论过哪些替代方案 | PEP 343 解释 `with` 的设计 |
| Python Language Reference | 今天语言行为如何定义 | 表达式、语句、数据模型 |
| Library Reference | 标准库 API 今天怎么用 | `contextlib`、`asyncio`、`typing` |
| PyPA Specifications | 打包工具之间如何互操作 | wheel、metadata、dependency specifier |

Standards Track PEP 到达 Final 后，常常变成历史记录。今天的精确行为要回到对应官方文档确认。typing、packaging 这类主题尤其如此，当前规则可能已经迁到 Typing specification、PyPA Specifications 或 Python 文档里。

这个分工很容易被忽略。把 PEP 当最新手册，会误读；只读最新手册，又会丢掉设计原因。

### 3. 先读元数据

PEP 页面顶部的信息要先看。

| 字段 | 读法 |
| --- | --- |
| Status | 判断它是草案、现行流程、历史记录，还是失败方案 |
| Type | 判断它是规范、信息文档，还是流程文档 |
| Python-Version | 判断它和哪个 Python 版本相关 |
| Created | 放回时间线里看 |
| Requires | 找前置 PEP |
| Superseded-By | 追后继方案 |
| Resolution | 看决议或讨论入口 |

状态尤其重要。

Draft 不能当落地规则。Accepted 表示设计已被接受，但还要确认实现和目标版本。Provisional 表示已经被接纳进实现，但还在收集真实使用反馈，未来仍可能调整。Deferred 表示暂时搁置，要看搁置原因和后续是否恢复。Final 多半已经落地，但要查官方文档确认今天行为。Active 常见于仍生效的流程文档或信息文档。Rejected、Withdrawn、Superseded 都有阅读价值，只是读法不同。

### 4. 三种 PEP

PEP 1 将 PEP 分为三类。

| 类型 | 主要内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | 规格、兼容性、参考实现 |
| Informational | 背景、经验、指导 | 判断框架、适用范围 |
| Process | 流程、治理、决策规则 | 角色、权限、状态变化 |

读 Standards Track PEP 时，要盯住 Specification 和 Backwards Compatibility。

读 Informational PEP 时，重点是它如何影响判断。例如 PEP 20 不规定语法，却塑造了 Python 社区对可读性和明确性的偏好。

读 Process PEP 时，要看流程怎么限制设计。PEP 1、PEP 387、PEP 13 这类文档，决定了哪些变化能进入讨论、如何处理兼容性、谁有裁决权。

### 5. 一篇 PEP 的阅读顺序

一篇 PEP 不必顺序读完。推荐顺序如下。

#### 5.1 Abstract

先确定它处理什么问题。

读完 Abstract 后，用一句话写下问题。如果写不出，先查相关 PEP 或官方文档，不要急着钻进规则段落。

#### 5.2 Motivation

看旧方案哪里不够。

Motivation 是设计成立的入口。一个特性进入 Python，不能只靠“写起来方便”。它要说明痛点是否足够常见，旧写法是否真的造成成本，新设计是否值得语言层面付出复杂度。

#### 5.3 Specification

读落地规则。

这里要慢。语法、语义、异常、边界、版本差异，通常在这部分出现。示例代码只覆盖常见路径，Specification 才负责给工具、解释器和库作者提供精确规则。

#### 5.4 Rationale

看设计取舍。

这部分常能看到妥协：可读性和简洁性之间的冲突，旧代码和新语法之间的冲突，用户便利和实现复杂度之间的冲突。

#### 5.5 Backwards Compatibility

看旧代码怎么活。

Python 的演进被大量生产代码牵制。读这一部分能理解为什么有些设计看着绕，为什么某些清理一直推不动。

#### 5.6 Rejected Ideas

看被否掉的方案。

这里很适合技术好奇心强的读者。失败方案会暴露边界：解析器不接受什么，用户心智不接受什么，生态迁移不接受什么。

### 6. 阅读卡片

建议给每篇 PEP 留一张短卡。

```text
PEP:
Status:
Type:
Python-Version:

问题：
旧方案卡点：
落地规则：
被拒方案：
工程影响：
相关 PEP：
```

这张卡片不替代原文，只做索引。后续写文章或查资料时，可以从卡片回到官方 PEP。

示例：

```text
PEP: 343
问题：try/finally 能做资源管理，但样板多，协议不统一。
落地规则：with 语句，上下文管理器协议。
工程影响：文件、锁、事务、临时目录都能暴露成统一资源协议。
相关 PEP：342、377。
```

### 7. 用 API 管理 PEP 索引

PEP 官方提供 JSON API。系统学习时，建议先把索引拉到本地。

```python
import json
from collections import Counter
from urllib.request import urlopen

peps = json.load(urlopen("https://peps.python.org/api/peps.json"))

print("total", len(peps))
print(Counter(pep["status"] for pep in peps.values()))
print(Counter(pep["type"] for pep in peps.values()))
```

有了索引，就能按状态、类型、主题和版本安排阅读。PEP 数量会继续变化，所以这里的统计更适合做临时阅读地图，而不是当成固定事实写进笔记。

### 8. 初始阅读路线

本书从以下几篇开始：

| PEP | 作用 |
| --- | --- |
| PEP 1 | 理解 PEP 机制 |
| PEP 20 | 理解 Python 的设计偏好 |
| PEP 8 | 理解风格规范和协作成本 |
| PEP 257 | 理解 docstring 规范 |
| PEP 387 | 理解兼容性政策 |

这组材料先建立读法，再进入具体语言特性。

如果先读复杂语法 PEP，很容易只盯示例。先读流程和审美文档，后面会更容易看见设计约束。

### 9. 小结

PEP 是 Python 的设计记录。读它时，要先看状态和类型，再看动机、规格、理由、兼容性和被拒方案。

本书后续不会把每篇 PEP 翻译一遍，而是围绕问题、取舍和工程后果来读。读者最好保留一点怀疑：每个进入 Python 的设计都解决了问题，也留下了代价。

### 练习

1. 打开 PEP 343，只读页面顶部元数据、Motivation 和 Rejected Ideas，写一张阅读卡。
2. 找一篇 Rejected PEP，记录它被拒的理由。不要评价对错，只写它暴露了哪类设计风险。
3. 用 PEP API 统计所有 `typing` 主题 PEP，按状态分组。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json

### 10. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 8, PEP 13, PEP 20, PEP 257, PEP 343, PEP 387 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
一篇 PEP 应该先按 Status 和 Type 采用哪种读法
什么时候读 PEP，什么时候转去语言参考、库文档或 PyPA/Typing 规范
Motivation、Rationale、Rejected Ideas 分别能回答什么问题
怎样给一篇 PEP 留下可回查的阅读卡片
哪些历史记录不能直接当作今天的操作手册
```

## 第 2 章 PEP 1：PEP 怎么工作

### 1. 本节位置

PEP 1 的标题是 `PEP Purpose and Guidelines`。它是一篇 Active 状态的 Process PEP。

这篇文档不引入语法，也不定义标准库 API。它定义 PEP 机制：什么变化值得写成 PEP，PEP 有哪些类型，一篇 PEP 应该包含哪些部分，谁负责推动和决策，状态如何流转。

读 PEP 1，等于先读 Python 社区的设计协议。

### 2. PEP 要解决的流程问题

语言会不断收到改动请求。

有些只是 bug fix。有些是局部 API 调整。有些会改变语言语法、标准库行为、打包规范或治理方式。

如果所有变化都用同一套轻量流程，重大设计会缺少历史记录。如果每个小修小补都要求正式提案，社区会被流程拖住。

PEP 1 在中间划线：影响面大的设计进入 PEP；普通改动留在 issue、pull request 和日常讨论里。

这条线让 PEP 保持重量。它不是愿望清单，也不是所有变更的排队窗口。

### 3. 一个 PEP 只处理一个主要想法

PEP 1 要求一篇 PEP 尽量聚焦于一个关键提案或一个新想法。

范围控制是技术设计里很硬的一件事。

一个提案如果同时改语法、改标准库、改打包、改迁移策略，讨论会很快散开。赞成者和反对者可能说的根本不是同一部分。

聚焦之后，社区才能判断：

- 问题是否存在。
- 现有做法卡在哪里。
- 新规则是否能写清。
- 兼容性代价有多大。
- 是否有更小的替代方案。

这套判断对团队内部设计也有用。范围不清的方案，通常先要切开讨论对象，继续开会帮不了太多。

### 4. 三种 PEP

PEP 1 定义三种 PEP。

| 类型 | 内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | Specification、兼容性、参考实现 |
| Informational | 背景、指导、经验 | 判断框架、适用边界 |
| Process | 流程、治理、决策规则 | 角色、状态、权限 |

PEP 1 属于 Process PEP。它讨论 Python 社区改变 Python 的方式，不讨论解释器运行机制。

这一点会影响后续阅读。比如 PEP 8 是 Active 状态的 Process PEP，它更像协作规范；PEP 20 是 Informational PEP，它更像设计偏好；PEP 343 是 Standards Track PEP，它会落到具体语法。

### 5. PEP 的角色

PEP 流程里有几类角色。

#### 5.1 Author / Champion

Author 是作者，champion 是推动者。很多时候这两个角色重合。

推动者不只是写下想法。他要组织讨论，吸收反馈，记录异议，修改文本，把分散争论压成一份可审查的设计文档。

这个角色承担的是维护讨论对象的责任。

#### 5.2 Sponsor

非核心开发者也能提出 PEP，但通常需要 sponsor 帮助进入流程。

Sponsor 不是“保送人”。他提供流程指导，帮助作者理解要求、选择讨论场所、准备文档。

这个设计让外部贡献者有入口，也让流程不会因为缺少上下文而失控。

#### 5.3 PEP Editors

PEP editors 负责编辑流程：编号、格式、仓库维护、状态更新。

他们会检查文档是否结构完整、标题是否合适、内容是否达到 PEP 的基本门槛。

他们不负责判断这个设计该不该被 Python 接受。

这条边界很重要。文档合格和方案正确，是两件事。

#### 5.4 Steering Council / PEP-Delegate

Steering Council 是 Python 当前治理结构中的最高决策权威。

某些 PEP 会交给 PEP-Delegate 决策。这样能让特定领域专家处理具体提案，同时保留治理责任。

### 6. 从想法到归档

PEP 1 描述的流程可以压成一条状态线：

```text
idea
  -> discussion
  -> draft PEP
  -> editor review
  -> numbered PEP
  -> public discussion
  -> decision
  -> accepted / final / rejected / withdrawn / superseded
```

实际过程会更曲折。一个 PEP 可能被多次修改，可能延期，可能被后继 PEP 替代，也可能因为讨论后发现方向不合适而撤回。

对读者来说，背流程没什么价值。更该看的是每篇 PEP 停在了哪一站。

### 7. PEP 的结构

PEP 1 推荐的结构，也能当作一套技术方案模板。

| 部分 | 要回答的问题 |
| --- | --- |
| Abstract | 这篇 PEP 处理什么？ |
| Motivation | 为什么现有方案不够？ |
| Specification | 新规则是什么？ |
| Rationale | 为什么选这套规则？ |
| Backwards Compatibility | 旧代码和旧工具受什么影响？ |
| Security Implications | 是否引入安全问题？ |
| How to Teach This | 用户该怎样理解它？ |
| Reference Implementation | 是否有实现证明？ |
| Rejected Ideas | 哪些方案被排除？ |

这套结构没有把“技术正确”看成唯一目标。它还要求提案者解释迁移、教学、安全、历史讨论。

一个语言特性进入 Python 后，会被教程、编辑器、类型检查器、打包工具、旧项目和新项目一起消费。PEP 的结构正是在为这些后果留位置。

### 8. 状态如何影响阅读

PEP 状态决定读法。

| 状态 | 读法 |
| --- | --- |
| Draft | 当草案看，不作为稳定规则 |
| Accepted | 设计已接受，还要确认实现和版本 |
| Provisional | 已接纳进参考实现，但仍需要真实反馈，未来还可能被拒绝或撤回 |
| Final | 当历史设计记录读，再查官方文档确认今天行为 |
| Active | 作为仍生效的流程或信息文档读 |
| Rejected | 重点看拒绝理由 |
| Withdrawn | 看撤回原因和竞争方案 |
| Superseded | 追后继 PEP |
| Deferred | 看搁置原因 |

这一张表比正文标题更早决定阅读姿势。

尤其是 typing 和 packaging，后继提案很多。如果不看状态，很容易拿旧设计当当前规范。

### 9. PEP 和落地文档的关系

PEP 1 明确了一个常被误解的点：Standards Track PEP 到达 Final 后，通常转为历史记录。

今天怎么写代码，要看官方语言文档或标准库文档。

打包工具之间的规范，要看 PyPA Specifications。

PEP 的职责是保存设计过程、讨论理由和决策记录。

所以查资料时可以分三步：

```text
想知道今天怎么用 -> 官方文档
想知道为什么这样 -> PEP
想知道工具怎么互操作 -> 对应生态规范
```

这三个入口经常要一起用。

### 10. 把 PEP 1 借给自己的技术方案

PEP 1 对普通工程项目也有用。

团队内部的 API 改造、基础库替换、构建系统迁移，都可以套一个轻量版 PEP：

```text
Title:
Status:
Authors:
Abstract:
Motivation:
Specification:
Rationale:
Backwards Compatibility:
Rejected Ideas:
Migration:
```

尤其建议保留 `Rejected Ideas`。

很多团队文档只写“定稿方案”。半年后，没人记得为什么没选方案 B。于是方案 B 又被提出来，讨论重新跑一遍。

把失败方案写进去，不是补门面。未来的维护者会少绕一次旧路。

### 11. 小实验：查看 PEP 分布

可以用官方 API 快速看 PEP 的整体形状：

```python
import json
from collections import Counter
from urllib.request import urlopen

peps = json.load(urlopen("https://peps.python.org/api/peps.json"))

for field in ["status", "type", "topic"]:
    print(field)
    counter = Counter((pep.get(field) or "none") for pep in peps.values())
    for name, count in counter.most_common():
        print(f"  {name}: {count}")
```

跑这段代码能看到：PEP 不是语言特性清单。它同时包含流程、治理、发布、typing、packaging、失败方案和历史包袱。

这也是本书按主题读，而不是按编号读的原因。

### 12. 小结

PEP 1 定义了 PEP 系统的入口规则。

读完它，再看任何 PEP，都先问四件事：它是什么类型，处于什么状态，试图解决什么问题，有没有留下可追踪的设计理由。

后面的章节会继续沿用这个顺序。我们不只看 Python 加了什么，也看它拒绝了什么。

### 练习

1. 选一篇你熟悉的 PEP，标出它的 Type 和 Status。
2. 找到它的 Motivation 和 Rejected Ideas，各写三句话摘要。
3. 给你正在维护的一个项目写一份 1 页以内的 mini-PEP，必须包含 Rejected Ideas。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 13: https://peps.python.org/pep-0013/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json

### 13. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 8, PEP 13, PEP 20, PEP 343, PEP 387 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

### 14. 读完应能判断

读完这一节，我们应该能判断：

```text
一个想法是否需要进入 PEP 级别的正式流程
Standards Track、Informational、Process 三类 PEP 应该怎样读
Author、Sponsor、PEP editors、Steering Council / PEP-Delegate 分别承担什么责任
Draft、Accepted、Provisional、Final、Active、Rejected、Withdrawn、Superseded、Deferred 分别改变了什么读法
Final PEP 何时应回到官方文档或生态规范确认当前行为
```

## 第 3 章 PEP 20：Pythonic 是怎样被说出来的

### 1. 本节位置

PEP 20 的标题是 `The Zen of Python`。它是 Active 状态的 Informational PEP。

这篇 PEP 不定义语法，不规定标准库 API，也不给格式化规则。它提供的是 Python 设计中的一组偏好。后续阅读语法、标准库、typing 和 packaging PEP 时，这些偏好会反复出现。

本节不逐句解释 PEP 20。更有用的读法，是把它当作一套代码评审里的判断问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 20 |
| Title | The Zen of Python |
| Author | Tim Peters |
| Status | Active |
| Type | Informational |
| Created | 19-Aug-2004 |

`Informational` 决定了读法。PEP 20 不是规范条文，不能直接推出某段代码合法或非法。

它更适合用于设计讨论：这个方案是否过度隐式，是否难以解释，是否污染命名空间，是否为了纯粹牺牲实际可用性。

### 3. PEP 20 不是口号集合

PEP 20 容易被口号化。

比如“Pythonic”这个词，经常在代码评审里变成模糊评价。问题是，模糊评价很难行动。

可执行的用法应落到代码后果：

| 模糊说法 | 更可操作的问题 |
| --- | --- |
| 不 Pythonic | 读者要多猜什么？ |
| 不够显式 | 哪个状态或依赖被藏起来？ |
| 太复杂 | 哪一步讲不清，或者必须知道哪些额外背景？ |
| 不够简单 | 是问题复杂，还是实现把问题复杂化了？ |
| 命名不清 | 名字是否暴露了实现而不是用法？ |

PEP 20 的价值在于建立这些问题，而不是给评审者一把锤子。

### 4. 可读性作为设计约束

Python 的很多选择都围绕读者成本。

读者不只包括人，也包括工具。IDE、文档生成器、类型检查器、格式化器，都在消费代码里的结构。

对比：

```python
result = data["u"][0]["p"]
```

和：

```python
first_user_profile = data["users"][0]["profile"]
```

第二段更长，但保留了领域信息。它减少了猜测。

这类判断不靠 PEP 20 直接裁决，但 PEP 20 提供了偏好：代码不应只服务编写者当下的便利。

### 5. 显式接口

Python 不排斥约定，但不喜欢关键行为完全藏起来。

显式接口有几个好处：

- 人能读出来。
- 工具能分析。
- 兼容性边界更容易确定。
- 出错位置更容易定位。

例子：

```python
class Config:
    pass


config = Config()
config.timeout = 30
config.retries = 3
```

如果这是一次性脚本，问题不大。如果它是公共配置对象，接口藏在动态赋值里，调用者和工具都会费劲。

更稳的写法：

```python
from dataclasses import dataclass


@dataclass
class Config:
    timeout: int
    retries: int
```

显式不是多写几行。它让承诺浮到源码表面。

### 6. 复杂和复杂化

PEP 20 区分了复杂问题和复杂化实现。

有些领域本来复杂：异步取消、依赖解析、泛型推导、兼容性迁移。把这些问题硬压成一行代码，不会让问题消失。

复杂化通常来自局部聪明：

- 为省两行代码引入多层间接。
- 为统一接口让简单场景背上框架。
- 为避免命名暴露，把状态藏进全局或装饰器。
- 为追求表达式写法，把异常和默认值塞进推导式。

PEP 20 给出的判断很直接：如果实现很难解释，它大概率不是好主意。

### 7. 命名空间

PEP 20 对命名空间的偏爱值得单独看。

命名空间让名字有归属。模块、包、类、对象属性都在减少全局冲突。

反例：

```python
from tools import *
```

这会污染当前命名空间。读者不知道名字从哪里来，静态工具也少了线索。

更明确：

```python
from tools import load_index, render_card
```

或者：

```python
import tools

tools.load_index()
```

命名空间不是语法装饰。它影响读者能否追踪对象来源。

### 8. 和后续 PEP 的关系

| PEP | 和 PEP 20 的关系 |
| --- | --- |
| PEP 8 | 将可读性落到风格、命名、导入和注释 |
| PEP 257 | 将公共接口说明落到 docstring |
| PEP 343 | 将资源管理做成显式协议 |
| PEP 484 | 将类型信息交给源码和工具 |
| PEP 387 | 将兼容性纳入语言演进流程 |

PEP 20 不支配这些 PEP，但它提供了背景偏好。

### 9. 代码评审里的用法

不建议在评审里只写：

```text
不 Pythonic。
```

更好的评论应指出具体代价：

```text
这个装饰器隐藏了 timeout 的来源。调用点看不出这个函数依赖外部配置。
```

```text
这个推导式同时过滤、转换和处理默认值。拆成两步后，异常分支会清楚一些。
```

PEP 20 的评审价值在于把审美词转成可讨论的问题。

### 10. 小结

PEP 20 是一组设计偏好，不是规则表。

学习它时，不要背诵短句。更好的做法是把它转成几个评审问题：读者要猜什么，接口藏在哪里，复杂度来自问题本身还是实现方式，命名空间有没有被污染，实现能不能解释清楚。

后续章节遇到具体设计时，会反复回到这些问题。

### 练习

1. 找一段你写过的 Python 代码，指出其中一个隐式依赖。
2. 把一句“这不 Pythonic”的评审意见改成可执行建议。
3. 在一个模块里搜索 `from ... import *`，判断它是否有 PEP 8 中提到的公共 API 转发理由。

### 参考资料

- PEP 20: https://peps.python.org/pep-0020/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 257: https://peps.python.org/pep-0257/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
一条 Pythonic 评价能不能落到具体代码后果
读者成本、显式接口、复杂度和命名空间分别在影响什么
什么时候短代码反而让后续维护更难
什么时候显式在暴露公共承诺
怎样把“不 Pythonic”改写成可执行的评审意见
```

## 第 4 章 PEP 8：代码风格为什么是协作接口

### 1. 本节位置

PEP 8 是 Python 最常被引用的 PEP 之一。它的标题是 `Style Guide for Python Code`，状态为 Active，类型为 Process。

它最初面向 Python 标准库代码。今天，很多第三方项目也把它当作默认风格基线。

本节不逐条复述 PEP 8。重点放在风格规范背后的工程目标：降低阅读成本、降低 review 成本、给公共接口留清楚的名字边界。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 8 |
| Title | Style Guide for Python Code |
| Status | Active |
| Type | Process |
| Created | 05-Jul-2001 |

PEP 8 和 PEP 257 都来自更早的 Python 风格文档传统。PEP 8 也会随语言和社区习惯变化。

这点很重要：它不是冻结在 2001 年的格式清单。

### 3. 一致性的优先级

PEP 8 的开头强调一致性，但它不是机械一致性。

可以用下面的优先级理解：

```text
当前函数 / 模块一致性
  > 当前项目一致性
  > PEP 8 默认风格
```

这解释了为什么旧模块里不该随手混入一小块“新风格”。局部代码如果出现两套命名或布局，读者会多做一次判断。

风格整理最好单独做，不要混进功能改动。

### 4. 例外规则

PEP 8 明确允许在一些情况下偏离指南：

- 指南会降低可读性。
- 周围代码已经有不同风格。
- 代码早于该规则，且没有其他修改理由。
- 需要兼容旧 Python 版本。
- 遵守风格会破坏向后兼容。

这几条让 PEP 8 更像维护策略，而不是格式法律。

### 5. 导入布局

PEP 8 建议导入通常分行，并按三组排列：

1. 标准库。
2. 第三方库。
3. 本地应用或库。

示例：

```python
import json
from pathlib import Path

from rich.console import Console

from pep_book.index import load_peps
```

这是依赖层级的示意代码，不是本项目可直接运行的示例。它要表达的是：标准库、第三方库、本地模块分组后，review 时新增依赖会出现在不同位置。

`from module import *` 应避免。它会让当前命名空间变得不透明，工具也难判断名字来源。PEP 8 承认一个例外：某些模块会用它重新发布公共 API。

### 6. 行宽和 review 工具

PEP 8 建议代码行宽 79，注释和 docstring 72。很多项目会采用 88、99 或 100。

数字本身不是核心。

问题在于代码如何被读。并排 diff、网页 review、终端编辑器、文档渲染都会受行宽影响。

如果项目使用 Black，88 字符就是工具契约的一部分。PEP 8 允许团队在达成一致时提高行宽限制。

风格决策应和工具链一起看。

### 7. 命名作为 API 信号

PEP 8 的命名约定不是大小写偏好。它们传递对象角色。

| 形式 | 常见含义 |
| --- | --- |
| `lower_case_with_underscores` | 函数、变量、方法 |
| `CapWords` | 类 |
| `UPPER_CASE` | 常量 |
| `_single_leading_underscore` | 内部使用提示 |
| `single_trailing_underscore_` | 避免关键字冲突 |
| `__double_leading_underscore` | 类属性 name mangling |
| `__dunder__` | Python 定义的特殊名字 |

公共 API 的名字尤其要小心。PEP 8 提醒，用户可见名字应反映用法，而不是实现细节。

名字一旦暴露出去，就会被用户代码依赖。PEP 8 和 PEP 387 在这里接上了。

### 8. 注释和 docstring

PEP 8 对 inline comment 很克制。

坏注释重复代码：

```python
x = x + 1  # Increment x
```

有用注释解释约束：

```python
x = x + 1  # Compensate for border
```

docstring 部分则指向 PEP 257。公共模块、函数、类、方法应写 docstring；非公共方法不一定需要 docstring，但可以用 comment 说明行为。

注释和 docstring 的分工：

| 文本 | 位置 | 用途 |
| --- | --- | --- |
| 注释 | 源码局部 | 解释局部约束、历史原因、非显然选择 |
| docstring | 对象第一条语句 | 暴露给 `__doc__`、`help()`、文档工具 |

### 9. 工具时代的 PEP 8

现代项目通常不会手工执行全部风格规则。

常见工具：

- Black：格式化。
- Ruff：lint、import 排序、部分风格规则。
- isort：import 排序。
- pyright / mypy：类型检查。

工具能处理机械问题，不能替代判断。

工具不知道某个名字是否泄露实现，也不知道注释是否只是翻译代码。PEP 8 在工具时代仍有意义，因为它解释这些规则的读者模型。

### 10. 示例文件

本项目有一个小示例：

```bash
.venv-3.11/bin/python pep-book/examples/pep8_import_layout_example.py
```

它展示导入分组、函数命名和简单输出。示例不复杂，目的只是给风格规则一个可运行落点。

这个示例会访问官方 PEP API，并默认写入 `pep-book/data/pep-count.txt`。如果只想试运行而不写项目数据，可以给脚本传入临时输出路径。

### 11. 小结

PEP 8 不是格式洁癖。

它给 Python 社区提供一套默认读法：导入如何暴露依赖，命名如何标注 API，注释如何补充约束，局部一致性如何优先于机械规则。

读 PEP 8 时，重点不要停在“该不该 79 字符”。更该问：这个规则降低了谁的成本？

### 练习

1. 找一个旧模块，判断它是否适合单独做风格迁移。
2. 选一个 public 函数名，判断它反映的是用法还是实现。
3. 把一个重复代码动作的 inline comment 改成解释约束的注释。

### 参考资料

- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
何时应优先遵守 PEP 8，何时应优先保持局部一致性
导入分组、行宽和命名规则分别在降低哪类阅读成本
公共 API 名字是否暴露了用法，而不是泄露实现
注释是否提供了代码本身没有表达的约束
格式化和 lint 工具能解决什么，不能替我们判断什么
```

## 第 5 章 PEP 257：文档字符串的长期习惯

### 1. 本节位置

PEP 257 的标题是 `Docstring Conventions`。它是 Active 状态的 Informational PEP。

docstring 看起来只是文档写法，但它在 Python 中有运行时位置。模块、函数、类、方法定义中的第一条字符串字面量会成为对象的 `__doc__` 属性。

本节从这个事实出发，讨论 PEP 257 为什么不只是文案规范。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 257 |
| Title | Docstring Conventions |
| Status | Active |
| Type | Informational |
| Created | 29-May-2001 |

PEP 257 只管 docstring 的高层结构，不规定内部 markup 语法。

这意味着 reStructuredText、Google style、NumPy style 等格式选择，不是本节重点。先把 docstring 放对位置、写对第一句。

### 3. docstring 的定义

PEP 257 定义 docstring：模块、函数、类或方法定义中的第一条语句，如果是字符串字面量，就成为该对象的 `__doc__`。

示例：

```python
class PepCard:
    """Store a compact reading card for one PEP."""

    def label(self) -> str:
        """Return the display label used in article drafts."""
        return "PEP 257: Docstring Conventions"
```

运行时可以读取：

```python
print(PepCard.__doc__)
print(PepCard.label.__doc__)
```

普通注释不会进入对象模型。

### 4. docstring 与 comment 的分工

| 文本 | 是否进入运行时对象 | 典型用途 |
| --- | --- | --- |
| comment | 否 | 解释局部约束、历史原因、实现细节 |
| docstring | 是 | 说明公共对象的用途和行为 |

这一区分会影响工具：

- `help()` 使用 docstring。
- IDE hover 文档使用 docstring。
- 文档生成器会提取 docstring。
- 自动索引可能只取 docstring 第一行。

因此，公共 API 的 docstring 属于接口表面。

### 5. 一行 docstring

PEP 257 建议一行 docstring 用三引号，并写成短句。

示例：

```python
def normalize(name: str) -> str:
    """Return a normalized user name."""
    return name.strip().lower()
```

它不推荐把签名抄进去：

```python
def normalize(name):
    """normalize(name) -> str"""
```

普通 Python 函数的签名可以通过 introspection 获得。重复签名会制造漂移风险。

docstring 应补充签名表达不了的信息。

### 6. 多行 docstring

多行 docstring 的基本结构：

```text
摘要行

详细说明
```

示例：

```python
def load_index(path):
    """Load a PEP index file.

    The file must be UTF-8 encoded JSON produced by the local fetch script.
    """
```

摘要行要能单独进入索引。空行把摘要和说明拆开。工具和人都依赖这个结构。

### 7. 不同对象写什么

PEP 257 对不同对象给出不同方向。

| 对象 | docstring 应关注 |
| --- | --- |
| module | 导出的类、异常、函数和模块用途 |
| package | 导出的模块和子包 |
| function / method | 行为、参数、返回值、副作用、异常、调用限制 |
| class | 行为、公共方法、实例变量、子类接口 |
| script | 命令行用法、环境变量、文件 |

这张表能帮助判断 docstring 的粒度。

函数名已经表达动作时，docstring 更该写边界。

```python
def parse_pep_number(value: str) -> int:
    """Parse a PEP number.

    Raise ValueError if the input is empty or contains non-digit characters.
    """
```

这里异常边界比“parse”本身更有信息量。

### 8. 类型注解之后的 docstring

类型注解减少了 docstring 的一部分负担。

```python
from pathlib import Path


def read_text(path: Path) -> str:
    """Read UTF-8 text from a file."""
```

`Path` 和 `str` 已经在签名中。docstring 可以关注编码、异常、缓存、副作用、路径语义。

类型注解描述形状。docstring 描述行为。

如果 docstring 重复类型注解，后续修改会出现两份真相。

### 9. 示例文件

运行本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/docstring_conventions_example.py
```

它会打印类和方法的 `__doc__`，展示 docstring 如何进入对象。

### 10. 小结

PEP 257 的重点不是选择某种文档格式。

它先把 docstring 放到 Python 对象模型里看：docstring 是对象的一部分，会被运行时和工具读取。公共 API 的 docstring 应避免重复签名，优先记录调用者要知道的行为边界。

### 练习

1. 找一个公共函数，删除 docstring 中重复类型注解的信息。
2. 为一个函数补充异常说明，而不是重复函数名。
3. 在解释器中打印某个类和方法的 `__doc__`，观察 docstring 如何暴露给运行时。

### 参考资料

- PEP 257: https://peps.python.org/pep-0257/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 256: https://peps.python.org/pep-0256/ （背景资料，Rejected）
- PEP 258: https://peps.python.org/pep-0258/ （背景资料，Rejected）

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
一段字符串是否会成为对象的 __doc__
docstring 和普通 comment 应该分别承担什么信息
第一句摘要能否独立出现在 help() 或自动索引里
docstring 是否重复了函数签名或类型注解
公共 API 的行为边界、异常、副作用和调用限制是否写进了 docstring
```

## 第 6 章 PEP 387：兼容性如何约束语言演进

### 1. 本节位置

PEP 387 的标题是 `Backwards Compatibility Policy`。它是 Active 状态的 Process PEP。

本节关注 Python 如何处理旧代码。这个问题会贯穿后续所有语言特性和标准库变更。一个设计进入 Python 后，不只带来新能力，也带来维护承诺。

PEP 387 是理解这些承诺的入口。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 387 |
| Title | Backwards Compatibility Policy |
| Status | Active |
| Type | Process |
| Created | 18-Jun-2009 |
| Replaces | PEP 291 |

PEP 387 仍在更新。近年的变更加入了软弃用、PEP 702 的 `@deprecated` 相关说明，以及偏好更长移除周期的口径。

阅读这类 Process PEP 时，要注意它不是静态历史文档。

### 3. 为什么兼容性重要

Python 核心语言和标准库被大量应用与库依赖。

一个新版本如果轻易破坏旧代码，受影响的不只是一小段脚本。下游库、发行版、企业 CI、教学材料和长期无人维护的系统都会被拖进去。

因此，Python 演进必须控制破坏面。

兼容性政策会让一些设计看起来不够干净。旧别名、旧参数、保留很久的模块和行为，很多来自这笔维护账。

### 4. 公共 API 的范围

PEP 387 明确保护公共 API。

公共 API 包括：

- 语言参考手册定义的语法和行为。
- C API。
- 函数、类、模块、属性、方法的名字和类型。
- 给定参数下的返回值、副作用和异常。
- 参数位置和期望类型。
- 子类化相关行为。
- 文档化异常及其触发语义。
- EAFP 场景中常见异常。

这份列表说明一件事：API 不只是名字。

行为、异常、副作用、参数位置都可能成为用户依赖。

### 5. 不属于公共 API 的内容

PEP 387 也列出一些不受同样保护的内容：

- 前导下划线的名字，特殊名字除外。
- 明确公开标记为 private 的对象。
- 未被文档列为公共 API 的导入模块。
- 内部类继承模式。
- 测试套件。
- 按 PEP 411 标记为 provisional 的 API。

其中一个细节很重要：没有文档，并不会自动让对象成为 private。

库作者如果要保留修改自由，应通过命名、文档和导出策略明确内部边界。

### 6. 基本兼容性政策

PEP 387 的基本判断包括：

- 不兼容变化要有足够大的收益和足够低的破坏成本。
- 没有经过弃用流程时，相邻两个 Python 版本之间不能不兼容地改变 API 行为。
- 特性不能在没有通知的情况下从相邻版本中移除。
- 无法给 warning 的变化要咨询 Steering Council。

这几条让不兼容变化变成显式流程，而不是一次普通提交。

### 7. 软弃用

软弃用用于这种情况：某个 API 不推荐新代码继续使用，但已有代码继续使用仍然安全。

软弃用的特征：

- API 仍保留文档。
- API 仍保留测试。
- 不安排明确移除。
- 不发运行时 warning。
- 文档应说明为什么应避免使用，并尽量给替代方案。

软弃用适合维护成本不高、破坏面可能很大、但设计方向已经不推荐的 API。

### 8. 常规弃用流程

不兼容变化通常要经过多个版本：

```text
讨论变化
  -> 添加 warning
  -> 等待规定版本周期
  -> 收集反馈
  -> 到声明版本后移除或改变默认行为
```

PEP 387 规定弃用期至少持续两年，并让 warning 出现在至少两个同一主版本的 minor 版本中；另一条路径是等到旧主版本里的一个 minor 版本，例如从 Python 3.10 开始 warning，到 Python 4.0 才改变。当前政策还偏好在移除前等待 5 年，除非 Steering Council 批准例外。

warning 应包含预计改变的版本，并提供反馈入口。对于类型检查生态，PEP 702 的 `@deprecated` 能让用户在静态检查阶段看到弃用信息。

### 9. warning 示例

简陋 warning：

```python
warnings.warn("deprecated", DeprecationWarning)
```

用户得不到替代方案，也不知道何时会坏。

更好的写法：

```python
import warnings


def old_reader() -> str:
    warnings.warn(
        "old_reader() is deprecated; use read_pep_card() instead",
        DeprecationWarning,
        stacklevel=2,
    )
    return "old format"
```

真实库里还应补预计移除版本、issue、迁移文档或 changelog 链接。

`stacklevel=2` 让 warning 指向调用者位置。

运行本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/deprecation_warning_example.py
```

### 10. 对新特性的约束

PEP 387 不只约束删除旧功能，也约束新增功能。

一旦一个名字、行为或异常进入公共 API，后续改变就要经过兼容性政策。新特性越随意，未来维护账越高。

这解释了为什么有些 API 会先以 provisional 状态出现。PEP 411 现在是 Superseded，但 PEP 387 仍引用 provisional API 规则：早期接口需要一个试验空间，避免设计还没稳定就被永久锁住。

### 11. 给库作者的 mini 政策

普通库可以借一份轻量规则：

```text
公共 API 写入文档。
内部 API 用下划线和文档标出。
弃用 warning 给替代方案、版本和迁移入口。
软弃用用于不推荐新代码但旧代码安全的接口。
破坏性变更单独发 release note。
删除前至少跨过一个明确的弃用周期。
```

这不需要大型治理结构，也能减少用户被突然破坏的概率。

### 12. 小结

PEP 387 解释了 Python 为什么不能只按“更干净”演进。

公共 API 是承诺。承诺一旦扩散到生态，修改成本就不再由核心开发者独自承担。兼容性政策让这种成本在设计阶段被看见。

后续阅读语法和标准库 PEP 时，可以一直追问：这个设计会给未来留下哪些公共承诺？

下一节开始进入生成器。表面上它是控制流新能力，背后仍然绕不开这一节的问题：一个新语法会怎样改变旧代码、旧工具和旧读法。

### 练习

1. 找一个你维护的函数，判断它的公共 API 包括哪些行为和异常。
2. 给一个旧函数写 `DeprecationWarning`，包含替代方案和 `stacklevel`。
3. 选择一个内部对象，用命名和文档明确它不是公共 API。

### 参考资料

- PEP 387: https://peps.python.org/pep-0387/
- PEP 411: https://peps.python.org/pep-0411/
- PEP 602: https://peps.python.org/pep-0602/
- PEP 702: https://peps.python.org/pep-0702/

### 13. 读完应能判断

读完这一节，我们应该能判断：

```text
一个名字、行为或异常是否已经成为公共 API 承诺
某个不兼容变化是否有足够收益和可修复路径
什么时候应该 hard deprecation，什么时候只适合 soft deprecation
warning 是否给了替代方案、目标版本和反馈入口
新增功能会不会把未来维护成本锁进公共 API
```

# 第二部分：控制流与语言表达

这一部分从生成器开始。Python 很多语言特性都在解决一个朴素问题：代码如何表达运行过程。生成器、上下文管理器、装饰器、字符串插值、赋值表达式、位置参数、模式匹配和异常组，看起来分散，背后都在调整“意图”和“控制流”的距离。

## 第 7 章 PEP 255：生成器让状态留在函数里

### 1. 本节位置

PEP 255 的标题是 `Simple Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.2。

本节进入语言核心部分。前面几节讲 PEP 机制、风格、文档和兼容性；从这里开始，我们看 Python 语法如何改变控制流。

生成器的入口问题是 producer 和 consumer 之间如何分配状态，不只是少写几行代码。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 255 |
| Title | Simple Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.2 |
| Requires | PEP 234 |

PEP 234 提供 iterator 基础。PEP 255 在这个基础上加入 generator function 和 `yield`。

### 3. 旧方案的问题

PEP 255 的 Motivation 对比了几类旧方案。

| 方案 | 问题 |
| --- | --- |
| callback | consumer 状态外泄，控制流不自然 |
| 一次性列表 | 内存和提前停止成本高 |
| 手写 iterator | producer 需要手动维护状态机 |
| thread | 成本高，平台差异大 |
| Stackless coroutine | 能力强，但实现和生态成本更高 |

生成器给出一个小得多的语言机制：函数可以暂停，把值交给 caller，下次从暂停点继续。

### 4. 基本语义

含有 `yield` 的函数是 generator function。

调用 generator function 时，函数体不会立即执行；调用返回 generator iterator。

每次 `next()`，生成器运行到下一个 `yield`、`return` 或函数体结束。

```python
def demo():
    yield 1
    yield 2


g = demo()
print(next(g))
print(next(g))
```

`yield` 暂停函数帧。局部变量、指令位置和求值栈都会保留。

### 5. 生成器和 iterator protocol

生成器对象本身是 iterator。

```python
g = demo()
assert iter(g) is g
```

这让生成器能直接进入 `for` 循环、推导式、`list()`、`sum()` 等消费 iterator 的接口。

PEP 255 没有发明一套和 Python 其他迭代机制分离的新协议。它把生成器接到了已有 iterator protocol 上。

### 6. 结束和异常

生成器耗尽时抛出 `StopIteration`。

`for` 循环会捕获这个异常并停止。

PEP 255 当时允许 generator 中写 `return`，但不允许 `return value`。`return` 表示生成器结束。

未捕获异常会终止生成器。生成器终止后，再恢复会得到 `StopIteration`。

### 7. 早期限制：try/finally

PEP 255 不允许 `yield` 出现在 `try/finally` 的 `try` 子句中。

原因是生成器暂停后不保证一定被恢复。`finally` 的语义要求清理能执行。如果生成器没人继续迭代，资源释放就可能悬空。

这个限制后来由 PEP 342 处理。PEP 342 加入 `close()` 和 `GeneratorExit`，让生成器清理有了协议。

### 8. 树遍历示例

本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/simple_generator_example.py
```

核心代码：

```python
def inorder(node):
    if node is None:
        return

    yield from inorder(node.left)
    yield node.label
    yield from inorder(node.right)
```

这里用了现代 `yield from`，但它展示的是 PEP 255 的核心收益：递归遍历仍保持递归形状。

手写 iterator 也能做到，但需要把调用栈状态搬进对象或列表。

### 9. 设计取舍

PEP 255 的一个争议点是继续使用 `def`。

设计收益：

- generator function 仍像函数。
- 语法变化小。
- `yield` 明确标记暂停点。

代价：

- 调用含 `yield` 的函数时，不执行函数体。
- 读者必须检查函数体才能知道调用返回普通值还是 generator iterator。

这个代价今天仍在。读函数时，看到 `yield` 就要切换模型。

### 10. 小结

PEP 255 把“可暂停函数”引入 Python。

它解决 producer/consumer 状态分配问题，同时接入 iterator protocol。它还没有双向通信、可靠清理和委托语义。后续 PEP 342 和 PEP 380 会继续扩展这条线。

### 练习

1. 写一个生成器，逐行读取文件并在遇到空行时停止。
2. 把一个手写 iterator 类改成 generator function。
3. 找一个递归遍历问题，比较手写栈和生成器写法。

### 参考资料

- PEP 255: https://peps.python.org/pep-0255/
- PEP 234: https://peps.python.org/pep-0234/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 380: https://peps.python.org/pep-0380/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候 generator function 比一次性列表、callback 或手写 iterator 更合适
调用含 yield 的函数时，为什么返回的是 generator iterator 而不是普通返回值
生成器如何把局部变量、指令位置和求值栈留在暂停点
consumer 提前停止时，资源清理是否会成为问题
PEP 255 的能力边界在哪里，哪些问题要等 PEP 342 或 PEP 380
```

## 第 8 章 PEP 342：生成器开始接收值和异常

### 1. 本节位置

PEP 342 的标题是 `Coroutines via Enhanced Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

PEP 255 让生成器暂停并产出值。PEP 342 让暂停点接收值、接收异常，并支持关闭清理。

这一步把生成器从 producer 推向 coroutine。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 342 |
| Title | Coroutines via Enhanced Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

它吸收了 PEP 288 和 PEP 325 的部分想法，并与 PEP 343 的 `with` 设计紧密相关。

### 3. PEP 255 的缺口

PEP 342 指出，PEP 255 生成器离 coroutine 只差几件事：

- 不能在恢复时向生成器传值。
- 不能把异常注入暂停点。
- 不能可靠清理被中止的生成器。
- `yield` 不能放入 `try/finally` 的关键位置。

这些缺口在事件驱动程序、模拟器、协作式调度器、异步 I/O 中会变得明显。

### 4. 新协议

PEP 342 加入：

| 能力 | 作用 |
| --- | --- |
| yield expression | 让 `yield` 有返回值 |
| `send(value)` | 把值送回暂停点 |
| `throw(type, value, traceback)` | 在暂停点抛异常 |
| `close()` | 请求生成器退出 |
| `GeneratorExit` | 关闭生成器时注入的特殊异常 |
| `yield` in `try/finally` | 允许生成器写清理逻辑 |

这套协议让生成器可以与调度器双向通信。

### 5. `send()` 的语义

示例：

```python
def running_total():
    total = 0
    while True:
        value = yield total
        total += value
```

调用：

```python
counter = running_total()
next(counter)
counter.send(5)
```

`send(5)` 的 `5` 会成为上一个 `yield total` 表达式的值。

刚创建的生成器还没到第一个 `yield`，不能 `send()` 非 `None`。必须先 `next()` 或 `send(None)`。

### 6. `throw()` 的语义

`throw()` 把异常注入生成器当前暂停点。

这和 caller 自己抛异常不同。异常会出现在 generator frame 内部，生成器可以捕获、处理、再产出值，或让异常继续传播。

这为调度器、取消、超时和错误传播提供了基础。

### 7. `close()` 与清理

`close()` 会在暂停点抛入 `GeneratorExit`。

生成器可以借此执行 `finally`：

```python
def stream(file):
    try:
        for line in file:
            yield line
    finally:
        file.close()
```

关闭时如果生成器继续 `yield`，会触发 `RuntimeError`。关闭协议的语义是退出，不是再产出一个值。

### 8. 和 PEP 343 的关系

PEP 343 需要一种写法，把生成器用作资源管理模板：

```python
@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()
```

异常要能被送回 `yield` 位置，清理要能在中止时执行。PEP 342 的 `throw()` 和 `close()` 给了这一点。

所以 PEP 342 不只是 coroutine 历史，它也支撑了 `contextlib.contextmanager`。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/enhanced_generator_example.py
```

它展示 `send()` 如何把值送回生成器。

### 10. 小结

PEP 342 改变了生成器的信息流。

PEP 255 的生成器从内向外产值。PEP 342 后，外部也能向暂停点送值、送异常、请求关闭。这个协议后来被 `contextlib`、旧式 coroutine 和早期 async 生态大量使用。

### 练习

1. 写一个生成器，用 `send()` 接收数字并输出累计值。
2. 给生成器加入 `try/finally`，观察 `close()` 是否触发清理。
3. 用 `throw()` 向生成器注入异常，并在内部捕获它。

### 参考资料

- PEP 342: https://peps.python.org/pep-0342/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 343: https://peps.python.org/pep-0343/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候需要 send()，什么时候普通 next() 已经足够
为什么刚创建的生成器不能 send 非 None 值
throw() 是把异常注入暂停点，而不是在 caller 一侧处理异常
close()、GeneratorExit 和 finally 怎样补上 PEP 255 的清理缺口
为什么 PEP 342 能支撑 contextlib.contextmanager 和早期 coroutine
```

## 第 9 章 PEP 343：with 语句和清理协议

### 1. 本节位置

PEP 343 的标题是 `The "with" Statement`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

`with` 把资源管理、临时状态切换和清理逻辑做成语言协议。它不是文件关闭的专用语法。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 343 |
| Title | The "with" Statement |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

Python 2.5 需要 `from __future__ import with_statement`。Python 2.6 起，`with` 和 `as` 成为常规关键字。

### 3. 旧写法

典型 `try/finally`：

```python
f = open(path)
try:
    data = f.read()
finally:
    f.close()
```

它清楚，但在大量资源管理场景中重复。重复的骨架会让协议细节散落在各处。

`with` 把进入和退出抽成协议：

```python
with open(path) as f:
    data = f.read()
```

### 4. 语义翻译

PEP 343 给出 `with EXPR as VAR` 的翻译思路：

```python
mgr = EXPR
exit = type(mgr).__exit__
value = type(mgr).__enter__(mgr)
try:
    VAR = value
    BLOCK
finally:
    ...
```

关键点：`VAR` 接收的是 `__enter__()` 返回值，不一定是 `EXPR` 本身。

这让 context manager 可以是包装对象，而 `as` 暴露内部资源。

### 5. Context Management Protocol

上下文管理协议由两个方法组成：

```python
def __enter__(self):
    ...

def __exit__(self, exc_type, exc, traceback):
    ...
```

`__enter__()` 进入运行时环境。

`__exit__()` 离开运行时环境。只要 `__enter__()` 已经成功返回，正常离开时三个异常参数都是 `None`，异常离开时三个参数携带异常信息。

`break`、`continue`、`return` 这类非局部跳转，会像正常完成一样调用 `__exit__(None, None, None)`。

### 6. 异常吞掉

如果 `__exit__()` 返回真值，异常会被吞掉。默认返回 `None`，异常会继续传播。

这个设计允许 context manager 主动处理异常，但不会让吞异常成为默认行为。

代码评审中要关注：

```python
def __exit__(self, exc_type, exc, traceback):
    return True
```

这通常需要非常明确的理由。

### 7. 生成器 context manager

PEP 343 还推动了生成器作为 context manager 模板的写法。

标准库 `contextlib.contextmanager` 允许：

```python
@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()
```

这依赖 PEP 342 的增强生成器能力：异常能被 `throw()` 送回暂停点，关闭能触发 `finally`。

### 8. 标准库场景

PEP 343 提到文件、锁、线程同步原语、decimal context 等都适合 context manager。

今天常见场景还包括：

- 临时目录。
- 数据库事务。
- 测试 patch。
- 捕获或忽略特定异常。
- 临时切换工作目录或环境变量。

判断标准：是否存在成对的进入/退出动作。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/context_manager_example.py
.venv-3.11/bin/python pep-book/examples/contextlib_contextmanager_example.py
```

第一个示例手写 `__enter__` / `__exit__`。第二个示例使用 `contextlib.contextmanager`。

两个示例都会在 `pep-book/examples/` 下写入演示输出文件，分别是 `context-output.txt` 和 `contextlib-output.txt`。它们只用于观察进入、退出和清理顺序。

### 10. 小结

PEP 343 把资源管理从惯用 `try/finally` 推成语言协议。

它的重点不只是“自动 close”。它让进入、退出、异常处理和清理都有统一形状。这个协议后来成为 Python 管理临时运行时环境的主要方式。

下一节会回到生成器本身。PEP 342 让生成器能支撑 `contextmanager`；PEP 380 则继续追问：复杂生成器拆成子生成器后，行为还能不能保持一致？

### 练习

1. 写一个 context manager，进入时记录开始时间，退出时打印耗时。
2. 写一个 `__exit__()` 返回 `True` 的例子，并说明为什么要吞异常。
3. 用 `contextlib.contextmanager` 重写一个手写 context manager。

### 参考资料

- PEP 343: https://peps.python.org/pep-0343/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 310: https://peps.python.org/pep-0310/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
with EXPR as VAR 中，VAR 绑定的是 __enter__() 的返回值还是 EXPR 本身
__enter__() 成功后，哪些离开路径会调用 __exit__()
__exit__() 返回真值为什么会吞掉异常
什么时候应该手写类，什么时候适合 contextlib.contextmanager
清理失败、异常吞掉和资源暴露边界在代码评审中该怎样检查
```

## 第 10 章 PEP 380：yield from 怎样拆生成器

### 1. 本节位置

PEP 380 的标题是 `Syntax for Delegating to a Subgenerator`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.3。

PEP 255 引入生成器。PEP 342 增强生成器协议。上一节看到这些能力如何支撑 `contextlib.contextmanager`。PEP 380 则回到生成器内部，处理生成器重构：当一段含 `yield` 的代码被抽到子生成器中，外层生成器如何保持行为。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 380 |
| Title | Syntax for Delegating to a Subgenerator |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

核心语法：

```python
yield from EXPR
```

其中 `EXPR` 会被求值为 iterable，并取得 iterator。

### 3. 简单委托

只产值时：

```python
def outer():
    for value in inner():
        yield value
```

可写为：

```python
def outer():
    yield from inner()
```

这只是表面用法。

### 4. 完整委托协议

PEP 380 的价值在于完整协议：

| 外部操作 | 委托行为 |
| --- | --- |
| `next()` | 推进子迭代器 |
| `send(value)` | 若子迭代器支持 `send()`，将值送入子迭代器；否则非 `None` 值会报错 |
| `throw(exc)` | 若子迭代器支持 `throw()`，将异常送入子迭代器；否则异常继续抛出 |
| `close()` | 关闭子迭代器，如果它有 `close` |
| 子生成器 `return value` | 成为 `yield from` 表达式的值 |

这让外层生成器在委托期间像透明通道。

### 5. `return value`

PEP 380 让生成器中的 `return value` 变得有意义。

```python
def section():
    yield "a"
    yield "b"
    return 2


def outer():
    count = yield from section()
    yield f"count={count}"
```

`2` 不会作为普通产出值出现。它会成为 `yield from section()` 的结果。

底层通过 `StopIteration.value` 传递。

### 6. Refactoring Principle

PEP 380 的 Rationale 强调重构原则。

一段含 `yield` 的代码应能被抽成子生成器，外部行为尽量保持不变。

如果只考虑 `next()`，手写循环可行。

如果还要保持 `send()`、`throw()`、`close()` 行为，手写转发会变长，并且容易漏边界。`yield from` 把这套协议交给语言。

### 7. 关闭语义

当 delegating generator 在 `yield from` 处被关闭时，如果子迭代器有 `close()`，它也会被调用。

PEP 380 对这个点有讨论：如果子迭代器还有其他引用，关闭它可能显得过早。但为了让“拆出去的代码”和“没拆出去的代码”在显式关闭时行为一致，方案选择关闭子迭代器。

这体现了 refactoring principle 的优先级。

### 8. 优化动机

递归生成器可能形成长链。

如果每层都手写：

```python
for value in child():
    yield value
```

值要在多层生成器之间来回传递。PEP 380 提到，专门语法给解释器留下优化空间。

### 9. 和 async 的历史关系

`yield from` 后来成为早期 generator-based coroutine 的关键拼块。

在 `async` / `await` 之前，`asyncio` 代码常用 `yield from` 等待子协程或 Future。

PEP 492 引入 `async` / `await` 后，现代异步代码通常不再直接写旧式 generator coroutine。但理解 `yield from`，能看清 `await` 的前史。

### 10. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/yield_from_example.py
```

这个示例展示：

- 子生成器产出的值会穿透到 caller。
- 子生成器返回值会进入外层生成器。

### 11. 小结

`yield from` 不是简单的循环缩写。

它是生成器委托语法，负责转发值、异常、关闭信号和返回值。它让生成器代码更容易重构，也为后来的 generator-based coroutine 和 `await` 语义铺了路。

### 练习

1. 用 `for/yield` 写一个委托生成器，再改成 `yield from`。
2. 写一个子生成器 `return value`，在外层生成器里接收这个值。
3. 查一段早期 `asyncio` 代码，观察 `yield from` 如何扮演等待子协程的角色。

### 参考资料

- PEP 380: https://peps.python.org/pep-0380/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 492: https://peps.python.org/pep-0492/

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
yield from 和简单 for/yield 在 next() 之外有什么差别
send()、throw()、close() 在委托期间会怎样传递
子生成器的 return value 如何进入 yield from 表达式
关闭外层生成器时，为什么子迭代器也可能被关闭
为什么 refactoring principle 是理解 PEP 380 的核心
```

## 第 11 章 PEP 318：装饰器把包装放回声明处

### 1. 本节位置

PEP 318 的标题是 `Decorators for Functions and Methods`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.4。

装饰器让函数对象的变换出现在声明现场。本节关注两个问题：为什么变换要挪到 `def` 前面，以及装饰器语法如何映射到普通函数调用。

从这一节开始，书稿进入一组语言核心语法。它们共同关心一件事：把原本散在别处的意图，搬到读者第一眼能看到的位置。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 318 |
| Title | Decorators for Functions and Methods |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4 |

PEP 318 只引入函数和方法装饰器。类装饰器后来由 PEP 3129 加入。

### 3. 旧写法

装饰器语法前，函数变换写在函数体后面：

```python
def build(cls):
    ...

build = classmethod(build)
```

这个写法的问题：

- 变换离函数声明远。
- 函数名重复。
- 多个变换时阅读顺序不直接。
- 长函数中，读者要到末尾才发现函数对象被替换。

PEP 318 把变换移到函数声明前。

### 4. 装饰器语义

```python
@g
@f
def func():
    pass
```

等价于：

```python
def func():
    pass

func = g(f(func))
```

应用顺序从下到上。离 `def` 最近的装饰器先作用。

这不是注解语法。装饰器会调用对象，并把返回值重新绑定给函数名。

### 5. 装饰器工厂

装饰器可以带参数：

```python
@retry(times=3)
def fetch():
    ...
```

它等价于：

```python
fetch = retry(times=3)(fetch)
```

第一层调用生成装饰器，第二层调用装饰函数。

这类结构常用于权限、缓存、重试、注册、路由、测试标记等场景。

### 6. 语法位置

PEP 318 讨论过许多替代方案：

- 放在函数定义后。
- 放在 `def` 行中间。
- 放在参数列表后。
- 放进函数体开头。
- 使用新 block。
- 使用列表或其他括号。
- 使用新关键字。

采用的位置在 `def` 前一行。

主要理由：

- 读者在进入函数体前看到变换。
- `def name(` 仍然容易搜索。
- 多个装饰器一行一个，扫描清楚。
- 不把非运行时语义伪装成函数体里的普通语句。

### 7. 设计目标

PEP 318 的设计目标包括：

- 支持任意 callable wrapper。
- 支持 `classmethod()`、`staticmethod()`。
- 支持多个 wrapper。
- 支持带参数的 wrapper 构造。
- 不阻碍搜索函数定义。
- 不让编辑器、parser 和工具承担过高成本。

这些目标说明装饰器语法不仅在服务写作者，也在服务阅读、搜索和工具。

### 8. 工程风险

装饰器可以隐藏重要行为。

常见风险：

- 改变返回值类型。
- 捕获或改写异常。
- 隐式加权限检查、事务、缓存或重试。
- 破坏原函数的 `__name__`、`__doc__`、签名。
- 多个装饰器顺序影响行为。

写装饰器时通常要使用 `functools.wraps` 保留元数据。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/decorator_example.py
```

示例展示：

- 普通装饰器。
- 带参数的装饰器工厂。
- 装饰器堆叠。

示例中的 `type: ignore[return-value]` 来自装饰器返回类型的简化：运行时返回的是包装函数，类型标注为了保持示例短小，没有展开完整的 `ParamSpec`/`Callable` 类型表达。这不影响运行时语义。

### 10. 小结

PEP 318 把函数对象变换移到声明现场。

装饰器语义本身很普通：调用 callable，并把返回值绑定回函数名。语法争议的核心不在“能不能实现”，而在读者在哪里看到函数语义被改变。

### 练习

1. 写一个装饰器，打印函数调用耗时，并用 `functools.wraps` 保留元数据。
2. 写两个装饰器，交换顺序后观察结果是否不同。
3. 找一个项目中的装饰器，判断它是否隐藏了 I/O、权限或异常行为。

### 参考资料

- PEP 318: https://peps.python.org/pep-0318/
- PEP 3129: https://peps.python.org/pep-3129/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
函数对象是否在声明现场就能看出会被变换
多个装饰器的应用顺序是否会改变语义
装饰器是否保留了 __name__、__doc__、__wrapped__ 和可检查签名
装饰器是否隐藏了 I/O、权限、事务、缓存或异常处理
什么时候装饰器让意图更靠前，什么时候只是把复杂度藏到了函数体外
```

## 第 12 章 PEP 498：f-string 为什么会赢

### 1. 本节位置

PEP 498 的标题是 `Literal String Interpolation`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.6。

f-string 是现代 Python 最常用的字符串格式化方式之一。本节关注它的设计位置：它没有替代所有格式化机制，而是给高频的局部字符串构造提供更贴近表达式现场的语法。

上一节的装饰器把函数变换搬到声明现场；这一节的 f-string 把表达式搬回字符串现场。两者都在处理同一个阅读问题：相关信息离得太远，读者就要来回对照。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 498 |
| Title | Literal String Interpolation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.6 |

PEP 498 明确不移除、不弃用已有格式化方式。

### 3. 旧机制

Python 已有：

- `%` formatting。
- `str.format()`。
- `string.Template`。

`%` formatting 有类型限制和 tuple 单值陷阱。

`str.format()` 支持 `__format__` 协议，但常有重复：

```python
"The value is {value}.".format(value=value)
```

f-string：

```python
f"The value is {value}."
```

它把表达式放在字符串出现的位置。

### 4. 运行时表达式

f-string 是运行时求值表达式。

```python
f"{name} will be {age + 1}"
```

`age + 1` 在当前位置的作用域中求值。

这意味着：

- 它能访问 local 和 global 名字。
- 它能调用函数。
- 它不是模板文件。
- 它不会延迟到之后求值。

日志场景要注意：

```python
logger.debug(f"payload={expensive()}")
```

`expensive()` 会先执行。需要惰性日志时，应使用 logging 的参数机制。

### 5. `__format__` 协议

PEP 498 复用 `str.format()` 的格式 mini-language 和 `__format__` 协议。

```python
f"{value:#06x}"
f"{date:%Y-%m-%d}"
```

自定义对象可实现 `__format__`。

这让 f-string 接入已有格式化模型，而不只是简单字符串插值。

### 6. 表达式和格式说明

f-string 的基本结构：

```text
f"... {expression !conversion :format_spec} ..."
```

常见形式：

```python
f"{name!r}"
f"{value:.2f}"
f"{date:%A}"
```

格式说明也可以包含表达式：

```python
f"{value:{width}.{precision}}"
```

表达式过复杂时，应先提取变量。

### 7. 转义和边界

字面量大括号要双写：

```python
f"{{value={value}}}"
```

PEP 498 的 f-string 表达式部分有一些早期限制。后来 PEP 701 继续放宽并正式化 f-string 语法。

在本节只需要记住：f-string 同时受字符串词法、Python 表达式语法和 format specifier 规则约束。

### 8. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/f_string_example.py
```

示例展示：

- 自定义 `__format__`。
- 日期格式化。
- 调试输出写法。

### 9. 适用边界

适合：

- 局部字符串拼装。
- 表达式和文本距离很近。
- 需要格式 mini-language。
- 调试输出。

不适合：

- 惰性日志。
- 用户提供模板。
- 翻译流程复杂的 i18n 文本。
- 表达式过长或有副作用。

### 10. 小结

PEP 498 解决的是表达式和字符串模板分离带来的阅读成本。

f-string 复用 `__format__`，在运行时求值。它不是模板系统，也不适合把复杂逻辑塞进字符串。它最适合短距离、低副作用、可读性明确的字符串构造。

### 练习

1. 把一段 `.format()` 代码改写成 f-string，并观察变量名重复是否减少。
2. 写一个类，实现 `__format__` 并在 f-string 中使用。
3. 找一条 logging 语句，判断 f-string 是否会提前执行昂贵表达式。

### 参考资料

- PEP 498: https://peps.python.org/pep-0498/
- PEP 3101: https://peps.python.org/pep-3101/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 701: https://peps.python.org/pep-0701/
- PEP 387: https://peps.python.org/pep-0387/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
f-string 中的表达式是否会在当前位置立即求值
日志语句是否需要保留 logging 的惰性参数机制
格式说明是否应该交给对象的 __format__ 处理
字符串里的表达式是否已经复杂到应该先命名中间变量
用户模板、i18n 文本或外部配置是否不该使用 f-string
```

## 第 13 章 PEP 572：海象表达式的争议和边界

### 1. 本节位置

PEP 572 的标题是 `Assignment Expressions`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `NAME := expr`，也就是常说的海象运算符。本节关注它为什么进入 Python，以及它为什么被限制在许多语法位置之外。

上一节把表达式放进字符串现场；这一节更进一步，把名字绑定放进表达式。能力更强，争议也更大。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 572 |
| Title | Assignment Expressions |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

基本语法：

```python
NAME := expr
```

它返回 `expr` 的值，同时将该值绑定到 `NAME`。

### 3. 动机：真实代码里的复用

PEP 572 强调真实代码。

支持者观察到，开发者有时为了少写一行或少一层缩进，会重复计算表达式。

示例：

```python
group = pattern.search(data).group(1) if pattern.search(data) else None
```

表达式重复调用。

赋值表达式允许：

```python
if (match := pattern.search(data)) is not None:
    group = match.group(1)
```

它适合“计算一次，并在相邻表达式里复用”的场景。

### 4. 常见用法

#### 4.1 while 读取

```python
while chunk := file.read(8192):
    process(chunk)
```

这替代：

```python
while True:
    chunk = file.read(8192)
    if not chunk:
        break
    process(chunk)
```

#### 4.2 正则匹配

```python
if (match := pattern.search(data)) is not None:
    return match.group(1)
```

#### 4.3 comprehension 复用

```python
filtered = [
    value
    for item in items
    if (value := normalize(item)) is not None
]
```

这类代码要注意复杂度。如果 comprehension 已经难读，普通循环更合适。

### 5. 限制位置

PEP 572 禁止一些容易混淆的位置。

例如，顶层表达式语句不能直接写：

```python
y := f(x)
```

要写成：

```python
(y := f(x))
```

但普通赋值语句通常更清楚：

```python
y = f(x)
```

这些限制说明，PEP 572 没有试图替代赋值语句。

### 6. f-string 特例

f-string 中要加括号：

```python
f"{(x := 10)}"
```

因为：

```python
f"{x:=10}"
```

会被解析为格式说明，而不是赋值表达式。

这是 PEP 572 和 PEP 498 语法交界处的兼容性约束。

### 7. 作用域

赋值表达式不创建新作用域。目标名通常绑定在当前作用域中，并遵守 `global`、`nonlocal`。

读代码时要检查：

- 绑定的名字后面是否还被使用。
- 这个名字是否污染了外层作用域。
- comprehension 中的使用是否清楚。

### 8. 适用边界

适合：

- 值要在条件和条件体中复用。
- 循环读取直到空值。
- comprehension 中一次计算用于过滤和输出。

不适合：

- 普通赋值能清楚表达。
- 表达式已经很长。
- 名字只用一次。
- 多步逻辑被压进一行。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/assignment_expression_example.py
```

示例用赋值表达式保存正则匹配结果。

### 10. 小结

PEP 572 给 Python 增加了表达式内部绑定名字的能力。

它的价值不在炫技，而在少数真实场景中减少重复计算和结构拆散。它的风险也明显：一旦用来压缩多步逻辑，可读性会快速下降。

### 练习

1. 把一个 `while True` 读取循环改成赋值表达式。
2. 找一个赋值表达式例子，改回普通语句，比较哪一个更清楚。
3. 在 f-string 中尝试 `x:=10` 和 `(x:=10)`，观察差异。

### 参考资料

- PEP 572: https://peps.python.org/pep-0572/
- PEP 498: https://peps.python.org/pep-0498/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
赋值表达式是否真的避免了相邻表达式里的重复计算
普通赋值语句是否比 := 更清楚
绑定的名字是否会污染后续作用域或 comprehension 读法
f-string 中是否需要用括号区分赋值表达式和格式说明
代码是否只是为了省一行而把多步逻辑压进表达式
```

## 第 14 章 PEP 570：位置专用参数怎样保护 API

### 1. 本节位置

PEP 570 的标题是 `Python Positional-Only Parameters`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `/`，让纯 Python 函数可以声明仅位置参数。

本节关注它的 API 含义：参数名是否应暴露给调用者。

PEP 572 给表达式增加了绑定名字的能力。PEP 570 则反过来收窄调用接口：有些参数名字只属于实现，不应该变成调用者能依赖的契约。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 570 |
| Title | Python Positional-Only Parameters |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

基本语法：

```python
def name(positional_only, /, positional_or_keyword, *, keyword_only):
    ...
```

`/` 左边的参数只能按位置传。

### 3. 历史背景

Python 早期只有位置调用。后来参数变成 positional-or-keyword。

许多 C 实现的内置函数仍保留仅位置参数语义，例如：

```text
len(obj, /)
```

但纯 Python 函数长期无法直接表达同样签名，只能借助 `*args`、`**kwargs` 手写解析。

PEP 570 将这种接口能力带回 Python 语法。

### 4. 参数名作为公共 API

普通函数：

```python
def lookup(key):
    ...
```

调用者可以写：

```python
lookup(key="name")
```

这让 `key` 成为外部可依赖的名字。以后改名可能破坏用户代码。

仅位置参数：

```python
def lookup(key, /):
    ...
```

调用者只能写：

```python
lookup("name")
```

函数作者保留了重命名参数的空间。

### 5. 三种参数区间

```python
def f(a, b, /, c, d, *, e, f):
    ...
```

| 区间 | 调用方式 |
| --- | --- |
| `a, b` | 仅位置 |
| `c, d` | 位置或关键字 |
| `e, f` | 仅关键字 |

`/` 和 `*` 一起使用，能把函数调用契约写在签名里。

### 6. PEP 399 和实现一致性

PEP 570 还服务纯 Python 和 C 加速模块的一致性。

PEP 399 要求标准库中新模块的 C 加速版本和纯 Python 版本尽量保持接口一致。没有 `/` 时，C 函数能拒绝关键字参数，纯 Python 版本很难用签名表达同样接口。

PEP 570 减少了这种差异。

### 7. 子类覆写

基类：

```python
class Base:
    def meth(self, arg):
        ...
```

子类：

```python
class Sub(Base):
    def meth(self, other_arg):
        ...
```

如果调用者写 `x.meth(arg=12)`，传入 `Sub` 时可能出错。

如果基类定义为：

```python
class Base:
    def meth(self, arg, /):
        ...
```

调用者无法依赖 `arg` 这个名字，子类有更多覆写空间。

### 8. 使用边界

适合：

- 参数名没有外部语义。
- 想和内置函数或 C API 行为对齐。
- 公共 API 要保留参数重命名自由。
- 子类覆写中不希望参数名进入契约。

不适合：

- 多个同类型参数容易混淆。
- 关键字调用明显提高可读性。
- 业务接口需要参数名承载领域语义。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/positional_only_example.py
```

示例展示 `/` 左侧参数拒绝关键字调用。

### 10. 小结

PEP 570 的 `/` 不是语法装饰。

它控制参数名是否暴露给调用者。对公共 API 来说，这直接影响兼容性、子类覆写和实现一致性。

### 练习

1. 写一个函数，使用 `/` 和 `*` 同时声明三类参数。
2. 找一个参数名没有外部意义的函数，判断它是否适合改成 positional-only。
3. 在解释器里调用 `len(obj=[1, 2, 3])`，观察错误信息。

### 参考资料

- PEP 570: https://peps.python.org/pep-0570/
- PEP 399: https://peps.python.org/pep-0399/

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
某个参数名是否已经成为调用者可依赖的公共 API
关键字调用是否明显提高了可读性
使用 / 是否只是为了保护实现细节或保留重命名空间
纯 Python 实现和 C 加速实现是否需要保持相同签名约束
子类覆写时是否应该避免把基类参数名暴露给调用者
```

## 第 15 章 PEP 634/635/636：结构化模式匹配

### 1. 本节问题

前几节依次讨论了声明现场的函数变换、字符串现场的表达式、表达式内部的名字绑定、调用签名里的参数名边界。到了 `match/case`，问题从“表达式怎么写”变成“分支入口应该暴露多少数据结构”。

`match/case` 最容易被误读成 Python 版 `switch`。这个入口能帮助我们认出分支语法，却解释不了最关键的行为：`case x` 为什么几乎什么都能匹配？

这一节先从这个反直觉点进入。结构化模式匹配不只比较一个值；它先描述数据形状，再把形状里的部分绑定成名字，最后用条件继续收窄。

### 2. 资料卡

| 字段 | PEP 634 | PEP 635 | PEP 636 |
| --- | --- | --- | --- |
| Title | Structural Pattern Matching: Specification | Structural Pattern Matching: Motivation and Rationale | Structural Pattern Matching: Tutorial |
| Status | Final | Final | Final |
| Type | Standards Track | Informational | Informational |
| Python-Version | 3.10 | 3.10 | 3.10 |

PEP 634 给规则，PEP 635 解释理由，PEP 636 提供教程式引入。今天查 `match` 的当前语义，应回到 Python 语言参考中的 match statement。

### 3. 从 case x 开始

看一段很短的代码：

```python
match value:
    case x:
        return x
```

如果把 `match` 当成 `switch`，我们会以为 `case x` 是拿 `value` 和已有变量 `x` 比较。

事实不是这样。这里的 `x` 是捕获模式：匹配成功后，当前值被绑定到名字 `x`。

所以 `case x` 几乎能匹配任何值。它更接近：

```python
x = value
```

如果这样的捕获分支后面还跟着没有 guard 的分支，后续分支会不可达，解释器会在语法层面拒绝它。这个限制正是为了防止“看似还有别的 case，其实已经全被接住”的误读。

如果我们想表达“其他情况都接住，但不关心值”，应该写 `_`：

```python
match value:
    case _:
        return "anything"
```

这个规则迫使我们换一种读法：`case` 不只是条件分支，它还承担拆解和命名。

### 4. 旧写法的问题：信息散在各处

假设我们处理事件：

```python
def describe(event):
    if isinstance(event, dict) and event.get("type") == "click":
        return f"click at {event['x']}, {event['y']}"
    if isinstance(event, dict) and event.get("type") == "keypress":
        return f"key {event['key']}"
    return "unknown"
```

这段代码能工作，但读者要自己拼出事件形状：它是映射，`type` 是某个值，还需要某几个键。

`match/case` 把这部分信息放到分支入口：

```python
def describe(event):
    match event:
        case {"type": "click", "x": x, "y": y}:
            return f"click at {x}, {y}"
        case {"type": "keypress", "key": key}:
            return f"key {key}"
        case _:
            return "unknown"
```

现在每个分支先说明自己要处理的数据轮廓。处理代码不用再重复取字段。

### 5. 三类常见误读

第一类误读：裸名字是常量。

裸名字优先是捕获。常量匹配要写得更明确：

```python
match command:
    case "quit":
        return "bye"
    case 0:
        return "zero"
```

枚举或模块常量通常使用带点名称：

```python
case Color.RED:
    ...
```

第二类误读：序列模式就是 list 匹配。

```python
match items:
    case [first, second]:
        return first, second
    case [head, *tail]:
        return head, tail
```

它表达的是序列形状，不是具体 `list` 类型。但也不能简单理解成“只要有 `__len__` 和 `__getitem__` 就行”。具体匹配对象要以语言参考的现行语义为准。PEP 634 特意排除了 `str`、`bytes`、`bytearray`，因为字符串虽然可以拆成字符序列，但多数代码不希望 `"ab"` 意外进入 `[first, second]`。

第三类误读：映射模式等于完整 schema 校验。

```python
match event:
    case {"name": name, "age": age}:
        return name, age
```

这个分支只要求关心的键存在。映射里有更多键，匹配仍然可以成功。`match/case` 是局部提取工具，不是完整数据校验工具。

### 6. 对象也有形状

类模式把结构化匹配放到普通对象上：

```python
class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y


match point:
    case Point(x, y):
        return x + y
```

`__match_args__` 告诉解释器，位置模式里的值对应哪些属性。对库作者来说，它相当于给匹配语法开放了一层对象形状接口。

也可以写成关键字模式：

```python
case Point(x=x, y=y):
    ...
```

学习阶段多看关键字模式会更清楚，因为它把属性来源写在明面上。

### 7. guard：形状之后的条件

有些分支只看形状还不够：

```python
match point:
    case Point(x, y) if x == y:
        return "diagonal"
```

这里先确认 `point` 能匹配 `Point(x, y)`，再检查 `x == y`。

模式回答“它长什么样”，guard 回答“取出来以后还要满足什么限制”。

### 8. 为什么不只做 switch

传统 `switch` 当然有吸引力。它语法短，学习成本低，适合按常量分支。

Python 这次没有只补一个 `switch`，因为它要处理的场景更偏结构化数据：命令、事件、AST、JSON 风格对象、协议消息。分支不只是看一个值，而是常常要顺手拆出内部字段。

`match/case` 牺牲了一部分简单性，换来的是“形状、绑定、限制”同时出现在分支入口。

### 9. 示例

文件：

```text
pep-book/examples/pattern_matching_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/pattern_matching_example.py
```

运行后重点观察：映射模式如何提前暴露事件字段，序列模式如何拆位置，类模式如何读取对象属性，guard 如何在形状匹配后继续筛选。

### 10. 小结

结构化模式匹配不是 Python 版 `switch`。

它把形状判断、名字绑定和后续条件放到分支入口。代码围绕数据结构分流时，这会让分支意图更清楚；代码只是做普通布尔判断时，`if/elif` 往往更直接。

### 练习

1. 把一个处理字典事件的 `if/elif` 改成 `match/case`，观察哪些字段被提前暴露。
2. 写一个 `case name:`，再改成 `case Color.RED:`，比较捕获模式和常量模式。
3. 给类加上 `__match_args__`，再用关键字类模式重写一遍，比较哪种更适合公开 API。

### 参考资料

- PEP 634: https://peps.python.org/pep-0634/
- PEP 635: https://peps.python.org/pep-0635/
- PEP 636: https://peps.python.org/pep-0636/
- Python match statement: https://docs.python.org/3/reference/compound_stmts.html#the-match-statement

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
某个分支是否真的围绕数据形状展开
裸名字在 case 中是捕获还是常量引用
映射模式是在做局部提取还是完整校验
guard 是否让条件更清楚，而不是把分支写复杂
普通 if 是否已经比 match 更直接
```

## 第 16 章 PEP 654：异常组和并发失败

### 1. 本节位置

PEP 654 引入 `ExceptionGroup` 和 `except*`，目标版本是 Python 3.11。

它属于语言核心，也和并发模型关系很深。结构化并发需要同时传播多个任务失败，普通异常模型无法完整表达这种情况。

B04 从异常组开始，然后转向 import 系统。看起来跳跃，其实都在讨论语言运行时如何把复杂现场结构化：这一节处理多个失败如何传播，后几节处理模块如何查找、加载和描述。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 654 |
| Title | Exception Groups and except* |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.11 |

PEP 页面提示当前 canonical 文档在官方文档的 exception groups 和 `except*` 小节中。PEP 适合用来理解动机、限制和被拒方案。

### 3. 旧模型的限制

传统异常传播一次只能携带一个异常对象。

并发或批处理场景可能同时产生多个失败：

```text
任务 A 超时
任务 B 参数错误
任务 C 网络断开
```

只抛一个异常会丢信息。返回异常列表又绕开 `try/except`。库自定义 MultiError 能保存信息，但语言级处理能力不足。

PEP 654 把“多个无关异常一起传播”纳入异常系统。

### 4. ExceptionGroup

```python
raise ExceptionGroup(
    "batch failed",
    [
        ValueError("bad value"),
        TypeError("bad type"),
    ],
)
```

`ExceptionGroup` 包含：

| 部分 | 含义 |
| --- | --- |
| message | 组的说明 |
| exceptions | 子异常序列 |

它表达并列失败，不表达 cause/context。

### 5. BaseExceptionGroup

PEP 654 还定义 `BaseExceptionGroup`。

`ExceptionGroup` 用于包装 `Exception` 子类。涉及 `KeyboardInterrupt`、`SystemExit` 这类 `BaseException` 子类时，需要 `BaseExceptionGroup`。

多数业务代码会接触 `ExceptionGroup`。

### 6. except*

`except*` 用来按类型处理异常组里的成员。

```python
try:
    raise ExceptionGroup("eg", [ValueError("a"), TypeError("b")])
except* ValueError as group:
    print(group.exceptions)
except* TypeError as group:
    print(group.exceptions)
```

handler 收到的是一个新的 exception group，里面包含匹配到的异常。

它不是循环调用 handler，也不是把匹配异常逐个传入。

### 7. 递归匹配

异常组可以嵌套：

```python
ExceptionGroup(
    "outer",
    [
        ValueError("a"),
        ExceptionGroup("inner", [TypeError("b")]),
    ],
)
```

`except* TypeError` 会递归匹配内部 group。匹配到的部分进入 handler，没匹配到的部分继续传播。

这保留了错误树结构。

### 8. 禁止混用 except 和 except*

同一个 `try` 中不能同时写 `except` 和 `except*`。

```python
try:
    ...
except ValueError:
    ...
except* TypeError:
    ...
```

这是语法错误。

要同时处理单个异常和异常组，可以用嵌套 `try` 结构。

### 9. 控制流限制

`except*` block 中禁止：

```text
return
break
continue
```

原因来自独立异常的处理公平性。某个 handler 不能提前终止整个 `try`，让其他匹配组失去处理机会。

### 10. 和 asyncio.TaskGroup

Python 3.11 的 `asyncio.TaskGroup` 会在多个任务失败时使用 exception group 传播错误。

调用者可以写：

```python
try:
    ...
except* TimeoutError as group:
    ...
except* OSError as group:
    ...
```

这让并发失败回到语言异常机制中。

### 11. 示例

文件：

```text
pep-book/examples/exception_group_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/exception_group_example.py
```

Python 3.11+ 会执行 `ExceptionGroup` 和 `except*` 示例。更低版本只输出版本提示。

### 12. 工程结论

适合使用 exception group 的场景：

```text
结构化并发、批量连接、批量校验、多个独立操作的聚合失败。
```

不适合的场景：

```text
普通单点业务错误。
为了少写分支而把不同层级错误塞进一个组。
需要立即恢复某个具体操作上下文的错误。
```

评审时重点看 handler 是否按组处理，以及未匹配异常是否有清晰传播路径。

### 13. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候多个异常应该作为 ExceptionGroup 一起传播
ExceptionGroup 和 BaseExceptionGroup 的边界在哪里
except* handler 为什么拿到的是匹配后的异常组
未匹配异常是否会继续传播
同一个 try 中为什么不能混用 except 和 except*
```

### 14. 参考资料

- PEP 654: https://peps.python.org/pep-0654/
- Python exception groups: https://docs.python.org/3/library/exceptions.html#exception-groups
- Python except clause: https://docs.python.org/3/reference/compound_stmts.html#except-clause

# 第三部分：模块、导入与运行时

这一部分转向 Python 程序运行起来之后的样子。模块如何被找到、被创建、被执行；字符串如何在内部表示；async 代码如何保存上下文；GIL 的变化会怎样影响并发直觉。这些主题不总是出现在业务代码里，却会决定工具、框架和库的边界。

## 第 17 章 PEP 302：import hook 的旧入口

### 1. 本节位置

PEP 302 的标题是 `New Import Hooks`，目标版本是 Python 2.3。

它属于导入系统章节。虽然现代 Python 已经使用 `importlib`、`ModuleSpec`、`find_spec()` 等更新接口，PEP 302 仍是理解 import 可插拔机制的入口。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 302 |
| Title | New Import Hooks |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.3 |

PEP 页面提示：语言参考和 `importlib` 文档现在取代 PEP 302 的当前说明。

### 3. 旧方案

PEP 302 之前，定制 import 常见方式是替换内置 `__import__`。

这个入口过大：

```text
要处理 sys.modules
要处理包和子模块
要处理路径搜索
要处理内置模块和冻结模块
要保持错误语义
```

很多扩展需求只想改变模块查找或加载的一小段，却被迫接管整个导入函数。

### 4. finder 和 loader

PEP 302 拆出两个角色：

| 角色 | 责任 |
| --- | --- |
| finder | 判断能否找到模块 |
| loader | 创建或加载模块 |

原始协议中，finder 暴露 `find_module()`，loader 暴露 `load_module()`。

现代协议中，finder 通常实现 `find_spec()`，loader 实现 `create_module()` 和 `exec_module()`。

接口名字变了，分工仍在。

### 5. sys.meta_path

`sys.meta_path` 是 meta hook 列表。

导入开始时，解释器会先遍历它：

```python
import sys

sys.meta_path.insert(0, finder)
```

meta hook 可以在常规 `sys.path` 搜索前处理模块导入。

这适合内存模块、远程模块、插件系统、打包器和测试隔离。

### 6. sys.path_hooks

`sys.path_hooks` 面向路径项。

一个 `sys.path` 项可能是目录，也可能是 zip 文件或自定义标记。path hook 根据路径项返回 importer。

结果会缓存到：

```python
sys.path_importer_cache
```

缓存避免每次导入都重新判断路径项类型。

### 7. 包和 __path__

导入子模块时，finder 会收到包的 `__path__`。

这让包可以控制自己的子模块搜索位置。后来的 namespace package、zipimport、插件包机制都和这条线有关。

理解 `__path__` 后，很多包级导入行为会清楚很多：包不仅是目录，也是一组可供导入系统继续搜索的位置。

### 8. 现代写法

新代码应使用 `importlib`：

```python
import importlib.abc
import importlib.util


class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        ...
```

返回值是 `ModuleSpec`：

```python
return importlib.util.spec_from_loader(fullname, loader)
```

loader 负责执行模块：

```python
class Loader(importlib.abc.Loader):
    def exec_module(self, module):
        module.answer = 42
```

### 9. import 的大致流程

可以按这个顺序理解：

```text
查 sys.modules
遍历 sys.meta_path
处理 package path
遍历 sys.path
得到 ModuleSpec
创建模块对象
写入 sys.modules 并设置导入属性
执行模块代码
返回模块对象
```

实际实现细节更多，但这个顺序很重要：模块代码执行前，模块对象通常已经在 `sys.modules` 中。失败时导入系统再按规则清理。这能解释循环导入为什么会看到半初始化模块。

### 10. 示例

文件：

```text
pep-book/examples/import_hook_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/import_hook_example.py
```

示例注册一个 meta path finder，从内存中提供 `pep302_virtual` 模块。

### 11. 工程结论

import hook 是基础设施工具。

适合：

```text
插件加载、打包工具、测试替身、代码生成、沙箱和远程模块。
```

不适合：

```text
隐藏普通依赖、绕过项目结构、在 import 阶段执行业务流程。
```

import hook 改动的是解释器查找模块的路径。它的调试成本高，应该靠清晰边界和小范围使用来控制风险。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
何时需要 meta_path finder，何时只是普通导入路径问题
path hooks 和 path_importer_cache 分别参与哪一段搜索
为什么新代码应使用 find_spec、ModuleSpec 和 exec_module
模块为什么要在执行代码前进入 sys.modules
import hook 是否属于基础设施需求，而不是业务捷径
```

### 13. 参考资料

- PEP 302: https://peps.python.org/pep-0302/
- Python import system: https://docs.python.org/3/reference/import.html
- Python importlib: https://docs.python.org/3/library/importlib.html

## 第 18 章 PEP 328：绝对导入与相对导入

### 1. 本节位置

PEP 328 的标题是 `Imports: Multi-Line and Absolute/Relative`。

它处理两个导入语句问题：

| 问题 | 方案 |
| --- | --- |
| 长导入难换行 | 允许括号分组 |
| 包内导入有歧义 | 默认绝对导入，显式点号相对导入 |

本节关注第二个问题，因为它直接影响包结构和重构。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 328 |
| Title | Imports: Multi-Line and Absolute/Relative |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4, 2.5, 2.6 |

括号导入在 Python 2.4 加入。absolute import 通过 Python 2.5、2.6 迁移，Python 3 中成为默认心智模型。

### 3. 括号导入

PEP 328 允许：

```python
from tkinter import (
    Tk,
    Frame,
    Button,
    Entry,
)
```

这比反斜杠换行更稳定，也符合 Python 其他多行结构。

### 4. 歧义来源

Python 2.4 及更早版本中，在 package 内写：

```python
import foo
```

读者不能直接判断它指向顶层 `foo`，还是当前 package 内的 `foo`。

项目增长后，本地模块可能和标准库或第三方包同名。导入语句变成隐式搜索策略。

PEP 328 选择让裸 `import foo` 指向绝对导入。

### 5. 绝对导入

现代规则下：

```python
import foo
```

表示从 `sys.path` 可达的顶层模块或包导入 `foo`。

这让跨包依赖更清楚，也降低内部模块遮蔽外部模块的风险。

### 6. 显式相对导入

包内依赖写点：

```python
from .helpers import normalize
from ..core import registry
```

点号数量表达相对层级。

这种写法牺牲一点简洁度，换来导入边界可见。

### 7. 为什么保留相对导入

大型包内部会重构。若所有内部依赖都写完整绝对路径，移动子包时要改大量 import。

相对导入表达的是“同一个包内部的关系”。

它也能避免内部模块名和外部包名冲突。

### 8. `__name__` 和 `-m`

相对导入依赖模块的 package 上下文。

直接运行文件：

```bash
python package/module.py
```

模块名会变成 `__main__`，解释器可能不知道它属于哪个 package。

使用模块方式运行：

```bash
python -m package.module
```

这样相对导入有明确 package 上下文。

### 9. 团队规则

可采用一组简单规则：

```text
跨顶层包：absolute import。
同一 package 内部：explicit relative import。
包内模块运行：python -m package.module。
避免依赖当前工作目录碰巧可导入。
```

这些规则让重构成本更可控。

### 10. 示例

文件：

```text
pep-book/examples/relative_import_example.py
pep-book/examples/pep_328_demo/app.py
pep-book/examples/pep_328_demo/helpers.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/relative_import_example.py
```

示例用 `runpy.run_module()` 模拟 `python -m pep_328_demo.app`，展示显式相对导入。

示例会临时修改 `sys.path`，并在结束时恢复。它用于演示包内运行方式，不是推荐长期依赖全局路径修改。

### 11. 工程结论

PEP 328 的长期影响是把导入边界写进语法。

裸 `import` 面向顶层。点号面向包内关系。

当代码库进入多包、多服务或插件结构后，这条规则能减少命名冲突和重构误伤。

绝对/相对导入解决“名字从哪里开始找”。下一节的 namespace package 会继续讨论：一个 package 可以由哪些搜索位置共同组成。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
裸 import 在现代 Python 中从哪里开始找名字
点号相对导入表达的是哪一层 package 关系
包内模块什么时候应该用 python -m 运行
绝对导入和显式相对导入分别降低哪类重构风险
团队导入规则是否避免依赖当前工作目录的偶然路径
```

### 13. 参考资料

- PEP 328: https://peps.python.org/pep-0328/
- Python import system: https://docs.python.org/3/reference/import.html

## 第 19 章 PEP 420：namespace package 怎样拆开包

### 1. 本节位置

PEP 420 的标题是 `Implicit Namespace Packages`，目标版本是 Python 3.3。

它属于导入系统章节。它处理 package 的所有权问题：一个逻辑 package 可以由多个目录、多个 distribution、多个系统包共同提供。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 420 |
| Title | Implicit Namespace Packages |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

PEP 420 建立在 PEP 302 import hook 基础上，并影响后续 `importlib` 设计。

### 3. 术语

| 术语 | 含义 |
| --- | --- |
| regular package | 有 `__init__.py` 的传统 package |
| namespace package | 由导入系统隐式创建的 package |
| portion | namespace package 的一个组成目录或资源 |
| distribution | 可单独安装的一组模块 |

namespace package 的重点是 portion 可以分布在不同位置。

### 4. 旧方案

PEP 420 之前，常见方式是 `pkgutil.extend_path()`：

```python
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
```

setuptools 也提供 `pkg_resources.declare_namespace()`。

这些方案都需要在 `__init__.py` 中执行代码。多个 distribution 共同提供同一个 namespace 时，`__init__.py` 文件会变成冲突点。

### 5. PEP 420 的方案

namespace package 不包含 `__init__.py`。

导入系统扫描 parent path 时：

```text
找到 foo/__init__.py -> regular package
找到 foo.py 或扩展模块 -> module
找到 foo/ 目录但无 __init__.py -> 记录 portion，继续扫描
扫描结束后若记录到 portion -> 创建 namespace package
```

这种设计把 namespace package 的构造交给 import machinery。

### 6. __path__

namespace package 有 `__path__`。

它由导入系统维护，不需要手写列表。

```python
import acme.plugins

print(acme.plugins.__path__)
```

多个 portion 会共同出现在这个路径里。

### 7. 动态路径计算

PEP 420 要求 namespace package 的 `__path__` 能响应 parent path 的变化。

示例：

```python
sys.path.append("project3")
import acme.plugins.gamma
```

当新的 parent path 出现时，导入系统需要能发现新的 portion。

实现可以缓存，但必须检测 parent path 是否变化。

### 8. 和 regular package 的差异

| 项目 | regular package | namespace package |
| --- | --- | --- |
| `__init__.py` | 有 | 没有 |
| portion | 单一目录层级 | 可来自多个位置 |
| `__file__` | 通常有 | 通常没有 |
| 初始化代码 | 可写在 `__init__.py` | 不存在 |
| `__path__` | 包目录 | 导入系统维护的路径集合 |

namespace package 一旦创建，在 Python 层仍是 package，可以继续导入子模块。

### 9. 打包含义

PEP 420 对打包影响很大。

多个 distribution 可以共同提供：

```text
acme.auth
acme.payment
acme.analytics
```

它们共享 `acme` 这个 namespace，但不需要争抢 `acme/__init__.py`。

这特别适合插件生态和组织级命名空间。

### 10. 示例

文件：

```text
pep-book/examples/namespace_package_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/namespace_package_example.py
```

示例用临时目录创建两个 portion，并导入同一个 namespace 下的两个模块。

### 11. 工程结论

namespace package 适合多个独立发布单元共享命名空间。

不适合：

```text
普通业务包
需要包初始化代码的 package
靠省略 __init__.py 让结构看起来更短
```

使用 namespace package 时，应明确它服务于“分布式所有权”。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
一个包目录缺少 __init__.py 是错误还是 namespace package 设计
portion、distribution 和 namespace package 分别指什么
namespace package 的 __path__ 为什么可能来自多个位置
动态修改 parent path 后导入系统应如何发现新 portion
何时需要分布式所有权，何时普通 regular package 更清楚
```

### 13. 参考资料

- PEP 420: https://peps.python.org/pep-0420/
- Python import system: https://docs.python.org/3/reference/import.html

## 第 20 章 PEP 451：ModuleSpec 让导入过程有了对象

### 1. 本节位置

PEP 451 的标题是 `A ModuleSpec Type for the Import System`，目标版本是 Python 3.4。

它继续整理 PEP 302 之后的导入系统，把模块导入信息集中到 `ModuleSpec` 对象中。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 451 |
| Title | A ModuleSpec Type for the Import System |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.4 |

现代 `importlib` 代码基本围绕 spec、finder、loader 协作。

### 3. PEP 302 后的问题

PEP 302 把导入系统拆成 finder 和 loader。

但模块相关信息分散在多处：

```text
loader 持有部分加载信息
模块对象上有 __loader__、__file__、__path__
finder 和 loader 之间靠约定传递状态
```

PEP 451 引入 `ModuleSpec`，让 finder 返回一个完整导入描述。

### 4. ModuleSpec 包含什么

常见字段：

| 字段 | 含义 |
| --- | --- |
| `name` | 模块全名 |
| `loader` | 加载器 |
| `origin` | 模块来源 |
| `submodule_search_locations` | package 的子模块搜索位置 |
| `has_location` | 是否有可定位资源 |
| `cached` | 字节码缓存位置 |

查看：

```python
import importlib.util

spec = importlib.util.find_spec("json")
print(spec.name, spec.origin)
```

### 5. origin

PEP 451 将 origin 作为显式概念。

origin 描述模块来自哪里：

```text
built-in
frozen
文件路径
自定义 loader 解释的资源
```

它不必等同于文件系统路径。

### 6. location 语义

PEP 451 讨论的 location 是更具体的可定位资源；在 `ModuleSpec` 上，常见的判断入口是 `has_location` 以及相关的 `origin`、`cached` 等字段。

源码模块通常有文件路径，所以有 location。内置模块没有普通文件路径，但仍有 origin。

这个区分让 import 系统不再把 `__file__` 当万能来源字段。

### 7. __spec__

导入后的模块会有：

```python
module.__spec__
```

这让运行时可以追踪导入计划。

调试时可以检查：

```python
module.__spec__.origin
module.__spec__.loader
module.__spec__.submodule_search_locations
```

### 8. create_module 和 exec_module

PEP 451 配合现代 loader 协议：

```python
create_module(spec)
exec_module(module)
```

创建模块对象和执行模块代码被拆开。

这比旧 `load_module()` 更容易维护，因为 import machinery 可以统一设置模块属性和缓存行为。

### 9. package 和 namespace package

package 的 spec 会设置：

```python
submodule_search_locations
```

regular package、namespace package、自定义 package loader 都可以通过它描述子模块搜索位置。

这把 PEP 420 的 namespace package 和 PEP 302 的 hook 机制放进同一套对象模型。

### 10. 示例

文件：

```text
pep-book/examples/modulespec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/modulespec_example.py
```

示例展示 `find_spec()` 和用 spec 创建内存模块。

### 11. 工程结论

写普通应用时，不需要频繁操作 `ModuleSpec`。

遇到这些场景时要理解它：

```text
自定义 import hook
插件加载器
调试模块来源
处理 namespace package
分析打包工具行为
```

`ModuleSpec` 是 import 系统的计划对象。它让模块导入从隐式约定转向结构化数据。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
ModuleSpec 描述的是模块本身还是导入计划
origin、has_location、cached 和 __file__ 各自能说明什么
什么时候应该检查 module.__spec__ 而不是只看 __file__
create_module 和 exec_module 分别承担什么职责
submodule_search_locations 如何描述 package 和 namespace package
```

### 13. 参考资料

- PEP 451: https://peps.python.org/pep-0451/
- Python ModuleSpec: https://docs.python.org/3/library/importlib.html#importlib.machinery.ModuleSpec
- Python import system: https://docs.python.org/3/reference/import.html

## 第 21 章 PEP 393：灵活字符串表示

### 1. 本节问题

很多 Python 程序把字符串当成“字符序列”，这在语言层是对的。但解释器必须回答一个更具体的问题：这些字符在内存里到底用几个字节存？

PEP 393 的标题是 `Flexible String Representation`，目标版本是 Python 3.3。

它属于运行时章节。它不改变 Python 层 `str` API，却改变 CPython 存储 Unicode 字符串的方式。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 393 |
| Title | Flexible String Representation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

这是一篇理解 CPython 内存模型和 C API 的重要 PEP。

### 3. 背景

Unicode 字符范围很大。

如果每个字符都按 4 字节存储，ASCII-heavy 程序会浪费大量内存。

如果按 1 或 2 字节存储，又无法覆盖所有码点。

早期 narrow/wide build 让不同 Python 构建在内部表示上产生差异。PEP 393 通过按内容选择表示来统一模型。

### 4. 核心思路

字符串对象根据最大字符选择内部宽度：

| 字符范围 | 存储宽度 |
| --- | --- |
| ASCII | 1 字节 |
| Latin-1 非 ASCII | 1 字节 |
| BMP 中超出 Latin-1 的字符 | 2 字节 |
| 非 BMP 字符 | 4 字节 |

Python 层仍看到统一的 `str`。

### 5. 结构层级

PEP 393 定义：

```text
PyASCIIObject
PyCompactUnicodeObject
PyUnicodeObject
```

对象包含状态字段，例如：

```text
kind
compact
ascii
ready
```

这些字段给 CPython 判断内部表示和缓存状态。

### 6. compact unicode object

创建时知道长度和最大字符的字符串，可以使用 compact 布局。

字符数据紧跟对象头，减少额外指针和分配。

ASCII 字符串路径更短。Python 程序里大量标识符、属性名、模块名都能受益。

### 7. legacy object

PEP 393 保留 legacy object 以兼容旧 C API。

某些对象创建时未提供最大字符，先使用 `wstr`，之后在 `PyUnicode_READY` 时准备标准内部表示。

这体现了 PEP 的迁移策略：内部结构更新，但不能一次切断扩展生态。

### 8. UTF-8 表示

与 C 库交互经常需要 UTF-8。

PEP 393 鼓励以 UTF-8 作为向 C 代码暴露字符串的推荐方式。

字符串可按需计算 UTF-8 并缓存，避免所有字符串提前承担成本。

### 9. Python 层观察

Python 代码可以用 `sys.getsizeof()` 观察差异：

```python
import sys

for text in ["abc", "é", "汉", "🐍"]:
    print(len(text), sys.getsizeof(text))
```

具体数字依赖版本和平台。结论不要建立在某个固定字节数上。

### 10. 示例

文件：

```text
pep-book/examples/unicode_representation_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/unicode_representation_example.py
```

示例输出不同字符串的长度、最大码点和对象大小。

### 11. 工程结论

普通 Python 代码应遵守：

```text
字符数不等于字节数
I/O 边界显式 encode/decode
内存问题用真实数据测量
C 扩展使用现代 Unicode API
```

PEP 393 的设计让 Python 层保持简单，把表示选择留给运行时。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 Python 层的 str 可以统一，CPython 内部却要分多种宽度
为什么 narrow/wide build 差异会影响用户和扩展生态
为什么 len(s) 不能替代实际内存测量
什么时候只需要显式 encode/decode，什么时候才需要关心 Unicode C API
为什么运行时 PEP 的价值常常是把复杂度藏到稳定边界之后
```

### 13. 参考资料

- PEP 393: https://peps.python.org/pep-0393/
- Python Unicode C API: https://docs.python.org/3/c-api/unicode.html

## 第 22 章 PEP 492：async 和 await 成为语法

### 1. 本节问题

在 PEP 492 之前，Python 已经能用 generator 表达暂停和恢复。但同一个 `def` 既可能在生产数据，也可能在参与异步调度，读者和工具都要猜语义。

PEP 492 的标题是 `Coroutines with async and await syntax`，目标版本是 Python 3.5。

它是异步章节的起点。前面的生成器 PEP 解释了暂停和委托机制，PEP 492 将 coroutine 提升为独立语法。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 492 |
| Title | Coroutines with async and await syntax |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.5 |

`async`、`await` 在 Python 3.5、3.6 仍保留迁移空间，到 Python 3.7 成为正式关键字。

### 3. 背景

PEP 342 和 PEP 380 让 generator 可以参与协作式调度。

但 generator 有双重身份：

```text
可以产出序列
也可以作为 coroutine 使用
```

这让阅读和工具分析都变复杂。PEP 492 引入 native coroutine，让异步代码有独立语法标记。

### 4. async def

```python
async def fetch():
    return 42
```

调用 `fetch()` 不执行函数体，而是返回 coroutine object。

coroutine object 需要被 `await`，或交给事件循环运行。

这里要区分三层对象：

```text
coroutine object：调用 async def 得到的待推进计算
Task：事件循环中被调度执行的 coroutine
Future：表示将来完成的结果容器
```

调用 `async def` 不等于调度；`asyncio.create_task()` 或 `asyncio.gather()` 才会让多个 coroutine 进入事件循环并发推进。

### 5. await

```python
value = await fetch()
```

`await` 暂停当前 coroutine，等待 awaitable 完成并取得结果。

PEP 492 接受的 awaitable 包括：

```text
native coroutine object
types.coroutine() 标记的 generator-based coroutine
实现 __await__ 的对象
```

这样新旧 asyncio 代码可以迁移共存。

### 6. types.coroutine

`types.coroutine()` 用来标记 generator-based coroutine。

它不会把函数变成 native coroutine，而是设置兼容标记。

这为 `async def` 刚引入时的生态迁移提供桥。

### 7. async with

PEP 492 引入异步上下文管理：

```python
async with resource:
    ...
```

协议：

```text
__aenter__
__aexit__
```

这让进入和退出资源时都可以 await。

### 8. async for

异步迭代：

```python
async for item in stream:
    ...
```

协议：

```text
__aiter__
__anext__
```

它适合网络流、异步队列、分页接口等场景。

### 9. RuntimeWarning

native coroutine 若从未 await 就被回收，会触发 `RuntimeWarning`。

这用于捕获常见错误：

```python
fetch()
```

这行只创建 coroutine object，没有执行异步逻辑。

### 10. StopIteration

PEP 492 规定 `StopIteration` 不直接从 coroutine 中传播出来，会变成 `RuntimeError`。

这避免迭代控制异常污染 coroutine 语义。

### 11. 示例

文件：

```text
pep-book/examples/async_await_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_await_example.py
```

示例用 `asyncio.gather()` 并发等待两个 coroutine。

`gather()` 的返回结果按传入 awaitable 的顺序排列，不按完成先后排序。这个细节会影响日志和调试时对输出的判断。

### 12. 工程结论

`async/await` 适合 I/O 并发。

使用时要记住：

```text
async 不会让 CPU 计算自动并行
调用 async 函数只得到 coroutine object
异步 API 会向调用链上传染
忘记 await 是实际 bug
```

PEP 492 的意义是把异步边界写进语法。

### 13. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 generator-based coroutine 曾经可行，但读写边界不够清楚
为什么 async def 调用后只是得到 coroutine object
await 接受哪些 awaitable，以及这怎样帮助旧 asyncio 生态迁移
为什么 async with 和 async for 需要独立协议
为什么 async 是并发结构，不是 CPU 性能按钮
```

### 14. 参考资料

- PEP 492: https://peps.python.org/pep-0492/
- Python asyncio tasks: https://docs.python.org/3/library/asyncio-task.html

## 第 23 章 PEP 525/530：异步生成器与异步推导式

### 1. 本节问题

PEP 492 让 Python 有了 `await`，但只解决了“怎么等待”。真实程序还要回答另一个问题：异步数据从哪里来，又怎样被简洁地消费？

PEP 525 和 PEP 530 属于 PEP 492 之后的异步语法补完。

PEP 492 给 Python 增加 native coroutine、`await`、`async for` 和 `async with`。PEP 525 让异步代码可以写生成器。PEP 530 让异步代码可以写推导式。

### 2. 资料卡

| 字段 | PEP 525 | PEP 530 |
| --- | --- | --- |
| Title | Asynchronous Generators | Asynchronous Comprehensions |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Python-Version | 3.6 | 3.6 |

两份 PEP 都由 Yury Selivanov 编写，目标版本都是 Python 3.6。

### 3. PEP 525 的动机

异步迭代协议需要：

```text
__aiter__
__anext__
```

没有 async generator 时，异步数据生产者要写类。

```python
class Source:
    def __aiter__(self):
        return self

    async def __anext__(self):
        ...
```

这对简单数据流太重。同步代码可以用 generator 简化生产者，异步代码也需要同类能力。

### 4. async generator

```python
async def ticker(limit):
    for i in range(limit):
        yield i
```

`async def` 中出现 `yield`，函数成为 asynchronous generator function。

调用后返回 asynchronous generator object：

```python
agen = ticker(3)
```

它可以被 `async for` 消费：

```python
async for item in agen:
    ...
```

### 5. 协议

async generator object 支持：

| 成员 | 含义 |
| --- | --- |
| `__aiter__()` | 返回自身 |
| `__anext__()` | 返回 awaitable，推进一次迭代 |
| `asend(value)` | 向生成器发送值 |
| `athrow(exc)` | 向生成器抛异常 |
| `aclose()` | 异步关闭生成器 |

这些方法让 async generator 对齐同步 generator 的能力，同时适配 `await`。

### 6. return 限制

async generator 中不能写非空 `return`。

```python
async def bad():
    yield 1
    return 2
```

这是语法错误。

异步数据产出由 `yield` 表达，结束由 `StopAsyncIteration` 表达。

### 7. 清理与关闭

async generator 可以使用：

```python
try:
    yield item
finally:
    await cleanup()
```

清理逻辑可能需要 `await`。PEP 525 提供 `aclose()`，并让 event loop 可以通过 asyncgen hooks 和 `shutdown_asyncgens()` 管理未关闭生成器。

这解决了提前退出 `async for` 后资源释放的问题。

### 8. 没有 async yield from

PEP 525 没有引入异步版 `yield from`。

组合写法：

```python
async def forward(source):
    async for item in source:
        yield item
```

这避免给 async generator 增加一套复杂委托协议。

### 9. PEP 530 的动机

同步 Python 有推导式：

```python
[x for x in values if x > 0]
```

异步迭代也需要简短表达：

```python
async def collect(stream):
    return [x async for x in stream() if x > 0]
```

PEP 530 把 `async for` 带进 list、set、dict comprehension 和 generator expression。

### 10. await in comprehensions

PEP 530 还允许在推导式中写 `await`：

```python
async def collect_results(calls):
    return [await call() for call in calls]
```

这让一组 awaitable 的结果收集可以保持表达式形式。

注意这会按推导式求值顺序逐个 await，不等价于 `asyncio.gather()` 的并发收集。

### 11. 示例

文件：

```text
pep-book/examples/async_generator_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_generator_example.py
```

示例展示 async generator、异步推导式和显式 `aclose()`。

### 12. 工程结论

async generator 适合写异步数据流。

异步推导式适合短小转换和过滤。

遇到复杂资源管理、异常恢复、日志和重试时，显式 `async for` 往往更容易维护。

### 13. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候异步数据生产者应该写成 async generator
为什么 async generator 不能用非空 return 返回最终值
为什么提前退出 async for 时要关心 aclose 和资源清理
为什么 PEP 525 没有引入 async yield from
什么时候异步推导式清楚，什么时候显式 async for 更容易维护
```

### 14. 参考资料

- PEP 525: https://peps.python.org/pep-0525/
- PEP 530: https://peps.python.org/pep-0530/
- Python asynchronous iterators: https://docs.python.org/3/reference/datamodel.html#asynchronous-iterators

## 第 24 章 PEP 567：contextvars 和 async 上下文

### 1. 本节问题

很多框架都需要“当前请求”“当前 trace id”这类上下文。同步代码里，把它放进线程局部变量通常能工作；asyncio 让这个习惯失效，因为多个 task 可以共享同一个线程。

PEP 567 的标题是 `Context Variables`，目标版本是 Python 3.7。

它属于异步执行模型章节。它处理同一线程中多个 asyncio task 的上下文隔离问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 567 |
| Title | Context Variables |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.7 |

PEP 567 是 PEP 550 的简化版本，关注 async task，不处理 generator 上下文。

### 3. 问题背景

同步代码里，`threading.local()` 常用于存储当前上下文。

asyncio 中，多个 task 可以共享同一个 OS 线程。

```text
task A 设置 trace id
task A await
task B 设置 trace id
task A 恢复
```

线程局部变量无法区分 task A 和 task B。

最小化代码大致是：

```python
local = threading.local()

async def handle(name):
    local.request_id = name
    await asyncio.sleep(0)
    print(name, local.request_id)
```

两个 task 在同一线程里交替执行时，后设置的值可能覆盖先设置的值。`ContextVar` 要修的正是这个边界：变量名可以相同，值要跟着 task context 走。

### 4. ContextVar

定义：

```python
from contextvars import ContextVar

request_id = ContextVar("request_id")
```

设置：

```python
token = request_id.set("req-1")
```

读取：

```python
request_id.get()
```

恢复：

```python
request_id.reset(token)
```

`ContextVar` 是业务代码最常用的 API。

### 5. Token

`set()` 返回 `Token`。

token 记录这次设置前的状态，供 `reset()` 恢复。

中间件常见写法：

```python
token = request_id.set(current_id)
try:
    await app()
finally:
    request_id.reset(token)
```

这能处理嵌套设置。

### 6. 默认值

创建变量时可设默认值：

```python
locale = ContextVar("locale", default="zh-CN")
```

读取时也可传默认值：

```python
locale.get("en-US")
```

没有默认值且当前 context 未设置时，`get()` 抛 `LookupError`。

### 7. Context

`Context` 是 context variable 到值的映射。

复制当前上下文：

```python
import contextvars

ctx = contextvars.copy_context()
```

运行代码：

```python
ctx.run(function)
```

对业务代码而言，`Context` 通常由框架或调度器管理。

### 8. asyncio 策略

创建 asyncio task 时，当前 context 会被复制到新 task。

之后 task 内对 `ContextVar` 的修改隔离在自己的 context 中。

这让 request id、用户信息、trace id 等数据可以跟随异步调用链。

### 9. 被拒绝的方案

PEP 567 拒绝了几类方案：

```text
完全复制 threading.local 接口
用 unset 取代 token
让 Context 成为可变映射
让 Context 默认可 pickle
```

这些拒绝方案反映了设计重心：上下文修改应该有清晰入口，task 隔离要比 API 花哨更重要。

### 10. 示例

文件：

```text
pep-book/examples/contextvars_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/contextvars_example.py
```

示例并发运行两个 task，展示同一个 `ContextVar` 在不同 task 中持有不同值。

### 11. 工程结论

适合放入 `ContextVar`：

```text
trace id
request id
当前租户
语言环境
轻量诊断上下文
```

不适合放入：

```text
大型业务对象
核心依赖
隐式生命周期资源
```

contextvars 解决上下文传播，不应替代清晰的参数和依赖边界。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 threading.local 不能可靠区分同一线程里的不同 asyncio task
ContextVar、Token、Context 各自解决哪一层问题
为什么 reset(token) 比简单 unset 更适合嵌套调用
哪些请求上下文适合放进 ContextVar，哪些依赖仍应显式传递
为什么 contextvars 是上下文传播工具，不是隐藏参数系统
```

### 13. 参考资料

- PEP 567: https://peps.python.org/pep-0567/
- Python contextvars docs: https://docs.python.org/3/library/contextvars.html

## 第 25 章 PEP 703：可选 GIL 与 free-threaded Python

### 1. 本节问题

前面几节从 `async/await`、异步生成器和 `contextvars` 看 Python 如何组织并发代码。PEP 703 把问题推到更底层：如果 CPython 不再依赖一把全局解释器锁，并发能力和复杂度会怎样重新分配？

GIL 常被说成“限制 Python 多线程并行的锁”。这个说法没错，但容易把 PEP 703 读成一条性能新闻。

本节要换一个问题：GIL 原来替谁承担了复杂度？当它变成可选项，这些复杂度会被重新分配到哪里？

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 703 |
| Title | Making the Global Interpreter Lock Optional in CPython |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.13 |

截至 2026-07-13，free-threading 的现行行为应以 Python 官方文档和 PEP 779 为准。PEP 703 是历史设计记录，解释的是设计方向：Python 3.13 提供实验性 free-threaded 构建；Python 3.14 起进入官方支持但仍是可选构建，不是默认构建。具体运行状态、扩展模块行为和构建配置要查对应版本文档。

### 3. GIL 曾经简化了什么

如果一个系统里有一把全局锁，我们很容易只看见它挡路。

对 CPU 密集的 Python 多线程来说，GIL 的确限制了多个线程同时执行 Python 字节码。但在 CPython 的历史里，它也让很多内部假设变得简单：

```text
引用计数更新少了并发写压力
核心容器内部状态少了同时修改机会
C 扩展可以在持有 GIL 时直接操作 Python 对象
解释器内部全局结构不用处处面对多线程交错
```

所以 no-GIL 没有删掉复杂度，而是在移动复杂度。

### 4. 解释器接住的成本

CPython 对象生命周期高度依赖引用计数。

过去在 GIL 保护下，很多引用计数增减可以比较直接。free-threaded 构建里，多个线程可能同时接触同一个对象，引用计数就需要新的安全策略。

核心容器也会受到影响。`list`、`dict`、`set` 太常见，解释器不能假设同一时刻只有一个 Python 线程在操作相关内部状态。

不过这不等于我们可以依赖容器并发修改的稳定语义。官方文档把这些内部保护当成当前实现行为，而不是未来保证。共享状态能不用就不用，必须共享时仍然应该显式加锁或换成消息传递。

这部分成本落在解释器实现上：更细的同步、更复杂的对象管理、更谨慎的性能权衡。

### 5. 扩展生态接住的成本

Python 性能生态依赖大量扩展模块。

很多扩展历史上默认“持有 GIL 时操作 Python 对象是安全的”。free-threaded 构建会迫使扩展重新检查这些假设。

这会影响：

```text
C API 使用方式
对象生命周期管理
wheel 发布策略
兼容性标记
测试矩阵
```

这也是 PEP 703 选择 optional 的原因之一。生态不能靠一次版本发布同时完成迁移。

### 6. 应用项目接住的成本

应用开发者最关心性能，但需要先看的往往是共享状态。

过去某些多线程代码“看起来没问题”，可能只是因为 GIL 降低了并行交错的机会。free-threaded Python 让并行更真实，也让数据竞争更真实。

项目需要重新确认：

```text
哪些对象会被多个线程共享
哪些状态需要锁或队列保护
是否能用不可变数据减少共享
是否真的需要线程级并行
```

### 7. optional 的设计取舍

构建时会用到类似入口：

```bash
./configure --disable-gil
```

这不是普通性能开关。它会改变解释器并发假设，也会影响 ABI、包发布和依赖兼容。

这里要分清三层意思：

```text
解释器构建是否支持 free-threading
当前运行进程里的 GIL 是否真的处于禁用状态
导入的 C 扩展是否明确支持 free-threading
```

Python 文档提供了检查运行状态和构建配置的入口。free-threaded 构建仍可在运行时启用 GIL；导入未声明支持 free-threading 的 C 扩展时，也可能重新启用 GIL。这些边界会直接影响测试矩阵和依赖选择。

直接删除 GIL 的叙事更干脆，但 Python 生态承受不了这种切换。传统带 GIL 构建仍然简单、稳定、兼容性更好；free-threaded 构建提供新的并行能力和迁移路径。

PEP 703 的取舍在这里：让未来并行能力进入主线，但不假装迁移成本不存在。

### 8. 性能应该怎样判断

no-GIL 打开的是能力窗口，不是性能保证。

如果程序主要等待网络、磁盘或数据库，瓶颈可能不在 GIL。如果程序大量调用已经释放 GIL 的原生扩展，收益要测量。如果程序 CPU 密集、Python 层线程明显、共享状态设计清楚，free-threaded 构建才更值得评估。

### 9. 示例

文件：

```text
pep-book/examples/optional_gil_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/optional_gil_example.py
```

运行后重点观察：示例不会切换解释器构建模式，它只是检查当前解释器是否暴露 GIL 状态 API，并用线程跑一段 CPU 计算。

也就是说，这个示例不是 free-threaded 构建的性能验证。它在当前 `.venv-3.11` 下运行，只用于说明：运行时 GIL 状态需要显式检查；项目里的共享状态风险需要另行审查，不能从这个示例直接推出。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
程序瓶颈是否真的来自 GIL
依赖库是否支持 free-threaded 构建
共享状态是否有明确同步策略
发布和测试矩阵是否能承受双模式
继续使用带 GIL 构建是否更稳妥
```

### 11. 参考资料

- PEP 703: https://peps.python.org/pep-0703/
- PEP 779: https://peps.python.org/pep-0779/
- Python free-threading HOWTO: https://docs.python.org/3/howto/free-threading-python.html
- Python C API thread state docs: https://docs.python.org/3/c-api/threads.html

# 第四部分：类型系统的扩张

Python 的类型系统不是一次设计完成的。它从类型提示开始，逐步加入变量注解、Protocol、内建泛型、TypedDict、Union 语法、ParamSpec、可变长泛型、Self 和新的类型参数语法。读这一部分时，要同时看语言、类型检查器和规范迁移。

## 第 26 章 PEP 484：类型提示

### 1. 本节问题

前面我们看过运行时和并发模型。接下来进入类型系统：Python 仍然是动态语言，但大型项目需要让接口约定更容易被人和工具共同理解。

类型提示最容易被误解成运行时门禁。写了 `x: int`，Python 就会拒绝字符串。

先看一个反例：

```python
def add(x: int, y: int) -> int:
    return x + y


print(add("a", "b"))
```

普通运行时不会因为注解自动报错。这个事实能帮助我们把 PEP 484 放回正确位置：它没有把 Python 改造成强制静态类型语言，而是在标准化项目里的类型约定。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 484 |
| Title | Type Hints |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.5 |

PEP 484 是 Python 类型提示生态的基础。后续很多 typing PEP 都是在它提供的表达框架上继续扩展。

今天查具体 typing 规则时，应回到 Typing specification 和当前 Python 文档。PEP 484 更适合作为基础设计记录阅读。

### 3. 约定原来散在哪里

没有类型提示时，函数边界仍然有约定，只是散在不同地方：

```text
文档字符串
README
注释
变量命名
测试
调用示例
开发者记忆
```

小脚本可以靠上下文。公共库、多人项目、IDE 补全、重构和静态检查，需要更稳定的入口。

```python
def repeat(text: str, count: int) -> str:
    return text * count
```

这行注解不是运行时命令。它是协作信号。读代码的人、调用方和工具可以围绕同一套表达理解函数边界。

所以读 PEP 484 时要先放好边界：它是类型提示生态的基础设计记录，今天查具体规则应回到 Typing specification 和当前 Python 文档。后续 PEP 又继续改变了类型写法。

### 4. Any：给动态边界留出口

`Any` 表示这里暂时不约束具体类型：

```python
from typing import Any


def dump(value: Any) -> str:
    return repr(value)
```

它常出现在日志、调试、外部系统边界和迁移中的旧代码里。

这不是类型系统失败。它是渐进采用的前提。类型检查器遇到 `Any` 时，会在相关位置放宽检查。没有 `Any`，项目容易被迫在“全部精确”和“干脆不写”之间选择。

### 5. Union、Optional 与有限分叉

有些函数本来就允许多种输入，或者不总能返回有效值：

```python
from typing import Optional, Union


def parse(raw: str) -> Optional[int]:
    ...


def normalize(value: Union[str, bytes]) -> str:
    ...
```

现代 Python 可以写作 `int | None`、`str | bytes`，这是 PEP 604 之后的写法。但 PEP 484 的 `Optional` 和 `Union` 仍然是理解早期类型生态和旧代码的基础。

### 6. TypeVar：表达关系

有些类型信息描述的是几个位置之间的关系：

```python
from typing import TypeVar


T = TypeVar("T")


def first(items: list[T]) -> T:
    return items[0]
```

这里用的是现代 Python 写法。PEP 484 时代常见的是 `typing.List[T]`；内置集合支持 `list[T]` 是后续 PEP 585 带来的写法。

`T` 表达的是：列表元素是什么类型，返回值就是什么类型。

这种关系如果只写在文档里，很容易和代码漂移。写进签名后，检查器有机会发现调用方的误解。

### 7. Callable：函数值也有边界

Python 里函数经常作为值传递。只说“这里需要一个函数”不够，还要说明它接收什么、返回什么。

```python
from collections.abc import Callable


def run(task: Callable[[str], int], name: str) -> int:
    return task(name)
```

这里同样用了现代导入位置；PEP 484 原始材料里更常见的是 `typing.Callable`。

这对回调、装饰器、任务调度尤其重要。

### 8. stub 文件：类型信息不必绑死运行时代码

`.pyi` stub 文件允许库单独提供类型信息。

它适合：

```text
C 扩展
动态生成属性的库
需要兼容旧运行时代码的项目
第三方类型补充包
```

stub 说明 PEP 484 不只是应用代码风格建议。它是库、工具和用户之间的接口协议。

### 9. 类型提示也会伤害可读性

不写类型曾经很合理，现在也仍然在一些场景合理。动态代码探索快，边界不用过早固定。

类型提示的问题通常出在两种情况：只写注解但不检查，类型变成过期注释；把动态边界硬压成复杂表达，签名比实现还难读。

所以类型提示不是越多越好。它应该优先放在协作成本高的地方：公共 API、跨模块数据结构、容易误用的函数、需要工具辅助理解的边界。

### 10. 示例

文件：

```text
pep-book/examples/type_hints_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_hints_example.py
```

运行后重点观察：注解存在时，普通运行时仍按 Python 原有语义执行；类型信息主要服务读者、IDE、检查器和文档工具。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
类型提示是否在表达协作边界，而不是装饰代码
某个位置是否应该暂时使用 Any
泛型是否表达了真实的输入输出关系
复杂类型表达是否已经伤害可读性
是否需要配合类型检查器让注解保持可信
```

### 12. 参考资料

- PEP 484: https://peps.python.org/pep-0484/
- Python typing documentation: https://docs.python.org/3/library/typing.html
- Typing specification: https://typing.python.org/en/latest/spec/index.html

## 第 27 章 PEP 526：变量注解

### 1. 本节问题

PEP 484 把函数参数和返回值的类型约定写进注解，但变量仍常常躲在注释里。空列表、稍后赋值的属性、类变量和实例变量，都需要一个更稳定的表达位置。

PEP 526 的标题是 `Syntax for Variable Annotations`，目标版本是 Python 3.6。

它延续 PEP 484，把类型提示从函数参数和返回值扩展到变量、类变量和实例变量。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 526 |
| Title | Syntax for Variable Annotations |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.6 |

PEP 页面说明它是历史文档，当前规范应参考 typing specs 和 Python 文档。

### 3. type comment 的局限

PEP 484 支持：

```python
items = []  # type: List[int]
```

这种写法能服务类型检查器，但它仍是注释。

问题包括：

```text
编辑器高亮不一致
AST 不能直接表达
未初始化变量难写
普通注释和类型注释混在一起
运行时读取困难
```

PEP 526 将变量注解变成语法。

### 4. 基本语法

```python
count: int
names: list[str] = []
```

这里用了现代 Python 写法。PEP 526 目标版本是 Python 3.6，当时常见写法仍是 `typing.List[str]`；内置集合泛型来自后续 PEP 585。

三种写法在类型意义上对应：

```python
var = value  # type: annotation
var: annotation
var: annotation = value
```

变量注解不自动赋值。

### 5. 未初始化变量

模块中：

```python
x: int
print(x)
```

会抛 `NameError`。

函数中：

```python
def f():
    x: int
    print(x)
```

会抛 `UnboundLocalError`，因为注解使 `x` 成为局部变量。

### 6. __annotations__

模块级和类级的简单名字注解会写入 `__annotations__`。

```python
class User:
    name: str
    age: int = 0
```

```python
User.__annotations__
```

可看到字段到注解的映射。

局部变量注解不创建函数调用级别的 `__annotations__`。

### 7. ClassVar

```python
from typing import ClassVar


class Starship:
    damage: int
    stats: ClassVar[dict[str, int]] = {}
```

`ClassVar` 告诉类型检查器 `stats` 属于类，不应在实例上赋值。

运行时不会强制这一点。

### 8. 表达式注解

PEP 526 允许某些表达式目标：

```python
obj.x: int = 0
data["x"]: int = 0
```

但这些注解主要给类型检查器看。

只有模块和类作用域里的简单名字注解会进入 `__annotations__`。

按本书示例使用的 Python 3.11 普通语义，在没有启用 postponed annotations 时，模块和类作用域里的注解表达式会被求值。启用 `from __future__ import annotations` 或遇到不同版本的注解求值策略时，存储和求值行为会改变。工程上如果要消费注解，优先使用 `typing.get_type_hints()` 并查当前 typing 文档，不要手写解析 `__annotations__`。

### 9. 不允许的位置

不能写：

```python
global x: int
```

也不能在 tuple unpacking 里逐个标：

```python
name: str, age: int = row
```

推荐先声明，再解包：

```python
name: str
age: int
name, age = row
```

### 10. 示例

文件：

```text
pep-book/examples/variable_annotations_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variable_annotations_example.py
```

示例展示 `__annotations__`、`ClassVar` 和未初始化局部变量行为。

### 11. 工程结论

变量注解适合：

```text
空容器
稍后赋值
类属性
ClassVar 区分
stub 文件
```

不适合把所有局部变量都标满。

PEP 526 的价值在于给类型工具稳定语法，不在于引入变量声明制度。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
变量注解和赋值是不是两件事
什么时候空容器或稍后赋值需要显式变量注解
为什么局部变量注解会影响作用域判断
ClassVar 解决的是类变量和实例变量的哪条边界
什么时候应该用 get_type_hints 而不是直接消费 __annotations__
```

### 13. 参考资料

- PEP 526: https://peps.python.org/pep-0526/
- Typing specification: https://typing.python.org/en/latest/spec/index.html
- Python typing docs: https://docs.python.org/3/library/typing.html

## 第 28 章 PEP 544：Protocol 和结构化子类型

### 1. 本节问题

Python 很多接口不是靠继承成立的。一个对象能不能被传入，常常取决于它有没有需要的方法和属性。PEP 484 给了类型提示基础，但还没有把这种结构化 duck typing 标准化为 `Protocol`；PEP 544 的任务，是让类型检查器也看懂它。

PEP 544 的标题是 `Protocols: Structural subtyping (static duck typing)`，目标版本是 Python 3.8。

它补上 PEP 484 主要偏 nominal subtyping 的缺口，让类型系统能表达 Python 常见的 duck typing。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 544 |
| Title | Protocols: Structural subtyping (static duck typing) |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

Protocol 的主要目标是静态结构化子类型。

### 3. nominal subtyping

nominal 类型关系来自名字和继承：

```python
class FileResource(Resource):
    ...
```

类型检查器通过继承关系判断兼容性。

这种模式适合框架基类和共享实现。

### 4. structural subtyping

structural 类型关系来自成员结构。

如果一个对象有 `close() -> None`，它就能满足一个要求 `close()` 的协议。

```python
from typing import Protocol


class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

类不需要显式继承这个协议。

### 5. 基本写法

```python
from typing import Protocol


class SupportsClose(Protocol):
    def close(self) -> None:
        ...


def shutdown(resource: SupportsClose) -> None:
    resource.close()
```

任何拥有兼容 `close()` 方法的对象都能传入。

### 6. 协议属性

```python
from typing import Protocol


class HasName(Protocol):
    name: str
```

协议可以描述属性。

mutable attribute 的类型关系要保守，因为写入操作会影响类型安全。

### 7. 泛型 Protocol

```python
from typing import Protocol, TypeVar

T = TypeVar("T")


class Reader(Protocol[T]):
    def read(self) -> T:
        ...
```

泛型协议可以表达输入和输出之间的类型关系。

### 8. runtime_checkable

默认 Protocol 不用于运行时结构检查。

需要简单运行时检查时：

```python
from typing import Protocol, runtime_checkable


@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

`isinstance(obj, SupportsClose)` 只检查成员存在，不检查完整类型签名。

### 9. 非目标

PEP 544 明确不追求复杂运行时协议检查。

Protocol 也不想替代所有类和 ABC。

它的目标是给静态工具表达接口形状。

### 10. 示例

文件：

```text
pep-book/examples/protocol_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/protocol_example.py
```

示例展示隐式满足协议和 `runtime_checkable`。

### 11. 工程结论

适合 Protocol：

```text
插件接口
测试替身
第三方类适配
只依赖少数方法的函数参数
回调对象
```

不适合：

```text
需要共享实现
需要强运行时验证
方法很多的大接口
带有生命周期约束或默认实现的接口
```

Protocol 让类型检查器理解 Python 已经存在的 duck typing 风格。

PEP 544 是历史设计文档。Protocol 的当前静态规范看 typing specs，运行时对象和 `runtime_checkable` 行为看 Python 的 `typing.Protocol` 文档。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候函数参数只需要一个结构协议而不是基类
nominal subtyping 和 structural subtyping 分别看什么
Protocol 属性为什么要谨慎处理可变写入
runtime_checkable 能检查什么以及不能检查什么
什么时候 Protocol 会让接口更清楚，什么时候会制造过大的抽象
```

### 13. 参考资料

- PEP 544: https://peps.python.org/pep-0544/
- Typing Protocol spec: https://typing.python.org/en/latest/spec/protocol.html
- Python Protocol docs: https://docs.python.org/3/library/typing.html#typing.Protocol

## 第 29 章 PEP 585：内建集合也能写泛型

### 1. 本节问题

早期类型提示让我们在运行时写 `list`，在类型里写 `typing.List`。这种分裂不只是审美问题，它增加了导入、迁移和教学成本。

PEP 585 的标题是 `Type Hinting Generics In Standard Collections`，目标版本是 Python 3.9。

它让标准集合类型支持泛型参数，减少 `typing.List`、`typing.Dict` 这类旧别名的使用。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 585 |
| Title | Type Hinting Generics In Standard Collections |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.9 |

核心机制是 `__class_getitem__()`。

### 3. 旧写法

```python
from typing import Dict, List

names: List[str]
index: Dict[str, int]
```

这让运行时类型和类型标注名称分裂。

### 4. 新写法

```python
names: list[str]
index: dict[str, int]
```

这和 Python 用户日常使用的类型名字一致。

### 5. GenericAlias

```python
alias = list[str]
```

运行时得到 `types.GenericAlias`。

可以观察：

```python
alias.__origin__
alias.__args__
```

它保留类型参数，便于 introspection。

### 6. isinstance 边界

参数化泛型不能用于：

```python
isinstance(["a"], list[str])
```

这会抛 `TypeError`。

运行时只检查容器类型：

```python
isinstance(value, list)
```

元素类型仍由静态工具或专门校验代码处理。

### 7. 支持范围

PEP 585 覆盖：

```text
list
dict
tuple
set
frozenset
type
collections.deque
collections.abc.Iterable
collections.abc.Mapping
collections.abc.Callable
```

以及更多标准库集合和 ABC。

### 8. 旧别名迁移

从 Python 3.9 起，`typing.List` 等旧集合别名进入 deprecated 路径。

不会发运行时 `DeprecationWarning`。

类型检查器可以在目标版本为 3.9+ 时提醒。

deprecated 不等于今天不能用。库代码仍要看最低 Python 版本、类型检查器目标版本和用户兼容性。

### 9. 版本边界

应用项目若最低版本是 Python 3.9+，可以直接使用内置集合泛型。

库项目要看支持矩阵。

`from __future__ import annotations` 可以缓解注解求值问题，但不能让所有运行时类型表达式都在旧版本可用。

### 10. 示例

文件：

```text
pep-book/examples/builtin_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/builtin_generics_example.py
```

示例展示 `GenericAlias`、`__origin__`、`__args__` 和 `isinstance()` 限制。

### 11. 工程结论

Python 3.9+ 项目优先写：

```python
list[str]
dict[str, int]
tuple[int, ...]
```

旧版本项目继续使用 `typing.List` 等兼容写法。

PEP 585 让类型语法更接近 Python 本身。

PEP 585 是历史设计文档。今天查运行时细节，应看 Python 文档里的 `types.GenericAlias` 和 `__class_getitem__()` 相关说明。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候可以把 typing.List 迁移为 list[str]
为什么 list[str] 在运行时是 GenericAlias
为什么 list[str] 不能用于 isinstance
future annotations 能缓解什么，不能改变什么版本边界
库代码怎样根据最低 Python 版本选择写法
```

### 13. 参考资料

- PEP 585: https://peps.python.org/pep-0585/
- Python typing docs: https://docs.python.org/3/library/typing.html
- Python types docs: https://docs.python.org/3/library/types.html#types.GenericAlias
- Typing historical generics spec: https://typing.python.org/en/latest/spec/historical.html#generics-in-standard-collections

## 第 30 章 PEP 589：TypedDict

### 1. 本节问题

很多 JSON-like 字典不是随意的键值袋。它们有固定 key、每个 key 有自己的值类型，有些 key 还可能缺省。PEP 589 让这种形状能被类型检查器看见。

PEP 589 的标题是 `TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys`，目标版本是 Python 3.8。

它解决 JSON-like 字典的静态类型问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 589 |
| Title | TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

TypedDict 的运行时对象仍是普通 `dict`。

### 3. 基本模型

TypedDict 表达：

```text
固定字符串 key 集合
每个 key 的值类型
key 是否 required
```

示例：

```python
from typing import TypedDict


class Movie(TypedDict):
    name: str
    year: int
```

### 4. 类型检查

类型检查器应拒绝：

```python
movie["director"] = "Ridley Scott"
movie["year"] = "1982"
```

第一个是未知 key，第二个是值类型错误。

### 5. 运行时行为

```python
m = Movie(name="Blade Runner", year=1982)
type(m)
```

返回 `dict`。

TypedDict 不能用于普通 `isinstance()`。

### 6. total

默认所有 key required。

```python
class Movie(TypedDict):
    name: str
    year: int
```

可选 key：

```python
class PartialMovie(TypedDict, total=False):
    name: str
    year: int
```

PEP 589 时代通过 `total` 控制整组 key 的 required 状态。

后续 typing 规范加入了更细粒度的 `Required` 和 `NotRequired`。例如：

```python
from typing import Required, TypedDict


class MoviePatch(TypedDict, total=False):
    name: Required[str]
    year: int
```

这表示整体默认可以缺 key，但 `name` 必须存在。这个能力属于 PEP 589 之后的演进，当前细节应看 typing specs 和 Python 文档。

### 7. 继承

TypedDict 可以继承 TypedDict：

```python
class BookBasedMovie(Movie):
    based_on: str
```

不能混合继承普通类。

字段类型不能在子类型里随意改写。

### 8. 结构兼容

TypedDict 使用结构兼容。

但 value type 是 invariant，因为字典可变。

required 和 non-required key 之间也不能随便互换。

这些限制来自运行时安全：调用者可能删除 key、写入新值或通过结构子类型隐藏字段。

### 9. 和 dict 的关系

TypedDict 通常不兼容任意 `dict[str, T]`。

普通 dict 可以：

```text
clear()
添加任意 key
删除 required key
```

这会破坏 TypedDict 的固定结构。

当前 typing spec 对带 `extra_items` 的 TypedDict 还有更细的 `dict[str, VT]` 子类型例外。本节先保留日常工程判断：固定结构字典不要随便传给会任意改写普通 dict 的 API。

### 10. 示例

文件：

```text
pep-book/examples/typeddict_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/typeddict_example.py
```

示例展示 TypedDict 类型对象、普通 dict 运行时结果和 `__annotations__`。

### 11. 工程结论

适合 TypedDict：

```text
JSON payload
配置片段
事件数据
数据库行投影
外部 API 字典
```

不适合：

```text
需要方法的领域对象
运行时校验边界
key 高度动态的数据
```

TypedDict 是静态结构描述，不替代运行时 schema 校验。

如果数据需要构造逻辑、方法或不变量，dataclass 或普通类更合适；如果输入来自不可信边界，Pydantic、schema 校验或显式解析仍然不能省。

PEP 589 是历史设计文档。TypedDict 的当前规范，包括 Required、NotRequired 等后续能力，应以 typing specs 和 Python `typing.TypedDict` 文档为准。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候 dict 的 key 结构稳定到值得写 TypedDict
TypedDict 为什么运行时仍然只是普通 dict
total=False、Required、NotRequired 分别表达哪种 key 存在性
为什么 TypedDict 不能随便当作 dict[str, T] 传递
什么时候应该使用运行时 schema 校验而不是只靠 TypedDict
```

### 13. 参考资料

- PEP 589: https://peps.python.org/pep-0589/
- Typing TypedDict spec: https://typing.python.org/en/latest/spec/typeddict.html
- Python TypedDict docs: https://docs.python.org/3/library/typing.html#typing.TypedDict

## 第 31 章 PEP 604：Union 类型的 `|` 写法

### 1. 本节问题

PEP 484 让 Python 有了标准的 `Union` 和 `Optional`，但写法偏重。联合类型明明是在表达“几种可能之一”，代码却要先引入 `typing.Union`。

PEP 604 的标题是 `Allow writing union types as X | Y`，目标版本是 Python 3.10。

它属于类型语法改进。它把 `typing.Union[X, Y]` 写成 `X | Y`。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 604 |
| Title | Allow writing union types as X \| Y |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面说明当前文档应看 Python 的 Union Type 文档。

### 3. 旧写法

```python
from typing import Optional, Union

def parse(value: Union[int, str]) -> Optional[int]:
    ...
```

这能表达联合类型，但嵌套时很重。

### 4. 新写法

```python
def parse(value: int | str) -> int | None:
    ...
```

`X | Y` 等价于 `typing.Union[X, Y]`。

`T | None` 等价于 `typing.Optional[T]`。

### 5. 等价规则

```python
import typing

int | str == str | int
int | int == int
None | int == typing.Optional[int]
```

Union 的顺序不影响等价性。

### 6. 和 PEP 585 的组合

```python
list[int | str]
dict[str, int | None]
```

PEP 604 和 PEP 585 一起降低了 typing import 的噪音。

### 7. isinstance 和 issubclass

允许：

```python
isinstance("x", int | str)
issubclass(bool, int | float)
```

如果运行时真的要检查到 union 的某一项，那一项本身必须能用于 `isinstance()` 或 `issubclass()`。

不允许：

```python
isinstance(["x"], list[int])
isinstance(["x"], int | list[int])
```

参数化泛型仍不能做运行时实例检查。

这里有 short-circuit 例外：`isinstance(1, int | list[int])` 会先命中 `int` 并返回 `True`，不会继续检查后面的参数化泛型；`isinstance(["x"], int | list[int])` 才会走到 `list[int]` 并抛 `TypeError`。

### 8. metaclass 边界

如果 metaclass 自定义 `__or__`，可能影响 `C | int`。

这说明 `|` 是运行时运算符，虽然常用于类型标注。

### 9. 示例

文件：

```text
pep-book/examples/union_types_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/union_types_example.py
```

示例展示 union 等价性、`isinstance()` 支持和参数化泛型边界。

### 10. 工程结论

Python 3.10+ 项目可优先使用：

```python
T | None
str | bytes
list[str | int]
```

库代码需要考虑最低 Python 版本。

PEP 604 让类型表达更像普通 Python 表达式。

工程上依赖它的等价性和 `isinstance()` 支持即可，不要把判断建立在 `type(int | str)` 这类具体运行时表示上；这些表示细节会随 Python 文档演进。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候可以把 Union[X, Y] 改成 X | Y
为什么 T | None 等价于 Optional[T]
为什么 isinstance 可以接受 int | str 却不能接受 list[int]
最低 Python 版本是否允许直接使用 | 写法
metaclass 自定义 __or__ 会怎样影响少见边界
```

### 12. 参考资料

- PEP 604: https://peps.python.org/pep-0604/
- Python Union Type docs: https://docs.python.org/3/library/stdtypes.html#types-union

## 第 32 章 PEP 612：ParamSpec 和装饰器类型

### 1. 本节问题

装饰器常常声称自己只是“包一层”，但类型检查器看到的可能是一段丢失参数信息的新函数。PEP 612 要解决的是：高阶函数怎样保留被包装 callable 的参数形状。

PEP 612 的标题是 `Parameter Specification Variables`，目标版本是 Python 3.10。

它解决高阶函数和装饰器的参数类型转发问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 612 |
| Title | Parameter Specification Variables |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面提示当前规范应看 typing specs。

### 3. Callable 的限制

```python
Callable[[int, str], bool]
```

可以表达固定参数列表。

```python
Callable[..., R]
```

表示不检查参数。

装饰器常需要“保留原函数参数列表”，这两种都不够。

差异在这里：`Callable[..., R]` 下，装饰后的函数参数错误可能漏掉；`Callable[P, R]` 会把原函数参数列表带到返回的 callable 上，调用方仍会被检查。

### 4. ParamSpec

```python
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def trace(func: Callable[P, R]) -> Callable[P, R]:
    ...
```

`P` 表示 callable 的参数规范。

`R` 表示返回值类型。

### 5. P.args 和 P.kwargs

wrapper 内部：

```python
def trace(func: Callable[P, R]) -> Callable[P, R]:
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        return func(*args, **kwargs)
    return inner
```

`P.args` 和 `P.kwargs` 用于标注参数转发。

它们不应被当成普通类型使用。

### 6. Concatenate

`Concatenate` 表达参数列表前缀。

```python
class Request:
    ...


Callable[Concatenate[Request, P], R]
```

表示 callable 第一个参数是 `Request`，后面接参数列表 `P`。

这适合依赖注入装饰器。

它主要处理前缀参数，不是任意位置增删参数的通用签名编辑器。

### 7. 使用位置

ParamSpec 主要出现在：

```text
Callable[P, R]
Callable[Concatenate[X, P], R]
*args: P.args
**kwargs: P.kwargs
```

不能像普通类型变量一样随便放进 `list[P]`。

### 8. 示例

文件：

```text
pep-book/examples/paramspec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/paramspec_example.py
```

示例展示透明装饰器保留调用方式。

### 9. 工程结论

适合 ParamSpec：

```text
透明装饰器
日志、重试、计时 wrapper
参数转发高阶函数
依赖注入装饰器
```

运行时保留签名还需要 `functools.wraps` 或框架级签名处理。

ParamSpec 解决的是静态类型关系。

签名保留效果，需要用 mypy、pyright 这类型检查器观察错误提示。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
Callable[..., R] 什么时候太松
ParamSpec 表达的是参数列表而不是普通类型值
P.args 和 P.kwargs 只能在哪类 wrapper 场景里使用
Concatenate 适合表达哪种参数注入或剥离
什么时候 callback Protocol 比 ParamSpec 更清楚
```

### 11. 参考资料

- PEP 612: https://peps.python.org/pep-0612/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python ParamSpec docs: https://docs.python.org/3/library/typing.html#typing.ParamSpec

## 第 33 章 PEP 646：可变长泛型

### 1. 本节问题

普通 `TypeVar` 只能代表一个类型参数。数组形状、张量维度和 schema 这类问题，经常需要表达“一组数量可变的类型参数”。

PEP 646 的标题是 `Variadic Generics`，目标版本是 Python 3.11。

它扩展了泛型系统，让类型参数可以是一组长度可变的参数。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 646 |
| Title | Variadic Generics |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

它主要服务库作者和复杂类型建模。

### 3. 普通 TypeVar 的限制

```python
T = TypeVar("T")
```

普通 TypeVar 代表一个类型参数。

数组形状这类场景可能需要：

```python
Array[Height, Width]
Array[Batch, Height, Width]
```

参数数量不固定。

### 4. TypeVarTuple

```python
from typing import TypeVarTuple

Shape = TypeVarTuple("Shape")
```

`Shape` 代表一组类型变量。

### 5. Unpack

```python
from typing import Generic, TypeVarTuple, Unpack

Shape = TypeVarTuple("Shape")


class Array(Generic[Unpack[Shape]]):
    ...
```

`Unpack[Shape]` 将类型变量元组展开。

### 6. 和 tuple 的差异

`tuple[int, str]` 表示一个 tuple 值的结构。

`TypeVarTuple` 表示泛型参数列表的结构。

它工作在类型参数层面。

### 7. 限制

PEP 646 对使用位置保持保守。

同一类型参数列表最多只能有一个 `TypeVarTuple`，使用时必须 unpack；否则类型检查器无法判断参数该如何分配。

`TypeVarTuple` 也不是普通 TypeVar 的直接替代品。

### 8. gradual typing

未参数化的 variadic generic 可以和已参数化版本共存。

这让复杂泛型库能逐步迁移，不要求用户一次写全所有形状参数。

### 9. 示例

文件：

```text
pep-book/examples/variadic_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variadic_generics_example.py
```

示例展示 `TypeVarTuple`、`Unpack` 和参数化泛型的运行时元信息。

### 10. 工程结论

适合：

```text
数组和张量库
维度安全 API
schema 类型建模
高阶泛型库
```

多数应用层代码只需要读懂，不需要频繁编写。

PEP 646 是历史设计文档。TypeVarTuple 和 Unpack 的当前规则，应以 typing specs 和 Python `typing` 文档为准。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
普通 TypeVar 和 TypeVarTuple 分别表达什么
Unpack[Shape] 或 *Shape 是在展开哪一层类型参数
为什么同一类型参数列表最多只能有一个 TypeVarTuple
哪些库作者场景真的需要 variadic generics
业务代码什么时候只需要读懂而不需要自己编写
```

### 12. 参考资料

- PEP 646: https://peps.python.org/pep-0646/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python TypeVarTuple docs: https://docs.python.org/3/library/typing.html#typing.TypeVarTuple

## 第 34 章 PEP 673：Self 类型

### 1. 本节问题

很多 API 会返回 `self`，尤其是 builder 和 fluent API。麻烦的是：子类调用基类方法后，类型检查器是否还能知道它仍然是那个子类。

PEP 673 的标题是 `Self Type`，目标版本是 Python 3.11。

它让返回当前实例类型的 API 不再需要手写 bound TypeVar。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 673 |
| Title | Self Type |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

`Self` 位于 `typing` 模块。

### 3. 旧写法

```python
from typing import TypeVar

SelfShape = TypeVar("SelfShape", bound="Shape")


class Shape:
    def set_scale(self: SelfShape, scale: float) -> SelfShape:
        ...
```

这种写法能保留子类类型，但很重。

### 4. Self 写法

```python
from typing import Self


class Shape:
    def set_scale(self, scale: float) -> Self:
        self.scale = scale
        return self
```

`Self` 等价于绑定到当前类的 TypeVar。

### 5. fluent API

```python
class Circle(Shape):
    def set_radius(self, radius: float) -> Self:
        self.radius = radius
        return self
```

`Circle().set_scale(2.0)` 之后仍应被视作 `Circle`。

这让链式调用保持精确类型。

### 6. classmethod

```python
class Shape:
    def __init__(self, scale: float) -> None:
        self.scale = scale

    @classmethod
    def from_config(cls, config: dict[str, float]) -> Self:
        return cls(config["scale"])
```

`Circle.from_config()` 应返回 `Circle`。

Self 比 `cls: type[SelfT]` 写法更直观。

### 7. 参数和属性

```python
class Shape:
    def same_scale(self, other: Self) -> bool:
        ...
```

```python
class Node:
    next: Self | None
```

这些写法表达接收者的同一具体类型约束。如果方法只是接受任意 `Shape`，就不要写 `other: Self`；`Circle().same_scale(Shape(...))` 应该被类型检查器拒绝。

### 8. 无效位置

`Self` 只能在类上下文中使用。

不适合：

```text
类外函数
staticmethod
metaclass
Self[int]
类型别名里裸用 Self
```

需要这些形态时，用显式类型或 TypeVar。

### 9. 示例

文件：

```text
pep-book/examples/self_type_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/self_type_example.py
```

示例展示链式 API 和 classmethod 工厂。

### 10. 工程结论

适合 Self：

```text
builder
fluent API
返回 self 的 mutator
classmethod 工厂
自引用结构
```

如果方法返回固定基类或另一个类，不要标成 `Self`。

PEP 673 是历史设计文档。Self 的当前规范看 typing specs，运行时入口看 Python 的 `typing.Self` 文档。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候返回值应该标成 Self
Self 和 bound TypeVar 解决的是同一类什么问题
classmethod 工厂为什么适合 Self
参数或属性里的 Self 是否真的要求接收者的同一具体类型
什么时候返回固定基类或另一个类就不该用 Self
```

### 12. 参考资料

- PEP 673: https://peps.python.org/pep-0673/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python Self docs: https://docs.python.org/3/library/typing.html#typing.Self

## 第 35 章 PEP 695：类型参数语法

### 1. 本节问题

旧式泛型写法先在模块里造 `TypeVar`，再在函数、类或别名里引用它。类型参数明明属于声明本身，却常常散落在声明之外。

PEP 695 的标题是 `Type Parameter Syntax`，目标版本是 Python 3.12。

它是本书类型系统部分的收尾章节。前面几节已经讨论了 `ParamSpec`、`TypeVarTuple` 和旧式 `TypeVar` 的写法，PEP 695 把类型参数声明放进函数、类和类型别名现场。`Union` 和 `Self` 仍是各自独立的类型表达能力，不属于 PEP 695 的类型参数列表。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 695 |
| Title | Type Parameter Syntax |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.12 |

PEP 695 页面说明它是历史文档。现行类型规范要看 typing spec 和 Python 文档。

### 3. 旧泛型声明

PEP 695 之前，泛型函数和类通常依赖 `TypeVar`：

```python
from typing import Generic, TypeVar

T = TypeVar("T")


def first(items: list[T]) -> T:
    return items[0]


class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
```

这套写法能表达泛型，但 `T` 的声明离使用点较远。读代码时要在模块顶部、函数签名和类继承列表之间跳转。

### 4. 新类型参数列表

PEP 695 允许把类型参数写在名称后：

```python
def first[T](items: list[T]) -> T:
    return items[0]
```

类也一样：

```python
class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value
```

类型参数属于当前声明。这个作用域变化能减少旧式 `TypeVar` 在模块级别扩散的问题。

### 5. type 语句

PEP 695 引入 `type` 语句：

```python
type JsonObject = dict[str, object]
type Response[T] = dict[str, T] | list[T]
```

这里的 `type` 是软关键字。类型别名在运行时对应 `typing.TypeAliasType`，值采用惰性求值。

这个设计让“类型别名”从约定变成语法结构。工具不再需要靠上下文猜测某个赋值是不是类型别名。

惰性求值发生在别名的 `__value__` 被访问时，不是说普通变量赋值也会惰性执行。

### 6. 上界和约束

上界写法：

```python
class TextBox[T: str]:
    ...
```

约束写法：

```python
class AnyStrBox[T: (str, bytes)]:
    ...
```

它们对应旧式 `TypeVar("T", bound=str)` 和 `TypeVar("T", str, bytes)`。

bound 是上界，表示 T 必须是某个类型的子类型；constraints 是若干候选中的一个，不是“任意子类型都可以”。

### 7. 高级类型参数

`TypeVarTuple` 使用 `*`：

```python
class Array[*Shape]:
    ...
```

`ParamSpec` 使用 `**`：

```python
from collections.abc import Callable


def add_logging[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    ...
```

PEP 695 没有抹掉这些高级概念。它给它们提供了统一入口。

### 8. 不要混用 Generic

使用新语法后：

```python
class Box[T]:
    ...
```

不要再写：

```python
class Box[T](Generic[T]):
    ...
```

PEP 695 规定这种混用会产生运行时错误。

### 9. 迁移策略

Python 3.12 之前不能解析 PEP 695 语法。多版本库需要继续使用旧写法，或在只给类型检查器读取的 stub 文件中尝试新语法。

Python 3.12 及以后，新代码可以优先写类型参数列表。迁移旧代码时要同步检查：

```text
运行时 Python 版本
类型检查器版本
CI 矩阵
打包声明里的 Requires-Python
公开泛型 API 的方差行为
```

旧式 `TypeVar(..., covariant=True)` 或 `contravariant=True` 依赖显式方差时，不能机械替换成新语法；新语法会使用方差推断，必须跑类型检查器和下游兼容测试。

### 10. 示例

文件：

```text
pep-book/examples/type_parameter_syntax_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_parameter_syntax_example.py
```

示例在 Python 3.11 下展示代码片段，在 Python 3.12 及以后会尝试编译 PEP 695 语法。

### 11. 工程结论

PEP 695 改善的是泛型声明的局部性。类型参数写在声明位置，读者不用先扫描模块级 `TypeVar`。`type` 语句让类型别名成为清晰语法节点。对于已经采用类型检查的大型项目，这能减少很多类型层面的噪声。

具体说，读者不必先到模块顶部找 `T = TypeVar("T")`，工具也能直接识别 `type Response[T] = ...` 是类型别名。

### 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候类型参数应该写进声明现场
新语法和旧式 TypeVar/Generic 写法能否混用
type 语句和普通赋值别名有什么区别
Python 3.12 版本边界会怎样影响库代码迁移
类型检查器版本、CI 版本和 Requires-Python 是否已经对齐
```

### 13. 参考资料

- PEP 695: https://peps.python.org/pep-0695/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Typing aliases spec: https://typing.python.org/en/latest/spec/aliases.html
- Python type parameter lists: https://docs.python.org/3/reference/compound_stmts.html#type-params
- Python type statement: https://docs.python.org/3/reference/simple_stmts.html#the-type-statement
- Python TypeAliasType docs: https://docs.python.org/3/library/typing.html#typing.TypeAliasType

# 第五部分：打包、构建与项目元数据

打包主题容易让人烦躁，因为它不像语法那样马上可见。可是一个 Python 项目怎样声明环境、怎样构建 wheel、怎样写依赖、怎样暴露元数据、怎样做 editable install，都会影响库作者和使用者的日常体验。这一部分把这些规则放到同一张图里看。

## 第 36 章 PEP 405：venv 和项目环境

### 1. 本节问题

Python 项目里最容易失控的，往往是解释器环境：哪个项目装了哪个包，哪个脚本到底用的是哪个 Python。

PEP 405 的标题是 `Python Virtual Environments`，目标版本是 Python 3.3。

从本节开始，书稿进入“打包、依赖与项目结构”部分。venv 是这部分最底层的一块：先有可隔离的解释器环境，后面的 wheel、版本约束、构建后端才有稳定落点。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 405 |
| Title | Python Virtual Environments |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

用户入口：

```bash
python -m venv .venv
```

### 3. pyvenv.cfg

PEP 405 定义了虚拟环境识别方式。解释器启动时，会在可执行文件旁边或上一级目录查找 `pyvenv.cfg`。

典型内容：

```text
home = /path/to/base/python
include-system-site-packages = false
version = 3.11.13
```

`home` 指向基础 Python 安装。解释器据此区分虚拟环境和基础环境。

### 4. prefix 与 base_prefix

虚拟环境中：

```python
import sys

print(sys.prefix)
print(sys.base_prefix)
```

`sys.prefix` 指向 venv，`sys.base_prefix` 指向基础解释器。

判断是否在 venv 中：

```python
in_venv = sys.prefix != sys.base_prefix
```

这个判断常用于调试、工具输出和环境诊断。

### 5. 路径拆分

PEP 405 的布局规则可以概括为：

```text
stdlib：基础 Python
headers：基础 Python
site-packages：虚拟环境
```

这样做能避免复制完整标准库，又能保持项目依赖隔离。

一个很小的虚拟环境可以只包含：

```text
Python 可执行文件或符号链接
pyvenv.cfg
site-packages
激活脚本
```

### 6. activation 的角色

激活脚本主要修改 shell 环境：

```bash
source .venv/bin/activate
```

它会把 `.venv/bin` 放到 `PATH` 前面。脚本运行时，也可以直接调用解释器：

```bash
.venv/bin/python -m pip install packaging
.venv/bin/python app.py
```

自动化场景建议使用显式路径，少依赖 shell 当前状态。

### 7. system site packages

默认情况下，venv 不读取系统 `site-packages`。

如果配置：

```text
include-system-site-packages = true
```

系统包路径会被加入搜索路径，但虚拟环境自己的包优先。

工程项目通常保持默认隔离。打开该选项前，应确认系统包是受控输入。

### 8. 多版本环境

本项目允许在当前目录安装需要的 Python 版本，并通过 venv 切换版本。

示例：

```bash
python3.11 -m venv .venv-3.11
python3.12 -m venv .venv-3.12
```

调用时指定解释器：

```bash
.venv-3.11/bin/python -V
.venv-3.12/bin/python -V
```

这比只依赖 `python` 命令更容易复现。

### 9. 示例

文件：

```text
pep-book/examples/venv_layout_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/venv_layout_example.py
```

示例只读取当前环境信息。

### 10. 工程结论

PEP 405 让虚拟环境成为标准库的一部分。它通过 `pyvenv.cfg` 和 `sys.prefix` 规则定义解释器身份，通过独立 `site-packages` 隔离项目依赖。理解这套布局后，可以用脚本可靠地创建、检测和切换环境。

PEP 405 是标准库 venv 的设计来源；当前互操作细节应同时看 Python `venv` 文档和 PyPA 的 Python Virtual Environments 规范。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
当前解释器是否运行在虚拟环境里
pyvenv.cfg、sys.prefix、sys.base_prefix 分别说明什么
激活脚本和直接调用 .venv/bin/python 的差别
什么时候应该保持系统 site-packages 隔离
多 Python 版本项目为什么要显式指定解释器路径
```

### 12. 参考资料

- PEP 405: https://peps.python.org/pep-0405/
- Python venv docs: https://docs.python.org/3/library/venv.html
- PyPA Python Virtual Environments: https://packaging.python.org/en/latest/specifications/virtual-environments/

## 第 37 章 PEP 427：wheel 格式

### 1. 本节问题

源码包回答“怎样构建”，wheel 回答“构建完成后怎样安装”。把这两件事分开，pip 才能在很多场景里跳过本地构建。

PEP 427 的标题是 `The Wheel Binary Package Format 1.0`。

本节讨论 Python 的安装产物。源码包回答“如何从源码构建”，wheel 回答“安装器拿到构建产物后如何安装”。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 427 |
| Title | The Wheel Binary Package Format 1.0 |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

wheel 文件扩展名是 `.whl`，物理格式是 ZIP。

### 3. 文件名结构

示例：

```text
demo_pkg-0.1.0-py3-none-any.whl
```

基本信息：

```text
demo_pkg：项目名
0.1.0：版本
py3：Python 标签
none：ABI 标签
any：平台标签
```

安装器可以用标签判断兼容性。

### 4. .dist-info

wheel 中必须包含 `.dist-info` 目录。常见文件：

```text
METADATA
WHEEL
RECORD
```

`METADATA` 保存项目元数据。`WHEEL` 保存 wheel 格式信息和标签。`RECORD` 保存文件清单、哈希和大小。

PEP 427 要求安装器校验 `RECORD` 中带哈希的文件。

### 5. 安装过程

PEP 427 把安装分为两个概念阶段：

```text
unpack：解包 wheel
spread：把文件分发到目标位置
```

wheel 内部结构接近安装后的布局，但安装器仍要处理脚本入口、数据文件、路径记录等细节。

### 6. 不包含什么

wheel 不要求包含：

```text
setup.py
setup.cfg
.pyc
```

这点很重要。wheel 是构建后的安装格式，不是源码构建配方。

### 7. wheel 与 egg

PEP 427 对比了 wheel 和 egg。

wheel 面向安装，egg 更偏向可导入格式。虽然部分纯 Python wheel 可以被 ZIP import 机制读取，但 PEP 不建议把 wheel 当运行时导入容器。

### 8. 工程影响

有 wheel 时，安装器可以跳过本地构建。纯 Python 包收益是速度和元数据一致性。带 C 扩展的包收益更大：用户机器不必具备完整编译环境。

维护项目时，应关注：

```text
能否构建 wheel
wheel 标签是否准确
METADATA 是否包含正确依赖
RECORD 是否完整
```

### 9. 示例

文件：

```text
pep-book/examples/wheel_inspection_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/wheel_inspection_example.py
```

示例会生成一个临时 wheel 并读取内部结构。

### 10. 工程结论

PEP 427 标准化了 Python 的安装产物。wheel 用文件名标签表达兼容性，用 `.dist-info` 保存元数据，用 `RECORD` 支持完整性校验。理解 wheel，可以更准确地拆分构建问题和安装问题。

PEP 427 是历史设计文档。wheel 格式的当前规范，应以 PyPA 的 Binary distribution format 为准。

例如 license 文件在 wheel 内的放置、部分签名文件的历史处理、name/version 规范化等细节，都应回到当前 PyPA 规范确认。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
wheel 为什么是安装格式而不是源码格式
文件名标签如何表达 Python、ABI 和平台兼容性
.dist-info、METADATA、WHEEL、RECORD 各自承担什么信息
为什么有 wheel 时安装器常能跳过本地构建
什么时候应回到 PyPA Binary distribution format 查当前细节
```

### 12. 参考资料

- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/

## 第 38 章 PEP 440/508：版本号与依赖说明

### 1. 本节问题

一行依赖声明看起来像字符串，其实里面有版本排序、约束求值、extras 和环境条件。工具只有读懂这门小语言，才能做稳定解析。

本节合读 PEP 440 和 PEP 508。

PEP 440 定义版本号和版本约束。PEP 508 定义依赖声明语法。二者共同支撑 `pyproject.toml`、`requirements.txt`、构建后端和依赖解析器。

### 2. 资料卡

| 字段 | PEP 440 | PEP 508 |
| --- | --- | --- |
| Title | Version Identification and Dependency Specification | Dependency specification for Python Software Packages |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 508 页面提示：它是历史文档，当前规范在 packaging.python.org 的 Dependency specifiers 页面。

### 3. PEP 440 解决什么

版本号不能按普通字符串处理。

```text
1.10
1.2
1.2.post1
1.2rc1
```

PEP 440 给版本标识符、排序规则和约束表达式一套统一语义。

常见约束：

```text
>=1.2
>=1.2,<2
~=1.4
==1.4.*
!=1.4.5
```

`~=` 表示兼容版本约束。`==1.4.*` 表示前缀匹配。`===` 是任意相等比较，使用场景很窄。

更精确地说，`~=1.4` 近似 `>=1.4, ==1.*`，`~=1.4.5` 近似 `>=1.4.5, ==1.4.*`。

### 4. 预发布、后发布、本地版本

PEP 440 也覆盖：

```text
1.0a1
1.0b1
1.0rc1
1.0.post1
1.0.dev1
1.0+local
```

这些版本形态会影响依赖解析。比如预发布版本是否参与候选集，取决于约束和工具策略。

PEP 440 与 SemVer 可部分对齐，但 SemVer 的 `1.0.0-alpha` 和 `1.0.0+build` 不能直接当作 PEP 440 公共版本。

### 5. PEP 508 解决什么

PEP 508 定义依赖声明这一整行：

```text
requests[security,tests] >= 2.8.1, == 2.8.* ; python_version < "3.12"
```

拆开看：

```text
requests：分发包名
security,tests：extras
>= 2.8.1, == 2.8.*：版本约束
python_version < "3.12"：环境标记
```

依赖声明必须包含分发包名。extras 用于选择可选依赖组。

### 6. URL 依赖

PEP 508 支持：

```text
pip @ https://github.com/pypa/pip/archive/main.zip
```

URL 依赖适合内部项目、临时验证或受控环境。公共库需要谨慎，因为它会把解析、缓存、审计和镜像策略变得复杂。

### 7. 环境标记

marker 是布尔表达式：

```text
python_version >= "3.11"
sys_platform == "linux"
platform_machine == "x86_64"
```

当 marker 求值为 false 时，工具可以忽略这条依赖。未知变量应报错，避免拼写错误被静默吞掉。

`extra` 是特殊上下文变量，主要在项目元数据的 optional dependencies 等场景里由工具定义；不应把它当成 `python_version` 或 `sys_platform` 这样的普通环境字段随处使用。

### 8. 工程写法

库项目常见写法：

```text
requests>=2.31,<3
typing-extensions>=4.12; python_version < "3.12"
uvloop>=0.19; sys_platform != "win32"
```

应用项目可以通过锁文件固定完整依赖图。库项目应尽量表达兼容范围，给下游解析器留下选择空间。

### 9. 示例

文件：

```text
pep-book/examples/version_dependency_specifier_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/version_dependency_specifier_example.py
```

示例使用 `packaging` 解析版本、specifier、requirement 和 marker。

### 10. 工程结论

PEP 440 提供版本排序与匹配规则。PEP 508 提供依赖项语法。二者合在一起，让依赖声明能被工具可靠解析、比较和求值。工程上写清版本范围与环境条件，能显著减少跨平台安装问题。

PEP 440 和 PEP 508 都应当当作历史设计文档来读。版本和依赖声明的当前规范，以 PyPA 的 Version specifiers 和 Dependency specifiers 为准。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
版本号为什么不能按普通字符串排序
~=、==前缀匹配、!=、预发布和本地版本分别影响什么
一条 PEP 508 依赖行如何拆出名称、extras、specifier、URL 和 marker
库项目和应用项目在版本范围与锁文件上的取舍
什么时候要回到 PyPA Version/Dependency specifiers 查当前规则
```

### 12. 参考资料

- PEP 440: https://peps.python.org/pep-0440/
- PEP 508: https://peps.python.org/pep-0508/
- PyPA Version specifiers: https://packaging.python.org/en/latest/specifications/version-specifiers/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/

## 第 39 章 PEP 517/518：构建后端和 pyproject.toml

### 1. 本节问题

前面几节已经讨论了 wheel、版本约束和依赖声明。到了构建阶段，问题换了一层：安装工具拿到一个源码目录后，怎样知道该先准备哪些构建依赖，又该调用哪个构建系统？

本节的主问题是：Python 打包生态怎样从可执行的 `setup.py` 入口，走向 frontend/backend 分工明确的构建协议？

### 2. 旧入口为什么会绕成圈

想象一个源码包还没有 wheel，pip 必须先构建它。

可构建它本身又可能需要 setuptools、wheel、Cython，甚至某个项目自己的构建后端。问题就卡在这里：pip 要怎么知道这些构建依赖？

老路通常绕到 `setup.py`。工具执行它，试图从里面拿到构建信息。

这条路有一个鸡生蛋问题。执行 `setup.py` 可能就需要先安装构建依赖；但我们正是为了知道构建依赖才去执行它。

### 3. PEP 518：先把构建依赖放到静态位置

PEP 518 先把这个问题拆出来：项目需要一个静态位置，提前声明最小构建需求。

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
```

这段 TOML 的价值不在字段多漂亮，而在它可以先读。

这里的 `wheel` 只是示例依赖，不是所有现代 setuptools 项目都必须显式写它。重点是：构建依赖被放到了工具能提前读取的位置。

frontend 不必先执行项目代码，就能知道要创建什么构建环境，先安装哪些构建依赖。

这里的 frontend 是用户直接调用的工具，比如 pip 或 build。它负责准备环境、装依赖、调用构建接口。

### 4. PEP 517：把构建后端标准化

只知道依赖还不够。Python 生态里不只有 setuptools。flit、hatchling、poetry-core 都可能成为构建实现。

PEP 517 接着把“谁来构建”写进同一个表。

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

build backend 是生成 wheel 或 sdist 的实现。frontend 不需要理解每个 backend 的内部配置，只要按标准 hook 调用它。

常见 hook 长这样：

```python
def get_requires_for_build_wheel(config_settings=None):
    ...


def get_requires_for_build_sdist(config_settings=None):
    ...


def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    ...


def build_sdist(sdist_directory, config_settings=None):
    ...


def prepare_metadata_for_build_wheel(metadata_directory, config_settings=None):
    ...
```

`get_requires_for_build_wheel` 和 `get_requires_for_build_sdist` 允许 backend 声明构建 wheel 或 sdist 还需要的额外依赖。`[build-system].requires` 是 bootstrap 构建依赖；hook 返回的是更具体构建步骤可能需要的补充依赖。

`build_wheel` 生成 wheel，`build_sdist` 生成源码分发，`prepare_metadata_for_build_wheel` 允许 frontend 在完整构建前先拿元数据。

这组 hook 不是为了让函数名更统一。它改变的是责任边界。

### 5. frontend/backend 的边界

frontend 负责：

```text
创建隔离构建环境
安装构建依赖
调用标准 hook
接收 wheel 或 sdist
```

backend 负责：

```text
读取项目配置
处理构建细节
生成构建产物
提供元数据
```

这个拆分让 pip 这类工具不必内置每个构建系统的细节，也让新的 backend 不必伪装成旧的 `setup.py` 接口。

### 6. build isolation 解决的鸡生蛋问题

`[build-system]` 的实际收益不只是“配置集中”。frontend 可以先读静态 TOML，创建隔离构建环境，再安装 `requires` 中声明的构建依赖，最后调用 backend hook。

这避开了旧路里的循环：

```text
想执行 setup.py 获取构建信息
执行 setup.py 又需要先安装构建依赖
构建依赖却藏在 setup.py 运行逻辑里
```

隔离构建环境还减少了另一个问题：用户当前环境里偶然安装的包，不应悄悄影响源码包能否构建。构建是否成功，应该尽量由项目声明的构建需求决定。

### 7. 为什么不直接继续用 setup.py

`setup.py` 曾经合理。它给 Python 项目一个可编程入口，能处理复杂构建。

问题是可执行入口也把依赖发现、环境准备和构建行为缠在了一起。

今天更准确的说法是：`setup.py` 作为 setuptools 配置文件并没有被简单废弃；不推荐的是直接运行 `python setup.py install/develop/sdist/bdist_wheel` 这类命令，把构建和安装绕回旧入口。

PEP 517/518 没有否定复杂构建，而是把复杂性放回 backend，把 frontend 和 backend 之间的协议固定下来。

旧项目不会立刻消失。没有 `pyproject.toml`，或者缺少 `build-backend` 时，工具仍然可能回退到 legacy 行为。但这不是所有 frontend 的永久承诺，具体 fallback 要看当前规范和工具版本。Python 打包生态太大，不能靠一次切换完成迁移。

### 8. 今天怎么判断

现代项目至少应该能写出这样的构建声明：

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
```

或者：

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

选 backend 时，我们不只看命令短不短。更该看它是否支持项目需要的元数据、包发现、扩展模块、editable install、动态版本和发布流程。

读 PEP 517/518 时，需要把它们当成设计记录。今天查 `[build-system]`、`build-backend`、hook 行为和 `pyproject.toml` 的当前互操作细节，应回到 PyPA 的当前规范和工具文档。

### 9. 示例

文件：

```text
pep-book/examples/build_backend_pyproject_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/build_backend_pyproject_example.py
```

运行后重点观察：frontend 在执行项目代码前，就能从 TOML 里读到哪些构建信息。

### 10. 资料卡

| 字段 | PEP 517 | PEP 518 |
| --- | --- | --- |
| Title | A build-system independent format for source trees | Specifying Minimum Build System Requirements for Python Projects |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

这两份 PEP 是现代 Python 构建协议的设计记录。当前 `pyproject.toml` 表结构、build-system interface 和具体 frontend 行为，应结合 PyPA specification 与工具文档阅读。

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
构建依赖是否能在执行项目代码前被读取
项目是否明确声明 build-backend
frontend 和 backend 的责任边界是否清楚
是否还在把构建依赖藏进 setup.py
当前行为是否需要回到 PyPA 规范确认
```

### 12. 参考资料

- PEP 517: https://peps.python.org/pep-0517/
- PEP 518: https://peps.python.org/pep-0518/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA build-system table: https://packaging.python.org/en/latest/specifications/pyproject-toml/#declaring-build-system-dependencies-the-build-system-table

## 第 40 章 PEP 621：项目元数据

### 1. 本节问题

构建系统可以很多，但项目名、版本、Python 要求、依赖和入口点不应该只属于某个后端的私有配置。PEP 621 要解决的是项目元数据的共同位置。

PEP 621 的标题是 `Storing project metadata in pyproject.toml`。

它把项目元数据标准化到 `[project]` 表中，衔接 PEP 517/518 提供的 `pyproject.toml` 基础。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 621 |
| Title | Storing project metadata in pyproject.toml |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

### 3. project 表

示例：

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
description = "A tiny demo package"
readme = "README.md"
requires-python = ">=3.11"
dependencies = ["requests>=2.31,<3"]
```

这些字段映射到 Python package core metadata。

### 4. 常用字段

从 Poetry、setuptools 私有配置或 Flit 配置迁移时，可以先问：哪些信息是项目公共元数据，哪些只是某个 backend 或工具自己的配置。前者应尽量进入 `[project]`，后者仍留在 `[tool.*]` 或 backend 专属位置。

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
license = "MIT"
authors = [
  { name = "Ada", email = "ada@example.com" },
]
keywords = ["packaging", "demo"]
classifiers = [
  "Programming Language :: Python :: 3",
]
```

当前规范中，`license` 使用 SPDX license expression 字符串，必要时配合 `license-files`。PEP 621 早期的 `{ text = ... }` / `{ file = ... }` 表格写法已经不适合作为新项目示例。

`urls`：

```toml
[project.urls]
Homepage = "https://example.com"
Repository = "https://github.com/example/demo-pkg"
```

### 5. dependencies

依赖项使用 PyPA Dependency specifiers 语法：

```toml
[project]
dependencies = [
  "requests>=2.31,<3",
  "typing-extensions; python_version < '3.12'",
]
```

可选依赖组：

```toml
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.5"]
docs = ["mkdocs>=1.6"]
```

### 6. entry points

命令行脚本：

```toml
[project.scripts]
demo = "demo_pkg.cli:main"
```

GUI 脚本和一般 entry point 也有对应表。

具体说，GUI 脚本使用 `[project.gui-scripts]`，一般 entry point 使用 `[project.entry-points]`。不要把 `console_scripts` 再嵌到 `[project.entry-points]` 下面；命令行脚本已经有 `[project.scripts]`。

### 7. dynamic

动态字段必须显式列出：

```toml
[project]
name = "demo-pkg"
dynamic = ["version"]
```

PEP 621 规定 `name` 不能动态生成。静态字段已经写出时，backend 必须尊重它，不能同时把它列入 `dynamic`。

### 8. 示例

文件：

```text
pep-book/examples/project_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/project_metadata_example.py
```

示例用 `tomllib` 读取 `[project]`。

### 9. 工程结论

PEP 621 给项目元数据一个标准位置。新项目应该优先把名称、版本、Python 要求、依赖、入口点和链接写入 `[project]`。动态字段要用 `dynamic` 明示，避免构建工具替用户猜。

PEP 621 是历史设计文档。`[project]` 元数据的当前规范，以 PyPA 的 pyproject.toml specification 为准。
当前规范已吸收 PEP 639 等后续变化。本节讲的是 PEP 621 建立的 `[project]` 基础边界，具体字段细节要回到 PyPA 当前规范确认。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
哪些项目元数据应该静态写进 [project]
dependencies 和 optional-dependencies 如何沿用 PyPA Dependency specifiers
dynamic 字段何时必要，为什么 name 不能动态生成
license 字段为什么要按当前 SPDX license expression 规范写
哪些配置仍应留在 backend 或 [tool.*] 表里
```

### 11. 参考资料

- PEP 621: https://peps.python.org/pep-0621/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
- PyPA license expression spec: https://packaging.python.org/en/latest/specifications/license-expression/

## 第 41 章 PEP 660：editable install 的现代接口

### 1. 本节位置

上一组打包章节已经把 wheel、构建 backend 和项目元数据连起来。PEP 660 接着处理开发时最常见的一条命令：`pip install -e .`。

PEP 660 的标题是 `Editable installs for pyproject.toml based builds (wheel based)`。

它补齐 PEP 517 留下的 editable install 能力，让 `pip install -e .` 可以通过现代 backend 实现。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 660 |
| Title | Editable installs for pyproject.toml based builds (wheel based) |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

### 3. editable install 目标

安装后：

```text
Python 源码仍从本地源码树导入
普通安装可见的元数据仍可见
入口点和依赖按安装结果生效
```

改 `.py` 文件通常不需要重新安装。改依赖、入口点、构建配置或 C 扩展时，需要重新安装或重新构建。

### 4. hook 接口

PEP 660 增加：

```python
def build_editable(wheel_directory, config_settings=None, metadata_directory=None):
    ...


def get_requires_for_build_editable(config_settings=None):
    ...


def prepare_metadata_for_build_editable(metadata_directory, config_settings=None):
    ...
```

它们对应 PEP 517 的 wheel 构建 hook。

### 5. editable wheel

`build_editable` 返回 wheel 文件名。这个 wheel 用作 backend 和 frontend 之间的临时通信产物。

PEP 660 要求它符合 PEP 427 wheel 格式，但不能发布、不能缓存、不能当作普通分发文件。

### 6. 元数据一致性

editable wheel 的 `Requires-Dist` 应该和普通 wheel 保持一致。PEP 660 允许增加 editable 机制自身需要的运行时依赖。

这使得 `importlib.metadata`、依赖信息和入口点尽量贴近普通安装。

### 7. 实现方式

backend 可以选择不同机制：

```text
.pth 文件
导入 hook
生成指向源码树的辅助代码
```

frontend 不需要理解每种实现细节，只处理 backend 交付的 editable wheel。

### 8. 示例

文件：

```text
pep-book/examples/editable_install_hooks_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/editable_install_hooks_example.py
```

示例创建临时 editable wheel，展示 `.pth` 和 `.dist-info`。

### 9. 工程结论

PEP 660 把 editable install 纳入现代构建协议。用户仍使用 `pip install -e .`，backend 通过标准 hook 交付一次性 editable wheel。调试时应关注 backend 支持、源码路径映射、入口点和元数据一致性。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
editable install 为什么不能只靠把源码目录塞进 sys.path
哪些改动通常能立即生效，哪些改动需要重新安装或重新构建
editable wheel 为什么是临时通信产物，不能发布或缓存
frontend 和 backend 在 editable install 中各自负责什么
调试 `pip install -e .` 时应该先看 backend 支持、源码路径、入口点还是元数据
```

### 11. 参考资料

- PEP 660: https://peps.python.org/pep-0660/
- PEP 517: https://peps.python.org/pep-0517/
- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/

## 第 42 章 PEP 668：externally managed environment

### 1. 本节位置

PEP 405 让项目可以拥有自己的虚拟环境。PEP 668 从另一侧补上边界：系统 Python 由发行版或外部包管理器维护时，Python 安装器不应该默认进去改文件。

PEP 668 的标题是 `Marking Python base environments as "externally managed"`。

它和 PEP 405 共同描述环境边界：PEP 405 提供 venv 隔离，PEP 668 保护系统基础环境。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 668 |
| Title | Marking Python base environments as "externally managed" |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Externally Managed Environments 页面。

### 3. 问题背景

发行版包管理器和 pip 可能管理同一个 Python 路径。

示例：

```text
apt install python3-requests
python3 -m pip install requests -U
```

这会让系统包管理器和 Python 安装器争夺文件所有权。

### 4. 安装器检查

PEP 668 要求 Python 专用安装器在写入环境前检查：

```text
sys.prefix == sys.base_prefix
stdlib 目录下存在 EXTERNALLY-MANAGED
```

两个条件都成立时，安装器应退出并提示错误。

### 5. 标记文件

文件名：

```text
EXTERNALLY-MANAGED
```

位置由：

```python
sysconfig.get_path("stdlib", sysconfig.get_default_scheme())
```

决定。

文件格式：

```ini
[externally-managed]
Error=Use a virtual environment or the distro package manager.
```

安装器可以根据 locale 查找本地化错误信息。

### 6. override

PEP 668 和当前规范建议安装器提供覆盖方式，例如 pip 的 `--break-system-packages`。

这个开关应默认关闭，并明确表达风险。

### 7. 推荐路径

项目依赖安装到 venv：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

系统级软件使用发行版包管理器。

### 8. 示例

文件：

```text
pep-book/examples/externally_managed_environment_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/externally_managed_environment_example.py
```

示例不会修改系统目录，只解析临时标记文件。

### 9. 工程结论

PEP 668 给系统 Python 加了可检测边界。安装器看到外部托管标记后，应引导用户使用 venv 或发行版包管理器。对项目开发来说，这强化了一个实践：不要把项目依赖装进系统基础环境。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
当前解释器是不是系统基础环境，而不是 venv
`EXTERNALLY-MANAGED` 标记文件为什么要放在 stdlib 目录
pip 报 externally managed 时，为什么首选创建 venv
什么时候 override 只是受控例外，不能当作日常开发习惯
为什么 PEP 668 的当前行为要查 PyPA Externally Managed Environments 规范
```

### 11. 参考资料

- PEP 668: https://peps.python.org/pep-0668/
- PyPA Externally Managed Environments: https://packaging.python.org/en/latest/specifications/externally-managed-environments/

## 第 43 章 PEP 723：脚本内联元数据

### 1. 本节位置

有些 Python 文件不会成长为包，也不会拥有完整项目目录。PEP 723 关心的就是这种脚本：它仍是单文件，但依赖和 Python 版本要求需要能被工具读懂。

PEP 723 的标题是 `Inline script metadata`。

它解决单文件脚本如何声明依赖和 Python 版本要求的问题。它仍属于打包与依赖管理专题，处理对象是一个 `.py` 文件。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 723 |
| Title | Inline script metadata |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Inline script metadata 页面。

### 3. script 块

格式：

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests<3",
#   "rich",
# ]
# ///
```

块内是 TOML。工具去掉注释前缀后解析。

### 4. 字段

允许字段：

```text
dependencies
requires-python
[tool]
```

`dependencies` 使用 PyPA Dependency specifiers。`requires-python` 使用版本 specifier。`[tool]` 语义接近 `pyproject.toml` 里的 `[tool]`。

### 5. 解析规则

块开头必须是：

```text
# /// script
```

结束行：

```text
# ///
```

同一类型出现多个块时，工具应报错。未知类型的块不应被读取。

### 6. 使用边界

适合：

```text
单文件脚本
可复现 bug 示例
内部自动化工具
gist 或邮件分享的脚本
```

不适合：

```text
多模块项目
需要发布的包
复杂构建流程
```

### 7. 示例

文件：

```text
pep-book/examples/inline_script_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/inline_script_metadata_example.py
```

示例解析内联 TOML 元数据。

### 8. 工程结论

PEP 723 让单文件脚本可以携带机器可读依赖信息。它不要求把脚本改造成项目，也不规定 runner 必须如何安装依赖。工具生态可以在这个格式上提供环境创建、依赖安装、IDE 配置和安全扫描。

### 9. 读完应能判断

读完这一节，我们应该能判断：

```text
一个 `.py` 文件什么时候适合内联脚本元数据
`# /// script` 块为什么选择 TOML 而不是从 import 推断依赖
`dependencies`、`requires-python` 和 `[tool]` 分别服务什么工具需求
runner 自动安装依赖时，安全风险来自哪里
什么时候脚本应该升级为 `pyproject.toml` 项目
```

### 10. 参考资料

- PEP 723: https://peps.python.org/pep-0723/
- PyPA Inline script metadata: https://packaging.python.org/en/latest/specifications/inline-script-metadata/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/

## 第 44 章 PEP 735/751：依赖组与 lock file

### 1. 本节位置

本节合读 PEP 735 和 PEP 751。

PEP 735 定义 `[dependency-groups]`。PEP 751 定义 `pylock.toml` 锁文件格式。前者是人维护的依赖意图，后者是工具解析后的安装记录。

### 2. 资料卡

| 字段 | PEP 735 | PEP 751 |
| --- | --- | --- |
| Title | Dependency Groups in pyproject.toml | A file format to record Python dependencies for installation reproducibility |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 751 页面提示它是历史文档，当前规范在 PyPA 的 pylock.toml Specification 页面。依赖组当前规范也应以 PyPA Dependency Groups 页面为准。

### 3. dependency-groups

示例：

```toml
[dependency-groups]
test = ["pytest", "coverage"]
docs = ["sphinx", "sphinx-rtd-theme"]
typing = ["mypy", "types-requests"]
typing-test = [
  { include-group = "typing" },
  { include-group = "test" },
  "useful-types",
]
```

每个组是列表。字符串项必须是有效依赖 specifier。

### 4. include-group

include 表：

```toml
{ include-group = "test" }
```

它把目标组内容插入当前位置。PEP 735 要求 include 不能形成循环。

### 5. 与 extras 的区别

extras 位于：

```toml
[project.optional-dependencies]
```

它会进入发布元数据。

dependency groups 位于：

```toml
[dependency-groups]
```

它们不作为发行包元数据发布，也不隐式安装当前项目。

### 6. pylock.toml

PEP 751 文件名：

```text
pylock.toml
pylock.<name>.toml
```

基础字段：

```toml
lock-version = "1.0"
requires-python = ">=3.12"
dependency-groups = ["test"]
created-by = "example-locker"
```

`lock-version` 必须存在。

### 7. packages

锁文件用 `[[packages]]` 记录解析后的包：

```toml
[[packages]]
name = "requests"
version = "2.32.3"

[[packages.wheels]]
name = "requests-2.32.3-py3-none-any.whl"

[packages.wheels.hashes]
sha256 = "..."
```

PEP 751 支持记录 wheel、sdist、VCS、目录、archive 等来源或分发物信息；`packages.marker` 描述安装条件，hash 字段用于完整性校验。

### 8. 示例

文件：

```text
pep-book/examples/dependency_groups_lock_file_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/dependency_groups_lock_file_example.py
```

示例展开依赖组，并读取极简锁文件。

### 9. 工程结论

PEP 735 和 PEP 751 分别处理依赖管理的输入与输出。`[dependency-groups]` 是项目作者维护的工作流依赖集合。`pylock.toml` 是工具生成的可复现安装记录。不要把锁文件当成手写配置，也不要把 dependency groups 当成发布给下游用户的 extras。

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
`[dependency-groups]` 和 `[project.optional-dependencies]` 的发布边界有什么不同
`include-group` 为什么是插入语义，为什么不能形成环
`pylock.toml` 为什么应由工具生成，而不是手写维护
锁文件里哪些字段描述输入环境，哪些字段描述解析后的包
什么时候应该查 PyPA Dependency Groups 和 pylock.toml 当前规范
```

### 11. 参考资料

- PEP 735: https://peps.python.org/pep-0735/
- PEP 751: https://peps.python.org/pep-0751/
- PyPA Dependency Groups: https://packaging.python.org/en/latest/specifications/dependency-groups/
- PyPA pylock.toml Specification: https://packaging.python.org/en/latest/specifications/pylock-toml/

# 第六部分：发布节奏、治理与生态边界

语言特性不会自己进入 Python。谁能做决定，版本怎样发布，兼容期如何安排，规范从 PEP 迁到哪里，这些机制会影响每个库、工具和项目。读完这一部分，再回头看前面的语法和打包章节，会更容易理解那些看似保守的决定。

## 第 45 章 PEP 13：Python 治理机制

### 1. 本节位置

前面几节还在讨论打包工具之间的边界。到 PEP 13，边界变成了人和组织：谁能决定 Python 往哪里走，谁来监督这些决定。

PEP 13 的标题是 `Python Language Governance`。

它进入本书“治理、流程与版本发布”部分，解释 BDFL 模式结束后 Python 项目的决策结构。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 13 |
| Title | Python Language Governance |
| Status | Active |
| Type | Process |

### 3. Steering Council

PEP 13 设定五人 Steering Council。

官方 PEP 页面会列出当前任期的 Steering Council。名单有时间性，书稿只解释制度，不固定写死某一任成员。

职责包括：

```text
维护语言和 CPython 质量
让贡献流程可持续
建立决策流程
必要时接受或拒绝 PEP
```

委员会应尽量少用直接裁决权，优先寻求共识和委派。

### 4. 核心团队

活跃核心团队成员拥有投票权。PEP 13 定义了活跃、非活跃、加入和移除相关规则。

这让长期贡献者角色从传统变成制度。

### 5. 选举

Steering Council 选举分两阶段：

```text
候选人阶段
投票阶段
```

候选人由核心团队成员提名，允许自荐。投票使用 STAR voting 的多赢家变体。

PEP 13 还限制同一雇主在委员会中的席位数量，降低组织集中风险。

### 6. 表决与监督

委员会表决需要非弃权成员的严格多数。有利益冲突的成员必须弃权。

核心团队可以发起不信任投票。这让治理结构保留反向约束。

### 7. 读 PEP 时的用途

PEP 元数据里的这些字段与治理结构有关：

```text
Sponsor
PEP-Delegate
Resolution
```

`Steering Council` 不是标准 PEP header 字段；它是治理机构和决策主体。技术方案进入 Python，需要经过组织流程。

### 8. 工程结论

PEP 13 是 Python 项目的制度层说明。它把决策权、监督权、选举和利益冲突处理写进公开文档。读技术 PEP 时，理解这层治理背景，有助于判断一项改动为什么会被接受、推迟或拒绝。

### 9. 读完应能判断

读完这一节，我们应该能判断：

```text
Steering Council 的权力来源和限制分别是什么
核心团队在选举、监督和长期维护中承担什么角色
为什么同一雇主席位限制属于治理设计，而不是人事细节
读其他 PEP 的 Sponsor、PEP-Delegate、Resolution 字段时应该联想到什么
为什么当前 Steering Council 名单不能写死，必须以 PEP 13 官方页面为准
```

### 10. 参考资料

- PEP 13: https://peps.python.org/pep-0013/

## 第 46 章 PEP 602：年度发布周期

### 1. 本节位置

PEP 602 的标题是 `Annual Release Cycle for Python`。

它定义 Python feature release 的年度节奏，属于治理与发布流程专题。

最后这一组章节不再只问“某个语法怎么用”。我们要把 PEP 放回项目治理、发布时间表、状态流转和失败方案里读。PEP 602 是入口：语言演进首先要有节奏，生态才能围绕这个节奏安排测试、发布和兼容策略。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 602 |
| Title | Annual Release Cycle for Python |
| Status | Active |
| Type | Process |

### 3. 年度发布

PEP 602 把 Python feature release 改为每年一次。

截至 2026-07-13，PEP 602 页面说明：从 Python 3.13 开始，每个 feature release 有 2 年 full support，之后还有 3 年 security fixes。

如果项目还覆盖 Python 3.9 到 3.12，要注意这些版本使用的是 1.5 年 full support 加 3.5 年 security fixes 的旧支持节奏。

按 2026-07-13 的 Python Developer's Guide，Python 3.9 已经 EOL，Python 3.10、3.11、3.12 处在 security 阶段。这里讲的是支持周期规则，不表示这些版本在今天拥有同样的维护状态。

节奏特点：

```text
更长 alpha 阶段
beta 1 后功能冻结
正式版通常在 10 月发布
```

### 4. 设计收益

PEP 602 给出的收益：

```text
单个版本变化更小
用户更快拿到功能和修复
升级路径更平缓
发布日历更可预测
减少 Beta 1 前赶功能的压力
更容易与发行版节奏协作
```

### 5. 对项目维护的影响

项目应把年度 Python 发布纳入维护计划：

```text
更新 CI 矩阵
测试 beta 版本
调整 requires-python
规划旧版本下线
检查类型检查器和打包工具支持
```

### 6. Release Manager

PEP 602 保留一个 Release Manager 负责两个 feature release 的传统，并允许在 Steering Council 和发布经理群体同意后扩展。

发布周期改变会改变具体维护负担。

### 7. 与其他 PEP 的关系

语言功能 PEP 会绑定目标 Python 版本。年度发布让读者更容易估算新能力进入生态的时间。

例如：

```text
PEP 604 -> Python 3.10
PEP 673 -> Python 3.11
PEP 695 -> Python 3.12
```

项目能不能使用这些能力，还取决于自己的最低 Python 版本。

### 8. 工程结论

PEP 602 让 Python 演进有固定节拍。它不直接改变语法，却影响功能进入用户环境的速度。维护项目时，应把年度发布作为版本支持、CI、打包声明和迁移计划的基础节奏。

### 9. 读完应能判断

读完这一节，我们应该能判断：

```text
Python 年度发布节奏怎样影响项目的 CI 矩阵
什么时候应该提前测试 beta 版本
最低 Python 版本和 requires-python 是否需要跟着发布节奏更新
新语法进入 Python 后，项目是否已经具备使用条件
支持周期差异是否会影响旧版本下线计划
```

### 10. 参考资料

- PEP 602: https://peps.python.org/pep-0602/
- Python Developer's Guide - Status of Python versions: https://devguide.python.org/versions/

# 第七部分：失败的 PEP 也值得读

Accepted PEP 告诉我们 Python 选择了什么。Rejected、Withdrawn、Superseded PEP 会留下另一种材料：哪些想法被否掉，哪些方案后来换了形式，哪些问题在当时找不到合适的代价结构。本部分不追求补全失败列表，只练一种读法。

## 第 47 章 Rejected PEP 怎么读

### 1. 本节问题

读 PEP 时，我们自然会优先读 Final 和 Accepted。它们通常更接近已经被接纳的设计路线，但也不能自动替代今天的语言参考、库文档或生态规范。

这一节读没有落地的 PEP。Rejected PEP 不负责教我们使用某个功能，它负责回答另一个问题：一个看起来有道理的想法，为什么没有进入 Python？

### 2. 先看一个小例子：PEP 204

PEP 204 是 Python 2.0 时期的 Range Literals 提案，提议给区间序列增加字面量语法。

这个想法并不荒唐。当时的 `range()` 会创建数字列表，区间表达又很常见，循环、索引、步进都离不开它。更短的写法会让一些代码更顺眼。

提案里的写法类似。下面是被拒绝的历史提案语法，不是现行 Python 语法：

```text
[1:10]
[:5]
[5:1:-1]
```

它想把列表字面量和切片语法合起来，直接生成数字列表。

但它最终是 Rejected。

拒绝的重点不只是“语法不够漂亮”。这套写法会让切片语法承担另一层含义：看起来像取片段，实际却在造区间列表。为了一个常见需求增加新字面量，读代码的人要多记一条规则。

Python 后来继续依赖 `range()`、切片、迭代协议、生成器和 `enumerate()` 等机制，而不是为区间序列单独增加一套字面量语法。

这里说的是历史脉络。现代 Python 3 的 `range` 是紧凑的 range 对象，不是 Python 2 时代直接创建列表的 `range()`。

这个例子说明 rejected PEP 的价值：它让我们看到问题被承认，但某种解决方式没有被接受。

### 3. 状态不是装饰

PEP 1 定义了 PEP 流程。一个 PEP 可能处在 Draft、Accepted、Provisional、Final、Rejected、Withdrawn、Deferred、Superseded 等状态。

PEP 0 索引会用缩写帮助读者快速识别类型和状态。这些缩写按“类型 + 状态”读取，不要按中文短语硬拆。

| 缩写 | 含义 |
| --- | --- |
| SR | Standards Track + Rejected |
| IR | Informational + Rejected |
| PR | Process + Rejected |
| SS | Standards Track + Superseded |
| PW | Process + Withdrawn |

读 rejected PEP 前，先看状态。这样我们知道自己面对的是最终规范、历史方案、被替代方案，还是流程类讨论。

### 4. 第一步：读 Motivation

不要急着评价语法长什么样。先看 Motivation。

一个被拒绝的提案，通常也来自真实痛点。关键是判断：这个痛点是普遍语言问题，还是特定场景里的局部不便？

很多时候，拒绝一个方案并没有否认问题存在，只是不同意把问题放进语言核心解决。

### 5. 第二步：读成本分布

Rationale 会说明作者为什么认为方案值得加入 Python。

阅读时要看成本落到谁身上：

```text
实现者要承担什么复杂度
库作者要改什么
初学者要学什么新概念
所有读代码的人要多理解什么规则
旧代码是否会受到影响
```

一个方案可能让少数高级用法更顺手，却让所有读者多背一个隐式规则。这类交换，Python 通常会谨慎。

### 6. 第三步：读拒绝理由

拒绝理由可能写在 Rejection Notice，也可能散在讨论、后续 PEP 或邮件列表里。

要找的不是一句判词。我们需要的是核心判断：

```text
可读性不够稳定
实现太复杂
兼容风险太高
教学成本太大
问题还不够普遍
已有库或工具可以解决
```

### 7. 第四步：看后来发生了什么

Rejected 不等于永远错误。

有些想法会被后来的 PEP 吸收。有些会留在第三方库里。有些会因为工具成熟、生态变化、硬件变化，在几年后重新变得合理。

所以不要只记状态。要记录当年拒绝的理由，以及这个理由到今天是否仍然成立。

第 50 节会用 PEP 204、211、215、224 复盘一组早期失败语法方案。本节先建立阅读方法。

### 8. 用 rejected PEP 反审自己的设计

当我们想在项目里加一个大抽象时，可以借用 PEP 的审稿问题：

```text
这个痛点是否足够普遍
方案是否把局部问题变成全局规则
新同事需要学习多少新概念
旧代码迁移成本多高
失败模式是否清楚
是否可以先用库、工具或约定解决
```

很多项目想法很多，边界不够清楚。Rejected PEP 训练的正是这种边界感。

### 9. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心状态 | Rejected |
| 方法来源 | PEP 1、PEP 0、具体 rejected PEP 的 Motivation / Rationale / Rejection 记录 |
| 本节示例 | PEP 204 |
| 后续案例 | 第 50 节：PEP 204、211、215、224 |

### 10. 读完应能判断

读完这一节，我们应该能判断：

```text
一个 rejected PEP 解决的痛点是否真实
拒绝理由是语法成本、兼容风险、教学成本，还是问题边界
这个想法后来是否换形态回到生态里
我们自己的项目设计是否把局部问题推成了全局规则
哪些“不做”其实是在保护长期可读性
```

### 11. 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 0 Index: https://peps.python.org/
- PEP 204: https://peps.python.org/pep-0204/

## 第 48 章 Superseded PEP 怎么读

### 1. 本节位置

Superseded PEP 记录被后续 PEP 替代的方案。

它们适合用来学习设计演化，而不是当作现行规范。

### 2. 状态含义

PEP 1 说明，一个 PEP 可以被另一个 PEP supersede，原方案因此过时。

PEP 索引中：

```text
S = Superseded
SS = Standards Track + Superseded
IS = Informational + Superseded
PS = Process + Superseded
```

### 3. 典型例子

PEP 215：

```text
Title: String Interpolation
Status: Superseded
Superseded-By: PEP 292
```

它提出 `$` 前缀字符串插值，后来被 PEP 292 替代。

这个替代关系值得多看一步。PEP 215 想把插值能力放进新的字符串语法里，表达力更强，但安全、可读性和作用域规则都会进入语言核心。PEP 292 选择的是 `string.Template`，能力更窄，却更适合国际化和简单模板场景。后来 `str.format()` 和 f-string 又分别从 API 和语言语法两条路继续演化。Superseded PEP 的价值就在这里：它让我们看到一个问题如何被拆成几轮更稳的设计。

### 4. 阅读方式

同时打开旧 PEP 和替代 PEP，对比：

```text
问题定义
API 或语法形状
安全与兼容性
工具支持
用户教学成本
```

### 5. 注意边界

Superseded PEP 是历史文档。实际使用时，应查看语言参考、标准库文档或当前 PyPA 规范。

### 6. 工程结论

Superseded PEP 展示方案如何换轨。读它们能看到早期设计怎样被收窄、拆分或替换。很多新接口的形状，只有放回旧方案旁边才容易理解。

### 7. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 215, PEP 292 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

### 8. 读完应能判断

读完这一节，我们应该能判断：

```text
旧 PEP 是被拒绝，还是被后续 PEP 接管
Superseded-By 指向的新 PEP 改变了哪些设计边界
旧方案暴露的问题是否解释了新接口的形状
历史方案能不能直接当作今天的使用说明
当前行为应该回到语言参考、标准库文档还是生态规范确认
```

### 9. 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 498: https://peps.python.org/pep-0498/
- PEP Index: https://peps.python.org/

## 第 49 章 Withdrawn PEP 怎么读

### 1. 本节位置

Withdrawn PEP 记录主动撤回的方案。

它们展示作者、讨论者或生态现实如何让方案退场。

### 2. 状态含义

PEP 1 说明，Withdrawn 表示作者认为方案不好，或接受竞争方案更合适。

PEP 索引中：

```text
W = Withdrawn
PW = Process + Withdrawn
IW = Informational + Withdrawn
SW = Standards Track + Withdrawn
```

### 3. 阅读问题

先看一个具体例子：PEP 209。

PEP 209 是 `Multi-dimensional Arrays`，状态是 Withdrawn。它试图重新设计 Numeric，让多维数组、UFunc、记录数组、大数据访问和类型扩展更系统。这个方向的需求很真实，后来也没有消失；但它没有以这份 PEP 的形式进入 Python 标准库核心，科学计算生态继续在库层承接这些问题。

这个例子说明，Withdrawn 不等于“问题不重要”。它更常说明：作者和社区没有继续押注这条标准化路线，或者问题更适合由生态、第三方库、后续方案来处理。

读 Withdrawn PEP 时关注：

```text
撤回原因
竞争方案
生态变化
是否后来提出新 PEP
问题是否由第三方工具解决
```

### 4. 与 Deferred 的区别

Deferred 是暂缓。Withdrawn 是当前方案退场。

被撤回方案可以复活，但重大更新时通常提出新 PEP 更清晰。

### 5. 工程结论

Withdrawn PEP 的价值在于问题追踪。它提醒我们，撤回方案是设计过程的一部分。团队内部设计文档也应该保留撤回原因和替代路径。

### 6. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 209 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

### 7. 读完应能判断

读完这一节，我们应该能判断：

```text
Withdrawn 和 Rejected 的决策来源有什么不同
作者撤回方案时，通常要追踪哪些竞争方案或生态变化
Deferred 和 Withdrawn 在后续可能性上有什么区别
一个被撤回的问题后来是否进入了库、工具、约定或新 PEP
团队内部设计文档为什么应该保留撤回原因
```

### 8. 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 209: https://peps.python.org/pep-0209/
- PEP Index: https://peps.python.org/

## 第 50 章 第一批失败语法方案复盘

### 1. 本节位置

本节复盘四个早期语法方案：

```text
PEP 204：Range Literals
PEP 211：Adding A New Outer Product Operator
PEP 215：String Interpolation
PEP 224：Attribute Docstrings
```

### 2. 状态

| PEP | 标题 | 状态 |
| --- | --- | --- |
| 204 | Range Literals | Rejected |
| 211 | Adding A New Outer Product Operator | Rejected |
| 215 | String Interpolation | Superseded |
| 224 | Attribute Docstrings | Rejected |

### 3. PEP 204

PEP 204 想给 range 增加字面量语法。

它处理的痛点是真实的：索引循环、步进、区间表达。Python 后来更多依赖 `range()`、迭代协议、生成器、切片和 `enumerate()`。

### 4. PEP 211

PEP 211 提议用 `@` 表示 outer product，并配套 `__across__` 等特殊方法。

它被拒后，PEP 465 后来接受 `@` 作为矩阵乘法操作符。这说明同一个符号是否合适，取决于语义范围和生态支撑。

### 5. PEP 215

PEP 215 提出 `$` 前缀字符串插值。

它被 PEP 292 替代。字符串格式化方向后来继续演化，经历 `string.Template`、`str.format()` 和 f-string。

### 6. PEP 224

PEP 224 提议属性 docstring：

```python
class C:
    a = 1
    "attribute C.a doc-string"
```

它要求编译器把赋值后的字符串绑定到属性文档名。Python 后来更多让文档工具、注解和约定处理这类需求。

### 7. 共同模式

这些方案都处理真实需求：

```text
区间表达
数值计算
字符串格式化
属性文档
```

它们也共同触碰新增语法成本：

```text
语法空间
教学成本
工具链成本
兼容性
长期维护收益
```

### 8. 工程结论

失败语法方案能帮助我们理解 Python 的克制。一个例子写起来更短，不等于语言就应增加新规则。读 PEP 204、211、215、224，要关注它们暴露的问题如何被后来的函数、库、协议或新 PEP 接住。

这一节也把全书的读法放回同一个地方。前面我们从 PEP 元数据读起，逐步看状态、动机、规范、示例、版本边界、打包规范、治理结构和发布节奏。到失败语法方案这里，方法论可以合在一起：先确认 PEP 处在什么流程状态，再读它承认了什么问题，最后判断成本落在谁身上，以及 Python 为什么选择进入、推迟、替代、撤回或拒绝。

读完这一组失败方案，我们会知道 Python 少了几种语法，也会学会把“为什么没有”当成设计信息来读。成熟语言的形状，既来自被接受的功能，也来自那些被认真讨论后没有进入核心的方案。

### 9. 回到全书方法

以后读任何一份 PEP，都可以按这条线走：

```text
先看状态和类型
再看 Motivation 里的真实痛点
接着看 Specification 或方案形状
继续看成本、兼容性、教学和工具链影响
最后看 Resolution、替代路径和现行规范入口
```

这条线不是流程表。它训练的是判断力：一个方案为什么值得进入语言，为什么只适合库层，为什么需要等工具成熟，或者为什么应该停在历史里。

### 10. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 204, PEP 211, PEP 215, PEP 224, PEP 292, PEP 465 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

### 11. 读完应能判断

读完这一节，我们应该能判断：

```text
PEP 204 为什么没有把 range 写法升级成新字面量
PEP 211 和 PEP 465 为什么同用 `@` 却走向不同
PEP 215 的字符串插值问题后来怎样继续演化
PEP 224 为什么没有把属性文档绑定写进编译器
新增语法和库/API/工具方案之间应该怎样比较长期成本
如何把 PEP 状态、动机、成本和治理结论合起来读
```

### 12. 参考资料

- PEP 204: https://peps.python.org/pep-0204/
- PEP 211: https://peps.python.org/pep-0211/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 224: https://peps.python.org/pep-0224/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 465: https://peps.python.org/pep-0465/
