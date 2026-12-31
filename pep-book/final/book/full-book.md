# 读懂 Python：从 PEP 看语言设计

作者：加菲假肥 / create0818@163.com

项目主页：https://github.com/RichardCao/pep-python-book

版本：v0.2.0

生成日期：2026-12-31

本书面向已经写过 Python、也愿意顺着语言设计往里多看几步的读者。它从 PEP 出发，读语言特性的来路、取舍、版本边界和工程后果。

# 前言

把一串 `if` 换成 `match`，所有测试都过了。第二天，一条少了坐标的点击事件来到服务端。昨天它会报错，今天它悄悄变成了“未知事件”。你愿意合并这次重构吗？

我喜欢从这样的疑问读 PEP。翻手册可以查到映射模式怎样匹配，读设计讨论才知道，为什么开发者希望把数据的形状写到分支入口。至于这家公司该不该丢掉一条坏数据，语言设计者不会替它决定。

这本书写给已经用过函数、类和包的 Python 开发者。五十章有两种读法。顺着读，从一份资源借还协议走到一封接受提案的邮件；带着问题来，就沿后面的索引跳读。每章末尾有一道练习。先遮住对照答案，写下自己的预测，再改动一个条件。预测错了，看看遗漏的是版本、输入，还是某段代码根本没执行。

## 怎样运行

第 1、2、45 至 50 章可以先只读材料。其余各章的通用示例以 CPython 3.11 为起点，在仓库根目录按 README 建立 `.venv-3.11`。文中的短片段有时沿用前文定义；独立入口列在章内。明确标作旧提案、语义展开或故意失败的例子，请勿拼在同一文件运行。

- 语法分界：第 12、35 章另用 3.12。第 25 章需要自由线程构建才能比较开关。第 27 章另查 3.14 的注解求值时机。
- 静态检查：第 26 至 35 章使用 mypy 2.5.0。目标默认 3.11，第 35 章为 3.12。下方脚本逐项检查正常与错误用例，看到预期诊断是实验的一部分。
- 打包：第 36 至 44 章共用一项可选实验。按 README 的“专项实验”准备 Linux 环境、固定版本的 pip、uv 和本地 wheel 目录。首次准备需联网，实验在临时目录运行，退出后删除临时项目。想留记录，请重定向标准输出。

```bash
.venv-3.11/bin/python pep-book/tools/type_lab.py
.venv-3.11/bin/python pep-book/tools/packaging_lab.py wheelhouse
```

## 按现象回查

| 观察到的现象 | 章号与切入点 |
| --- | --- |
| 文件没关，清理却打印过 | 7–10、23：找最后一次暂停和实际关闭者 |
| 一行代码在另一台机器解析失败 | 12、35、46：核最低版本和导入路径 |
| 事件没报错，数据却丢了 | 15、26、30：比较缺键、类型提示和入口 |
| 第二次导入看不到日志 | 17–20：查缓存、包路径和失败现场 |
| 请求号正确，列表却串了 | 16、22–25：区分调度、绑定和共享对象 |
| 函数名对，参数顺序错 | 11、28、32：查运行时成员和静态签名 |
| 构建找不到已安装的包 | 36–44：先辨认前端、后端和实际环境 |
| 文章声称某设计被否决 | 1、2、45、47–50：找署名、日期和原话 |

## PEP 索引与练习入口

以下按提案编号查主案例，箭头后为章号。电子版目录可按章跳转。每章的练习紧挨对照答案，后面就是回查原文的入口。

```text
1 → 2　·　8 → 4　·　13 → 45　·　20 → 3　·　204 → 47
209 → 49　·　211 → 50　·　215 → 48　·　224 → 50　·　255 → 7
257 → 5　·　292 → 48　·　302 → 17　·　310 → 9　·　318 → 11
328 → 18　·　340 → 1　·　342 → 8　·　343 → 1、9　·　380 → 10
387 → 6　·　393 → 21　·　405 → 36　·　420 → 19　·　427 → 37
440 → 38　·　451 → 20　·　465 → 50　·　484 → 26　·　492 → 22
498 → 12　·　508 → 38　·　517 → 39　·　518 → 39　·　525 → 23
526 → 27　·　530 → 23　·　544 → 28　·　567 → 24　·　570 → 14
572 → 13　·　585 → 29　·　589 → 30　·　602 → 46　·　604 → 31
612 → 32　·　621 → 40　·　623 → 21　·　634 → 15　·　635 → 15
636 → 15　·　646 → 33　·　649 → 27　·　654 → 16　·　660 → 41
668 → 42　·　673 → 34　·　695 → 35　·　701 → 12　·　703 → 25
723 → 43　·　735 → 44　·　751 → 44、45　·　779 → 25
```

<a id="contents"></a>

# 目录

### 第一部分：读 PEP 之前

- [第 1 章 读 PEP 的方法](#chapter-1) · [练习](#exercise-1)

- [第 2 章 PEP 1：PEP 怎么工作](#chapter-2) · [练习](#exercise-2)

- [第 3 章 PEP 20：Pythonic 是怎样被说出来的](#chapter-3) · [练习](#exercise-3)

- [第 4 章 PEP 8：代码风格为什么是协作接口](#chapter-4) · [练习](#exercise-4)

- [第 5 章 PEP 257：文档字符串的长期习惯](#chapter-5) · [练习](#exercise-5)

- [第 6 章 PEP 387：兼容性如何约束语言演进](#chapter-6) · [练习](#exercise-6)

### 第二部分：控制流与语言表达

- [第 7 章 PEP 255：生成器让状态留在函数里](#chapter-7) · [练习](#exercise-7)

- [第 8 章 PEP 342：生成器开始接收值和异常](#chapter-8) · [练习](#exercise-8)

- [第 9 章 PEP 343：with 语句和清理协议](#chapter-9) · [练习](#exercise-9)

- [第 10 章 PEP 380：yield from 怎样拆生成器](#chapter-10) · [练习](#exercise-10)

- [第 11 章 PEP 318：装饰器把包装放回声明处](#chapter-11) · [练习](#exercise-11)

- [第 12 章 PEP 498：f-string 何时求值](#chapter-12) · [练习](#exercise-12)

- [第 13 章 PEP 572：海象表达式的争议和边界](#chapter-13) · [练习](#exercise-13)

- [第 14 章 PEP 570：位置专用参数怎样保护 API](#chapter-14) · [练习](#exercise-14)

- [第 15 章 PEP 634/635/636：结构化模式匹配](#chapter-15) · [练习](#exercise-15)

- [第 16 章 PEP 654：异常组和并发失败](#chapter-16) · [练习](#exercise-16)

### 第三部分：模块、导入与运行时

- [第 17 章 PEP 302：import hook 的旧入口](#chapter-17) · [练习](#exercise-17)

- [第 18 章 PEP 328：绝对导入与相对导入](#chapter-18) · [练习](#exercise-18)

- [第 19 章 PEP 420：namespace package 怎样拆开包](#chapter-19) · [练习](#exercise-19)

- [第 20 章 PEP 451：ModuleSpec 让导入过程有了对象](#chapter-20) · [练习](#exercise-20)

- [第 21 章 PEP 393：灵活字符串表示](#chapter-21) · [练习](#exercise-21)

- [第 22 章 PEP 492：async 和 await 成为语法](#chapter-22) · [练习](#exercise-22)

- [第 23 章 PEP 525/530：异步生成器与异步推导式](#chapter-23) · [练习](#exercise-23)

- [第 24 章 PEP 567：contextvars 和 async 上下文](#chapter-24) · [练习](#exercise-24)

- [第 25 章 PEP 703：可选 GIL 与 free-threaded Python](#chapter-25) · [练习](#exercise-25)

### 第四部分：类型系统的扩张

- [第 26 章 PEP 484：类型提示](#chapter-26) · [练习](#exercise-26)

- [第 27 章 PEP 526：变量注解](#chapter-27) · [练习](#exercise-27)

- [第 28 章 PEP 544：Protocol 和结构化子类型](#chapter-28) · [练习](#exercise-28)

- [第 29 章 PEP 585：内建集合也能写泛型](#chapter-29) · [练习](#exercise-29)

- [第 30 章 PEP 589：TypedDict](#chapter-30) · [练习](#exercise-30)

- [第 31 章 PEP 604：Union 类型的 `|` 写法](#chapter-31) · [练习](#exercise-31)

- [第 32 章 PEP 612：ParamSpec 和装饰器类型](#chapter-32) · [练习](#exercise-32)

- [第 33 章 PEP 646：可变长泛型](#chapter-33) · [练习](#exercise-33)

- [第 34 章 PEP 673：Self 类型](#chapter-34) · [练习](#exercise-34)

- [第 35 章 PEP 695：类型参数语法](#chapter-35) · [练习](#exercise-35)

### 第五部分：打包、构建与项目元数据

- [第 36 章 PEP 405：venv 和项目环境](#chapter-36) · [练习](#exercise-36)

- [第 37 章 PEP 427：wheel 格式](#chapter-37) · [练习](#exercise-37)

- [第 38 章 PEP 440/508：版本号与依赖说明](#chapter-38) · [练习](#exercise-38)

- [第 39 章 PEP 517/518：构建后端和 pyproject.toml](#chapter-39) · [练习](#exercise-39)

- [第 40 章 PEP 621：项目元数据](#chapter-40) · [练习](#exercise-40)

- [第 41 章 PEP 660：editable install 的现代接口](#chapter-41) · [练习](#exercise-41)

- [第 42 章 PEP 668：externally managed environment](#chapter-42) · [练习](#exercise-42)

- [第 43 章 PEP 723：脚本内联元数据](#chapter-43) · [练习](#exercise-43)

- [第 44 章 PEP 735/751：依赖组与 lock file](#chapter-44) · [练习](#exercise-44)

### 第六部分：发布节奏、治理与生态边界

- [第 45 章 PEP 13：Python 治理机制](#chapter-45) · [练习](#exercise-45)

- [第 46 章 PEP 602：年度发布周期](#chapter-46) · [练习](#exercise-46)

### 第七部分：失败的 PEP 也值得读

- [第 47 章 Rejected PEP 怎么读](#chapter-47) · [练习](#exercise-47)

- [第 48 章 Superseded PEP 怎么读](#chapter-48) · [练习](#exercise-48)

- [第 49 章 Withdrawn PEP 怎么读](#chapter-49) · [练习](#exercise-49)

- [第 50 章 两次 @ 提案，四份设计评审](#chapter-50) · [练习](#exercise-50)

# 第一部分：读 PEP 之前

从一份代码评审开始。有人想把资源清理改成 with，顺手改掉一个参数名。先到 PEP 343 查语义，再沿 PEP 1 找到谁能作决定。到第 6 章，试着分别回答：哪几行只是风格，哪几行需要给旧用户留迁移期？假设一个函数有时自己打开文件，有时接手调用者传来的文件。两条路径都能读出相同内容，结束后却未必都该关掉文件。把你愿意向调用者作出的承诺写进文档，再回来看这次改动。

<a id="chapter-1"></a>

## 第 1 章 读 PEP 的方法

### 1. 借来的是谁的文件？

PEP 是 Python Enhancement Proposal（Python 增强提案）的缩写。读它，可以从一行让你拿不准的代码开始。

同事写下 `with opened(path) as handle:`。你想知道，退出时 Python 会去找 `handle.__exit__` 吗？先别查文件对象有哪些方法。把 `opened(path)` 圈起来，再单独圈出 `handle`。两处有必要指向同一个对象吗？

到 PEP 343 的 Motivation and Summary 搜 `auto_retry`。PEP 340 的块可能重试，写在里面的扣款也可能执行两次。让读者从块的外观判断它会不会循环，这是设计者放弃那条路的一个理由。再向下找 PEP 310：如果直接把表达式的结果交给变量，负责收尾的包装器就挡在文件前面。PEP 343 让包装器留下，把进入方法的返回值交出去。

现在翻语言参考 The with statement，按步骤找两个动作：保存管理器的退出方法，把 `__enter__()` 的结果赋给目标。今天的规则回答了开头的问题。至于为什么值得让两个对象分开，刚才那段设计史更有用。第 9 章再用一次失败的赋值检验这两步。

### 2. PEP 和官方文档的分工

PEP、官方文档、生态规范不是同一类材料。

| 材料 | 适合解决的问题 | 例子 |
| --- | --- | --- |
| PEP | 为什么这样设计，讨论过哪些替代方案 | PEP 343 解释 `with` 的设计 |
| Python Language Reference | 今天语言行为如何定义 | 表达式、语句、数据模型 |
| Library Reference | 标准库 API 今天怎么用 | `contextlib`、`asyncio`、`typing` |
| PyPA Specifications | 打包工具之间如何互操作 | wheel、metadata、dependency specifier |

Standards Track PEP 到达 Final 后，常常变成历史记录。今天的精确行为要回到对应官方文档确认。typing、packaging 这类主题尤其如此，当前规则可能已经迁到 Typing specification、PyPA Specifications 或 Python 文档里。

这个分工很容易被忽略。把 PEP 当最新手册，会误读；只读最新手册，又会丢掉设计原因。

### 3. 先读元数据

PEP 页面顶部的信息要先看。

| 字段 | 读法 |
| --- | --- |
| Status | 判断它是草案、现行流程、历史记录，还是失败方案 |
| Type | 判断它是规范、信息文档，还是流程文档 |
| Python-Version | 判断它和哪个 Python 版本相关 |
| Created | 放回时间线里看 |
| Requires | 找前置 PEP |
| Superseded-By | 追后继方案 |
| Resolution | 看决议或讨论入口 |

状态尤其重要。

Draft 不能当落地规则。Accepted 表示设计已被接受，但还要确认实现和目标版本。Provisional 表示已经被接纳进实现，但还在收集真实使用反馈，未来仍可能调整。Deferred 表示暂时搁置，要看搁置原因和后续是否恢复。Final 多半已经落地，但要查官方文档确认今天行为。Active 常见于仍生效的流程文档或信息文档。Rejected、Withdrawn、Superseded 都有阅读价值，只是读法不同。

### 4. 三种 PEP

PEP 1 将 PEP 分为三类。

| 类型 | 主要内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | 规格、兼容性、参考实现 |
| Informational | 背景、经验、指导 | 判断框架、适用范围 |
| Process | 流程、治理、决策规则 | 角色、权限、状态变化 |

读 Standards Track PEP 时，要盯住 Specification 和 Backwards Compatibility。

读 Informational PEP 时，重点是它如何影响判断。例如 PEP 20 不规定语法，却塑造了 Python 社区对可读性和明确性的偏好。

读 Process PEP 时，要看流程怎么限制设计。PEP 1、PEP 387、PEP 13 这类文档，决定了哪些变化能进入讨论、如何处理兼容性、谁有裁决权。

### 5. 一篇 PEP 的阅读顺序

一篇 PEP 不必顺序读完。推荐顺序如下。

#### 5.1 Abstract

先确定它处理什么问题。

读完 Abstract 后，用一句话写下问题。如果写不出，先查相关 PEP 或官方文档，不要急着钻进规则段落。

#### 5.2 Motivation

看旧方案哪里不够。

Motivation 是设计成立的入口。一个特性进入 Python，不能只靠“写起来方便”。它要说明痛点是否足够常见，旧写法是否真的造成成本，新设计是否值得语言层面付出复杂度。

#### 5.3 Specification

读落地规则。

这里要慢。语法、语义、异常、边界、版本差异，通常在这部分出现。示例代码只覆盖常见路径，Specification 才负责给工具、解释器和库作者提供精确规则。

#### 5.4 Rationale

看设计取舍。

这部分常能看到妥协：可读性和简洁性之间的冲突，旧代码和新语法之间的冲突，用户便利和实现复杂度之间的冲突。

#### 5.5 Backwards Compatibility

看旧代码怎么活。

Python 的演进被大量生产代码牵制。读这一部分能理解为什么有些设计看着绕，为什么某些清理一直推不动。

#### 5.6 Rejected Ideas

找没有采用的方案。标题因文而异，比如 PEP 343 用 Rejected Options。第 24 章还会遇到列在这一栏却只写了延期的建议。

这里很适合技术好奇心强的读者。失败方案会暴露边界：解析器不接受什么，用户心智不接受什么，生态迁移不接受什么。

### 6. 阅读卡片

建议给每篇 PEP 留一张短卡。

```text
PEP:
Status:
Type:
Python-Version:

问题：
旧方案卡点：
落地规则：
被拒方案：
工程影响：
相关 PEP：
```

这张卡片不替代原文，只做索引。后续写文章或查资料时，可以从卡片回到官方 PEP。

我的卡片：

| PEP 343 · Final · Standards Track · 2.5 | 回查点 |
| --- | --- |
| 旧案 | Motivation and Summary：PEP 310 直接绑定管理器，340 的块可能循环 |
| 选择 | 管理器保存清理责任，进入方法交出资源；主体不隐含循环 |
| 反例 | 资源没有退出方法，也可以由包装器负责归还 |
| 现行规则 | 语言参考 The with statement；异常处理见第 9 章 |

### 7. 索引只负责带路

要批量找同一主题时再打开 PEP JSON 索引，按编号取记录，核对状态和决议链接。条目数会变；把查询日和原文位置记在卡上，比记住总数有用。

### 8. 初始阅读路线

本书从以下几篇开始：

| PEP | 作用 |
| --- | --- |
| PEP 1 | 理解 PEP 机制 |
| PEP 20 | 理解 Python 的设计偏好 |
| PEP 8 | 理解风格规范和协作成本 |
| PEP 257 | 理解 docstring 规范 |
| PEP 387 | 理解兼容性政策 |

这组材料先建立读法，再进入具体语言特性。

如果先读复杂语法 PEP，很容易只盯示例。先读流程和审美文档，后面会更容易看见设计约束。

### 9. 小结

PEP 是 Python 的设计记录。读它时，要先看状态和类型，再看动机、规格、理由、兼容性和被拒方案。

本书后续不会把每篇 PEP 翻译一遍，而是围绕问题、取舍和工程后果来读。读者最好保留一点怀疑：每个进入 Python 的设计都解决了问题，也留下了代价。

<a id="exercise-1"></a>

### 练习：追查一次看不见的循环

有人说“`with` 遇到异常可以自动重跑整个主体”。查 PEP 343 的 Motivation and Summary 和 Rejected Options，再查语言参考。哪份材料能支持这句话？

对照答案：两处都不能证明今天有这种语义。重试例属于 PEP 340；现行协议允许退出方法抑制异常，执行会越过这个块。要再次执行，调用方可以显式写循环。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json
- PEP 343: https://peps.python.org/pep-0343/
- The with statement: https://docs.python.org/3.11/reference/compound_stmts.html#the-with-statement

[返回目录](#contents)

<a id="chapter-2"></a>

## 第 2 章 PEP 1：PEP 怎么工作

### 1. 本章位置

PEP 1 的标题是 `PEP Purpose and Guidelines`。它是一篇 Active 状态的 Process PEP。

这篇文档不引入语法，也不定义标准库 API。它定义 PEP 机制：什么变化值得写成 PEP，PEP 有哪些类型，一篇 PEP 应该包含哪些部分，谁负责推动和决策，状态如何流转。

读 PEP 1，等于先读 Python 社区的设计协议。

### 2. PEP 要解决的流程问题

语言会不断收到改动请求。

有些只是 bug fix。有些是局部 API 调整。有些会改变语言语法、标准库行为、打包规范或治理方式。

如果所有变化都用同一套轻量流程，重大设计会缺少历史记录。如果每个小修小补都要求正式提案，社区会被流程拖住。

PEP 1 在中间划线：影响面大的设计进入 PEP；普通改动留在 issue、pull request 和日常讨论里。

这条线让 PEP 保持重量。它不是愿望清单，也不是所有变更的排队窗口。

### 3. 一个 PEP 只处理一个主要想法

PEP 1 要求一篇 PEP 尽量聚焦于一个关键提案或一个新想法。

范围控制是技术设计里很硬的一件事。

一个提案如果同时改语法、改标准库、改打包、改迁移策略，讨论会很快散开。赞成者和反对者可能说的根本不是同一部分。

聚焦之后，社区才能判断：

- 问题是否存在。
- 现有做法卡在哪里。
- 新规则是否能写清。
- 兼容性代价有多大。
- 是否有更小的替代方案。

这套判断对团队内部设计也有用。范围不清的方案，通常先要切开讨论对象，继续开会帮不了太多。

### 4. 三种 PEP

PEP 1 定义三种 PEP。

| 类型 | 内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | Specification、兼容性、参考实现 |
| Informational | 背景、指导、经验 | 判断框架、适用边界 |
| Process | 流程、治理、决策规则 | 角色、状态、权限 |

PEP 1 属于 Process PEP。它讨论 Python 社区改变 Python 的方式，不讨论解释器运行机制。

这一点会影响后续阅读。比如 PEP 8 是 Active 状态的 Process PEP，它更像协作规范；PEP 20 是 Informational PEP，它更像设计偏好；PEP 343 是 Standards Track PEP，它会落到具体语法。

### 5. PEP 的角色

PEP 流程里有几类角色。

#### 5.1 Author / Champion

Author 是作者，champion 是推动者。很多时候这两个角色重合。

推动者不只是写下想法。他要组织讨论，吸收反馈，记录异议，修改文本，把分散争论压成一份可审查的设计文档。

这个角色承担的是维护讨论对象的责任。

#### 5.2 Sponsor

非核心开发者也能提出 PEP，但通常需要 sponsor 帮助进入流程。

Sponsor 不是“保送人”。他提供流程指导，帮助作者理解要求、选择讨论场所、准备文档。

这个设计让外部贡献者有入口，也让流程不会因为缺少上下文而失控。

#### 5.3 PEP Editors

PEP editors 负责编辑流程：编号、格式、仓库维护、状态更新。

他们会检查文档是否结构完整、标题是否合适、内容是否达到 PEP 的基本门槛。

他们不负责判断这个设计该不该被 Python 接受。

这条边界很重要。文档合格和方案正确，是两件事。

#### 5.4 Steering Council / PEP-Delegate

Steering Council 是 Python 当前治理结构中的最高决策权威。

某些 PEP 会交给 PEP-Delegate 决策。这样能让特定领域专家处理具体提案，同时保留治理责任。

### 6. 从想法到归档

顺着 PEP 735 的页首往下读，能看见草案走向接受的一条路。另一些提案在草案阶段就停了。下面只画几个常见分支：

```text
Draft → 讨论与审查 → Accepted → Final（如 PEP 735）
                   → Rejected
Draft → Withdrawn（如 PEP 209）
Draft → Deferred（暂停，日后可能恢复）
```

撤回不必先投票否决。PEP 209 的状态是 `Withdrawn`，单凭这个词说不出作者为什么撤回。`Superseded` 另记一件事：原提案后来有了替代者。读到它要追后继文档。

对读者来说，背流程没什么价值。更该看的是每篇 PEP 停在了哪一站。

### 7. PEP 的结构

PEP 1 推荐的结构，也能当作一套技术方案模板。

| 部分 | 要回答的问题 |
| --- | --- |
| Abstract | 这篇 PEP 处理什么？ |
| Motivation | 为什么现有方案不够？ |
| Specification | 新规则是什么？ |
| Rationale | 为什么选这套规则？ |
| Backwards Compatibility | 旧代码和旧工具受什么影响？ |
| Security Implications | 是否引入安全问题？ |
| How to Teach This | 用户该怎样理解它？ |
| Reference Implementation | 是否有实现证明？ |
| Rejected Ideas | 哪些方案被排除？ |

这套结构没有把“技术正确”看成唯一目标。它还要求提案者解释迁移、教学、安全、历史讨论。

一个语言特性进入 Python 后，会被教程、编辑器、类型检查器、打包工具、旧项目和新项目一起消费。PEP 的结构正是在为这些后果留位置。

### 8. 状态如何影响阅读

PEP 状态决定读法。

| 状态 | 读法 |
| --- | --- |
| Draft | 当草案看，不作为稳定规则 |
| Accepted | 设计已接受，还要确认实现和版本 |
| Provisional | 已接纳进参考实现，但仍需要真实反馈，未来还可能被拒绝或撤回 |
| Final | 当历史设计记录读，再查官方文档确认今天行为 |
| Active | 作为仍生效的流程或信息文档读 |
| Rejected | 重点看拒绝理由 |
| Withdrawn | 看撤回原因和竞争方案 |
| Superseded | 追后继 PEP |
| Deferred | 看搁置原因 |

这一张表比正文标题更早决定阅读姿势。

尤其是 typing 和 packaging，后继提案很多。如果不看状态，很容易拿旧设计当当前规范。

### 9. PEP 和落地文档的关系

PEP 1 明确了一个常被误解的点：Standards Track PEP 到达 Final 后，通常转为历史记录。

今天怎么写代码，要看官方语言文档或标准库文档。

打包工具之间的规范，要看 PyPA Specifications。

PEP 的职责是保存设计过程、讨论理由和决策记录。

所以查资料时可以分三步：

```text
想知道今天怎么用 -> 官方文档
想知道为什么这样 -> PEP
想知道工具怎么互操作 -> 对应生态规范
```

这三个入口经常要一起用。

### 10. 把 PEP 1 借给自己的技术方案

PEP 1 对普通工程项目也有用。

团队内部的 API 改造、基础库替换、构建系统迁移，都可以套一个轻量版 PEP：

```text
Title:
Status:
Authors:
Abstract:
Motivation:
Specification:
Rationale:
Backwards Compatibility:
Rejected Ideas:
Migration:
```

尤其建议保留 `Rejected Ideas`。

很多团队文档只写“定稿方案”。半年后，没人记得为什么没选方案 B。于是方案 B 又被提出来，讨论重新跑一遍。

把失败方案写进去，不是补门面。未来的维护者会少绕一次旧路。

### 11. 从提案页走到决定现场

拿 PEP 735 做一次小调查。Stephen Rosen 想给项目里的测试等任务声明一组依赖。第一页有三个名字：作者 Stephen Rosen、发起支持人 Brett Cannon、受托人 Paul Moore。到底该把“同意”这两个字记在谁名下？

打开 Resolution。2024 年 10 月 10 日，Paul Moore 发帖接受这个提案，特别肯定它把问题收在有限的范围内。今天页首的 Final 说明此刻的流程状态，不能拿来给接受那天的工具列兼容清单。第 44 章会实际展开一个测试组，看看还有哪些事留给安装器做。

要统计提案分布，可从第 1 章的索引取数。索引适合找出同类提案，至于某个备选为什么搁置，仍须翻正文。第 24 章就是一篇 Final 提案里仍有延期事项的例子。

### 12. 小结

PEP 1 定义了 PEP 系统的入口规则。

读完它，再看任何 PEP，都先问四件事：它是什么类型，处于什么状态，试图解决什么问题，有没有留下可追踪的设计理由。

后面的章节会继续沿用这个顺序。我们不只看 Python 加了什么，也看它拒绝了什么。

<a id="exercise-2"></a>

### 练习：给会议纪要署名

把“Brett Cannon 批准了 PEP 735，因此所有安装器都能还原环境”改成一条可核实的记录。

对照答案：Paul Moore 作为受托人在 2024 年 10 月 10 日接受了 Stephen Rosen 的提案。Brett Cannon 是 Sponsor。能否还原还要看解析结果、目标环境和工具支持。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 13: https://peps.python.org/pep-0013/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json
- PEP 735: https://peps.python.org/pep-0735/
- 接受帖： https://discuss.python.org/t/39233/312
- PEP 209: https://peps.python.org/pep-0209/

[返回目录](#contents)

<a id="chapter-3"></a>

## 第 3 章 PEP 20：Pythonic 是怎样被说出来的

### 1. 本章位置

评审里有人引用 PEP 20 的“显式优于隐式”，建议把动态属性换成数据类。改完，原来的调用还能跑吗？这些设计偏好能帮我们提出问题，却不会替项目决定接口。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 20 |
| Title | The Zen of Python |
| Author | Tim Peters |
| Status | Active |
| Type | Informational |
| Created | 19-Aug-2004 |

`Informational` 决定了读法。PEP 20 不是规范条文，不能直接推出某段代码合法或非法。

它更适合用于设计讨论：这个方案是否过度隐式，是否难以解释，是否污染命名空间，是否为了纯粹牺牲实际可用性。

### 3. PEP 20 不是口号集合

PEP 20 容易被口号化。

比如“Pythonic”这个词，经常在代码评审里变成模糊评价。问题是，模糊评价很难行动。

可执行的用法应落到代码后果：

| 模糊说法 | 更可操作的问题 |
| --- | --- |
| 不 Pythonic | 读者要多猜什么？ |
| 不够显式 | 哪个状态或依赖被藏起来？ |
| 太复杂 | 哪一步讲不清，或者必须知道哪些额外背景？ |
| 不够简单 | 是问题复杂，还是实现把问题复杂化了？ |
| 命名不清 | 名字是否暴露了实现而不是用法？ |

PEP 20 的价值在于建立这些问题，而不是给评审者一把锤子。

### 4. 可读性作为设计约束

Python 的很多选择都围绕读者成本。

读者不只包括人，也包括工具。IDE、文档生成器、类型检查器、格式化器，都在消费代码里的结构。

对比：

```python
data = {"u": [{"p": "Ada"}]}
result = data["u"][0]["p"]
```

和：

```python
data = {"users": [{"profile": "Ada"}]}
first_user_profile = data["users"][0]["profile"]
```

两段都取到 `Ada`。第二段连字典的键也换了，读起来省事，代价是数据提供方也得配合。若上游格式固定，只改接收变量名就好。

这类判断不靠 PEP 20 直接裁决，但 PEP 20 提供了偏好：代码不应只服务编写者当下的便利。

### 5. 显式接口

Python 不排斥约定，但不喜欢关键行为完全藏起来。

显式接口有几个好处：

- 人能读出来。
- 工具能分析。
- 兼容性边界更容易确定。
- 出错位置更容易定位。

例子：

```python
class Config:
    pass

config = Config()
config.timeout = 30
config.retries = 3
```

如果这是一次性脚本，问题不大。如果它是公共配置对象，接口藏在动态赋值里，调用者和工具都会费劲。

更稳的写法：

```python
from dataclasses import dataclass

@dataclass
class Config:
    timeout: int
    retries: int

config = Config(timeout=30, retries=3)
```

新版把必填项写进构造签名。旧调用 `Config()` 现在会因缺少两个参数抛出 `TypeError`。要保留无参构造，得先商量好默认值。

#### 一处默认值，两个调用者

评审 `export(rows, *, encoding="utf-8")` 时，有人援引“显式优于隐式”，要求去掉默认值。给同一批内部报表反复手填编码，几十处调用都得知道存档约定。保留默认值，才方便集中维护。可是给多家客户导出，错用默认值可能等到对方打开文件才暴露。这时我会在交付接口要求显式传参。

这里还有另一条格言：简单优于复杂。做决定前先回答，调用者掌握的是独立事实，还是在逐字抄写团队约定？下一章再看，若顺手把参数名改得更漂亮，又会牵动谁。

### 6. 复杂和复杂化

PEP 20 区分了复杂问题和复杂化实现。

有些领域本来复杂：异步取消、依赖解析、泛型推导、兼容性迁移。把这些问题硬压成一行代码，不会让问题消失。

复杂化通常来自局部聪明：

- 为省两行代码引入多层间接。
- 为统一接口让简单场景背上框架。
- 为避免命名暴露，把状态藏进全局或装饰器。
- 为追求表达式写法，把异常和默认值塞进推导式。

PEP 20 给出的判断很直接：如果实现很难解释，它大概率不是好主意。

### 7. 命名空间

PEP 20 对命名空间的偏爱值得单独看。

命名空间让名字有归属。模块、包、类、对象属性都在减少全局冲突。

反例：

```python
from tools import *
```

这会污染当前命名空间。读者不知道名字从哪里来，静态工具也少了线索。

更明确：

```python
from tools import load_index, render_card
```

或者：

```python
import tools

tools.load_index()
```

命名空间不是语法装饰。它影响读者能否追踪对象来源。

### 8. 和后续 PEP 的关系

| PEP | 和 PEP 20 的关系 |
| --- | --- |
| PEP 8 | 将可读性落到风格、命名、导入和注释 |
| PEP 257 | 将公共接口说明落到 docstring |
| PEP 343 | 将资源管理做成显式协议 |
| PEP 484 | 将类型信息交给源码和工具 |
| PEP 387 | 将兼容性纳入语言演进流程 |

PEP 20 不支配这些 PEP，但它提供了背景偏好。

### 9. 代码评审里的用法

不建议在评审里只写：

```text
不 Pythonic。
```

更好的评论应指出具体代价：

```text
这个装饰器隐藏了 timeout 的来源。调用点看不出这个函数依赖外部配置。
```

```text
这个推导式同时过滤、转换和处理默认值。拆成两步后，异常分支会清楚一些。
```

PEP 20 的评审价值在于把审美词转成可讨论的问题。

### 10. 小结

PEP 20 是一组设计偏好，不是规则表。

学习它时，不要背诵短句。更好的做法是把它转成几个评审问题：读者要猜什么，接口藏在哪里，复杂度来自问题本身还是实现方式，命名空间有没有被污染，实现能不能解释清楚。

后续章节遇到具体设计时，会反复回到这些问题。

<a id="exercise-3"></a>

### 练习：默认值由谁决定？

内部报表增加一个只能读旧编码的收件人。该修改全局默认值，还是单独传参？

对照答案：先在那一处传参，避免改变其他收件人的文件。若每份报表都有独立的收件约定，就让交付接口要求调用者提供编码。

### 参考资料

- PEP 20: https://peps.python.org/pep-0020/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 257: https://peps.python.org/pep-0257/

[返回目录](#contents)

<a id="chapter-4"></a>

## 第 4 章 PEP 8：代码风格为什么是协作接口

### 1. 本章位置

PEP 8 最初面向 Python 标准库。第三方项目借用它时，行宽可以商量，导入顺序却可能牵动程序行为。先看看这些约定分别在保护什么。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 8 |
| Title | Style Guide for Python Code |
| Status | Active |
| Type | Process |
| Created | 05-Jul-2001 |

PEP 8 和 PEP 257 都来自更早的 Python 风格文档传统。PEP 8 也会随语言和社区习惯变化。

这点很重要：它不是冻结在 2001 年的格式清单。

### 3. 一致性的优先级

PEP 8 的开头强调一致性，但它不是机械一致性。

可以用下面的优先级理解：

```text
当前函数 / 模块一致性
  > 当前项目一致性
  > PEP 8 默认风格
```

这解释了为什么旧模块里不该随手混入一小块“新风格”。局部代码如果出现两套命名或布局，读者会多做一次判断。

风格整理最好单独做，不要混进功能改动。

### 4. 例外规则

PEP 8 明确允许在一些情况下偏离指南：

- 指南会降低可读性。
- 周围代码已经有不同风格。
- 代码早于该规则，且没有其他修改理由。
- 需要兼容旧 Python 版本。
- 遵守风格会破坏向后兼容。

这几条让 PEP 8 更像维护策略，而不是格式法律。

### 5. 导入布局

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

### 6. 行宽和 review 工具

PEP 8 建议代码行不超过 79 个字符，长段注释和文档字符串不超过 72 个。由团队独占维护的代码，大家达成一致时可把代码行放宽到 99，注释和文档字符串仍按 72。

问题在于代码如何被读。并排 diff、网页 review、终端编辑器、文档渲染都会受行宽影响。

Black 默认以 88 为目标，遇到其他格式约束时也可能超宽。项目若选 100，就把它写进自己的配置，别说这是 PEP 8 的上限。

风格决策应和工具链一起看。

### 7. 命名作为 API 信号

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

### 8. 注释和 docstring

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

### 9. 工具时代的 PEP 8

现代项目通常不会手工执行全部风格规则。

常见工具：

- Black：格式化。
- Ruff：lint、import 排序、部分风格规则。
- isort：import 排序。
- pyright / mypy：类型检查。

工具能处理机械问题，不能替代判断。

工具不知道某个名字是否泄露实现，也不知道注释是否只是翻译代码。PEP 8 在工具时代仍有意义，因为它解释这些规则的读者模型。

### 10. 一份需要拆开的补丁

有个补丁按标准库、第三方、本地模块重排导入，还把计数器的默认数据源换成远程索引。我会拆成两次评审。第一份按 PEP 8 和仓库的排序约定检查，还要看看导入有没有注册插件之类的副作用。第二份得回答没网怎么办、谁允许写入文件。这些问题没有一项能由格式化工具替我们决定。

```bash
.venv-3.11/bin/python pep-book/examples/pep8_import_layout_example.py
```

默认只读内置的两条样本，打印 2，不创建文件。确实想数线上提案时再加 `--live`。传入输出路径也会联网并覆盖指定文件，试验时请用临时目录。请求超时或解析失败应看到 `PEP index unavailable`，不能把样本数当成线上统计。

### 11. 小结

PEP 8 不是格式洁癖。

它给 Python 社区提供一套默认读法：导入如何暴露依赖，命名如何标注 API，注释如何补充约束，局部一致性如何优先于机械规则。

读 PEP 8 时，重点不要停在“该不该 79 字符”。更该问：这个规则降低了谁的成本？

<a id="exercise-4"></a>

### 练习：调整导入顺序算不算纯排版？

两个插件导入时都注册名为 `plain` 的渲染器，后注册者覆盖前者。按字母排序会怎样？

对照答案：若顺序反转，最终渲染器就换了。先把注册顺序显式写进初始化函数，或保留原顺序并说明依赖，再单独做排版调整。

### 参考资料

- PEP 8: https://peps.python.org/pep-0008/
- PEP 20: https://peps.python.org/pep-0020/
- PEP 257: https://peps.python.org/pep-0257/

[返回目录](#contents)

<a id="chapter-5"></a>

## 第 5 章 PEP 257：文档字符串的长期习惯

### 1. 本章位置

模块、函数、类或方法的第一条语句如果是字符串字面量，通常就能从 `__doc__` 读到它。先赋值再写字符串，即使那是全文出现的第一个字符串，也没有这个效果。PEP 257 讨论的文档约定就落在这里。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 257 |
| Title | Docstring Conventions |
| Status | Active |
| Type | Informational |
| Created | 29-May-2001 |

PEP 257 只管 docstring 的高层结构，不规定内部 markup 语法。

这意味着 reStructuredText、Google style、NumPy style 等格式选择，不是本章重点。先把 docstring 放对位置、写对第一句。

### 3. docstring 的定义

PEP 257 定义 docstring：模块、函数、类或方法定义中的第一条语句，如果是字符串字面量，就成为该对象的 `__doc__`。

示例：

```python
class PepCard:
    """Store a compact reading card for one PEP."""

    def label(self) -> str:
        """Return the display label used in article drafts."""
        return "PEP 257: Docstring Conventions"
```

运行时可以读取：

```python
print(PepCard.__doc__)
print(PepCard.label.__doc__)
```

普通注释不会进入对象模型。

### 4. docstring 与 comment 的分工

| 文本 | 是否进入运行时对象 | 典型用途 |
| --- | --- | --- |
| comment | 否 | 解释局部约束、历史原因、实现细节 |
| docstring | 是 | 说明公共对象的用途和行为 |

这一区分会影响工具：

- `help()` 使用 docstring。
- IDE hover 文档使用 docstring。
- 文档生成器会提取 docstring。
- 自动索引可能只取 docstring 第一行。

因此，公共 API 的 docstring 属于接口表面。

### 5. 一行 docstring

PEP 257 建议一行 docstring 用三引号，并写成短句。

示例：

```python
def normalize(name: str) -> str:
    """Return a normalized user name."""
    return name.strip().lower()
```

它不推荐把签名抄进去：

```python
def normalize(name):
    """normalize(name) -> str"""
    return name.strip().lower()
```

普通 Python 函数的签名可以通过 introspection 获得。重复签名会制造漂移风险。

docstring 应补充签名表达不了的信息。

### 6. 多行 docstring

多行 docstring 的基本结构：

```text
摘要行

详细说明
```

示例：

```python
import json

def load_index(path):
    """Load a PEP index file.

    The file must be UTF-8 encoded JSON produced by the local fetch script.
    """
    with open(path, encoding="utf-8") as source:
        return json.load(source)
```

摘要行要能单独进入索引。空行把摘要和说明拆开。工具和人都依赖这个结构。

### 7. 不同对象写什么

PEP 257 对不同对象给出不同方向。

| 对象 | docstring 应关注 |
| --- | --- |
| module | 导出的类、异常、函数和模块用途 |
| package | 导出的模块和子包 |
| function / method | 行为、参数、返回值、副作用、异常、调用限制 |
| class | 行为、公共方法、实例变量、子类接口 |
| script | 命令行用法、环境变量、文件 |

这张表能帮助判断 docstring 的粒度。

函数名已经表达动作时，docstring 更该写边界。

```python
def parse_pep_number(value: str) -> int:
    """Parse a PEP number.

    Raise ValueError for empty input or non-decimal characters.
    """
    if not value.isdecimal():
        raise ValueError(value)
    return int(value)
```

试试上标 `²`。它满足 `isdigit()`，却不满足 `isdecimal()`。这里要解析十进制数，所以文档和检查都用 decimal。

### 8. 类型注解之后的 docstring

类型注解减少了 docstring 的一部分负担。

```python
from pathlib import Path

def read_text(path: Path) -> str:
    """Read UTF-8 text from a file."""
    return path.read_text(encoding="utf-8")
```

`Path` 和 `str` 已经在签名中。docstring 可以关注编码、异常、缓存、副作用、路径语义。

类型注解描述形状。docstring 描述行为。

如果 docstring 重复类型注解，后续修改会出现两份真相。

#### 编译选项也会影响说明文字

把下面几行单独存为 `notes.py`，分别运行 `python notes.py` 和 `python -OO notes.py`。

```python
class Card:
    title = "async"
    """Short heading."""

def read():
    """Read a card."""

print(read.__doc__, Card.title.__doc__ == str.__doc__)
```

CPython 3.11 普通模式打印 `Read a card. True`，第二次打印 `None True`。属性后的字符串没有成为这个字符串对象的文档。普通注释同样不能从函数的 `__doc__` 里取回。文档工具如需保留属性说明或注释，就得读源码；第 50 章会看一项试图改变这种关系的提案。

### 9. 示例文件

运行本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/docstring_conventions_example.py
```

它会打印类和方法的 `__doc__`，展示 docstring 如何进入对象。

### 10. 小结

PEP 257 的重点不是选择某种文档格式。

它先把 docstring 放到 Python 对象模型里看：docstring 是对象的一部分，会被运行时和工具读取。公共 API 的 docstring 应避免重复签名，优先记录调用者要知道的行为边界。

<a id="exercise-5"></a>

### 练习：给文档生成器选输入

只交付用 `-OO` 编译的字节码，能据此恢复函数说明和属性后的字符串吗？

对照答案：不能。函数文档已被移除，属性说明本来就没有绑定到属性对象。构建文档时保留源码，或在优化前提取。

### 参考资料

- PEP 257: https://peps.python.org/pep-0257/
- PEP 8: https://peps.python.org/pep-0008/
- PEP 256: https://peps.python.org/pep-0256/ （背景资料，Rejected）
- PEP 258: https://peps.python.org/pep-0258/ （背景资料，Rejected）
- -OO 选项： https://docs.python.org/3.11/using/cmdline.html#cmdoption-OO

[返回目录](#contents)

<a id="chapter-6"></a>

## 第 6 章 PEP 387：兼容性如何约束语言演进

### 1. 本章位置

旧关键字已经有了替代品，为什么还要留在签名里？PEP 387 让 Python 核心语言和标准库的维护者在动手前先回答两个问题：哪些行为已经许给了用户，迁移要留多久？

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 387 |
| Title | Backwards Compatibility Policy |
| Status | Active |
| Type | Process |
| Created | 18-Jun-2009 |
| Replaces | PEP 291 |

PEP 387 仍在更新。近年的变更加入了软弃用、PEP 702 的 `@deprecated` 相关说明，以及偏好更长移除周期的口径。

阅读这类 Process PEP 时，要注意它不是静态历史文档。

### 3. 为什么兼容性重要

Python 核心语言和标准库被大量应用与库依赖。

一个新版本如果轻易破坏旧代码，受影响的不只是一小段脚本。下游库、发行版、企业 CI、教学材料和长期无人维护的系统都会被拖进去。

因此，Python 演进必须控制破坏面。

兼容性政策会让一些设计看起来不够干净。旧别名、旧参数、保留很久的模块和行为，很多来自这笔维护账。

### 4. 公共 API 的范围

PEP 387 明确保护公共 API。

公共 API 包括：

- 语言参考手册定义的语法和行为。
- C API。
- 函数、类、模块、属性、方法的名字和类型。
- 给定参数下的返回值、副作用和异常。
- 参数位置和期望类型。
- 子类化相关行为。
- 文档化异常及其触发语义。
- EAFP 场景中常见异常。

这份列表说明一件事：API 不只是名字。

行为、异常、副作用、参数位置都可能成为用户依赖。

### 5. 不属于公共 API 的内容

PEP 387 也列出一些不受同样保护的内容：

- 前导下划线的名字，特殊名字除外。
- 明确公开标记为 private 的对象。
- 未被文档列为公共 API 的导入模块。
- 内部类继承模式。
- 测试套件。
- 按 PEP 411 标记为 provisional 的 API。

其中一个细节很重要：没有文档，并不会自动让对象成为 private。

库作者如果要保留修改自由，应通过命名、文档和导出策略明确内部边界。

### 6. 基本兼容性政策

PEP 387 的基本判断包括：

- 不兼容变化要有足够大的收益和足够低的破坏成本。
- 没有经过弃用流程时，相邻两个 Python 版本之间不能不兼容地改变 API 行为。
- 特性不能在没有通知的情况下从相邻版本中移除。
- 无法给 warning 的变化要咨询 Steering Council。

这几条让不兼容变化变成显式流程，而不是一次普通提交。

### 7. 软弃用

软弃用用于这种情况：某个 API 不推荐新代码继续使用，但已有代码继续使用仍然安全。

软弃用的特征：

- API 仍保留文档。
- API 仍保留测试。
- 不安排明确移除。
- 不发运行时 warning。
- 文档应说明为什么应避免使用，并尽量给替代方案。

软弃用适合维护成本不高、破坏面可能很大、但设计方向已经不推荐的 API。

### 8. 常规弃用流程

不兼容变化通常要经过多个版本：

```text
讨论变化
  -> 添加 warning
  -> 等待规定版本周期
  -> 收集反馈
  -> 到声明版本后移除或改变默认行为
```

按年度发布节奏，PEP 387 要求常规弃用期至少两年。再看告警覆盖的版本：同一主版本至少两个次版本；跨主版本则至少在旧主版本的一个次版本中告警。例如从 3.10 开始警告，同主版本路线最早到 3.12 才能改，跨主版本路线举的是 4.0。

移除前最好等五年，这是政策偏好，并不意味着满两年但不满五年就一定得另求批准。若要缩短规定的最低期限，则须由指导委员会在极端情形下批准例外。

warning 应包含预计改变的版本，并提供反馈入口。对于类型检查生态，PEP 702 的 `@deprecated` 能让用户在静态检查阶段看到弃用信息。

### 9. warning 示例

用 `python -Wd` 运行下面的脚本。先看一条信息不足的告警：

```python
import warnings

warnings.warn("deprecated", DeprecationWarning)
```

用户得不到替代方案，也不知道何时会坏。

更好的写法：

```python
import warnings

def old_reader() -> str:
    warnings.warn(
        "old_reader() is deprecated; use read_pep_card() instead",
        DeprecationWarning,
        stacklevel=2,
    )
    return "old format"
```

真实库里还应补预计移除版本、issue、迁移文档或 changelog 链接。

`stacklevel=2` 让 warning 指向调用者位置。

运行本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/deprecation_warning_example.py
```

#### 给一个关键字改名

设教学库 1.4 把 `charset` 改名为 `encoding`，旧接口只接收关键字，`None` 原本就表示未指定。1.4 同时接受两种拼法，1.5 继续告警，2.0 才计划删除。团队另约定至少留十二个月；若 2.0 提早发布，旧入口跟着保留。这个期限属于示例库，不能写进 Python 的政策。

```python
import warnings

def export(*, encoding=None, charset=None):
    if charset is not None:
        if encoding is not None:
            raise TypeError("choose one spelling")
        warnings.warn("use encoding; removal planned for 2.0; see issue 17",
                      DeprecationWarning, stacklevel=2)
        encoding = charset
    return encoding or "utf-8"

print(export(charset="ascii"))
```

用 `python -Wd` 运行脚本，告警应指向最后一行。等迁移完成，在 CI 中把这一类告警变成错误，再删兼容分支。

### 10. 对新特性的约束

PEP 387 不只约束删除旧功能，也约束新增功能。

一旦一个名字、行为或异常进入公共 API，后续改变就要经过兼容性政策。新特性越随意，未来维护账越高。

这解释了为什么有些 API 会先以 provisional 状态出现。PEP 411 现在是 Superseded，但 PEP 387 仍引用 provisional API 规则：早期接口需要一个试验空间，避免设计还没稳定就被永久锁住。

### 11. 给库作者的 mini 政策

普通库可以借一份轻量规则：

```text
公共 API 写入文档。
内部 API 用下划线和文档标出。
弃用 warning 给替代方案、版本和迁移入口。
软弃用用于不推荐新代码但旧代码安全的接口。
破坏性变更单独发 release note。
删除前至少跨过一个明确的弃用周期。
```

这不需要大型治理结构，也能减少用户被突然破坏的概率。

### 12. 小结

PEP 387 解释了 Python 为什么不能只按“更干净”演进。

公共 API 是承诺。承诺一旦扩散到生态，修改成本就不再由核心开发者独自承担。兼容性政策让这种成本在设计阶段被看见。

后续阅读语法和标准库 PEP 时，可以一直追问：这个设计会给未来留下哪些公共承诺？

下一章开始进入生成器。表面上它是控制流新能力，背后仍然绕不开这一章的问题：一个新语法会怎样改变旧代码、旧工具和旧读法。

<a id="exercise-6"></a>

### 练习：两套日历

库的 2.0 在首次告警后八个月发布，能按上例删旧关键字吗？如果旧接口的 `None` 是有效值呢？

对照答案：仍差四个月，保留入口并更新移除通知。若必须区分显式的 `None` 和缺省，用唯一哨兵对象检测是否传参；否则旧调用会悄悄改变意思。

### 参考资料

- PEP 387: https://peps.python.org/pep-0387/
- PEP 411: https://peps.python.org/pep-0411/
- PEP 602: https://peps.python.org/pep-0602/
- PEP 702: https://peps.python.org/pep-0702/

[返回目录](#contents)

# 第二部分：控制流与语言表达

只拿到第一个值就离开，谁还在等你？把生成器的暂停、关闭和资源的归还画在同一张纸上。后半程再把位置换到调用者一侧：交换两个装饰器、删掉一个键，会使哪些观察结果改变？把那条坏掉的点击事件留给第 30 章。试着给图上的每次暂停标出下一步动作：谁会再来取值，谁能发出关闭请求？如果处理过程中另一个任务也失败了，日志里该留下几条错误？最后这个问题会把你带到异常组。

<a id="chapter-7"></a>

## 第 7 章 PEP 255：生成器让状态留在函数里

### 1. 本章位置

PEP 255 的标题是 `Simple Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.2。

本章进入语言核心部分。前面几章讲 PEP 机制、风格、文档和兼容性；从这里开始，我们看 Python 语法如何改变控制流。

生成器的入口问题是 producer 和 consumer 之间如何分配状态，不只是少写几行代码。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 255 |
| Title | Simple Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.2 |
| Requires | PEP 234 |

PEP 234 提供 iterator 基础。PEP 255 在这个基础上加入 generator function 和 `yield`。

### 3. 旧方案的问题

PEP 255 的 Motivation 对比了几类旧方案。

| 方案 | 问题 |
| --- | --- |
| callback | consumer 状态外泄，控制流不自然 |
| 一次性列表 | 内存和提前停止成本高 |
| 手写 iterator | producer 需要手动维护状态机 |
| thread | 成本高，平台差异大 |
| Stackless coroutine | 能力强，但实现和生态成本更高 |

生成器给出一个小得多的语言机制：函数可以暂停，把值交给 caller，下次从暂停点继续。

### 4. 基本语义

在普通的 `def` 中，函数体自身含有 `yield` 就定义了生成器函数。`async def` 中有 `yield` 则是第 23 章的异步生成器。

调用 generator function 时，函数体不会立即执行；调用返回 generator iterator。

每次 `next()`，生成器运行到下一个 `yield`、`return` 或函数体结束。

```python
def demo():
    yield 1
    yield 2

g = demo()
print(next(g))
print(next(g))
```

`yield` 暂停函数帧。局部变量、指令位置和求值栈都会保留。

### 5. 生成器和 iterator protocol

生成器对象本身是 iterator。

```python
g = demo()
assert iter(g) is g
```

这让生成器能直接进入 `for` 循环、推导式、`list()`、`sum()` 等消费 iterator 的接口。

PEP 255 没有发明一套和 Python 其他迭代机制分离的新协议。它把生成器接到了已有 iterator protocol 上。

### 6. 结束和异常

生成器耗尽时抛出 `StopIteration`。

`for` 循环会捕获这个异常并停止。

PEP 255 当时允许 generator 中写 `return`，但不允许 `return value`。`return` 表示生成器结束。

未捕获异常会终止生成器。生成器终止后，再恢复会得到 `StopIteration`。

### 7. 早期限制：try/finally

PEP 255 不允许 `yield` 出现在 `try/finally` 的 `try` 子句中。

原因是生成器暂停后不保证一定被恢复。`finally` 的语义要求清理能执行。如果生成器没人继续迭代，资源释放就可能悬空。

这个限制后来由 PEP 342 处理。PEP 342 加入 `close()` 和 `GeneratorExit`，让生成器清理有了协议。

### 8. 树遍历示例

本项目示例：

```bash
.venv-3.11/bin/python pep-book/examples/simple_generator_example.py
```

核心代码：

```python
def inorder(node):
    if node is None:
        return

    yield from inorder(node.left)
    yield node.label
    yield from inorder(node.right)
```

这里用了现代 `yield from`，但它展示的是 PEP 255 的核心收益：递归遍历仍保持递归形状。

手写 iterator 也能做到，但需要把调用栈状态搬进对象或列表。

#### 只借第一个节点

在随书脚本 `simple_generator_example.py` 的 `main()` 里，把建树后的 `print(" ".join(inorder(tree)))` 那一行换成 `reader = inorder(tree)`，先别调用 `next`。树已经建好，遍历函数体还没开始。根 B 的左孩子是 A，右孩子是 D。第一次取值，B 先进入左边，A 的空左树立即结束，接着 A 在 `yield node.label` 处停下。B 仍保留着自己的 `node`，等左边结束再交出 B。D 尚未被访问。

先把两个 `yield from` 各改写成 `for label in inorder(...): yield label`，这条取值路线不变。第 10 章会改掉一个条件：让调用者往里发送东西。

### 9. 设计取舍

PEP 255 的一个争议点是继续使用 `def`。

设计收益：

- generator function 仍像函数。
- 语法变化小。
- `yield` 明确标记暂停点。

代价：

- 调用含 `yield` 的函数时，不执行函数体。
- 读者必须检查函数体才能知道调用返回普通值还是 generator iterator。

这个代价今天仍在。读函数时，看到 `yield` 就要切换模型。

### 10. 小结

PEP 255 把“可暂停函数”引入 Python。

它解决 producer/consumer 状态分配问题，同时接入 iterator protocol。它还没有双向通信、可靠清理和委托语义。后续 PEP 342 和 PEP 380 会继续扩展这条线。

<a id="exercise-7"></a>

### 练习：现在剪掉右枝

在同一缩进下写 `print(next(reader))` 取到 A，再写 `tree.right = None` 和 `print(list(reader))`。还会得到哪些标签？

对照答案：只剩 B。读右孩子的表达式还没执行；若调用前已经用 `list` 遍历完毕，修改树就不会改变那份列表。

### 参考资料

- PEP 255: https://peps.python.org/pep-0255/
- PEP 234: https://peps.python.org/pep-0234/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 380: https://peps.python.org/pep-0380/

[返回目录](#contents)

<a id="chapter-8"></a>

## 第 8 章 PEP 342：生成器开始接收值和异常

### 1. 本章位置

PEP 342 的标题是 `Coroutines via Enhanced Generators`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

PEP 255 让生成器暂停并产出值。PEP 342 让暂停点接收值、接收异常，并支持关闭清理。

这一步把生成器从 producer 推向 coroutine。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 342 |
| Title | Coroutines via Enhanced Generators |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

它吸收了 PEP 288 和 PEP 325 的部分想法，并与 PEP 343 的 `with` 设计紧密相关。

### 3. PEP 255 的缺口

PEP 342 指出，PEP 255 生成器离 coroutine 只差几件事：

- 不能在恢复时向生成器传值。
- 不能把异常注入暂停点。
- 不能可靠清理被中止的生成器。
- `yield` 不能放入 `try/finally` 的关键位置。

这些缺口在事件驱动程序、模拟器、协作式调度器、异步 I/O 中会变得明显。

### 4. 新协议

PEP 342 加入：

| 能力 | 作用 |
| --- | --- |
| yield expression | 让 `yield` 有返回值 |
| `send(value)` | 把值送回暂停点 |
| `throw(ValueError())` | 在暂停点注入异常实例 |
| `close()` | 请求生成器退出 |
| `GeneratorExit` | 关闭生成器时注入的特殊异常 |
| `yield` in `try/finally` | 允许生成器写清理逻辑 |

这套协议让生成器可以与调度器双向通信。

### 5. `send()` 的语义

示例：

```python
def running_total():
    total = 0
    while True:
        value = yield total
        total += value
```

调用：

```python
counter = running_total()
next(counter)
counter.send(5)
```

`send(5)` 的 `5` 会成为上一个 `yield total` 表达式的值。

刚创建的生成器还没到第一个 `yield`，不能 `send()` 非 `None`。必须先 `next()` 或 `send(None)`。

### 6. `throw()` 的语义

`throw()` 在当前暂停点注入异常。读旧代码时还会遇到 `throw(type, value, traceback)` 这一签名；Python 3.12 起已弃用这种形式，新代码传一个异常实例。

这和 caller 自己抛异常不同。异常会出现在 generator frame 内部，生成器可以捕获、处理、再产出值，或让异常继续传播。

这为调度器、取消、超时和错误传播提供了基础。

### 7. `close()` 与清理

`close()` 会在暂停点抛入 `GeneratorExit`。

生成器可以借此执行 `finally`：

```python
def stream(file):
    try:
        for line in file:
            yield line
    finally:
        file.close()
```

关闭时如果生成器继续 `yield`，会触发 `RuntimeError`。关闭协议的语义是退出，不是再产出一个值。

#### 第一次暂停以后

先预测打印的顺序。这里捕获的是调用者送进来的异常，处理完还有一次暂停。

```python
def channel():
    try:
        try:
            value = yield "ready"
        except ValueError:
            value = "retry"
        yield value
    finally:
        print("release")

stream = channel()
try:
    stream.send(3)
except TypeError:
    print("not started")
print(next(stream))
print(stream.throw(ValueError()))
stream.close()
```

输出依次为 `not started`、`ready`、`retry`、`release`。第一次发送时还没有能接收 3 的表达式。改在 `ready` 后调用 `stream.send(3)`，第二个暂停点会交出 3。调用者仅仅停止迭代，仍持有生成器，不能据此断定已经释放资源。

### 8. 和 PEP 343 的关系

PEP 343 需要一种写法，把生成器用作资源管理模板：

```python
from contextlib import contextmanager

@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()
```

异常要能被送回 `yield` 位置，清理要能在中止时执行。PEP 342 的 `throw()` 和 `close()` 给了这一点。

所以 PEP 342 不只是 coroutine 历史，它也支撑了 `contextlib.contextmanager`。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/enhanced_generator_example.py
```

它展示 `send()` 如何把值送回生成器。

### 10. 小结

PEP 342 改变了生成器的信息流。

PEP 255 的生成器从内向外产值。PEP 342 后，外部也能向暂停点送值、送异常、请求关闭。这个协议后来被 `contextlib`、旧式 coroutine 和早期 async 生态大量使用。

<a id="exercise-8"></a>

### 练习：清理从哪里开始？

回到 `channel()` 那段程序，保留开头发送 3 的尝试。把从 `print(next(stream))` 到 `stream.close()` 的最后三行换成一次 `stream.close()`，还会打印 `release` 吗？

对照答案：不会。首次发送失败后，函数体还没开始，连外层 `try` 都没进入。换成先 `next(stream)` 再关闭，才会经过这个 `finally`。

### 参考资料

- PEP 342: https://peps.python.org/pep-0342/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 343: https://peps.python.org/pep-0343/

[返回目录](#contents)

<a id="chapter-9"></a>

## 第 9 章 PEP 343：with 语句和清理协议

### 1. 本章位置

PEP 343 的标题是 `The "with" Statement`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.5。

`with` 把资源管理、临时状态切换和清理逻辑做成语言协议。它不是文件关闭的专用语法。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 343 |
| Title | The "with" Statement |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.5 |

Python 2.5 需要 `from __future__ import with_statement`。Python 2.6 起，`with` 和 `as` 成为常规关键字。

### 3. 交出文件，留下包装器

用 `try/finally` 打开和关闭文件没有问题。麻烦在于每个调用者都要记得同一份归还约定。PEP 310 的早期设计把表达式的结果直接绑给变量；若它是包装器，调用者还得绕进去找文件。PEP 340 又允许块隐含循环，参看 PEP 343 的 `auto_retry()` 例。把一笔写操作放进去，光看主体就难以断言它只执行一次。

试着拆开这两件事。用内存文件代替磁盘文件，故意让包装器没有 `write` 方法。

```python
from io import StringIO

class Loan:
    def __init__(self, suppress=False, fail=False):
        self.suppress = suppress
        self.fail = fail

    def __enter__(self):
        if self.fail:
            raise OSError("unavailable")
        self.file = StringIO()
        return self.file

    def __exit__(self, kind, error, trace):
        self.file.close()
        print("exit", kind)
        return self.suppress and kind is ValueError

def record(loan, bad=False):
    with loan as handle:
        handle.write("order")
        if bad:
            raise ValueError("bad order")
        return handle.getvalue()
    return "discarded"

print(record(Loan()))
print(record(Loan(suppress=True), True))
```

第一次先打印 `exit None`，再打印 `order`。返回表达式已经求值，函数还没交还控制权，文件就在这段时间里关上了。第二次退出方法认领了 `ValueError`，于是函数走到块外，返回 `discarded`。

### 4. 沿出口找异常

```text
Loan → __enter__ 失败 → OSError 传出，不调本层 __exit__
     → 成功交出文件 → 绑定目标 → 主体
                         ↓ 失败    ↓ 异常
                         └────────→ __exit__(类型, 值, 回溯)
正常离开或 return ────────────────→ __exit__(None, None, None)
```

再试 `record(Loan(fail=True))` 和 `record(Loan(), True)`，分别单独运行。前者没有退出日志；后者先打印异常类型，再向调用方抛出 `ValueError`。图中假定退出方法自身不抛错。若清理也失败，调用方还得面对新的异常。

把 `as handle` 换成 `as (left, right)`。这个空文件迭代不出两行，解包时就抛出 `ValueError`，主体一行也没执行。进入已经成功，仍由 `loan` 收到异常。若允许抑制，这次连错误的赋值也会被掩盖。

### 5. Context Management Protocol

上下文管理协议由两个方法组成：

```python
def __enter__(self):
    ...

def __exit__(self, exc_type, exc, traceback):
    ...
```

`__enter__()` 进入运行时环境。

`__exit__()` 离开运行时环境。只要 `__enter__()` 已经成功返回，正常离开时三个异常参数都是 `None`，异常离开时三个参数携带异常信息。

`break`、`continue`、`return` 这类非局部跳转，会像正常完成一样调用 `__exit__(None, None, None)`。

### 6. 异常吞掉

异常退出时，`__exit__()` 返回真值会抑制异常。若方法没有显式返回值，就返回 `None`，异常会继续传播。

这个设计允许 context manager 主动处理异常，但不会让吞异常成为默认行为。

代码评审中要关注：

```python
def __exit__(self, exc_type, exc, traceback):
    return True
```

这通常需要非常明确的理由。

### 7. 生成器 context manager

PEP 343 还推动了生成器作为 context manager 模板的写法。

标准库 `contextlib.contextmanager` 允许：

```python
from contextlib import contextmanager

@contextmanager
def opened(path):
    f = open(path)
    try:
        yield f
    finally:
        f.close()
```

这依赖 PEP 342 的增强生成器能力：异常能被 `throw()` 送回暂停点，关闭能触发 `finally`。

### 8. 标准库场景

PEP 343 提到文件、锁、线程同步原语、decimal context 等都适合 context manager。

今天常见场景还包括：

- 临时目录。
- 数据库事务。
- 测试 patch。
- 捕获或忽略特定异常。
- 临时切换工作目录或环境变量。

判断标准：是否存在成对的进入/退出动作。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/context_manager_example.py
.venv-3.11/bin/python pep-book/examples/contextlib_contextmanager_example.py
```

第一个示例手写 `__enter__` / `__exit__`。第二个示例使用 `contextlib.contextmanager`。

两个示例都在临时目录创建文件，打印结果后清理，不覆盖仓库里的文件。

### 10. 小结

PEP 343 把资源管理从惯用 `try/finally` 推成语言协议。

它的重点不只是“自动 close”。它让进入、退出、异常处理和清理都有统一形状。这个协议后来成为 Python 管理临时运行时环境的主要方式。

下一章会回到生成器本身。PEP 342 让生成器能支撑 `contextmanager`；PEP 380 则继续追问：复杂生成器拆成子生成器后，行为还能不能保持一致？

<a id="exercise-9"></a>

### 练习：事务回滚后还要报错吗？

把文件换成事务，进入方法交出游标。写入抛错时要求回滚，且上层必须知道失败。退出方法归谁，返回什么？

对照答案：事务管理器持有提交和回滚的权限。收到异常时回滚，返回假值让原异常继续传播；正常退出才提交。若回滚本身失败，不能承诺上层仍只看到原异常。

### 参考资料

- PEP 343: https://peps.python.org/pep-0343/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 310: https://peps.python.org/pep-0310/
- 语言参考： https://docs.python.org/3.11/reference/compound_stmts.html#the-with-statement

[返回目录](#contents)

<a id="chapter-10"></a>

## 第 10 章 PEP 380：yield from 怎样拆生成器

### 1. 本章位置

PEP 380 的标题是 `Syntax for Delegating to a Subgenerator`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.3。

PEP 255 引入生成器。PEP 342 增强生成器协议。上一章看到这些能力如何支撑 `contextlib.contextmanager`。PEP 380 则回到生成器内部，处理生成器重构：当一段含 `yield` 的代码被抽到子生成器中，外层生成器如何保持行为。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 380 |
| Title | Syntax for Delegating to a Subgenerator |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

核心语法如下。放在 `def delegate(EXPR):` 的函数体里，`EXPR` 是传进来的可迭代对象：

```python
yield from EXPR
```

其中 `EXPR` 会被求值为 iterable，并取得 iterator。

### 3. 简单委托

只产值时：

```python
def outer():
    for value in inner():
        yield value
```

可写为：

```python
def outer():
    yield from inner()
```

这只是表面用法。

### 4. 完整委托协议

PEP 380 的价值在于完整协议：

| 外部操作 | 委托行为 |
| --- | --- |
| `next()` 或 `send(None)` | 调用子迭代器的 `__next__()` |
| `send(value)`，值非 `None` | 调用子迭代器的 `send(value)`；缺少该方法时报 `AttributeError` |
| `throw(exc)`，异常不是 `GeneratorExit` | 有 `throw` 就转交；没有则在外层委托点重新抛出 |
| `close()` 或注入 `GeneratorExit` | 尝试调用子迭代器的 `close()`；没有该方法或正常关闭后，外层继续处理退出信号 |
| 子生成器 `return value` | 成为 `yield from` 表达式的值 |

注意调用者看到的区别：正常关闭时，外层 `close()` 会收下 `GeneratorExit`；直接 `throw(GeneratorExit())`，若生成器没有捕获它，调用者就会收到这个异常。

### 5. `return value`

PEP 380 让生成器中的 `return value` 变得有意义。

```python
def section():
    yield "a"
    yield "b"
    return 2

def outer():
    count = yield from section()
    yield f"count={count}"
```

`2` 不会作为普通产出值出现。它会成为 `yield from section()` 的结果。

底层通过 `StopIteration.value` 传递。

### 6. Refactoring Principle

PEP 380 的 Rationale 强调重构原则。

一段含 `yield` 的代码应能被抽成子生成器，外部行为尽量保持不变。

如果只考虑 `next()`，手写循环可行。

如果还要保持 `send()`、`throw()`、`close()` 行为，手写转发会变长，并且容易漏边界。`yield from` 把这套协议交给语言。

#### 把转发器当成黑盒

```python
def source():
    value = yield "ready"
    yield value
    return 2

def forward(child, delegate):
    if delegate:
        count = yield from child
        print("count", count)
    else:
        for item in child:
            yield item

for mode in (False, True):
    reader = forward(source(), mode)
    print(next(reader), reader.send(7))
    print(list(reader))
```

两个调用者都先读到 `ready`。循环版把 7 送给外层的 `yield item`，却没人接着用；下一次推进子生成器相当于送入 `None`。委托版交出 7。最后两次 `list` 都得到空列表，只有委托版还打印 `count 2`。计数走的是返回通道。

换成第 8 章的 `channel()`，把 `send(7)` 换成 `throw(ValueError())`。两种模式分开跑，每次新建子生成器。循环版的异常从外层冒出，若不捕获，后面的实验就不会运行；委托版能读到子生成器回答的 `retry`。试 `close()` 时另存一份子对象引用，免得回收时的清理日志掩盖循环版没转发关闭信号的事实。

### 7. 关闭语义

当 delegating generator 在 `yield from` 处被关闭时，如果子迭代器有 `close()`，它也会被调用。

PEP 380 对这个点有讨论：如果子迭代器还有其他引用，关闭它可能显得过早。但为了让“拆出去的代码”和“没拆出去的代码”在显式关闭时行为一致，方案选择关闭子迭代器。

这体现了 refactoring principle 的优先级。

### 8. 优化动机

递归生成器可能形成长链。

假设 `child()` 返回可迭代对象。如果每一层生成器的函数体都手写成这样：

```python
for value in child():
    yield value
```

值要在多层生成器之间来回传递。PEP 380 提到，专门语法给解释器留下优化空间。

### 9. 和 async 的历史关系

`yield from` 后来成为早期 generator-based coroutine 的关键拼块。

在 `async` / `await` 之前，`asyncio` 代码常用 `yield from` 等待子协程或 Future。

PEP 492 引入 `async` / `await` 后，现代异步代码通常不再直接写旧式 generator coroutine。但理解 `yield from`，能看清 `await` 的前史。

### 10. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/yield_from_example.py
```

这个示例展示：

- 子生成器产出的值会穿透到 caller。
- 子生成器返回值会进入外层生成器。

### 11. 小结

`yield from` 不是简单的循环缩写。

它是生成器委托语法，负责转发值、异常、关闭信号和返回值。它让生成器代码更容易重构，也为后来的 generator-based coroutine 和 `await` 语义铺了路。

<a id="exercise-10"></a>

### 练习：最后一个值去哪了？

子生成器依次 `yield 8`、`yield 9`、`return 2`。外层只做委托并打印计数。调用者用 `list` 收到什么？

对照答案：收到 `[8, 9]`。第三次推进才结束子迭代，委托表达式得到 2。若外层还想把计数放进列表，就得另写一次 `yield`，这会改变原有接口。

### 参考资料

- PEP 380: https://peps.python.org/pep-0380/
- PEP 255: https://peps.python.org/pep-0255/
- PEP 342: https://peps.python.org/pep-0342/
- PEP 492: https://peps.python.org/pep-0492/

[返回目录](#contents)

<a id="chapter-11"></a>

## 第 11 章 PEP 318：装饰器把包装放回声明处

### 1. 本章位置

PEP 318 的标题是 `Decorators for Functions and Methods`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 2.4。

装饰器让函数对象的变换出现在声明现场。本章关注两个问题：为什么变换要挪到 `def` 前面，以及装饰器语法如何映射到普通函数调用。

从这一章开始，书稿进入一组语言核心语法。它们共同关心一件事：把原本散在别处的意图，搬到读者第一眼能看到的位置。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 318 |
| Title | Decorators for Functions and Methods |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4 |

PEP 318 只引入函数和方法装饰器。类装饰器后来由 PEP 3129 加入。

### 3. 旧写法

装饰器语法前，函数变换写在函数体后面：

```python
def build(cls):
    ...

build = classmethod(build)
```

这个写法的问题：

- 变换离函数声明远。
- 函数名重复。
- 多个变换时阅读顺序不直接。
- 长函数中，读者要到末尾才发现函数对象被替换。

PEP 318 把变换移到函数声明前。

### 4. 装饰器语义

先设 `f` 和 `g` 都是接收并返回函数的装饰器。只想观察顺序时，可以让它们打印自己的名字，原样返回收到的函数。

```python
@g
@f
def func():
    pass
```

只看应用顺序，可把它展开成：

```python
def func():
    pass

func = g(f(func))
```

离 `def` 最近的 `f` 先作用，`g` 接收它的结果。两段代码的名字绑定却不同。假设全局 `func` 原来是字符串 `"old"`，两个装饰器都去读它。用 `@` 时，两次都读到旧值，最后才绑定装饰结果；手写展开时，两次都已能读到刚定义的函数。

这不是注解语法。装饰器会调用对象，并把返回值重新绑定给函数名。

### 5. 装饰器工厂

装饰器可以带参数。先用一个假设的重试工厂 `retry` 看调用关系，后面再写能运行的版本：

```python
@retry(times=3)
def fetch():
    ...
```

假设 `fetch` 是尚未装饰的原函数。同样只展开调用关系，忽略临时绑定的差别：

```python
fetch = retry(times=3)(fetch)
```

第一层调用生成装饰器，第二层调用装饰函数。

这类结构常用于权限、缓存、重试、注册、路由、测试标记等场景。

#### 第一次失败，第二次成功

先想象两个装饰器工厂。`log("outer")` 和 `retry(2)` 在定义函数时从上往下求值，取得的装饰器再从下往上应用。调用时从最外层进入。要看出差别，让第一次读取超时。

```python
from functools import wraps

def layer(name):
    print("make", name)
    def decorate(func):
        print("wrap", name)
        @wraps(func)
        def call():
            if name == "log":
                print("read")
                return func()
            try:
                return func()
            except TimeoutError:
                return func()
        return call
    return decorate

attempts = iter([False, True])

@layer("log")
@layer("retry")
def read():
    if not next(attempts):
        raise TimeoutError
    return "ok"

print(read())
```

这里用同一个工厂产生两种行为。日志包住整次业务调用，只记一次 `read`。调换两行装饰器，从头运行，日志包在重试内侧，记录两次尝试。若监控系统拿日志算业务量，差了一倍。

### 6. 语法位置

PEP 318 讨论过许多替代方案：

- 放在函数定义后。
- 放在 `def` 行中间。
- 放在参数列表后。
- 放进函数体开头。
- 使用新 block。
- 使用列表或其他括号。
- 使用新关键字。

采用的位置在 `def` 前一行。

主要理由：

- 读者在进入函数体前看到变换。
- `def name(` 仍然容易搜索。
- 多个装饰器一行一个，扫描清楚。
- 让读者分清执行 `def` 时发生的变换和调用函数时执行的语句。

### 7. 设计目标

PEP 318 的设计目标包括：

- 支持任意 callable wrapper。
- 支持 `classmethod()`、`staticmethod()`。
- 支持多个 wrapper。
- 支持带参数的 wrapper 构造。
- 不阻碍搜索函数定义。
- 不让编辑器、parser 和工具承担过高成本。

这些目标说明装饰器语法不仅在服务写作者，也在服务阅读、搜索和工具。

### 8. 工程风险

装饰器可以隐藏重要行为。

常见风险：

- 改变返回值类型。
- 捕获或改写异常。
- 隐式加权限检查、事务、缓存或重试。
- 破坏原函数的 `__name__`、`__doc__`、签名。
- 多个装饰器顺序影响行为。

写装饰器时通常要使用 `functools.wraps` 保留元数据。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/decorator_example.py
```

示例展示：

- 普通装饰器。
- 带参数的装饰器工厂。
- 装饰器堆叠。

示例中的 `type: ignore[return-value]` 来自装饰器返回类型的简化：运行时返回的是包装函数，类型标注为了保持示例短小，没有展开完整的 `ParamSpec`/`Callable` 类型表达。这不影响运行时语义。

### 10. 小结

PEP 318 把函数对象变换移到声明现场。

装饰器语义本身很普通：调用 callable，并把返回值绑定回函数名。语法争议的核心不在“能不能实现”，而在读者在哪里看到函数语义被改变。

<a id="exercise-11"></a>

### 练习：上报哪种次数？

需要按后端尝试次数计费，哪一层在外？若每次都超时，第二次失败谁处理？

对照答案：重试在外，每次调用内层记录一次。这个示例只捕获第一次失败，第二次超时传回调用者。`wraps` 保留名字，并不改变这个调用顺序；第 32 章再查签名。

### 参考资料

- PEP 318: https://peps.python.org/pep-0318/
- PEP 3129: https://peps.python.org/pep-3129/

[返回目录](#contents)

<a id="chapter-12"></a>

## 第 12 章 PEP 498：f-string 何时求值

### 1. 本章位置

PEP 498 的标题是 `Literal String Interpolation`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.6。

f-string 是现代 Python 最常用的字符串格式化方式之一。本章关注它的设计位置：它没有替代所有格式化机制，而是给高频的局部字符串构造提供更贴近表达式现场的语法。

上一章的装饰器把函数变换搬到声明现场；这一章的 f-string 把表达式搬回字符串现场。两者都在处理同一个阅读问题：相关信息离得太远，读者就要来回对照。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 498 |
| Title | Literal String Interpolation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.6 |

PEP 498 明确不移除、不弃用已有格式化方式。

### 3. 旧机制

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

### 4. 运行时表达式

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

### 5. `__format__` 协议

PEP 498 复用 `str.format()` 的格式 mini-language 和 `__format__` 协议。

```python
f"{value:#06x}"
f"{date:%Y-%m-%d}"
```

自定义对象可实现 `__format__`。

这让 f-string 接入已有格式化模型，而不只是简单字符串插值。

### 6. 表达式和格式说明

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

### 7. 转义和边界

字面量大括号要双写：

```python
f"{{value={value}}}"
```

PEP 498 的 f-string 表达式部分有一些早期限制。后来 PEP 701 继续放宽并正式化 f-string 语法。

在本章只需要记住：f-string 同时受字符串词法、Python 表达式语法和 format specifier 规则约束。

#### 同一行源码，两个失败位置

```python
record = {"count": 7}
print(f"count={record["count"]:03d}")
```

在 CPython 3.11，替换字段里复用了外层双引号，解析时就报 `SyntaxError`；3.12 按 PEP 701 的语法打印 `count=007`。把内层改成单引号，两版都能解析。再把 7 换成字符串 `"7"`，整数格式 `d` 不再适用，运行到格式化才报 `ValueError`。

若用 `"{count:03d}".format(**record)`，同样走格式化协议；`string.Template("count=$count").substitute(record)` 只替换成 7，不会自动补零。模板由用户提供时，我会限定可见字段和替换规则，不把输入拼成源码求值。

### 8. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/f_string_example.py
```

示例展示：

- 自定义 `__format__`。
- 日期格式化。
- 调试输出写法。

### 9. 适用边界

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

### 10. 小结

PEP 498 解决的是表达式和字符串模板分离带来的阅读成本。

f-string 复用 `__format__`，在运行时求值。它不是模板系统，也不适合把复杂逻辑塞进字符串。它最适合短距离、低副作用、可读性明确的字符串构造。

<a id="exercise-12"></a>

### 练习：修引号还是修数据？

3.12 上保留原引号，删掉字典里的 `count`。程序会先报告格式错吗？

对照答案：会先抛 `KeyError`。表达式必须先取到对象，才能执行它的格式化协议。若仍支持 3.11，另须修改引号。

### 参考资料

- PEP 498: https://peps.python.org/pep-0498/
- PEP 3101: https://peps.python.org/pep-3101/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 701: https://peps.python.org/pep-0701/
- PEP 387: https://peps.python.org/pep-0387/

[返回目录](#contents)

<a id="chapter-13"></a>

## 第 13 章 PEP 572：海象表达式的争议和边界

### 1. 本章位置

PEP 572 的标题是 `Assignment Expressions`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `NAME := expr`，也就是常说的海象运算符。本章关注它为什么进入 Python，以及它为什么被限制在许多语法位置之外。

上一章把表达式放进字符串现场；这一章更进一步，把名字绑定放进表达式。能力更强，争议也更大。

### 2. 资料卡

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

### 3. 动机：真实代码里的复用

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

### 4. 常见用法

#### 4.1 while 读取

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

#### 4.2 正则匹配
下面两行放在接收 `pattern` 和 `data` 的函数里：

```python
if (match := pattern.search(data)) is not None:
    return match.group(1)
```

#### 4.3 comprehension 复用

设 `items` 是输入序列，`normalize` 返回处理结果或 `None`。可先用 `items = [0, None, 1]` 和 `normalize = lambda item: item` 试试。

```python
filtered = [
    value
    for item in items
    if (value := normalize(item)) is not None
]
```

这类代码要注意复杂度。如果 comprehension 已经难读，普通循环更合适。

### 5. 限制位置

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

### 6. f-string 特例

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

### 7. 作用域

赋值表达式不创建新作用域。目标名通常绑定在当前作用域中，并遵守 `global`、`nonlocal`。

读代码时要检查：

- 绑定的名字后面是否还被使用。
- 这个名字是否污染了外层作用域。
- comprehension 中的使用是否清楚。

#### 展开时别漏掉最后一次赋值

```python
values = [" a ", " "]
words = [word for raw in values if (word := raw.strip())]
print(words, repr(word))
```

结果是 `['a']` 和 `''`。第二次调用虽然没留下列表元素，却给外层的 `word` 赋了值。展开时要先做 `word = raw.strip()`，再按真假决定是否追加。若把赋值放进成功分支，最后一次清空就丢了。普通 `for` 还会在外层留下 `raw`，这一点也不同。

若过滤、赋值和输出各自还有条件，我宁可把步骤拆开。想在 `for raw in (items := values)` 这个推导式的可迭代部分顺便命名，语法就不允许。

### 8. 适用边界

适合：

- 值要在条件和条件体中复用。
- 循环读取直到空值。
- comprehension 中一次计算用于过滤和输出。

不适合：

- 普通赋值能清楚表达。
- 表达式已经很长。
- 名字只用一次。
- 多步逻辑被压进一行。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/assignment_expression_example.py
```

示例用赋值表达式保存正则匹配结果。

### 10. 小结

PEP 572 给 Python 增加了表达式内部绑定名字的能力。

它的价值不在炫技，而在少数真实场景中减少重复计算和结构拆散。它的风险也明显：一旦用来压缩多步逻辑，可读性会快速下降。

<a id="exercise-13"></a>

### 练习：空输入的旧值

先写 `word = "old"`，把 `values` 改成空列表。执行推导式后两个变量各是什么？

对照答案：`words` 是空列表，`word` 仍为 `"old"`。一次赋值也没发生。若先前没有绑定，在模块顶层读取它将得到 `NameError`。

### 参考资料

- PEP 572: https://peps.python.org/pep-0572/
- PEP 498: https://peps.python.org/pep-0498/

[返回目录](#contents)

<a id="chapter-14"></a>

## 第 14 章 PEP 570：位置专用参数怎样保护 API

### 1. 本章位置

PEP 570 的标题是 `Python Positional-Only Parameters`。它是 Final 状态的 Standards Track PEP，目标版本是 Python 3.8。

它引入 `/`，让纯 Python 函数可以声明仅位置参数。

本章关注它的 API 含义：参数名是否应暴露给调用者。

PEP 572 给表达式增加了绑定名字的能力。PEP 570 则反过来收窄调用接口：有些参数名字只属于实现，不应该变成调用者能依赖的契约。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 570 |
| Title | Python Positional-Only Parameters |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.8 |

基本语法：

```python
def name(positional_only, /, positional_or_keyword, *, keyword_only):
    ...
```

`/` 左边的参数只能按位置传。

### 3. 历史背景

Python 早期只有位置调用。后来参数变成 positional-or-keyword。

许多 C 实现的内置函数仍保留仅位置参数语义，例如：

```text
len(obj, /)
```

但纯 Python 函数长期无法直接表达同样签名，只能借助 `*args`、`**kwargs` 手写解析。

PEP 570 将这种接口能力带回 Python 语法。

### 4. 参数名作为公共 API

普通函数：

```python
def lookup(key):
    ...
```

调用者可以写：

```python
lookup(key="name")
```

这让 `key` 成为外部可依赖的名字。以后改名可能破坏用户代码。

仅位置参数：

```python
def lookup(key, /):
    ...
```

调用者只能写：

```python
lookup("name")
```

函数作者保留了重命名参数的空间。

### 5. 三种参数区间

```python
def f(a, b, /, c, d, *, e, f):
    ...
```

| 区间 | 调用方式 |
| --- | --- |
| `a, b` | 仅位置 |
| `c, d` | 位置或关键字 |
| `e, f` | 仅关键字 |

`/` 和 `*` 一起使用，能把函数调用契约写在签名里。

#### 让同一个名字走两条路

```python
def label(name, /, **fields):
    return name, fields

print(label("card"))
print(label("card", name="source"))
```

输出是 `('card', {})` 和 `('card', {'name': 'source'})`。再单独试 `label(name="card")`：关键字进了额外字段，必需的位置实参仍然没给，抛 `TypeError`。去掉斜杠，最后一次能用，第二次反而重复赋值。代码审查时，单看第一行测试会放过这次破坏性变更。

### 6. PEP 399 和实现一致性

PEP 570 还服务纯 Python 和 C 加速模块的一致性。

PEP 399 要求标准库中新模块的 C 加速版本和纯 Python 版本尽量保持接口一致。没有 `/` 时，C 函数能拒绝关键字参数，纯 Python 版本很难用签名表达同样接口。

PEP 570 减少了这种差异。

### 7. 子类覆写

基类：

```python
class Base:
    def meth(self, arg):
        ...
```

子类：

```python
class Sub(Base):
    def meth(self, other_arg):
        ...
```

如果调用者写 `x.meth(arg=12)`，传入 `Sub` 时可能出错。

如果基类定义为：

```python
class Base:
    def meth(self, arg, /):
        ...
```

调用者无法依赖 `arg` 这个名字，子类有更多覆写空间。

### 8. 使用边界

适合：

- 参数名没有外部语义。
- 想和内置函数或 C API 行为对齐。
- 公共 API 要保留参数重命名自由。
- 子类覆写中不希望参数名进入契约。

不适合：

- 多个同类型参数容易混淆。
- 关键字调用明显提高可读性。
- 业务接口需要参数名承载领域语义。

### 9. 示例文件

运行：

```bash
.venv-3.11/bin/python pep-book/examples/positional_only_example.py
```

示例展示 `/` 左侧参数拒绝关键字调用。

### 10. 小结

PEP 570 的 `/` 不是语法装饰。

它控制参数名是否暴露给调用者。对公共 API 来说，这直接影响兼容性、子类覆写和实现一致性。

<a id="exercise-14"></a>

### 练习：把 name 改成 title

保留斜杠并更名，原来的 `label("card", name="source")` 还能用吗？能否顺便给老库补上斜杠？

对照答案：仍能用，额外字段的键不变。旧库若接受过 `label(name="card")`，直接补斜杠会破坏调用，要按第 6 章先安排迁移。

### 参考资料

- PEP 570: https://peps.python.org/pep-0570/
- PEP 399: https://peps.python.org/pep-0399/

[返回目录](#contents)

<a id="chapter-15"></a>

## 第 15 章 PEP 634/635/636：结构化模式匹配

### 1. 本章问题

前几章依次讨论了声明现场的函数变换、字符串现场的表达式、表达式内部的名字绑定、调用签名里的参数名边界。到了 `match/case`，问题从“表达式怎么写”变成“分支入口应该暴露多少数据结构”。

`match/case` 最容易被误读成 Python 版 `switch`。这个入口能帮助我们认出分支语法，却解释不了最关键的行为：`case x` 为什么什么都能匹配？

这一章先从这个反直觉点进入。结构化模式匹配不只比较一个值；它先描述数据形状，再把形状里的部分绑定成名字，最后用条件继续收窄。

### 2. 资料卡

| 字段 | PEP 634 | PEP 635 | PEP 636 |
| --- | --- | --- | --- |
| Title | Structural Pattern Matching: Specification | Structural Pattern Matching: Motivation and Rationale | Structural Pattern Matching: Tutorial |
| Status | Final | Final | Final |
| Type | Standards Track | Informational | Informational |
| Python-Version | 3.10 | 3.10 | 3.10 |

PEP 634 给规则，PEP 635 解释理由，PEP 636 提供教程式引入。今天查 `match` 的当前语义，应回到 Python 语言参考中的 match statement。

### 3. 从 case x 开始

看一段很短的代码：

```python
def echo(value):
    match value:
        case x:
            return x
```

如果把 `match` 当成 `switch`，我们会以为 `case x` 是拿 `value` 和已有变量 `x` 比较。

事实不是这样。这里的 `x` 是捕获模式：匹配成功后，当前值被绑定到名字 `x`。

所以 `case x` 能匹配任何值。它更接近：

```python
x = value
```

只看捕获分支自己有没有守卫（guard）。没有守卫的裸名捕获一定成功，只能排在最后。把下面两个版本分别交给 `compile`。其中一个即使从不调用函数，也会出错。

```python
def choose(value):
    match value:
        case captured if captured < 0:
            return "negative"
        case 0:
            return "zero"
```

`choose(0)` 先捕获 0，守卫为假，才轮到第二个分支。下面是故意写错的版本；守卫移给常量分支，已经太迟。

```python
def choose(value):
    match value:
        case captured:
            return "any"
        case 0 if value == 0:
            return "zero"
```

CPython 3.11 在 `case captured:` 报 `SyntaxError`。

接下来，凡是含 `return` 的局部 `match` 片段，都像 `echo` 一样放在函数体里，把待匹配的对象作为形参。单独列出的 `case` 还要放进 `match` 块。要接住所有剩余情况又不绑定名字，写 `_`：

```python
match value:
    case _:
        return "anything"
```

这个规则迫使我们换一种读法：`case` 不只是条件分支，它还承担拆解和命名。

### 4. 旧写法的问题：信息散在各处

假设我们处理事件：

```python
def describe(event):
    if isinstance(event, dict) and event.get("type") == "click":
        return f"click at {event['x']}, {event['y']}"
    if isinstance(event, dict) and event.get("type") == "keypress":
        return f"key {event['key']}"
    return "unknown"
```

这段代码能工作，但读者要自己拼出事件形状：它是映射，`type` 是某个值，还需要某几个键。

`match/case` 把这部分信息放到分支入口：

```python
def describe(event):
    match event:
        case {"type": "click", "x": x, "y": y}:
            return f"click at {x}, {y}"
        case {"type": "keypress", "key": key}:
            return f"key {key}"
        case _:
            return "unknown"
```

现在每个分支先说明自己要处理的数据轮廓。处理代码不用再重复取字段。

#### 用删除一个键的办法验收重构

把上面的函数依次另存为 `before`、`after`。下面只测普通字典和 `None`，以 `{"type": "click", "x": 2, "y": 3}` 为起点。

| 输入 | before | after |
| --- | --- | --- |
| 原样 | click at 2, 3 | click at 2, 3 |
| 删除 y | KeyError: 'y' | unknown |
| 加 id=4 | click at 2, 3 | click at 2, 3 |
| 换成 None | unknown | unknown |

我会在接收外部事件时单独报告坏数据。若公开接口已经承诺缺键抛错，就保留原来的字典判断和下标访问，或先校验再分流。新写法还可能接受非 `dict` 的映射，表中四例不能证明全面等价。第 30 章继续追这条缺键事件。

### 5. 三类常见误读

第一类误读：裸名字是常量。

裸名字优先是捕获。常量匹配要写得更明确：

```python
match command:
    case "quit":
        return "bye"
    case 0:
        return "zero"
```

枚举或模块常量通常使用带点名称：

```python
case Color.RED:
    ...
```

第二类误读：序列模式就是 list 匹配。

```python
match items:
    case [first, second]:
        return first, second
    case [head, *tail]:
        return head, tail
```

它表达的是序列形状，不是具体 `list` 类型。但也不能简单理解成“只要有 `__len__` 和 `__getitem__` 就行”。具体匹配对象要以语言参考的现行语义为准。PEP 634 特意排除了 `str`、`bytes`、`bytearray`，因为字符串虽然可以拆成字符序列，但多数代码不希望 `"ab"` 意外进入 `[first, second]`。

第三类误读：映射模式等于完整 schema 校验。

```python
match event:
    case {"name": name, "age": age}:
        return name, age
```

这个分支只要求关心的键存在。映射里有更多键，匹配仍然可以成功。`match/case` 是局部提取工具，不是完整数据校验工具。

### 6. 对象也有形状

类模式把结构化匹配放到普通对象上：

```python
class Point:
    __match_args__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y

match point:
    case Point(x, y):
        return x + y
```

`__match_args__` 告诉解释器，位置模式里的值对应哪些属性。对库作者来说，它相当于给匹配语法开放了一层对象形状接口。

也可以写成关键字模式：

```python
case Point(x=x, y=y):
    ...
```

学习阶段多看关键字模式会更清楚，因为它把属性来源写在明面上。

### 7. guard：形状之后的条件

有些分支只看形状还不够：

```python
match point:
    case Point(x, y) if x == y:
        return "diagonal"
```

这里先确认 `point` 能匹配 `Point(x, y)`，再检查 `x == y`。

模式回答“它长什么样”，guard 回答“取出来以后还要满足什么限制”。

### 8. 为什么不只做 switch

传统 `switch` 当然有吸引力。它语法短，学习成本低，适合按常量分支。

Python 这次没有只补一个 `switch`，因为它要处理的场景更偏结构化数据：命令、事件、AST、JSON 风格对象、协议消息。分支不只是看一个值，而是常常要顺手拆出内部字段。

`match/case` 牺牲了一部分简单性，换来的是“形状、绑定、限制”同时出现在分支入口。

### 9. 示例

文件：

```text
pep-book/examples/pattern_matching_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/pattern_matching_example.py
```

运行后重点观察：映射模式如何提前暴露事件字段，序列模式如何拆位置，类模式如何读取对象属性，guard 如何在形状匹配后继续筛选。

### 10. 小结

结构化模式匹配不是 Python 版 `switch`。

它把形状判断、名字绑定和后续条件放到分支入口。代码围绕数据结构分流时，这会让分支意图更清楚；代码只是做普通布尔判断时，`if/elif` 往往更直接。

<a id="exercise-15"></a>

### 练习：守卫能挪到下一行吗？

将捕获分支的守卫移到后一个常量分支。预测编译结果。再分别用 `{"type": "click", "y": 3}` 调用两个版本的 `describe`。如果接口承诺缺键就报错，你选哪一个？

对照答案：前一个分支变成无守卫的不可反驳分支，编译失败，与第二个条件真假无关。这个事件缺 `x`，原版下标会抛 `KeyError`，映射模式失配后得到 `unknown`。要守住旧契约，保留下标检查或显式报错。

### 参考资料

- PEP 634: https://peps.python.org/pep-0634/
- PEP 635: https://peps.python.org/pep-0635/
- PEP 636: https://peps.python.org/pep-0636/
- Python match statement: https://docs.python.org/3/reference/compound_stmts.html#the-match-statement
- 不可反驳的分支： https://docs.python.org/3.11/reference/compound_stmts.html#irrefutable-case-blocks

[返回目录](#contents)

<a id="chapter-16"></a>

## 第 16 章 PEP 654：异常组和并发失败

### 1. 本章位置

PEP 654 引入 `ExceptionGroup` 和 `except*`，目标版本是 Python 3.11。

它属于语言核心，也和并发模型关系很深。结构化并发需要同时传播多个任务失败，普通异常模型无法完整表达这种情况。

本章先追踪几次失败怎样合并、拆分和继续传播。下一章转向模块导入，换一条运行时路径来追踪。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 654 |
| Title | Exception Groups and except* |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.11 |

PEP 页面提示当前 canonical 文档在官方文档的 exception groups 和 `except*` 小节中。PEP 适合用来理解动机、限制和被拒方案。

### 3. 旧模型的限制

传统异常传播一次只能携带一个异常对象。

并发或批处理场景可能同时产生多个失败：

```text
任务 A 超时
任务 B 参数错误
任务 C 网络断开
```

只抛一个异常会丢信息。返回异常列表又绕开 `try/except`。库自定义 MultiError 能保存信息，但语言级处理能力不足。

PEP 654 把“多个无关异常一起传播”纳入异常系统。

### 4. ExceptionGroup

```python
raise ExceptionGroup(
    "batch failed",
    [
        ValueError("bad value"),
        TypeError("bad type"),
    ],
)
```

`ExceptionGroup` 包含：

| 部分 | 含义 |
| --- | --- |
| message | 组的说明 |
| exceptions | 子异常序列 |

它表达并列失败，不表达 cause/context。

### 5. BaseExceptionGroup

PEP 654 还定义 `BaseExceptionGroup`。

`ExceptionGroup` 用于包装 `Exception` 子类。涉及 `KeyboardInterrupt`、`SystemExit` 这类 `BaseException` 子类时，需要 `BaseExceptionGroup`。

多数业务代码会接触 `ExceptionGroup`。

### 6. except*

`except*` 用来按类型处理异常组里的成员。

```python
try:
    raise ExceptionGroup("eg", [ValueError("a"), TypeError("b")])
except* ValueError as group:
    print(group.exceptions)
except* TypeError as group:
    print(group.exceptions)
```

handler 收到的是一个新的 exception group，里面包含匹配到的异常。

它不是循环调用 handler，也不是把匹配异常逐个传入。

### 7. 递归匹配

异常组可以嵌套：

```python
ExceptionGroup(
    "outer",
    [
        ValueError("a"),
        ExceptionGroup("inner", [TypeError("b")]),
    ],
)
```

`except* TypeError` 会递归匹配内部 group。匹配到的部分进入 handler，没匹配到的部分继续传播。

这保留了错误树结构。

#### 剪去一片叶子

```python
try:
    try:
        raise ExceptionGroup("job", [
            ValueError("bad id"),
            ExceptionGroup("io", [OSError("disk"), ValueError("bad path")])
        ])
    except* ValueError as matched:
        print(repr(matched))
except ExceptionGroup as rest:
    print(repr(rest))
```

把输出画成两棵树。匹配到的两片叶子分属两个层级。若只数 `len(matched.exceptions)`，恰巧也得到 2，容易误以为分组被摊平了。

```text
匹配：job → ValueError("bad id")
          → io → ValueError("bad path")
剩余：job → io → OSError("disk")
```

去掉外层捕获，剩余的组会继续传播。这里没有调度任务。`TaskGroup` 在一个任务发生非取消异常时通常会取消同伴；哪些任务来得及失败是另一个问题，不能按提交数量预言叶子数。

### 8. 禁止混用 except 和 except*

同一个 `try` 中不能同时写 `except` 和 `except*`。

```python
try:
    ...
except ValueError:
    ...
except* TypeError:
    ...
```

这是语法错误。

要同时处理单个异常和异常组，可以用嵌套 `try` 结构。

### 9. 控制流限制

看跳转的落点。若循环包着 `try`，在 `except*` 子句中用 `break` 或 `continue` 跳回外面的循环，会在编译时得到 `SyntaxError`。用 `return` 直接退出所在函数也一样，否则其余匹配组可能失去处理机会。

反过来，下面的循环整个缩进在子句内，两次跳转都留在子句里：

```python
try:
    raise ExceptionGroup("batch", [ValueError()])
except* ValueError:
    for attempt in range(2):
        if attempt == 0:
            continue
        break
```

### 10. 和 asyncio.TaskGroup

Python 3.11 的 `asyncio.TaskGroup` 会等待任务结束，通常把非取消异常组成 `ExceptionGroup` 或 `BaseExceptionGroup` 抛出。`KeyboardInterrupt` 和 `SystemExit` 例外：取消其余任务并等它们结束后，重新抛出原异常。

调用者可以写：

```python
try:
    ...
except* TimeoutError as group:
    ...
except* OSError as group:
    ...
```

这让并发失败回到语言异常机制中。

### 11. 示例

文件：

```text
pep-book/examples/exception_group_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/exception_group_example.py
```

Python 3.11+ 会执行 `ExceptionGroup` 和 `except*` 示例。更低版本只输出版本提示。

### 12. 工程结论

适合使用 exception group 的场景：

```text
结构化并发、批量连接、批量校验、多个独立操作的聚合失败。
```

不适合的场景：

```text
普通单点业务错误。
为了少写分支而把不同层级错误塞进一个组。
需要立即恢复某个具体操作上下文的错误。
```

评审时重点看 handler 是否按组处理，以及未匹配异常是否有清晰传播路径。

<a id="exercise-16"></a>

### 练习：两个坏路径

把 `OSError` 换成第二个路径错误 `ValueError`。外层会打印空组吗？

对照答案：不会。三个叶子都被处理，没有剩余异常。匹配组的直接孩子仍只有两个，内层 `io` 有两个叶子。

### 参考资料

- PEP 654: https://peps.python.org/pep-0654/
- Python exception groups: https://docs.python.org/3/library/exceptions.html#exception-groups
- Python except clause: https://docs.python.org/3/reference/compound_stmts.html#except-clause

[返回目录](#contents)

# 第三部分：模块、导入与运行时

先跟着一个插件进包：换掉程序入口，添一个空文件，再故意中断初始化。弄清 Python 记住了哪些对象之后，换到异步任务和线程里，看同一个名字能指向几份状态。字符串和 GIL 两章则把镜头转向 CPython 为这些抽象付出的代价。可以把同一个实验做两遍。第一次在原进程里重试，第二次重启解释器。不一样的输出，常常比一次成功的导入更能说明问题。

<a id="chapter-17"></a>

## 第 17 章 PEP 302：import hook 的旧入口

### 1. 本章位置

模块不在磁盘上，能不能直接 `import`？试着让一个查找器只认一个名字。PEP 302 在 Python 2.3 引入的钩子如今仍能看到，接口则已换成 `find_spec()` 等新写法。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 302 |
| Title | New Import Hooks |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.3 |

PEP 页面提示：语言参考和 `importlib` 文档现在取代 PEP 302 的当前说明。

### 3. 旧方案

PEP 302 之前，定制 import 常见方式是替换内置 `__import__`。

这个入口过大：

```text
要处理 sys.modules
要处理包和子模块
要处理路径搜索
要处理内置模块和冻结模块
要保持错误语义
```

很多扩展需求只想改变模块查找或加载的一小段，却被迫接管整个导入函数。

### 4. finder 和 loader

PEP 302 拆出两个角色：

| 角色 | 责任 |
| --- | --- |
| finder | 判断能否找到模块 |
| loader | 创建或加载模块 |

原始协议中，finder 暴露 `find_module()`，loader 暴露 `load_module()`。

现代协议中，finder 通常实现 `find_spec()`，loader 实现 `create_module()` 和 `exec_module()`。

接口名字变了，分工仍在。

### 5. sys.meta_path

`sys.meta_path` 是 meta hook 列表。

普通导入先查 `sys.modules`。已有完整模块就复用；值为 `None` 时抛出 `ModuleNotFoundError`；没有这个键，才按顺序询问 `sys.meta_path` 上的查找器。假设已创建 `finder`，这样把它排在最前：

```python
import sys

sys.meta_path.insert(0, finder)
```

meta hook 可以在常规 `sys.path` 搜索前处理模块导入。

这适合内存模块、远程模块、插件系统、打包器和测试隔离。

### 6. sys.path_hooks

`sys.path_hooks` 面向路径项。

一个 `sys.path` 项可能是目录，也可能是 zip 文件或自定义标记。path hook 根据路径项返回 importer。

结果会缓存到：

```python
sys.path_importer_cache
```

这里缓存的是路径项对应的查找器或 `None`，不是 `sys.modules` 里的模块对象。

### 7. 包和 __path__

导入子模块时，finder 会收到包的 `__path__`。

这让包可以控制自己的子模块搜索位置。后来的 namespace package、zipimport、插件包机制都和这条线有关。

理解 `__path__` 后，很多包级导入行为会清楚很多：包不仅是目录，也是一组可供导入系统继续搜索的位置。

### 8. 现代写法

新代码应使用 `importlib`：

```python
import importlib.abc
import importlib.util

class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        ...
```

找到目标模块且已准备好 `loader` 时，把 `find_spec` 方法体内的省略号换成这一行，返回 `ModuleSpec`。若不负责这个名字，返回 `None` 让其他查找器接手：

```python
return importlib.util.spec_from_loader(fullname, loader)
```

loader 负责执行模块：

```python
class Loader(importlib.abc.Loader):
    def exec_module(self, module):
        module.answer = 42
```

### 9. 第二次查询去哪了？

在一次全新的进程里，让 `MemoryFinder` 只为 `pep302_virtual` 打印查询，并为它返回内存加载器。其余名字返回 `None`，让下一位查找器接手。运行本章的脚本，记下 `find` 的行数。

第一次没有缓存，导入系统依次询问 `sys.meta_path` 上的查找器。内存查找器给出规格，导入系统据此创建、登记并执行模块。第二次输出 `cached True`，没有第二行 `find`。这次连查找器都没问。

只有走到基于路径的查找器时，才需要看搜索目录。顶层模块通常查 `sys.path`，子模块查父包的 `__path__`。第 18 章会换一个程序入口，让这个区别显形。脚本在 `finally` 里撤下自定义查找器并清除示例模块，不把一次实验带到下一次。

### 10. 示例

文件：

```text
pep-book/examples/import_hook_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/import_hook_example.py
```

示例注册一个 meta path finder，从内存中提供 `pep302_virtual` 模块。

### 11. 工程结论

import hook 是基础设施工具。

适合：

```text
插件加载、打包工具、测试替身和代码生成。导入钩子管不到已经拿到的模块引用，不能单靠它隔离不受信任的代码。
```

不适合：

```text
隐藏普通依赖、绕过项目结构、在 import 阶段执行业务流程。
```

import hook 改动的是解释器查找模块的路径。它的调试成本高，应该靠清晰边界和小范围使用来控制风险。

<a id="exercise-17"></a>

### 练习：只撤查找器

第一次导入成功后撤下查找器，保留缓存。第二次导入会失败吗？再把缓存条目设成 `None` 呢？

对照答案：完整模块仍在缓存时导入成功。显式的 `None` 会让导入报 `ModuleNotFoundError`，与删除键、重新开始搜索不同。只在独立进程试验。

### 参考资料

- PEP 302: https://peps.python.org/pep-0302/
- Python import system: https://docs.python.org/3/reference/import.html
- Python importlib: https://docs.python.org/3/library/importlib.html
- 模块缓存： https://docs.python.org/3.11/reference/import.html#the-module-cache

[返回目录](#contents)

<a id="chapter-18"></a>

## 第 18 章 PEP 328：绝对导入与相对导入

### 1. 本章位置

同一个 `foo`，是顶层模块还是包内邻居？PEP 328 用点号标出后者，也顺带解决了长导入的排版问题。

| 问题 | 方案 |
| --- | --- |
| 长导入难换行 | 允许括号分组 |
| 包内导入有歧义 | 默认绝对导入，显式点号相对导入 |

本章关注第二个问题，因为它直接影响包结构和重构。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 328 |
| Title | Imports: Multi-Line and Absolute/Relative |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.4, 2.5, 2.6 |

括号导入在 Python 2.4 加入。absolute import 通过 Python 2.5、2.6 迁移，Python 3 中成为默认心智模型。

### 3. 括号导入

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

### 4. 歧义来源

Python 2.4 及更早版本中，在 package 内写：

```python
import foo
```

读者不能直接判断它指向顶层 `foo`，还是当前 package 内的 `foo`。

项目增长后，本地模块可能和标准库或第三方包同名。导入语句变成隐式搜索策略。

PEP 328 选择让裸 `import foo` 指向绝对导入。

### 5. 绝对导入

现代规则下：

```python
import foo
```

这里的 `foo` 从顶层名字开始解析。只有进入基于路径的查找步骤时才看 `sys.path`。内置模块 `sys` 和上一章的内存模块 `pep302_virtual` 都能用绝对导入，却不需要在目录中找到对应文件。

这让跨包依赖更清楚，也降低内部模块遮蔽外部模块的风险。

### 6. 显式相对导入

下面假设当前包有提供 `normalize` 的 `helpers` 模块，上一级包有提供 `registry` 的 `core` 模块：

```python
from .helpers import normalize
from ..core import registry
```

点号数量表达相对层级。

这种写法牺牲一点简洁度，换来导入边界可见。

### 7. 为什么保留相对导入

大型包内部会重构。若所有内部依赖都写完整绝对路径，移动子包时要改大量 import。

相对导入表达的是“同一个包内部的关系”。

它也能避免内部模块名和外部包名冲突。

### 8. `__name__` 和 `-m`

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

### 9. 团队规则

可采用一组简单规则：

```text
跨顶层包：absolute import。
同一 package 内部：explicit relative import。
包内模块运行：python -m package.module。
避免依赖当前工作目录碰巧可导入。
```

这些规则让重构成本更可控。

### 10. 自己运行两个入口

```bash
.venv-3.11/bin/python pep-book/examples/relative_import_example.py
```

脚本在 `pep-book/examples` 启动两个 CPython 3.11 子进程。各自执行 `pep_328_demo/app.py`，在 `from .helpers import format_title` 前记录现场。

| 入口 | __name__ | __package__ | 搜索路径首项 |
| --- | --- | --- | --- |
| 文件 | __main__ | None | pep_328_demo 目录 |
| -m pep_328_demo.app | __main__ | pep_328_demo | examples 目录 |

文件入口报 `ImportError`，连相对导入的起点都不知道。模块入口能打印 PEP 328 的标题。两次 `__name__` 完全一样，只看它会把线索丢掉。还可以看 `__spec__.parent`，但按文件运行时 `__spec__` 本身可能就是 `None`。

### 11. 工程结论

PEP 328 的长期影响是把导入边界写进语法。

裸 `import` 面向顶层。点号面向包内关系。

当代码库进入多包、多服务或插件结构后，这条规则能减少命名冲突和重构误伤。

绝对/相对导入解决“名字从哪里开始找”。下一章的 namespace package 会继续讨论：一个 package 可以由哪些搜索位置共同组成。

<a id="exercise-18"></a>

### 练习：换个工作目录

从包目录内部执行 `python -m pep_328_demo.app`，项目没安装，父目录也不在搜索路径上。还能工作吗？

对照答案：找不到顶层包，失败会比相对导入更早。回到包含包的目录，或按第 41 章把项目安装到正在使用的环境。

### 参考资料

- PEP 328: https://peps.python.org/pep-0328/
- Python import system: https://docs.python.org/3/reference/import.html

[返回目录](#contents)

<a id="chapter-19"></a>

## 第 19 章 PEP 420：namespace package 怎样拆开包

### 1. 本章位置

两个项目都想提供 `acme.plugins` 下的模块，谁来放 `__init__.py`？PEP 420 允许它们各自提供一部分，称为一个 portion。导入时，这些分散的目录可以共同组成一个命名空间包。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 420 |
| Title | Implicit Namespace Packages |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

PEP 420 建立在 PEP 302 import hook 基础上，并影响后续 `importlib` 设计。

### 3. 术语

| 术语 | 含义 |
| --- | --- |
| regular package | 有 `__init__.py` 的传统 package |
| namespace package | 由导入系统隐式创建的 package |
| portion | namespace package 的一个组成目录或资源 |
| distribution | 可单独安装的一组模块 |

namespace package 的重点是 portion 可以分布在不同位置。

### 4. 旧方案

PEP 420 之前，常见方式是在包的 `__init__.py` 中调用 `pkgutil.extend_path()`：

```python
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
```

早期 setuptools 还提供过 `pkg_resources.declare_namespace()`。

这些方案都需要在 `__init__.py` 中执行代码。多个 distribution 共同提供同一个 namespace 时，`__init__.py` 文件会变成冲突点。

### 5. PEP 420 的方案

namespace package 不包含 `__init__.py`。

导入系统扫描 parent path 时：

```text
找到 foo/__init__.py -> regular package
找到 foo.py 或扩展模块 -> module
找到 foo/ 目录但无 __init__.py -> 记录 portion，继续扫描
扫描结束后若记录到 portion -> 创建 namespace package
```

这种设计把 namespace package 的构造交给 import machinery。

### 6. __path__

namespace package 有 `__path__`。

它由导入系统维护。先按第 8 节搭好两个项目，在没有任何 `__init__.py` 的情况下试：

```python
import acme.plugins

print(acme.plugins.__path__)
```

多个 portion 会共同出现在这个路径里。

### 7. 动态路径计算

PEP 420 要求 namespace package 的 `__path__` 能响应 parent path 的变化。

再建一个同样没有初始化文件的 `project3/acme/plugins/gamma.py`。在三个项目的共同父目录启动解释器，按上例导入前两个插件所在的包，先执行 `import sys`：

```python
sys.path.append("project3")
import acme.plugins.gamma
```

当新的 parent path 出现时，导入系统需要能发现新的 portion。

实现可以缓存，但必须检测 parent path 是否变化。

### 8. 和 regular package 的差异

| 项目 | regular package | namespace package |
| --- | --- | --- |
| `__init__.py` | 有 | 没有 |
| portion | 单一目录层级 | 可来自多个位置 |
| `__file__` | 通常指向初始化文件 | 没有对应的单个源文件；属性可能不存在，也可能为 `None` |
| 初始化代码 | 可写在 `__init__.py` | 不存在 |
| `__path__` | 包目录 | 导入系统维护的路径集合 |

namespace package 一旦创建，在 Python 层仍是 package，可以继续导入子模块。

#### 一份空文件让插件消失了

搭两个目录。`project1/acme/plugins/alpha.py` 和 `project2/acme/plugins/beta.py` 各放一个插件，起初没有任何 `__init__.py`。把两个项目根加入搜索路径，分别按正序、逆序启动新进程。

| project1/acme 的变化 | 先查谁 | plugins 路径数 | 找到的名字 |
| --- | --- | --- | --- |
| 无 | 任一 | 2 | alpha、beta |
| 新增空的 __init__.py | project1 | 1 | alpha |
| 保留这个文件 | project2 | 1 | alpha |

最后一行最值得查。查找器先把 project2 的目录记作候选，继续走，直到 project1 出现一个常规包。于是它选择常规包，先记下的目录没有参与合并。只在同一个进程里交换路径，可能看到第 17 章留下的旧缓存。

### 9. 打包含义

PEP 420 对打包影响很大。

多个 distribution 可以共同提供：

```text
acme.auth
acme.payment
acme.analytics
```

它们共享 `acme` 这个 namespace，但不需要争抢 `acme/__init__.py`。

这特别适合插件生态和组织级命名空间。

### 10. 示例

文件：

```text
pep-book/examples/namespace_package_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/namespace_package_example.py
```

脚本会打印 `acme` 是否有 `__file__` 及其值。在 CPython 3.11 中，命名空间包可以打印 `True None`。要找组成目录，看 `__path__`；再用 `find_spec` 判断两个模块是否都可见。

### 11. 工程结论

namespace package 适合多个独立发布单元共享命名空间。

不适合：

```text
普通业务包
需要包初始化代码的 package
靠省略 __init__.py 让结构看起来更短
```

使用 namespace package 时，应明确它服务于“分布式所有权”。

<a id="exercise-19"></a>

### 练习：文件放到另一边

删掉 project1 的标记，只在 `project2/acme` 下加 `__init__.py`。新进程先查 project1，会找到谁？

对照答案：只找到 beta。先遇到的候选目录不能阻止后面的常规包胜出。这里假设包初始化代码没有自行扩展搜索路径。

### 参考资料

- PEP 420: https://peps.python.org/pep-0420/
- Python import system: https://docs.python.org/3/reference/import.html

[返回目录](#contents)

<a id="chapter-20"></a>

## 第 20 章 PEP 451：ModuleSpec 让导入过程有了对象

### 1. 本章位置

查找器找到了模块，加载器怎么知道该从哪里读、它是不是包？PEP 451 在 Python 3.4 引入 `ModuleSpec`，把这份导入信息交给一个对象携带。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 451 |
| Title | A ModuleSpec Type for the Import System |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.4 |

现代 `importlib` 代码基本围绕 spec、finder、loader 协作。

### 3. PEP 302 后的问题

PEP 302 把导入系统拆成 finder 和 loader。

但模块相关信息分散在多处：

```text
loader 持有部分加载信息
模块对象上有 __loader__、__file__、__path__
finder 和 loader 之间靠约定传递状态
```

PEP 451 引入 `ModuleSpec`，让 finder 返回一个完整导入描述。

### 4. ModuleSpec 包含什么

常见字段：

| 字段 | 含义 |
| --- | --- |
| `name` | 模块全名 |
| `loader` | 加载器 |
| `origin` | 模块来源 |
| `submodule_search_locations` | package 的子模块搜索位置 |
| `has_location` | 是否有可定位资源 |
| `cached` | 字节码缓存位置 |

查看：

```python
import importlib.util

spec = importlib.util.find_spec("json")
print(spec.name, spec.origin)
```

### 5. origin

PEP 451 将 origin 作为显式概念。

origin 描述模块来自哪里：

```text
built-in
frozen
文件路径
自定义 loader 解释的资源
```

它不必等同于文件系统路径。

### 6. location 语义

PEP 451 讨论的 location 是更具体的可定位资源；在 `ModuleSpec` 上，常见的判断入口是 `has_location` 以及相关的 `origin`、`cached` 等字段。

源码模块通常有文件路径，所以有 location。内置模块没有普通文件路径，但仍有 origin。

这个区分让 import 系统不再把 `__file__` 当万能来源字段。

### 7. __spec__

在解释器里先执行 `import json as module`。查看这个模块的导入信息：

```python
module.__spec__
```

这让运行时可以追踪导入计划。

调试时可以检查：

```python
module.__spec__.origin
module.__spec__.loader
module.__spec__.submodule_search_locations
```

### 8. create_module 和 exec_module

现代加载器的两个方法如下。这里列的是方法签名，不是独立的函数调用：

```python
create_module(spec)
exec_module(module)
```

创建模块对象和执行模块代码被拆开。

这比旧 `load_module()` 更容易维护，因为 import machinery 可以统一设置模块属性和缓存行为。

#### 一次没能完成的导入

假想你的插件在导入时要先装载字典，然后读一份损坏的配置。修好配置再试，字典需要重新装载吗？本章脚本用内存模块代替插件和字典，第一次故意让插件初始化失败。

```text
查找 broken → spec → 创建对象 → 先登记 broken
  → 执行 broken → 导入 virtual → 登记、执行成功
               → 抛 RuntimeError
  → 移除 broken；保留 virtual
```

看 `exec_module` 开头的两行 `registered True`，它们说明在执行模块代码前，模块已经能用自己的名字找到自己。随后 `after failure False True` 按顺序查 `pep451_broken` 和 `pep451_virtual`。普通首次导入失败，撤掉的是失败模块的缓存项。依赖已经成功，甚至可能做过文件写入，导入系统不会替你撤销。

如果字典反过来导入插件，它能拿到登记过的对象，却未必读得到插件稍后才定义的属性。面对“部分初始化”错误，我会先画出定义和读取的先后，再决定是否把共享定义移到第三个模块。

### 9. package 和 namespace package

包的 spec 用下面这个字段记录搜索位置。可接着查看 `module.__spec__.submodule_search_locations`：

```python
submodule_search_locations
```

regular package、namespace package、自定义 package loader 都可以通过它描述子模块搜索位置。

这把 PEP 420 的 namespace package 和 PEP 302 的 hook 机制放进同一套对象模型。

### 10. 示例

文件：

```text
pep-book/examples/modulespec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/modulespec_example.py
```

示例展示 `find_spec()` 和用 spec 创建内存模块。

### 11. 工程结论

写普通应用时，不需要频繁操作 `ModuleSpec`。

遇到这些场景时要理解它：

```text
自定义 import hook
插件加载器
调试模块来源
处理 namespace package
分析打包工具行为
```

`ModuleSpec` 是 import 系统的计划对象。它让模块导入从隐式约定转向结构化数据。

<a id="exercise-20"></a>

### 练习：只重试失败的模块

同一进程、尚未执行脚本的最终清理时，再导入一次损坏的插件。哪个模块会再次执行？

对照答案：插件要重建，仍会报错；已成功的字典命中缓存。若主动重载、清理缓存或启动另一个进程，这个预测就不再适用。

### 参考资料

- PEP 451: https://peps.python.org/pep-0451/
- Python ModuleSpec: https://docs.python.org/3/library/importlib.html#importlib.machinery.ModuleSpec
- Python import system: https://docs.python.org/3/reference/import.html
- 加载与失败清理： https://docs.python.org/3.11/reference/import.html#loading

[返回目录](#contents)

<a id="chapter-21"></a>

## 第 21 章 PEP 393：灵活字符串表示

### 1. 本章问题

很多 Python 程序把字符串当成“字符序列”，这在语言层是对的。但解释器必须回答一个更具体的问题：这些字符在内存里到底用几个字节存？

PEP 393 改变了 CPython 存储 Unicode 字符串的方式，Python 层仍然操作同一种 `str`。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 393 |
| Title | Flexible String Representation |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

这是一篇理解 CPython 内存模型和 C API 的重要 PEP。

### 3. 背景

Unicode 字符范围很大。

如果每个字符都按 4 字节存储，ASCII-heavy 程序会浪费大量内存。

如果按 1 或 2 字节存储，又无法覆盖所有码点。

早期 narrow/wide build 让不同 Python 构建在内部表示上产生差异。PEP 393 通过按内容选择表示来统一模型。

### 4. 核心思路

字符串对象根据最大字符选择内部宽度：

| 字符范围 | 存储宽度 |
| --- | --- |
| ASCII | 1 字节 |
| Latin-1 非 ASCII | 1 字节 |
| BMP 中超出 Latin-1 的字符 | 2 字节 |
| 非 BMP 字符 | 4 字节 |

Python 层仍看到统一的 `str`。

### 5. 结构层级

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

### 6. compact unicode object

创建时知道长度和最大字符的字符串，可以使用 compact 布局。

字符数据紧跟对象头，减少额外指针和分配。

ASCII 字符串路径更短。Python 程序里大量标识符、属性名、模块名都能受益。

### 7. legacy object

以下是 PEP 393 当年的过渡设计。CPython 3.12 按 PEP 623 移除了 `wstr` 等兼容字段，不能照这段历史推断新版布局。

某些对象创建时未提供最大字符，先使用 `wstr`，之后在 `PyUnicode_READY` 时准备标准内部表示。

这体现了 PEP 的迁移策略：内部结构更新，但不能一次切断扩展生态。

### 8. UTF-8 表示

与 C 库交互经常需要 UTF-8。

PEP 393 鼓励以 UTF-8 作为向 C 代码暴露字符串的推荐方式。

字符串可按需计算 UTF-8 并缓存，避免所有字符串提前承担成本。

### 9. Python 层观察

Python 代码可以用 `sys.getsizeof()` 观察差异：

```python
import sys

for text in ["abc", "é", "汉", "🐍"]:
    print(len(text), sys.getsizeof(text))
```

具体数字依赖版本和平台。结论不要建立在某个固定字节数上。

#### 一行文本，三种长度

```python
import sys

for sample in ("AA", "éé", "汉字", "A😀"):
    print(sample, len(sample), len(sample.encode()), sys.getsizeof(sample))
```

`len` 数的是 Unicode 码点，这里都是 2。一个看起来像 é 的组合序列 `"e\u0301"` 也占两个码点。这四个样本的 UTF-8 字节数依次是 2、4、6、5。最后一行明明比汉字少一个编码字节，CPython 的内部表示却要容纳那个高码点，连旁边的 A 也使用较宽的单元。对象头、对齐、是否为纯 ASCII 都会影响最后一列。换解释器或版本，不要把某次量出的字节数当作协议。

### 10. 示例

文件：

```text
pep-book/examples/unicode_representation_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/unicode_representation_example.py
```

示例输出不同字符串的长度、最大码点和对象大小。

### 11. 工程结论

普通 Python 代码应遵守：

```text
码点数不等于编码后的字节数
I/O 边界显式 encode/decode
内存问题用真实数据测量
C 扩展使用现代 Unicode API
```

PEP 393 的设计让 Python 层保持简单，把表示选择留给运行时。

<a id="exercise-21"></a>

### 练习：把表情移到开头

改成 `"😀A"`，能靠调整顺序减少这段 UTF-8 的长度或最大码点吗？

对照答案：两者都不变。若要估传输量应当按指定编码测字节，若要估对象开销应在目标解释器测量。

### 参考资料

- PEP 393: https://peps.python.org/pep-0393/
- Python Unicode C API: https://docs.python.org/3/c-api/unicode.html
- PEP 623: https://peps.python.org/pep-0623/

[返回目录](#contents)

<a id="chapter-22"></a>

## 第 22 章 PEP 492：async 和 await 成为语法

### 1. 本章问题

在 PEP 492 之前，Python 已经能用 generator 表达暂停和恢复。但同一个 `def` 既可能在生产数据，也可能在参与异步调度，读者和工具都要猜语义。

PEP 492 给原生协程引入了独立语法。要看出它和普通生成器的区别，先观察调用时拿到的对象。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 492 |
| Title | Coroutines with async and await syntax |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.5 |

`async`、`await` 在 Python 3.5、3.6 仍保留迁移空间，到 Python 3.7 成为正式关键字。

### 3. 背景

PEP 342 和 PEP 380 让 generator 可以参与协作式调度。

但 generator 有双重身份：

```text
可以产出序列
也可以作为 coroutine 使用
```

这让阅读和工具分析都变复杂。PEP 492 引入 native coroutine，让异步代码有独立语法标记。

### 4. async def

本章先看函数体里没有 `yield` 的 `async def`。加上 `yield`，调用结果就换成第 23 章的异步生成器。

```python
async def fetch():
    return 42
```

调用 `fetch()` 不执行函数体，而是返回 coroutine object。

coroutine object 需要被 `await`，或交给事件循环运行。

这里要区分三层对象：

```text
coroutine object：调用协程函数得到的待推进计算
Task：包装协程、在事件循环中驱动它执行的任务对象
Future：表示将来完成的结果容器
```

调用协程函数只创建对象。要把它作为独立任务安排执行，可以用 `asyncio.create_task()`，也可以在任务组里用 `group.create_task()`。直接 `await` 则沿当前任务继续执行。

### 5. await

下面这一行放在 `async def main():` 的函数体内，沿用前面的 `fetch`。在普通脚本里，导入 `asyncio` 后用 `asyncio.run(main())` 启动。

```python
value = await fetch()
```

`await` 等待可等待对象完成并取得结果；需要等待时才可能把执行权交回调度器。

PEP 492 接受的 awaitable 包括：

```text
native coroutine object
types.coroutine() 标记的 generator-based coroutine
__await__() 返回迭代器的对象
```

这样新旧 asyncio 代码可以迁移共存。

#### 三声招呼的先后

事件循环负责在任务之间安排执行。下面只给它一个机会切换，猜猜谁先打印名字。

```python
import asyncio

async def greet(name):
    print(name)

async def main():
    pending = greet("scheduled")
    print("created")
    task = asyncio.create_task(pending)
    await greet("direct")
    print("waiting")
    await task

asyncio.run(main())
```

CPython 3.11 的默认任务工厂下，输出 `created → direct → waiting → scheduled`。直接等待的协程没有需要挂起的操作，控制权没回到事件循环。把 `await asyncio.sleep(0)` 放在创建任务之后，先给调度器机会，次序会变。3.12 起若主动选择立即执行的任务工厂，协程甚至能在创建任务时开始，不能把上面这个次序写成 `async def` 的保证。

### 6. types.coroutine

`types.coroutine()` 用来标记 generator-based coroutine。

它不会把函数变成 native coroutine，而是设置兼容标记。

这为 `async def` 刚引入时的生态迁移提供桥。

### 7. async with

下面是 `async def` 内的局部片段，`resource` 须是异步上下文管理器：

```python
async with resource:
    ...
```

协议：

```text
__aenter__
__aexit__
```

这让进入和退出资源时都可以 await。

### 8. async for

同样放进 `async def`，`stream` 须是异步可迭代对象，例如第 23 章的 `ticker(3)`：

```python
async for item in stream:
    ...
```

协议：

```text
__aiter__
__anext__
```

它适合网络流、异步队列、分页接口等场景。

### 9. RuntimeWarning

在 CPython 中，原生协程对象若从未启动也没有显式关闭就被回收，通常会触发 `RuntimeWarning`。

这用于捕获常见错误：

```python
fetch()
```

这行只创建 coroutine object，没有执行异步逻辑。

### 10. StopIteration

PEP 492 规定 `StopIteration` 不直接从 coroutine 中传播出来，会变成 `RuntimeError`。

这避免迭代控制异常污染 coroutine 语义。

### 11. 示例

文件：

```text
pep-book/examples/async_await_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_await_example.py
```

示例用 `asyncio.gather()` 并发等待两个 coroutine。

`gather()` 的返回结果按传入 awaitable 的顺序排列，不按完成先后排序。这个细节会影响日志和调试时对输出的判断。

### 12. 工程结论

`async/await` 适合 I/O 并发。

使用时要记住：

```text
async 不会让 CPU 计算自动并行
调用不带 yield 的 async def 得到 coroutine object
异步 API 会向调用链上传染
忘记 await 是实际 bug
```

PEP 492 的意义是把异步边界写进语法。

<a id="exercise-22"></a>

### 练习：多写一个 await

只把 `await greet("direct")` 连写两遍，能保证已调度任务在第二遍前开始吗？

对照答案：不能。这两次直接等待都可以同步结束。若下一步依赖另一个任务的结果，应等待那个任务本身。

### 参考资料

- PEP 492: https://peps.python.org/pep-0492/
- Python asyncio tasks: https://docs.python.org/3/library/asyncio-task.html
- 立即执行工厂： https://docs.python.org/3.12/library/asyncio-task.html#eager-task-factory

[返回目录](#contents)

<a id="chapter-23"></a>

## 第 23 章 PEP 525/530：异步生成器与异步推导式

### 1. 本章问题

PEP 492 已经提供了 `async for`，消费异步数据有了现成语法。可只想依次交出三条记录时，生产者还得自己管理迭代状态。PEP 525 让它能用 `yield` 逐条交付，PEP 530 则把异步迭代带进推导式。

### 2. 资料卡

| 字段 | PEP 525 | PEP 530 |
| --- | --- | --- |
| Title | Asynchronous Generators | Asynchronous Comprehensions |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Python-Version | 3.6 | 3.6 |

两份 PEP 都由 Yury Selivanov 编写，目标版本都是 Python 3.6。

### 3. PEP 525 的动机

异步迭代协议需要：

```text
__aiter__
__anext__
```

先看协议骨架，用来认方法名，不要拿它跑循环。这里的 `...` 不会结束迭代，每次等待 `__anext__()` 的结果都是 `None`，永远不会抛 `StopAsyncIteration`。

```python
class Source:
    def __aiter__(self):
        return self

    async def __anext__(self):
        ...
```

这对简单数据流太重。同步代码可以用 generator 简化生产者，异步代码也需要同类能力。

### 4. async generator

```python
async def ticker(limit):
    for i in range(limit):
        yield i
```

`async def` 中出现 `yield`，函数成为 asynchronous generator function。

调用后返回 asynchronous generator object：

```python
agen = ticker(3)
```

在 `async def` 的函数体里接着写，传入刚才的 `agen`，用 `async for` 消费这三项：

```python
async for item in agen:
    ...
```

### 5. 协议

async generator object 支持：

| 成员 | 含义 |
| --- | --- |
| `__aiter__()` | 返回自身 |
| `__anext__()` | 返回可等待对象，等待它才推进一次迭代 |
| `asend(value)` | 等待返回对象，送入值并推进 |
| `athrow(exc)` | 等待返回对象，在暂停处注入异常 |
| `aclose()` | 等待返回对象，完成异步关闭 |

这些方法让 async generator 对齐同步 generator 的能力，同时适配 `await`。

### 6. return 限制

async generator 中不能写非空 `return`。

```python
async def bad():
    yield 1
    return 2
```

这是语法错误。

异步数据产出由 `yield` 表达，结束由 `StopAsyncIteration` 表达。

### 7. 清理与关闭

下面是异步生成器 `async def produce(item, cleanup):` 的函数体，`cleanup()` 返回可等待对象：

```python
try:
    yield item
finally:
    await cleanup()
```

清理逻辑可能需要 `await`。PEP 525 提供 `aclose()`，并让 event loop 可以通过 asyncgen hooks 和 `shutdown_asyncgens()` 管理未关闭生成器。

这些机制提供了清理入口。它们没有规定 `break` 必须立刻关掉生成器。

#### 只读第一条记录（`aclosing` 需要 Python 3.10+）

```python
import asyncio
from contextlib import aclosing

async def rows():
    try:
        yield "first"
        yield "second"
    finally:
        await asyncio.sleep(0)
        print("closed")

async def main():
    stream = rows()
    async for row in stream:
        break
    print("after break")
    await stream.aclose()
    async with aclosing(rows()) as stream:
        async for row in stream:
            break
    print("after block")

asyncio.run(main())
```

输出 `after break → closed → closed → after block`。第一次我们保留着引用，跳出循环并没有等待清理。第二次把所有权交给异步上下文管理器；它退出时会等待 `aclose`。如果下一步要删除正在读的临时文件，我会选第二种，免得调用者漏写关闭。

### 8. 没有 async yield from

PEP 525 没有引入异步版 `yield from`。

组合写法：

```python
async def forward(source):
    async for item in source:
        yield item
```

这避免给 async generator 增加一套复杂委托协议。

### 9. PEP 530 的动机

先取 `values = [1, 2]`，用同步推导式留下正数：

```python
[x for x in values if x > 0]
```

异步版本假定 `stream` 是个可调用对象，调用后返回能异步迭代的数值流：

```python
async def collect(stream):
    return [x async for x in stream() if x > 0]
```

PEP 530 把 `async for` 带进 list、set、dict comprehension 和 generator expression。

### 10. await in comprehensions

PEP 530 还允许在推导式中写 `await`：

```python
async def collect_results(calls):
    return [await call() for call in calls]
```

这让一组 awaitable 的结果收集可以保持表达式形式。

注意这会按推导式求值顺序逐个 await，不等价于 `asyncio.gather()` 的并发收集。

### 11. 示例

文件：

```text
pep-book/examples/async_generator_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/async_generator_example.py
```

示例展示 async generator、异步推导式和显式 `aclose()`。

### 12. 工程结论

async generator 适合写异步数据流。

异步推导式适合短小转换和过滤。

遇到复杂资源管理、异常恢复、日志和重试时，显式 `async for` 往往更容易维护。

<a id="exercise-23"></a>

### 练习：提前 return

在第二个循环中直接 `return row`，调用者拿到结果前会不会先看到 `closed`？

对照答案：正常清理时会。返回前要先退出 `async with`。若清理本身抛错，返回可能改为异常传播，和第 9 章一样。

### 参考资料

- PEP 525: https://peps.python.org/pep-0525/
- PEP 530: https://peps.python.org/pep-0530/
- Python asynchronous iterators: https://docs.python.org/3/reference/datamodel.html#asynchronous-iterators
- aclosing: https://docs.python.org/3.11/library/contextlib.html#contextlib.aclosing

[返回目录](#contents)

<a id="chapter-24"></a>

## 第 24 章 PEP 567：contextvars 和 async 上下文

### 1. 本章问题

很多框架都需要“当前请求”“当前 trace id”这类上下文。同步代码里，把它放进线程局部变量通常能工作；asyncio 让这个习惯失效，因为多个 task 可以共享同一个线程。

PEP 567 的标题是 `Context Variables`，目标版本是 Python 3.7。

它属于异步执行模型章节。它处理同一线程中多个 asyncio task 的上下文隔离问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 567 |
| Title | Context Variables |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.7 |

PEP 567 是 PEP 550 的简化版本，关注 async task，不处理 generator 上下文。

### 3. 问题背景

同步代码里，`threading.local()` 常用于存储当前上下文。

asyncio 中，多个 task 可以共享同一个 OS 线程。

```text
task A 设置 trace id
task A await
task B 设置 trace id
task A 恢复
```

线程局部变量无法区分 task A 和 task B。

让两个任务在同一线程各调用一次下面的函数：

```python
import asyncio
import threading

local = threading.local()

async def handle(name):
    local.request_id = name
    await asyncio.sleep(0)
    print(name, local.request_id)
```

两个 task 在同一线程里交替执行时，后设置的值可能覆盖先设置的值。`ContextVar` 要修的正是这个边界：变量名可以相同，值要跟着 task context 走。

### 4. ContextVar

定义：

```python
from contextvars import ContextVar

request_id = ContextVar("request_id")
```

设置：

```python
token = request_id.set("req-1")
```

读取：

```python
request_id.get()
```

恢复：

```python
request_id.reset(token)
```

`ContextVar` 是业务代码最常用的 API。

### 5. Token

`set()` 返回 `Token`。

token 记录这次设置前的状态，供 `reset()` 恢复。

下面是异步中间件的函数体，放在 `async def middleware(request_id, current_id, app):` 内。`request_id` 是上下文变量，`app()` 返回可等待对象。

```python
token = request_id.set(current_id)
try:
    await app()
finally:
    request_id.reset(token)
```

这能处理嵌套设置。

### 6. 默认值

创建变量时可设默认值：

```python
locale = ContextVar("locale", default="zh-CN")
```

读取时也可传默认值：

```python
locale.get("en-US")
```

当前上下文没有绑定时，这次调用得到 `"en-US"`；改成 `locale.get()` 才用创建时的 `"zh-CN"`。两处都没提供默认值，又没有绑定时，`get()` 抛 `LookupError`。

### 7. Context

`Context` 是 context variable 到值的映射。

复制当前上下文：

```python
import contextvars

ctx = contextvars.copy_context()
```

例如，在复制的上下文中调用同步函数 `function = locale.get`，读到默认值 `zh-CN`：

```python
function = locale.get
ctx.run(function)
```

对业务代码而言，`Context` 通常由框架或调度器管理。

### 8. 复制发生在哪一行？

同一个请求里，主任务先登记 A，创建审计任务，然后临时切到 B。审计代码读到 A 还是 B？用一扇门控制读取时机，不用猜睡眠多久合适。

```python
import asyncio
from contextvars import ContextVar

request = ContextVar("request", default="-")
tags = ContextVar("tags")

async def audit(gate):
    await gate.wait()
    print("child", request.get(), tags.get())

async def main():
    gate = asyncio.Event()
    outer = request.set("A")
    tags.set(["start"])
    child = asyncio.create_task(audit(gate))
    inner = request.set("B")
    tags.get().append("seen")
    tags.set(["new"])
    gate.set()
    await child
    print("parent", request.get(), tags.get())
    request.reset(inner)
    print(request.get())
    request.reset(outer)
    print(request.get())

asyncio.run(main())
```

```text
父：A，列表① → 创建任务 → B → 修改① → 改绑② → 开门 → 等待 → B → A → -
子：            A，列表① ─────────────────→ 读取① → 结束
```

子任务打印 `A ['start', 'seen']`，父任务打印 `B ['new']`。在 Python 3.11，不传 `context=` 时，`create_task` 复制当前上下文，复制的是绑定。两个任务起初仍指向同一张列表。追加改变了这张列表，重新绑定只改变父任务以后从哪里读。把创建那一行挪到改绑之后，子任务也会读到 B 和新列表。若异常使等待提前结束，恢复动作应像本章第 5 节那样放在 `finally` 中。

### 9. 标题里的 Rejected Ideas 能替代正文吗？

翻到 PEP 567 的同名小节，逐项看动词。仿照 `threading.local()` 的讨论转引 PEP 550；以 `unset()` 取代令牌没有采用，令牌能把“原来没设值”和“原来有值”一起处理，也为上下文链留了余地。

Making Context objects picklable 写的是推迟到 3.8，Making Context a MutableMapping 写的是推迟到 3.8 或以后。前者牵涉变量的可识别性和值能否序列化；后者会引入另一条修改绑定的路径。延期不保证届时实现。查 3.11 文档，`Context` 提供只读映射接口，业务代码通过变量的 `set` 和 `reset` 改变当前绑定。

### 10. 示例

文件：

```text
pep-book/examples/contextvars_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/contextvars_example.py
```

示例并发运行两个 task，展示同一个 `ContextVar` 在不同 task 中持有不同值。

### 11. 工程结论

适合放入 `ContextVar`：

```text
trace id
request id
当前租户
语言环境
轻量诊断上下文
```

不适合放入：

```text
大型业务对象
核心依赖
隐式生命周期资源
```

contextvars 解决上下文传播，不应替代清晰的参数和依赖边界。

<a id="exercise-24"></a>

### 练习：把协程先存起来

先执行 `pending = audit(gate)`，切换到 B 后才 `create_task(pending)`。门打开时读到哪个请求号？

对照答案：默认读取 B。直接调用异步函数只得到协程对象；这里决定初始上下文的是创建任务的时点。若显式传入另一份上下文，要按那份绑定判断。

### 参考资料

- PEP 567: https://peps.python.org/pep-0567/
- Python contextvars docs: https://docs.python.org/3/library/contextvars.html
- 任务的 context 参数： https://docs.python.org/3.11/library/asyncio-task.html#asyncio.create_task
- PEP 550: https://peps.python.org/pep-0550/

[返回目录](#contents)

<a id="chapter-25"></a>

## 第 25 章 PEP 703：可选 GIL 与 free-threaded Python

### 1. 本章问题

前面几章从 `async/await`、异步生成器和 `contextvars` 看 Python 如何组织并发代码。PEP 703 把问题推到更底层：如果 CPython 不再依赖一把全局解释器锁，并发能力和复杂度会怎样重新分配？

GIL 常被说成“限制 Python 多线程并行的锁”。这个说法没错，但容易把 PEP 703 读成一条性能新闻。

本章要换一个问题：GIL 原来替谁承担了复杂度？当它变成可选项，这些复杂度会被重新分配到哪里？

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 703 |
| Title | Making the Global Interpreter Lock Optional in CPython |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.13 |

截至 2026-12-30，free-threading 的现行行为应以 Python 官方文档和 PEP 779 为准。PEP 703 是历史设计记录，解释的是设计方向：Python 3.13 提供实验性 free-threaded 构建；Python 3.14 起进入官方支持但仍是可选构建，不是默认构建。具体运行状态、扩展模块行为和构建配置要查对应版本文档。

### 3. GIL 曾经简化了什么

如果一个系统里有一把全局锁，我们很容易只看见它挡路。

对 CPU 密集的 Python 多线程来说，GIL 的确限制了多个线程同时执行 Python 字节码。但在 CPython 的历史里，它也让很多内部假设变得简单：

```text
引用计数更新少了并发写压力
核心容器内部状态少了同时修改机会
C 扩展可以在持有 GIL 时直接操作 Python 对象
解释器内部全局结构不用处处面对多线程交错
```

所以 no-GIL 没有删掉复杂度，而是在移动复杂度。

### 4. 解释器接住的成本

CPython 对象生命周期高度依赖引用计数。

过去在 GIL 保护下，很多引用计数增减可以比较直接。free-threaded 构建里，多个线程可能同时接触同一个对象，引用计数就需要新的安全策略。

核心容器也会受到影响。`list`、`dict`、`set` 太常见，解释器不能假设同一时刻只有一个 Python 线程在操作相关内部状态。

不过这不等于我们可以依赖容器并发修改的稳定语义。官方文档把这些内部保护当成当前实现行为，而不是未来保证。共享状态能不用就不用，必须共享时仍然应该显式加锁或换成消息传递。

这部分成本落在解释器实现上：更细的同步、更复杂的对象管理、更谨慎的性能权衡。

### 5. 扩展生态接住的成本

Python 性能生态依赖大量扩展模块。

很多扩展历史上默认“持有 GIL 时操作 Python 对象是安全的”。free-threaded 构建会迫使扩展重新检查这些假设。

这会影响：

```text
C API 使用方式
对象生命周期管理
wheel 发布策略
兼容性标记
测试矩阵
```

这也是 PEP 703 选择 optional 的原因之一。生态不能靠一次版本发布同时完成迁移。

### 6. 应用项目接住的成本

应用开发者最关心性能，但需要先看的往往是共享状态。

过去某些多线程代码“看起来没问题”，可能只是因为 GIL 降低了并行交错的机会。free-threaded Python 让并行更真实，也让数据竞争更真实。

项目需要重新确认：

```text
哪些对象会被多个线程共享
哪些状态需要锁或队列保护
是否能用不可变数据减少共享
是否真的需要线程级并行
```

### 7. optional 的设计取舍

构建时会用到类似入口：

```bash
./configure --disable-gil
```

这不是普通性能开关。它会改变解释器并发假设，也会影响 ABI、包发布和依赖兼容。

这里要分清三层意思：

```text
解释器构建是否支持 free-threading
当前运行进程里的 GIL 是否真的处于禁用状态
导入的 C 扩展是否明确支持 free-threading
```

Python 文档提供了检查运行状态和构建配置的入口。free-threaded 构建仍可在运行时启用 GIL；导入未声明支持 free-threading 的 C 扩展时，也可能重新启用 GIL。这些边界会直接影响测试矩阵和依赖选择。

直接删除 GIL 的叙事更干脆，但 Python 生态承受不了这种切换。传统带 GIL 构建仍然简单、稳定、兼容性更好；free-threaded 构建提供新的并行能力和迁移路径。

PEP 703 的取舍在这里：让未来并行能力进入主线，但不假装迁移成本不存在。

### 8. 性能应该怎样判断

no-GIL 打开的是能力窗口，不是性能保证。

如果程序主要等待网络、磁盘或数据库，瓶颈可能不在 GIL。如果程序大量调用已经释放 GIL 的原生扩展，收益要测量。如果程序 CPU 密集、Python 层线程明显、共享状态设计清楚，free-threaded 构建才更值得评估。

### 9. 在同一份解释器上改一个开关

```bash
.venv-3.11/bin/python pep-book/examples/optional_gil_example.py
```

先看第一行版本。项目的 CPython 3.11 没有 `sys._is_gil_enabled`，这条路径不能用来验证自由线程。另用 CPython 3.14.11 自由线程构建运行同一脚本，再在解释器和脚本名之间加 `-X gil=1`。本次 Linux 实验里，两次 `Py_GIL_DISABLED` 都是 1，进程却分别报告 `gil disabled` 和 `gil enabled`。

脚本把四份相同大小的纯 Python 计算交给一个或两个工作线程，各测三次。一次试跑的秒数中位数如下，包含池的启动开销：

| 同一个构建 | 一线程 | 二线程 |
| --- | --- | --- |
| 关闭 GIL | 0.1102 | 0.0592 |
| 开启 GIL | 0.1099 | 0.1479 |

只抄第一列，你甚至可能选出相反的配置。短任务很容易受调度影响。这张表没有控制机器负载，也没测业务扩展；它能说明为什么要固定总工作量，不能给服务承诺倍数。

准备迁移时先在导入实际扩展之后复查进程状态。不声明支持的扩展可能重新启用 GIL。再看 CPU 配额、吞吐、尾延迟和错误率。第 24 章的列表即使放进不同上下文，也可能仍是同一个对象；用线程同时执行“检查余额再扣款”，仍要给整段业务操作同步。

<a id="exercise-25"></a>

### 练习：算力变了，任务也翻倍了

每个线程各算四份，二线程用时和单线程相同，能说单次请求快了一倍吗？

对照答案：不能。总量翻倍只能提示这个负载的吞吐可能提高。先固定四份输入，再核构建、导入后的状态、核数和重复测量。只有持续收益覆盖依赖迁移与同步成本时，我才会换部署配置。

### 参考资料

- PEP 703: https://peps.python.org/pep-0703/
- PEP 779: https://peps.python.org/pep-0779/
- Python free-threading HOWTO: https://docs.python.org/3/howto/free-threading-python.html
- Python C API thread state docs: https://docs.python.org/3/c-api/threads.html
- 构建与实际状态： https://docs.python.org/3.14/howto/free-threading-python.html

[返回目录](#contents)

# 第四部分：类型系统的扩张

准备三份容易叫人误判的输入：缺一个键的点击事件、调换实参的函数调用、加了一根轴的图片。每次先记下检查器是否接受，再单独预测程序怎么执行。两列答案不同的地方，往往就是库作者需要补上一道检查的地方。再挑一个检查器放行的例子，删掉一处 `Any`，或把一项可写属性换成只读。观察诊断移到了哪一行。最后试试把新签名放到旧解释器里，看它是否有机会执行到那一行。

<a id="chapter-26"></a>

## 第 26 章 PEP 484：类型提示

### 1. 本章问题

前面我们看过运行时和并发模型。接下来进入类型系统：Python 仍然是动态语言，但大型项目需要让接口约定更容易被人和工具共同理解。

“写了 `x: int`，Python 就会拒绝字符串。”这个猜想用一次调用就能检验。

先看一个反例：

```python
def add(x: int, y: int) -> int:
    return x + y

print(add("a", "b"))
```

普通运行时不会因为注解自动报错。这个事实能帮助我们把 PEP 484 放回正确位置：它没有把 Python 改造成强制静态类型语言，而是在标准化项目里的类型约定。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 484 |
| Title | Type Hints |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.5 |

PEP 484 是 Python 类型提示生态的基础。后续很多 typing PEP 都是在它提供的表达框架上继续扩展。

今天查具体 typing 规则时，应回到 Typing specification 和当前 Python 文档。PEP 484 更适合作为基础设计记录阅读。

### 3. 约定原来散在哪里

没有类型提示时，函数边界仍然有约定，只是散在不同地方：

```text
文档字符串
README
注释
变量命名
测试
调用示例
开发者记忆
```

小脚本可以靠上下文。公共库、多人项目、IDE 补全、重构和静态检查，需要更稳定的入口。

```python
def repeat(text: str, count: int) -> str:
    return text * count
```

这行注解不是运行时命令。它是协作信号。读代码的人、调用方和工具可以围绕同一套表达理解函数边界。

所以读 PEP 484 时要先放好边界：它是类型提示生态的基础设计记录，今天查具体规则应回到 Typing specification 和当前 Python 文档。后续 PEP 又继续改变了类型写法。

### 4. Any：给动态边界留出口

`Any` 表示这里暂时不约束具体类型：

```python
from typing import Any

def dump(value: Any) -> str:
    return repr(value)
```

它常出现在日志、调试、外部系统边界和迁移中的旧代码里。

这不是类型系统失败。它是渐进采用的前提。类型检查器遇到 `Any` 时，会在相关位置放宽检查。没有 `Any`，项目容易被迫在“全部精确”和“干脆不写”之间选择。

#### 同一个 3，写成数字还是字符串？

```python
from typing import Any

def double(count: int) -> int:
    return count * 2

external: Any = "3"
print(double(3), double("3"), double(external))
```

先执行，得到 `6 33 33`。再看 `type_lab.py` 第 26 章那一组：mypy 2.5.0 对直接传入字符串报 `arg-type`，却放过来自 `Any` 的同一个值。解释器用字符串的重复运算，连异常都没有留下。若把结果交给下游做结算，这一行看似顺利才麻烦。

接第 15 章的事件时，先给输入标上 `object`，检查器就会拦住直接下标。但一旦用 `isinstance(raw, dict)` 确认它是字典，mypy 2.5.0 默认会把 `raw["x"]` 推断成 `Any`。试着把字段本身也标成 `object`：

```python
def double_x(raw: object) -> int:
    if not isinstance(raw, dict) or "x" not in raw:
        raise ValueError("missing x")
    value: object = raw["x"]
    if not isinstance(value, int):
        raise ValueError("expected an integer")
    return value * 2
```

删掉第二个 `if` 和它的异常分支，乘法就会触发 `operator` 诊断。保留它，字符串会在运行时被拒绝。这里的 `isinstance` 仍接受布尔值，第 30 章的坐标检查更严格。

### 5. Union、Optional 与有限分叉

有些函数允许多种输入，或者不总能返回有效值。这里只读签名，省略号不是函数实现：

```python
from typing import Optional, Union

def parse(raw: str) -> Optional[int]:
    ...

def normalize(value: Union[str, bytes]) -> str:
    ...
```

现代 Python 可以写作 `int | None`、`str | bytes`，这是 PEP 604 之后的写法。但 PEP 484 的 `Optional` 和 `Union` 仍然是理解早期类型生态和旧代码的基础。

### 6. TypeVar：表达关系

有些类型信息描述的是几个位置之间的关系：

```python
from typing import TypeVar

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]
```

这里用的是现代 Python 写法。PEP 484 时代常见的是 `typing.List[T]`；内置集合支持 `list[T]` 是后续 PEP 585 带来的写法。

对非空列表，`T` 把静态元素类型和返回类型联系起来。传入空列表，取首项仍会抛 `IndexError`。

这种关系如果只写在文档里，很容易和代码漂移。写进签名后，检查器有机会发现调用方的误解。

### 7. Callable：函数值也有边界

Python 里函数经常作为值传递。只说“这里需要一个函数”不够，还要说明它接收什么、返回什么。

```python
from collections.abc import Callable

def run(task: Callable[[str], int], name: str) -> int:
    return task(name)
```

这里同样用了现代导入位置；PEP 484 原始材料里更常见的是 `typing.Callable`。

这对回调、装饰器、任务调度尤其重要。

### 8. stub 文件：类型信息不必绑死运行时代码

`.pyi` stub 文件允许库单独提供类型信息。

它适合：

```text
C 扩展
动态生成属性的库
需要兼容旧运行时代码的项目
第三方类型补充包
```

stub 说明 PEP 484 不只是应用代码风格建议。它是库、工具和用户之间的接口协议。

### 9. 类型提示也会伤害可读性

不写类型曾经很合理，现在也仍然在一些场景合理。动态代码探索快，边界不用过早固定。

类型提示的问题通常出在两种情况：只写注解但不检查，类型变成过期注释；把动态边界硬压成复杂表达，签名比实现还难读。

所以类型提示不是越多越好。它应该优先放在协作成本高的地方：公共 API、跨模块数据结构、容易误用的函数、需要工具辅助理解的边界。

### 10. 示例

文件：

```text
pep-book/examples/type_hints_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_hints_example.py
```

运行后重点观察：注解存在时，普通运行时仍按 Python 原有语义执行；类型信息主要服务读者、IDE、检查器和文档工具。

<a id="exercise-26"></a>

### 练习：把输入换成列表

`double([3])` 会抛异常吗？如果先把列表赋给 `Any` 呢？

对照答案：两次执行都得到 `[3, 3]`。直接传参违背静态约定，经 `Any` 则可能漏报。要拒绝列表，必须在运行时检查。

### 参考资料

- PEP 484: https://peps.python.org/pep-0484/
- Python typing documentation: https://docs.python.org/3/library/typing.html
- Typing specification: https://typing.python.org/en/latest/spec/index.html

[返回目录](#contents)

<a id="chapter-27"></a>

## 第 27 章 PEP 526：变量注解

### 1. 本章问题

PEP 484 把函数参数和返回值的类型约定写进注解，但变量仍常常躲在注释里。空列表、稍后赋值的属性、类变量和实例变量，都需要一个更稳定的表达位置。

PEP 526 的标题是 `Syntax for Variable Annotations`，目标版本是 Python 3.6。

它延续 PEP 484，把类型提示从函数参数和返回值扩展到变量、类变量和实例变量。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 526 |
| Title | Syntax for Variable Annotations |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.6 |

PEP 页面说明它是历史文档，当前规范应参考 typing specs 和 Python 文档。

### 3. type comment 的局限

PEP 484 支持类型注释。这里的 `List` 来自 `typing`，做静态检查前先 `from typing import List`：

```python
items = []  # type: List[int]
```

这种写法能服务类型检查器，但它仍是注释。

在 PEP 526 提出时，类型注释有几处不便：

```text
编辑器高亮不一致
缺少专门的带注解赋值节点
未初始化变量难写
普通注释和类型注释混在一起
运行时读取困难
```

在 Python 3.11 里，把上面那行存成字符串 `source`，导入 `ast` 后试试 `ast.parse(source).body[0].type_comment`。默认得到 `None`；给 `parse` 传 `type_comments=True`，同一个 `Assign` 节点的这个字段就能读出字符串 `'List[int]'`。PEP 526 的冒号写法则会生成 `AnnAssign` 节点。

### 4. 基本语法

```python
count: int
names: list[str] = []
```

这里用了现代 Python 写法。PEP 526 目标版本是 Python 3.6，当时常见写法仍是 `typing.List[str]`；内置集合泛型来自后续 PEP 585。

以下是三种独立写法的示意。`annotation` 代表类型，`value` 代表初值，只有第二种没赋值：

```python
var = value  # type: annotation
var: annotation
var: annotation = value
```

变量注解不自动赋值。

### 5. 未初始化变量

在还没给 `x` 赋过值的独立模块中：

```python
x: int
print(x)
```

会抛 `NameError`。

函数中：

```python
def f():
    x: int
    print(x)
```

定义时不报错。调用 `f()` 时会抛 `UnboundLocalError`，因为注解使 `x` 成为局部变量。

### 6. __annotations__

模块级和类级的简单名字注解会写入 `__annotations__`。

```python
class User:
    name: str
    age: int = 0
```

```python
User.__annotations__
```

可看到字段到注解的映射。

局部变量注解不创建函数调用级别的 `__annotations__`。

#### 一个能看见的求值时刻

把下面几行存成独立文件。第一次不要加 future 导入，第二次在最前面加 `from __future__ import annotations`。

```python
def mark():
    print("evaluated")
    return int

class Card:
    count: mark()

print("defined", hasattr(Card, "count"))
print(Card.__annotations__)
```

这里故意让注解表达式有副作用，只观察解释器，不是推荐给检查器的类型写法。CPython 3.11 先打印 `evaluated`，再打印 `defined False`；3.14 默认推迟到读取注解时才打印 `evaluated`。加了 future 导入，两版都保留字符串 `'mark()'`，直接读字典不调用它。需要消费注解时，3.14 可查 `annotationlib`，求值前要信任来源。 直接看 `__annotations__` 和用 `typing.get_type_hints(Card)` 解析字符串、查找名字是两件事；后者也可能执行代码。

模块顶层的 `count: int` 没有为名字赋值；同样的声明在类体不创建属性，在函数里却会影响局部名字的判定。静态实验另用合法类型 `int`，再赋字符串会报 `assignment`。

### 7. ClassVar

```python
from typing import ClassVar

class Starship:
    damage: int
    stats: ClassVar[dict[str, int]] = {}
```

`ClassVar` 告诉类型检查器 `stats` 属于类，不应在实例上赋值。

运行时不会强制这一点。

### 8. 表达式注解

PEP 526 也允许给属性和下标目标加注解。先执行 `from types import SimpleNamespace`，再令 `obj = SimpleNamespace()`、`data = {}`：

```python
obj.x: int = 0
data["x"]: int = 0
```

但这些注解主要给类型检查器看。

只有模块和类作用域里的简单名字注解会进入 `__annotations__`。

按本书示例使用的 Python 3.11 普通语义，在没有启用 postponed annotations 时，模块和类作用域里的注解表达式会被求值。启用 `from __future__ import annotations` 或遇到不同版本的注解求值策略时，存储和求值行为会改变。工程上如果要消费注解，优先使用 `typing.get_type_hints()` 并查当前 typing 文档，不要手写解析 `__annotations__`。

### 9. 不允许的位置

不能写：

```python
global x: int
```

也不能在 tuple unpacking 里逐个标：

```python
name: str, age: int = row
```

假设 `row = ("Ada", 18)`，可先声明，再解包：

```python
name: str
age: int
name, age = row
```

### 10. 示例

文件：

```text
pep-book/examples/variable_annotations_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variable_annotations_example.py
```

示例展示 `__annotations__`、`ClassVar` 和未初始化局部变量行为。

### 11. 工程结论

变量注解适合：

```text
空容器
稍后赋值
类属性
ClassVar 区分
stub 文件
```

不适合把所有局部变量都标满。

PEP 526 的价值在于给类型工具稳定语法，不在于引入变量声明制度。

<a id="exercise-27"></a>

### 练习：外面明明有 count

在模块里令 `count = 7`。函数体只有 `count: int` 和 `return count`。会返回 7 吗？

对照答案：会抛 `UnboundLocalError`。局部注解让编译器按局部名字处理，运行时却没有赋值。推迟注解求值也不会补上这个值。

### 参考资料

- PEP 526: https://peps.python.org/pep-0526/
- Typing specification: https://typing.python.org/en/latest/spec/index.html
- Python typing docs: https://docs.python.org/3/library/typing.html
- 注解读取： https://docs.python.org/3.14/howto/annotations.html
- PEP 649: https://peps.python.org/pep-0649/

[返回目录](#contents)

<a id="chapter-28"></a>

## 第 28 章 PEP 544：Protocol 和结构化子类型

### 1. 本章问题

Python 很多接口不是靠继承成立的。一个对象能不能被传入，常常取决于它有没有需要的方法和属性。PEP 484 给了类型提示基础，但还没有把这种结构化 duck typing 标准化为 `Protocol`；PEP 544 的任务，是让类型检查器也看懂它。

PEP 544 的标题是 `Protocols: Structural subtyping (static duck typing)`，目标版本是 Python 3.8。

它补上 PEP 484 主要偏 nominal subtyping 的缺口，让类型系统能表达 Python 常见的 duck typing。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 544 |
| Title | Protocols: Structural subtyping (static duck typing) |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

Protocol 的主要目标是静态结构化子类型。

### 3. nominal subtyping

nominal 类型关系来自名字和继承：

```python
class Resource:
    pass

class FileResource(Resource):
    ...
```

类型检查器通过继承关系判断兼容性。

这种模式适合框架基类和共享实现。

### 4. structural subtyping

structural 类型关系来自成员结构。

如果一个对象有 `close() -> None`，它就能满足一个要求 `close()` 的协议。

```python
from typing import Protocol, runtime_checkable

@runtime_checkable

class SupportsClose(Protocol):
    def close(self) -> None:
        ...
```

类不需要显式继承这个协议。

### 5. 基本写法

接着用刚定义的协议。装饰器是为第 8 节的运行时实验准备的，静态检查不靠它。

```python
def shutdown(resource: SupportsClose) -> None:
    resource.close()
```

任何拥有兼容 `close()` 方法的对象都能传入。

### 6. 协议属性

```python
from typing import Protocol

class HasName(Protocol):
    name: str
```

协议可以描述属性。

mutable attribute 的类型关系要保守，因为写入操作会影响类型安全。

### 7. 泛型 Protocol

```python
from typing import Protocol, TypeVar

Result = TypeVar("Result", covariant=True)

class Reader(Protocol[Result]):
    def read(self) -> Result:
        ...
```

返回类型只出现在输出端，因此这里声明协变。例如，能读出猫的读取器也能当作读取动物的对象使用。若再提供写入方法，允许写入任意动物就可能伤害原来的约束，不能照抄这条声明。

### 8. runtime_checkable

默认 Protocol 不用于运行时结构检查。

这里沿用第 4 节带 `@runtime_checkable` 的协议和第 5 节的 `shutdown`。先试一个签名匹配的对象：

```python
class Handle:
    def close(self) -> None:
        pass

obj = Handle()
print(isinstance(obj, SupportsClose))
```

`isinstance(obj, SupportsClose)` 只检查成员存在，不检查完整类型签名。

#### 有门把手，未必拧得动

接着用上面的可运行时检查协议和 `shutdown`。一位库作者给关闭操作加了必填参数。

```python
class Wrong:
    def close(self, force: bool) -> None:
        pass

resource = Wrong()
print(isinstance(resource, SupportsClose))
shutdown(resource)
```

先打印 `True`，再因缺少 `force` 抛 `TypeError`。对照 `type_lab.py`，不带这个参数的实现可以传给 `release`，`Wrong` 在调用行就被 mypy 拒绝。要是只有运行时检查，你直到释放资源时才发现协议谈不拢。给 `force` 一个合适的默认值可以恢复无参调用，前提是默认行为也满足业务的关闭约定。

### 9. 非目标

PEP 544 明确不追求复杂运行时协议检查。

Protocol 也不想替代所有类和 ABC。

它的目标是给静态工具表达接口形状。

### 10. 示例

先运行只依赖静态协议的版本。连接与缓存没有共同的业务基类，仍可交给同一个关闭函数。

```bash
.venv-3.11/bin/python pep-book/examples/typing_protocol_example.py
```

再对照运行时协议：

文件：

```text
pep-book/examples/protocol_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/protocol_example.py
```

示例展示隐式满足协议和 `runtime_checkable`。

### 11. 工程结论

适合 Protocol：

```text
插件接口
测试替身
第三方类适配
只依赖少数方法的函数参数
回调对象
```

不适合：

```text
需要共享实现
需要强运行时验证
方法很多的大接口
带有生命周期约束或默认实现的接口
```

Protocol 让类型检查器理解 Python 已经存在的 duck typing 风格。

PEP 544 是历史设计文档。Protocol 的当前静态规范看 typing specs，运行时对象和 `runtime_checkable` 行为看 Python 的 `typing.Protocol` 文档。

<a id="exercise-28"></a>

### 练习：把参数换成可选的

若实现改成 `close(self, force: bool = False)`，能否按协议无参调用？能据此证明文件一定刷盘吗？

对照答案：签名允许无参调用。刷盘是行为保证，不能靠协议的成员检查证明，需要实现约定和失败测试。

### 参考资料

- PEP 544: https://peps.python.org/pep-0544/
- Typing Protocol spec: https://typing.python.org/en/latest/spec/protocol.html
- Python Protocol docs: https://docs.python.org/3/library/typing.html#typing.Protocol

[返回目录](#contents)

<a id="chapter-29"></a>

## 第 29 章 PEP 585：内建集合也能写泛型

### 1. 本章问题

早期类型提示让我们在运行时写 `list`，在类型里写 `typing.List`。这种分裂不只是审美问题，它增加了导入、迁移和教学成本。

PEP 585 的标题是 `Type Hinting Generics In Standard Collections`，目标版本是 Python 3.9。

它让标准集合类型支持泛型参数，减少 `typing.List`、`typing.Dict` 这类旧别名的使用。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 585 |
| Title | Type Hinting Generics In Standard Collections |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.9 |

核心机制是 `__class_getitem__()`。

### 3. 旧写法

```python
from typing import Dict, List

names: List[str]
index: Dict[str, int]
```

这让运行时类型和类型标注名称分裂。

### 4. 新写法

```python
names: list[str]
index: dict[str, int]
```

这和 Python 用户日常使用的类型名字一致。

### 5. GenericAlias

```python
alias = list[str]
```

运行时得到 `types.GenericAlias`。

可以观察：

```python
alias.__origin__
alias.__args__
```

它保留类型参数，便于 introspection。

### 6. isinstance 边界

参数化泛型不能用于：

```python
isinstance(["a"], list[str])
```

这会抛 `TypeError`。

试试 `value = [3]`。这次 `isinstance` 只问它是不是列表：

```python
isinstance(value, list)
```

元素类型仍由静态工具或专门校验代码处理。

#### 沿着一个名字查三次

```python
from typing import get_args

names: list[str] = [3]
print(get_args(list[str]))
print(type(names), all(isinstance(item, str) for item in names))
```

别名的参数是 `str`，对象的类是 `list`，逐项检查却得到 `False`。mypy 在构造列表的那一行报 `list-item`。若数据来自外部，先判断容器，再检查每个元素。拿 `list[str]` 直接当 `isinstance` 的第二个参数会报错，第 31 章会看到一种把错藏起来的方式。

### 7. 支持范围

PEP 585 覆盖：

```text
list
dict
tuple
set
frozenset
type
collections.deque
collections.abc.Iterable
collections.abc.Mapping
collections.abc.Callable
```

以及更多标准库集合和 ABC。

### 8. 旧别名迁移

从 Python 3.9 起，`typing.List` 等旧集合别名进入 deprecated 路径。

不会发运行时 `DeprecationWarning`。

类型检查器可以在目标版本为 3.9+ 时提醒。

deprecated 不等于今天不能用。库代码仍要看最低 Python 版本、类型检查器目标版本和用户兼容性。

### 9. 版本边界

应用项目若最低版本是 Python 3.9+，可以直接使用内置集合泛型。

库项目要看支持矩阵。

`from __future__ import annotations` 可以缓解注解求值问题，但不能让所有运行时类型表达式都在旧版本可用。

### 10. 示例

文件：

```text
pep-book/examples/builtin_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/builtin_generics_example.py
```

示例展示 `GenericAlias`、`__origin__`、`__args__` 和 `isinstance()` 限制。

### 11. 工程结论

Python 3.9+ 项目优先写：

```python
list[str]
dict[str, int]
tuple[int, ...]
```

旧版本项目继续使用 `typing.List` 等兼容写法。

PEP 585 让类型语法更接近 Python 本身。

PEP 585 是历史设计文档。今天查运行时细节，应看 Python 文档里的 `types.GenericAlias` 和 `__class_getitem__()` 相关说明。

<a id="exercise-29"></a>

### 练习：空列表通过了检查

`all(isinstance(item, str) for item in [])` 得到什么？能反推出它的声明类型吗？

对照答案：得到 `True`，因为没有反例。既不能还原原始注解，也不能保证以后追加的值符合约定。

### 参考资料

- PEP 585: https://peps.python.org/pep-0585/
- Python typing docs: https://docs.python.org/3/library/typing.html
- Python types docs: https://docs.python.org/3/library/types.html#types.GenericAlias
- Typing historical generics spec: https://typing.python.org/en/latest/spec/historical.html#generics-in-standard-collections

[返回目录](#contents)

<a id="chapter-30"></a>

## 第 30 章 PEP 589：TypedDict

### 1. 本章问题

很多 JSON-like 字典不是随意的键值袋。它们有固定 key、每个 key 有自己的值类型，有些 key 还可能缺省。PEP 589 让这种形状能被类型检查器看见。

PEP 589 的标题是 `TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys`，目标版本是 Python 3.8。

它解决 JSON-like 字典的静态类型问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 589 |
| Title | TypedDict: Type Hints for Dictionaries with a Fixed Set of Keys |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.8 |

TypedDict 的运行时对象仍是普通 `dict`。

### 3. 基本模型

TypedDict 表达：

```text
固定字符串 key 集合
每个 key 的值类型
key 是否 required
```

示例：

```python
from typing import TypedDict

class Movie(TypedDict):
    name: str
    year: int
```

### 4. 类型检查

先建一个符合声明的字典。下面最后两行分别多写一个键、把年份改成字符串，类型检查器都应拒绝：

```python
movie: Movie = {"name": "Blade Runner", "year": 1982}
movie["director"] = "Ridley Scott"
movie["year"] = "1982"
```

第一个是未知 key，第二个是值类型错误。

### 5. 运行时行为

```python
m = Movie(name="Blade Runner", year=1982)
type(m)
```

返回 `dict`。

TypedDict 不能用于普通 `isinstance()`。

#### 找回那条坏掉的点击事件

第 15 章中，`{"type": "click", "x": 2}` 走到了 `unknown`。现在假设业务方要区分“不认识的事件”和“已损坏的点击”。在可信代码里先写清承诺：

```python
from typing import TypedDict

class Click(TypedDict):
    type: str
    x: int
    y: int

event: Click = {"type": "click", "x": 2}
```

mypy 在赋值处报 `typeddict-item`，指出少了 `y`。解释器照样造出字典，直到执行 `event["y"]` 才抛 `KeyError`。若调用者来自网络，错误不在源码里，没有检查器会预先读到那个包。

让入口接收 `object`，成功时才造一个新字典。这里接受字典及其子类，忽略多余字段。坐标要求类型恰好是 `int`，所以 `0` 合格，`False` 和自定义 `int` 子类的实例都不合格。

```python
def parse_click(raw: object) -> Click:
    if not isinstance(raw, dict) or raw.get("type") != "click":
        raise ValueError("not a click")
    left, top = raw.get("x"), raw.get("y")
    if type(left) is not int or type(top) is not int:
        raise ValueError("bad coordinates")
    return {"type": "click", "x": left, "y": top}
```

现在缺键会在入口得到 `bad coordinates`。这是有意更改失败约定，不是 `TypedDict` 自动加上的保护。若要沿用旧接口对缺键抛 `KeyError` 的约定，就不能悄悄换成这套入口。

### 6. total

下面几段分别试验，沿用 `TypedDict` 的导入。默认情况下，这里声明的两个键都必填。

```python
class Movie(TypedDict):
    name: str
    year: int
```

可选 key：

```python
class PartialMovie(TypedDict, total=False):
    name: str
    year: int
```

PEP 589 时代通过 `total` 控制整组 key 的 required 状态。

后续规范又加入 `Required` 和 `NotRequired`。在 Python 3.11 及以上，可直接从 `typing` 导入：

```python
from typing import Required, TypedDict

class MoviePatch(TypedDict, total=False):
    name: Required[str]
    year: int
```

这表示整体默认可以缺 key，但 `name` 必须存在。这个能力属于 PEP 589 之后的演进，当前细节应看 typing specs 和 Python 文档。

### 7. 继承

TypedDict 可以继承 TypedDict：

```python
class BookBasedMovie(Movie):
    based_on: str
```

不能混合继承普通类。

字段类型不能在子类型里随意改写。

### 8. 结构兼容

TypedDict 使用结构兼容。

先看可写的必填项。假设来源的 `name` 是 `str`，目标的 `name` 是 `object`。若允许这样赋值，接手的人就能往原字典写入整数，破坏来源的约定。所以这里的值类型是不变的。

若目标把同一项声明为 `name: ReadOnly[object]`，它只能读，来源的 `str` 就够用了。`ReadOnly` 在 Python 3.13 加入 `typing`；本书的 3.11 实验从 `typing_extensions` 导入。只读约束由检查器执行，并不会冻结字典。

required 和 non-required key 之间也不能随便互换。

这些限制来自运行时安全：调用者可能删除 key、写入新值或通过结构子类型隐藏字段。

### 9. 和 dict 的关系

TypedDict 通常不兼容任意 `dict[str, T]`。

普通 dict 可以：

```text
clear()
添加任意 key
删除 required key
```

这会破坏 TypedDict 的固定结构。

当前 typing spec 对带 `extra_items` 的 TypedDict 还有更细的 `dict[str, VT]` 子类型例外。本章先保留日常工程判断：固定结构字典不要随便传给会任意改写普通 dict 的 API。

### 10. 示例

文件：

```text
pep-book/examples/typeddict_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/typeddict_example.py
```

示例展示 TypedDict 类型对象、普通 dict 运行时结果和 `__annotations__`。

### 11. 工程结论

适合 TypedDict：

```text
JSON payload
配置片段
事件数据
数据库行投影
外部 API 字典
```

不适合：

```text
需要方法的领域对象
运行时校验边界
key 高度动态的数据
```

TypedDict 是静态结构描述，不替代运行时 schema 校验。

如果数据需要构造逻辑、方法或不变量，dataclass 或普通类更合适；如果输入来自不可信边界，Pydantic、schema 校验或显式解析仍然不能省。

PEP 589 是历史设计文档。TypedDict 的当前规范，包括 Required、NotRequired 等后续能力，应以 typing specs 和 Python `typing.TypedDict` 文档为准。

<a id="exercise-30"></a>

### 练习：两个看起来都像整数的值

分别让完整事件的 `y` 等于 0 和 `False`，其余字段不变。入口如何处理？

对照答案：0 保留，`False` 被拒。只写真假判断会误伤 0，只写 `isinstance(top, int)` 会接受布尔值。

### 参考资料

- PEP 589: https://peps.python.org/pep-0589/
- Typing TypedDict spec: https://typing.python.org/en/latest/spec/typeddict.html
- Python TypedDict docs: https://docs.python.org/3/library/typing.html#typing.TypedDict

[返回目录](#contents)

<a id="chapter-31"></a>

## 第 31 章 PEP 604：Union 类型的 `|` 写法

### 1. 本章问题

PEP 484 让 Python 有了标准的 `Union` 和 `Optional`，但写法偏重。联合类型明明是在表达“几种可能之一”，代码却要先引入 `typing.Union`。

PEP 604 的标题是 `Allow writing union types as X | Y`，目标版本是 Python 3.10。

它属于类型语法改进。它把 `typing.Union[X, Y]` 写成 `X | Y`。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 604 |
| Title | Allow writing union types as X \| Y |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面说明当前文档应看 Python 的 Union Type 文档。

### 3. 旧写法

```python
from typing import Optional, Union

def parse(value: Union[int, str]) -> Optional[int]:
    ...
```

这能表达联合类型，但嵌套时很重。

### 4. 新写法

```python
def parse(value: int | str) -> int | None:
    ...
```

`X | Y` 等价于 `typing.Union[X, Y]`。

`T | None` 等价于 `typing.Optional[T]`。

### 5. 等价规则

```python
import typing

int | str == str | int
int | int == int
None | int == typing.Optional[int]
```

Union 的顺序不影响等价性。

### 6. 和 PEP 585 的组合

```python
list[int | str]
dict[str, int | None]
```

PEP 604 和 PEP 585 一起降低了 typing import 的噪音。

### 7. isinstance 和 issubclass

允许：

```python
isinstance("x", int | str)
issubclass(bool, int | float)
```

如果运行时真的要检查到 union 的某一项，那一项本身必须能用于 `isinstance()` 或 `issubclass()`。

以下两句请分开试，都会抛 `TypeError`：

```python
isinstance(["x"], list[int])
isinstance(["x"], int | list[int])
```

参数化泛型仍不能做运行时实例检查。

这里有 short-circuit 例外：`isinstance(1, int | list[int])` 会先命中 `int` 并返回 `True`，不会继续检查后面的参数化泛型；`isinstance(["x"], int | list[int])` 才会走到 `list[int]` 并抛 `TypeError`。

#### 换一边，还是同一个集合吗？

```python
print((int | list[int]) == (list[int] | int))
print(isinstance(1, list[int] | int))
```

第一行是 `True`，第二行在 CPython 3.11 抛 `TypeError`。联合类型的相等规则不要求按顺序排列，逐个尝试候选的运行过程却可能在到达整数之前出错。实际筛选请把外层写成 `int | list`，再按第 29 章检查元素。

再分清静态问题。`type_lab.py` 给 `int | str` 赋字符串能过，赋 `None` 报 `assignment`。它检验的是可赋值性，不会替你运行上一行。

### 8. metaclass 边界

如果 metaclass 自定义 `__or__`，可能影响 `C | int`。

这说明 `|` 是运行时运算符，虽然常用于类型标注。

### 9. 示例

文件：

```text
pep-book/examples/union_types_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/union_types_example.py
```

示例展示 union 等价性、`isinstance()` 支持和参数化泛型边界。

### 10. 工程结论

Python 3.10+ 项目可优先使用：

```python
int | None
str | bytes
list[str | int]
```

库代码需要考虑最低 Python 版本。

PEP 604 让类型表达更像普通 Python 表达式。

工程上依赖它的等价性和 `isinstance()` 支持即可，不要把判断建立在 `type(int | str)` 这类具体运行时表示上；这些表示细节会随 Python 文档演进。

<a id="exercise-31"></a>

### 练习：先传一个整数就能验收吗？

对 `int | list[int]` 先传 1，再传空列表，分别预测结果。

对照答案：1 命中第一项。空列表要检查第二项，仍抛 `TypeError`；问题在参数化别名，和列表里有没有元素无关。

### 参考资料

- PEP 604: https://peps.python.org/pep-0604/
- Python Union Type docs: https://docs.python.org/3/library/stdtypes.html#types-union

[返回目录](#contents)

<a id="chapter-32"></a>

## 第 32 章 PEP 612：ParamSpec 和装饰器类型

### 1. 本章问题

装饰器常常声称自己只是“包一层”，但类型检查器看到的可能是一段丢失参数信息的新函数。PEP 612 要解决的是：高阶函数怎样保留被包装 callable 的参数形状。

PEP 612 的标题是 `Parameter Specification Variables`，目标版本是 Python 3.10。

它解决高阶函数和装饰器的参数类型转发问题。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 612 |
| Title | Parameter Specification Variables |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.10 |

PEP 页面提示当前规范应看 typing specs。

### 3. Callable 的限制

```python
from typing import Callable, TypeVar

R = TypeVar("R")
Callable[[int, str], bool]
```

可以表达固定参数列表。

```python
Callable[..., R]
```

表示不检查参数。

装饰器常需要“保留原函数参数列表”，这两种都不够。

差异在这里：`Callable[..., R]` 下，装饰后的函数参数错误可能漏掉；`Callable[P, R]` 会把原函数参数列表带到返回的 callable 上，调用方仍会被检查。

### 4. ParamSpec

```python
from typing import Callable, ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")

def trace(func: Callable[P, R]) -> Callable[P, R]:
    ...
```

`P` 表示 callable 的参数规范。

`R` 表示返回值类型。

### 5. P.args 和 P.kwargs

第 4 节只给出了签名。沿用那里的导入、`P` 和 `R`，这次把转发逻辑补全：

```python
def trace(func: Callable[P, R]) -> Callable[P, R]:
    def inner(*args: P.args, **kwargs: P.kwargs) -> R:
        return func(*args, **kwargs)
    return inner
```

`P.args` 和 `P.kwargs` 用于标注参数转发。

它们不应被当成普通类型使用。

### 6. Concatenate

`Concatenate` 表达参数列表前缀。

```python
from typing import Concatenate

class Request:
    ...

Callable[Concatenate[Request, P], R]
```

这里沿用前面的 `P`、`R` 和 `Callable`。调用者可以按位置先传 `Request`，再传 `P` 中的参数。这个前缀没有承诺参数名，不能指望只写 `request=...` 也能调用。

这适合依赖注入装饰器。

它主要处理前缀参数，不是任意位置增删参数的通用签名编辑器。

### 7. 使用位置

ParamSpec 主要出现在：

```text
Callable[P, R]
Callable[Concatenate[X, P], R]
*args: P.args
**kwargs: P.kwargs
```

不能像普通类型变量一样随便放进 `list[P]`。

#### 交换一次实参

第 11 章的日志层需要转交实参时，最省力的类型写法是 `Callable[..., str]`。代价由下一位调用者承担。让两个包装器共享实现，区别只放在公开签名里。

```python
from functools import wraps
from typing import Callable, ParamSpec

Params = ParamSpec("Params")

def format_pep(number: int, title: str) -> str:
    return f"PEP {number}: {title}"

def trace(func: Callable[Params, str]) -> Callable[Params, str]:
    @wraps(func)
    def call(*args: Params.args, **kwargs: Params.kwargs) -> str:
        return func(*args, **kwargs)
    return call

def loose(func: Callable[..., str]) -> Callable[..., str]:
    return trace(func)

print(loose(format_pep)("ParamSpec", 612))
print(trace(format_pep)("ParamSpec", 612))
```

两行都打印 `PEP ParamSpec: 612`，包装后的名字也都是 `format_pep`。先给 `trace` 正确的 `(612, "ParamSpec")`，检查通过；调换位置，mypy 在 `trace` 的调用上分别指出两个 `arg-type`，却放过了 `loose`。

`wraps` 留下了 `__wrapped__` 等运行时线索，`inspect.signature` 默认可以沿这条线找到原签名。`ParamSpec` 则把一组参数从输入联到输出；没有它，检查器只能按宽泛的声明办事。两件事都没有给函数加上运行时验参。

### 8. 示例

文件：

```text
pep-book/examples/paramspec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/paramspec_example.py
```

示例展示透明装饰器保留调用方式。

### 9. 工程结论

适合 ParamSpec：

```text
透明装饰器
日志、重试、计时 wrapper
参数转发高阶函数
依赖注入装饰器
```

运行时保留签名还需要 `functools.wraps` 或框架级签名处理。

ParamSpec 解决的是静态类型关系。

签名保留效果，需要用 mypy、pyright 这类型检查器观察错误提示。

<a id="exercise-32"></a>

### 练习：删掉 wraps

保留 `trace` 的类型签名，删掉 `@wraps(func)`。错序调用还会被发现吗？再执行 `print(trace(format_pep).__name__)`，名字是什么？

对照答案：静态约束还在。运行时现在看到的是 `call`，也不能再靠这个装饰器设置的回链取原签名。

### 参考资料

- PEP 612: https://peps.python.org/pep-0612/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python ParamSpec docs: https://docs.python.org/3/library/typing.html#typing.ParamSpec

[返回目录](#contents)

<a id="chapter-33"></a>

## 第 33 章 PEP 646：可变长泛型

### 1. 本章问题

普通 `TypeVar` 只能代表一个类型参数。数组形状、张量维度和 schema 这类问题，经常需要表达“一组数量可变的类型参数”。

PEP 646 的标题是 `Variadic Generics`，目标版本是 Python 3.11。

它扩展了泛型系统，让类型参数可以是一组长度可变的参数。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 646 |
| Title | Variadic Generics |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

它主要服务库作者和复杂类型建模。

### 3. 给一张照片加上批次轴

先读报错：`draw(stack)` 的实参是 `Array[Batch, Height, Width]`，接口要的是 `Array[Height, Width]`。照片没变，怎么不能画了？想象画板把第一轴当作行号。批处理接口却用它选择第几张照片，哪怕只装一张也多出一层。

```python
from typing import Generic, TypeVarTuple

Shape = TypeVarTuple("Shape")

class Height: pass
class Width: pass
class Batch: pass
class Array(Generic[*Shape]): pass

def batch(image: Array[*Shape]) -> Array[Batch, *Shape]:
    return Array()

def draw(image: Array[Height, Width]) -> None: pass

photo = Array[Height, Width]()
stack = batch(photo)
draw(photo)
draw(stack)
```

这是一个只模拟类型关系的库，函数没有真的装载图像。按前言运行 `type_lab.py`。mypy 2.5.0 接受第一处调用，在第二处给出 `arg-type`。解释器却能执行到结尾。把最后一行换成 `draw(Array[Width, Height]())`，仍报错。这一次数量恰好对上，错在轴的次序。

### 4. 让尾部原样通过

普通类型变量占一个位置。如果 `batch` 只接受照片，逐个写出轴就够了。现在让它也能接收单轴向量。输入的轴数变了，输出仍满足一个不变量：去掉第一轴，剩下的轴与输入逐个对应。`Shape` 用来记这一整串类型，`*Shape` 把它们放回参数列表。

### 5. 两种拼法

从 `typing` 导入 `Unpack` 后，`Unpack[Shape]` 也能表达展开。读到 `Generic[Unpack[Shape]]`，可以和上例的 `Generic[*Shape]` 对照。无论哪一种，都没有把照片的实际高度写进类型。入口还得检查数组的 `shape`，例如同时要求两轴及尺寸 `(480, 640)`。

### 6. 和 tuple 的差异

`tuple[int, str]` 表示一个 tuple 值的结构。

`TypeVarTuple` 表示泛型参数列表的结构。

它工作在类型参数层面。

### 7. 限制

PEP 646 对使用位置保持保守。

同一类型参数列表最多只能有一个 `TypeVarTuple`，使用时必须 unpack；否则类型检查器无法判断参数该如何分配。

`TypeVarTuple` 也不是普通 TypeVar 的直接替代品。

### 8. gradual typing

未参数化的 variadic generic 可以和已参数化版本共存。

这让复杂泛型库能逐步迁移，不要求用户一次写全所有形状参数。

### 9. 示例

文件：

```text
pep-book/examples/variadic_generics_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/variadic_generics_example.py
```

示例展示 `TypeVarTuple`、`Unpack` 和参数化泛型的运行时元信息。

### 10. 工程结论

适合：

```text
数组和张量库
维度安全 API
schema 类型建模
高阶泛型库
```

多数应用层代码只需要读懂，不需要频繁编写。

PEP 646 是历史设计文档。TypeVarTuple 和 Unpack 的当前规则，应以 typing specs 和 Python `typing` 文档为准。

<a id="exercise-33"></a>

### 练习：两张正方形照片

把两根轴都标成 `int`，再交换它们，检查器还能识别吗？改回有名字的轴就能验证像素数吗？

对照答案：两个位置都是 `int` 时，交换不改变类型。独立的轴类型能保住次序，却不会测量像素。正方形转置甚至连尺寸都不变，若还要检查方向，须有可靠的轴标签或内容约定。

### 参考资料

- PEP 646: https://peps.python.org/pep-0646/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python TypeVarTuple docs: https://docs.python.org/3/library/typing.html#typing.TypeVarTuple

[返回目录](#contents)

<a id="chapter-34"></a>

## 第 34 章 PEP 673：Self 类型

### 1. 本章问题

很多 API 会返回 `self`，尤其是 builder 和 fluent API。麻烦的是：子类调用基类方法后，类型检查器是否还能知道它仍然是那个子类。

PEP 673 的标题是 `Self Type`，目标版本是 Python 3.11。

它让返回当前实例类型的 API 不再需要手写 bound TypeVar。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 673 |
| Title | Self Type |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.11 |

`Self` 位于 `typing` 模块。

### 3. 旧写法

```python
from typing import TypeVar

SelfShape = TypeVar("SelfShape", bound="Shape")

class Shape:
    def set_scale(self: SelfShape, scale: float) -> SelfShape:
        self.scale = scale
        return self
```

这种写法能保留子类类型，但很重。

### 4. Self 写法

```python
from typing import Self

class Shape:
    def __init__(self, scale: float = 1.0) -> None:
        self.scale = scale

    @classmethod
    def from_config(cls, config: dict[str, float]) -> Self:
        return cls(config["scale"])

    def set_scale(self, scale: float) -> Self:
        self.scale = scale
        return self
```

`Self` 等价于绑定到当前类的 TypeVar。

### 5. fluent API

```python
class Circle(Shape):
    def set_radius(self, radius: float) -> Self:
        self.radius = radius
        return self
```

`Circle().set_scale(2.0)` 之后仍应被视作 `Circle`。

这让链式调用保持精确类型。

### 6. classmethod

```python
circle = Circle.from_config({"scale": 2.0}).set_radius(4.0)
print(type(circle).__name__, circle.scale, circle.radius)
```

输出 `Circle 2.0 4.0`。`from_config` 里的 `cls` 收到 `Circle`，接着才能调用子类独有的 `set_radius`。

Self 比 `cls: type[SelfT]` 写法更直观。

#### 一行代码就能拆穿工厂的承诺

下面是独立反例，请另开一个文件：

```python
from typing import Self

class Shape:
    @classmethod
    def make(cls) -> Self:
        return Shape()

class Circle(Shape):
    def radius(self):
        return 1

item = Circle.make()
print(type(item).__name__)
```

按标注，调用者可以接着写 `item.radius()`。实际打印 `Shape`，再调用就报 `AttributeError`。mypy 在工厂的 `return Shape()` 处报告 `return-value`。若子类都能无参构造，换成 `return cls()` 就能履约。若工厂的职责恰恰是把各种输入归一为基类，请直接声明 `-> Shape`，在类体内注意前向引用。

### 7. 参数和属性

下面重新定义 `Shape`，沿用 `from typing import Self`。比较前要先给两个实例的 `scale` 赋值。

```python
class Shape:
    scale: float
    def same_scale(self, other: Self) -> bool:
        return self.scale == other.scale
```

```python
class Node:
    next: Self | None
```

`other: Self` 按接收者的静态类型约束参数，并不要求两个对象的运行时类型完全相等。若 `Circle` 继承这里的 `Shape`，`Circle().same_scale(Shape())` 就不满足约定；想接受任意形状，参数应标为 `"Shape"`。

### 8. 无效位置

`Self` 只能在类上下文中使用。

不适合：

```text
类外函数
staticmethod
metaclass
Self[int]
类型别名里裸用 Self
```

需要这些形态时，用显式类型或 TypeVar。

### 9. 示例

文件：

```text
pep-book/examples/self_type_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/self_type_example.py
```

示例展示链式 API 和 classmethod 工厂。

### 10. 工程结论

适合 Self：

```text
builder
fluent API
返回 self 的 mutator
classmethod 工厂
自引用结构
```

如果方法返回固定基类或另一个类，不要标成 `Self`。

PEP 673 是历史设计文档。Self 的当前规范看 typing specs，运行时入口看 Python 的 `typing.Self` 文档。

<a id="exercise-34"></a>

### 练习：子类要求必填半径

若 `Circle` 的构造器必须给半径，直接改成 `cls()` 就够了吗？

对照答案：仍会缺实参。要统一构造约定、传入半径或让子类覆写工厂。`Self` 只表达返回对象与接收者的类型关系。

### 参考资料

- PEP 673: https://peps.python.org/pep-0673/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Python Self docs: https://docs.python.org/3/library/typing.html#typing.Self

[返回目录](#contents)

<a id="chapter-35"></a>

## 第 35 章 PEP 695：类型参数语法

### 1. 本章问题

旧式泛型写法先在模块里造 `TypeVar`，再在函数、类或别名里引用它。类型参数明明属于声明本身，却常常散落在声明之外。

PEP 695 的标题是 `Type Parameter Syntax`，目标版本是 Python 3.12。

它是本书类型系统部分的收尾章节。前面几章已经讨论了 `ParamSpec`、`TypeVarTuple` 和旧式 `TypeVar` 的写法，PEP 695 把类型参数声明放进函数、类和类型别名现场。`Union` 和 `Self` 仍是各自独立的类型表达能力，不属于 PEP 695 的类型参数列表。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 695 |
| Title | Type Parameter Syntax |
| Status | Final |
| Type | Standards Track |
| Topic | Typing |
| Python-Version | 3.12 |

PEP 695 页面说明它是历史文档。现行类型规范要看 typing spec 和 Python 文档。

### 3. 旧泛型声明

PEP 695 之前，泛型函数和类通常依赖 `TypeVar`：

```python
from typing import Generic, TypeVar

T = TypeVar("T")

def first(items: list[T]) -> T:
    return items[0]

class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value
```

这套写法能表达泛型，但 `T` 的声明离使用点较远。读代码时要在模块顶部、函数签名和类继承列表之间跳转。

### 4. 新类型参数列表

PEP 695 允许把类型参数写在名称后：

```python
def first[T](items: list[T]) -> T:
    return items[0]
```

类也一样：

```python
class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value
```

类型参数属于当前声明。这个作用域变化能减少旧式 `TypeVar` 在模块级别扩散的问题。

### 5. type 语句

PEP 695 引入 `type` 语句：

```python
type JsonObject = dict[str, object]
type Response[T] = dict[str, T] | list[T]
```

这里的 `type` 是软关键字。类型别名在运行时对应 `typing.TypeAliasType`，值采用惰性求值。

这个设计让“类型别名”从约定变成语法结构。工具不再需要靠上下文猜测某个赋值是不是类型别名。

惰性求值发生在别名的 `__value__` 被访问时，不是说普通变量赋值也会惰性执行。

### 6. 上界和约束

上界写法：

```python
class TextBox[T: str]:
    ...

class MyStr(str):
    pass

def bounded[Item: str](value: Item) -> Item:
    return value
```

约束写法：

```python
class AnyStrBox[T: (str, bytes)]:
    ...

def constrained[Item: (str, bytes)](value: Item) -> Item:
    return value
```

它们对应旧式 `TypeVar("T", bound=str)` 和 `TypeVar("T", str, bytes)`。

把 `MyStr` 定义为 `str` 的子类，给两个原样返回实参的泛型函数各传一次 `MyStr("a")`。两次调用都合法。差别在推断结果：上界允许保留 `MyStr`；候选约束会选定 `str`，调用者不能再靠返回类型访问子类独有的方法。 用 `type_lab.py` 里两条 `reveal_type` 语句对照，mypy 2.5.0 的检查目标设为 3.12。

### 7. 高级类型参数

`TypeVarTuple` 使用 `*`：

```python
class Array[*Shape]:
    ...
```

下面只读签名，`ParamSpec` 使用 `**`：

```python
from collections.abc import Callable

def add_logging[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    ...
```

PEP 695 没有抹掉这些高级概念。它给它们提供了统一入口。

### 8. 不要混用 Generic

使用新语法后：

```python
class Box[T]:
    ...
```

不要再写：

```python
from typing import Generic

class Box[T](Generic[T]):
    ...
```

PEP 695 规定这种混用会产生运行时错误。

### 9. 迁移策略

Python 3.12 之前不能解析 PEP 695 语法。多版本库需要继续使用旧写法，或在工具和目标版本都支持的独立存根中尝试新语法。

Python 3.12 及以后，新代码可以优先写类型参数列表。迁移旧代码时要同步检查：

```text
运行时 Python 版本
类型检查器版本
CI 矩阵
打包声明里的 Requires-Python
公开泛型 API 的方差行为
```

旧式 `TypeVar(..., covariant=True)` 或 `contravariant=True` 依赖显式方差时，不能机械替换成新语法；新语法会使用方差推断，必须跑类型检查器和下游兼容测试。

### 10. 示例

文件：

```text
pep-book/examples/type_parameter_syntax_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/type_parameter_syntax_example.py
```

示例在 3.11 确认 `SyntaxError`，在 3.12 及以上执行新声明，并核对 `Box.value` 为 42。

#### 从语法检查走到第一次调用

同一段 `def first[Item](items: list[Item]) -> Item: ...` 在 3.11 编译就失败。把它缩进 `if sys.version_info >= (3, 12):` 也无济于事，整个文件得先能解析。示例特意把新语法放进字符串，分别验证编译失败和新解释器的真实调用。它不是建议库作者靠拼字符串发版。

把 `first([3])` 赋给 `int`，mypy 以 3.12 为目标检查通过。换成 `first(["3"])`，推断结果变成 `str`，赋值处报 `assignment`。到这里才分别检验了语法、调用和类型关系。

### 11. 工程结论

PEP 695 改善的是泛型声明的局部性。类型参数写在声明位置，读者不用先扫描模块级 `TypeVar`。`type` 语句让类型别名成为清晰语法节点。对于已经采用类型检查的大型项目，这能减少很多类型层面的噪声。

具体说，读者不必先到模块顶部找 `T = TypeVar("T")`，工具也能直接识别 `type Response[T] = ...` 是类型别名。

<a id="exercise-35"></a>

### 练习：能否在兼容分支中先用新声明？

公共模块仍要在 3.11 导入。怎样逐步试用 3.12 写法？

对照答案：公共模块先保留 `TypeVar`。若拆成独立的新版本模块，确保旧解释器不会导入或要求编译它，并在两版 CI 上验证打包和导入。存根同样要核对工具与目标版本。

### 参考资料

- PEP 695: https://peps.python.org/pep-0695/
- Typing generics spec: https://typing.python.org/en/latest/spec/generics.html
- Typing aliases spec: https://typing.python.org/en/latest/spec/aliases.html
- Python type parameter lists: https://docs.python.org/3/reference/compound_stmts.html#type-params
- Python type statement: https://docs.python.org/3/reference/simple_stmts.html#the-type-statement
- Python TypeAliasType docs: https://docs.python.org/3/library/typing.html#typing.TypeAliasType

[返回目录](#contents)

# 第五部分：打包、构建与项目元数据

从一台机器上的两个 Python 开始。第 39 章运行一次完整实验，得到一个能安装的教学包 reading-card。第 37 章先教你拆它，后面再查应用依赖、命令入口和锁文件。读到每一次失败，先问：现在运行的是谁的代码，装包的目标又是哪一个环境？请把这次构建的日志留到第 44 章。到时候源码已经改了，命令也改了名字。再装一次锁文件指向的包，新进程会说 `first` 还是 `second`？答案就在最早那份构建记录里。

<a id="chapter-36"></a>

## 第 36 章 PEP 405：venv 和项目环境

### 1. 本章问题

Python 项目里最容易失控的，往往是解释器环境：哪个项目装了哪个包，哪个脚本到底用的是哪个 Python。

PEP 405 的标题是 `Python Virtual Environments`，目标版本是 Python 3.3。

从本章开始，书稿进入“打包、依赖与项目结构”部分。venv 是这部分最底层的一块：先有可隔离的解释器环境，后面的 wheel、版本约束、构建后端才有稳定落点。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 405 |
| Title | Python Virtual Environments |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

用户入口：

```bash
python -m venv .venv
```

### 3. pyvenv.cfg

PEP 405 定义了虚拟环境识别方式。解释器启动时，会在可执行文件旁边或上一级目录查找 `pyvenv.cfg`。

典型内容：

```text
home = /path/to/base/python
include-system-site-packages = false
version = 3.11.13
```

`home` 指向基础 Python 安装。解释器据此区分虚拟环境和基础环境。

### 4. prefix 与 base_prefix

虚拟环境中：

```python
import sys

print(sys.prefix)
print(sys.base_prefix)
```

在 CPython 3.11 的标准 `venv` 里，正常启动会加载 `site`，`sys.prefix` 指向虚拟环境，`sys.base_prefix` 指向基础解释器。加 `-S` 跳过 `site`，这两个值可能相同。CPython 3.14 改在路径初始化时设置前缀，同样的虚拟环境测试即使加 `-S` 也能看出区别。

判断是否在 venv 中：

```python
in_venv = sys.prefix != sys.base_prefix
```

因此，拿第 43 章的 `-S` 实验诊断环境时，先记下 Python 版本和启动参数，再比较前缀。

### 5. 路径拆分

PEP 405 的布局规则可以概括为：

```text
stdlib：基础 Python
headers：基础 Python
site-packages：虚拟环境
```

这样做能避免复制完整标准库，又能保持项目依赖隔离。

一个很小的虚拟环境可以只包含：

```text
Python 可执行文件或符号链接
pyvenv.cfg
site-packages
激活脚本
```

### 6. activation 的角色

以下命令以 Bash 和 POSIX 路径为例，假设当前目录已有要运行的 `app.py`。激活脚本主要修改 shell 环境：

```bash
source .venv/bin/activate
```

它会把 `.venv/bin` 放到 `PATH` 前面。脚本运行时，也可以直接调用解释器：

```bash
.venv/bin/python -m pip install packaging
.venv/bin/python app.py
```

自动化场景建议使用显式路径，少依赖 shell 当前状态。

### 7. system site packages

默认情况下，venv 不读取系统 `site-packages`。

如果配置：

```text
include-system-site-packages = true
```

系统包路径会被加入搜索路径，但虚拟环境自己的包优先。

工程项目通常保持默认隔离。打开该选项前，应确认系统包是受控输入。

### 8. 多版本环境

要并用两个版本，先准备好对应的基础解释器，再分别创建环境。激活已有环境不会就地升级其中的 Python。

示例：

```bash
python3.11 -m venv .venv-3.11
python3.12 -m venv .venv-3.12
```

调用时指定解释器：

```bash
.venv-3.11/bin/python -V
.venv-3.12/bin/python -V
```

这比只依赖 `python` 命令更容易复现。

#### 装好了，导入却失败了

接下来的教学项目叫 `reading-card`，可导入的模块叫 `card`。先不激活环境，直接在仓库根目录核对目标：

```bash
.venv-3.11/bin/python -c "import sys; print(sys.executable, sys.prefix, sys.base_prefix)"
.venv-3.11/bin/python -m pip --version
.venv-3.11/bin/python -m pip show packaging
```

第一行指明进程和环境，第二行列出这个解释器找到的 pip，第三行看本书示例依赖的安装位置。若终端里的 `pip show` 有结果，编辑器运行第二、三行却找不到包，先比较两边的 `sys.executable`。还没必要卸载任何东西。第 39 章另建临时环境，把这两个名字不同的发行包和模块放进去。

### 9. 示例

文件：

```text
pep-book/examples/venv_layout_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/venv_layout_example.py
```

示例只读取当前环境信息。

### 10. 工程结论

PEP 405 让虚拟环境成为标准库的一部分。它通过 `pyvenv.cfg` 和 `sys.prefix` 规则定义解释器身份，通过独立 `site-packages` 隔离项目依赖。理解这套布局后，可以用脚本可靠地创建、检测和切换环境。

PEP 405 是标准库 venv 的设计来源；当前互操作细节应同时看 Python `venv` 文档和 PyPA 的 Python Virtual Environments 规范。

<a id="exercise-36"></a>

### 练习：提示符显示已激活，仍有可能装错吗？

脚本写死了另一个解释器的绝对路径，激活后它会跟着变吗？

对照答案：不会。激活主要调整当前 shell 的搜索路径。用脚本实际调用的解释器查前缀和 `-m pip`，再决定是换入口还是换安装目标。

### 参考资料

- PEP 405: https://peps.python.org/pep-0405/
- Python venv docs: https://docs.python.org/3/library/venv.html
- PyPA Python Virtual Environments: https://packaging.python.org/en/latest/specifications/virtual-environments/

[返回目录](#contents)

<a id="chapter-37"></a>

## 第 37 章 PEP 427：wheel 格式

### 1. 本章问题

源码包回答“怎样构建”，wheel 回答“构建完成后怎样安装”。把这两件事分开，pip 才能在很多场景里跳过本地构建。

本章用 `demo_pkg` 拆文件名，用第 39 章实际构建的 `reading_card` 查内容。两者不是同一个包。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 427 |
| Title | The Wheel Binary Package Format 1.0 |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

wheel 文件扩展名是 `.whl`，物理格式是 ZIP。

### 3. 文件名结构

示例：

```text
demo_pkg-0.1.0-py3-none-any.whl
```

基本信息：

```text
demo_pkg：项目名
0.1.0：版本
py3：Python 标签
none：ABI 标签
any：平台标签
```

安装器可以用标签判断兼容性。

### 4. .dist-info

wheel 中必须包含 `.dist-info` 目录。常见文件：

```text
METADATA
WHEEL
RECORD
```

`METADATA` 保存项目元数据。`WHEEL` 保存 wheel 格式信息和标签。`RECORD` 保存文件清单、哈希和大小。 注意它自己的那一行：`RECORD,,` 后两个字段留空，文件不为自身记录哈希。

PEP 427 要求安装器校验 `RECORD` 中带哈希的文件。

### 5. 安装过程

PEP 427 把安装分为两个概念阶段：

```text
unpack：解包 wheel
spread：把文件分发到目标位置
```

wheel 内部结构接近安装后的布局，但安装器仍要处理脚本入口、数据文件、路径记录等细节。

### 6. 不包含什么

wheel 不要求包含：

```text
setup.py
setup.cfg
.pyc
```

这点很重要。wheel 是构建后的安装格式，不是源码构建配方。

### 7. wheel 与 egg

PEP 427 对比了 wheel 和 egg。

wheel 面向安装，egg 更偏向可导入格式。虽然部分纯 Python wheel 可以被 ZIP import 机制读取，但 PEP 不建议把 wheel 当运行时导入容器。

### 8. 工程影响

有满足版本要求且标签匹配的 wheel 时，安装器可以跳过本地构建。纯 Python 包收益是速度和元数据一致性。带 C 扩展的包收益更大：用户机器不必具备完整编译环境。

维护项目时，应关注：

```text
能否构建 wheel
wheel 标签是否准确
METADATA 是否包含正确依赖
RECORD 是否完整
```

#### 对照一次真实产物

先记下第 39 章实验打印的 `reading_card-1.0-py3-none-any.whl`。末三段是兼容标签：Python 3、不要求特定 ABI、平台不限。实验用 `parse_wheel_filename` 取出标签集合，再和当前环境的 `sys_tags()` 求交集。若文件改为只提供 `cp312-cp312-win_amd64` 那种构建，我的 Linux CPython 3.11 就不能选它。

实验在退出时删掉临时目录。直接查保存的日志：搜 `Tag:` 看 `WHEEL` 的目标，搜 `card.py,` 找 `RECORD` 里收录的模块，再搜 `Requires-Dist:` 看 `METADATA` 的依赖声明。安装后测试导入时要离开源码目录，免得刚好导入手边的文件。

### 9. 示例

文件：

```text
pep-book/examples/wheel_inspection_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/wheel_inspection_example.py
```

示例会生成一个临时 wheel 并读取内部结构。

### 10. 工程结论

PEP 427 标准化了 Python 的安装产物。wheel 用文件名标签表达兼容性，用 `.dist-info` 保存元数据，用 `RECORD` 支持完整性校验。理解 wheel，可以更准确地拆分构建问题和安装问题。

PEP 427 是历史设计文档。wheel 格式的当前规范，应以 PyPA 的 Binary distribution format 为准。

例如 license 文件在 wheel 内的放置、部分签名文件的历史处理、name/version 规范化等细节，都应回到当前 PyPA 规范确认。

<a id="exercise-37"></a>

### 练习：把文件名改成 any 有用吗？

一个带 Windows 二进制扩展的 wheel 在 Linux 被跳过，直接改名可以解决吗？

对照答案：不能。改名不会重新编译扩展，标签可能与内容不符。找适用的构建或在具备工具链的目标上从源码构建。即使标签匹配，还得核对 Python 版本约束等条件。

### 参考资料

- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/

[返回目录](#contents)

<a id="chapter-38"></a>

## 第 38 章 PEP 440/508：版本号与依赖说明

### 1. 本章问题

一行依赖声明看起来像字符串，其实里面有版本排序、约束求值、extras 和环境条件。工具只有读懂这门小语言，才能做稳定解析。

本章合读 PEP 440 和 PEP 508。

PEP 440 定义版本号和版本约束。PEP 508 定义依赖声明语法。二者共同支撑 `pyproject.toml`、`requirements.txt`、构建后端和依赖解析器。

### 2. 资料卡

| 字段 | PEP 440 | PEP 508 |
| --- | --- | --- |
| Title | Version Identification and Dependency Specification | Dependency specification for Python Software Packages |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 508 页面提示：它是历史文档，当前规范在 packaging.python.org 的 Dependency specifiers 页面。

### 3. PEP 440 解决什么

版本号不能按普通字符串处理。

```text
1.10
1.2
1.2.post1
1.2rc1
```

PEP 440 给版本标识符、排序规则和约束表达式一套统一语义。

常见约束：

```text
>=1.2
>=1.2,<2
~=1.4
==1.4.*
!=1.4.5
```

`~=` 表示兼容版本约束。`==1.4.*` 表示前缀匹配。`===` 是任意相等比较，使用场景很窄。

更精确地说，`~=1.4` 近似 `>=1.4, ==1.*`，`~=1.4.5` 近似 `>=1.4.5, ==1.4.*`。

### 4. 预发布、后发布、本地版本

PEP 440 也覆盖：

```text
1.0a1
1.0b1
1.0rc1
1.0.post1
1.0.dev1
1.0+local
```

这些版本形态会影响依赖解析。比如预发布版本是否参与候选集，取决于约束和工具策略。

试着把两个看似相近的版本号交给 `packaging`，依次读规范拼法、公共部分和本地段：

```python
from packaging.version import Version

for raw in ("1.0.0-alpha", "1.0.0+build"):
    version = Version(raw)
    print(version, version.public, version.local)
```

第一行是 `1.0.0a0 1.0.0a0 None`。`1.0.0-alpha` 是公共预发布版本的非规范拼法，省略的序号按 0 处理。第二行是 `1.0.0+build 1.0.0 build`。这里的加号引出本地段，不宜照搬 SemVer 对构建元数据的解释。

### 5. PEP 508 解决什么

PEP 508 定义依赖声明这一整行：

```text
requests[security,tests] >= 2.8.1, == 2.8.* ; python_version < "3.12"
```

拆开看：

```text
requests：分发包名
security,tests：extras
>= 2.8.1, == 2.8.*：版本约束
python_version < "3.12"：环境标记
```

这里写的是有名称的依赖声明。extras 选择该发行包提供的可选依赖，并非第 44 章供开发环境使用的 `[dependency-groups]`。

### 6. URL 依赖

PEP 508 支持：

```text
pip @ https://github.com/pypa/pip/archive/main.zip
```

URL 依赖适合内部项目、临时验证或受控环境。公共库需要谨慎，因为它会把解析、缓存、审计和镜像策略变得复杂。

### 7. 环境标记

marker 是布尔表达式：

```text
python_version >= "3.11"
sys_platform == "linux"
platform_machine == "x86_64"
```

当 marker 求值为 false 时，工具可以忽略这条依赖。未知变量应报错，避免拼写错误被静默吞掉。

`extra` 是特殊上下文变量，主要在项目元数据的 optional dependencies 等场景里由工具定义；不应把它当成 `python_version` 或 `sys_platform` 这样的普通环境字段随处使用。

### 8. 工程写法

库项目常见写法：

```text
requests>=2.31,<3
typing-extensions>=4.12; python_version < "3.12"
uvloop>=0.19; sys_platform != "win32"
```

应用项目可以通过锁文件固定完整依赖图。库项目应尽量表达兼容范围，给下游解析器留下选择空间。

#### 先算一遍，再请工具核对

从 `1.1、1.2、1.8、2.0` 中按 `>=1.2,<2` 筛选，留下 1.2 和 1.8。把上界改为 `<1.8`，只剩 1.2。若要求还有 `python_version >= "3.11"`，在 3.10 上连这条需求都不适用，并非所有候选版本都坏了。

```python
from packaging.markers import Marker
from packaging.specifiers import SpecifierSet

versions = ["1.1", "1.2", "1.8", "2.0", "1.9rc1"]
spec = SpecifierSet(">=1.2,<2")
print(list(spec.filter(versions, prereleases=False)))
print(list(spec.filter(versions, prereleases=True)))
marker = Marker('python_version >= "3.11"')
print([marker.evaluate({"python_version": ver}) for ver in ("3.10", "3.11")])
```

这段程序的第二行输出比第一行多 `1.9rc1`，最后是 `[False, True]`。这里显式指定预发布策略，只看候选过滤。实际解析还得合并其他包提出的要求。实验使用 `packaging`，所以在项目依赖中直接声明它，不指望其他工具顺便安装。

### 9. 示例

文件：

```text
pep-book/examples/version_dependency_specifier_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/version_dependency_specifier_example.py
```

示例使用 `packaging` 解析版本、specifier、requirement 和 marker。

### 10. 工程结论

PEP 440 提供版本排序与匹配规则。PEP 508 提供依赖项语法。二者合在一起，让依赖声明能被工具可靠解析、比较和求值。工程上写清版本范围与环境条件，能显著减少跨平台安装问题。

PEP 440 和 PEP 508 都应作为历史设计文档来读。版本和依赖声明的当前规范，以 PyPA 的 Version specifiers 和 Dependency specifiers 为准。

<a id="exercise-38"></a>

### 练习：发行号能当小数吗？

若另有稳定版 1.10，它在 1.8 之前还是之后？换了上界还能入选吗？

对照答案：分段按数字比较，10 大于 8。它满足原约束，却不满足 `<1.8`。

### 参考资料

- PEP 440: https://peps.python.org/pep-0440/
- PEP 508: https://peps.python.org/pep-0508/
- PyPA Version specifiers: https://packaging.python.org/en/latest/specifications/version-specifiers/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/

[返回目录](#contents)

<a id="chapter-39"></a>

## 第 39 章 PEP 517/518：构建后端和 pyproject.toml

### 1. 本章问题

前面几章已经讨论了 wheel、版本约束和依赖声明。到了构建阶段，问题换了一层：安装工具拿到一个源码目录后，怎样知道该先准备哪些构建依赖，又该调用哪个构建系统？

本章的主问题是：Python 打包生态怎样从可执行的 `setup.py` 入口，走向 frontend/backend 分工明确的构建协议？

### 2. 旧入口为什么会绕成圈

想象一个源码包还没有 wheel，pip 必须先构建它。

可构建它本身又可能需要 setuptools、wheel、Cython，甚至某个项目自己的构建后端。问题就卡在这里：pip 要怎么知道这些构建依赖？

老路通常绕到 `setup.py`。工具执行它，试图从里面拿到构建信息。

这条路有一个鸡生蛋问题。执行 `setup.py` 可能就需要先安装构建依赖；但我们正是为了知道构建依赖才去执行它。

### 3. PEP 518：先把构建依赖放到静态位置

PEP 518 先把这个问题拆出来：项目需要一个静态位置，提前声明最小构建需求。

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
```

这段 TOML 的价值不在字段多漂亮，而在它可以先读。

这里的 `wheel` 只是示例依赖，不是所有现代 setuptools 项目都必须显式写它。重点是：构建依赖被放到了工具能提前读取的位置。

frontend 不必先执行项目代码，就能知道要创建什么构建环境，先安装哪些构建依赖。

这里的 frontend 是用户直接调用的工具，比如 pip 或 build。它负责准备环境、装依赖、调用构建接口。

### 4. PEP 517：把构建后端标准化

只知道依赖还不够。Python 生态里不只有 setuptools。flit、hatchling、poetry-core 都可能成为构建实现。

PEP 517 接着把“谁来构建”写进同一个表。

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

build backend 是生成 wheel 或 sdist 的实现。frontend 不需要理解每个 backend 的内部配置，只要按标准 hook 调用它。

下面是钩子签名，不是实现。除了构建入口，还有查询额外需求和预先准备元数据的可选钩子：

```python
def get_requires_for_build_wheel(config_settings=None):
    ...

def get_requires_for_build_sdist(config_settings=None):
    ...

def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    ...

def build_sdist(sdist_directory, config_settings=None):
    ...

def prepare_metadata_for_build_wheel(metadata_directory, config_settings=None):
    ...
```

`get_requires_for_build_wheel` 和 `get_requires_for_build_sdist` 允许 backend 声明构建 wheel 或 sdist 还需要的额外依赖。`[build-system].requires` 是 bootstrap 构建依赖；hook 返回的是更具体构建步骤可能需要的补充依赖。

`build_wheel` 生成 wheel，`build_sdist` 生成源码分发，`prepare_metadata_for_build_wheel` 允许 frontend 在完整构建前先拿元数据。

这组 hook 不是为了让函数名更统一。它改变的是责任边界。

### 5. frontend/backend 的边界

以 pip 默认的隔离构建为例，前端负责：

```text
创建隔离构建环境
安装构建依赖
调用标准 hook
接收 wheel 或 sdist
```

backend 负责：

```text
读取项目配置
处理构建细节
生成构建产物
提供元数据
```

这个拆分让 pip 这类工具不必内置每个构建系统的细节，也让新的 backend 不必伪装成旧的 `setup.py` 接口。

### 6. build isolation 解决的鸡生蛋问题

`[build-system]` 的实际收益不只是“配置集中”。frontend 可以先读静态 TOML，创建隔离构建环境，再安装 `requires` 中声明的构建依赖，最后调用 backend hook。

这避开了旧路里的循环：

```text
想执行 setup.py 获取构建信息
执行 setup.py 又需要先安装构建依赖
构建依赖却藏在 setup.py 运行逻辑里
```

隔离构建环境还减少了另一个问题：用户当前环境里偶然安装的包，不应悄悄影响源码包能否构建。构建是否成功，应该尽量由项目声明的构建需求决定。

#### 实验：装过的包怎么又找不到了？

教学项目 `reading-card` 只有一个模块。为了看清导入时机，我在 setuptools 前放了一层薄薄的后端 `bridge.py`，先导入 `packaging`，再把钩子交给 `setuptools.build_meta`。普通项目若无此需求，不必多包这一层。

下面只是配置节选。包括命令入口和依赖组的完整初始配置见 `pep-book/tools/packaging_lab.py` 的 `PROJECT`，脚本会在临时目录里自动生成项目。

```toml
[build-system]
requires = ["setuptools==84.2.1"]
build-backend = "bridge"
backend-path = ["."]

[project]
name = "reading-card"
version = "1.0"
dependencies = ["packaging==26.4"]
```

按前言准备专项环境和本地 wheel 目录。在仓库根目录激活环境后，用 `python pep-book/tools/packaging_lab.py wheelhouse > lab.log 2>&1` 保存输出。等脚本成功退出，再从日志第一条调用 `pip wheel` 的命令开始读。`Getting requirements to build wheel` 阶段已有 `No module named 'packaging'`，最后才是 `Cannot import 'bridge'`。只看末行，很容易去改原本正确的模块名。

```text
pip 读 build-system.requires → 隔离环境装入 setuptools
   → 导入 bridge → 缺 packaging，尚未取得动态构建需求
   → 补齐 requires 后重试 → 取需求 → 生成元数据 → 生成 wheel
安装端读 wheel 的 Requires-Dist → 为应用准备运行依赖
```

脚本随后把 `"packaging==26.4"` 也列进上方的 `requires`。第二次构建得到 `reading_card-1.0-py3-none-any.whl`。查日志里的归档内容，`METADATA` 仍列出应用声明的 `packaging`，不列 `setuptools`。同一个名字出现两次是因为安装时间不同；实验特意保留运行依赖以便对照，若只有后端用它，就不必让用户也安装。

### 7. 为什么不直接继续用 setup.py

`setup.py` 曾经合理。它给 Python 项目一个可编程入口，能处理复杂构建。

问题是可执行入口也把依赖发现、环境准备和构建行为缠在了一起。

今天更准确的说法是：`setup.py` 作为 setuptools 配置文件并没有被简单废弃；不推荐的是直接运行 `python setup.py install/develop/sdist/bdist_wheel` 这类命令，把构建和安装绕回旧入口。

PEP 517/518 没有否定复杂构建，而是把复杂性放回 backend，把 frontend 和 backend 之间的协议固定下来。

没有 `pyproject.toml` 或没有指定 `build-backend` 时，前端可能选用默认的兼容后端。不要据此断定前端一定会直接运行 `setup.py` 命令；回退策略要对照具体工具和版本。

### 8. 今天怎么判断

现代项目至少应该能写出这样的构建声明：

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
```

或者：

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

选 backend 时，我们不只看命令短不短。更该看它是否支持项目需要的元数据、包发现、扩展模块、editable install、动态版本和发布流程。

读 PEP 517/518 时，需要把它们当成设计记录。今天查 `[build-system]`、`build-backend`、hook 行为和 `pyproject.toml` 的当前互操作细节，应回到 PyPA 的当前规范和工具文档。

### 9. 示例

文件：

```text
pep-book/examples/build_backend_pyproject_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/build_backend_pyproject_example.py
```

运行后重点观察：frontend 在执行项目代码前，就能从 TOML 里读到哪些构建信息。

### 10. 资料卡

| 字段 | PEP 517 | PEP 518 |
| --- | --- | --- |
| Title | A build-system independent format for source trees | Specifying Minimum Build System Requirements for Python Projects |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

这两份 PEP 是现代 Python 构建协议的设计记录。当前 `pyproject.toml` 表结构、build-system interface 和具体 frontend 行为，应结合 PyPA specification 与工具文档阅读。

<a id="exercise-39"></a>

### 练习：能靠动态钩子自救吗？

若只在 `get_requires_for_build_wheel` 的返回列表里补上缺包，原实验能通过吗？

对照答案：不能。调用钩子前先得导入定义它的后端。要么补静态构建依赖，要么把那次导入推迟到前端装好动态需求以后。关闭隔离能改变现象，却没有修好项目声明。

### 参考资料

- PEP 517: https://peps.python.org/pep-0517/
- PEP 518: https://peps.python.org/pep-0518/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA build-system table: https://packaging.python.org/en/latest/specifications/pyproject-toml/#declaring-build-system-dependencies-the-build-system-table
- pip 构建流程： https://pip.pypa.io/en/stable/reference/build-system/

[返回目录](#contents)

<a id="chapter-40"></a>

## 第 40 章 PEP 621：项目元数据

### 1. 本章问题

构建系统可以很多，但项目名、版本、Python 要求、依赖和入口点不应该只属于某个后端的私有配置。PEP 621 要解决的是项目元数据的共同位置。

PEP 621 的标题是 `Storing project metadata in pyproject.toml`。

它把项目元数据标准化到 `[project]` 表中，衔接 PEP 517/518 提供的 `pyproject.toml` 基础。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 621 |
| Title | Storing project metadata in pyproject.toml |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

### 3. project 表

下面用不同片段介绍字段。不要把多个 `[project]` 表直接拼接。这里假设项目根目录已有 `README.md`：

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
description = "A tiny demo package"
readme = "README.md"
requires-python = ">=3.11"
dependencies = ["requests>=2.31,<3"]
```

这些字段映射到 Python package core metadata。

### 4. 常用字段

从 Poetry、setuptools 私有配置或 Flit 配置迁移时，可以先问：哪些信息是项目公共元数据，哪些只是某个 backend 或工具自己的配置。前者应尽量进入 `[project]`，后者仍留在 `[tool.*]` 或 backend 专属位置。

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
license = "MIT"
authors = [
  { name = "Ada", email = "ada@example.com" },
]
keywords = ["packaging", "demo"]
classifiers = [
  "Programming Language :: Python :: 3",
]
```

当前规范中，`license` 使用 SPDX license expression 字符串，必要时配合 `license-files`。PEP 621 早期的 `{ text = ... }` / `{ file = ... }` 表格写法已经不适合作为新项目示例。

`urls`：

```toml
[project.urls]
Homepage = "https://example.com"
Repository = "https://github.com/example/demo-pkg"
```

### 5. dependencies

以下是 `[project]` 节选，需与项目名和版本等字段合并。依赖项使用 PyPA Dependency specifiers 语法：

```toml
[project]
dependencies = [
  "requests>=2.31,<3",
  "typing-extensions; python_version < '3.12'",
]
```

可选依赖组：

```toml
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.5"]
docs = ["mkdocs>=1.6"]
```

### 6. entry points

命令行脚本：

```toml
[project.scripts]
demo = "demo_pkg.cli:main"
```

GUI 脚本和一般 entry point 也有对应表。

具体说，GUI 脚本使用 `[project.gui-scripts]`，一般 entry point 使用 `[project.entry-points]`。不要把 `console_scripts` 再嵌到 `[project.entry-points]` 下面；命令行脚本已经有 `[project.scripts]`。

### 7. dynamic

动态字段必须显式列出：

```toml
[project]
name = "demo-pkg"
dynamic = ["version"]
```

PEP 621 规定 `name` 不能动态生成。静态字段已经写出时，backend 必须尊重它，不能同时把它列入 `dynamic`。

#### 对着 wheel 找回声明

沿用 `reading-card`。打开第 39 章实验的输出，先看构建成功那一段。版本写到哪儿去了？命令 `read-card` 又在哪里？

| 输入位置 | 实际产物 | 这一步还没发生的事 |
| --- | --- | --- |
| project.version | METADATA 中的 Version: 1.0 | 没有安装任何命令 |
| project.dependencies | Requires-Dist: packaging==26.4 | 还没为用户安装依赖 |
| project.scripts | entry_points.txt 中的 read-card = card:main | 启动脚本由安装器生成 |
| dependency-groups.test | 不进这些发布字段 | 消费者不会自动加入测试组 |

再往后找第二处故意失败。保留 `version = "1.0"`，同时声明 `dynamic = ["version"]`，setuptools 在读取配置时拒绝为同一字段接受两种来源。与第 39 章第一次失败不同，这一次后端已经能导入，重装构建依赖不会解决矛盾。

### 8. 示例

文件：

```text
pep-book/examples/project_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/project_metadata_example.py
```

示例用 `tomllib` 读取 `[project]`。

### 9. 工程结论

PEP 621 给项目元数据一个标准位置。新项目应该优先把名称、版本、Python 要求、依赖、入口点和链接写入 `[project]`。动态字段要用 `dynamic` 明示，避免构建工具替用户猜。

PEP 621 是历史设计文档。`[project]` 元数据的当前规范，以 PyPA 的 pyproject.toml specification 为准。
当前规范已吸收 PEP 639 等后续变化。本章讲的是 PEP 621 建立的 `[project]` 基础边界，具体字段细节要回到 PyPA 当前规范确认。

<a id="exercise-40"></a>

### 练习：只删 version 行就够了吗？

保留动态声明，能否保证后端仍生成 1.0？

对照答案：不能。声明只是授权后端提供值，还要安排具体来源。若版本本来就固定，删掉动态列表里的 version 最直接，再构建核对 Version。

### 参考资料

- PEP 621: https://peps.python.org/pep-0621/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
- PyPA license expression spec: https://packaging.python.org/en/latest/specifications/license-expression/

[返回目录](#contents)

<a id="chapter-41"></a>

## 第 41 章 PEP 660：editable install 的现代接口

### 1. 本章位置

上一组打包章节已经把 wheel、构建 backend 和项目元数据连起来。PEP 660 接着处理开发时最常见的一条命令：`pip install -e .`。

PEP 660 的标题是 `Editable installs for pyproject.toml based builds (wheel based)`。

它补齐 PEP 517 留下的 editable install 能力，让 `pip install -e .` 可以通过现代 backend 实现。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 660 |
| Title | Editable installs for pyproject.toml based builds (wheel based) |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

### 3. editable install 目标

安装后：

```text
Python 源码仍从本地源码树导入
普通安装可见的元数据仍可见
入口点和依赖按安装结果生效
```

改 `.py` 文件通常不需要重新安装。改依赖、入口点、构建配置或 C 扩展时，需要重新安装或重新构建。

### 4. hook 接口

PEP 660 增加：

```python
def build_editable(wheel_directory, config_settings=None, metadata_directory=None):
    ...

def get_requires_for_build_editable(config_settings=None):
    ...

def prepare_metadata_for_build_editable(metadata_directory, config_settings=None):
    ...
```

它们对应 PEP 517 的 wheel 构建 hook。

### 5. editable wheel

`build_editable` 返回 wheel 文件名。这个 wheel 用作 backend 和 frontend 之间的临时通信产物。

PEP 660 要求它符合 PEP 427 wheel 格式，但不能发布、不能缓存、不能当作普通分发文件。

### 6. 元数据一致性

editable wheel 的 `Requires-Dist` 应该和普通 wheel 保持一致。PEP 660 允许增加 editable 机制自身需要的运行时依赖。

这使得 `importlib.metadata`、依赖信息和入口点尽量贴近普通安装。

### 7. 实现方式

backend 可以选择不同机制：

```text
.pth 文件
导入 hook
生成指向源码树的辅助代码
```

frontend 不需要理解每种实现细节，只处理 backend 交付的 editable wheel。

#### 把三种改动分开验收

`packaging_lab.py` 在临时环境中可编辑安装 `reading-card`。这里的 pip 是 26.1.2，后端转交给 setuptools 84.2.1。直接运行该环境的命令，避免终端命中另一份安装。

| 改动 | 不重装就试 | 再次可编辑安装后 |
| --- | --- | --- |
| 把 card.py 的 first 改成 second | 新进程打印 second | 仍打印 second |
| 把 read-card 更名为 new-card | 新入口不存在 | new-card 打印 second |
| 增加 wheel==0.48.0 作为应用需求 | 导入 wheel 失败 | 可以读取版本 0.48.0 |

实验特意从没有 wheel 包的环境起步。源码变了，指向源码的路径仍可用；入口文件要由安装器再生成，新增需求也得重新处理。长驻进程还可能持有第 17 章的模块缓存，不能拿一次文件保存当成热更新保证。

### 8. 示例

文件：

```text
pep-book/examples/editable_install_hooks_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/editable_install_hooks_example.py
```

示例创建临时 editable wheel，展示 `.pth` 和 `.dist-info`。

### 9. 工程结论

PEP 660 把 editable install 纳入现代构建协议。用户仍使用 `pip install -e .`，backend 通过标准 hook 交付一次性 editable wheel。调试时应关注 backend 支持、源码路径映射、入口点和元数据一致性。

<a id="exercise-41"></a>

### 练习：发布包也改了吗？

可编辑环境的新进程已经打印 `second`。现在另建一个空虚拟环境，装入第 39 章修改源码前打好的普通 wheel。启动新进程运行 `read-card`，会看到哪个词？

对照答案：在另一干净环境安装旧 wheel 仍得到 first。要把修改交付给用户，需要重新构建、按发行政策更新版本，再更新锁定记录。

### 参考资料

- PEP 660: https://peps.python.org/pep-0660/
- PEP 517: https://peps.python.org/pep-0517/
- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/

[返回目录](#contents)

<a id="chapter-42"></a>

## 第 42 章 PEP 668：externally managed environment

### 1. 本章位置

PEP 405 让项目可以拥有自己的虚拟环境。PEP 668 从另一侧补上边界：系统 Python 由发行版或外部包管理器维护时，Python 安装器不应该默认进去改文件。

PEP 668 的标题是 `Marking Python base environments as "externally managed"`。

它和 PEP 405 共同描述环境边界：PEP 405 提供 venv 隔离，PEP 668 保护系统基础环境。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 668 |
| Title | Marking Python base environments as "externally managed" |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Externally Managed Environments 页面。

### 3. 问题背景

发行版包管理器和 pip 可能管理同一个 Python 路径。

以下两行只描述潜在冲突，**请勿执行**。实验只用后文的临时目录模拟。

```text
apt install python3-requests
python3 -m pip install requests -U
```

两个工具可能争用同一个包。若系统环境已标记为外部托管，安装器还可能直接拒绝第二条命令。

### 4. 安装器检查

PEP 668 要求 Python 专用安装器在写入环境前检查：

```text
sys.prefix == sys.base_prefix
stdlib 目录下存在 EXTERNALLY-MANAGED
```

两个条件都成立时，安装器应退出并提示错误。

### 5. 标记文件

文件名：

```text
EXTERNALLY-MANAGED
```

位置由：

```python
import sysconfig

sysconfig.get_path("stdlib", sysconfig.get_default_scheme())
```

决定。

文件格式：

```ini
[externally-managed]
Error=Use a virtual environment or the distro package manager.
```

安装器可以根据 locale 查找本地化错误信息。

### 6. override

PEP 668 和当前规范建议安装器提供覆盖方式，例如 pip 的 `--break-system-packages`。

这个开关应默认关闭，并明确表达风险。

### 7. 推荐路径

项目依赖安装到 venv：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

系统级软件使用发行版包管理器。

#### 同一块标记，换一个安装目标

不必碰系统目录。配套脚本在临时目录放一个 `EXTERNALLY-MANAGED` 文件，模拟默认方案的标准库目录。先令 `in_venv=False`，再改成 `True`。样本文件始终存在，模拟的 `blocked` 却从真变成假。

这只是两项条件的演算，没真的让安装器写系统目录。实际安装可以照第 39 章做：创建专用虚拟环境，再让 pip 通过 `--python` 明确指向目标解释器。即便标准库和基础解释器共用，项目依赖也进各自的环境。

### 8. 示例

文件：

```text
pep-book/examples/externally_managed_environment_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/externally_managed_environment_example.py
```

示例不会修改系统目录，只解析临时标记文件。

### 9. 工程结论

PEP 668 给系统 Python 加了可检测边界。在虚拟环境外，安装器看到外部托管标记后，应引导用户使用 venv 或发行版包管理器。对项目开发来说，这强化了一个实践：不要把项目依赖装进系统基础环境。

<a id="exercise-42"></a>

### 练习：把标记放进项目根目录

仅把同名文件放在当前工作目录，能触发标准里的检查吗？

对照答案：不能。检查的是默认安装方案的标准库目录，还要看目标是否在虚拟环境外。发行版若另有策略，要按它提供的说明排查。

### 参考资料

- PEP 668: https://peps.python.org/pep-0668/
- PyPA Externally Managed Environments: https://packaging.python.org/en/latest/specifications/externally-managed-environments/

[返回目录](#contents)

<a id="chapter-43"></a>

## 第 43 章 PEP 723：脚本内联元数据

### 1. 本章位置

有些 Python 文件不会成长为包，也不会拥有完整项目目录。PEP 723 关心的就是这种脚本：它仍是单文件，但依赖和 Python 版本要求需要能被工具读懂。

PEP 723 的标题是 `Inline script metadata`。

它解决单文件脚本如何声明依赖和 Python 版本要求的问题。它仍属于打包与依赖管理专题，处理对象是一个 `.py` 文件。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 723 |
| Title | Inline script metadata |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Inline script metadata 页面。

### 3. script 块

在脚本顶层从行首写 `#`。块内有内容的行，`#` 后至少留一个空格；只写 `#` 表示一行空内容。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests<3",
#   "rich",
# ]
# ///
```

块内是 TOML。工具去掉注释前缀后解析。

### 4. 字段

允许字段：

```text
dependencies
requires-python
[tool]
```

`dependencies` 使用 PyPA Dependency specifiers。`requires-python` 使用版本 specifier。`[tool]` 语义接近 `pyproject.toml` 里的 `[tool]`。

### 5. 解析规则

块开头必须是：

```text
# /// script
```

结束行：

```text
# ///
```

同一类型出现多个独立的块时，工具必须报错；没有结束的块要忽略，未标准化的块不能读取。

### 6. 使用边界

适合：

```text
单文件脚本
可复现 bug 示例
内部自动化工具
gist 或邮件分享的脚本
```

不适合：

```text
多模块项目
需要发布的包
复杂构建流程
```

#### 注释不会替你安装包

第 39 章实验最后生成另一份小脚本：

```python
# /// script
# dependencies = ["packaging==26.4"]
# ///
import packaging
print(packaging.__version__)
```

用普通解释器加 `-S` 隔离掉常规站点路径，这次实验在导入时报 `ModuleNotFoundError`。本轮直接用工作区的 CPython 3.11.13 运行却打印 26.2：能找到模块，不等于满足声明的 26.4。用 uv 0.14.0 的 `run --offline --no-index --find-links` 指向本地 wheel 目录，工具读声明、准备环境，随后脚本打印 26.4。

最后复制一份元数据块，用空行隔开，保留一份程序正文。uv 拒绝重复的 PEP 723 块，连导入语句都没跑到。排错时，先问失败的是读声明、准备依赖还是执行程序。

### 7. 示例

文件：

```text
pep-book/examples/inline_script_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/inline_script_metadata_example.py
```

示例解析内联 TOML 元数据。

### 8. 工程结论

PEP 723 让单文件脚本可以携带机器可读依赖信息。它不要求把脚本改造成项目，也不规定 runner 必须如何安装依赖。工具生态可以在这个格式上提供环境创建、依赖安装、IDE 配置和安全扫描。

<a id="exercise-43"></a>

### 练习：删掉本地 wheel 后一定失败吗？

工具曾成功跑过一次，离线重跑还能用旧环境或缓存。怎样做反证？

对照答案：在没有缓存和现成依赖的隔离目录里重试，并保持禁止联网。声明仍能解析，缺少来源会在准备环境时暴露；重复块则更早失败。

### 参考资料

- PEP 723: https://peps.python.org/pep-0723/
- PyPA Inline script metadata: https://packaging.python.org/en/latest/specifications/inline-script-metadata/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/

[返回目录](#contents)

<a id="chapter-44"></a>

## 第 44 章 PEP 735/751：依赖组与 lock file

### 1. 本章位置

本章合读 PEP 735 和 PEP 751。

PEP 735 定义 `[dependency-groups]`。PEP 751 定义 `pylock.toml` 锁文件格式。前者是人维护的依赖意图，后者是工具解析后的安装记录。

### 2. 资料卡

| 字段 | PEP 735 | PEP 751 |
| --- | --- | --- |
| Title | Dependency Groups in pyproject.toml | A file format to record Python dependencies for installation reproducibility |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 751 页面提示它是历史文档，当前规范在 PyPA 的 pylock.toml Specification 页面。依赖组当前规范也应以 PyPA Dependency Groups 页面为准。

### 3. dependency-groups

示例：

```toml
[dependency-groups]
test = ["pytest", "coverage"]
docs = ["sphinx", "sphinx-rtd-theme"]
typing = ["mypy", "types-requests"]
typing-test = [
  { include-group = "typing" },
  { include-group = "test" },
  "useful-types",
]
```

每个组是列表。字符串项必须是有效依赖 specifier。

### 4. include-group

这是放在组列表中的一项，不是独立 TOML 文档：

```toml
{ include-group = "test" }
```

它把目标组内容插入当前位置。PEP 735 要求 include 不能形成循环。

### 5. 与 extras 的区别

extras 位于：

```toml
[project.optional-dependencies]
```

它会进入发布元数据。

dependency groups 位于：

```toml
[dependency-groups]
```

它们不作为发行包元数据发布，也不隐式安装当前项目。

### 6. 从测试组到两个文件

按时间顺序读第 39 章保存的 `lab.log`。脚本先在临时根目录的 `dist/` 下构建普通 wheel，里面的命令输出 `first`。接着第 41 章的实验把源码改为 `second`，改了入口和依赖，重装可编辑项目，却没有重建那份普通 wheel。

现在才轮到 `test = ["reading-card==1.0"]`。测试组只列一个名字，但旧 wheel 的 `Requires-Dist` 还要求 `packaging==26.4`，因此要选两个文件。

以下是命令示意。实际脚本在临时根目录的 `project/` 内运行 pip 26.1.2，`-o` 后传的是上一级 `pylock.toml` 的绝对路径：

```bash
python -m pip lock --group test -o ../pylock.toml
```

这行依赖实验预设的离线搜索目录，不是在仓库根目录直接执行的命令。pip 读取修改源码前构建的 wheel 和本地依赖。完整锁文件随实验打印，文件头有 `lock-version = "1.0"` 和 `created-by = "pip"`，后面是两个 `[[packages]]` 条目。这里的锁针对这一次解析，并未承诺包含每台机器的候选。

### 7. 判断它能不能装

脚本在临时目录销毁前把 `packages.wheels` 的文件名、来源 URL、SHA-256 和兼容标签逐一核实。`reading-card` 来自临时 `dist/`，脚本退出后地址失效；`packaging` 来自你提供的外部 wheel 目录，只要文件留在原处就还在。另一台机器未必能读到其中任何一个地址。换机器前要安排稳定来源，核实解释器、平台和环境标记，再生成并验证适用的锁。

最后在另一个无 pip 的空虚拟环境中运行 `uv pip sync --offline --python 目标解释器 pylock.toml`。uv 0.14.0 对这个格式仍有实验性提示。运行 `read-card` 得到 `first`，导入 `packaging` 得到版本 26.4。为什么没有得到第 41 章看到的 `second`？这次安装读的是构建时的文件，而不是开发目录。

```text
依赖组 → 展开引用 → 解析需求 → 选文件并锁定 → 在目标环境安装
   ↑ 环就停止          ↑ 无候选           ↑ 文件不可用或校验不符
```

能用 `tomllib` 读出来，只能证明语法可解析。要断言符合整份规范还要查各字段、来源及互斥条件。本例用真实工具交叉检验一个目标，不把一次成功当成通用合规认证。

### 8. 示例

文件：

```text
pep-book/examples/dependency_groups_lock_file_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/dependency_groups_lock_file_example.py
```

这个轻量脚本演示组展开、循环检测和字段读取。内置 TOML 只是节选，缺少可用的文件来源等信息，不用它安装。复装请运行第 39 章的完整实验。

### 9. 工程结论

PEP 735 和 PEP 751 分别处理依赖管理的输入与输出。`[dependency-groups]` 是项目作者维护的工作流依赖集合。`pylock.toml` 是工具生成的可复现安装记录。不要把锁文件当成手写配置，也不要把 dependency groups 当成发布给下游用户的 extras。

<a id="exercise-44"></a>

### 练习：只复制锁文件就够了吗？

另一台机器没有原来的临时目录。文件内容一字未变，可以保证离线复装吗？

对照答案：不能。散列只核对拿到的文件，不能提供文件。要保留可访问的分发物并核对目标是否受支持；换平台缺少适配文件时，应重新解析，必要时先构建。

### 参考资料

- PEP 735: https://peps.python.org/pep-0735/
- PEP 751: https://peps.python.org/pep-0751/
- PyPA Dependency Groups: https://packaging.python.org/en/latest/specifications/dependency-groups/
- PyPA pylock.toml Specification: https://packaging.python.org/en/latest/specifications/pylock-toml/

[返回目录](#contents)

# 第六部分：发布节奏、治理与生态边界

一个提案获准，一种语法发布，一个项目允许使用它。这三件事可以隔上好几年。沿两份落款不同的决议查权限，再替 reading-card 定一次最低版本，看看哪些选择需要向用户解释。假设开发机已升级，用户的服务器却还停在旧版本。你会先改测试矩阵，先改安装声明，还是先发迁移通知？把自己承诺过的支持期限写在发布日期旁边，就知道还缺哪些信息。

<a id="chapter-45"></a>

## 第 45 章 PEP 13：Python 治理机制

### 1. 本章位置

前面几章还在讨论打包工具之间的边界。到 PEP 13，边界变成了人和组织：谁能决定 Python 往哪里走，谁来监督这些决定。

BDFL 是 Benevolent Dictator For Life 的缩写，常译作“终身仁慈独裁者”。过去由 Guido van Rossum 作最后裁决。换成委员会后，读一封接受提案的公告，得区分发信人和授权主体。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 13 |
| Title | Python Language Governance |
| Status | Active |
| Type | Process |

#### 先看落款，再查授权

PEP 703 的作者是 Sam Gross。它的接受公告由 Thomas Wouters 于 2023 年 10 月 24 日代表指导委员会发出。通读公告，留意分阶段推进和必要时回退的条件。若评审摘要写成“某一位开发者决定立即删除 GIL”，连主语和时间都错了。第 25 章的运行实验只能告诉你某个进程的状态，不能证明决策权限。

对照 PEP 13 的 Powers 和 PEP 1 的 PEP Review & Resolution。指导委员会有权接受、拒绝提案，也能委派裁决。PEP 编辑维护文本格式与流程；把文件合入 PEP 仓库，和批准实现是两件事。若一封公告只写了集体决定，就不要填上五个人各自投了什么票。

### 3. Steering Council

PEP 13 设定五人 Steering Council。

官方 PEP 页面会列出当前任期的 Steering Council。名单有时间性，书稿只解释制度，不固定写死某一任成员。

职责包括：

```text
维护语言和 CPython 质量
让贡献流程可持续
建立决策流程
必要时接受或拒绝 PEP
```

委员会应尽量少用直接裁决权，优先寻求共识和委派。

### 4. 核心团队

活跃核心团队成员拥有投票权。PEP 13 定义了活跃、非活跃、加入和移除相关规则。

这让长期贡献者角色从传统变成制度。

### 5. 选举

Steering Council 选举分两阶段：

```text
候选人阶段
投票阶段
```

候选人由核心团队成员提名，允许自荐。选举采用 STAR（Score Then Automatic Runoff，先评分再自动决选）的多席位变体。

PEP 13 还限制同一雇主在委员会中的席位数量，降低组织集中风险。

### 6. 表决与监督

一般事项须获非弃权委员的严格多数，利益冲突者必须弃权。移除核心团队成员的决定不可委派，至少要三分之二赞成。五人全投时，3 比 2 能通过一般事项，却不能移除成员；4 比 1 才同时满足两个门槛。

核心团队可以发起不信任投票。这让治理结构保留反向约束。

### 7. 读 PEP 时的用途

PEP 元数据里的这些字段与治理结构有关：

```text
Sponsor
PEP-Delegate
Resolution
```

`Steering Council` 不是标准 PEP header 字段；它是治理机构和决策主体。技术方案进入 Python，需要经过组织流程。

### 8. 工程结论

PEP 13 是 Python 项目的制度层说明。它把决策权、监督权、选举和利益冲突处理写进公开文档。读技术 PEP 时，理解这层治理背景，有助于判断一项改动为什么会被接受、推迟或拒绝。

<a id="exercise-45"></a>

### 练习：换一位落款人

沿 PEP 751 的 Author、PEP-Delegate 和 Resolution 查证，谁写了锁文件提案，谁宣布接受？能据此断言所有工具当天支持吗？

对照答案：Brett Cannon 提出，受托人 Paul Moore 在 2025 年 3 月 31 日宣布接受。原帖仍谈到工具实现；具体工具和版本要像第 44 章那样另测。

### 参考资料

- PEP 13: https://peps.python.org/pep-0013/
- PEP 1: https://peps.python.org/pep-0001/
- PEP 703: https://peps.python.org/pep-0703/
- 委员会公告： https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075
- PEP 751: https://peps.python.org/pep-0751/
- 受托人决议： https://discuss.python.org/t/77293/150

[返回目录](#contents)

<a id="chapter-46"></a>

## 第 46 章 PEP 602：年度发布周期

### 1. 本章位置

PEP 602 的标题是 `Annual Release Cycle for Python`。

它定义 Python feature release 的年度节奏，属于治理与发布流程专题。

最后这一组章节不再只问“某个语法怎么用”。我们要把 PEP 放回项目治理、发布时间表、状态流转和失败方案里读。PEP 602 是入口：语言演进首先要有节奏，生态才能围绕这个节奏安排测试、发布和兼容策略。

### 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 602 |
| Title | Annual Release Cycle for Python |
| Status | Active |
| Type | Process |

### 3. 年度发布

从 Python 3.9 起，PEP 602 把相邻功能版本的发布间隔从约 18 个月缩短到一年。开发工作有重叠，并不是说每一版只开发 12 个月。

截至 2026-12-30，PEP 602 页面说明：从 Python 3.13 开始，每个 feature release 有 2 年 full support，之后还有 3 年 security fixes。

如果项目还覆盖 Python 3.9 到 3.12，要注意这些版本使用的是 1.5 年 full support 加 3.5 年 security fixes 的旧支持节奏。

按 2026 年 12 月 30 日核对的开发者指南，3.10 已于 2026 年 10 月 1 日结束支持，3.11 至 3.13 处于安全维护期，3.14 和 3.15 处于常规缺陷修复期。这张快照不能代替下次发布前的复查。

节奏特点：

```text
更长 alpha 阶段
beta 1 后功能冻结
正式版通常在 10 月发布
```

### 4. 设计收益

PEP 602 给出的收益：

```text
单个版本变化更小
用户更快拿到功能和修复
升级路径更平缓
发布日历更可预测
减少 Beta 1 前赶功能的压力
更容易与发行版节奏协作
```

### 5. 对项目维护的影响

项目应把年度 Python 发布纳入维护计划：

```text
更新 CI 矩阵
测试 beta 版本
调整 requires-python
规划旧版本下线
检查类型检查器和打包工具支持
```

#### 给 reading-card 定最低版本

以 2026 年 12 月 30 日为决策日。假定这个教学库的稳定分支仍承诺支持 3.11，最大的服务还在该版本。这时把第 35 章的新声明直接放进公共模块，用户连导入都做不到。我会继续在 3.11 跑 CI，保留旧类型变量语法；在新解释器上加测试，先让用户有机会迁移。

换个条件：服务已经升级，旧分支只收安全修复，团队也走完了第 6 章承诺的通知期。新系列便可以用 `requires-python = ">=3.12"`，在最低版本上构建、安装并导入，写清最后一版仍支持 3.11 的发行号。下次候选发布前，再查开发者指南、依赖的 wheel 和真实用户分布。

第 45 章讲的裁决机制决定提案是否获准，库的支持合同却需要维护者自己签字。

### 6. Release Manager

PEP 602 保留一个 Release Manager 负责两个 feature release 的传统，并允许在 Steering Council 和发布经理群体同意后扩展。

发布周期改变会改变具体维护负担。

### 7. 与其他 PEP 的关系

读语言功能提案时，先找 `Python-Version`。若标了目标版本，可以对照发布日历估算何时能试用；没写就另查实现记录。

例如：

```text
PEP 604 -> Python 3.10
PEP 673 -> Python 3.11
PEP 695 -> Python 3.12
```

项目能不能使用这些能力，还取决于自己的最低 Python 版本。

### 8. 工程结论

PEP 602 让 Python 演进有固定节拍。它不直接改变语法，却影响功能进入用户环境的速度。维护项目时，应把年度发布作为版本支持、CI、打包声明和迁移计划的基础节奏。

<a id="exercise-46"></a>

### 练习：一过上游停服日就删 CI？

假设还有用户依赖 3.10，团队又承诺维护半年。怎样避免让他们误以为上游仍在修复？

对照答案：公布上游已停止支持、项目自己的维护范围和终止日期，保留必要的旧分支测试并给迁移路径。若无法安全履约，应公开调整承诺和风险，而非静默删除。

### 参考资料

- PEP 602: https://peps.python.org/pep-0602/
- Python Developer's Guide - Status of Python versions: https://devguide.python.org/versions/

[返回目录](#contents)

# 第七部分：失败的 PEP 也值得读

第 1 章的阅读卡还缺一格：如果没有采用这个设计，原来的问题怎么办？区间、模板和数组的遭遇并不相同。最后把两份都想使用 @ 的提案并排读，试着写一条经得起原文核对的评审意见。尝试把评审拆成三栏：作者写了什么，决议能证明什么，你自己会怎样投票。若第二栏缺材料，宁可空着。再写出一个会让你改变投票的条件，看看它应当向谁求证。

<a id="chapter-47"></a>

## 第 47 章 Rejected PEP 怎么读

### 1. 本章问题

读 PEP 时，我们自然会优先读 Final 和 Accepted。它们通常更接近已经被接纳的设计路线，但也不能自动替代今天的语言参考、库文档或生态规范。

这一章从一份未获采纳的提案入手。读到 Rejected，先问：一个看起来有道理的想法，为什么没按这种方式进入 Python？

### 2. 先看一个小例子：PEP 204

PEP 204 是 Python 2.0 时期的 Range Literals 提案，提议给区间序列增加字面量语法。

这个想法并不荒唐。当时的 `range()` 会创建数字列表，区间表达又很常见，循环、索引、步进都离不开它。更短的写法会让一些代码更顺眼。

提案里的写法类似。下面是被拒绝的历史提案语法，不是现行 Python 语法：

```text
[1:10]
[:5]
[5:1:-1]
```

它想把列表字面量和切片语法合起来，直接生成数字列表。

但它最终是 Rejected。

我的顾虑在这里：看起来像取片段，实际却在造区间列表。读代码的人要多记一条规则。至于提案页原本怎么说，留到本章第 6 节核对。

Python 后来继续依赖 `range()`、切片、迭代协议、生成器和 `enumerate()` 等机制，而不是为区间序列单独增加一套字面量语法。

这里说的是历史脉络。现代 Python 3 的 `range` 是紧凑的 range 对象，不是 Python 2 时代直接创建列表的 `range()`。

这个例子说明 rejected PEP 的价值：它让我们看到问题被承认，但某种解决方式没有被接受。

### 3. 状态不是装饰

PEP 1 定义了 PEP 流程。一个 PEP 可能处在 Draft、Accepted、Provisional、Final、Rejected、Withdrawn、Deferred、Superseded 等状态。

PEP 0 索引会用缩写帮助读者快速识别类型和状态。这些缩写按“类型 + 状态”读取，不要按中文短语硬拆。

| 缩写 | 含义 |
| --- | --- |
| SR | Standards Track + Rejected |
| IR | Informational + Rejected |
| PR | Process + Rejected |
| SS | Standards Track + Superseded |
| PW | Process + Withdrawn |

读 rejected PEP 前，先看状态。这样我们知道自己面对的是最终规范、历史方案、被替代方案，还是流程类讨论。

### 4. 第一步：读 Motivation

不要急着评价语法长什么样。先看 Motivation。

一个被拒绝的提案，通常也来自真实痛点。关键是判断：这个痛点是普遍语言问题，还是特定场景里的局部不便？

很多时候，拒绝一个方案并没有否认问题存在，只是不同意把问题放进语言核心解决。

### 5. 第二步：读成本分布

Rationale 会说明作者为什么认为方案值得加入 Python。

阅读时要看成本落到谁身上：

```text
实现者要承担什么复杂度
库作者要改什么
初学者要学什么新概念
所有读代码的人要多理解什么规则
旧代码是否会受到影响
```

一个方案可能让少数高级用法更顺手，却让所有读者多背一个隐式规则。这类交换，Python 通常会谨慎。

### 6. 第三步：读拒绝理由

拒绝理由可能写在 Rejection Notice，也可能散在讨论、后续 PEP 或邮件列表里。

要找的不是一句判词。我们需要的是核心判断：

```text
可读性不够稳定
实现太复杂
兼容风险太高
教学成本太大
问题还不够普遍
已有库或工具可以解决
```

#### 连同保留意见一起抄进卡片

回到 PEP 204 页首，找 Introduction 之前的拒绝说明。Thomas Wouters 记录了未决问题、区间和切片容易混淆、新写法的意图不够直观。紧跟着还有一个请 Guido 增补或确认的标记。引用时，我会写“提案页这样归纳”，不会把它改成 Guido 的逐字发言，更不会声称理由已经列全。

先替提案人辩护：当时 `range` 本来就造列表，`[1:10:2]` 让造索引和切片共用步长写法。再摆上反例：把 `data[1:10:2]` 的 `data` 删掉，读者是想保留一段切片描述，还是立刻造出数字？我会因为这个阅读歧义投反对票。最后这句只代表我的取舍。

### 7. 第四步：看后来发生了什么

Rejected 不等于永远错误。

有些想法会被后来的 PEP 吸收。有些会留在第三方库里。有些会因为工具成熟、生态变化、硬件变化，在几年后重新变得合理。

所以不要只记状态。要记录当年拒绝的理由，以及这个理由到今天是否仍然成立。

第 50 章会把 204、211、224 三份被拒的提案和被替代的 215 放在一起复盘。先别因为它们的原方案都没成为主线，就把状态归为一类。

### 8. 用 rejected PEP 反审自己的设计

当我们想在项目里加一个大抽象时，可以借用 PEP 的审稿问题：

```text
这个痛点是否足够普遍
方案是否把局部问题变成全局规则
新同事需要学习多少新概念
旧代码迁移成本多高
失败模式是否清楚
是否可以先用库、工具或约定解决
```

很多项目想法很多，边界不够清楚。Rejected PEP 训练的正是这种边界感。

<a id="exercise-47"></a>

### 练习：谁说的？

把“作者归纳了切片歧义”“Guido 逐条确认了全部理由”“我偏好具名调用”分别放进哪一栏？

对照答案：第一句记为提案原文，第二句证据不足，第三句归个人判断。若找到本人逐项确认的邮件，再给第二句补日期、原文和适用范围。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 0 Index: https://peps.python.org/
- PEP 204: https://peps.python.org/pep-0204/

[返回目录](#contents)

<a id="chapter-48"></a>

## 第 48 章 Superseded PEP 怎么读

### 1. 本章位置

Superseded PEP 记录被后续 PEP 替代的方案。

它们适合用来学习设计演化，而不是当作现行规范。

### 2. 状态含义

PEP 1 说明，一个 PEP 可以被另一个 PEP supersede，原方案因此过时。

PEP 索引中：

```text
S = Superseded
SS = Standards Track + Superseded
IS = Informational + Superseded
PS = Process + Superseded
```

### 3. 典型例子

PEP 215：

```text
Title: String Interpolation
Status: Superseded
Superseded-By: PEP 292
```

它提出 `$` 前缀字符串插值，后来被 PEP 292 替代。

这个替代关系值得多看一步。PEP 215 想把插值能力放进新的字符串语法里，表达力更强，但安全、可读性和作用域规则都会进入语言核心。PEP 292 选择的是 `string.Template`，能力更窄，却更适合国际化和简单模板场景。后来 `str.format()` 和 f-string 又分别从 API 和语言语法两条路继续演化。Superseded PEP 的价值就在这里：它让我们看到一个问题如何被拆成几轮更稳的设计。

### 4. 把模板交给谁

给翻译同事一条消息，只希望他能调换姓名和编号的顺序，不想让他写 Python 表达式。把格式化留给程序，模板里只给两个名字：

```python
from string import Template

message = Template("$name: $number")
print(message.substitute(name="Ada", number="007"))
```

输出 `Ada: 007`。删掉 `number` 参数会抛 `KeyError`。换用 `safe_substitute` 会把缺项留在结果中；这不等于替你转义 HTML。若消息必须完整，我宁愿在测试里看到那个错误。

另一位使用者是写日志的开发者。他掌握源码，要把整数补到三位。我会选第 12 章的 `f"{number:03d}"`，让表达式和格式规则一起受代码审查。不能因此让外部模板提供者也执行表达式。

### 5. 哪一条线有明文记录？

PEP 215 页首的 Superseded-By 指向 PEP 292。由此可以说前一份提案被后一份替代。后来 PEP 498 又允许在源码的字符串里嵌表达式，这是需求相似，不是一条新的 Superseded-By 记录。

### 6. 工程结论

Superseded PEP 展示方案如何换轨。读它们能看到早期设计怎样被收窄、拆分或替换。很多新接口的形状，只有放回旧方案旁边才容易理解。

<a id="exercise-48"></a>

### 练习：只改接收者

原来由开发者编写的日志文案改为外部人员维护，仍要求补零。一定要开放表达式吗？

对照答案：不必。程序先生成三位字符串，把它作为值交给受限模板。若维护者是受信任的源码作者且确实需要表达式，才重新考虑 f-string。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 498: https://peps.python.org/pep-0498/
- PEP Index: https://peps.python.org/
- Template: https://docs.python.org/3.11/library/string.html#template-strings

[返回目录](#contents)

<a id="chapter-49"></a>

## 第 49 章 Withdrawn PEP 怎么读

### 1. 本章位置

Withdrawn PEP 记录主动撤回的方案。

有的提案写明缘由，有的只留下一行状态。看到后一种，能把故事讲到哪里？

### 2. 一张故意留空的时间表

假设你要替一个处理观测数据的团队查设计史。每条观测都有时间、读数和标记，类型不一，文件又远大于日常样本。PEP 209 的 Motivation 直接描述了早期 Numeric 在大型、异质数据上的不便。它想重新设计 Numeric；不能光凭 PEP 编号，就说它要求把所有计算塞进解释器。

| 时间 | 可核实的材料 |
| --- | --- |
| 2001 年 1 月 3 日 | Paul Barrett 与 Travis Oliphant 的提案创建。Abstract 提出重写 Numeric，把数组、视图和运算职责拆开 |
| 撤回日期及直接原因 | 本次从提案页未查明，留空 |
| 2026 年 12 月 30 日查阅 | 状态为 Withdrawn；页内仍能读到方案、迁移风险和未决问题 |

### 3. 今天能做到，能证明当年为何停下吗？

设后来某个数组库已经能按字段读取这些记录。这个事实可用于今天的选型，却不能证明二十多年前作者就是为它让路。甚至“后来已有成熟替代品”和“当年作者已经看到了它”也不是同一句话。

我会继续找作者说明、同期讨论或状态变更记录。在找到之前，最多列一个待验证的解释。若在团队里撤回提案，最好当场记下谁撤回、日期、触发条件和重开条件，免得后来的人靠今天的产品猜当时的分歧。

### 4. 与 Deferred 的区别

Deferred 是暂缓。Withdrawn 是当前方案退场。

被撤回方案可以复活，但重大更新时通常提出新 PEP 更清晰。

### 5. 工程结论

Withdrawn PEP 的价值在于问题追踪。它提醒我们，撤回方案是设计过程的一部分。团队内部设计文档也应该保留撤回原因和替代路径。

<a id="exercise-49"></a>

### 练习：撤回和拒绝能否互换？

有人说“委员会认为数组没有价值，所以否决了 PEP 209”。这句话多加了哪些信息？

对照答案：擅自添加了裁决主体、否决动作和价值判断。Withdrawn 指作者或发起方撤回，Deferred 表示搁置，Rejected 才表示正式拒绝。具体动机仍需同期材料。

### 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 209: https://peps.python.org/pep-0209/
- PEP Index: https://peps.python.org/

[返回目录](#contents)

<a id="chapter-50"></a>

## 第 50 章 两次 @ 提案，四份设计评审

### 1. 本章位置

本章复盘四个早期语法方案：

```text
PEP 204：Range Literals
PEP 211：Adding A New Outer Product Operator
PEP 215：String Interpolation
PEP 224：Attribute Docstrings
```

### 2. 状态

| PEP | 标题 | 状态 |
| --- | --- | --- |
| 204 | Range Literals | Rejected |
| 211 | Adding A New Outer Product Operator | Rejected |
| 215 | String Interpolation | Superseded |
| 224 | Attribute Docstrings | Rejected |

### 3. 把 @ 两边的对象换掉

设 `rows = [1, 2]`，`cols = ["a", "b"]`。用这两个列表写 `rows @ cols`，你希望得到四对坐标，还是直接报错？

Greg Wilson 在 2000 年提出的 PEP 211 给了第一种读法。在 Introduction 的双层循环例里，先固定左边的一项，遍历右边，再换下一项。下面是按那项提议想象的结果，不是今天的 Python 语法实验：

```text
(1, "a")  (1, "b")  (2, "a")  (2, "b")
```

如果把它概括成“早年只想给循环省两行”，马上会遇到反证。紧接着的一段已经设想让 Numeric 通过 `__across__` 等方法重载它，做矩阵乘法。数学用户希望表达式看起来像纸上的式子，这个诉求两次都在。

### 4. 后来的协议少承诺了什么

Nathaniel J. Smith 在 2014 年写的 PEP 465 把目标收在矩阵乘法上。读 Specification 可见 `__matmul__`、`__rmatmul__` 和原地版本。提案没有给内置列表定义乘法。Python 3.5 引入运算符之后，两个普通列表做 `@` 的这道题仍得到 `TypeError`。

对数组库作者，`left * right` 可以继续表示逐元素乘法，`left @ right` 可以表示矩阵乘法；对照 `multiply(left, right)` 和 `matmul(left, right)`，在一串连乘里，中缀写法能保住公式的左右次序。代价由每个学表达式的人承担：又要记一个运算符和优先级。若我的库只需要为两个列表配对，我会选 `itertools.product`，不要求其他类型也解释这个符号。

### 5. 决议能证明哪一句

| 问题 | 能查到什么 | 不能据此断言什么 |
| --- | --- | --- |
| 211 有没有通过 | 状态为 Rejected，页首回指 465 | 当年的唯一反对理由是循环语义太宽 |
| 后来谁拍板 | 465 的 Resolution 指向 Guido van Rossum 在 2014 年 4 月 7 日的接受邮件 | 他在这封短邮件中逐条评价了 211 |
| 数组库有无共识 | 465 的 Intended usage details 记录采用意向和推荐行为 | 每个库都已按同一版本实现 |

我的判断是，后案缩小了承诺，原文又能列出愿意配合的项目，这让我更容易支持它。若当时各库连哪种乘法该用哪个符号都谈不拢，我会改选具名函数。这是我的投票理由，不能填进那封接受邮件。

### 6. 拿另外三案来挑错

“有函数能做就不用语法”解释不了矩阵乘法。反过来，写得短也不够。第 47 章的区间要和切片共处，第 48 章的插值要区分谁能写表达式。PEP 215 还有明确的替代关系，不能和 204 一起记成被拒。

最后看 PEP 224。给类属性赋完值，下一行单独放一条字符串。编译器要把它归给谁？翻到原文末尾记录拒绝理由的段落，Guido 质疑的是赋值和字符串之间没有清楚的语法联系。第 5 章的工具可以从源码提取属性说明，这个后续事实没有替他解释当年的决定。

再看第 1 章那张卡。以后填“为什么”时，给每句话找一个能署名的人。找不到当事人说过的话，写下自己的判断和会改变判断的条件，也比替人作答有用。

<a id="exercise-50"></a>

### 练习：删去一句没有出处的话

评审意见写道：“211 被拒，因为当时没人需要矩阵乘法；224 被拒，因为后来有了文档生成器。”各找一个反证或证据缺口。

对照答案：211 的 Introduction 已写出数组重载计划。224 要回查拒绝段的语法关联问题，工具今日能做什么不能证明历史动机。要推翻这份判断，需找到能明确归属的当时讨论或决议。

### 参考资料

- PEP 204: https://peps.python.org/pep-0204/
- PEP 211: https://peps.python.org/pep-0211/
- PEP 215: https://peps.python.org/pep-0215/
- PEP 224: https://peps.python.org/pep-0224/
- PEP 292: https://peps.python.org/pep-0292/
- PEP 465: https://peps.python.org/pep-0465/
- 接受 PEP 465 的邮件： https://mail.python.org/archives/list/python-dev@python.org/message/D63NDWHPF7OC2Z455MPHOW6QLLSNQUJ5/

[返回目录](#contents)
