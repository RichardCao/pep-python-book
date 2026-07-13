# 第 32 节 PEP 612：ParamSpec

## 1. 本节问题

装饰器常常声称自己只是“包一层”，但类型检查器看到的可能是一段丢失参数信息的新函数。PEP 612 要解决的是：高阶函数怎样保留被包装 callable 的参数形状。

PEP 612 的标题是 `Parameter Specification Variables`，目标版本是 Python 3.10。

它解决高阶函数和装饰器的参数类型转发问题。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 612 |
| Title | Parameter Specification Variables |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面提示当前规范应看 typing specs。

## 3. Callable 的限制

```python
Callable[[int, str], bool]
```

可以表达固定参数列表。

```python
Callable[..., R]
```

表示不检查参数。

装饰器常需要“保留原函数参数列表”，这两种都不够。

差异在这里：`Callable[..., R]` 下，装饰后的函数参数错误可能漏掉；`Callable[P, R]` 会把原函数参数列表带到返回的 callable 上，调用方仍会被检查。

## 4. ParamSpec

```python
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def trace(func: Callable[P, R]) -> Callable[P, R]:
    ...
```

`P` 表示 callable 的参数规范。

`R` 表示返回值类型。

## 5. P.args 和 P.kwargs

wrapper 内部：

```python
def trace(func: Callable[P, R]) -> Callable[P, R]:
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        return func(*args, **kwargs)
    return inner
```

`P.args` 和 `P.kwargs` 用于标注参数转发。

它们不应被当成普通类型使用。

## 6. Concatenate

`Concatenate` 表达参数列表前缀。

```python
class Request:
    ...


Callable[Concatenate[Request, P], R]
```

表示 callable 第一个参数是 `Request`，后面接参数列表 `P`。

这适合依赖注入装饰器。

它主要处理前缀参数，不是任意位置增删参数的通用签名编辑器。

## 7. 使用位置

ParamSpec 主要出现在：

```text
Callable[P, R]
Callable[Concatenate[X, P], R]
*args: P.args
**kwargs: P.kwargs
```

不能像普通类型变量一样随便放进 `list[P]`。

## 8. 示例

文件：

```text
pep-book/examples/paramspec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/paramspec_example.py
```

示例展示透明装饰器保留调用方式。

## 9. 工程结论

适合 ParamSpec：

```text
透明装饰器
日志、重试、计时 wrapper
参数转发高阶函数
依赖注入装饰器
```

运行时保留签名还需要 `functools.wraps` 或框架级签名处理。

ParamSpec 解决的是静态类型关系。

签名保留效果，需要用 mypy、pyright 这类型检查器观察错误提示。

## 10. 读完应能判断

读完这一节，我们应该能判断：

```text
Callable[..., R] 什么时候太松
ParamSpec 表达的是参数列表而不是普通类型值
P.args 和 P.kwargs 只能在哪类 wrapper 场景里使用
Concatenate 适合表达哪种参数注入或剥离
什么时候 callback Protocol 比 ParamSpec 更清楚
```

## 11. 参考资料

- PEP 612: https://peps.python.org/pep-0612/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python ParamSpec docs: https://docs.python.org/3/library/typing.html#typing.ParamSpec
