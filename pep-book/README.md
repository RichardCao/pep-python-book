# PEP 系列学习与成书项目

这个目录用于把“学完所有 PEP”拆成可执行、可追踪、可写作的长期项目。

目标不是按编号机械读完，而是把每篇 PEP 放入 Python 语言设计、工程实践、类型系统、打包生态、社区治理和历史方案的上下文中。每个学习单元按一篇公众号文章的体量设计，最终沉淀为一本系统性书稿。

## 文件结构

- `plan.md`：完整学习、写作和成书计划。
- `style-guide.md`：读者画像、写作气质和 anti-aistyle 处理口径。
- `output-plan.md`：公众号文章与书稿章节的输出分层。
- `unit-template.md`：每个单元文章的固定模板。
- `tools/fetch_pep_index.py`：从官方 PEP API 拉取索引，生成本地清单。
- `data/`：脚本生成的 PEP 索引和统计摘要。
- `examples/`：配合文章使用的代码示例。
- `units/`：后续逐篇文章/章节草稿。

## 推荐工作流

1. 先读 `execution-review.md`，确认当前计划的可执行状态。
2. 运行 `python3 pep-book/tools/fetch_pep_index.py` 更新官方 PEP 清单。
3. 按 `progress.md` 执行最近 4 周任务。
4. 从 `data/article-backlog.csv` 选择下一篇文章。
5. 用 `python3 pep-book/tools/new_unit.py <编号> <标题>` 创建草稿。
6. 为涉及语法、类型、打包、异步、运行时行为的 PEP 补充 `examples/` 中的代码。
7. 每完成 8 到 12 篇文章，整理为一个书稿章节。

## 当前执行入口

- 可执行性检查：`execution-review.md`
- 最近 4 周：`progress.md`
- 文章清单：`data/article-backlog.csv`
- 第一篇草稿：`units/001-how-to-read-a-pep.md`
- 写作风格：`style-guide.md`
- 最终稿处理记录：`data/anti-aistyle-manifest.csv`

## 官方来源

- PEP 索引：https://peps.python.org/
- PEP API：https://peps.python.org/api/peps.json
- PEP 1：https://peps.python.org/pep-0001/
