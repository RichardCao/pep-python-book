# 第 15 节 PEP 634/635/636：结构化模式匹配

## 1. 本节问题

前几节依次讨论了声明现场的函数变换、字符串现场的表达式、表达式内部的名字绑定、调用签名里的参数名边界。到了 `match/case`，问题从“表达式怎么写”变成“分支入口应该暴露多少数据结构”。

`match/case` 最容易被误读成 Python 版 `switch`。这个入口能帮助我们认出分支语法，却解释不了最关键的行为：`case x` 为什么几乎什么都能匹配？

这一节先从这个反直觉点进入。结构化模式匹配不只比较一个值；它先描述数据形状，再把形状里的部分绑定成名字，最后用条件继续收窄。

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

## 练习

1. 把一个处理字典事件的 `if/elif` 改成 `match/case`，观察哪些字段被提前暴露。
2. 写一个 `case name:`，再改成 `case Color.RED:`，比较捕获模式和常量模式。
3. 给类加上 `__match_args__`，再用关键字类模式重写一遍，比较哪种更适合公开 API。

## 参考资料

- PEP 634: https://peps.python.org/pep-0634/
- PEP 635: https://peps.python.org/pep-0635/
- PEP 636: https://peps.python.org/pep-0636/
- Python match statement: https://docs.python.org/3/reference/compound_stmts.html#the-match-statement

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
某个分支是否真的围绕数据形状展开
裸名字在 case 中是捕获还是常量引用
映射模式是在做局部提取还是完整校验
guard 是否让条件更清楚，而不是把分支写复杂
普通 if 是否已经比 match 更直接
```
