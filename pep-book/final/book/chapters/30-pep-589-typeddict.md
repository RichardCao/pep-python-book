# 第 30 节 PEP 589：TypedDict

## 1. 本节问题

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

类型检查器应拒绝：

```python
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

## 6. total

默认所有 key required。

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

后续 typing 规范加入了更细粒度的 `Required` 和 `NotRequired`。例如：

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

但 value type 是 invariant，因为字典可变。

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

当前 typing spec 对带 `extra_items` 的 TypedDict 还有更细的 `dict[str, VT]` 子类型例外。本节先保留日常工程判断：固定结构字典不要随便传给会任意改写普通 dict 的 API。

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

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候 dict 的 key 结构稳定到值得写 TypedDict
TypedDict 为什么运行时仍然只是普通 dict
total=False、Required、NotRequired 分别表达哪种 key 存在性
为什么 TypedDict 不能随便当作 dict[str, T] 传递
什么时候应该使用运行时 schema 校验而不是只靠 TypedDict
```

## 13. 参考资料

- PEP 589: https://peps.python.org/pep-0589/
- Typing TypedDict spec: https://typing.python.org/en/latest/spec/typeddict.html
- Python TypedDict docs: https://docs.python.org/3/library/typing.html#typing.TypedDict
