# 第 1 节 读 PEP 的方法

## 1. 本节位置

本书不把 PEP 当语法教程读。

语法教程负责回答“这段代码怎么写”。PEP 更适合回答另一组问题：这个特性为什么要进 Python？旧方案卡在哪里？哪些设计被否掉？留下来的规则牺牲了什么？

读者已经有 Python 基础时，PEP 的价值会变得明显。它不再是“官方补充材料”，而是一批带时间戳的设计记录。

本节先给出一套读法。后面的语言特性、类型系统、打包规范和治理流程，都沿用这套读法。

## 2. PEP 和官方文档的分工

PEP、官方文档、生态规范不是同一类材料。

| 材料 | 适合解决的问题 | 例子 |
| --- | --- | --- |
| PEP | 为什么这样设计，讨论过哪些替代方案 | PEP 343 解释 `with` 的设计 |
| Python Language Reference | 今天语言行为如何定义 | 表达式、语句、数据模型 |
| Library Reference | 标准库 API 今天怎么用 | `contextlib`、`asyncio`、`typing` |
| PyPA Specifications | 打包工具之间如何互操作 | wheel、metadata、dependency specifier |

Standards Track PEP 到达 Final 后，常常变成历史记录。今天的精确行为要回到对应官方文档确认。typing、packaging 这类主题尤其如此，当前规则可能已经迁到 Typing specification、PyPA Specifications 或 Python 文档里。

这个分工很容易被忽略。把 PEP 当最新手册，会误读；只读最新手册，又会丢掉设计原因。

## 3. 先读元数据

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

## 4. 三种 PEP

PEP 1 将 PEP 分为三类。

| 类型 | 主要内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | 规格、兼容性、参考实现 |
| Informational | 背景、经验、指导 | 判断框架、适用范围 |
| Process | 流程、治理、决策规则 | 角色、权限、状态变化 |

读 Standards Track PEP 时，要盯住 Specification 和 Backwards Compatibility。

读 Informational PEP 时，重点是它如何影响判断。例如 PEP 20 不规定语法，却塑造了 Python 社区对可读性和明确性的偏好。

读 Process PEP 时，要看流程怎么限制设计。PEP 1、PEP 387、PEP 13 这类文档，决定了哪些变化能进入讨论、如何处理兼容性、谁有裁决权。

## 5. 一篇 PEP 的阅读顺序

一篇 PEP 不必顺序读完。推荐顺序如下。

### 5.1 Abstract

先确定它处理什么问题。

读完 Abstract 后，用一句话写下问题。如果写不出，先查相关 PEP 或官方文档，不要急着钻进规则段落。

### 5.2 Motivation

看旧方案哪里不够。

Motivation 是设计成立的入口。一个特性进入 Python，不能只靠“写起来方便”。它要说明痛点是否足够常见，旧写法是否真的造成成本，新设计是否值得语言层面付出复杂度。

### 5.3 Specification

读落地规则。

这里要慢。语法、语义、异常、边界、版本差异，通常在这部分出现。示例代码只覆盖常见路径，Specification 才负责给工具、解释器和库作者提供精确规则。

### 5.4 Rationale

看设计取舍。

这部分常能看到妥协：可读性和简洁性之间的冲突，旧代码和新语法之间的冲突，用户便利和实现复杂度之间的冲突。

### 5.5 Backwards Compatibility

看旧代码怎么活。

Python 的演进被大量生产代码牵制。读这一部分能理解为什么有些设计看着绕，为什么某些清理一直推不动。

### 5.6 Rejected Ideas

看被否掉的方案。

这里很适合技术好奇心强的读者。失败方案会暴露边界：解析器不接受什么，用户心智不接受什么，生态迁移不接受什么。

## 6. 阅读卡片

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

## 7. 用 API 管理 PEP 索引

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

## 8. 初始阅读路线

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

## 9. 小结

PEP 是 Python 的设计记录。读它时，要先看状态和类型，再看动机、规格、理由、兼容性和被拒方案。

本书后续不会把每篇 PEP 翻译一遍，而是围绕问题、取舍和工程后果来读。读者最好保留一点怀疑：每个进入 Python 的设计都解决了问题，也留下了代价。

## 练习

1. 打开 PEP 343，只读页面顶部元数据、Motivation 和 Rejected Ideas，写一张阅读卡。
2. 找一篇 Rejected PEP，记录它被拒的理由。不要评价对错，只写它暴露了哪类设计风险。
3. 用 PEP API 统计所有 `typing` 主题 PEP，按状态分组。

## 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json

## 10. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 8, PEP 13, PEP 20, PEP 257, PEP 343, PEP 387 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
一篇 PEP 应该先按 Status 和 Type 采用哪种读法
什么时候读 PEP，什么时候转去语言参考、库文档或 PyPA/Typing 规范
Motivation、Rationale、Rejected Ideas 分别能回答什么问题
怎样给一篇 PEP 留下可回查的阅读卡片
哪些历史记录不能直接当作今天的操作手册
```
