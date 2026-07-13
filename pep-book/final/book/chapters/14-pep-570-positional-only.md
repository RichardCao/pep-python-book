# 第 14 节 PEP 570：仅位置参数

## 1. 本节位置

PEP 570 的标题是 `Python Positional-Only Parameters`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `/`，让纯 Python 函数可以声明仅位置参数。

本节关注它的 API 含义：参数名是否应暴露给调用者。

PEP 572 给表达式增加了绑定名字的能力。PEP 570 则反过来收窄调用接口：有些参数名字只属于实现，不应该变成调用者能依赖的契约。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 570 |
| Title | Python Positional-Only Parameters |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

基本语法：

```python
def name(positional_only, /, positional_or_keyword, *, keyword_only):
    ...
```

`/` 左边的参数只能按位置传。

## 3. 历史背景

Python 早期只有位置调用。后来参数变成 positional-or-keyword。

许多 C 实现的内置函数仍保留仅位置参数语义，例如：

```text
len(obj, /)
```

但纯 Python 函数长期无法直接表达同样签名，只能借助 `*args`、`**kwargs` 手写解析。

PEP 570 将这种接口能力带回 Python 语法。

## 4. 参数名作为公共 API

普通函数：

```python
def lookup(key):
    ...
```

调用者可以写：

```python
lookup(key="name")
```

这让 `key` 成为外部可依赖的名字。以后改名可能破坏用户代码。

仅位置参数：

```python
def lookup(key, /):
    ...
```

调用者只能写：

```python
lookup("name")
```

函数作者保留了重命名参数的空间。

## 5. 三种参数区间

```python
def f(a, b, /, c, d, *, e, f):
    ...
```

| 区间 | 调用方式 |
| --- | --- |
| `a, b` | 仅位置 |
| `c, d` | 位置或关键字 |
| `e, f` | 仅关键字 |

`/` 和 `*` 一起使用，能把函数调用契约写在签名里。

## 6. PEP 399 和实现一致性

PEP 570 还服务纯 Python 和 C 加速模块的一致性。

PEP 399 要求标准库中新模块的 C 加速版本和纯 Python 版本尽量保持接口一致。没有 `/` 时，C 函数能拒绝关键字参数，纯 Python 版本很难用签名表达同样接口。

PEP 570 减少了这种差异。

## 7. 子类覆写

基类：

```python
class Base:
    def meth(self, arg):
        ...
```

子类：

```python
class Sub(Base):
    def meth(self, other_arg):
        ...
```

如果调用者写 `x.meth(arg=12)`，传入 `Sub` 时可能出错。

如果基类定义为：

```python
class Base:
    def meth(self, arg, /):
        ...
```

调用者无法依赖 `arg` 这个名字，子类有更多覆写空间。

## 8. 使用边界

适合：

- 参数名没有外部语义。
- 想和内置函数或 C API 行为对齐。
- 公共 API 要保留参数重命名自由。
- 子类覆写中不希望参数名进入契约。

不适合：

- 多个同类型参数容易混淆。
- 关键字调用明显提高可读性。
- 业务接口需要参数名承载领域语义。

## 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/positional_only_example.py
```

示例展示 `/` 左侧参数拒绝关键字调用。

## 10. 小结

PEP 570 的 `/` 不是语法装饰。

它控制参数名是否暴露给调用者。对公共 API 来说，这直接影响兼容性、子类覆写和实现一致性。

## 练习

1. 写一个函数，使用 `/` 和 `*` 同时声明三类参数。
2. 找一个参数名没有外部意义的函数，判断它是否适合改成 positional-only。
3. 在解释器里调用 `len(obj=[1, 2, 3])`，观察错误信息。

## 参考资料

- PEP 570: https://peps.python.org/pep-0570/
- PEP 399: https://peps.python.org/pep-0399/

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
某个参数名是否已经成为调用者可依赖的公共 API
关键字调用是否明显提高了可读性
使用 / 是否只是为了保护实现细节或保留重命名空间
纯 Python 实现和 C 加速实现是否需要保持相同签名约束
子类覆写时是否应该避免把基类参数名暴露给调用者
```
