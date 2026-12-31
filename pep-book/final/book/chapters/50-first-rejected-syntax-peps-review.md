# 第 50 章 两次 @ 提案，四份设计评审

## 1. 本章位置

本章复盘四个早期语法方案：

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

## 3. 把 @ 两边的对象换掉

设 `rows = [1, 2]`，`cols = ["a", "b"]`。用这两个列表写 `rows @ cols`，你希望得到四对坐标，还是直接报错？

Greg Wilson 在 2000 年提出的 PEP 211 给了第一种读法。在 Introduction 的双层循环例里，先固定左边的一项，遍历右边，再换下一项。下面是按那项提议想象的结果，不是今天的 Python 语法实验：

```text
(1, "a")  (1, "b")  (2, "a")  (2, "b")
```

如果把它概括成“早年只想给循环省两行”，马上会遇到反证。紧接着的一段已经设想让 Numeric 通过 `__across__` 等方法重载它，做矩阵乘法。数学用户希望表达式看起来像纸上的式子，这个诉求两次都在。

## 4. 后来的协议少承诺了什么

Nathaniel J. Smith 在 2014 年写的 PEP 465 把目标收在矩阵乘法上。读 Specification 可见 `__matmul__`、`__rmatmul__` 和原地版本。提案没有给内置列表定义乘法。Python 3.5 引入运算符之后，两个普通列表做 `@` 的这道题仍得到 `TypeError`。

对数组库作者，`left * right` 可以继续表示逐元素乘法，`left @ right` 可以表示矩阵乘法；对照 `multiply(left, right)` 和 `matmul(left, right)`，在一串连乘里，中缀写法能保住公式的左右次序。代价由每个学表达式的人承担：又要记一个运算符和优先级。若我的库只需要为两个列表配对，我会选 `itertools.product`，不要求其他类型也解释这个符号。

## 5. 决议能证明哪一句

| 问题 | 能查到什么 | 不能据此断言什么 |
| --- | --- | --- |
| 211 有没有通过 | 状态为 Rejected，页首回指 465 | 当年的唯一反对理由是循环语义太宽 |
| 后来谁拍板 | 465 的 Resolution 指向 Guido van Rossum 在 2014 年 4 月 7 日的接受邮件 | 他在这封短邮件中逐条评价了 211 |
| 数组库有无共识 | 465 的 Intended usage details 记录采用意向和推荐行为 | 每个库都已按同一版本实现 |

我的判断是，后案缩小了承诺，原文又能列出愿意配合的项目，这让我更容易支持它。若当时各库连哪种乘法该用哪个符号都谈不拢，我会改选具名函数。这是我的投票理由，不能填进那封接受邮件。

## 6. 拿另外三案来挑错

“有函数能做就不用语法”解释不了矩阵乘法。反过来，写得短也不够。第 47 章的区间要和切片共处，第 48 章的插值要区分谁能写表达式。PEP 215 还有明确的替代关系，不能和 204 一起记成被拒。

最后看 PEP 224。给类属性赋完值，下一行单独放一条字符串。编译器要把它归给谁？翻到原文末尾记录拒绝理由的段落，Guido 质疑的是赋值和字符串之间没有清楚的语法联系。第 5 章的工具可以从源码提取属性说明，这个后续事实没有替他解释当年的决定。

再看第 1 章那张卡。以后填“为什么”时，给每句话找一个能署名的人。找不到当事人说过的话，写下自己的判断和会改变判断的条件，也比替人作答有用。

## 练习：删去一句没有出处的话

评审意见写道：“211 被拒，因为当时没人需要矩阵乘法；224 被拒，因为后来有了文档生成器。”各找一个反证或证据缺口。

对照答案：211 的 Introduction 已写出数组重载计划。224 要回查拒绝段的语法关联问题，工具今日能做什么不能证明历史动机。要推翻这份判断，需找到能明确归属的当时讨论或决议。

## 参考资料

- PEP 204: https://peps.python.org/pep-0204/
- PEP 211: https://peps.python.org/pep-0211/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 224: https://peps.python.org/pep-0224/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 465: https://peps.python.org/pep-0465/
- 接受 PEP 465 的邮件： https://mail.python.org/archives/list/python-dev@python.org/message/D63NDWHPF7OC2Z455MPHOW6QLLSNQUJ5/
