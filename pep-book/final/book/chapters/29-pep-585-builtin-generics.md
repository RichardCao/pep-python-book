# 第 29 章 PEP 585：内置集合泛型

## 1. 本章问题

早期类型提示让我们在运行时写 `list`，在类型里写 `typing.List`。这种分裂不只是审美问题，它增加了导入、迁移和教学成本。

PEP 585 的标题是 `Type Hinting Generics In Standard Collections`，目标版本是 Python 3.9。

它让标准集合类型支持泛型参数，减少 `typing.List`、`typing.Dict` 这类旧别名的使用。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 585 |
| Title | Type Hinting Generics In Standard Collections |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.9 |

核心机制是 `__class_getitem__()`。

## 3. 旧写法

```python
from typing import Dict, List

names: List[str]
index: Dict[str, int]
```

这让运行时类型和类型标注名称分裂。

## 4. 新写法

```python
names: list[str]
index: dict[str, int]
```

这和 Python 用户日常使用的类型名字一致。

## 5. GenericAlias

```python
alias = list[str]
```

运行时得到 `types.GenericAlias`。

可以观察：

```python
alias.__origin__
alias.__args__
```

它保留类型参数，便于 introspection。

## 6. isinstance 边界

参数化泛型不能用于：

```python
isinstance(["a"], list[str])
```

这会抛 `TypeError`。

试试 `value = [3]`。这次 `isinstance` 只问它是不是列表：

```python
isinstance(value, list)
```

元素类型仍由静态工具或专门校验代码处理。

### 沿着一个名字查三次

```python
from typing import get_args

names: list[str] = [3]
print(get_args(list[str]))
print(type(names), all(isinstance(item, str) for item in names))
```

别名的参数是 `str`，对象的类是 `list`，逐项检查却得到 `False`。mypy 在构造列表的那一行报 `list-item`。若数据来自外部，先判断容器，再检查每个元素。拿 `list[str]` 直接当 `isinstance` 的第二个参数会报错，第 31 章会看到一种把错藏起来的方式。

## 7. 支持范围

PEP 585 覆盖：

```text
list
dict
tuple
set
frozenset
type
collections.deque
collections.abc.Iterable
collections.abc.Mapping
collections.abc.Callable
```

以及更多标准库集合和 ABC。

## 8. 旧别名迁移

从 Python 3.9 起，`typing.List` 等旧集合别名进入 deprecated 路径。

不会发运行时 `DeprecationWarning`。

类型检查器可以在目标版本为 3.9+ 时提醒。

deprecated 不等于今天不能用。库代码仍要看最低 Python 版本、类型检查器目标版本和用户兼容性。

## 9. 版本边界

应用项目若最低版本是 Python 3.9+，可以直接使用内置集合泛型。

库项目要看支持矩阵。

`from __future__ import annotations` 可以缓解注解求值问题，但不能让所有运行时类型表达式都在旧版本可用。

## 10. 示例

文件：

```text
pep-book/examples/builtin_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/builtin_generics_example.py
```

示例展示 `GenericAlias`、`__origin__`、`__args__` 和 `isinstance()` 限制。

## 11. 工程结论

Python 3.9+ 项目优先写：

```python
list[str]
dict[str, int]
tuple[int, ...]
```

旧版本项目继续使用 `typing.List` 等兼容写法。

PEP 585 让类型语法更接近 Python 本身。

PEP 585 是历史设计文档。今天查运行时细节，应看 Python 文档里的 `types.GenericAlias` 和 `__class_getitem__()` 相关说明。

## 练习：空列表通过了检查

`all(isinstance(item, str) for item in [])` 得到什么？能反推出它的声明类型吗？

对照答案：得到 `True`，因为没有反例。既不能还原原始注解，也不能保证以后追加的值符合约定。

## 参考资料

- PEP 585: https://peps.python.org/pep-0585/
- Python typing docs: https://docs.python.org/3/library/typing.html
- Python types docs: https://docs.python.org/3/library/types.html#types.GenericAlias
- Typing historical generics spec: https://typing.python.org/en/latest/spec/historical.html#generics-in-standard-collections
