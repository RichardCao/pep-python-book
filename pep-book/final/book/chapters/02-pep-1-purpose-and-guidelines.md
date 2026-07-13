# 第 2 节 PEP 1：提案系统本身

## 1. 本节位置

PEP 1 的标题是 `PEP Purpose and Guidelines`。它是一篇 Active 状态的 Process PEP。

这篇文档不引入语法，也不定义标准库 API。它定义 PEP 机制：什么变化值得写成 PEP，PEP 有哪些类型，一篇 PEP 应该包含哪些部分，谁负责推动和决策，状态如何流转。

读 PEP 1，等于先读 Python 社区的设计协议。

## 2. PEP 要解决的流程问题

语言会不断收到改动请求。

有些只是 bug fix。有些是局部 API 调整。有些会改变语言语法、标准库行为、打包规范或治理方式。

如果所有变化都用同一套轻量流程，重大设计会缺少历史记录。如果每个小修小补都要求正式提案，社区会被流程拖住。

PEP 1 在中间划线：影响面大的设计进入 PEP；普通改动留在 issue、pull request 和日常讨论里。

这条线让 PEP 保持重量。它不是愿望清单，也不是所有变更的排队窗口。

## 3. 一个 PEP 只处理一个主要想法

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

## 4. 三种 PEP

PEP 1 定义三种 PEP。

| 类型 | 内容 | 阅读重点 |
| --- | --- | --- |
| Standards Track | 语言特性、实现变化、互操作标准 | Specification、兼容性、参考实现 |
| Informational | 背景、指导、经验 | 判断框架、适用边界 |
| Process | 流程、治理、决策规则 | 角色、状态、权限 |

PEP 1 属于 Process PEP。它讨论 Python 社区改变 Python 的方式，不讨论解释器运行机制。

这一点会影响后续阅读。比如 PEP 8 是 Active 状态的 Process PEP，它更像协作规范；PEP 20 是 Informational PEP，它更像设计偏好；PEP 343 是 Standards Track PEP，它会落到具体语法。

## 5. PEP 的角色

PEP 流程里有几类角色。

### 5.1 Author / Champion

Author 是作者，champion 是推动者。很多时候这两个角色重合。

推动者不只是写下想法。他要组织讨论，吸收反馈，记录异议，修改文本，把分散争论压成一份可审查的设计文档。

这个角色承担的是维护讨论对象的责任。

### 5.2 Sponsor

非核心开发者也能提出 PEP，但通常需要 sponsor 帮助进入流程。

Sponsor 不是“保送人”。他提供流程指导，帮助作者理解要求、选择讨论场所、准备文档。

这个设计让外部贡献者有入口，也让流程不会因为缺少上下文而失控。

### 5.3 PEP Editors

PEP editors 负责编辑流程：编号、格式、仓库维护、状态更新。

他们会检查文档是否结构完整、标题是否合适、内容是否达到 PEP 的基本门槛。

他们不负责判断这个设计该不该被 Python 接受。

这条边界很重要。文档合格和方案正确，是两件事。

### 5.4 Steering Council / PEP-Delegate

Steering Council 是 Python 当前治理结构中的最高决策权威。

某些 PEP 会交给 PEP-Delegate 决策。这样能让特定领域专家处理具体提案，同时保留治理责任。

## 6. 从想法到归档

PEP 1 描述的流程可以压成一条状态线：

```text
idea
  -> discussion
  -> draft PEP
  -> editor review
  -> numbered PEP
  -> public discussion
  -> decision
  -> accepted / final / rejected / withdrawn / superseded
```

实际过程会更曲折。一个 PEP 可能被多次修改，可能延期，可能被后继 PEP 替代，也可能因为讨论后发现方向不合适而撤回。

对读者来说，背流程没什么价值。更该看的是每篇 PEP 停在了哪一站。

## 7. PEP 的结构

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

## 8. 状态如何影响阅读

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

## 9. PEP 和落地文档的关系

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

## 10. 把 PEP 1 借给自己的技术方案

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

## 11. 小实验：查看 PEP 分布

可以用官方 API 快速看 PEP 的整体形状：

```python
import json
from collections import Counter
from urllib.request import urlopen

peps = json.load(urlopen("https://peps.python.org/api/peps.json"))

for field in ["status", "type", "topic"]:
    print(field)
    counter = Counter((pep.get(field) or "none") for pep in peps.values())
    for name, count in counter.most_common():
        print(f"  {name}: {count}")
```

跑这段代码能看到：PEP 不是语言特性清单。它同时包含流程、治理、发布、typing、packaging、失败方案和历史包袱。

这也是本书按主题读，而不是按编号读的原因。

## 12. 小结

PEP 1 定义了 PEP 系统的入口规则。

读完它，再看任何 PEP，都先问四件事：它是什么类型，处于什么状态，试图解决什么问题，有没有留下可追踪的设计理由。

后面的章节会继续沿用这个顺序。我们不只看 Python 加了什么，也看它拒绝了什么。

## 练习

1. 选一篇你熟悉的 PEP，标出它的 Type 和 Status。
2. 找到它的 Motivation 和 Rejected Ideas，各写三句话摘要。
3. 给你正在维护的一个项目写一份 1 页以内的 mini-PEP，必须包含 Rejected Ideas。

## 参考资料

- PEP 1: https://peps.python.org/pep-0001/
- PEP 13: https://peps.python.org/pep-0013/
- PEP 387: https://peps.python.org/pep-0387/
- PEP API: https://peps.python.org/api/peps.json

## 13. 资料卡

| 字段 | 内容 |
| --- | --- |
| 核心 PEP | PEP 1, PEP 8, PEP 13, PEP 20, PEP 343, PEP 387 |
| 阅读类型 | 设计记录 / 工程判断 |
| 当前规范入口 | 见参考资料与正文提示 |

## 14. 读完应能判断

读完这一节，我们应该能判断：

```text
一个想法是否需要进入 PEP 级别的正式流程
Standards Track、Informational、Process 三类 PEP 应该怎样读
Author、Sponsor、PEP editors、Steering Council / PEP-Delegate 分别承担什么责任
Draft、Accepted、Provisional、Final、Active、Rejected、Withdrawn、Superseded、Deferred 分别改变了什么读法
Final PEP 何时应回到官方文档或生态规范确认当前行为
```
