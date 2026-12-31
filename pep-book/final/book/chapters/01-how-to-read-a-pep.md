# 第 1 章 读 PEP 的方法

## 1. 借来的是谁的文件？

PEP 是 Python Enhancement Proposal（Python 增强提案）的缩写。读它，可以从一行让你拿不准的代码开始。

同事写下 `with opened(path) as handle:`。你想知道，退出时 Python 会去找 `handle.__exit__` 吗？先别查文件对象有哪些方法。把 `opened(path)` 圈起来，再单独圈出 `handle`。两处有必要指向同一个对象吗？

到 PEP 343 的 Motivation and Summary 搜 `auto_retry`。PEP 340 的块可能重试，写在里面的扣款也可能执行两次。让读者从块的外观判断它会不会循环，这是设计者放弃那条路的一个理由。再向下找 PEP 310：如果直接把表达式的结果交给变量，负责收尾的包装器就挡在文件前面。PEP 343 让包装器留下，把进入方法的返回值交出去。

现在翻语言参考 The with statement，按步骤找两个动作：保存管理器的退出方法，把 `__enter__()` 的结果赋给目标。今天的规则回答了开头的问题。至于为什么值得让两个对象分开，刚才那段设计史更有用。第 9 章再用一次失败的赋值检验这两步。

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

找没有采用的方案。标题因文而异，比如 PEP 343 用 Rejected Options。第 24 章还会遇到列在这一栏却只写了延期的建议。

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

我的卡片：

| PEP 343 · Final · Standards Track · 2.5 | 回查点 |
| --- | --- |
| 旧案 | Motivation and Summary：PEP 310 直接绑定管理器，340 的块可能循环 |
| 选择 | 管理器保存清理责任，进入方法交出资源；主体不隐含循环 |
| 反例 | 资源没有退出方法，也可以由包装器负责归还 |
| 现行规则 | 语言参考 The with statement；异常处理见第 9 章 |

## 7. 索引只负责带路

要批量找同一主题时再打开 PEP JSON 索引，按编号取记录，核对状态和决议链接。条目数会变；把查询日和原文位置记在卡上，比记住总数有用。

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

## 练习：追查一次看不见的循环

有人说“`with` 遇到异常可以自动重跑整个主体”。查 PEP 343 的 Motivation and Summary 和 Rejected Options，再查语言参考。哪份材料能支持这句话？

对照答案：两处都不能证明今天有这种语义。重试例属于 PEP 340；现行协议允许退出方法抑制异常，执行会越过这个块。要再次执行，调用方可以显式写循环。

## 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json
- PEP 343: https://peps.python.org/pep-0343/
- The with statement: https://docs.python.org/3.11/reference/compound_stmts.html#the-with-statement
