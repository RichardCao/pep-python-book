# 第 8 章 PEP 342：增强生成器

## 1. 本章位置

PEP 342 的标题是 `Coroutines via Enhanced Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

PEP 255 让生成器暂停并产出值。PEP 342 让暂停点接收值、接收异常，并支持关闭清理。

这一步把生成器从 producer 推向 coroutine。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 342 |
| Title | Coroutines via Enhanced Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

它吸收了 PEP 288 和 PEP 325 的部分想法，并与 PEP 343 的 `with` 设计紧密相关。

## 3. PEP 255 的缺口

PEP 342 指出，PEP 255 生成器离 coroutine 只差几件事：

- 不能在恢复时向生成器传值。
- 不能把异常注入暂停点。
- 不能可靠清理被中止的生成器。
- `yield` 不能放入 `try/finally` 的关键位置。

这些缺口在事件驱动程序、模拟器、协作式调度器、异步 I/O 中会变得明显。

## 4. 新协议

PEP 342 加入：

| 能力 | 作用 |
| --- | --- |
| yield expression | 让 `yield` 有返回值 |
| `send(value)` | 把值送回暂停点 |
| `throw(ValueError())` | 在暂停点注入异常实例 |
| `close()` | 请求生成器退出 |
| `GeneratorExit` | 关闭生成器时注入的特殊异常 |
| `yield` in `try/finally` | 允许生成器写清理逻辑 |

这套协议让生成器可以与调度器双向通信。

## 5. `send()` 的语义

示例：

```python
def running_total():
    total = 0
    while True:
        value = yield total
        total += value
```

调用：

```python
counter = running_total()
next(counter)
counter.send(5)
```

`send(5)` 的 `5` 会成为上一个 `yield total` 表达式的值。

刚创建的生成器还没到第一个 `yield`，不能 `send()` 非 `None`。必须先 `next()` 或 `send(None)`。

## 6. `throw()` 的语义

`throw()` 在当前暂停点注入异常。读旧代码时还会遇到 `throw(type, value, traceback)` 这一签名；Python 3.12 起已弃用这种形式，新代码传一个异常实例。

这和 caller 自己抛异常不同。异常会出现在 generator frame 内部，生成器可以捕获、处理、再产出值，或让异常继续传播。

这为调度器、取消、超时和错误传播提供了基础。

## 7. `close()` 与清理

`close()` 会在暂停点抛入 `GeneratorExit`。

生成器可以借此执行 `finally`：

```python
def stream(file):
    try:
        for line in file:
            yield line
    finally:
        file.close()
```

关闭时如果生成器继续 `yield`，会触发 `RuntimeError`。关闭协议的语义是退出，不是再产出一个值。

### 第一次暂停以后

先预测打印的顺序。这里捕获的是调用者送进来的异常，处理完还有一次暂停。

```python
def channel():
    try:
        try:
            value = yield "ready"
        except ValueError:
            value = "retry"
        yield value
    finally:
        print("release")

stream = channel()
try:
    stream.send(3)
except TypeError:
    print("not started")
print(next(stream))
print(stream.throw(ValueError()))
stream.close()
```

输出依次为 `not started`、`ready`、`retry`、`release`。第一次发送时还没有能接收 3 的表达式。改在 `ready` 后调用 `stream.send(3)`，第二个暂停点会交出 3。调用者仅仅停止迭代，仍持有生成器，不能据此断定已经释放资源。

## 8. 和 PEP 343 的关系

PEP 343 需要一种写法，把生成器用作资源管理模板：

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

异常要能被送回 `yield` 位置，清理要能在中止时执行。PEP 342 的 `throw()` 和 `close()` 给了这一点。

所以 PEP 342 不只是 coroutine 历史，它也支撑了 `contextlib.contextmanager`。

## 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/enhanced_generator_example.py
```

它展示 `send()` 如何把值送回生成器。

## 10. 小结

PEP 342 改变了生成器的信息流。

PEP 255 的生成器从内向外产值。PEP 342 后，外部也能向暂停点送值、送异常、请求关闭。这个协议后来被 `contextlib`、旧式 coroutine 和早期 async 生态大量使用。

## 练习：清理从哪里开始？

回到 `channel()` 那段程序，保留开头发送 3 的尝试。把从 `print(next(stream))` 到 `stream.close()` 的最后三行换成一次 `stream.close()`，还会打印 `release` 吗？

对照答案：不会。首次发送失败后，函数体还没开始，连外层 `try` 都没进入。换成先 `next(stream)` 再关闭，才会经过这个 `finally`。

## 参考资料

- PEP 342: https://peps.python.org/pep-0342/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 343: https://peps.python.org/pep-0343/
