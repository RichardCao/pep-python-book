# 当前计划可执行性检查

检查日期：2026-07-08

结论：可以开始执行，但原始 `plan.md` 只是总纲，不足以单独支撑每日推进。现在已经补齐执行层文件，可以从第 1 周直接开始。

## 已具备的部分

- 有完整总纲：`plan.md`
- 有文章模板：`unit-template.md`
- 有第一篇文章草稿：`units/001-how-to-read-a-pep.md`
- 有官方 PEP 索引：`data/peps-index.csv`
- 有统计摘要：`data/pep-summary.md`
- 有初始代码示例：`examples/`
- 有 Python 环境约定：根目录 `PYTHON_ENV.md`

## 原计划的主要问题

### 1. 缺少“下一篇写什么”

`plan.md` 按阶段描述了方向，但没有把阶段拆成明确的文章队列。执行时容易卡在选题。

已补充：`data/article-backlog.csv`

### 2. 缺少近期周计划

两年计划太长，不能直接指导今天、明天、本周做什么。

已补充：`progress.md`

### 3. 缺少文章创建流程

只有模板，没有命名规则、编号规则和创建命令。

已补充：`tools/new_unit.py`

### 4. 缺少完成标准

原计划有质量标准，但没有转成每篇文章可勾选的验收项。

已补充：`progress.md` 中的“单篇文章完成标准”。

### 5. 缺少状态追踪字段

`peps-index.csv` 是 PEP 维度，写公众号文章还需要文章维度。

已补充：`data/article-backlog.csv`，按文章记录状态。

## 现在可以怎么执行

第一周只做 3 件事：

1. 完成 `units/001-how-to-read-a-pep.md`
2. 创建并完成 `002-pep-1-purpose-and-guidelines.md`
3. 更新 `data/article-backlog.csv` 中对应文章状态

不要一开始就追求覆盖所有 PEP。先把写作节奏跑通，再扩展到语言核心、类型系统和打包专题。

## 执行命令

更新 PEP 索引：

```bash
python3 pep-book/tools/fetch_pep_index.py
```

创建新文章草稿：

```bash
python3 pep-book/tools/new_unit.py 002 "PEP 1：PEP 是怎么工作的"
```

查看当前 backlog：

```bash
sed -n '1,40p' pep-book/data/article-backlog.csv
```

## 风险

最大风险不是技术难度，而是范围过大。729 篇 PEP 如果不分层，很容易变成资料收集项目，而不是写作项目。

当前约束是：每周至少产出 1 篇文章；每篇文章只围绕 1 个核心问题；每 8 到 12 篇文章整理成一个书稿章节。

