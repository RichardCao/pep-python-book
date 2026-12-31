# 第 31 章 PEP 604：Union 类型表达式

## 1. 本章问题

PEP 484 让 Python 有了标准的 `Union` 和 `Optional`，但写法偏重。联合类型明明是在表达“几种可能之一”，代码却要先引入 `typing.Union`。

PEP 604 的标题是 `Allow writing union types as X | Y`，目标版本是 Python 3.10。

它属于类型语法改进。它把 `typing.Union[X, Y]` 写成 `X | Y`。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 604 |
| Title | Allow writing union types as X \| Y |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面说明当前文档应看 Python 的 Union Type 文档。

## 3. 旧写法

```python
from typing import Optional, Union

def parse(value: Union[int, str]) -> Optional[int]:
    ...
```

这能表达联合类型，但嵌套时很重。

## 4. 新写法

```python
def parse(value: int | str) -> int | None:
    ...
```

`X | Y` 等价于 `typing.Union[X, Y]`。

`T | None` 等价于 `typing.Optional[T]`。

## 5. 等价规则

```python
import typing

int | str == str | int
int | int == int
None | int == typing.Optional[int]
```

Union 的顺序不影响等价性。

## 6. 和 PEP 585 的组合

```python
list[int | str]
dict[str, int | None]
```

PEP 604 和 PEP 585 一起降低了 typing import 的噪音。

## 7. isinstance 和 issubclass

允许：

```python
isinstance("x", int | str)
issubclass(bool, int | float)
```

如果运行时真的要检查到 union 的某一项，那一项本身必须能用于 `isinstance()` 或 `issubclass()`。

以下两句请分开试，都会抛 `TypeError`：

```python
isinstance(["x"], list[int])
isinstance(["x"], int | list[int])
```

参数化泛型仍不能做运行时实例检查。

这里有 short-circuit 例外：`isinstance(1, int | list[int])` 会先命中 `int` 并返回 `True`，不会继续检查后面的参数化泛型；`isinstance(["x"], int | list[int])` 才会走到 `list[int]` 并抛 `TypeError`。

### 换一边，还是同一个集合吗？

```python
print((int | list[int]) == (list[int] | int))
print(isinstance(1, list[int] | int))
```

第一行是 `True`，第二行在 CPython 3.11 抛 `TypeError`。联合类型的相等规则不要求按顺序排列，逐个尝试候选的运行过程却可能在到达整数之前出错。实际筛选请把外层写成 `int | list`，再按第 29 章检查元素。

再分清静态问题。`type_lab.py` 给 `int | str` 赋字符串能过，赋 `None` 报 `assignment`。它检验的是可赋值性，不会替你运行上一行。

## 8. metaclass 边界

如果 metaclass 自定义 `__or__`，可能影响 `C | int`。

这说明 `|` 是运行时运算符，虽然常用于类型标注。

## 9. 示例

文件：

```text
pep-book/examples/union_types_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/union_types_example.py
```

示例展示 union 等价性、`isinstance()` 支持和参数化泛型边界。

## 10. 工程结论

Python 3.10+ 项目可优先使用：

```python
int | None
str | bytes
list[str | int]
```

库代码需要考虑最低 Python 版本。

PEP 604 让类型表达更像普通 Python 表达式。

工程上依赖它的等价性和 `isinstance()` 支持即可，不要把判断建立在 `type(int | str)` 这类具体运行时表示上；这些表示细节会随 Python 文档演进。

## 练习：先传一个整数就能验收吗？

对 `int | list[int]` 先传 1，再传空列表，分别预测结果。

对照答案：1 命中第一项。空列表要检查第二项，仍抛 `TypeError`；问题在参数化别名，和列表里有没有元素无关。

## 参考资料

- PEP 604: https://peps.python.org/pep-0604/
- Python Union Type docs: https://docs.python.org/3/library/stdtypes.html#types-union
