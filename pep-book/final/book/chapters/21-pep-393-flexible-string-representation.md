# 第 21 节 PEP 393：灵活字符串表示

## 1. 本节问题

很多 Python 程序把字符串当成“字符序列”，这在语言层是对的。但解释器必须回答一个更具体的问题：这些字符在内存里到底用几个字节存？

PEP 393 的标题是 `Flexible String Representation`，目标版本是 Python 3.3。

它属于运行时章节。它不改变 Python 层 `str` API，却改变 CPython 存储 Unicode 字符串的方式。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 393 |
| Title | Flexible String Representation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

这是一篇理解 CPython 内存模型和 C API 的重要 PEP。

## 3. 背景

Unicode 字符范围很大。

如果每个字符都按 4 字节存储，ASCII-heavy 程序会浪费大量内存。

如果按 1 或 2 字节存储，又无法覆盖所有码点。

早期 narrow/wide build 让不同 Python 构建在内部表示上产生差异。PEP 393 通过按内容选择表示来统一模型。

## 4. 核心思路

字符串对象根据最大字符选择内部宽度：

| 字符范围 | 存储宽度 |
| --- | --- |
| ASCII | 1 字节 |
| Latin-1 非 ASCII | 1 字节 |
| BMP 中超出 Latin-1 的字符 | 2 字节 |
| 非 BMP 字符 | 4 字节 |

Python 层仍看到统一的 `str`。

## 5. 结构层级

PEP 393 定义：

```text
PyASCIIObject
PyCompactUnicodeObject
PyUnicodeObject
```

对象包含状态字段，例如：

```text
kind
compact
ascii
ready
```

这些字段给 CPython 判断内部表示和缓存状态。

## 6. compact unicode object

创建时知道长度和最大字符的字符串，可以使用 compact 布局。

字符数据紧跟对象头，减少额外指针和分配。

ASCII 字符串路径更短。Python 程序里大量标识符、属性名、模块名都能受益。

## 7. legacy object

PEP 393 保留 legacy object 以兼容旧 C API。

某些对象创建时未提供最大字符，先使用 `wstr`，之后在 `PyUnicode_READY` 时准备标准内部表示。

这体现了 PEP 的迁移策略：内部结构更新，但不能一次切断扩展生态。

## 8. UTF-8 表示

与 C 库交互经常需要 UTF-8。

PEP 393 鼓励以 UTF-8 作为向 C 代码暴露字符串的推荐方式。

字符串可按需计算 UTF-8 并缓存，避免所有字符串提前承担成本。

## 9. Python 层观察

Python 代码可以用 `sys.getsizeof()` 观察差异：

```python
import sys

for text in ["abc", "é", "汉", "🐍"]:
    print(len(text), sys.getsizeof(text))
```

具体数字依赖版本和平台。结论不要建立在某个固定字节数上。

## 10. 示例

文件：

```text
pep-book/examples/unicode_representation_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/unicode_representation_example.py
```

示例输出不同字符串的长度、最大码点和对象大小。

## 11. 工程结论

普通 Python 代码应遵守：

```text
字符数不等于字节数
I/O 边界显式 encode/decode
内存问题用真实数据测量
C 扩展使用现代 Unicode API
```

PEP 393 的设计让 Python 层保持简单，把表示选择留给运行时。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
为什么 Python 层的 str 可以统一，CPython 内部却要分多种宽度
为什么 narrow/wide build 差异会影响用户和扩展生态
为什么 len(s) 不能替代实际内存测量
什么时候只需要显式 encode/decode，什么时候才需要关心 Unicode C API
为什么运行时 PEP 的价值常常是把复杂度藏到稳定边界之后
```

## 13. 参考资料

- PEP 393: https://peps.python.org/pep-0393/
- Python Unicode C API: https://docs.python.org/3/c-api/unicode.html
