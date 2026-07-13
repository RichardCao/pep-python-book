# 第 49 节 Withdrawn PEP 怎么读

## 1. 本节位置

Withdrawn PEP 记录主动撤回的方案。

它们展示作者、讨论者或生态现实如何让方案退场。

## 2. 状态含义

PEP 1 说明，Withdrawn 表示作者认为方案不好，或接受竞争方案更合适。

PEP 索引中：

```text
W = Withdrawn
PW = Process + Withdrawn
IW = Informational + Withdrawn
SW = Standards Track + Withdrawn
```

## 3. 阅读问题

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

## 4. 与 Deferred 的区别

Deferred 是暂缓。Withdrawn 是当前方案退场。

被撤回方案可以复活，但重大更新时通常提出新 PEP 更清晰。

## 5. 工程结论

Withdrawn PEP 的价值在于问题追踪。它提醒我们，撤回方案是设计过程的一部分。团队内部设计文档也应该保留撤回原因和替代路径。

## 6. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 209 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

## 7. 读完应能判断

读完这一节，我们应该能判断：

```text
Withdrawn 和 Rejected 的决策来源有什么不同
作者撤回方案时，通常要追踪哪些竞争方案或生态变化
Deferred 和 Withdrawn 在后续可能性上有什么区别
一个被撤回的问题后来是否进入了库、工具、约定或新 PEP
团队内部设计文档为什么应该保留撤回原因
```

## 8. 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 209: https://peps.python.org/pep-0209/
- PEP Index: https://peps.python.org/
