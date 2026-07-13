# 第 7 节 PEP 255：简单生成器

## 1. 本节位置

PEP 255 的标题是 `Simple Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.2。

本节进入语言核心部分。前面几节讲 PEP 机制、风格、文档和兼容性；从这里开始，我们看 Python 语法如何改变控制流。

生成器的入口问题是 producer 和 consumer 之间如何分配状态，不只是少写几行代码。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 255 |
| Title | Simple Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.2 |
| Requires | PEP 234 |

PEP 234 提供 iterator 基础。PEP 255 在这个基础上加入 generator function 和 `yield`。

## 3. 旧方案的问题

PEP 255 的 Motivation 对比了几类旧方案。

| 方案 | 问题 |
| --- | --- |
| callback | consumer 状态外泄，控制流不自然 |
| 一次性列表 | 内存和提前停止成本高 |
| 手写 iterator | producer 需要手动维护状态机 |
| thread | 成本高，平台差异大 |
| Stackless coroutine | 能力强，但实现和生态成本更高 |

生成器给出一个小得多的语言机制：函数可以暂停，把值交给 caller，下次从暂停点继续。

## 4. 基本语义

含有 `yield` 的函数是 generator function。

调用 generator function 时，函数体不会立即执行；调用返回 generator iterator。

每次 `next()`，生成器运行到下一个 `yield`、`return` 或函数体结束。

```python
def demo():
    yield 1
    yield 2


g = demo()
print(next(g))
print(next(g))
```

`yield` 暂停函数帧。局部变量、指令位置和求值栈都会保留。

## 5. 生成器和 iterator protocol

生成器对象本身是 iterator。

```python
g = demo()
assert iter(g) is g
```

这让生成器能直接进入 `for` 循环、推导式、`list()`、`sum()` 等消费 iterator 的接口。

PEP 255 没有发明一套和 Python 其他迭代机制分离的新协议。它把生成器接到了已有 iterator protocol 上。

## 6. 结束和异常

生成器耗尽时抛出 `StopIteration`。

`for` 循环会捕获这个异常并停止。

PEP 255 当时允许 generator 中写 `return`，但不允许 `return value`。`return` 表示生成器结束。

未捕获异常会终止生成器。生成器终止后，再恢复会得到 `StopIteration`。

## 7. 早期限制：try/finally

PEP 255 不允许 `yield` 出现在 `try/finally` 的 `try` 子句中。

原因是生成器暂停后不保证一定被恢复。`finally` 的语义要求清理能执行。如果生成器没人继续迭代，资源释放就可能悬空。

这个限制后来由 PEP 342 处理。PEP 342 加入 `close()` 和 `GeneratorExit`，让生成器清理有了协议。

## 8. 树遍历示例

本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/simple_generator_example.py
```

核心代码：

```python
def inorder(node):
    if node is None:
        return

    yield from inorder(node.left)
    yield node.label
    yield from inorder(node.right)
```

这里用了现代 `yield from`，但它展示的是 PEP 255 的核心收益：递归遍历仍保持递归形状。

手写 iterator 也能做到，但需要把调用栈状态搬进对象或列表。

## 9. 设计取舍

PEP 255 的一个争议点是继续使用 `def`。

设计收益：

- generator function 仍像函数。
- 语法变化小。
- `yield` 明确标记暂停点。

代价：

- 调用含 `yield` 的函数时，不执行函数体。
- 读者必须检查函数体才能知道调用返回普通值还是 generator iterator。

这个代价今天仍在。读函数时，看到 `yield` 就要切换模型。

## 10. 小结

PEP 255 把“可暂停函数”引入 Python。

它解决 producer/consumer 状态分配问题，同时接入 iterator protocol。它还没有双向通信、可靠清理和委托语义。后续 PEP 342 和 PEP 380 会继续扩展这条线。

## 练习

1. 写一个生成器，逐行读取文件并在遇到空行时停止。
2. 把一个手写 iterator 类改成 generator function。
3. 找一个递归遍历问题，比较手写栈和生成器写法。

## 参考资料

- PEP 255: https://peps.python.org/pep-0255/
- PEP 234: https://peps.python.org/pep-0234/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 380: https://peps.python.org/pep-0380/

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候 generator function 比一次性列表、callback 或手写 iterator 更合适
调用含 yield 的函数时，为什么返回的是 generator iterator 而不是普通返回值
生成器如何把局部变量、指令位置和求值栈留在暂停点
consumer 提前停止时，资源清理是否会成为问题
PEP 255 的能力边界在哪里，哪些问题要等 PEP 342 或 PEP 380
```
