# 第 33 章 PEP 646：可变长度泛型

## 1. 本章问题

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

## 3. 给一张照片加上批次轴

先读报错：`draw(stack)` 的实参是 `Array[Batch, Height, Width]`，接口要的是 `Array[Height, Width]`。照片没变，怎么不能画了？想象画板把第一轴当作行号。批处理接口却用它选择第几张照片，哪怕只装一张也多出一层。

```python
from typing import Generic, TypeVarTuple

Shape = TypeVarTuple("Shape")

class Height: pass
class Width: pass
class Batch: pass
class Array(Generic[*Shape]): pass

def batch(image: Array[*Shape]) -> Array[Batch, *Shape]:
    return Array()

def draw(image: Array[Height, Width]) -> None: pass

photo = Array[Height, Width]()
stack = batch(photo)
draw(photo)
draw(stack)
```

这是一个只模拟类型关系的库，函数没有真的装载图像。按前言运行 `type_lab.py`。mypy 2.5.0 接受第一处调用，在第二处给出 `arg-type`。解释器却能执行到结尾。把最后一行换成 `draw(Array[Width, Height]())`，仍报错。这一次数量恰好对上，错在轴的次序。

## 4. 让尾部原样通过

普通类型变量占一个位置。如果 `batch` 只接受照片，逐个写出轴就够了。现在让它也能接收单轴向量。输入的轴数变了，输出仍满足一个不变量：去掉第一轴，剩下的轴与输入逐个对应。`Shape` 用来记这一整串类型，`*Shape` 把它们放回参数列表。

## 5. 两种拼法

从 `typing` 导入 `Unpack` 后，`Unpack[Shape]` 也能表达展开。读到 `Generic[Unpack[Shape]]`，可以和上例的 `Generic[*Shape]` 对照。无论哪一种，都没有把照片的实际高度写进类型。入口还得检查数组的 `shape`，例如同时要求两轴及尺寸 `(480, 640)`。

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

## 练习：两张正方形照片

把两根轴都标成 `int`，再交换它们，检查器还能识别吗？改回有名字的轴就能验证像素数吗？

对照答案：两个位置都是 `int` 时，交换不改变类型。独立的轴类型能保住次序，却不会测量像素。正方形转置甚至连尺寸都不变，若还要检查方向，须有可靠的轴标签或内容约定。

## 参考资料

- PEP 646: https://peps.python.org/pep-0646/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python TypeVarTuple docs: https://docs.python.org/3/library/typing.html#typing.TypeVarTuple
