# 复查记录与复现条件

2026-12-30，Linux。对应 [50 章审读](README.md)；整书 Markdown 的 SHA-256 为 `dc5192546ec9b92fee6d180926a4d6b59e10a40d1ee7791a8842e4477fdb8e7d`，PDF 为 `6a68bd879d6eb7e656fb7fcf0796dd99f64dda71fd7eb9276f22c8c193afb877`。未改正文、公众号文章或成品。

## 做了哪些检查

- 以 50 份当前章稿为准，按章审读主张、表格、示例、过渡、练习和答案；再在成书 PDF 中查找对应段落。页码不拿章首页代替。判断可读性时看读者能否从已有信息预测结果、照做、解释反例，未组织真人试读。
- 用当日 [PEP API](https://peps.python.org/api/peps.json) 索引比对资料表中的 211 个字段：标题、状态、类型各 50，目标版本 33，主题 21，创建日期 4，作者、前置、替代各 1。消除反引号、转义竖线、引号形态、主题大小写和编号前缀后无实质差异。**这里是 50 个提案列，不是每章都有一张单提案表。** 这一步不验证历史因果或解释句。
- 复跑严格校验（100 份内容）、成品检查（7 个检查对象），均 0 错误、0 警告。运行既有示例入口及围栏驱动。440 个围栏包括 Python 229、Bash 53、TOML 16、INI 1、text 141。Bash 检查语法，不逐条执行系统安装指令。TOML、INI 能解析不代表符合全部规范。
- 默认 CPython 3.11.13，另用 3.12.16、3.14.11t。3.14.11t 的构建标志始终为 1，默认与 `-X gil=1` 的运行状态相反。3.11/3.14 默认注解的求值时点不同，加 future 后本例均保留字符串。计时只核实验设计，不要求复现某一秒数。
- 另用 CPython 3.11.18 环境重跑当前仓库的类型和打包实验。mypy 2.5.0 的 10 个正例、11 个预期失败用例均符合预期。pip 26.1.2、uv 0.14.0，禁用缓存，离线目录只备 setuptools 84.2.1、packaging 26.4、wheel 0.48.0。检查后端导入失败与修复、产物字段、动态版本冲突、可编辑安装、锁定及空环境复装、脚本依赖和重复块。标准安装读到 first，可编辑源码改动读到 second。两工具均有实验性提示。
- 决策核对包括 735、751 的接受帖、703 的委员会公告、465 的接受邮件及 204、209、211、215、224 的提案页；另核第 46 章的支持状态。具体链接沿 [S01–S50](../execution/sources.csv) 和章末资料查。重点联查相应公众号段落，不等于重新逐句审了 50 篇文章。

## 原样编译和补上下文是两种问题

从每章依次提取 python 围栏，以模块方式逐块 `compile`，不预置名字，不替代码补函数。3.11 有 193 块可编译、36 块不能；3.12 是 203 和 26。**不能直接编译的 36 块不能算作 36 个错误**：

| 原因 | 3.11 块数 | 位置（章号-章内 Python 序号） |
| --- | ---: | --- |
| 需要 3.12 语法 | 10 | 12-9、35-2 至 35-10。35-10 在 3.12 编译成功不代表运行成功，混用 Generic 是故意的运行时反例 |
| 明示的反例 | 6 | 13-8、15-4、16-5、23-5、27-11、27-12 |
| 语法记号 | 1 | 13-1 的 NAME := expr，不能直接充当表达式语句 |
| 需要外层结构 | 19 | 10-1/6、13-6、15-1/5/8/9/10/11/12/13/14、17-4、22-2/4/5、23-4/6、24-6 |

[contexts.py](contexts.py) 先确认最后一组原样编译失败，再提供函数、match 或异步宿主逐项运行。15-9 和 15-13 把省略号换成返回标志以区分命中；15-12 保留类定义，只包住 match。其余示意片段即使能编译，也可能依赖未导入的名字或尚未创建的资源。旧驱动的“执行/定义通过”不保证函数被调用，更不保证运行结果符合旁边的解释。

## 新反例

[counterexamples.py](counterexamples.py) 是针对本次候选稿的诊断脚本，会实际执行可信书稿中的代码。它验证的是**当前现象**，不是修改后仍应保留错误。改稿后若调整了块序号或修复了反例，须同时更新对应断言及旧驱动，再核对表述。

| 章 | 观测 |
| --- | --- |
| 05、08 | 先赋值再放字符串，函数文档为 None；² 是 digit 但非 decimal。生成器首次非法发送后直接关闭，不进入尚未开始的 finally |
| 10 | 子迭代器同时实现三个协议方法；首取、发 None、发 7、抛 ValueError、抛 GeneratorExit，依次记录 next、next、send、throw、close |
| 11 | 同名全局量先绑定到旧值；两个装饰器在语法版都看到旧值，手写版都看到新函数 |
| 12、13 | 日志关闭时，格式串、参数传递、先测级别三种写法的计算次数为 1、1、0；失配输入 b 让原版得到 None，改写版仍是 old |
| 15、16 | 第 15 章首块报函数外 return；在 except* 子句内的循环可跳转，跳出子句的 break 编译失败 |
| 17、18 | 临时移去查找器后已有模块仍能从缓存返回，缓存值为 None 时则失败。sys 是内置模块，无文件位置；第 17 章另有不靠路径查找的内存模块 |
| 27、32、34 | 开启解析选项得到 List[int] 字符串；第 32 章只带前文导入时缺 Concatenate；第 34 章旧子类没有工厂，新子类不传 config 又报 TypeError |
| 38、48、50 | alpha 拼法能规范化，build 属于本地段；模板缺参抛 KeyError，安全替换留下占位符；两个普通列表做 @ 抛 TypeError |

C36 另测项目虚拟环境的 `sys.prefix != sys.base_prefix`：正常启动 True，3.11 加 `-S` 为 False。此边界见 [sys.prefix 变更说明](https://docs.python.org/3.14/library/sys.html#sys.prefix)，不应用来预测 3.14 的结果。

## 补测 C26、C30、C35

将下段作为独立检查输入，用 mypy 2.5.0 的 `--python-version 3.12` 检查，含 typing_extensions。C26 单独以 3.11 为目标也得到 Any。这里检查的是类型推断，不应在 3.11 直接运行 3.12 的声明语法。

```python
from typing import TypedDict
from typing_extensions import ReadOnly

def receive(raw: object) -> int:
    if isinstance(raw, dict):
        reveal_type(raw["x"])
        return raw["x"] * 2
    return 0

class Label(TypedDict):
    name: ReadOnly[object]

class Author(TypedDict):
    name: str

author: Author = {"name": "Ada"}
label: Label = author

class MyStr(str):
    pass

def bounded[Item: str](value: Item) -> Item:
    return value

def constrained[Item: (str, bytes)](value: Item) -> Item:
    return value

reveal_type(bounded(MyStr("a")))
reveal_type(constrained(MyStr("a")))
```

原样检查：三处分别为 Any、MyStr、str，零错误。随后做两处改动：把乘法改成先声明 `field: object = raw["x"]` 再 `return field * 2`；把 Label.name 改成可写的 object。此时分别出现 operator 和 assignment 两项错误。前者说明 object 约束须放到字段上，后者说明只读访问和允许写入对兼容性的要求不同。

## 复现入口

从仓库根目录运行。先按[项目说明](../../../../README.md)准备通用依赖及专项环境。PY312、PY314T、LAB_PYTHON、WHEELS 分别指向两套额外解释器、装有 mypy 和实验用 pip 的解释器及本地 wheel 目录，uv 需在 PATH 中。

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-12-30
.venv-3.11/bin/python pep-book/tools/check_book_production.py
.venv-3.11/bin/python pep-book/review/v0.2/execution/audit.py "$PY312" "$PY314T"
.venv-3.11/bin/python -B pep-book/review/v0.2/chapter-audit/counterexamples.py
.venv-3.11/bin/python -B pep-book/review/v0.2/chapter-audit/contexts.py
"$LAB_PYTHON" pep-book/tools/type_lab.py
UV_NO_CACHE=1 "$LAB_PYTHON" pep-book/tools/packaging_lab.py "$WHEELS"
```

原样编译统计，分别用上述 3.11、3.12 解释器运行：

```python
from pathlib import Path
import re
from collections import Counter

counts = Counter()
for path in sorted(Path("pep-book/final/book/chapters").glob("*.md")):
    blocks = re.findall(r"^```python\n(.*?)\n```$", path.read_text(), re.M | re.S)
    for index, source in enumerate(blocks, 1):
        try:
            compile(source, str(path), "exec")
        except SyntaxError as error:
            print(path.name[:2], index, error.msg)
            counts["syntax"] += 1
        else:
            counts["compiled"] += 1
print(counts)
```

补充查证入口：[Black 行宽](https://black.readthedocs.io/en/stable/the_black_code_style/current_style.html#line-length)、[生成器协议](https://docs.python.org/3.14/reference/expressions.html#generator-iterator-methods)、[装饰器绑定](https://docs.python.org/3.11/reference/compound_stmts.html#function-definitions)、[日志优化](https://docs.python.org/3/howto/logging.html#optimization)、[导入缓存](https://docs.python.org/3.11/reference/import.html#the-module-cache)、[AST 解析选项](https://docs.python.org/3.11/library/ast.html#ast.parse)、[TypedDict 子类型](https://typing.python.org/en/latest/spec/typeddict.html#subtyping-between-typeddict-types)、[泛型约束](https://typing.python.org/en/latest/spec/generics.html)、[版本规范化](https://packaging.python.org/en/latest/specifications/version-specifiers/#pre-release-spelling)。

本轮只做审阅和复核。没有将原始资料的每个句子与正文逐一建对应关系，没有以所有支持版本、平台或工具交叉测试全部示意代码。I19 继续开放。
