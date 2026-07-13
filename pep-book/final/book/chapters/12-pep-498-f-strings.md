# 第 12 节 PEP 498：f-string

## 1. 本节位置

PEP 498 的标题是 `Literal String Interpolation`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.6。

f-string 是现代 Python 最常用的字符串格式化方式之一。本节关注它的设计位置：它没有替代所有格式化机制，而是给高频的局部字符串构造提供更贴近表达式现场的语法。

上一节的装饰器把函数变换搬到声明现场；这一节的 f-string 把表达式搬回字符串现场。两者都在处理同一个阅读问题：相关信息离得太远，读者就要来回对照。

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

`str.format()` 支持 `__format__` 协议，但常有重复：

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

日志场景要注意：

```python
logger.debug(f"payload={expensive()}")
```

`expensive()` 会先执行。需要惰性日志时，应使用 logging 的参数机制。

## 5. `__format__` 协议

PEP 498 复用 `str.format()` 的格式 mini-language 和 `__format__` 协议。

```python
f"{value:#06x}"
f"{date:%Y-%m-%d}"
```

自定义对象可实现 `__format__`。

这让 f-string 接入已有格式化模型，而不只是简单字符串插值。

## 6. 表达式和格式说明

f-string 的基本结构：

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
f"{value:{width}.{precision}}"
```

表达式过复杂时，应先提取变量。

## 7. 转义和边界

字面量大括号要双写：

```python
f"{{value={value}}}"
```

PEP 498 的 f-string 表达式部分有一些早期限制。后来 PEP 701 继续放宽并正式化 f-string 语法。

在本节只需要记住：f-string 同时受字符串词法、Python 表达式语法和 format specifier 规则约束。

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

- 惰性日志。
- 用户提供模板。
- 翻译流程复杂的 i18n 文本。
- 表达式过长或有副作用。

## 10. 小结

PEP 498 解决的是表达式和字符串模板分离带来的阅读成本。

f-string 复用 `__format__`，在运行时求值。它不是模板系统，也不适合把复杂逻辑塞进字符串。它最适合短距离、低副作用、可读性明确的字符串构造。

## 练习

1. 把一段 `.format()` 代码改写成 f-string，并观察变量名重复是否减少。
2. 写一个类，实现 `__format__` 并在 f-string 中使用。
3. 找一条 logging 语句，判断 f-string 是否会提前执行昂贵表达式。

## 参考资料

- PEP 498: https://peps.python.org/pep-0498/
- PEP 3101: https://peps.python.org/pep-3101/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 701: https://peps.python.org/pep-0701/
- PEP 387: https://peps.python.org/pep-0387/

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
f-string 中的表达式是否会在当前位置立即求值
日志语句是否需要保留 logging 的惰性参数机制
格式说明是否应该交给对象的 __format__ 处理
字符串里的表达式是否已经复杂到应该先命名中间变量
用户模板、i18n 文本或外部配置是否不该使用 f-string
```
