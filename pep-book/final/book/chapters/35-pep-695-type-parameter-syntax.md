# 第 35 节 PEP 695：类型参数语法

## 1. 本节问题

旧式泛型写法先在模块里造 `TypeVar`，再在函数、类或别名里引用它。类型参数明明属于声明本身，却常常散落在声明之外。

PEP 695 的标题是 `Type Parameter Syntax`，目标版本是 Python 3.12。

它是本书类型系统部分的收尾章节。前面几节已经讨论了 `ParamSpec`、`TypeVarTuple` 和旧式 `TypeVar` 的写法，PEP 695 把类型参数声明放进函数、类和类型别名现场。`Union` 和 `Self` 仍是各自独立的类型表达能力，不属于 PEP 695 的类型参数列表。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 695 |
| Title | Type Parameter Syntax |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.12 |

PEP 695 页面说明它是历史文档。现行类型规范要看 typing spec 和 Python 文档。

## 3. 旧泛型声明

PEP 695 之前，泛型函数和类通常依赖 `TypeVar`：

```python
from typing import Generic, TypeVar

T = TypeVar("T")


def first(items: list[T]) -> T:
    return items[0]


class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
```

这套写法能表达泛型，但 `T` 的声明离使用点较远。读代码时要在模块顶部、函数签名和类继承列表之间跳转。

## 4. 新类型参数列表

PEP 695 允许把类型参数写在名称后：

```python
def first[T](items: list[T]) -> T:
    return items[0]
```

类也一样：

```python
class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value
```

类型参数属于当前声明。这个作用域变化能减少旧式 `TypeVar` 在模块级别扩散的问题。

## 5. type 语句

PEP 695 引入 `type` 语句：

```python
type JsonObject = dict[str, object]
type Response[T] = dict[str, T] | list[T]
```

这里的 `type` 是软关键字。类型别名在运行时对应 `typing.TypeAliasType`，值采用惰性求值。

这个设计让“类型别名”从约定变成语法结构。工具不再需要靠上下文猜测某个赋值是不是类型别名。

惰性求值发生在别名的 `__value__` 被访问时，不是说普通变量赋值也会惰性执行。

## 6. 上界和约束

上界写法：

```python
class TextBox[T: str]:
    ...
```

约束写法：

```python
class AnyStrBox[T: (str, bytes)]:
    ...
```

它们对应旧式 `TypeVar("T", bound=str)` 和 `TypeVar("T", str, bytes)`。

bound 是上界，表示 T 必须是某个类型的子类型；constraints 是若干候选中的一个，不是“任意子类型都可以”。

## 7. 高级类型参数

`TypeVarTuple` 使用 `*`：

```python
class Array[*Shape]:
    ...
```

`ParamSpec` 使用 `**`：

```python
from collections.abc import Callable


def add_logging[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    ...
```

PEP 695 没有抹掉这些高级概念。它给它们提供了统一入口。

## 8. 不要混用 Generic

使用新语法后：

```python
class Box[T]:
    ...
```

不要再写：

```python
class Box[T](Generic[T]):
    ...
```

PEP 695 规定这种混用会产生运行时错误。

## 9. 迁移策略

Python 3.12 之前不能解析 PEP 695 语法。多版本库需要继续使用旧写法，或在只给类型检查器读取的 stub 文件中尝试新语法。

Python 3.12 及以后，新代码可以优先写类型参数列表。迁移旧代码时要同步检查：

```text
运行时 Python 版本
类型检查器版本
CI 矩阵
打包声明里的 Requires-Python
公开泛型 API 的方差行为
```

旧式 `TypeVar(..., covariant=True)` 或 `contravariant=True` 依赖显式方差时，不能机械替换成新语法；新语法会使用方差推断，必须跑类型检查器和下游兼容测试。

## 10. 示例

文件：

```text
pep-book/examples/type_parameter_syntax_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_parameter_syntax_example.py
```

示例在 Python 3.11 下展示代码片段，在 Python 3.12 及以后会尝试编译 PEP 695 语法。

## 11. 工程结论

PEP 695 改善的是泛型声明的局部性。类型参数写在声明位置，读者不用先扫描模块级 `TypeVar`。`type` 语句让类型别名成为清晰语法节点。对于已经采用类型检查的大型项目，这能减少很多类型层面的噪声。

具体说，读者不必先到模块顶部找 `T = TypeVar("T")`，工具也能直接识别 `type Response[T] = ...` 是类型别名。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候类型参数应该写进声明现场
新语法和旧式 TypeVar/Generic 写法能否混用
type 语句和普通赋值别名有什么区别
Python 3.12 版本边界会怎样影响库代码迁移
类型检查器版本、CI 版本和 Requires-Python 是否已经对齐
```

## 13. 参考资料

- PEP 695: https://peps.python.org/pep-0695/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Typing aliases spec: https://typing.python.org/en/latest/spec/aliases.html
- Python type parameter lists: https://docs.python.org/3/reference/compound_stmts.html#type-params
- Python type statement: https://docs.python.org/3/reference/simple_stmts.html#the-type-statement
- Python TypeAliasType docs: https://docs.python.org/3/library/typing.html#typing.TypeAliasType
