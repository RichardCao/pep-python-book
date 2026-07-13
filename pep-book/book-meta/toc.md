# 目录

## 第一部分：读 PEP 之前

这一部分先处理读法。PEP 不是普通教程，它同时包含历史、流程、规范、争议和被放弃的方案。读者先知道 PEP 怎么工作，再去看 Pythonic、代码风格、文档字符串和兼容性，后面读语法、类型和打包时会少很多误会。

- 第 1 章 读 PEP 的方法：`pep-book/final/book/chapters/01-how-to-read-a-pep.md`
- 第 2 章 PEP 1：PEP 怎么工作：`pep-book/final/book/chapters/02-pep-1-purpose-and-guidelines.md`
- 第 3 章 PEP 20：Pythonic 是怎样被说出来的：`pep-book/final/book/chapters/03-pep-20-pythonic.md`
- 第 4 章 PEP 8：代码风格为什么是协作接口：`pep-book/final/book/chapters/04-pep-8-style-guide.md`
- 第 5 章 PEP 257：文档字符串的长期习惯：`pep-book/final/book/chapters/05-pep-257-docstring.md`
- 第 6 章 PEP 387：兼容性如何约束语言演进：`pep-book/final/book/chapters/06-pep-387-backwards-compatibility.md`

## 第二部分：控制流与语言表达

这一部分从生成器开始。Python 很多语言特性都在解决一个朴素问题：代码如何表达运行过程。生成器、上下文管理器、装饰器、字符串插值、赋值表达式、位置参数、模式匹配和异常组，看起来分散，背后都在调整“意图”和“控制流”的距离。

- 第 7 章 PEP 255：生成器让状态留在函数里：`pep-book/final/book/chapters/07-pep-255-simple-generators.md`
- 第 8 章 PEP 342：生成器开始接收值和异常：`pep-book/final/book/chapters/08-pep-342-enhanced-generators.md`
- 第 9 章 PEP 343：with 语句和清理协议：`pep-book/final/book/chapters/09-pep-343-with-statement.md`
- 第 10 章 PEP 380：yield from 怎样拆生成器：`pep-book/final/book/chapters/10-pep-380-yield-from.md`
- 第 11 章 PEP 318：装饰器把包装放回声明处：`pep-book/final/book/chapters/11-pep-318-decorators.md`
- 第 12 章 PEP 498：f-string 为什么会赢：`pep-book/final/book/chapters/12-pep-498-f-strings.md`
- 第 13 章 PEP 572：海象表达式的争议和边界：`pep-book/final/book/chapters/13-pep-572-assignment-expressions.md`
- 第 14 章 PEP 570：位置专用参数怎样保护 API：`pep-book/final/book/chapters/14-pep-570-positional-only.md`
- 第 15 章 PEP 634/635/636：结构化模式匹配：`pep-book/final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md`
- 第 16 章 PEP 654：异常组和并发失败：`pep-book/final/book/chapters/16-pep-654-exception-groups.md`

## 第三部分：模块、导入与运行时

这一部分转向 Python 程序运行起来之后的样子。模块如何被找到、被创建、被执行；字符串如何在内部表示；async 代码如何保存上下文；GIL 的变化会怎样影响并发直觉。这些主题不总是出现在业务代码里，却会决定工具、框架和库的边界。

- 第 17 章 PEP 302：import hook 的旧入口：`pep-book/final/book/chapters/17-pep-302-import-hooks.md`
- 第 18 章 PEP 328：绝对导入与相对导入：`pep-book/final/book/chapters/18-pep-328-absolute-relative-imports.md`
- 第 19 章 PEP 420：namespace package 怎样拆开包：`pep-book/final/book/chapters/19-pep-420-namespace-packages.md`
- 第 20 章 PEP 451：ModuleSpec 让导入过程有了对象：`pep-book/final/book/chapters/20-pep-451-modulespec.md`
- 第 21 章 PEP 393：灵活字符串表示：`pep-book/final/book/chapters/21-pep-393-flexible-string-representation.md`
- 第 22 章 PEP 492：async 和 await 成为语法：`pep-book/final/book/chapters/22-pep-492-async-await.md`
- 第 23 章 PEP 525/530：异步生成器与异步推导式：`pep-book/final/book/chapters/23-pep-525-530-async-generators-comprehensions.md`
- 第 24 章 PEP 567：contextvars 和 async 上下文：`pep-book/final/book/chapters/24-pep-567-contextvars.md`
- 第 25 章 PEP 703：可选 GIL 与 free-threaded Python：`pep-book/final/book/chapters/25-pep-703-optional-gil.md`

## 第四部分：类型系统的扩张

Python 的类型系统不是一次设计完成的。它从类型提示开始，逐步加入变量注解、Protocol、内建泛型、TypedDict、Union 语法、ParamSpec、可变长泛型、Self 和新的类型参数语法。读这一部分时，要同时看语言、类型检查器和规范迁移。

- 第 26 章 PEP 484：类型提示：`pep-book/final/book/chapters/26-pep-484-type-hints.md`
- 第 27 章 PEP 526：变量注解：`pep-book/final/book/chapters/27-pep-526-variable-annotations.md`
- 第 28 章 PEP 544：Protocol 和结构化子类型：`pep-book/final/book/chapters/28-pep-544-protocols.md`
- 第 29 章 PEP 585：内建集合也能写泛型：`pep-book/final/book/chapters/29-pep-585-builtin-generics.md`
- 第 30 章 PEP 589：TypedDict：`pep-book/final/book/chapters/30-pep-589-typeddict.md`
- 第 31 章 PEP 604：Union 类型的 `|` 写法：`pep-book/final/book/chapters/31-pep-604-union-types.md`
- 第 32 章 PEP 612：ParamSpec 和装饰器类型：`pep-book/final/book/chapters/32-pep-612-paramspec.md`
- 第 33 章 PEP 646：可变长泛型：`pep-book/final/book/chapters/33-pep-646-variadic-generics.md`
- 第 34 章 PEP 673：Self 类型：`pep-book/final/book/chapters/34-pep-673-self-type.md`
- 第 35 章 PEP 695：类型参数语法：`pep-book/final/book/chapters/35-pep-695-type-parameter-syntax.md`

## 第五部分：打包、构建与项目元数据

打包主题容易让人烦躁，因为它不像语法那样马上可见。可是一个 Python 项目怎样声明环境、怎样构建 wheel、怎样写依赖、怎样暴露元数据、怎样做 editable install，都会影响库作者和使用者的日常体验。这一部分把这些规则放到同一张图里看。

- 第 36 章 PEP 405：venv 和项目环境：`pep-book/final/book/chapters/36-pep-405-venv.md`
- 第 37 章 PEP 427：wheel 格式：`pep-book/final/book/chapters/37-pep-427-wheel.md`
- 第 38 章 PEP 440/508：版本号与依赖说明：`pep-book/final/book/chapters/38-pep-440-508-version-dependency-specifiers.md`
- 第 39 章 PEP 517/518：构建后端和 pyproject.toml：`pep-book/final/book/chapters/39-pep-517-518-build-backend-pyproject.md`
- 第 40 章 PEP 621：项目元数据：`pep-book/final/book/chapters/40-pep-621-project-metadata.md`
- 第 41 章 PEP 660：editable install 的现代接口：`pep-book/final/book/chapters/41-pep-660-editable-install.md`
- 第 42 章 PEP 668：externally managed environment：`pep-book/final/book/chapters/42-pep-668-externally-managed-environment.md`
- 第 43 章 PEP 723：脚本内联元数据：`pep-book/final/book/chapters/43-pep-723-inline-script-metadata.md`
- 第 44 章 PEP 735/751：依赖组与 lock file：`pep-book/final/book/chapters/44-pep-735-751-dependency-groups-lock-file.md`

## 第六部分：发布节奏、治理与生态边界

语言特性不会自己进入 Python。谁能做决定，版本怎样发布，兼容期如何安排，规范从 PEP 迁到哪里，这些机制会影响每个库、工具和项目。读完这一部分，再回头看前面的语法和打包章节，会更容易理解那些看似保守的决定。

- 第 45 章 PEP 13：Python 治理机制：`pep-book/final/book/chapters/45-pep-13-python-governance.md`
- 第 46 章 PEP 602：年度发布周期：`pep-book/final/book/chapters/46-pep-602-annual-release-cycle.md`

## 第七部分：失败的 PEP 也值得读

Accepted PEP 告诉我们 Python 选择了什么。Rejected、Withdrawn、Superseded PEP 会留下另一种材料：哪些想法被否掉，哪些方案后来换了形式，哪些问题在当时找不到合适的代价结构。本部分不追求补全失败列表，只练一种读法。

- 第 47 章 Rejected PEP 怎么读：`pep-book/final/book/chapters/47-rejected-peps-how-to-read.md`
- 第 48 章 Superseded PEP 怎么读：`pep-book/final/book/chapters/48-superseded-peps-how-to-read.md`
- 第 49 章 Withdrawn PEP 怎么读：`pep-book/final/book/chapters/49-withdrawn-peps-how-to-read.md`
- 第 50 章 第一批失败语法方案复盘：`pep-book/final/book/chapters/50-first-rejected-syntax-peps-review.md`
