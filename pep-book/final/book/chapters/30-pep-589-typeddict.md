# 第 30 章 PEP 589：TypedDict

## 1. 本章问题

很多 JSON-like 字典不是随意的键值袋。它们有固定 key、每个 key 有自己的值类型，有些 key 还可能缺省。PEP 589 让这种形状能被类型检查器看见。

PEP 589 的标题是 `TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys`，目标版本是 Python 3.8。

它解决 JSON-like 字典的静态类型问题。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 589 |
| Title | TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

TypedDict 的运行时对象仍是普通 `dict`。

## 3. 基本模型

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

## 4. 类型检查

先建一个符合声明的字典。下面最后两行分别多写一个键、把年份改成字符串，类型检查器都应拒绝：

```python
movie: Movie = {"name": "Blade Runner", "year": 1982}
movie["director"] = "Ridley Scott"
movie["year"] = "1982"
```

第一个是未知 key，第二个是值类型错误。

## 5. 运行时行为

```python
m = Movie(name="Blade Runner", year=1982)
type(m)
```

返回 `dict`。

TypedDict 不能用于普通 `isinstance()`。

### 找回那条坏掉的点击事件

第 15 章中，`{"type": "click", "x": 2}` 走到了 `unknown`。现在假设业务方要区分“不认识的事件”和“已损坏的点击”。在可信代码里先写清承诺：

```python
from typing import TypedDict

class Click(TypedDict):
    type: str
    x: int
    y: int

event: Click = {"type": "click", "x": 2}
```

mypy 在赋值处报 `typeddict-item`，指出少了 `y`。解释器照样造出字典，直到执行 `event["y"]` 才抛 `KeyError`。若调用者来自网络，错误不在源码里，没有检查器会预先读到那个包。

让入口接收 `object`，成功时才造一个新字典。这里接受字典及其子类，忽略多余字段。坐标要求类型恰好是 `int`，所以 `0` 合格，`False` 和自定义 `int` 子类的实例都不合格。

```python
def parse_click(raw: object) -> Click:
    if not isinstance(raw, dict) or raw.get("type") != "click":
        raise ValueError("not a click")
    left, top = raw.get("x"), raw.get("y")
    if type(left) is not int or type(top) is not int:
        raise ValueError("bad coordinates")
    return {"type": "click", "x": left, "y": top}
```

现在缺键会在入口得到 `bad coordinates`。这是有意更改失败约定，不是 `TypedDict` 自动加上的保护。若要沿用旧接口对缺键抛 `KeyError` 的约定，就不能悄悄换成这套入口。

## 6. total

下面几段分别试验，沿用 `TypedDict` 的导入。默认情况下，这里声明的两个键都必填。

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

后续规范又加入 `Required` 和 `NotRequired`。在 Python 3.11 及以上，可直接从 `typing` 导入：

```python
from typing import Required, TypedDict

class MoviePatch(TypedDict, total=False):
    name: Required[str]
    year: int
```

这表示整体默认可以缺 key，但 `name` 必须存在。这个能力属于 PEP 589 之后的演进，当前细节应看 typing specs 和 Python 文档。

## 7. 继承

TypedDict 可以继承 TypedDict：

```python
class BookBasedMovie(Movie):
    based_on: str
```

不能混合继承普通类。

字段类型不能在子类型里随意改写。

## 8. 结构兼容

TypedDict 使用结构兼容。

先看可写的必填项。假设来源的 `name` 是 `str`，目标的 `name` 是 `object`。若允许这样赋值，接手的人就能往原字典写入整数，破坏来源的约定。所以这里的值类型是不变的。

若目标把同一项声明为 `name: ReadOnly[object]`，它只能读，来源的 `str` 就够用了。`ReadOnly` 在 Python 3.13 加入 `typing`；本书的 3.11 实验从 `typing_extensions` 导入。只读约束由检查器执行，并不会冻结字典。

required 和 non-required key 之间也不能随便互换。

这些限制来自运行时安全：调用者可能删除 key、写入新值或通过结构子类型隐藏字段。

## 9. 和 dict 的关系

TypedDict 通常不兼容任意 `dict[str, T]`。

普通 dict 可以：

```text
clear()
添加任意 key
删除 required key
```

这会破坏 TypedDict 的固定结构。

当前 typing spec 对带 `extra_items` 的 TypedDict 还有更细的 `dict[str, VT]` 子类型例外。本章先保留日常工程判断：固定结构字典不要随便传给会任意改写普通 dict 的 API。

## 10. 示例

文件：

```text
pep-book/examples/typeddict_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/typeddict_example.py
```

示例展示 TypedDict 类型对象、普通 dict 运行时结果和 `__annotations__`。

## 11. 工程结论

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

## 练习：两个看起来都像整数的值

分别让完整事件的 `y` 等于 0 和 `False`，其余字段不变。入口如何处理？

对照答案：0 保留，`False` 被拒。只写真假判断会误伤 0，只写 `isinstance(top, int)` 会接受布尔值。

## 参考资料

- PEP 589: https://peps.python.org/pep-0589/
- Typing TypedDict spec: https://typing.python.org/en/latest/spec/typeddict.html
- Python TypedDict docs: https://docs.python.org/3/library/typing.html#typing.TypedDict
