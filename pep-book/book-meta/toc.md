# 目录

## 第一部分：读 PEP 之前

从一份代码评审开始。有人想把资源清理改成 with，顺手改掉一个参数名。先到 PEP 343 查语义，再沿 PEP 1 找到谁能作决定。到第 6 章，试着分别回答：哪几行只是风格，哪几行需要给旧用户留迁移期？假设一个函数有时自己打开文件，有时接手调用者传来的文件。两条路径都能读出相同内容，结束后却未必都该关掉文件。把你愿意向调用者作出的承诺写进文档，再回来看这次改动。

- 第 1 章 读 PEP 的方法：`pep-book/final/book/chapters/01-how-to-read-a-pep.md`
- 第 2 章 PEP 1：PEP 怎么工作：`pep-book/final/book/chapters/02-pep-1-purpose-and-guidelines.md`
- 第 3 章 PEP 20：Pythonic 是怎样被说出来的：`pep-book/final/book/chapters/03-pep-20-pythonic.md`
- 第 4 章 PEP 8：代码风格为什么是协作接口：`pep-book/final/book/chapters/04-pep-8-style-guide.md`
- 第 5 章 PEP 257：文档字符串的长期习惯：`pep-book/final/book/chapters/05-pep-257-docstring.md`
- 第 6 章 PEP 387：兼容性如何约束语言演进：`pep-book/final/book/chapters/06-pep-387-backwards-compatibility.md`

## 第二部分：控制流与语言表达

只拿到第一个值就离开，谁还在等你？把生成器的暂停、关闭和资源的归还画在同一张纸上。后半程再把位置换到调用者一侧：交换两个装饰器、删掉一个键，会使哪些观察结果改变？把那条坏掉的点击事件留给第 30 章。试着给图上的每次暂停标出下一步动作：谁会再来取值，谁能发出关闭请求？如果处理过程中另一个任务也失败了，日志里该留下几条错误？最后这个问题会把你带到异常组。

- 第 7 章 PEP 255：生成器让状态留在函数里：`pep-book/final/book/chapters/07-pep-255-simple-generators.md`
- 第 8 章 PEP 342：生成器开始接收值和异常：`pep-book/final/book/chapters/08-pep-342-enhanced-generators.md`
- 第 9 章 PEP 343：with 语句和清理协议：`pep-book/final/book/chapters/09-pep-343-with-statement.md`
- 第 10 章 PEP 380：yield from 怎样拆生成器：`pep-book/final/book/chapters/10-pep-380-yield-from.md`
- 第 11 章 PEP 318：装饰器把包装放回声明处：`pep-book/final/book/chapters/11-pep-318-decorators.md`
- 第 12 章 PEP 498：f-string 何时求值：`pep-book/final/book/chapters/12-pep-498-f-strings.md`
- 第 13 章 PEP 572：海象表达式的争议和边界：`pep-book/final/book/chapters/13-pep-572-assignment-expressions.md`
- 第 14 章 PEP 570：位置专用参数怎样保护 API：`pep-book/final/book/chapters/14-pep-570-positional-only.md`
- 第 15 章 PEP 634/635/636：结构化模式匹配：`pep-book/final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md`
- 第 16 章 PEP 654：异常组和并发失败：`pep-book/final/book/chapters/16-pep-654-exception-groups.md`

## 第三部分：模块、导入与运行时

先跟着一个插件进包：换掉程序入口，添一个空文件，再故意中断初始化。弄清 Python 记住了哪些对象之后，换到异步任务和线程里，看同一个名字能指向几份状态。字符串和 GIL 两章则把镜头转向 CPython 为这些抽象付出的代价。可以把同一个实验做两遍。第一次在原进程里重试，第二次重启解释器。不一样的输出，常常比一次成功的导入更能说明问题。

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

准备三份容易叫人误判的输入：缺一个键的点击事件、调换实参的函数调用、加了一根轴的图片。每次先记下检查器是否接受，再单独预测程序怎么执行。两列答案不同的地方，往往就是库作者需要补上一道检查的地方。再挑一个检查器放行的例子，删掉一处 `Any`，或把一项可写属性换成只读。观察诊断移到了哪一行。最后试试把新签名放到旧解释器里，看它是否有机会执行到那一行。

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

从一台机器上的两个 Python 开始。第 39 章运行一次完整实验，得到一个能安装的教学包 reading-card。第 37 章先教你拆它，后面再查应用依赖、命令入口和锁文件。读到每一次失败，先问：现在运行的是谁的代码，装包的目标又是哪一个环境？请把这次构建的日志留到第 44 章。到时候源码已经改了，命令也改了名字。再装一次锁文件指向的包，新进程会说 `first` 还是 `second`？答案就在最早那份构建记录里。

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

一个提案获准，一种语法发布，一个项目允许使用它。这三件事可以隔上好几年。沿两份落款不同的决议查权限，再替 reading-card 定一次最低版本，看看哪些选择需要向用户解释。假设开发机已升级，用户的服务器却还停在旧版本。你会先改测试矩阵，先改安装声明，还是先发迁移通知？把自己承诺过的支持期限写在发布日期旁边，就知道还缺哪些信息。

- 第 45 章 PEP 13：Python 治理机制：`pep-book/final/book/chapters/45-pep-13-python-governance.md`
- 第 46 章 PEP 602：年度发布周期：`pep-book/final/book/chapters/46-pep-602-annual-release-cycle.md`

## 第七部分：失败的 PEP 也值得读

第 1 章的阅读卡还缺一格：如果没有采用这个设计，原来的问题怎么办？区间、模板和数组的遭遇并不相同。最后把两份都想使用 @ 的提案并排读，试着写一条经得起原文核对的评审意见。尝试把评审拆成三栏：作者写了什么，决议能证明什么，你自己会怎样投票。若第二栏缺材料，宁可空着。再写出一个会让你改变投票的条件，看看它应当向谁求证。

- 第 47 章 Rejected PEP 怎么读：`pep-book/final/book/chapters/47-rejected-peps-how-to-read.md`
- 第 48 章 Superseded PEP 怎么读：`pep-book/final/book/chapters/48-superseded-peps-how-to-read.md`
- 第 49 章 Withdrawn PEP 怎么读：`pep-book/final/book/chapters/49-withdrawn-peps-how-to-read.md`
- 第 50 章 两次 @ 提案，四份设计评审：`pep-book/final/book/chapters/50-first-rejected-syntax-peps-review.md`
