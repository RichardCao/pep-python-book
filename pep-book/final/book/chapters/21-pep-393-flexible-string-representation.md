# 第 21 章 PEP 393：灵活字符串表示

## 1. 本章问题

很多 Python 程序把字符串当成“字符序列”，这在语言层是对的。但解释器必须回答一个更具体的问题：这些字符在内存里到底用几个字节存？

PEP 393 改变了 CPython 存储 Unicode 字符串的方式，Python 层仍然操作同一种 `str`。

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

以下是 PEP 393 当年的结构与字段，不是现行布局清单。尤其注意 `state.ready`，CPython 3.12 已按 PEP 623 将它移除。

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

以下是 PEP 393 当年的过渡设计。CPython 3.12 按 PEP 623 移除了 `wstr` 等兼容字段，不能照这段历史推断新版布局。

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

### 一行文本，三种长度

```python
import sys

for sample in ("AA", "éé", "汉字", "A😀"):
    print(sample, len(sample), len(sample.encode()), sys.getsizeof(sample))
```

`len` 数的是 Unicode 码点，这里都是 2。一个看起来像 é 的组合序列 `"e\u0301"` 也占两个码点。这四个样本的 UTF-8 字节数依次是 2、4、6、5。最后一行明明比汉字少一个编码字节，CPython 的内部表示却要容纳那个高码点，连旁边的 A 也使用较宽的单元。对象头、对齐、是否为纯 ASCII 都会影响最后一列。换解释器或版本，不要把某次量出的字节数当作协议。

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
码点数不等于编码后的字节数
I/O 边界显式 encode/decode
内存问题用真实数据测量
C 扩展使用现代 Unicode API
```

PEP 393 的设计让 Python 层保持简单，把表示选择留给运行时。

## 练习：把表情移到开头

改成 `"😀A"`，能靠调整顺序减少这段 UTF-8 的长度或最大码点吗？

对照答案：两者都不变。若要估传输量应当按指定编码测字节，若要估对象开销应在目标解释器测量。

## 参考资料

- PEP 393: https://peps.python.org/pep-0393/
- Python Unicode C API: https://docs.python.org/3/c-api/unicode.html
- PEP 623: https://peps.python.org/pep-0623/
