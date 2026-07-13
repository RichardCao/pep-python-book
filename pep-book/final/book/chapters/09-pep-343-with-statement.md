# 第 9 节 PEP 343：`with` 语句

## 1. 本节位置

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

## 3. 旧写法

典型 `try/finally`：

```python
f = open(path)
try:
    data = f.read()
finally:
    f.close()
```

它清楚，但在大量资源管理场景中重复。重复的骨架会让协议细节散落在各处。

`with` 把进入和退出抽成协议：

```python
with open(path) as f:
    data = f.read()
```

## 4. 语义翻译

PEP 343 给出 `with EXPR as VAR` 的翻译思路：

```python
mgr = EXPR
exit = type(mgr).__exit__
value = type(mgr).__enter__(mgr)
try:
    VAR = value
    BLOCK
finally:
    ...
```

关键点：`VAR` 接收的是 `__enter__()` 返回值，不一定是 `EXPR` 本身。

这让 context manager 可以是包装对象，而 `as` 暴露内部资源。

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

如果 `__exit__()` 返回真值，异常会被吞掉。默认返回 `None`，异常会继续传播。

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

两个示例都会在 `pep-book/examples/` 下写入演示输出文件，分别是 `context-output.txt` 和 `contextlib-output.txt`。它们只用于观察进入、退出和清理顺序。

## 10. 小结

PEP 343 把资源管理从惯用 `try/finally` 推成语言协议。

它的重点不只是“自动 close”。它让进入、退出、异常处理和清理都有统一形状。这个协议后来成为 Python 管理临时运行时环境的主要方式。

下一节会回到生成器本身。PEP 342 让生成器能支撑 `contextmanager`；PEP 380 则继续追问：复杂生成器拆成子生成器后，行为还能不能保持一致？

## 练习

1. 写一个 context manager，进入时记录开始时间，退出时打印耗时。
2. 写一个 `__exit__()` 返回 `True` 的例子，并说明为什么要吞异常。
3. 用 `contextlib.contextmanager` 重写一个手写 context manager。

## 参考资料

- PEP 343: https://peps.python.org/pep-0343/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 310: https://peps.python.org/pep-0310/

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
with EXPR as VAR 中，VAR 绑定的是 __enter__() 的返回值还是 EXPR 本身
__enter__() 成功后，哪些离开路径会调用 __exit__()
__exit__() 返回真值为什么会吞掉异常
什么时候应该手写类，什么时候适合 contextlib.contextmanager
清理失败、异常吞掉和资源暴露边界在代码评审中该怎样检查
```
