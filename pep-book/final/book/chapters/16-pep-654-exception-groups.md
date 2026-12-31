# 第 16 章 PEP 654：异常组与 except*

## 1. 本章位置

PEP 654 引入 `ExceptionGroup` 和 `except*`，目标版本是 Python 3.11。

它属于语言核心，也和并发模型关系很深。结构化并发需要同时传播多个任务失败，普通异常模型无法完整表达这种情况。

本章先追踪几次失败怎样合并、拆分和继续传播。下一章转向模块导入，换一条运行时路径来追踪。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 654 |
| Title | Exception Groups and except* |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.11 |

PEP 页面提示当前 canonical 文档在官方文档的 exception groups 和 `except*` 小节中。PEP 适合用来理解动机、限制和被拒方案。

## 3. 旧模型的限制

传统异常传播一次只能携带一个异常对象。

并发或批处理场景可能同时产生多个失败：

```text
任务 A 超时
任务 B 参数错误
任务 C 网络断开
```

只抛一个异常会丢信息。返回异常列表又绕开 `try/except`。库自定义 MultiError 能保存信息，但语言级处理能力不足。

PEP 654 把“多个无关异常一起传播”纳入异常系统。

## 4. ExceptionGroup

```python
raise ExceptionGroup(
    "batch failed",
    [
        ValueError("bad value"),
        TypeError("bad type"),
    ],
)
```

`ExceptionGroup` 包含：

| 部分 | 含义 |
| --- | --- |
| message | 组的说明 |
| exceptions | 子异常序列 |

它表达并列失败，不表达 cause/context。

## 5. BaseExceptionGroup

PEP 654 还定义 `BaseExceptionGroup`。

`ExceptionGroup` 用于包装 `Exception` 子类。涉及 `KeyboardInterrupt`、`SystemExit` 这类 `BaseException` 子类时，需要 `BaseExceptionGroup`。

多数业务代码会接触 `ExceptionGroup`。

## 6. except*

`except*` 用来按类型处理异常组里的成员。

```python
try:
    raise ExceptionGroup("eg", [ValueError("a"), TypeError("b")])
except* ValueError as group:
    print(group.exceptions)
except* TypeError as group:
    print(group.exceptions)
```

handler 收到的是一个新的 exception group，里面包含匹配到的异常。

它不是循环调用 handler，也不是把匹配异常逐个传入。

## 7. 递归匹配

异常组可以嵌套：

```python
ExceptionGroup(
    "outer",
    [
        ValueError("a"),
        ExceptionGroup("inner", [TypeError("b")]),
    ],
)
```

`except* TypeError` 会递归匹配内部 group。匹配到的部分进入 handler，没匹配到的部分继续传播。

这保留了错误树结构。

### 剪去一片叶子

```python
try:
    try:
        raise ExceptionGroup("job", [
            ValueError("bad id"),
            ExceptionGroup("io", [OSError("disk"), ValueError("bad path")])
        ])
    except* ValueError as matched:
        print(repr(matched))
except ExceptionGroup as rest:
    print(repr(rest))
```

把输出画成两棵树。匹配到的两片叶子分属两个层级。若只数 `len(matched.exceptions)`，恰巧也得到 2，容易误以为分组被摊平了。

```text
匹配：job → ValueError("bad id")
          → io → ValueError("bad path")
剩余：job → io → OSError("disk")
```

去掉外层捕获，剩余的组会继续传播。这里没有调度任务。`TaskGroup` 在一个任务发生非取消异常时通常会取消同伴；哪些任务来得及失败是另一个问题，不能按提交数量预言叶子数。

## 8. 禁止混用 except 和 except*

同一个 `try` 中不能同时写 `except` 和 `except*`。

```python
try:
    ...
except ValueError:
    ...
except* TypeError:
    ...
```

这是语法错误。

要同时处理单个异常和异常组，可以用嵌套 `try` 结构。

## 9. 控制流限制

看跳转的落点。若循环包着 `try`，在 `except*` 子句中用 `break` 或 `continue` 跳回外面的循环，会在编译时得到 `SyntaxError`。用 `return` 直接退出所在函数也一样，否则其余匹配组可能失去处理机会。

反过来，下面的循环整个缩进在子句内，两次跳转都留在子句里：

```python
try:
    raise ExceptionGroup("batch", [ValueError()])
except* ValueError:
    for attempt in range(2):
        if attempt == 0:
            continue
        break
```

## 10. 和 asyncio.TaskGroup

Python 3.11 的 `asyncio.TaskGroup` 会等待任务结束，通常把非取消异常组成 `ExceptionGroup` 或 `BaseExceptionGroup` 抛出。`KeyboardInterrupt` 和 `SystemExit` 例外：取消其余任务并等它们结束后，重新抛出原异常。

调用者可以写：

```python
try:
    ...
except* TimeoutError as group:
    ...
except* OSError as group:
    ...
```

这让并发失败回到语言异常机制中。

## 11. 示例

文件：

```text
pep-book/examples/exception_group_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/exception_group_example.py
```

Python 3.11+ 会执行 `ExceptionGroup` 和 `except*` 示例。更低版本只输出版本提示。

## 12. 工程结论

适合使用 exception group 的场景：

```text
结构化并发、批量连接、批量校验、多个独立操作的聚合失败。
```

不适合的场景：

```text
普通单点业务错误。
为了少写分支而把不同层级错误塞进一个组。
需要立即恢复某个具体操作上下文的错误。
```

评审时重点看 handler 是否按组处理，以及未匹配异常是否有清晰传播路径。

## 练习：两个坏路径

把 `OSError` 换成第二个路径错误 `ValueError`。外层会打印空组吗？

对照答案：不会。三个叶子都被处理，没有剩余异常。匹配组的直接孩子仍只有两个，内层 `io` 有两个叶子。

## 参考资料

- PEP 654: https://peps.python.org/pep-0654/
- Python exception groups: https://docs.python.org/3/library/exceptions.html#exception-groups
- Python except clause: https://docs.python.org/3/reference/compound_stmts.html#except-clause
