# 第 45 节 PEP 13：BDFL 之后，Python 怎么做决定

## 1. 本节位置

前面几节还在讨论打包工具之间的边界。到 PEP 13，边界变成了人和组织：谁能决定 Python 往哪里走，谁来监督这些决定。

PEP 13 的标题是 `Python Language Governance`。

它进入本书“治理、流程与版本发布”部分，解释 BDFL 模式结束后 Python 项目的决策结构。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 13 |
| Title | Python Language Governance |
| Status | Active |
| Type | Process |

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

候选人由核心团队成员提名，允许自荐。投票使用 STAR voting 的多赢家变体。

PEP 13 还限制同一雇主在委员会中的席位数量，降低组织集中风险。

## 6. 表决与监督

委员会表决需要非弃权成员的严格多数。有利益冲突的成员必须弃权。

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

## 9. 读完应能判断

读完这一节，我们应该能判断：

```text
Steering Council 的权力来源和限制分别是什么
核心团队在选举、监督和长期维护中承担什么角色
为什么同一雇主席位限制属于治理设计，而不是人事细节
读其他 PEP 的 Sponsor、PEP-Delegate、Resolution 字段时应该联想到什么
为什么当前 Steering Council 名单不能写死，必须以 PEP 13 官方页面为准
```

## 10. 参考资料

- PEP 13: https://peps.python.org/pep-0013/
