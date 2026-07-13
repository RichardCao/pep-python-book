# 第 4 节 PEP 8：风格规范和局部一致性

## 1. 本节位置

PEP 8 是 Python 最常被引用的 PEP 之一。它的标题是 `Style Guide for Python Code`，状态为 Active，类型为 Process。

它最初面向 Python 标准库代码。今天，很多第三方项目也把它当作默认风格基线。

本节不逐条复述 PEP 8。重点放在风格规范背后的工程目标：降低阅读成本、降低 review 成本、给公共接口留清楚的名字边界。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 8 |
| Title | Style Guide for Python Code |
| Status | Active |
| Type | Process |
| Created | 05-Jul-2001 |

PEP 8 和 PEP 257 都来自更早的 Python 风格文档传统。PEP 8 也会随语言和社区习惯变化。

这点很重要：它不是冻结在 2001 年的格式清单。

## 3. 一致性的优先级

PEP 8 的开头强调一致性，但它不是机械一致性。

可以用下面的优先级理解：

```text
当前函数 / 模块一致性
  > 当前项目一致性
  > PEP 8 默认风格
```

这解释了为什么旧模块里不该随手混入一小块“新风格”。局部代码如果出现两套命名或布局，读者会多做一次判断。

风格整理最好单独做，不要混进功能改动。

## 4. 例外规则

PEP 8 明确允许在一些情况下偏离指南：

- 指南会降低可读性。
- 周围代码已经有不同风格。
- 代码早于该规则，且没有其他修改理由。
- 需要兼容旧 Python 版本。
- 遵守风格会破坏向后兼容。

这几条让 PEP 8 更像维护策略，而不是格式法律。

## 5. 导入布局

PEP 8 建议导入通常分行，并按三组排列：

1. 标准库。
2. 第三方库。
3. 本地应用或库。

示例：

```python
import json
from pathlib import Path

from rich.console import Console

from pep_book.index import load_peps
```

这是依赖层级的示意代码，不是本项目可直接运行的示例。它要表达的是：标准库、第三方库、本地模块分组后，review 时新增依赖会出现在不同位置。

`from module import *` 应避免。它会让当前命名空间变得不透明，工具也难判断名字来源。PEP 8 承认一个例外：某些模块会用它重新发布公共 API。

## 6. 行宽和 review 工具

PEP 8 建议代码行宽 79，注释和 docstring 72。很多项目会采用 88、99 或 100。

数字本身不是核心。

问题在于代码如何被读。并排 diff、网页 review、终端编辑器、文档渲染都会受行宽影响。

如果项目使用 Black，88 字符就是工具契约的一部分。PEP 8 允许团队在达成一致时提高行宽限制。

风格决策应和工具链一起看。

## 7. 命名作为 API 信号

PEP 8 的命名约定不是大小写偏好。它们传递对象角色。

| 形式 | 常见含义 |
| --- | --- |
| `lower_case_with_underscores` | 函数、变量、方法 |
| `CapWords` | 类 |
| `UPPER_CASE` | 常量 |
| `_single_leading_underscore` | 内部使用提示 |
| `single_trailing_underscore_` | 避免关键字冲突 |
| `__double_leading_underscore` | 类属性 name mangling |
| `__dunder__` | Python 定义的特殊名字 |

公共 API 的名字尤其要小心。PEP 8 提醒，用户可见名字应反映用法，而不是实现细节。

名字一旦暴露出去，就会被用户代码依赖。PEP 8 和 PEP 387 在这里接上了。

## 8. 注释和 docstring

PEP 8 对 inline comment 很克制。

坏注释重复代码：

```python
x = x + 1  # Increment x
```

有用注释解释约束：

```python
x = x + 1  # Compensate for border
```

docstring 部分则指向 PEP 257。公共模块、函数、类、方法应写 docstring；非公共方法不一定需要 docstring，但可以用 comment 说明行为。

注释和 docstring 的分工：

| 文本 | 位置 | 用途 |
| --- | --- | --- |
| 注释 | 源码局部 | 解释局部约束、历史原因、非显然选择 |
| docstring | 对象第一条语句 | 暴露给 `__doc__`、`help()`、文档工具 |

## 9. 工具时代的 PEP 8

现代项目通常不会手工执行全部风格规则。

常见工具：

- Black：格式化。
- Ruff：lint、import 排序、部分风格规则。
- isort：import 排序。
- pyright / mypy：类型检查。

工具能处理机械问题，不能替代判断。

工具不知道某个名字是否泄露实现，也不知道注释是否只是翻译代码。PEP 8 在工具时代仍有意义，因为它解释这些规则的读者模型。

## 10. 示例文件

本项目有一个小示例：

```bash
.venv-3.11/bin/python pep-book/examples/pep8_import_layout_example.py
```

它展示导入分组、函数命名和简单输出。示例不复杂，目的只是给风格规则一个可运行落点。

这个示例会访问官方 PEP API，并默认写入 `pep-book/data/pep-count.txt`。如果只想试运行而不写项目数据，可以给脚本传入临时输出路径。

## 11. 小结

PEP 8 不是格式洁癖。

它给 Python 社区提供一套默认读法：导入如何暴露依赖，命名如何标注 API，注释如何补充约束，局部一致性如何优先于机械规则。

读 PEP 8 时，重点不要停在“该不该 79 字符”。更该问：这个规则降低了谁的成本？

## 练习

1. 找一个旧模块，判断它是否适合单独做风格迁移。
2. 选一个 public 函数名，判断它反映的是用法还是实现。
3. 把一个重复代码动作的 inline comment 改成解释约束的注释。

## 参考资料

- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
何时应优先遵守 PEP 8，何时应优先保持局部一致性
导入分组、行宽和命名规则分别在降低哪类阅读成本
公共 API 名字是否暴露了用法，而不是泄露实现
注释是否提供了代码本身没有表达的约束
格式化和 lint 工具能解决什么，不能替我们判断什么
```
