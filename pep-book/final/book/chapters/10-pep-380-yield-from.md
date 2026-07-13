# 第 10 节 PEP 380：`yield from`

## 1. 本节位置

PEP 380 的标题是 `Syntax for Delegating to a Subgenerator`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.3。

PEP 255 引入生成器。PEP 342 增强生成器协议。上一节看到这些能力如何支撑 `contextlib.contextmanager`。PEP 380 则回到生成器内部，处理生成器重构：当一段含 `yield` 的代码被抽到子生成器中，外层生成器如何保持行为。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 380 |
| Title | Syntax for Delegating to a Subgenerator |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

核心语法：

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
| `next()` | 推进子迭代器 |
| `send(value)` | 若子迭代器支持 `send()`，将值送入子迭代器；否则非 `None` 值会报错 |
| `throw(exc)` | 若子迭代器支持 `throw()`，将异常送入子迭代器；否则异常继续抛出 |
| `close()` | 关闭子迭代器，如果它有 `close` |
| 子生成器 `return value` | 成为 `yield from` 表达式的值 |

这让外层生成器在委托期间像透明通道。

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

## 7. 关闭语义

当 delegating generator 在 `yield from` 处被关闭时，如果子迭代器有 `close()`，它也会被调用。

PEP 380 对这个点有讨论：如果子迭代器还有其他引用，关闭它可能显得过早。但为了让“拆出去的代码”和“没拆出去的代码”在显式关闭时行为一致，方案选择关闭子迭代器。

这体现了 refactoring principle 的优先级。

## 8. 优化动机

递归生成器可能形成长链。

如果每层都手写：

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

## 练习

1. 用 `for/yield` 写一个委托生成器，再改成 `yield from`。
2. 写一个子生成器 `return value`，在外层生成器里接收这个值。
3. 查一段早期 `asyncio` 代码，观察 `yield from` 如何扮演等待子协程的角色。

## 参考资料

- PEP 380: https://peps.python.org/pep-0380/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 492: https://peps.python.org/pep-0492/

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
yield from 和简单 for/yield 在 next() 之外有什么差别
send()、throw()、close() 在委托期间会怎样传递
子生成器的 return value 如何进入 yield from 表达式
关闭外层生成器时，为什么子迭代器也可能被关闭
为什么 refactoring principle 是理解 PEP 380 的核心
```
