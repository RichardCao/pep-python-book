# 第 5 节 PEP 257：docstring 的运行时位置

## 1. 本节位置

PEP 257 的标题是 `Docstring Conventions`。它是 Active 状态的 Informational PEP。

docstring 看起来只是文档写法，但它在 Python 中有运行时位置。模块、函数、类、方法定义中的第一条字符串字面量会成为对象的 `__doc__` 属性。

本节从这个事实出发，讨论 PEP 257 为什么不只是文案规范。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 257 |
| Title | Docstring Conventions |
| Status | Active |
| Type | Informational |
| Created | 29-May-2001 |

PEP 257 只管 docstring 的高层结构，不规定内部 markup 语法。

这意味着 reStructuredText、Google style、NumPy style 等格式选择，不是本节重点。先把 docstring 放对位置、写对第一句。

## 3. docstring 的定义

PEP 257 定义 docstring：模块、函数、类或方法定义中的第一条语句，如果是字符串字面量，就成为该对象的 `__doc__`。

示例：

```python
class PepCard:
    """Store a compact reading card for one PEP."""

    def label(self) -> str:
        """Return the display label used in article drafts."""
        return "PEP 257: Docstring Conventions"
```

运行时可以读取：

```python
print(PepCard.__doc__)
print(PepCard.label.__doc__)
```

普通注释不会进入对象模型。

## 4. docstring 与 comment 的分工

| 文本 | 是否进入运行时对象 | 典型用途 |
| --- | --- | --- |
| comment | 否 | 解释局部约束、历史原因、实现细节 |
| docstring | 是 | 说明公共对象的用途和行为 |

这一区分会影响工具：

- `help()` 使用 docstring。
- IDE hover 文档使用 docstring。
- 文档生成器会提取 docstring。
- 自动索引可能只取 docstring 第一行。

因此，公共 API 的 docstring 属于接口表面。

## 5. 一行 docstring

PEP 257 建议一行 docstring 用三引号，并写成短句。

示例：

```python
def normalize(name: str) -> str:
    """Return a normalized user name."""
    return name.strip().lower()
```

它不推荐把签名抄进去：

```python
def normalize(name):
    """normalize(name) -> str"""
```

普通 Python 函数的签名可以通过 introspection 获得。重复签名会制造漂移风险。

docstring 应补充签名表达不了的信息。

## 6. 多行 docstring

多行 docstring 的基本结构：

```text
摘要行

详细说明
```

示例：

```python
def load_index(path):
    """Load a PEP index file.

    The file must be UTF-8 encoded JSON produced by the local fetch script.
    """
```

摘要行要能单独进入索引。空行把摘要和说明拆开。工具和人都依赖这个结构。

## 7. 不同对象写什么

PEP 257 对不同对象给出不同方向。

| 对象 | docstring 应关注 |
| --- | --- |
| module | 导出的类、异常、函数和模块用途 |
| package | 导出的模块和子包 |
| function / method | 行为、参数、返回值、副作用、异常、调用限制 |
| class | 行为、公共方法、实例变量、子类接口 |
| script | 命令行用法、环境变量、文件 |

这张表能帮助判断 docstring 的粒度。

函数名已经表达动作时，docstring 更该写边界。

```python
def parse_pep_number(value: str) -> int:
    """Parse a PEP number.

    Raise ValueError if the input is empty or contains non-digit characters.
    """
```

这里异常边界比“parse”本身更有信息量。

## 8. 类型注解之后的 docstring

类型注解减少了 docstring 的一部分负担。

```python
from pathlib import Path


def read_text(path: Path) -> str:
    """Read UTF-8 text from a file."""
```

`Path` 和 `str` 已经在签名中。docstring 可以关注编码、异常、缓存、副作用、路径语义。

类型注解描述形状。docstring 描述行为。

如果 docstring 重复类型注解，后续修改会出现两份真相。

## 9. 示例文件

运行本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/docstring_conventions_example.py
```

它会打印类和方法的 `__doc__`，展示 docstring 如何进入对象。

## 10. 小结

PEP 257 的重点不是选择某种文档格式。

它先把 docstring 放到 Python 对象模型里看：docstring 是对象的一部分，会被运行时和工具读取。公共 API 的 docstring 应避免重复签名，优先记录调用者要知道的行为边界。

## 练习

1. 找一个公共函数，删除 docstring 中重复类型注解的信息。
2. 为一个函数补充异常说明，而不是重复函数名。
3. 在解释器中打印某个类和方法的 `__doc__`，观察 docstring 如何暴露给运行时。

## 参考资料

- PEP 257: https://peps.python.org/pep-0257/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 256: https://peps.python.org/pep-0256/ （背景资料，Rejected）
- PEP 258: https://peps.python.org/pep-0258/ （背景资料，Rejected）

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
一段字符串是否会成为对象的 __doc__
docstring 和普通 comment 应该分别承担什么信息
第一句摘要能否独立出现在 help() 或自动索引里
docstring 是否重复了函数签名或类型注解
公共 API 的行为边界、异常、副作用和调用限制是否写进了 docstring
```
