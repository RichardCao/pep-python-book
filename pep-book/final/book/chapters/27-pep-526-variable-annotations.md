# 第 27 章 PEP 526：变量注解

## 1. 本章问题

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

PEP 484 支持类型注释。这里的 `List` 来自 `typing`，做静态检查前先 `from typing import List`：

```python
items = []  # type: List[int]
```

这种写法能服务类型检查器，但它仍是注释。

在 PEP 526 提出时，类型注释有几处不便：

```text
编辑器高亮不一致
缺少专门的带注解赋值节点
未初始化变量难写
普通注释和类型注释混在一起
运行时读取困难
```

在 Python 3.11 里，把上面那行存成字符串 `source`，导入 `ast` 后试试 `ast.parse(source).body[0].type_comment`。默认得到 `None`；给 `parse` 传 `type_comments=True`，同一个 `Assign` 节点的这个字段就能读出字符串 `'List[int]'`。PEP 526 的冒号写法则会生成 `AnnAssign` 节点。

## 4. 基本语法

```python
count: int
names: list[str] = []
```

这里用了现代 Python 写法。PEP 526 目标版本是 Python 3.6，当时常见写法仍是 `typing.List[str]`；内置集合泛型来自后续 PEP 585。

以下是三种独立写法的示意。`annotation` 代表类型，`value` 代表初值，只有第二种没赋值：

```python
var = value  # type: annotation
var: annotation
var: annotation = value
```

变量注解不自动赋值。

## 5. 未初始化变量

在还没给 `x` 赋过值的独立模块中：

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

定义时不报错。调用 `f()` 时会抛 `UnboundLocalError`，因为注解使 `x` 成为局部变量。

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

### 一个能看见的求值时刻

把下面几行存成独立文件。第一次不要加 future 导入，第二次在最前面加 `from __future__ import annotations`。

```python
def mark():
    print("evaluated")
    return int

class Card:
    count: mark()

print("defined", hasattr(Card, "count"))
print(Card.__annotations__)
```

这里故意让注解表达式有副作用，只观察解释器，不是推荐给检查器的类型写法。CPython 3.11 先打印 `evaluated`，再打印 `defined False`；3.14 默认推迟到读取注解时才打印 `evaluated`。加了 future 导入，两版都保留字符串 `'mark()'`，直接读字典不调用它。需要消费注解时，3.14 可查 `annotationlib`，求值前要信任来源。 直接看 `__annotations__` 和用 `typing.get_type_hints(Card)` 解析字符串、查找名字是两件事；后者也可能执行代码。

模块顶层的 `count: int` 没有为名字赋值；同样的声明在类体不创建属性，在函数里却会影响局部名字的判定。静态实验另用合法类型 `int`，再赋字符串会报 `assignment`。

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

PEP 526 也允许给属性和下标目标加注解。先执行 `from types import SimpleNamespace`，再令 `obj = SimpleNamespace()`、`data = {}`：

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

假设 `row = ("Ada", 18)`，可先声明，再解包：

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

## 练习：外面明明有 count

在模块里令 `count = 7`。函数体只有 `count: int` 和 `return count`。会返回 7 吗？

对照答案：会抛 `UnboundLocalError`。局部注解让编译器按局部名字处理，运行时却没有赋值。推迟注解求值也不会补上这个值。

## 参考资料

- PEP 526: https://peps.python.org/pep-0526/
- Typing specification: https://typing.python.org/en/latest/spec/index.html
- Python typing docs: https://docs.python.org/3/library/typing.html
- 注解读取： https://docs.python.org/3.14/howto/annotations.html
- PEP 649: https://peps.python.org/pep-0649/
