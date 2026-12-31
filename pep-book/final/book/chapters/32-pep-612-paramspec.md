# 第 32 章 PEP 612：ParamSpec

## 1. 本章问题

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
from typing import Callable, TypeVar

R = TypeVar("R")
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

第 4 节只给出了签名。沿用那里的导入、`P` 和 `R`，这次把转发逻辑补全：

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
from typing import Concatenate

class Request:
    ...

Callable[Concatenate[Request, P], R]
```

这里沿用前面的 `P`、`R` 和 `Callable`。调用者可以按位置先传 `Request`，再传 `P` 中的参数。这个前缀没有承诺参数名，不能指望只写 `request=...` 也能调用。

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

### 交换一次实参

第 11 章的日志层需要转交实参时，最省力的类型写法是 `Callable[..., str]`。代价由下一位调用者承担。让两个包装器共享实现，区别只放在公开签名里。

```python
from functools import wraps
from typing import Callable, ParamSpec

Params = ParamSpec("Params")

def format_pep(number: int, title: str) -> str:
    return f"PEP {number}: {title}"

def trace(func: Callable[Params, str]) -> Callable[Params, str]:
    @wraps(func)
    def call(*args: Params.args, **kwargs: Params.kwargs) -> str:
        return func(*args, **kwargs)
    return call

def loose(func: Callable[..., str]) -> Callable[..., str]:
    return trace(func)

print(loose(format_pep)("ParamSpec", 612))
print(trace(format_pep)("ParamSpec", 612))
```

两行都打印 `PEP ParamSpec: 612`，包装后的名字也都是 `format_pep`。先给 `trace` 正确的 `(612, "ParamSpec")`，检查通过；调换位置，mypy 在 `trace` 的调用上分别指出两个 `arg-type`，却放过了 `loose`。

`wraps` 留下了 `__wrapped__` 等运行时线索，`inspect.signature` 默认可以沿这条线找到原签名。`ParamSpec` 则把一组参数从输入联到输出；没有它，检查器只能按宽泛的声明办事。两件事都没有给函数加上运行时验参。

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

## 练习：删掉 wraps

保留 `trace` 的类型签名，删掉 `@wraps(func)`。错序调用还会被发现吗？再执行 `print(trace(format_pep).__name__)`，名字是什么？

对照答案：静态约束还在。运行时现在看到的是 `call`，也不能再靠这个装饰器设置的回链取原签名。

## 参考资料

- PEP 612: https://peps.python.org/pep-0612/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python ParamSpec docs: https://docs.python.org/3/library/typing.html#typing.ParamSpec
