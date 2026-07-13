# 第 27 节 PEP 526：变量注解

## 1. 本节问题

PEP 484 把函数参数和返回值的类型约定写进注解，但变量仍常常躲在注释里。空列表、稍后赋值的属性、类变量和实例变量，都需要一个更稳定的表达位置。

PEP 526 的标题是 `Syntax for Variable Annotations`，目标版本是 Python 3.6。

它延续 PEP 484，把类型提示从函数参数和返回值扩展到变量、类变量和实例变量。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 526 |
| Title | Syntax for Variable Annotations |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.6 |

PEP 页面说明它是历史文档，当前规范应参考 typing specs 和 Python 文档。

## 3. type comment 的局限

PEP 484 支持：

```python
items = []  # type: List[int]
```

这种写法能服务类型检查器，但它仍是注释。

问题包括：

```text
编辑器高亮不一致
AST 不能直接表达
未初始化变量难写
普通注释和类型注释混在一起
运行时读取困难
```

PEP 526 将变量注解变成语法。

## 4. 基本语法

```python
count: int
names: list[str] = []
```

这里用了现代 Python 写法。PEP 526 目标版本是 Python 3.6，当时常见写法仍是 `typing.List[str]`；内置集合泛型来自后续 PEP 585。

三种写法在类型意义上对应：

```python
var = value  # type: annotation
var: annotation
var: annotation = value
```

变量注解不自动赋值。

## 5. 未初始化变量

模块中：

```python
x: int
print(x)
```

会抛 `NameError`。

函数中：

```python
def f():
    x: int
    print(x)
```

会抛 `UnboundLocalError`，因为注解使 `x` 成为局部变量。

## 6. __annotations__

模块级和类级的简单名字注解会写入 `__annotations__`。

```python
class User:
    name: str
    age: int = 0
```

```python
User.__annotations__
```

可看到字段到注解的映射。

局部变量注解不创建函数调用级别的 `__annotations__`。

## 7. ClassVar

```python
from typing import ClassVar


class Starship:
    damage: int
    stats: ClassVar[dict[str, int]] = {}
```

`ClassVar` 告诉类型检查器 `stats` 属于类，不应在实例上赋值。

运行时不会强制这一点。

## 8. 表达式注解

PEP 526 允许某些表达式目标：

```python
obj.x: int = 0
data["x"]: int = 0
```

但这些注解主要给类型检查器看。

只有模块和类作用域里的简单名字注解会进入 `__annotations__`。

按本书示例使用的 Python 3.11 普通语义，在没有启用 postponed annotations 时，模块和类作用域里的注解表达式会被求值。启用 `from __future__ import annotations` 或遇到不同版本的注解求值策略时，存储和求值行为会改变。工程上如果要消费注解，优先使用 `typing.get_type_hints()` 并查当前 typing 文档，不要手写解析 `__annotations__`。

## 9. 不允许的位置

不能写：

```python
global x: int
```

也不能在 tuple unpacking 里逐个标：

```python
name: str, age: int = row
```

推荐先声明，再解包：

```python
name: str
age: int
name, age = row
```

## 10. 示例

文件：

```text
pep-book/examples/variable_annotations_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variable_annotations_example.py
```

示例展示 `__annotations__`、`ClassVar` 和未初始化局部变量行为。

## 11. 工程结论

变量注解适合：

```text
空容器
稍后赋值
类属性
ClassVar 区分
stub 文件
```

不适合把所有局部变量都标满。

PEP 526 的价值在于给类型工具稳定语法，不在于引入变量声明制度。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
变量注解和赋值是不是两件事
什么时候空容器或稍后赋值需要显式变量注解
为什么局部变量注解会影响作用域判断
ClassVar 解决的是类变量和实例变量的哪条边界
什么时候应该用 get_type_hints 而不是直接消费 __annotations__
```

## 13. 参考资料

- PEP 526: https://peps.python.org/pep-0526/
- Typing specification: https://typing.python.org/en/latest/spec/index.html
- Python typing docs: https://docs.python.org/3/library/typing.html
