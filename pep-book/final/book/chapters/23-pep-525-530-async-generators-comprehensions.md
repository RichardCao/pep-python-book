# 第 23 节 PEP 525/530：异步生成器与异步推导式

## 1. 本节问题

PEP 492 让 Python 有了 `await`，但只解决了“怎么等待”。真实程序还要回答另一个问题：异步数据从哪里来，又怎样被简洁地消费？

PEP 525 和 PEP 530 属于 PEP 492 之后的异步语法补完。

PEP 492 给 Python 增加 native coroutine、`await`、`async for` 和 `async with`。PEP 525 让异步代码可以写生成器。PEP 530 让异步代码可以写推导式。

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

没有 async generator 时，异步数据生产者要写类。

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

它可以被 `async for` 消费：

```python
async for item in agen:
    ...
```

## 5. 协议

async generator object 支持：

| 成员 | 含义 |
| --- | --- |
| `__aiter__()` | 返回自身 |
| `__anext__()` | 返回 awaitable，推进一次迭代 |
| `asend(value)` | 向生成器发送值 |
| `athrow(exc)` | 向生成器抛异常 |
| `aclose()` | 异步关闭生成器 |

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

async generator 可以使用：

```python
try:
    yield item
finally:
    await cleanup()
```

清理逻辑可能需要 `await`。PEP 525 提供 `aclose()`，并让 event loop 可以通过 asyncgen hooks 和 `shutdown_asyncgens()` 管理未关闭生成器。

这解决了提前退出 `async for` 后资源释放的问题。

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

同步 Python 有推导式：

```python
[x for x in values if x > 0]
```

异步迭代也需要简短表达：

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

## 13. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候异步数据生产者应该写成 async generator
为什么 async generator 不能用非空 return 返回最终值
为什么提前退出 async for 时要关心 aclose 和资源清理
为什么 PEP 525 没有引入 async yield from
什么时候异步推导式清楚，什么时候显式 async for 更容易维护
```

## 14. 参考资料

- PEP 525: https://peps.python.org/pep-0525/
- PEP 530: https://peps.python.org/pep-0530/
- Python asynchronous iterators: https://docs.python.org/3/reference/datamodel.html#asynchronous-iterators
