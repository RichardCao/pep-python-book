# 第 33 节 PEP 646：可变长度泛型

## 1. 本节问题

普通 `TypeVar` 只能代表一个类型参数。数组形状、张量维度和 schema 这类问题，经常需要表达“一组数量可变的类型参数”。

PEP 646 的标题是 `Variadic Generics`，目标版本是 Python 3.11。

它扩展了泛型系统，让类型参数可以是一组长度可变的参数。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 646 |
| Title | Variadic Generics |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

它主要服务库作者和复杂类型建模。

## 3. 普通 TypeVar 的限制

```python
T = TypeVar("T")
```

普通 TypeVar 代表一个类型参数。

数组形状这类场景可能需要：

```python
Array[Height, Width]
Array[Batch, Height, Width]
```

参数数量不固定。

## 4. TypeVarTuple

```python
from typing import TypeVarTuple

Shape = TypeVarTuple("Shape")
```

`Shape` 代表一组类型变量。

## 5. Unpack

```python
from typing import Generic, TypeVarTuple, Unpack

Shape = TypeVarTuple("Shape")


class Array(Generic[Unpack[Shape]]):
    ...
```

`Unpack[Shape]` 将类型变量元组展开。

## 6. 和 tuple 的差异

`tuple[int, str]` 表示一个 tuple 值的结构。

`TypeVarTuple` 表示泛型参数列表的结构。

它工作在类型参数层面。

## 7. 限制

PEP 646 对使用位置保持保守。

同一类型参数列表最多只能有一个 `TypeVarTuple`，使用时必须 unpack；否则类型检查器无法判断参数该如何分配。

`TypeVarTuple` 也不是普通 TypeVar 的直接替代品。

## 8. gradual typing

未参数化的 variadic generic 可以和已参数化版本共存。

这让复杂泛型库能逐步迁移，不要求用户一次写全所有形状参数。

## 9. 示例

文件：

```text
pep-book/examples/variadic_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variadic_generics_example.py
```

示例展示 `TypeVarTuple`、`Unpack` 和参数化泛型的运行时元信息。

## 10. 工程结论

适合：

```text
数组和张量库
维度安全 API
schema 类型建模
高阶泛型库
```

多数应用层代码只需要读懂，不需要频繁编写。

PEP 646 是历史设计文档。TypeVarTuple 和 Unpack 的当前规则，应以 typing specs 和 Python `typing` 文档为准。

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
普通 TypeVar 和 TypeVarTuple 分别表达什么
Unpack[Shape] 或 *Shape 是在展开哪一层类型参数
为什么同一类型参数列表最多只能有一个 TypeVarTuple
哪些库作者场景真的需要 variadic generics
业务代码什么时候只需要读懂而不需要自己编写
```

## 12. 参考资料

- PEP 646: https://peps.python.org/pep-0646/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python TypeVarTuple docs: https://docs.python.org/3/library/typing.html#typing.TypeVarTuple
