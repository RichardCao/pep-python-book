# 第 50 节 第一批失败语法方案复盘

## 1. 本节位置

本节复盘四个早期语法方案：

```text
PEP 204：Range Literals
PEP 211：Adding A New Outer Product Operator
PEP 215：String Interpolation
PEP 224：Attribute Docstrings
```

## 2. 状态

| PEP | 标题 | 状态 |
| --- | --- | --- |
| 204 | Range Literals | Rejected |
| 211 | Adding A New Outer Product Operator | Rejected |
| 215 | String Interpolation | Superseded |
| 224 | Attribute Docstrings | Rejected |

## 3. PEP 204

PEP 204 想给 range 增加字面量语法。

它处理的痛点是真实的：索引循环、步进、区间表达。Python 后来更多依赖 `range()`、迭代协议、生成器、切片和 `enumerate()`。

## 4. PEP 211

PEP 211 提议用 `@` 表示 outer product，并配套 `__across__` 等特殊方法。

它被拒后，PEP 465 后来接受 `@` 作为矩阵乘法操作符。这说明同一个符号是否合适，取决于语义范围和生态支撑。

## 5. PEP 215

PEP 215 提出 `$` 前缀字符串插值。

它被 PEP 292 替代。字符串格式化方向后来继续演化，经历 `string.Template`、`str.format()` 和 f-string。

## 6. PEP 224

PEP 224 提议属性 docstring：

```python
class C:
    a = 1
    "attribute C.a doc-string"
```

它要求编译器把赋值后的字符串绑定到属性文档名。Python 后来更多让文档工具、注解和约定处理这类需求。

## 7. 共同模式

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

## 8. 工程结论

失败语法方案能帮助我们理解 Python 的克制。一个例子写起来更短，不等于语言就应增加新规则。读 PEP 204、211、215、224，要关注它们暴露的问题如何被后来的函数、库、协议或新 PEP 接住。

这一节也把全书的读法放回同一个地方。前面我们从 PEP 元数据读起，逐步看状态、动机、规范、示例、版本边界、打包规范、治理结构和发布节奏。到失败语法方案这里，方法论可以合在一起：先确认 PEP 处在什么流程状态，再读它承认了什么问题，最后判断成本落在谁身上，以及 Python 为什么选择进入、推迟、替代、撤回或拒绝。

读完这一组失败方案，我们会知道 Python 少了几种语法，也会学会把“为什么没有”当成设计信息来读。成熟语言的形状，既来自被接受的功能，也来自那些被认真讨论后没有进入核心的方案。

## 9. 回到全书方法

以后读任何一份 PEP，都可以按这条线走：

```text
先看状态和类型
再看 Motivation 里的真实痛点
接着看 Specification 或方案形状
继续看成本、兼容性、教学和工具链影响
最后看 Resolution、替代路径和现行规范入口
```

这条线不是流程表。它训练的是判断力：一个方案为什么值得进入语言，为什么只适合库层，为什么需要等工具成熟，或者为什么应该停在历史里。

## 10. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 204, PEP 211, PEP 215, PEP 224, PEP 292, PEP 465 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
PEP 204 为什么没有把 range 写法升级成新字面量
PEP 211 和 PEP 465 为什么同用 `@` 却走向不同
PEP 215 的字符串插值问题后来怎样继续演化
PEP 224 为什么没有把属性文档绑定写进编译器
新增语法和库/API/工具方案之间应该怎样比较长期成本
如何把 PEP 状态、动机、成本和治理结论合起来读
```

## 12. 参考资料

- PEP 204: https://peps.python.org/pep-0204/
- PEP 211: https://peps.python.org/pep-0211/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 224: https://peps.python.org/pep-0224/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 465: https://peps.python.org/pep-0465/
