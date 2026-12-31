# 第 48 章 Superseded PEP 怎么读

## 1. 本章位置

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

## 4. 把模板交给谁

给翻译同事一条消息，只希望他能调换姓名和编号的顺序，不想让他写 Python 表达式。把格式化留给程序，模板里只给两个名字：

```python
from string import Template

message = Template("$name: $number")
print(message.substitute(name="Ada", number="007"))
```

输出 `Ada: 007`。删掉 `number` 参数会抛 `KeyError`。换用 `safe_substitute` 会把缺项留在结果中；这不等于替你转义 HTML。若消息必须完整，我宁愿在测试里看到那个错误。

另一位使用者是写日志的开发者。他掌握源码，要把整数补到三位。我会选第 12 章的 `f"{number:03d}"`，让表达式和格式规则一起受代码审查。不能因此让外部模板提供者也执行表达式。

## 5. 哪一条线有明文记录？

PEP 215 页首的 Superseded-By 指向 PEP 292。由此可以说前一份提案被后一份替代。后来 PEP 498 又允许在源码的字符串里嵌表达式，这是需求相似，不是一条新的 Superseded-By 记录。

## 6. 工程结论

Superseded PEP 展示方案如何换轨。读它们能看到早期设计怎样被收窄、拆分或替换。很多新接口的形状，只有放回旧方案旁边才容易理解。

## 练习：只改接收者

原来由开发者编写的日志文案改为外部人员维护，仍要求补零。一定要开放表达式吗？

对照答案：不必。程序先生成三位字符串，把它作为值交给受限模板。若维护者是受信任的源码作者且确实需要表达式，才重新考虑 f-string。

## 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 498: https://peps.python.org/pep-0498/
- PEP Index: https://peps.python.org/
- Template: https://docs.python.org/3.11/library/string.html#template-strings
