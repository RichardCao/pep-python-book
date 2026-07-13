# 第 46 节 PEP 602：Annual Release Cycle for Python

## 1. 本节位置

PEP 602 的标题是 `Annual Release Cycle for Python`。

它定义 Python feature release 的年度节奏，属于治理与发布流程专题。

最后这一组章节不再只问“某个语法怎么用”。我们要把 PEP 放回项目治理、发布时间表、状态流转和失败方案里读。PEP 602 是入口：语言演进首先要有节奏，生态才能围绕这个节奏安排测试、发布和兼容策略。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 602 |
| Title | Annual Release Cycle for Python |
| Status | Active |
| Type | Process |

## 3. 年度发布

PEP 602 把 Python feature release 改为每年一次。

截至 2026-07-13，PEP 602 页面说明：从 Python 3.13 开始，每个 feature release 有 2 年 full support，之后还有 3 年 security fixes。

如果项目还覆盖 Python 3.9 到 3.12，要注意这些版本使用的是 1.5 年 full support 加 3.5 年 security fixes 的旧支持节奏。

按 2026-07-13 的 Python Developer's Guide，Python 3.9 已经 EOL，Python 3.10、3.11、3.12 处在 security 阶段。这里讲的是支持周期规则，不表示这些版本在今天拥有同样的维护状态。

节奏特点：

```text
更长 alpha 阶段
beta 1 后功能冻结
正式版通常在 10 月发布
```

## 4. 设计收益

PEP 602 给出的收益：

```text
单个版本变化更小
用户更快拿到功能和修复
升级路径更平缓
发布日历更可预测
减少 Beta 1 前赶功能的压力
更容易与发行版节奏协作
```

## 5. 对项目维护的影响

项目应把年度 Python 发布纳入维护计划：

```text
更新 CI 矩阵
测试 beta 版本
调整 requires-python
规划旧版本下线
检查类型检查器和打包工具支持
```

## 6. Release Manager

PEP 602 保留一个 Release Manager 负责两个 feature release 的传统，并允许在 Steering Council 和发布经理群体同意后扩展。

发布周期改变会改变具体维护负担。

## 7. 与其他 PEP 的关系

语言功能 PEP 会绑定目标 Python 版本。年度发布让读者更容易估算新能力进入生态的时间。

例如：

```text
PEP 604 -> Python 3.10
PEP 673 -> Python 3.11
PEP 695 -> Python 3.12
```

项目能不能使用这些能力，还取决于自己的最低 Python 版本。

## 8. 工程结论

PEP 602 让 Python 演进有固定节拍。它不直接改变语法，却影响功能进入用户环境的速度。维护项目时，应把年度发布作为版本支持、CI、打包声明和迁移计划的基础节奏。

## 9. 读完应能判断

读完这一节，我们应该能判断：

```text
Python 年度发布节奏怎样影响项目的 CI 矩阵
什么时候应该提前测试 beta 版本
最低 Python 版本和 requires-python 是否需要跟着发布节奏更新
新语法进入 Python 后，项目是否已经具备使用条件
支持周期差异是否会影响旧版本下线计划
```

## 10. 参考资料

- PEP 602: https://peps.python.org/pep-0602/
- Python Developer's Guide - Status of Python versions: https://devguide.python.org/versions/
