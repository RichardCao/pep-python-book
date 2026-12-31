# 第 45 章 PEP 13：BDFL 之后，Python 怎么做决定

## 1. 本章位置

前面几章还在讨论打包工具之间的边界。到 PEP 13，边界变成了人和组织：谁能决定 Python 往哪里走，谁来监督这些决定。

BDFL 是 Benevolent Dictator For Life 的缩写，常译作“终身仁慈独裁者”。过去由 Guido van Rossum 作最后裁决。换成委员会后，读一封接受提案的公告，得区分发信人和授权主体。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 13 |
| Title | Python Language Governance |
| Status | Active |
| Type | Process |

### 先看落款，再查授权

PEP 703 的作者是 Sam Gross。它的接受公告由 Thomas Wouters 于 2023 年 10 月 24 日代表指导委员会发出。通读公告，留意分阶段推进和必要时回退的条件。若评审摘要写成“某一位开发者决定立即删除 GIL”，连主语和时间都错了。第 25 章的运行实验只能告诉你某个进程的状态，不能证明决策权限。

对照 PEP 13 的 Powers 和 PEP 1 的 PEP Review & Resolution。指导委员会有权接受、拒绝提案，也能委派裁决。PEP 编辑维护文本格式与流程；把文件合入 PEP 仓库，和批准实现是两件事。若一封公告只写了集体决定，就不要填上五个人各自投了什么票。

## 3. Steering Council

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

## 4. 核心团队

活跃核心团队成员拥有投票权。PEP 13 定义了活跃、非活跃、加入和移除相关规则。

这让长期贡献者角色从传统变成制度。

## 5. 选举

Steering Council 选举分两阶段：

```text
候选人阶段
投票阶段
```

候选人由核心团队成员提名，允许自荐。选举采用 STAR（Score Then Automatic Runoff，先评分再自动决选）的多席位变体。

PEP 13 还限制同一雇主在委员会中的席位数量，降低组织集中风险。

## 6. 表决与监督

一般事项须获非弃权委员的严格多数，利益冲突者必须弃权。移除核心团队成员的决定不可委派，至少要三分之二赞成。五人全投时，3 比 2 能通过一般事项，却不能移除成员；4 比 1 才同时满足两个门槛。

核心团队可以发起不信任投票。这让治理结构保留反向约束。

## 7. 读 PEP 时的用途

PEP 元数据里的这些字段与治理结构有关：

```text
Sponsor
PEP-Delegate
Resolution
```

`Steering Council` 不是标准 PEP header 字段；它是治理机构和决策主体。技术方案进入 Python，需要经过组织流程。

## 8. 工程结论

PEP 13 是 Python 项目的制度层说明。它把决策权、监督权、选举和利益冲突处理写进公开文档。读技术 PEP 时，理解这层治理背景，有助于判断一项改动为什么会被接受、推迟或拒绝。

## 练习：换一位落款人

沿 PEP 751 的 Author、PEP-Delegate 和 Resolution 查证，谁写了锁文件提案，谁宣布接受？能据此断言所有工具当天支持吗？

对照答案：Brett Cannon 提出，受托人 Paul Moore 在 2025 年 3 月 31 日宣布接受。原帖仍谈到工具实现；具体工具和版本要像第 44 章那样另测。

## 参考资料

- PEP 13: https://peps.python.org/pep-0013/
- PEP 1: https://peps.python.org/pep-0001/
- PEP 703: https://peps.python.org/pep-0703/
- 委员会公告： https://discuss.python.org/t/pep-703-making-the-global-interpreter-lock-optional-in-cpython-acceptance/37075
- PEP 751: https://peps.python.org/pep-0751/
- 受托人决议： https://discuss.python.org/t/77293/150
