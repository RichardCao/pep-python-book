# 第 12 章 PEP 498：f-string

## 1. 本章位置

PEP 498 的标题是 `Literal String Interpolation`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.6。

f-string 是现代 Python 最常用的字符串格式化方式之一。本章关注它的设计位置：它没有替代所有格式化机制，而是给高频的局部字符串构造提供更贴近表达式现场的语法。

上一章的装饰器把函数变换搬到声明现场；这一章的 f-string 把表达式搬回字符串现场。两者都在处理同一个阅读问题：相关信息离得太远，读者就要来回对照。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 498 |
| Title | Literal String Interpolation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.6 |

PEP 498 明确不移除、不弃用已有格式化方式。

## 3. 旧机制

Python 已有：

- `%` formatting。
- `str.format()`。
- `string.Template`。

`%` formatting 有类型限制和 tuple 单值陷阱。

`str.format()` 支持 `__format__` 协议，但常有重复。以下短例用 `value = 42`、`name = "Ada"`、`age = 8`，`date` 取 `datetime.date(2015, 8, 1)`（先 `import datetime`）：

```python
"The value is {value}.".format(value=value)
```

f-string：

```python
f"The value is {value}."
```

它把表达式放在字符串出现的位置。

## 4. 运行时表达式

f-string 是运行时求值表达式。

```python
f"{name} will be {age + 1}"
```

`age + 1` 在当前位置的作用域中求值。

这意味着：

- 它能访问 local 和 global 名字。
- 它能调用函数。
- 它不是模板文件。
- 它不会延迟到之后求值。

假设已导入 `logging`，`logger` 是日志器，`expensive()` 负责生成数据。分别试下面三种写法，关掉 DEBUG，哪一种能省下这次计算？

```python
logger.debug(f"payload={expensive()}")

logger.debug("payload=%s", expensive())

if logger.isEnabledFor(logging.DEBUG):
    logger.debug("payload=%s", expensive())
```

前两种都要先算出实参。第一种还要当场拼好字符串；第二种把 `%s` 的替换留到日志消息格式化时，关掉 DEBUG 就省了这一步。只有第三种先查级别，连 `expensive()` 也不调用。

## 5. `__format__` 协议

PEP 498 复用 `str.format()` 的格式 mini-language 和 `__format__` 协议。

```python
f"{value:#06x}"
f"{date:%Y-%m-%d}"
```

自定义对象可实现 `__format__`。

这让 f-string 接入已有格式化模型，而不只是简单字符串插值。

## 6. 表达式和格式说明

这是结构示意，转换和格式说明都可省略，分隔用的空格不要照抄：

```text
f"... {expression !conversion :format_spec} ..."
```

常见形式：

```python
f"{name!r}"
f"{value:.2f}"
f"{date:%A}"
```

格式说明也可以包含表达式：

```python
value, width, precision = 3.14159, 6, 2
f"{value:{width}.{precision}f}"
```

这里得到宽度为 6、保留两位小数的 `  3.14`。表达式过复杂时，应先提取变量。

## 7. 转义和边界

字面量大括号要双写：

```python
f"{{value={value}}}"
```

PEP 498 的 f-string 表达式部分有一些早期限制。后来 PEP 701 继续放宽并正式化 f-string 语法。

在本章只需要记住：f-string 同时受字符串词法、Python 表达式语法和 format specifier 规则约束。

### 同一行源码，两个失败位置

```python
record = {"count": 7}
print(f"count={record["count"]:03d}")
```

在 CPython 3.11，替换字段里复用了外层双引号，解析时就报 `SyntaxError`；3.12 按 PEP 701 的语法打印 `count=007`。把内层改成单引号，两版都能解析。再把 7 换成字符串 `"7"`，整数格式 `d` 不再适用，运行到格式化才报 `ValueError`。

若用 `"{count:03d}".format(**record)`，同样走格式化协议；`string.Template("count=$count").substitute(record)` 只替换成 7，不会自动补零。模板由用户提供时，我会限定可见字段和替换规则，不把输入拼成源码求值。

## 8. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/f_string_example.py
```

示例展示：

- 自定义 `__format__`。
- 日期格式化。
- 调试输出写法。

## 9. 适用边界

适合：

- 局部字符串拼装。
- 表达式和文本距离很近。
- 需要格式 mini-language。
- 调试输出。

不适合：

- 日志级别关闭时，希望跳过消息格式化。
- 用户提供模板。
- 翻译流程复杂的 i18n 文本。
- 表达式过长或有副作用。

## 10. 小结

PEP 498 解决的是表达式和字符串模板分离带来的阅读成本。

f-string 复用 `__format__`，在运行时求值。它不是模板系统，也不适合把复杂逻辑塞进字符串。它最适合短距离、低副作用、可读性明确的字符串构造。

## 练习：修引号还是修数据？

3.12 上保留原引号，删掉字典里的 `count`。程序会先报告格式错吗？

对照答案：会先抛 `KeyError`。表达式必须先取到对象，才能执行它的格式化协议。若仍支持 3.11，另须修改引号。

## 参考资料

- PEP 498: https://peps.python.org/pep-0498/
- PEP 3101: https://peps.python.org/pep-3101/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 701: https://peps.python.org/pep-0701/
- PEP 387: https://peps.python.org/pep-0387/
