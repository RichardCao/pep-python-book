# 《读懂 Python》v0.2 候选稿逐章检验

**2026-12-30 · 结论：保留候选状态，暂不发布。** 50 章均做了内容审读。最需要修的不是例子跑不起来，而是读者把某条解释用到下一组输入时，会得到相反的结果。典型例子是第 13 章：匹配成功时两种写法都能取到值，匹配失败时，一种清空旧值，另一种却把它留下。

| 本轮最高处理级别 | 章数 | 含义 |
| --- | ---: | --- |
| 阻断 | 12 | 存在可复现的反例、非预期的示例失败，或上下文足以导出错误结论。先处理 [I20–I31](../issues.csv) |
| 需澄清 | 14 | 历史与现行、默认与例外、实验与一般结论的边界需要明确 |
| 需提示 | 8 | 主要障碍是读者不知道应补什么、从哪行开始操作或如何比较 |
| 清楚 | 16 | 本次检查的主张、示例或练习能互相支持，未见同等级问题；仍有局部编辑建议 |

以上按章互斥计数，不是错误总数，也不是合格率。12 章中有些原句是在特定条件下成立的，阻断的是**不加条件地照用**。按[评分规则](../../scoring-rubric.md)，这 12 章的 B 项上限为 2；其余章仍受 I19 约束，上限为 3。上轮分数和同题复读是历史记录，不据此签发新版。

## 先改什么

1. **先改会静默改变结果的例子。** 第 13 章给未命中分支补赋值；第 12 章把日志格式化与计算实参分开；第 26 章用检查器展示字典字段退回 Any。第 34 章直接采用随书脚本里工厂和子类的定义顺序。改后要测失败路径，不能只重跑已有的正例。
2. **再改读者会反复查的表与定义。** 第 10、11、16–18、27、30、38 章分别涉及委托、装饰器绑定、控制流、导入、注释、类型与版本。具体改法、反例和复测条件见下表及问题表。配套文中也出现相近说法，如 010:46、012:36、016:72、017:24、018:32；不能只改书。
3. **最后处理阅读顺序。** 第 9、24、33、39、49 章值得保留：先让读者做一个可检验的判断，再用异常、时序、反例或证据空白解释。第 3–6、17–23 章可以少讲一遍“这篇 PEP 的标题和目标版本”，把元数据表留作跳读入口。第 15、22–24 章尤其需要在代码前标明外层结构；第 37–44 章要区分独立小脚本、完整实验、实验日志三种入口。

## 逐章记录

章号链接指向当前源稿，页码为[候选 PDF](../../../final/book/full-book.pdf)从封面起算的实际页序，定位到核查段而非章首页。章节名称取成书目录；源稿首行有时使用短标题。行号以本次工作树为准。每行选最值得保留或修订的一处，不表示该章只看了这一行。

每章可按同号 S 记录查[原文入口](../execution/sources.csv)。F 表示第几个 Python 代码块，T 是静态类型对照，P 是打包实验，M 是变体；详见[既有实验表](../execution/experiments.csv)与[本轮复查方法](verification.md)。主例通过与新反例成立并不矛盾。

### 第一部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C01](../../../../pep-book/final/book/chapters/01-how-to-read-a-pep.md#L9) 读 PEP 的方法 · L9 / p.8 | 清楚 | 退出职责属于管理器，as 接收进入结果；PEP 340 的重试不能当作现行语义。 | 开头的两个圈和章末题能互证。给初读者补一句 PEP 的英文全称和中文释义，再进入查表。 | PEP 343 · Motivation and Summary；语言参考 §8.5 |
| [C02](../../../../pep-book/final/book/chapters/02-pep-1-purpose-and-guidelines.md#L95) PEP 1：PEP 怎么工作 · L95 / p.16 | 需澄清 | 735 的作者、支持人、受托人及接受日期可核。流程图却把撤回、被替代都排在 decision 后，不能据此推导必经顺序。 | 让 735 先走一遍流程；在草案处分出撤回，接受后再标完成与后继替代。 | PEP 1 · PEP Review & Resolution；735 页首与 Resolution |
| [C03](../../../../pep-book/final/book/chapters/03-pep-20-pythonic.md#L90) PEP 20：Pythonic 是怎样被说出来的 · L90 / p.23 | 需提示 | 配置对象改用 dataclass 后构造器需要两个参数。它展示显式声明，不是原有无参构造的等价替换。 | 加一行 Config(timeout=30, retries=3)。前面的两种字典键名也应提示是两种数据布局。 | PEP 20；dataclasses.dataclass |
| [C04](../../../../pep-book/final/book/chapters/04-pep-8-style-guide.md#L84) PEP 8：代码风格为什么是协作接口 · L84 / p.28 | 需澄清 | “88 字符就是工具契约”容易读成硬上限。Black 默认 88，可配置且可能超出；PEP 8 团队放宽至多 99，注释与文档字符串仍为 72。 | 把 100 单列为项目自定值。保留插件重排题，它能说明排序可能改行为。 | PEP 8 · Maximum Line Length；Black · Line length；见复查记录 |
| [C05](../../../../pep-book/final/book/chapters/05-pep-257-docstring.md#L7) PEP 257：文档字符串的长期习惯 · L7 / p.31 | 需澄清 | “第一条字符串字面量”容易把先执行赋值再出现的首个字符串也算进去。第 27 行的“第一条语句”才是关键，-OO 对照正确。 | 用第 27 行替代开场定义；第 135 行把 non-digit 换成 non-decimal，² 是 digit 却过不了 isdecimal。 | PEP 257 · What is a Docstring?；str.isdecimal；F05-8 |
| [C06](../../../../pep-book/final/book/chapters/06-pep-387-backwards-compatibility.md#L107) PEP 387：兼容性如何约束语言演进 · L107 / p.38 | 需澄清 | 两年、同一主版本内两个次版本与跨主版本路径有依据。五年是移除前偏好，并非不足五年就必须申请豁免。 | 将最低要求、建议等待、委员会例外分三行。保留教学库十二个月的反例，避免把版本号当日历。 | PEP 387 · Basic policy / Making Incompatible Changes |

### 第二部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C07](../../../../pep-book/final/book/chapters/07-pep-255-simple-generators.md#L115) PEP 255：生成器让状态留在函数里 · L115 / p.46 | 需提示 | 首次取 A 时尚未读右子树，改树后只剩 B。第 40 行结论限普通 def，async def 留到第 23 章。 | “示例最后一行”在脚本里是 main()，应点名替换 main 内的 print，否则 tree 不在作用域。 | PEP 255；simple_generator_example.py · main |
| [C08](../../../../pep-book/final/book/chapters/08-pep-342-enhanced-generators.md#L42) PEP 342：生成器开始接收值和异常 · L42 / p.49 | 需澄清 | 表内三参数 throw 符合历史接口，3.12 起该形式已弃用。正文 throw(ValueError()) 及首次发送失败后直接关闭的答案成立。 | 表中主列改用异常实例，旧签名移到历史注。练习直接指明替换 channel 示例末三行。 | 语言参考 · Generator-iterator methods；F08 |
| [C09](../../../../pep-book/final/book/chapters/09-pep-343-with-statement.md#L72) PEP 343：with 语句和清理协议 · L72 / p.55 | 清楚 | 进入失败不调用本层退出；解包失败发生在进入成功之后，仍可被抑制。返回前关闭与事务题也吻合。 | 过程图配空文件反例很有效。再列出 suppress=True 时解包失败返回 discarded，读者可自己对照。 | 语言参考 §8.5；M09 |
| [C10](../../../../pep-book/final/book/chapters/10-pep-380-yield-from.md#L54) PEP 380：yield from 怎样拆生成器 · L54 / p.59 | **阻断 I20** | “若子迭代器支持 throw()，将异常送入子迭代器”漏掉 GeneratorExit，它走子 close；上行也要把 send(None) 单列为 next。 | 把表拆成 None、非 None、普通异常、退出信号四种路径。第 113 行循环版先捕获 ValueError 或分两次跑，否则看不到委托版。 | PEP 380 · Proposal / Formal Semantics；探针 C10 |
| [C11](../../../../pep-book/final/book/chapters/11-pep-318-decorators.md#L52) PEP 318：装饰器把包装放回声明处 · L52 / p.64 | **阻断 I21** | “等价于”对应用顺序成立，对绑定过程不成立。装饰器执行时原函数并未先绑定给 func；手写展开却已绑定，装饰器读全局同名变量时能观察到差异。 | 改成“只看嵌套调用顺序，可近似写成”。第 141 行“非运行时”改为“定义时，而不是每次调用时”。 | 语言参考 · Function definitions；探针 C11 |
| [C12](../../../../pep-book/final/book/chapters/12-pep-498-f-strings.md#L70) PEP 498：f-string 为什么会赢 · L70 / p.69 | **阻断 I22** | 从 expensive() 直接转到参数机制会暗示它也能推迟实参求值。关闭 DEBUG 时，换成占位符仍会调用一次，延迟的只是格式化。 | 并排给出两种写法，再用 if logger.isEnabledFor(logging.DEBUG) 守住昂贵计算。保留 3.11/3.12 引号对照。 | Logging guide · Optimization；探针 C12 |
| [C13](../../../../pep-book/final/book/chapters/13-pep-572-assignment-expressions.md#L45) PEP 572：海象表达式的争议和边界 · L45 / p.74 | **阻断 I23** | 正则改写漏了未命中路径。原式将 group 设为 None，改写后可能保留旧值或根本没绑定，成功用例测不出。 | 在 if 后补 else: group = None；用连续命中、未命中两条输入验收，呼应后文 word 的最后一次赋值。 | F13-2/3；探针 C13 |
| [C14](../../../../pep-book/final/book/chapters/14-pep-570-positional-only.md#L103) PEP 570：位置专用参数怎样保护 API · L103 / p.80 | 清楚 | 同名关键字可进入 fields，但不能填补斜杠前缺失的位置实参；旧库加斜杠的迁移提醒成立。 | 三种调用比抽象的签名表更直观。将 len(obj, /) 明标为签名，避免新手当调用抄写。 | PEP 570 · Semantic Corner Case；C14 |
| [C15](../../../../pep-book/final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md#L26) PEP 634/635/636：结构化模式匹配 · L26 / p.83 | 需提示 | 捕获和守卫的判定、删除 y 的四行对照成立。首段直接编译却报 return outside function，和后文故意构造的不可达错误不是一回事。 | 在首段加 def echo(value):，其余孤立 case 标“置于 match 内”。练习换成一个未展示的输入。 | 语言参考 · match；探针 C15；M15 |
| [C16](../../../../pep-book/final/book/chapters/16-pep-654-exception-groups.md#L147) PEP 654：异常组和并发失败 · L147 / p.92 | **阻断 I24** | “except* block 中禁止”过宽。不能用跳转离开处理子句，但子句内自己创建的循环能 break 和 continue。嵌套异常树的答案成立。 | 给出循环包在内外两种缩进；删掉第 9 行内部批号 B04。TaskGroup 处限定普通非取消异常，提示 KeyboardInterrupt、SystemExit 特例。 | 语言参考 · except*；asyncio.TaskGroup；探针 C16 |

### 第三部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C17](../../../../pep-book/final/book/chapters/17-pep-302-import-hooks.md#L56) PEP 302：import hook 的旧入口 · L56 / p.96 | **阻断 I25** | “导入开始时，解释器会先遍历它”与第 121 行冲突。正常导入先看 sys.modules，未命中才询问元路径查找器；值为 None 又不同。 | 把第二次没有 find 的观测提前到这里。区分第 76 行路径查找器缓存与模块缓存；不要把 hook 本身当安全沙箱。 | 语言参考 · The module cache / The meta path；探针 C17 |
| [C18](../../../../pep-book/final/book/chapters/18-pep-328-absolute-relative-imports.md#L65) PEP 328：绝对导入与相对导入 · L65 / p.100 | **阻断 I26** | “从 sys.path 可达”错误限定了绝对导入。绝对指从顶层名字开始，不要求目录可达；内置模块及上一章的内存模块均是反例。 | 写成“先按顶层名 foo 请求导入；若进入路径查找，再看 sys.path”。保留两个 `__main__` 的并列表。 | 语言参考 · Searching；C17 内存模块；探针 C18 |
| [C19](../../../../pep-book/final/book/chapters/19-pep-420-namespace-packages.md#L96) PEP 420：namespace package 怎样拆开包 · L96 / p.105 | 需澄清 | 候选目录不压过后遇的常规包，路径次序实验有说服力。`__file__` 的“通常没有”要区分没有实际文件和属性存在但值为 None。 | 把该格改成“不依赖它定位，查看 `__path__`”。先说明 portion 是一份贡献目录，再引入英文。 | PEP 420 · Specification；namespace_package_example.py |
| [C20](../../../../pep-book/final/book/chapters/20-pep-451-modulespec.md#L122) PEP 451：ModuleSpec 让导入过程有了对象 · L122 / p.110 | 清楚 | 普通首次导入先登记再执行，失败只撤掉失败模块，已成功加载的依赖留在缓存。题末没有把该结论泛化到 reload。 | 把失败链放到字段表之前，由 broken 和 virtual 引出 spec；补一句非包的搜索位置是 None 而非空列表。 | 语言参考 · Loading；modulespec_example.py |
| [C21](../../../../pep-book/final/book/chapters/21-pep-393-flexible-string-representation.md#L62) PEP 393：灵活字符串表示 · L62 / p.114 | 需澄清 | 编码长度 2、4、6、5 与对象大小的区分正确。ready 在原设计中存在，3.12 已与旧表示一起去掉，历史提示到第 77 行才出现。 | 把第 77 行的版本限定挪到字段表上方，明确“字符数”在这里数码点，不数屏幕上的字形。 | PEP 623 · Python 3.12；F21-2 |
| [C22](../../../../pep-book/final/book/chapters/22-pep-492-async-await.md#L55) PEP 492：async 和 await 成为语法 · L55 / p.118 | 需澄清 | 默认工厂的打印顺序已复现。“才会”像穷举，3.11 还可用 TaskGroup.create_task；Task 是包装并驱动协程的对象，不是协程本身。 | 把小结中“不带 yield”提前到定义；示例先给出 await 不交还控制权的原因，再引出工厂差异。 | asyncio · Coroutines and Tasks；F22-3 |
| [C23](../../../../pep-book/final/book/chapters/23-pep-525-530-async-generators-comprehensions.md#L5) PEP 525/530：异步生成器与异步推导式 · L5 / p.122 | 需澄清 | “只解决了怎么等待”与第 9 行列出的异步迭代、上下文管理不合。清理顺序与非空 return 的语法限制正确。 | 改成“已有消费协议，生产者还要手写迭代器”。标明 Source 是骨架，省略号照跑会不断返回 None；asend 等需等待。 | PEP 492、525、530；F23-5/7 |
| [C24](../../../../pep-book/final/book/chapters/24-pep-567-contextvars.md#L109) PEP 567：contextvars 和 async 上下文 · L109 / p.130 | 清楚 | 门控例准确区分任务创建、协程创建及重新绑定，原地追加可见；Rejected Ideas 中的延期也没有写成最终否决。 | 给默认值例补出 en-US，说明调用时提供的默认值先于变量默认值。保留第 174 行的显式 context 例外。 | PEP 567 · Rejected Ideas；F24-11 及变体 |
| [C25](../../../../pep-book/final/book/chapters/25-pep-703-optional-gil.md#L119) PEP 703：可选 GIL 与 free-threaded Python · L119 / p.137 | 清楚 | 3.14.11t 两次构建标志都为 1，进程 GIL 状态相反；脚本固定四份工作，未把一次计时当速度承诺。 | 把两条 3.14t 命令和 3.11 演示分行放置，注明前两条要换解释器路径，避免只跑默认命令就去比秒数。 | PEP 779；3.14 Free threading · Identifying；本次复跑 |

### 第四部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C26](../../../../pep-book/final/book/chapters/26-pep-484-type-hints.md#L89) PEP 484：类型提示 · L89 / p.142 | **阻断 I27** | object 能阻止直接下标，却不能保证检查器逼你核实每个字段。mypy 2.5.0 默认模式经 isinstance(raw, dict) 收窄后，raw["x"] 是 Any，直接乘二通过。 | 改为“先确认容器，再把字段接到 object 类型的局部变量，逐项收窄；不要让 Any 流入计算”。第 7 行把误解加引号。 | T26；补测 C26；第 30 章入口 |
| [C27](../../../../pep-book/final/book/chapters/27-pep-526-variable-annotations.md#L38) PEP 526：变量注解 · L38 / p.146 | **阻断 I28** | “AST 不能直接表达”需区别历史限制和现行解析选项。3.11 的 ast.parse(..., type_comments=True) 能取到 Assign.type_comment 的字符串，但不是 AnnAssign 节点。局部未绑定和两版注解时机正确。 | 用同一行对比默认解析、开启选项和冒号语法。第 151 行区分读取原注解和解析类型提示。 | ast.parse；探针 C27；F27-8 |
| [C28](../../../../pep-book/final/book/chapters/28-pep-544-protocols.md#L114) PEP 544：Protocol 和结构化子类型 · L114 / p.153 | 需提示 | 错误签名能通过运行时检查但无参调用失败，正反例成立。章节前后重复定义三次 SupportsClose，shutdown 与 isinstance 可能各指向不同类对象。 | 只定义一次带装饰器的协议，再给 shutdown 与 Wrong，或明确各段独立。协变的猫和动物例可保留。 | typing · Protocols；F28-7；T28 |
| [C29](../../../../pep-book/final/book/chapters/29-pep-585-builtin-generics.md#L89) PEP 585：内建集合也能写泛型 · L89 / p.158 | 清楚 | 别名保存 str，实例仍是 list，逐项检测为假；空列表的全称判断不能恢复声明。和下一章的入口校验衔接自然。 | 把第 54 行两项输出补成 list 与 (str,)，读者不必另开交互窗口猜表达式的值。 | types.GenericAlias；F29-5/7；T29 |
| [C30](../../../../pep-book/final/book/chapters/30-pep-589-typeddict.md#L146) PEP 589：TypedDict · L146 / p.163 | **阻断 I29** | “value type 是 invariant”只适用于这里的可写项。目标为 ReadOnly 的字段允许相应子类型，不能把不变性写成所有 TypedDict 字段的现行规则。 | 写成“本例字段可写，值类型须等价；只读字段另论”。第 48 行先给 movie: Movie 及初值；第 90 行的严格类型判断也会拒绝 int 的其他子类。 | Typing spec · Subtyping between TypedDict types；C30；T30；补测 C30 |
| [C31](../../../../pep-book/final/book/chapters/31-pep-604-union-types.md#L96) PEP 604：Union 类型的 &#124; 写法 · L96 / p.167 | 清楚 | 联合相等不代表 isinstance 按同一顺序尝试。短路和换序后的 TypeError 均可复现，旧问题不再报错。 | 第 80 行两个失败调用分开运行，否则首个异常挡住第二个；用空列表练习验证与元素无关。 | F31-6/7；C31 first；T31 |
| [C32](../../../../pep-book/final/book/chapters/32-pep-612-paramspec.md#L77) PEP 612：ParamSpec 和装饰器类型 · L77 / p.170 | 需提示 | 错序实参在宽签名下漏报，精确签名下报两项 arg-type。Concatenate 片段依赖审计脚本预置导入，顺读前文也未导入它。 | 补 from typing import Concatenate，并说明新增的是位置参数前缀。不要让读者误以为可按 Request 的名字传参。 | Typing spec · Generics；探针 C32；T32 |
| [C33](../../../../pep-book/final/book/chapters/33-pep-646-variadic-generics.md#L49) PEP 646：可变长泛型 · L49 / p.174 | 清楚 | 多一轴和等长换轴均有独立静态反例；运行时空壳没有验证尺寸。题末的正方形转置恰好检验读者能否区分形状和语义。 | 保留先报错后解释的顺序。可把两种失败的实参并列，读者能立刻看出“多一个”和“顺序错”。 | T33 与换轴用例；F33-1 |
| [C34](../../../../pep-book/final/book/chapters/34-pep-673-self-type.md#L76) PEP 673：Self 类型 · L76 / p.178 | **阻断 I30** | 按前文执行，重定义 Shape 不会改变已定义 Circle 的基类，找不到 from_config；即使重建子类，Circle.from_config() 仍遗漏必填 config。 | 合并 Shape，工厂之后定义 Circle，调用 Circle.from_config({"scale": 2.0})；配套脚本已有可运行版本。保留后面的故意错误工厂。 | 探针 C34；self_type_example.py；T34 |
| [C35](../../../../pep-book/final/book/chapters/35-pep-695-type-parameter-syntax.md#L95) PEP 695：类型参数语法 · L95 / p.183 | 需澄清 | 上界与候选约束的语法、3.11/3.12 解析分界和别名惰性成立。“不是任意子类型都可以”容易读成不接受 str 子类。 | 给 MyStr(str) 同时套两种签名：上界可保留 MyStr，约束通常推到 str。区别在推断结果而不只在实参准入。 | Typing spec · Generics / Introduction；F35；T35；补测 C35 |

### 第五部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C36](../../../../pep-book/final/book/chapters/36-pep-405-venv.md#L56) PEP 405：venv 和项目环境 · L56 / p.188 | 需澄清 | 正常启动下比较前缀有效，激活不改变写死的解释器路径。书中 3.11 环境若加第 43 章的 -S，两个前缀却相等。 | 限定“正常加载 site 的 CPython 3.11”。提示 3.14 将前缀设置前移，不要把该特例推广到所有版本。 | sys.prefix；命令 C36 |
| [C37](../../../../pep-book/final/book/chapters/37-pep-427-wheel.md#L103) PEP 427：wheel 格式 · L103 / p.194 | 需提示 | 文件名标签求交、包内清单和发行依赖都能从实验核对。读者照“进入压缩包”操作时，临时目录通常已经删除。 | 改成“在第 39 章日志中依次找 Tag、card.py、Requires-Dist”；说明本章独立脚本生成的 demo_pkg 不是 reading_card。删开头重复句。 | PyPA · Binary distribution format；P37 |
| [C38](../../../../pep-book/final/book/chapters/38-pep-440-508-version-dependency-specifiers.md#L64) PEP 440/508：版本号与依赖说明 · L64 / p.197 | **阻断 I31** | 并列说两个版本“不能直接当作”公共版本，混淆了非规范拼法与本地段。1.0.0-alpha 本身能按公共预发布版本解析，规范化为 1.0.0a0；1.0.0+build 才带本地段。 | 并排打印 Version 的规范形式、public、local。保留预发布筛选题，明确“可解析”和“是否入选”是两个判断。 | PyPA · Pre-release separators / spelling / Implicit pre-release number；探针 C38 |
| [C39](../../../../pep-book/final/book/chapters/39-pep-517-518-build-backend-pyproject.md#L115) PEP 517/518：构建后端和 pyproject.toml · L115 / p.204 | 需提示 | 隔离构建在导入 bridge 时即失败，动态钩子来不及返回，修正静态依赖后成功。该 TOML 省略了实际脚本的入口、模块选择和测试组。 | 给片段标“节选，完整配置见 packaging_lab.py 的 PROJECT”。把隔离写成通常默认策略，不要让读者当成协议硬要求。 | PEP 517 · Build environment；P39 |
| [C40](../../../../pep-book/final/book/chapters/40-pep-621-project-metadata.md#L118) PEP 621：项目元数据 · L118 / p.209 | 清楚 | 入口点写入 entry_points.txt，命令由安装器生成；动态与静态重复声明的报错阶段不同于后端导入失败，表格解释清楚。 | 提示前面的多段 [project] 是替代或局部展示，不应整段拼接。把 version 两种来源的错误和本表首行对齐。 | PyPA · pyproject.toml / dynamic；P40 |
| [C41](../../../../pep-book/final/book/chapters/41-pep-660-editable-install.md#L108) PEP 660：editable install 的现代接口 · L108 / p.214 | 需澄清 | 同一环境的可编辑安装与另一环境安装旧 wheel 是两项实验。同版本在原环境重装若被跳过，不能直接按答案预测 first。 | 题面直接写“另建空环境，只安装先前构建的 wheel”。保留表里的新进程条件，避免和模块热重载混淆。 | PEP 660 · Frontend requirements；P41、P44 |
| [C42](../../../../pep-book/final/book/chapters/42-pep-668-externally-managed-environment.md#L29) PEP 668：externally managed environment · L29 / p.215 | 需提示 | 两项检查及模拟结果一致，示例没有写入系统目录。前面的 apt 与 pip 升级却可能被当成实践步骤，也不一定真的发生文件冲突。 | 在命令前写“冲突情景，请勿执行；有标记时第二步可能已被拒绝”。让临时目录模拟成为唯一实操。 | PyPA · Externally Managed Environments；externally_managed_environment_example.py |
| [C43](../../../../pep-book/final/book/chapters/43-pep-723-inline-script-metadata.md#L98) PEP 723：脚本内联元数据 · L98 / p.220 | 清楚 | 普通解释器缺包、工具离线执行得到 26.4、重复块在运行前被拒绝，三种结果已复现。未把一次成功说成解释器负责装包。 | 对照命令注明 -S 是不自动导入 site，不是清空所有导入来源；提醒实际运行脚本须信任来源。 | PyPA · Inline script metadata；P43 |
| [C44](../../../../pep-book/final/book/chapters/44-pep-735-751-dependency-groups-lock-file.md#L68) PEP 735/751：依赖组与 lock file · L68 / p.223 | 需澄清 | 两份制品与锁中两个条目吻合。但生成锁时源码项目已增加 wheel 依赖，组里指名解析的是先前生成的 1.0，而非当前源码。 | 先交代源码改后没重建普通 wheel。第 73 行用相对输出名，脚本实际输出到项目上级；第 80 行只有项目产物在临时目录，外部依赖目录未必消失。 | PyPA · Dependency Groups / pylock.toml；P44 |

### 第六部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C45](../../../../pep-book/final/book/chapters/45-pep-13-python-governance.md#L64) PEP 13：Python 治理机制 · L64 / p.228 | 需澄清 | 五人委员会、常规表决、委派及两则公告归属正确。严格多数不是所有决定的充分条件，移除核心成员至少要三分之二。 | 给“表决”加“一般”，补五人全投时 3:2 与 4:1 的区别。首次出现 BDFL 和 STAR 时加中文短释。 | PEP 13 · Powers / Ejecting core team members；703、751 公告 |
| [C46](../../../../pep-book/final/book/chapters/46-pep-602-annual-release-cycle.md#L28) PEP 602：年度发布周期 · L28 / p.230 | 清楚 | 截至 2026-12-30，3.10 于 2026-10-01 结束支持，3.11–3.13 安全维护，3.14–3.15 修复缺陷。3.13 起按两年加三年解释正确。 | 把第 9 行“入口”改为承接第 45 章的时间问题。快照旁保留日期和复查入口；项目承诺与上游支持分开写很必要。 | PEP 602 · Implementation；Devguide · Status of Python versions |

### 第七部分

| 章与位置 | 判断 | 正确性：核到什么 | 可读性：怎样改 | 依据 |
| --- | --- | --- | --- | --- |
| [C47](../../../../pep-book/final/book/chapters/47-rejected-peps-how-to-read.md#L92) Rejected PEP 怎么读 · L92 / p.236 | 清楚 | PEP 204 页首拒绝说明确有待确认标记，作者归纳与 Guido 逐字意见不能等同；历史 range 与现代对象也已分开。 | 把第 104 行“失败语法方案”换成“早期语法方案”，防止把随后出现的 Superseded 误读成 Rejected。 | PEP 204 · Introduction 前；PEP 0 状态键 |
| [C48](../../../../pep-book/final/book/chapters/48-superseded-peps-how-to-read.md#L47) Superseded PEP 怎么读 · L47 / p.239 | 清楚 | 215 明指 292，不能再推导出被 498 替代。缺参异常、保留占位符和 HTML 转义三件事区分得当。 | 在同一行消息上再展示一次缺 number 时的 Ada: $number；第 49 行注明另一个例子传的是整数 7。 | PEP 215 页首；string.Template；探针 C48 |
| [C49](../../../../pep-book/final/book/chapters/49-withdrawn-peps-how-to-read.md#L16) Withdrawn PEP 怎么读 · L16 / p.241 | 清楚 | 209 的创建日期、两名作者、Numeric 的问题和撤回状态有依据。把直接原因留空比从后来的产品反推更可靠。 | 表格留白是本章亮点。可加一行“下一份要找的材料：同期作者声明或状态变更记录”，让读者接手调查。 | PEP 209 · Abstract / Motivation；PEP 1 · PEP Maintenance |
| [C50](../../../../pep-book/final/book/chapters/50-first-rejected-syntax-peps-review.md#L46) 第一批失败语法方案复盘 · L46 / p.244 | 清楚 | 211 已设想数组重载；465 的接受邮件日期、列表运算失败和 224 的语法归属顾虑均可核。没有把 215 写成被拒。 | 标题可点明是两个二元运算符提案，避免想到第 11 章装饰器。用一行并列“旧案设想四对，今天列表报错”。 | PEP 211、465 与 2014-04-07 邮件；224 末段；探针 C50 |
