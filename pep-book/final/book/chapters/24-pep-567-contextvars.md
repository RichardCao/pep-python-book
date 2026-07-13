# 第 24 节 PEP 567：contextvars

## 1. 本节问题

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

最小化代码大致是：

```python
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

中间件常见写法：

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

没有默认值且当前 context 未设置时，`get()` 抛 `LookupError`。

## 7. Context

`Context` 是 context variable 到值的映射。

复制当前上下文：

```python
import contextvars

ctx = contextvars.copy_context()
```

运行代码：

```python
ctx.run(function)
```

对业务代码而言，`Context` 通常由框架或调度器管理。

## 8. asyncio 策略

创建 asyncio task 时，当前 context 会被复制到新 task。

之后 task 内对 `ContextVar` 的修改隔离在自己的 context 中。

这让 request id、用户信息、trace id 等数据可以跟随异步调用链。

## 9. 被拒绝的方案

PEP 567 拒绝了几类方案：

```text
完全复制 threading.local 接口
用 unset 取代 token
让 Context 成为可变映射
让 Context 默认可 pickle
```

这些拒绝方案反映了设计重心：上下文修改应该有清晰入口，task 隔离要比 API 花哨更重要。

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

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 threading.local 不能可靠区分同一线程里的不同 asyncio task
ContextVar、Token、Context 各自解决哪一层问题
为什么 reset(token) 比简单 unset 更适合嵌套调用
哪些请求上下文适合放进 ContextVar，哪些依赖仍应显式传递
为什么 contextvars 是上下文传播工具，不是隐藏参数系统
```

## 13. 参考资料

- PEP 567: https://peps.python.org/pep-0567/
- Python contextvars docs: https://docs.python.org/3/library/contextvars.html
