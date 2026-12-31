# 第 6 章 PEP 387：向后兼容政策

## 1. 本章位置

旧关键字已经有了替代品，为什么还要留在签名里？PEP 387 让 Python 核心语言和标准库的维护者在动手前先回答两个问题：哪些行为已经许给了用户，迁移要留多久？

## 2. 资料卡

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

## 3. 为什么兼容性重要

Python 核心语言和标准库被大量应用与库依赖。

一个新版本如果轻易破坏旧代码，受影响的不只是一小段脚本。下游库、发行版、企业 CI、教学材料和长期无人维护的系统都会被拖进去。

因此，Python 演进必须控制破坏面。

兼容性政策会让一些设计看起来不够干净。旧别名、旧参数、保留很久的模块和行为，很多来自这笔维护账。

## 4. 公共 API 的范围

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

## 5. 不属于公共 API 的内容

PEP 387 也列出一些不受同样保护的内容：

- 前导下划线的名字，特殊名字除外。
- 明确公开标记为 private 的对象。
- 未被文档列为公共 API 的导入模块。
- 内部类继承模式。
- 测试套件。
- 按 PEP 411 标记为 provisional 的 API。

其中一个细节很重要：没有文档，并不会自动让对象成为 private。

库作者如果要保留修改自由，应通过命名、文档和导出策略明确内部边界。

## 6. 基本兼容性政策

PEP 387 的基本判断包括：

- 不兼容变化要有足够大的收益和足够低的破坏成本。
- 没有经过弃用流程时，相邻两个 Python 版本之间不能不兼容地改变 API 行为。
- 特性不能在没有通知的情况下从相邻版本中移除。
- 无法给 warning 的变化要咨询 Steering Council。

这几条让不兼容变化变成显式流程，而不是一次普通提交。

## 7. 软弃用

软弃用用于这种情况：某个 API 不推荐新代码继续使用，但已有代码继续使用仍然安全。

软弃用的特征：

- API 仍保留文档。
- API 仍保留测试。
- 不安排明确移除。
- 不发运行时 warning。
- 文档应说明为什么应避免使用，并尽量给替代方案。

软弃用适合维护成本不高、破坏面可能很大、但设计方向已经不推荐的 API。

## 8. 常规弃用流程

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

## 9. warning 示例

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

### 给一个关键字改名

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

## 10. 对新特性的约束

PEP 387 不只约束删除旧功能，也约束新增功能。

一旦一个名字、行为或异常进入公共 API，后续改变就要经过兼容性政策。新特性越随意，未来维护账越高。

这解释了为什么有些 API 会先以 provisional 状态出现。PEP 411 现在是 Superseded，但 PEP 387 仍引用 provisional API 规则：早期接口需要一个试验空间，避免设计还没稳定就被永久锁住。

## 11. 给库作者的 mini 政策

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

## 12. 小结

PEP 387 解释了 Python 为什么不能只按“更干净”演进。

公共 API 是承诺。承诺一旦扩散到生态，修改成本就不再由核心开发者独自承担。兼容性政策让这种成本在设计阶段被看见。

后续阅读语法和标准库 PEP 时，可以一直追问：这个设计会给未来留下哪些公共承诺？

下一章开始进入生成器。表面上它是控制流新能力，背后仍然绕不开这一章的问题：一个新语法会怎样改变旧代码、旧工具和旧读法。

## 练习：两套日历

库的 2.0 在首次告警后八个月发布，能按上例删旧关键字吗？如果旧接口的 `None` 是有效值呢？

对照答案：仍差四个月，保留入口并更新移除通知。若必须区分显式的 `None` 和缺省，用唯一哨兵对象检测是否传参；否则旧调用会悄悄改变意思。

## 参考资料

- PEP 387: https://peps.python.org/pep-0387/
- PEP 411: https://peps.python.org/pep-0411/
- PEP 602: https://peps.python.org/pep-0602/
- PEP 702: https://peps.python.org/pep-0702/
