# 读懂 Python：从 PEP 看语言设计

这是一个围绕 Python PEP 的中文学习、写作和成书项目。

项目主页：https://github.com/RichardCao/pep-python-book

项目产物包括：

- 50 篇公众号纯文本文章
- 50 个书稿章节
- 一本整合后的电子书 Markdown / HTML / PDF
- 配套代码示例、审阅标准和构建脚本

这本书不把 PEP 当索引或查询手册读。它关心的是：一个 Python 特性为什么会出现，旧方案卡在哪里，哪些方案被拒绝，语言设计最终承担了哪些工程代价。

## 成品入口

PDF 下载：

```text
https://github.com/RichardCao/pep-python-book/releases/latest/download/full-book.pdf
```

```text
pep-book/final/articles/wechat/       公众号文章
pep-book/final/book/chapters/         书稿章节
pep-book/final/book/full-book.md      整书 Markdown
pep-book/final/book/full-book.html    整书 HTML
pep-book/final/book/full-book.pdf     整书 PDF
```

封面和排版元信息：

```text
pep-book/book-meta/
```

## 本地构建

推荐 Python 3.11。

```bash
python3.11 -m venv .venv-3.11
.venv-3.11/bin/python -m pip install -r requirements.txt
```

生成整书：

```bash
.venv-3.11/bin/python pep-book/tools/build_book.py --pdf
```

校验：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-13
```

PDF 构建依赖本机可用的 headless Chrome / Google Chrome。

## 目录结构

```text
pep-book/book-meta/          书名、前言、目录、封面 brief、排版规范
pep-book/data/               PEP 索引、文章清单、处理记录
pep-book/examples/           章节配套示例代码
pep-book/final/              最终发布内容
pep-book/review/             审阅计划、评分标准和清单
pep-book/tools/              生成、校验和构建脚本
```

本仓库不包含本地虚拟环境、下载的 Python RPM、本地外部工具仓库和中间修订稿。

## 审阅与风格

审阅计划见：

```text
pep-book/review/review-plan.md
pep-book/review/scoring-rubric.md
pep-book/review/checklist-book.md
pep-book/review/checklist-wechat.md
```

最终审计报告：

```text
pep-book/final/reports/full-review-audit-2026-07-13.md
pep-book/final/reports/book-production-audit-2026-07-13.md
```

写作过程中使用了 anti-aistyle-zh 做中文风格处理。仓库只记录处理口径和 manifest，不内置外部工具仓库。

## 授权

本项目使用 MIT License。你可以自由使用、复制、修改、分发、再授权和商业使用本项目内容与代码；保留版权声明和许可声明即可。
