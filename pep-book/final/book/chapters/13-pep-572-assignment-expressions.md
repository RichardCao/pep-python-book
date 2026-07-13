# 第 13 节 PEP 572：赋值表达式

## 1. 本节位置

PEP 572 的标题是 `Assignment Expressions`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `NAME := expr`，也就是常说的海象运算符。本节关注它为什么进入 Python，以及它为什么被限制在许多语法位置之外。

上一节把表达式放进字符串现场；这一节更进一步，把名字绑定放进表达式。能力更强，争议也更大。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 572 |
| Title | Assignment Expressions |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

基本语法：

```python
NAME := expr
```

它返回 `expr` 的值，同时将该值绑定到 `NAME`。

## 3. 动机：真实代码里的复用

PEP 572 强调真实代码。

支持者观察到，开发者有时为了少写一行或少一层缩进，会重复计算表达式。

示例：

```python
group = pattern.search(data).group(1) if pattern.search(data) else None
```

表达式重复调用。

赋值表达式允许：

```python
if (match := pattern.search(data)) is not None:
    group = match.group(1)
```

它适合“计算一次，并在相邻表达式里复用”的场景。

## 4. 常见用法

### 4.1 while 读取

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

```python
if (match := pattern.search(data)) is not None:
    return match.group(1)
```

### 4.3 comprehension 复用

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

例如，顶层表达式语句不能直接写：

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

## 练习

1. 把一个 `while True` 读取循环改成赋值表达式。
2. 找一个赋值表达式例子，改回普通语句，比较哪一个更清楚。
3. 在 f-string 中尝试 `x:=10` 和 `(x:=10)`，观察差异。

## 参考资料

- PEP 572: https://peps.python.org/pep-0572/
- PEP 498: https://peps.python.org/pep-0498/

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
赋值表达式是否真的避免了相邻表达式里的重复计算
普通赋值语句是否比 := 更清楚
绑定的名字是否会污染后续作用域或 comprehension 读法
f-string 中是否需要用括号区分赋值表达式和格式说明
代码是否只是为了省一行而把多步逻辑压进表达式
```
