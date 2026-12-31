# 第 9 章 PEP 343：`with` 语句

## 1. 本章位置

PEP 343 的标题是 `The "with" Statement`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

`with` 把资源管理、临时状态切换和清理逻辑做成语言协议。它不是文件关闭的专用语法。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 343 |
| Title | The "with" Statement |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

Python 2.5 需要 `from __future__ import with_statement`。Python 2.6 起，`with` 和 `as` 成为常规关键字。

## 3. 交出文件，留下包装器

用 `try/finally` 打开和关闭文件没有问题。麻烦在于每个调用者都要记得同一份归还约定。PEP 310 的早期设计把表达式的结果直接绑给变量；若它是包装器，调用者还得绕进去找文件。PEP 340 又允许块隐含循环，参看 PEP 343 的 `auto_retry()` 例。把一笔写操作放进去，光看主体就难以断言它只执行一次。

试着拆开这两件事。用内存文件代替磁盘文件，故意让包装器没有 `write` 方法。

```python
from io import StringIO

class Loan:
    def __init__(self, suppress=False, fail=False):
        self.suppress = suppress
        self.fail = fail

    def __enter__(self):
        if self.fail:
            raise OSError("unavailable")
        self.file = StringIO()
        return self.file

    def __exit__(self, kind, error, trace):
        self.file.close()
        print("exit", kind)
        return self.suppress and kind is ValueError

def record(loan, bad=False):
    with loan as handle:
        handle.write("order")
        if bad:
            raise ValueError("bad order")
        return handle.getvalue()
    return "discarded"

print(record(Loan()))
print(record(Loan(suppress=True), True))
```

第一次先打印 `exit None`，再打印 `order`。返回表达式已经求值，函数还没交还控制权，文件就在这段时间里关上了。第二次退出方法认领了 `ValueError`，于是函数走到块外，返回 `discarded`。

## 4. 沿出口找异常

```text
Loan → __enter__ 失败 → OSError 传出，不调本层 __exit__
     → 成功交出文件 → 绑定目标 → 主体
                         ↓ 失败    ↓ 异常
                         └────────→ __exit__(类型, 值, 回溯)
正常离开或 return ────────────────→ __exit__(None, None, None)
```

再试 `record(Loan(fail=True))` 和 `record(Loan(), True)`，分别单独运行。前者没有退出日志；后者先打印异常类型，再向调用方抛出 `ValueError`。图中假定退出方法自身不抛错。若清理也失败，调用方还得面对新的异常。

把 `as handle` 换成 `as (left, right)`。这个空文件迭代不出两行，解包时就抛出 `ValueError`，主体一行也没执行。进入已经成功，仍由 `loan` 收到异常。若允许抑制，这次连错误的赋值也会被掩盖。

## 5. Context Management Protocol

上下文管理协议由两个方法组成：

```python
def __enter__(self):
    ...

def __exit__(self, exc_type, exc, traceback):
    ...
```

`__enter__()` 进入运行时环境。

`__exit__()` 离开运行时环境。只要 `__enter__()` 已经成功返回，正常离开时三个异常参数都是 `None`，异常离开时三个参数携带异常信息。

`break`、`continue`、`return` 这类非局部跳转，会像正常完成一样调用 `__exit__(None, None, None)`。

## 6. 异常吞掉

异常退出时，`__exit__()` 返回真值会抑制异常。若方法没有显式返回值，就返回 `None`，异常会继续传播。

这个设计允许 context manager 主动处理异常，但不会让吞异常成为默认行为。

代码评审中要关注：

```python
def __exit__(self, exc_type, exc, traceback):
    return True
```

这通常需要非常明确的理由。

## 7. 生成器 context manager

PEP 343 还推动了生成器作为 context manager 模板的写法。

标准库 `contextlib.contextmanager` 允许：

```python
from contextlib import contextmanager

@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()
```

这依赖 PEP 342 的增强生成器能力：异常能被 `throw()` 送回暂停点，关闭能触发 `finally`。

## 8. 标准库场景

PEP 343 提到文件、锁、线程同步原语、decimal context 等都适合 context manager。

今天常见场景还包括：

- 临时目录。
- 数据库事务。
- 测试 patch。
- 捕获或忽略特定异常。
- 临时切换工作目录或环境变量。

判断标准：是否存在成对的进入/退出动作。

## 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/context_manager_example.py
.venv-3.11/bin/python pep-book/examples/contextlib_contextmanager_example.py
```

第一个示例手写 `__enter__` / `__exit__`。第二个示例使用 `contextlib.contextmanager`。

两个示例都在临时目录创建文件，打印结果后清理，不覆盖仓库里的文件。

## 10. 小结

PEP 343 把资源管理从惯用 `try/finally` 推成语言协议。

它的重点不只是“自动 close”。它让进入、退出、异常处理和清理都有统一形状。这个协议后来成为 Python 管理临时运行时环境的主要方式。

下一章会回到生成器本身。PEP 342 让生成器能支撑 `contextmanager`；PEP 380 则继续追问：复杂生成器拆成子生成器后，行为还能不能保持一致？

## 练习：事务回滚后还要报错吗？

把文件换成事务，进入方法交出游标。写入抛错时要求回滚，且上层必须知道失败。退出方法归谁，返回什么？

对照答案：事务管理器持有提交和回滚的权限。收到异常时回滚，返回假值让原异常继续传播；正常退出才提交。若回滚本身失败，不能承诺上层仍只看到原异常。

## 参考资料

- PEP 343: https://peps.python.org/pep-0343/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 310: https://peps.python.org/pep-0310/
- 语言参考： https://docs.python.org/3.11/reference/compound_stmts.html#the-with-statement
