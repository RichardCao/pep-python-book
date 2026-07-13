# 第 18 节 PEP 328：绝对导入与显式相对导入

## 1. 本节位置

PEP 328 的标题是 `Imports: Multi-Line and Absolute/Relative`。

它处理两个导入语句问题：

| 问题 | 方案 |
| --- | --- |
| 长导入难换行 | 允许括号分组 |
| 包内导入有歧义 | 默认绝对导入，显式点号相对导入 |

本节关注第二个问题，因为它直接影响包结构和重构。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 328 |
| Title | Imports: Multi-Line and Absolute/Relative |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4, 2.5, 2.6 |

括号导入在 Python 2.4 加入。absolute import 通过 Python 2.5、2.6 迁移，Python 3 中成为默认心智模型。

## 3. 括号导入

PEP 328 允许：

```python
from tkinter import (
    Tk,
    Frame,
    Button,
    Entry,
)
```

这比反斜杠换行更稳定，也符合 Python 其他多行结构。

## 4. 歧义来源

Python 2.4 及更早版本中，在 package 内写：

```python
import foo
```

读者不能直接判断它指向顶层 `foo`，还是当前 package 内的 `foo`。

项目增长后，本地模块可能和标准库或第三方包同名。导入语句变成隐式搜索策略。

PEP 328 选择让裸 `import foo` 指向绝对导入。

## 5. 绝对导入

现代规则下：

```python
import foo
```

表示从 `sys.path` 可达的顶层模块或包导入 `foo`。

这让跨包依赖更清楚，也降低内部模块遮蔽外部模块的风险。

## 6. 显式相对导入

包内依赖写点：

```python
from .helpers import normalize
from ..core import registry
```

点号数量表达相对层级。

这种写法牺牲一点简洁度，换来导入边界可见。

## 7. 为什么保留相对导入

大型包内部会重构。若所有内部依赖都写完整绝对路径，移动子包时要改大量 import。

相对导入表达的是“同一个包内部的关系”。

它也能避免内部模块名和外部包名冲突。

## 8. `__name__` 和 `-m`

相对导入依赖模块的 package 上下文。

直接运行文件：

```bash
python package/module.py
```

模块名会变成 `__main__`，解释器可能不知道它属于哪个 package。

使用模块方式运行：

```bash
python -m package.module
```

这样相对导入有明确 package 上下文。

## 9. 团队规则

可采用一组简单规则：

```text
跨顶层包：absolute import。
同一 package 内部：explicit relative import。
包内模块运行：python -m package.module。
避免依赖当前工作目录碰巧可导入。
```

这些规则让重构成本更可控。

## 10. 示例

文件：

```text
pep-book/examples/relative_import_example.py
pep-book/examples/pep_328_demo/app.py
pep-book/examples/pep_328_demo/helpers.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/relative_import_example.py
```

示例用 `runpy.run_module()` 模拟 `python -m pep_328_demo.app`，展示显式相对导入。

示例会临时修改 `sys.path`，并在结束时恢复。它用于演示包内运行方式，不是推荐长期依赖全局路径修改。

## 11. 工程结论

PEP 328 的长期影响是把导入边界写进语法。

裸 `import` 面向顶层。点号面向包内关系。

当代码库进入多包、多服务或插件结构后，这条规则能减少命名冲突和重构误伤。

绝对/相对导入解决“名字从哪里开始找”。下一节的 namespace package 会继续讨论：一个 package 可以由哪些搜索位置共同组成。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
裸 import 在现代 Python 中从哪里开始找名字
点号相对导入表达的是哪一层 package 关系
包内模块什么时候应该用 python -m 运行
绝对导入和显式相对导入分别降低哪类重构风险
团队导入规则是否避免依赖当前工作目录的偶然路径
```

## 13. 参考资料

- PEP 328: https://peps.python.org/pep-0328/
- Python import system: https://docs.python.org/3/reference/import.html
