# 第 13 章 PEP 572：赋值表达式

## 1. 本章位置

PEP 572 的标题是 `Assignment Expressions`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `NAME := expr`，也就是常说的海象运算符。本章关注它为什么进入 Python，以及它为什么被限制在许多语法位置之外。

上一章把表达式放进字符串现场；这一章更进一步，把名字绑定放进表达式。能力更强，争议也更大。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 572 |
| Title | Assignment Expressions |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

语法记号如下，不能单独当一条语句运行：

```python
NAME := expr
```

它返回 `expr` 的值，同时将该值绑定到 `NAME`。

## 3. 动机：真实代码里的复用

PEP 572 强调真实代码。

支持者观察到，开发者有时为了少写一行或少一层缩进，会重复计算表达式。

设 `pattern` 是带一个捕获组的正则表达式，`data` 是输入字符串。

```python
group = pattern.search(data).group(1) if pattern.search(data) else None
```

命中时，条件和取组各搜一次；失配时只搜一次。用 `:=` 保存搜索结果，两条路径都只搜一次：

```python
if (match := pattern.search(data)) is not None:
    group = match.group(1)
else:
    group = None
```

试试用 `(a)` 先搜 `a`，再搜 `b`。两种写法都应先得到 `'a'`，再得到 `None`。漏掉 `else`，第二轮就会沿用上一轮的 `'a'`；第一次就失配，`group` 甚至可能还没有绑定。

## 4. 常见用法

### 4.1 while 读取

设 `file` 是已打开的文件，`process` 逐块处理读出的内容。小试时可用 `io.StringIO("input")` 和 `print`（先 `import io`）。

```python
while chunk := file.read(8192):
    process(chunk)
```

这替代：

```python
while True:
    chunk = file.read(8192)
    if not chunk:
        break
    process(chunk)
```

### 4.2 正则匹配
下面两行放在接收 `pattern` 和 `data` 的函数里：

```python
if (match := pattern.search(data)) is not None:
    return match.group(1)
```

### 4.3 comprehension 复用

设 `items` 是输入序列，`normalize` 返回处理结果或 `None`。可先用 `items = [0, None, 1]` 和 `normalize = lambda item: item` 试试。

```python
filtered = [
    value
    for item in items
    if (value := normalize(item)) is not None
]
```

这类代码要注意复杂度。如果 comprehension 已经难读，普通循环更合适。

## 5. 限制位置

PEP 572 禁止一些容易混淆的位置。

例如，设 `x = 42`、`f = int`，顶层表达式语句不能直接写：

```python
y := f(x)
```

要写成：

```python
(y := f(x))
```

但普通赋值语句通常更清楚：

```python
y = f(x)
```

这些限制说明，PEP 572 没有试图替代赋值语句。

## 6. f-string 特例

f-string 中要加括号：

```python
f"{(x := 10)}"
```

因为：

```python
f"{x:=10}"
```

会被解析为格式说明，而不是赋值表达式。

这是 PEP 572 和 PEP 498 语法交界处的兼容性约束。

## 7. 作用域

赋值表达式不创建新作用域。目标名通常绑定在当前作用域中，并遵守 `global`、`nonlocal`。

读代码时要检查：

- 绑定的名字后面是否还被使用。
- 这个名字是否污染了外层作用域。
- comprehension 中的使用是否清楚。

### 展开时别漏掉最后一次赋值

```python
values = [" a ", " "]
words = [word for raw in values if (word := raw.strip())]
print(words, repr(word))
```

结果是 `['a']` 和 `''`。第二次调用虽然没留下列表元素，却给外层的 `word` 赋了值。展开时要先做 `word = raw.strip()`，再按真假决定是否追加。若把赋值放进成功分支，最后一次清空就丢了。普通 `for` 还会在外层留下 `raw`，这一点也不同。

若过滤、赋值和输出各自还有条件，我宁可把步骤拆开。想在 `for raw in (items := values)` 这个推导式的可迭代部分顺便命名，语法就不允许。

## 8. 适用边界

适合：

- 值要在条件和条件体中复用。
- 循环读取直到空值。
- comprehension 中一次计算用于过滤和输出。

不适合：

- 普通赋值能清楚表达。
- 表达式已经很长。
- 名字只用一次。
- 多步逻辑被压进一行。

## 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/assignment_expression_example.py
```

示例用赋值表达式保存正则匹配结果。

## 10. 小结

PEP 572 给 Python 增加了表达式内部绑定名字的能力。

它的价值不在炫技，而在少数真实场景中减少重复计算和结构拆散。它的风险也明显：一旦用来压缩多步逻辑，可读性会快速下降。

## 练习：空输入的旧值

先写 `word = "old"`，把 `values` 改成空列表。执行推导式后两个变量各是什么？

对照答案：`words` 是空列表，`word` 仍为 `"old"`。一次赋值也没发生。若先前没有绑定，在模块顶层读取它将得到 `NameError`。

## 参考资料

- PEP 572: https://peps.python.org/pep-0572/
- PEP 498: https://peps.python.org/pep-0498/
