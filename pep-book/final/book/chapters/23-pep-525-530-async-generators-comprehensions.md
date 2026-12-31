# 第 23 章 PEP 525/530：异步生成器与异步推导式

## 1. 本章问题

PEP 492 已经提供了 `async for`，消费异步数据有了现成语法。可只想依次交出三条记录时，生产者还得自己管理迭代状态。PEP 525 让它能用 `yield` 逐条交付，PEP 530 则把异步迭代带进推导式。

## 2. 资料卡

| 字段 | PEP 525 | PEP 530 |
| --- | --- | --- |
| Title | Asynchronous Generators | Asynchronous Comprehensions |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Python-Version | 3.6 | 3.6 |

两份 PEP 都由 Yury Selivanov 编写，目标版本都是 Python 3.6。

## 3. PEP 525 的动机

异步迭代协议需要：

```text
__aiter__
__anext__
```

先看协议骨架，用来认方法名，不要拿它跑循环。这里的 `...` 不会结束迭代，每次等待 `__anext__()` 的结果都是 `None`，永远不会抛 `StopAsyncIteration`。

```python
class Source:
    def __aiter__(self):
        return self

    async def __anext__(self):
        ...
```

这对简单数据流太重。同步代码可以用 generator 简化生产者，异步代码也需要同类能力。

## 4. async generator

```python
async def ticker(limit):
    for i in range(limit):
        yield i
```

`async def` 中出现 `yield`，函数成为 asynchronous generator function。

调用后返回 asynchronous generator object：

```python
agen = ticker(3)
```

在 `async def` 的函数体里接着写，传入刚才的 `agen`，用 `async for` 消费这三项：

```python
async for item in agen:
    ...
```

## 5. 协议

async generator object 支持：

| 成员 | 含义 |
| --- | --- |
| `__aiter__()` | 返回自身 |
| `__anext__()` | 返回可等待对象，等待它才推进一次迭代 |
| `asend(value)` | 等待返回对象，送入值并推进 |
| `athrow(exc)` | 等待返回对象，在暂停处注入异常 |
| `aclose()` | 等待返回对象，完成异步关闭 |

这些方法让 async generator 对齐同步 generator 的能力，同时适配 `await`。

## 6. return 限制

async generator 中不能写非空 `return`。

```python
async def bad():
    yield 1
    return 2
```

这是语法错误。

异步数据产出由 `yield` 表达，结束由 `StopAsyncIteration` 表达。

## 7. 清理与关闭

下面是异步生成器 `async def produce(item, cleanup):` 的函数体，`cleanup()` 返回可等待对象：

```python
try:
    yield item
finally:
    await cleanup()
```

清理逻辑可能需要 `await`。PEP 525 提供 `aclose()`，并让 event loop 可以通过 asyncgen hooks 和 `shutdown_asyncgens()` 管理未关闭生成器。

这些机制提供了清理入口。它们没有规定 `break` 必须立刻关掉生成器。

### 只读第一条记录（`aclosing` 需要 Python 3.10+）

```python
import asyncio
from contextlib import aclosing

async def rows():
    try:
        yield "first"
        yield "second"
    finally:
        await asyncio.sleep(0)
        print("closed")

async def main():
    stream = rows()
    async for row in stream:
        break
    print("after break")
    await stream.aclose()
    async with aclosing(rows()) as stream:
        async for row in stream:
            break
    print("after block")

asyncio.run(main())
```

输出 `after break → closed → closed → after block`。第一次我们保留着引用，跳出循环并没有等待清理。第二次把所有权交给异步上下文管理器；它退出时会等待 `aclose`。如果下一步要删除正在读的临时文件，我会选第二种，免得调用者漏写关闭。

## 8. 没有 async yield from

PEP 525 没有引入异步版 `yield from`。

组合写法：

```python
async def forward(source):
    async for item in source:
        yield item
```

这避免给 async generator 增加一套复杂委托协议。

## 9. PEP 530 的动机

先取 `values = [1, 2]`，用同步推导式留下正数：

```python
[x for x in values if x > 0]
```

异步版本假定 `stream` 是个可调用对象，调用后返回能异步迭代的数值流：

```python
async def collect(stream):
    return [x async for x in stream() if x > 0]
```

PEP 530 把 `async for` 带进 list、set、dict comprehension 和 generator expression。

## 10. await in comprehensions

PEP 530 还允许在推导式中写 `await`：

```python
async def collect_results(calls):
    return [await call() for call in calls]
```

这让一组 awaitable 的结果收集可以保持表达式形式。

注意这会按推导式求值顺序逐个 await，不等价于 `asyncio.gather()` 的并发收集。

## 11. 示例

文件：

```text
pep-book/examples/async_generator_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_generator_example.py
```

示例展示 async generator、异步推导式和显式 `aclose()`。

## 12. 工程结论

async generator 适合写异步数据流。

异步推导式适合短小转换和过滤。

遇到复杂资源管理、异常恢复、日志和重试时，显式 `async for` 往往更容易维护。

## 练习：提前 return

在第二个循环中直接 `return row`，调用者拿到结果前会不会先看到 `closed`？

对照答案：正常清理时会。返回前要先退出 `async with`。若清理本身抛错，返回可能改为异常传播，和第 9 章一样。

## 参考资料

- PEP 525: https://peps.python.org/pep-0525/
- PEP 530: https://peps.python.org/pep-0530/
- Python asynchronous iterators: https://docs.python.org/3/reference/datamodel.html#asynchronous-iterators
- aclosing: https://docs.python.org/3.11/library/contextlib.html#contextlib.aclosing
