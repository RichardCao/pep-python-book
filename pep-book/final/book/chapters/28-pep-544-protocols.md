# 第 28 章 PEP 544：Protocol

## 1. 本章问题

Python 很多接口不是靠继承成立的。一个对象能不能被传入，常常取决于它有没有需要的方法和属性。PEP 484 给了类型提示基础，但还没有把这种结构化 duck typing 标准化为 `Protocol`；PEP 544 的任务，是让类型检查器也看懂它。

PEP 544 的标题是 `Protocols: Structural subtyping (static duck typing)`，目标版本是 Python 3.8。

它补上 PEP 484 主要偏 nominal subtyping 的缺口，让类型系统能表达 Python 常见的 duck typing。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 544 |
| Title | Protocols: Structural subtyping (static duck typing) |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

Protocol 的主要目标是静态结构化子类型。

## 3. nominal subtyping

nominal 类型关系来自名字和继承：

```python
class Resource:
    pass

class FileResource(Resource):
    ...
```

类型检查器通过继承关系判断兼容性。

这种模式适合框架基类和共享实现。

## 4. structural subtyping

structural 类型关系来自成员结构。

如果一个对象有 `close() -> None`，它就能满足一个要求 `close()` 的协议。

```python
from typing import Protocol, runtime_checkable

@runtime_checkable

class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

类不需要显式继承这个协议。

## 5. 基本写法

接着用刚定义的协议。装饰器是为第 8 节的运行时实验准备的，静态检查不靠它。

```python
def shutdown(resource: SupportsClose) -> None:
    resource.close()
```

任何拥有兼容 `close()` 方法的对象都能传入。

## 6. 协议属性

```python
from typing import Protocol

class HasName(Protocol):
    name: str
```

协议可以描述属性。

mutable attribute 的类型关系要保守，因为写入操作会影响类型安全。

## 7. 泛型 Protocol

```python
from typing import Protocol, TypeVar

Result = TypeVar("Result", covariant=True)

class Reader(Protocol[Result]):
    def read(self) -> Result:
        ...
```

返回类型只出现在输出端，因此这里声明协变。例如，能读出猫的读取器也能当作读取动物的对象使用。若再提供写入方法，允许写入任意动物就可能伤害原来的约束，不能照抄这条声明。

## 8. runtime_checkable

默认 Protocol 不用于运行时结构检查。

这里沿用第 4 节带 `@runtime_checkable` 的协议和第 5 节的 `shutdown`。先试一个签名匹配的对象：

```python
class Handle:
    def close(self) -> None:
        pass

obj = Handle()
print(isinstance(obj, SupportsClose))
```

`isinstance(obj, SupportsClose)` 只检查成员存在，不检查完整类型签名。

### 有门把手，未必拧得动

接着用上面的可运行时检查协议和 `shutdown`。一位库作者给关闭操作加了必填参数。

```python
class Wrong:
    def close(self, force: bool) -> None:
        pass

resource = Wrong()
print(isinstance(resource, SupportsClose))
shutdown(resource)
```

先打印 `True`，再因缺少 `force` 抛 `TypeError`。对照 `type_lab.py`，不带这个参数的实现可以传给 `release`，`Wrong` 在调用行就被 mypy 拒绝。要是只有运行时检查，你直到释放资源时才发现协议谈不拢。给 `force` 一个合适的默认值可以恢复无参调用，前提是默认行为也满足业务的关闭约定。

## 9. 非目标

PEP 544 明确不追求复杂运行时协议检查。

Protocol 也不想替代所有类和 ABC。

它的目标是给静态工具表达接口形状。

## 10. 示例

先运行只依赖静态协议的版本。连接与缓存没有共同的业务基类，仍可交给同一个关闭函数。

```bash
.venv-3.11/bin/python pep-book/examples/typing_protocol_example.py
```

再对照运行时协议：

文件：

```text
pep-book/examples/protocol_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/protocol_example.py
```

示例展示隐式满足协议和 `runtime_checkable`。

## 11. 工程结论

适合 Protocol：

```text
插件接口
测试替身
第三方类适配
只依赖少数方法的函数参数
回调对象
```

不适合：

```text
需要共享实现
需要强运行时验证
方法很多的大接口
带有生命周期约束或默认实现的接口
```

Protocol 让类型检查器理解 Python 已经存在的 duck typing 风格。

PEP 544 是历史设计文档。Protocol 的当前静态规范看 typing specs，运行时对象和 `runtime_checkable` 行为看 Python 的 `typing.Protocol` 文档。

## 练习：把参数换成可选的

若实现改成 `close(self, force: bool = False)`，能否按协议无参调用？能据此证明文件一定刷盘吗？

对照答案：签名允许无参调用。刷盘是行为保证，不能靠协议的成员检查证明，需要实现约定和失败测试。

## 参考资料

- PEP 544: https://peps.python.org/pep-0544/
- Typing Protocol spec: https://typing.python.org/en/latest/spec/protocol.html
- Python Protocol docs: https://docs.python.org/3/library/typing.html#typing.Protocol
