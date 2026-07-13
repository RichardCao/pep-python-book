# 第 34 节 PEP 673：Self 类型

## 1. 本节问题

很多 API 会返回 `self`，尤其是 builder 和 fluent API。麻烦的是：子类调用基类方法后，类型检查器是否还能知道它仍然是那个子类。

PEP 673 的标题是 `Self Type`，目标版本是 Python 3.11。

它让返回当前实例类型的 API 不再需要手写 bound TypeVar。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 673 |
| Title | Self Type |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

`Self` 位于 `typing` 模块。

## 3. 旧写法

```python
from typing import TypeVar

SelfShape = TypeVar("SelfShape", bound="Shape")


class Shape:
    def set_scale(self: SelfShape, scale: float) -> SelfShape:
        ...
```

这种写法能保留子类类型，但很重。

## 4. Self 写法

```python
from typing import Self


class Shape:
    def set_scale(self, scale: float) -> Self:
        self.scale = scale
        return self
```

`Self` 等价于绑定到当前类的 TypeVar。

## 5. fluent API

```python
class Circle(Shape):
    def set_radius(self, radius: float) -> Self:
        self.radius = radius
        return self
```

`Circle().set_scale(2.0)` 之后仍应被视作 `Circle`。

这让链式调用保持精确类型。

## 6. classmethod

```python
class Shape:
    def __init__(self, scale: float) -> None:
        self.scale = scale

    @classmethod
    def from_config(cls, config: dict[str, float]) -> Self:
        return cls(config["scale"])
```

`Circle.from_config()` 应返回 `Circle`。

Self 比 `cls: type[SelfT]` 写法更直观。

## 7. 参数和属性

```python
class Shape:
    def same_scale(self, other: Self) -> bool:
        ...
```

```python
class Node:
    next: Self | None
```

这些写法表达接收者的同一具体类型约束。如果方法只是接受任意 `Shape`，就不要写 `other: Self`；`Circle().same_scale(Shape(...))` 应该被类型检查器拒绝。

## 8. 无效位置

`Self` 只能在类上下文中使用。

不适合：

```text
类外函数
staticmethod
metaclass
Self[int]
类型别名里裸用 Self
```

需要这些形态时，用显式类型或 TypeVar。

## 9. 示例

文件：

```text
pep-book/examples/self_type_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/self_type_example.py
```

示例展示链式 API 和 classmethod 工厂。

## 10. 工程结论

适合 Self：

```text
builder
fluent API
返回 self 的 mutator
classmethod 工厂
自引用结构
```

如果方法返回固定基类或另一个类，不要标成 `Self`。

PEP 673 是历史设计文档。Self 的当前规范看 typing specs，运行时入口看 Python 的 `typing.Self` 文档。

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候返回值应该标成 Self
Self 和 bound TypeVar 解决的是同一类什么问题
classmethod 工厂为什么适合 Self
参数或属性里的 Self 是否真的要求接收者的同一具体类型
什么时候返回固定基类或另一个类就不该用 Self
```

## 12. 参考资料

- PEP 673: https://peps.python.org/pep-0673/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python Self docs: https://docs.python.org/3/library/typing.html#typing.Self
