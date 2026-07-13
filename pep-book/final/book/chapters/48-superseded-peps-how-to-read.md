# 第 48 节 Superseded PEP 怎么读

## 1. 本节位置

Superseded PEP 记录被后续 PEP 替代的方案。

它们适合用来学习设计演化，而不是当作现行规范。

## 2. 状态含义

PEP 1 说明，一个 PEP 可以被另一个 PEP supersede，原方案因此过时。

PEP 索引中：

```text
S = Superseded
SS = Standards Track + Superseded
IS = Informational + Superseded
PS = Process + Superseded
```

## 3. 典型例子

PEP 215：

```text
Title: String Interpolation
Status: Superseded
Superseded-By: PEP 292
```

它提出 `$` 前缀字符串插值，后来被 PEP 292 替代。

这个替代关系值得多看一步。PEP 215 想把插值能力放进新的字符串语法里，表达力更强，但安全、可读性和作用域规则都会进入语言核心。PEP 292 选择的是 `string.Template`，能力更窄，却更适合国际化和简单模板场景。后来 `str.format()` 和 f-string 又分别从 API 和语言语法两条路继续演化。Superseded PEP 的价值就在这里：它让我们看到一个问题如何被拆成几轮更稳的设计。

## 4. 阅读方式

同时打开旧 PEP 和替代 PEP，对比：

```text
问题定义
API 或语法形状
安全与兼容性
工具支持
用户教学成本
```

## 5. 注意边界

Superseded PEP 是历史文档。实际使用时，应查看语言参考、标准库文档或当前 PyPA 规范。

## 6. 工程结论

Superseded PEP 展示方案如何换轨。读它们能看到早期设计怎样被收窄、拆分或替换。很多新接口的形状，只有放回旧方案旁边才容易理解。

## 7. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 215, PEP 292 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

## 8. 读完应能判断

读完这一节，我们应该能判断：

```text
旧 PEP 是被拒绝，还是被后续 PEP 接管
Superseded-By 指向的新 PEP 改变了哪些设计边界
旧方案暴露的问题是否解释了新接口的形状
历史方案能不能直接当作今天的使用说明
当前行为应该回到语言参考、标准库文档还是生态规范确认
```

## 9. 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 498: https://peps.python.org/pep-0498/
- PEP Index: https://peps.python.org/
