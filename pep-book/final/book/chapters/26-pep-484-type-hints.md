# 第 26 节 PEP 484：类型提示

## 1. 本节问题

前面我们看过运行时和并发模型。接下来进入类型系统：Python 仍然是动态语言，但大型项目需要让接口约定更容易被人和工具共同理解。

类型提示最容易被误解成运行时门禁。写了 `x: int`，Python 就会拒绝字符串。

先看一个反例：

```python
def add(x: int, y: int) -> int:
    return x + y


print(add("a", "b"))
```

普通运行时不会因为注解自动报错。这个事实能帮助我们把 PEP 484 放回正确位置：它没有把 Python 改造成强制静态类型语言，而是在标准化项目里的类型约定。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 484 |
| Title | Type Hints |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.5 |

PEP 484 是 Python 类型提示生态的基础。后续很多 typing PEP 都是在它提供的表达框架上继续扩展。

今天查具体 typing 规则时，应回到 Typing specification 和当前 Python 文档。PEP 484 更适合作为基础设计记录阅读。

## 3. 约定原来散在哪里

没有类型提示时，函数边界仍然有约定，只是散在不同地方：

```text
文档字符串
README
注释
变量命名
测试
调用示例
开发者记忆
```

小脚本可以靠上下文。公共库、多人项目、IDE 补全、重构和静态检查，需要更稳定的入口。

```python
def repeat(text: str, count: int) -> str:
    return text * count
```

这行注解不是运行时命令。它是协作信号。读代码的人、调用方和工具可以围绕同一套表达理解函数边界。

所以读 PEP 484 时要先放好边界：它是类型提示生态的基础设计记录，今天查具体规则应回到 Typing specification 和当前 Python 文档。后续 PEP 又继续改变了类型写法。

## 4. Any：给动态边界留出口

`Any` 表示这里暂时不约束具体类型：

```python
from typing import Any


def dump(value: Any) -> str:
    return repr(value)
```

它常出现在日志、调试、外部系统边界和迁移中的旧代码里。

这不是类型系统失败。它是渐进采用的前提。类型检查器遇到 `Any` 时，会在相关位置放宽检查。没有 `Any`，项目容易被迫在“全部精确”和“干脆不写”之间选择。

## 5. Union、Optional 与有限分叉

有些函数本来就允许多种输入，或者不总能返回有效值：

```python
from typing import Optional, Union


def parse(raw: str) -> Optional[int]:
    ...


def normalize(value: Union[str, bytes]) -> str:
    ...
```

现代 Python 可以写作 `int | None`、`str | bytes`，这是 PEP 604 之后的写法。但 PEP 484 的 `Optional` 和 `Union` 仍然是理解早期类型生态和旧代码的基础。

## 6. TypeVar：表达关系

有些类型信息描述的是几个位置之间的关系：

```python
from typing import TypeVar


T = TypeVar("T")


def first(items: list[T]) -> T:
    return items[0]
```

这里用的是现代 Python 写法。PEP 484 时代常见的是 `typing.List[T]`；内置集合支持 `list[T]` 是后续 PEP 585 带来的写法。

`T` 表达的是：列表元素是什么类型，返回值就是什么类型。

这种关系如果只写在文档里，很容易和代码漂移。写进签名后，检查器有机会发现调用方的误解。

## 7. Callable：函数值也有边界

Python 里函数经常作为值传递。只说“这里需要一个函数”不够，还要说明它接收什么、返回什么。

```python
from collections.abc import Callable


def run(task: Callable[[str], int], name: str) -> int:
    return task(name)
```

这里同样用了现代导入位置；PEP 484 原始材料里更常见的是 `typing.Callable`。

这对回调、装饰器、任务调度尤其重要。

## 8. stub 文件：类型信息不必绑死运行时代码

`.pyi` stub 文件允许库单独提供类型信息。

它适合：

```text
C 扩展
动态生成属性的库
需要兼容旧运行时代码的项目
第三方类型补充包
```

stub 说明 PEP 484 不只是应用代码风格建议。它是库、工具和用户之间的接口协议。

## 9. 类型提示也会伤害可读性

不写类型曾经很合理，现在也仍然在一些场景合理。动态代码探索快，边界不用过早固定。

类型提示的问题通常出在两种情况：只写注解但不检查，类型变成过期注释；把动态边界硬压成复杂表达，签名比实现还难读。

所以类型提示不是越多越好。它应该优先放在协作成本高的地方：公共 API、跨模块数据结构、容易误用的函数、需要工具辅助理解的边界。

## 10. 示例

文件：

```text
pep-book/examples/type_hints_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_hints_example.py
```

运行后重点观察：注解存在时，普通运行时仍按 Python 原有语义执行；类型信息主要服务读者、IDE、检查器和文档工具。

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
类型提示是否在表达协作边界，而不是装饰代码
某个位置是否应该暂时使用 Any
泛型是否表达了真实的输入输出关系
复杂类型表达是否已经伤害可读性
是否需要配合类型检查器让注解保持可信
```

## 12. 参考资料

- PEP 484: https://peps.python.org/pep-0484/
- Python typing documentation: https://docs.python.org/3/library/typing.html
- Typing specification: https://typing.python.org/en/latest/spec/index.html
