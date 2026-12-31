# 第 22 章 PEP 492：async 和 await

## 1. 本章问题

在 PEP 492 之前，Python 已经能用 generator 表达暂停和恢复。但同一个 `def` 既可能在生产数据，也可能在参与异步调度，读者和工具都要猜语义。

PEP 492 给原生协程引入了独立语法。要看出它和普通生成器的区别，先观察调用时拿到的对象。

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

本章先看函数体里没有 `yield` 的 `async def`。加上 `yield`，调用结果就换成第 23 章的异步生成器。

```python
async def fetch():
    return 42
```

调用 `fetch()` 不执行函数体，而是返回 coroutine object。

coroutine object 需要被 `await`，或交给事件循环运行。

这里要区分三层对象：

```text
coroutine object：调用协程函数得到的待推进计算
Task：包装协程、在事件循环中驱动它执行的任务对象
Future：表示将来完成的结果容器
```

调用协程函数只创建对象。要把它作为独立任务安排执行，可以用 `asyncio.create_task()`，也可以在任务组里用 `group.create_task()`。直接 `await` 则沿当前任务继续执行。

## 5. await

下面这一行放在 `async def main():` 的函数体内，沿用前面的 `fetch`。在普通脚本里，导入 `asyncio` 后用 `asyncio.run(main())` 启动。

```python
value = await fetch()
```

`await` 等待可等待对象完成并取得结果；需要等待时才可能把执行权交回调度器。

PEP 492 接受的 awaitable 包括：

```text
native coroutine object
types.coroutine() 标记的 generator-based coroutine
__await__() 返回迭代器的对象
```

这样新旧 asyncio 代码可以迁移共存。

### 三声招呼的先后

事件循环负责在任务之间安排执行。下面只给它一个机会切换，猜猜谁先打印名字。

```python
import asyncio

async def greet(name):
    print(name)

async def main():
    pending = greet("scheduled")
    print("created")
    task = asyncio.create_task(pending)
    await greet("direct")
    print("waiting")
    await task

asyncio.run(main())
```

CPython 3.11 的默认任务工厂下，输出 `created → direct → waiting → scheduled`。直接等待的协程没有需要挂起的操作，控制权没回到事件循环。把 `await asyncio.sleep(0)` 放在创建任务之后，先给调度器机会，次序会变。3.12 起若主动选择立即执行的任务工厂，协程甚至能在创建任务时开始，不能把上面这个次序写成 `async def` 的保证。

## 6. types.coroutine

`types.coroutine()` 用来标记 generator-based coroutine。

它不会把函数变成 native coroutine，而是设置兼容标记。

这为 `async def` 刚引入时的生态迁移提供桥。

## 7. async with

下面是 `async def` 内的局部片段，`resource` 须是异步上下文管理器：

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

同样放进 `async def`，`stream` 须是异步可迭代对象，例如第 23 章的 `ticker(3)`：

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

在 CPython 中，原生协程对象若从未启动也没有显式关闭就被回收，通常会触发 `RuntimeWarning`。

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
调用不带 yield 的 async def 得到 coroutine object
异步 API 会向调用链上传染
忘记 await 是实际 bug
```

PEP 492 的意义是把异步边界写进语法。

## 练习：多写一个 await

只把 `await greet("direct")` 连写两遍，能保证已调度任务在第二遍前开始吗？

对照答案：不能。这两次直接等待都可以同步结束。若下一步依赖另一个任务的结果，应等待那个任务本身。

## 参考资料

- PEP 492: https://peps.python.org/pep-0492/
- Python asyncio tasks: https://docs.python.org/3/library/asyncio-task.html
- 立即执行工厂： https://docs.python.org/3.12/library/asyncio-task.html#eager-task-factory
