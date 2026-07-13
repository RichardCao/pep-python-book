# 第 22 节 PEP 492：async 和 await

## 1. 本节问题

在 PEP 492 之前，Python 已经能用 generator 表达暂停和恢复。但同一个 `def` 既可能在生产数据，也可能在参与异步调度，读者和工具都要猜语义。

PEP 492 的标题是 `Coroutines with async and await syntax`，目标版本是 Python 3.5。

它是异步章节的起点。前面的生成器 PEP 解释了暂停和委托机制，PEP 492 将 coroutine 提升为独立语法。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 492 |
| Title | Coroutines with async and await syntax |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.5 |

`async`、`await` 在 Python 3.5、3.6 仍保留迁移空间，到 Python 3.7 成为正式关键字。

## 3. 背景

PEP 342 和 PEP 380 让 generator 可以参与协作式调度。

但 generator 有双重身份：

```text
可以产出序列
也可以作为 coroutine 使用
```

这让阅读和工具分析都变复杂。PEP 492 引入 native coroutine，让异步代码有独立语法标记。

## 4. async def

```python
async def fetch():
    return 42
```

调用 `fetch()` 不执行函数体，而是返回 coroutine object。

coroutine object 需要被 `await`，或交给事件循环运行。

这里要区分三层对象：

```text
coroutine object：调用 async def 得到的待推进计算
Task：事件循环中被调度执行的 coroutine
Future：表示将来完成的结果容器
```

调用 `async def` 不等于调度；`asyncio.create_task()` 或 `asyncio.gather()` 才会让多个 coroutine 进入事件循环并发推进。

## 5. await

```python
value = await fetch()
```

`await` 暂停当前 coroutine，等待 awaitable 完成并取得结果。

PEP 492 接受的 awaitable 包括：

```text
native coroutine object
types.coroutine() 标记的 generator-based coroutine
实现 __await__ 的对象
```

这样新旧 asyncio 代码可以迁移共存。

## 6. types.coroutine

`types.coroutine()` 用来标记 generator-based coroutine。

它不会把函数变成 native coroutine，而是设置兼容标记。

这为 `async def` 刚引入时的生态迁移提供桥。

## 7. async with

PEP 492 引入异步上下文管理：

```python
async with resource:
    ...
```

协议：

```text
__aenter__
__aexit__
```

这让进入和退出资源时都可以 await。

## 8. async for

异步迭代：

```python
async for item in stream:
    ...
```

协议：

```text
__aiter__
__anext__
```

它适合网络流、异步队列、分页接口等场景。

## 9. RuntimeWarning

native coroutine 若从未 await 就被回收，会触发 `RuntimeWarning`。

这用于捕获常见错误：

```python
fetch()
```

这行只创建 coroutine object，没有执行异步逻辑。

## 10. StopIteration

PEP 492 规定 `StopIteration` 不直接从 coroutine 中传播出来，会变成 `RuntimeError`。

这避免迭代控制异常污染 coroutine 语义。

## 11. 示例

文件：

```text
pep-book/examples/async_await_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_await_example.py
```

示例用 `asyncio.gather()` 并发等待两个 coroutine。

`gather()` 的返回结果按传入 awaitable 的顺序排列，不按完成先后排序。这个细节会影响日志和调试时对输出的判断。

## 12. 工程结论

`async/await` 适合 I/O 并发。

使用时要记住：

```text
async 不会让 CPU 计算自动并行
调用 async 函数只得到 coroutine object
异步 API 会向调用链上传染
忘记 await 是实际 bug
```

PEP 492 的意义是把异步边界写进语法。

## 13. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 generator-based coroutine 曾经可行，但读写边界不够清楚
为什么 async def 调用后只是得到 coroutine object
await 接受哪些 awaitable，以及这怎样帮助旧 asyncio 生态迁移
为什么 async with 和 async for 需要独立协议
为什么 async 是并发结构，不是 CPU 性能按钮
```

## 14. 参考资料

- PEP 492: https://peps.python.org/pep-0492/
- Python asyncio tasks: https://docs.python.org/3/library/asyncio-task.html
