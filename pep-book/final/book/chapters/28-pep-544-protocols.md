# 第 28 节 PEP 544：Protocol

## 1. 本节问题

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
class FileResource(Resource):
    ...
```

类型检查器通过继承关系判断兼容性。

这种模式适合框架基类和共享实现。

## 4. structural subtyping

structural 类型关系来自成员结构。

如果一个对象有 `close() -> None`，它就能满足一个要求 `close()` 的协议。

```python
from typing import Protocol


class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

类不需要显式继承这个协议。

## 5. 基本写法

```python
from typing import Protocol


class SupportsClose(Protocol):
    def close(self) -> None:
        ...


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

T = TypeVar("T")


class Reader(Protocol[T]):
    def read(self) -> T:
        ...
```

泛型协议可以表达输入和输出之间的类型关系。

## 8. runtime_checkable

默认 Protocol 不用于运行时结构检查。

需要简单运行时检查时：

```python
from typing import Protocol, runtime_checkable


@runtime_checkable
class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

`isinstance(obj, SupportsClose)` 只检查成员存在，不检查完整类型签名。

## 9. 非目标

PEP 544 明确不追求复杂运行时协议检查。

Protocol 也不想替代所有类和 ABC。

它的目标是给静态工具表达接口形状。

## 10. 示例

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

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
什么时候函数参数只需要一个结构协议而不是基类
nominal subtyping 和 structural subtyping 分别看什么
Protocol 属性为什么要谨慎处理可变写入
runtime_checkable 能检查什么以及不能检查什么
什么时候 Protocol 会让接口更清楚，什么时候会制造过大的抽象
```

## 13. 参考资料

- PEP 544: https://peps.python.org/pep-0544/
- Typing Protocol spec: https://typing.python.org/en/latest/spec/protocol.html
- Python Protocol docs: https://docs.python.org/3/library/typing.html#typing.Protocol
