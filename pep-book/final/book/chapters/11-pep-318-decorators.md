# 第 11 章 PEP 318：函数和方法装饰器

## 1. 本章位置

PEP 318 的标题是 `Decorators for Functions and Methods`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.4。

装饰器让函数对象的变换出现在声明现场。本章关注两个问题：为什么变换要挪到 `def` 前面，以及装饰器语法如何映射到普通函数调用。

从这一章开始，书稿进入一组语言核心语法。它们共同关心一件事：把原本散在别处的意图，搬到读者第一眼能看到的位置。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 318 |
| Title | Decorators for Functions and Methods |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4 |

PEP 318 只引入函数和方法装饰器。类装饰器后来由 PEP 3129 加入。

## 3. 旧写法

装饰器语法前，函数变换写在函数体后面：

```python
def build(cls):
    ...

build = classmethod(build)
```

这个写法的问题：

- 变换离函数声明远。
- 函数名重复。
- 多个变换时阅读顺序不直接。
- 长函数中，读者要到末尾才发现函数对象被替换。

PEP 318 把变换移到函数声明前。

## 4. 装饰器语义

先设 `f` 和 `g` 都是接收并返回函数的装饰器。只想观察顺序时，可以让它们打印自己的名字，原样返回收到的函数。

```python
@g
@f
def func():
    pass
```

只看应用顺序，可把它展开成：

```python
def func():
    pass

func = g(f(func))
```

离 `def` 最近的 `f` 先作用，`g` 接收它的结果。两段代码的名字绑定却不同。假设全局 `func` 原来是字符串 `"old"`，两个装饰器都去读它。用 `@` 时，两次都读到旧值，最后才绑定装饰结果；手写展开时，两次都已能读到刚定义的函数。

这不是注解语法。装饰器会调用对象，并把返回值重新绑定给函数名。

## 5. 装饰器工厂

装饰器可以带参数。先用一个假设的重试工厂 `retry` 看调用关系，后面再写能运行的版本：

```python
@retry(times=3)
def fetch():
    ...
```

假设 `fetch` 是尚未装饰的原函数。同样只展开调用关系，忽略临时绑定的差别：

```python
fetch = retry(times=3)(fetch)
```

第一层调用生成装饰器，第二层调用装饰函数。

这类结构常用于权限、缓存、重试、注册、路由、测试标记等场景。

### 第一次失败，第二次成功

先想象两个装饰器工厂。`log("outer")` 和 `retry(2)` 在定义函数时从上往下求值，取得的装饰器再从下往上应用。调用时从最外层进入。要看出差别，让第一次读取超时。

```python
from functools import wraps

def layer(name):
    print("make", name)
    def decorate(func):
        print("wrap", name)
        @wraps(func)
        def call():
            if name == "log":
                print("read")
                return func()
            try:
                return func()
            except TimeoutError:
                return func()
        return call
    return decorate

attempts = iter([False, True])

@layer("log")
@layer("retry")
def read():
    if not next(attempts):
        raise TimeoutError
    return "ok"

print(read())
```

这里用同一个工厂产生两种行为。日志包住整次业务调用，只记一次 `read`。调换两行装饰器，从头运行，日志包在重试内侧，记录两次尝试。若监控系统拿日志算业务量，差了一倍。

## 6. 语法位置

PEP 318 讨论过许多替代方案：

- 放在函数定义后。
- 放在 `def` 行中间。
- 放在参数列表后。
- 放进函数体开头。
- 使用新 block。
- 使用列表或其他括号。
- 使用新关键字。

采用的位置在 `def` 前一行。

主要理由：

- 读者在进入函数体前看到变换。
- `def name(` 仍然容易搜索。
- 多个装饰器一行一个，扫描清楚。
- 让读者分清执行 `def` 时发生的变换和调用函数时执行的语句。

## 7. 设计目标

PEP 318 的设计目标包括：

- 支持任意 callable wrapper。
- 支持 `classmethod()`、`staticmethod()`。
- 支持多个 wrapper。
- 支持带参数的 wrapper 构造。
- 不阻碍搜索函数定义。
- 不让编辑器、parser 和工具承担过高成本。

这些目标说明装饰器语法不仅在服务写作者，也在服务阅读、搜索和工具。

## 8. 工程风险

装饰器可以隐藏重要行为。

常见风险：

- 改变返回值类型。
- 捕获或改写异常。
- 隐式加权限检查、事务、缓存或重试。
- 破坏原函数的 `__name__`、`__doc__`、签名。
- 多个装饰器顺序影响行为。

写装饰器时通常要使用 `functools.wraps` 保留元数据。

## 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/decorator_example.py
```

示例展示：

- 普通装饰器。
- 带参数的装饰器工厂。
- 装饰器堆叠。

示例中的 `type: ignore[return-value]` 来自装饰器返回类型的简化：运行时返回的是包装函数，类型标注为了保持示例短小，没有展开完整的 `ParamSpec`/`Callable` 类型表达。这不影响运行时语义。

## 10. 小结

PEP 318 把函数对象变换移到声明现场。

装饰器语义本身很普通：调用 callable，并把返回值绑定回函数名。语法争议的核心不在“能不能实现”，而在读者在哪里看到函数语义被改变。

## 练习：上报哪种次数？

需要按后端尝试次数计费，哪一层在外？若每次都超时，第二次失败谁处理？

对照答案：重试在外，每次调用内层记录一次。这个示例只捕获第一次失败，第二次超时传回调用者。`wraps` 保留名字，并不改变这个调用顺序；第 32 章再查签名。

## 参考资料

- PEP 318: https://peps.python.org/pep-0318/
- PEP 3129: https://peps.python.org/pep-3129/
