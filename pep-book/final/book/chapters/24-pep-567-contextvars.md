# 第 24 章 PEP 567：contextvars

## 1. 本章问题

很多框架都需要“当前请求”“当前 trace id”这类上下文。同步代码里，把它放进线程局部变量通常能工作；asyncio 让这个习惯失效，因为多个 task 可以共享同一个线程。

PEP 567 的标题是 `Context Variables`，目标版本是 Python 3.7。

它属于异步执行模型章节。它处理同一线程中多个 asyncio task 的上下文隔离问题。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 567 |
| Title | Context Variables |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.7 |

PEP 567 是 PEP 550 的简化版本，关注 async task，不处理 generator 上下文。

## 3. 问题背景

同步代码里，`threading.local()` 常用于存储当前上下文。

asyncio 中，多个 task 可以共享同一个 OS 线程。

```text
task A 设置 trace id
task A await
task B 设置 trace id
task A 恢复
```

线程局部变量无法区分 task A 和 task B。

让两个任务在同一线程各调用一次下面的函数：

```python
import asyncio
import threading

local = threading.local()

async def handle(name):
    local.request_id = name
    await asyncio.sleep(0)
    print(name, local.request_id)
```

两个 task 在同一线程里交替执行时，后设置的值可能覆盖先设置的值。`ContextVar` 要修的正是这个边界：变量名可以相同，值要跟着 task context 走。

## 4. ContextVar

定义：

```python
from contextvars import ContextVar

request_id = ContextVar("request_id")
```

设置：

```python
token = request_id.set("req-1")
```

读取：

```python
request_id.get()
```

恢复：

```python
request_id.reset(token)
```

`ContextVar` 是业务代码最常用的 API。

## 5. Token

`set()` 返回 `Token`。

token 记录这次设置前的状态，供 `reset()` 恢复。

下面是异步中间件的函数体，放在 `async def middleware(request_id, current_id, app):` 内。`request_id` 是上下文变量，`app()` 返回可等待对象。

```python
token = request_id.set(current_id)
try:
    await app()
finally:
    request_id.reset(token)
```

这能处理嵌套设置。

## 6. 默认值

创建变量时可设默认值：

```python
locale = ContextVar("locale", default="zh-CN")
```

读取时也可传默认值：

```python
locale.get("en-US")
```

当前上下文没有绑定时，这次调用得到 `"en-US"`；改成 `locale.get()` 才用创建时的 `"zh-CN"`。两处都没提供默认值，又没有绑定时，`get()` 抛 `LookupError`。

## 7. Context

`Context` 是 context variable 到值的映射。

复制当前上下文：

```python
import contextvars

ctx = contextvars.copy_context()
```

例如，在复制的上下文中调用同步函数 `function = locale.get`，读到默认值 `zh-CN`：

```python
function = locale.get
ctx.run(function)
```

对业务代码而言，`Context` 通常由框架或调度器管理。

## 8. 复制发生在哪一行？

同一个请求里，主任务先登记 A，创建审计任务，然后临时切到 B。审计代码读到 A 还是 B？用一扇门控制读取时机，不用猜睡眠多久合适。

```python
import asyncio
from contextvars import ContextVar

request = ContextVar("request", default="-")
tags = ContextVar("tags")

async def audit(gate):
    await gate.wait()
    print("child", request.get(), tags.get())

async def main():
    gate = asyncio.Event()
    outer = request.set("A")
    tags.set(["start"])
    child = asyncio.create_task(audit(gate))
    inner = request.set("B")
    tags.get().append("seen")
    tags.set(["new"])
    gate.set()
    await child
    print("parent", request.get(), tags.get())
    request.reset(inner)
    print(request.get())
    request.reset(outer)
    print(request.get())

asyncio.run(main())
```

```text
父：A，列表① → 创建任务 → B → 修改① → 改绑② → 开门 → 等待 → B → A → -
子：            A，列表① ─────────────────→ 读取① → 结束
```

子任务打印 `A ['start', 'seen']`，父任务打印 `B ['new']`。在 Python 3.11，不传 `context=` 时，`create_task` 复制当前上下文，复制的是绑定。两个任务起初仍指向同一张列表。追加改变了这张列表，重新绑定只改变父任务以后从哪里读。把创建那一行挪到改绑之后，子任务也会读到 B 和新列表。若异常使等待提前结束，恢复动作应像本章第 5 节那样放在 `finally` 中。

## 9. 标题里的 Rejected Ideas 能替代正文吗？

翻到 PEP 567 的同名小节，逐项看动词。仿照 `threading.local()` 的讨论转引 PEP 550；以 `unset()` 取代令牌没有采用，令牌能把“原来没设值”和“原来有值”一起处理，也为上下文链留了余地。

Making Context objects picklable 写的是推迟到 3.8，Making Context a MutableMapping 写的是推迟到 3.8 或以后。前者牵涉变量的可识别性和值能否序列化；后者会引入另一条修改绑定的路径。延期不保证届时实现。查 3.11 文档，`Context` 提供只读映射接口，业务代码通过变量的 `set` 和 `reset` 改变当前绑定。

## 10. 示例

文件：

```text
pep-book/examples/contextvars_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/contextvars_example.py
```

示例并发运行两个 task，展示同一个 `ContextVar` 在不同 task 中持有不同值。

## 11. 工程结论

适合放入 `ContextVar`：

```text
trace id
request id
当前租户
语言环境
轻量诊断上下文
```

不适合放入：

```text
大型业务对象
核心依赖
隐式生命周期资源
```

contextvars 解决上下文传播，不应替代清晰的参数和依赖边界。

## 练习：把协程先存起来

先执行 `pending = audit(gate)`，切换到 B 后才 `create_task(pending)`。门打开时读到哪个请求号？

对照答案：默认读取 B。直接调用异步函数只得到协程对象；这里决定初始上下文的是创建任务的时点。若显式传入另一份上下文，要按那份绑定判断。

## 参考资料

- PEP 567: https://peps.python.org/pep-0567/
- Python contextvars docs: https://docs.python.org/3/library/contextvars.html
- 任务的 context 参数： https://docs.python.org/3.11/library/asyncio-task.html#asyncio.create_task
- PEP 550: https://peps.python.org/pep-0550/
