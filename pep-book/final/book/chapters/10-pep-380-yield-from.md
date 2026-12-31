# 第 10 章 PEP 380：`yield from`

## 1. 本章位置

PEP 380 的标题是 `Syntax for Delegating to a Subgenerator`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.3。

PEP 255 引入生成器。PEP 342 增强生成器协议。上一章看到这些能力如何支撑 `contextlib.contextmanager`。PEP 380 则回到生成器内部，处理生成器重构：当一段含 `yield` 的代码被抽到子生成器中，外层生成器如何保持行为。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 380 |
| Title | Syntax for Delegating to a Subgenerator |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

核心语法如下。放在 `def delegate(EXPR):` 的函数体里，`EXPR` 是传进来的可迭代对象：

```python
yield from EXPR
```

其中 `EXPR` 会被求值为 iterable，并取得 iterator。

## 3. 简单委托

只产值时：

```python
def outer():
    for value in inner():
        yield value
```

可写为：

```python
def outer():
    yield from inner()
```

这只是表面用法。

## 4. 完整委托协议

PEP 380 的价值在于完整协议：

| 外部操作 | 委托行为 |
| --- | --- |
| `next()` 或 `send(None)` | 调用子迭代器的 `__next__()` |
| `send(value)`，值非 `None` | 调用子迭代器的 `send(value)`；缺少该方法时报 `AttributeError` |
| `throw(exc)`，异常不是 `GeneratorExit` | 有 `throw` 就转交；没有则在外层委托点重新抛出 |
| `close()` 或注入 `GeneratorExit` | 尝试调用子迭代器的 `close()`；没有该方法或正常关闭后，外层继续处理退出信号 |
| 子生成器 `return value` | 成为 `yield from` 表达式的值 |

注意调用者看到的区别：正常关闭时，外层 `close()` 会收下 `GeneratorExit`；直接 `throw(GeneratorExit())`，若生成器没有捕获它，调用者就会收到这个异常。

## 5. `return value`

PEP 380 让生成器中的 `return value` 变得有意义。

```python
def section():
    yield "a"
    yield "b"
    return 2

def outer():
    count = yield from section()
    yield f"count={count}"
```

`2` 不会作为普通产出值出现。它会成为 `yield from section()` 的结果。

底层通过 `StopIteration.value` 传递。

## 6. Refactoring Principle

PEP 380 的 Rationale 强调重构原则。

一段含 `yield` 的代码应能被抽成子生成器，外部行为尽量保持不变。

如果只考虑 `next()`，手写循环可行。

如果还要保持 `send()`、`throw()`、`close()` 行为，手写转发会变长，并且容易漏边界。`yield from` 把这套协议交给语言。

### 把转发器当成黑盒

```python
def source():
    value = yield "ready"
    yield value
    return 2

def forward(child, delegate):
    if delegate:
        count = yield from child
        print("count", count)
    else:
        for item in child:
            yield item

for mode in (False, True):
    reader = forward(source(), mode)
    print(next(reader), reader.send(7))
    print(list(reader))
```

两个调用者都先读到 `ready`。循环版把 7 送给外层的 `yield item`，却没人接着用；下一次推进子生成器相当于送入 `None`。委托版交出 7。最后两次 `list` 都得到空列表，只有委托版还打印 `count 2`。计数走的是返回通道。

换成第 8 章的 `channel()`，把 `send(7)` 换成 `throw(ValueError())`。两种模式分开跑，每次新建子生成器。循环版的异常从外层冒出，若不捕获，后面的实验就不会运行；委托版能读到子生成器回答的 `retry`。试 `close()` 时另存一份子对象引用，免得回收时的清理日志掩盖循环版没转发关闭信号的事实。

## 7. 关闭语义

当 delegating generator 在 `yield from` 处被关闭时，如果子迭代器有 `close()`，它也会被调用。

PEP 380 对这个点有讨论：如果子迭代器还有其他引用，关闭它可能显得过早。但为了让“拆出去的代码”和“没拆出去的代码”在显式关闭时行为一致，方案选择关闭子迭代器。

这体现了 refactoring principle 的优先级。

## 8. 优化动机

递归生成器可能形成长链。

假设 `child()` 返回可迭代对象。如果每一层生成器的函数体都手写成这样：

```python
for value in child():
    yield value
```

值要在多层生成器之间来回传递。PEP 380 提到，专门语法给解释器留下优化空间。

## 9. 和 async 的历史关系

`yield from` 后来成为早期 generator-based coroutine 的关键拼块。

在 `async` / `await` 之前，`asyncio` 代码常用 `yield from` 等待子协程或 Future。

PEP 492 引入 `async` / `await` 后，现代异步代码通常不再直接写旧式 generator coroutine。但理解 `yield from`，能看清 `await` 的前史。

## 10. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/yield_from_example.py
```

这个示例展示：

- 子生成器产出的值会穿透到 caller。
- 子生成器返回值会进入外层生成器。

## 11. 小结

`yield from` 不是简单的循环缩写。

它是生成器委托语法，负责转发值、异常、关闭信号和返回值。它让生成器代码更容易重构，也为后来的 generator-based coroutine 和 `await` 语义铺了路。

## 练习：最后一个值去哪了？

子生成器依次 `yield 8`、`yield 9`、`return 2`。外层只做委托并打印计数。调用者用 `list` 收到什么？

对照答案：收到 `[8, 9]`。第三次推进才结束子迭代，委托表达式得到 2。若外层还想把计数放进列表，就得另写一次 `yield`，这会改变原有接口。

## 参考资料

- PEP 380: https://peps.python.org/pep-0380/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 492: https://peps.python.org/pep-0492/
