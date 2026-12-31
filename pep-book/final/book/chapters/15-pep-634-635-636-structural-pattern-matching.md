# 第 15 章 PEP 634/635/636：结构化模式匹配

## 1. 本章问题

前几章依次讨论了声明现场的函数变换、字符串现场的表达式、表达式内部的名字绑定、调用签名里的参数名边界。到了 `match/case`，问题从“表达式怎么写”变成“分支入口应该暴露多少数据结构”。

`match/case` 最容易被误读成 Python 版 `switch`。这个入口能帮助我们认出分支语法，却解释不了最关键的行为：`case x` 为什么什么都能匹配？

这一章先从这个反直觉点进入。结构化模式匹配不只比较一个值；它先描述数据形状，再把形状里的部分绑定成名字，最后用条件继续收窄。

## 2. 资料卡

| 字段 | PEP 634 | PEP 635 | PEP 636 |
| --- | --- | --- | --- |
| Title | Structural Pattern Matching: Specification | Structural Pattern Matching: Motivation and Rationale | Structural Pattern Matching: Tutorial |
| Status | Final | Final | Final |
| Type | Standards Track | Informational | Informational |
| Python-Version | 3.10 | 3.10 | 3.10 |

PEP 634 给规则，PEP 635 解释理由，PEP 636 提供教程式引入。今天查 `match` 的当前语义，应回到 Python 语言参考中的 match statement。

## 3. 从 case x 开始

看一段很短的代码：

```python
def echo(value):
    match value:
        case x:
            return x
```

如果把 `match` 当成 `switch`，我们会以为 `case x` 是拿 `value` 和已有变量 `x` 比较。

事实不是这样。这里的 `x` 是捕获模式：匹配成功后，当前值被绑定到名字 `x`。

所以 `case x` 能匹配任何值。它更接近：

```python
x = value
```

只看捕获分支自己有没有守卫（guard）。没有守卫的裸名捕获一定成功，只能排在最后。把下面两个版本分别交给 `compile`。其中一个即使从不调用函数，也会出错。

```python
def choose(value):
    match value:
        case captured if captured < 0:
            return "negative"
        case 0:
            return "zero"
```

`choose(0)` 先捕获 0，守卫为假，才轮到第二个分支。下面是故意写错的版本；守卫移给常量分支，已经太迟。

```python
def choose(value):
    match value:
        case captured:
            return "any"
        case 0 if value == 0:
            return "zero"
```

CPython 3.11 在 `case captured:` 报 `SyntaxError`。

接下来，凡是含 `return` 的局部 `match` 片段，都像 `echo` 一样放在函数体里，把待匹配的对象作为形参。单独列出的 `case` 还要放进 `match` 块。要接住所有剩余情况又不绑定名字，写 `_`：

```python
match value:
    case _:
        return "anything"
```

这个规则迫使我们换一种读法：`case` 不只是条件分支，它还承担拆解和命名。

## 4. 旧写法的问题：信息散在各处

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

### 用删除一个键的办法验收重构

把上面的函数依次另存为 `before`、`after`。下面只测普通字典和 `None`，以 `{"type": "click", "x": 2, "y": 3}` 为起点。

| 输入 | before | after |
| --- | --- | --- |
| 原样 | click at 2, 3 | click at 2, 3 |
| 删除 y | KeyError: 'y' | unknown |
| 加 id=4 | click at 2, 3 | click at 2, 3 |
| 换成 None | unknown | unknown |

我会在接收外部事件时单独报告坏数据。若公开接口已经承诺缺键抛错，就保留原来的字典判断和下标访问，或先校验再分流。新写法还可能接受非 `dict` 的映射，表中四例不能证明全面等价。第 30 章继续追这条缺键事件。

## 5. 三类常见误读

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

## 6. 对象也有形状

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

## 7. guard：形状之后的条件

有些分支只看形状还不够：

```python
match point:
    case Point(x, y) if x == y:
        return "diagonal"
```

这里先确认 `point` 能匹配 `Point(x, y)`，再检查 `x == y`。

模式回答“它长什么样”，guard 回答“取出来以后还要满足什么限制”。

## 8. 为什么不只做 switch

传统 `switch` 当然有吸引力。它语法短，学习成本低，适合按常量分支。

Python 这次没有只补一个 `switch`，因为它要处理的场景更偏结构化数据：命令、事件、AST、JSON 风格对象、协议消息。分支不只是看一个值，而是常常要顺手拆出内部字段。

`match/case` 牺牲了一部分简单性，换来的是“形状、绑定、限制”同时出现在分支入口。

## 9. 示例

文件：

```text
pep-book/examples/pattern_matching_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/pattern_matching_example.py
```

运行后重点观察：映射模式如何提前暴露事件字段，序列模式如何拆位置，类模式如何读取对象属性，guard 如何在形状匹配后继续筛选。

## 10. 小结

结构化模式匹配不是 Python 版 `switch`。

它把形状判断、名字绑定和后续条件放到分支入口。代码围绕数据结构分流时，这会让分支意图更清楚；代码只是做普通布尔判断时，`if/elif` 往往更直接。

## 练习：守卫能挪到下一行吗？

将捕获分支的守卫移到后一个常量分支。预测编译结果。再分别用 `{"type": "click", "y": 3}` 调用两个版本的 `describe`。如果接口承诺缺键就报错，你选哪一个？

对照答案：前一个分支变成无守卫的不可反驳分支，编译失败，与第二个条件真假无关。这个事件缺 `x`，原版下标会抛 `KeyError`，映射模式失配后得到 `unknown`。要守住旧契约，保留下标检查或显式报错。

## 参考资料

- PEP 634: https://peps.python.org/pep-0634/
- PEP 635: https://peps.python.org/pep-0635/
- PEP 636: https://peps.python.org/pep-0636/
- Python match statement: https://docs.python.org/3/reference/compound_stmts.html#the-match-statement
- 不可反驳的分支： https://docs.python.org/3.11/reference/compound_stmts.html#irrefutable-case-blocks
