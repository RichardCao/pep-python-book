# 第 34 章 PEP 673：Self 类型

## 1. 本章问题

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
        self.scale = scale
        return self
```

这种写法能保留子类类型，但很重。

## 4. Self 写法

```python
from typing import Self

class Shape:
    def __init__(self, scale: float = 1.0) -> None:
        self.scale = scale

    @classmethod
    def from_config(cls, config: dict[str, float]) -> Self:
        return cls(config["scale"])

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
circle = Circle.from_config({"scale": 2.0}).set_radius(4.0)
print(type(circle).__name__, circle.scale, circle.radius)
```

输出 `Circle 2.0 4.0`。`from_config` 里的 `cls` 收到 `Circle`，接着才能调用子类独有的 `set_radius`。

Self 比 `cls: type[SelfT]` 写法更直观。

### 一行代码就能拆穿工厂的承诺

下面是独立反例，请另开一个文件：

```python
from typing import Self

class Shape:
    @classmethod
    def make(cls) -> Self:
        return Shape()

class Circle(Shape):
    def radius(self):
        return 1

item = Circle.make()
print(type(item).__name__)
```

按标注，调用者可以接着写 `item.radius()`。实际打印 `Shape`，再调用就报 `AttributeError`。mypy 在工厂的 `return Shape()` 处报告 `return-value`。若子类都能无参构造，换成 `return cls()` 就能履约。若工厂的职责恰恰是把各种输入归一为基类，请直接声明 `-> Shape`，在类体内注意前向引用。

## 7. 参数和属性

下面重新定义 `Shape`，沿用 `from typing import Self`。比较前要先给两个实例的 `scale` 赋值。

```python
class Shape:
    scale: float
    def same_scale(self, other: Self) -> bool:
        return self.scale == other.scale
```

```python
class Node:
    next: Self | None
```

`other: Self` 按接收者的静态类型约束参数，并不要求两个对象的运行时类型完全相等。若 `Circle` 继承这里的 `Shape`，`Circle().same_scale(Shape())` 就不满足约定；想接受任意形状，参数应标为 `"Shape"`。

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

## 练习：子类要求必填半径

若 `Circle` 的构造器必须给半径，直接改成 `cls()` 就够了吗？

对照答案：仍会缺实参。要统一构造约定、传入半径或让子类覆写工厂。`Self` 只表达返回对象与接收者的类型关系。

## 参考资料

- PEP 673: https://peps.python.org/pep-0673/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python Self docs: https://docs.python.org/3/library/typing.html#typing.Self
