# 第 18 章 PEP 328：绝对导入与显式相对导入

## 1. 本章位置

同一个 `foo`，是顶层模块还是包内邻居？PEP 328 用点号标出后者，也顺带解决了长导入的排版问题。

| 问题 | 方案 |
| --- | --- |
| 长导入难换行 | 允许括号分组 |
| 包内导入有歧义 | 默认绝对导入，显式点号相对导入 |

本章关注第二个问题，因为它直接影响包结构和重构。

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

PEP 328 允许用括号换行。这里用 Python 3 的模块名，运行需要安装 Tk 支持：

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

这里的 `foo` 从顶层名字开始解析。只有进入基于路径的查找步骤时才看 `sys.path`。内置模块 `sys` 和上一章的内存模块 `pep302_virtual` 都能用绝对导入，却不需要在目录中找到对应文件。

这让跨包依赖更清楚，也降低内部模块遮蔽外部模块的风险。

## 6. 显式相对导入

下面假设当前包有提供 `normalize` 的 `helpers` 模块，上一级包有提供 `registry` 的 `core` 模块：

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

## 10. 自己运行两个入口

```bash
.venv-3.11/bin/python pep-book/examples/relative_import_example.py
```

脚本在 `pep-book/examples` 启动两个 CPython 3.11 子进程。各自执行 `pep_328_demo/app.py`，在 `from .helpers import format_title` 前记录现场。

| 入口 | __name__ | __package__ | 搜索路径首项 |
| --- | --- | --- | --- |
| 文件 | __main__ | None | pep_328_demo 目录 |
| -m pep_328_demo.app | __main__ | pep_328_demo | examples 目录 |

文件入口报 `ImportError`，连相对导入的起点都不知道。模块入口能打印 PEP 328 的标题。两次 `__name__` 完全一样，只看它会把线索丢掉。还可以看 `__spec__.parent`，但按文件运行时 `__spec__` 本身可能就是 `None`。

## 11. 工程结论

PEP 328 的长期影响是把导入边界写进语法。

裸 `import` 面向顶层。点号面向包内关系。

当代码库进入多包、多服务或插件结构后，这条规则能减少命名冲突和重构误伤。

绝对/相对导入解决“名字从哪里开始找”。下一章的 namespace package 会继续讨论：一个 package 可以由哪些搜索位置共同组成。

## 练习：换个工作目录

从包目录内部执行 `python -m pep_328_demo.app`，项目没安装，父目录也不在搜索路径上。还能工作吗？

对照答案：找不到顶层包，失败会比相对导入更早。回到包含包的目录，或按第 41 章把项目安装到正在使用的环境。

## 参考资料

- PEP 328: https://peps.python.org/pep-0328/
- Python import system: https://docs.python.org/3/reference/import.html
