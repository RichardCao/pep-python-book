# 成书生产审计报告

书名：《读懂 Python：从 PEP 看语言设计》

作者：加菲假肥

审计日期：2026-07-13

状态：complete

## 1. 产物

元信息文件：

```text
pep-book/book-meta/title.md
pep-book/book-meta/preface.md
pep-book/book-meta/toc.md
pep-book/book-meta/cover-brief.md
pep-book/book-meta/layout-spec.md
pep-book/book-meta/production-plan.md
```

整书输出：

```text
pep-book/final/book/full-book.md
pep-book/final/book/full-book.html
pep-book/final/book/full-book.pdf
```

构建脚本：

```text
pep-book/tools/build_book.py
```

## 2. P0 输入冻结

验证命令：

```bash
find pep-book/final/book/chapters -maxdepth 1 -name '*.md' | sort | wc -l
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-13
```

结果：

```text
章节数：50
Checked files: 100
Errors: 0
Warnings: 0
```

结论：通过。

## 3. P1-P3 元信息、目录、前言

已生成：

```text
title.md
layout-spec.md
cover-brief.md
toc.md
preface.md
```

目录验证结果：

```text
source_chapters 50
toc_paths 50
toc_unique_paths 50
toc_missing_paths []
toc_covers_all_sources True
```

新增元文件 anti-aistyle 风险扫描：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

结果：无命中。

未完成标记扫描：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

结果：无命中。

结论：通过。

## 4. P4 整书 Markdown

构建命令：

```bash
.venv-3.11/bin/python pep-book/tools/build_book.py
```

整书验证结果：

```text
full_part_count 7
full_chapter_count 50
full_chapter_sequence_ok True
fence_even True
```

输出：

```text
pep-book/final/book/full-book.md
```

结论：通过。

## 5. P5 HTML 与 PDF

构建命令：

```bash
.venv-3.11/bin/python pep-book/tools/build_book.py --pdf
```

PDF 排版处理：

```text
第 1 页为扉页，作者后附 create0818@163.com
第 2 页为前言
前言之后分页进入目录
目录结束后分页进入正文
目录不显示 md 文件路径
目录项使用长点线连接标题和页码
目录项带内部跳转链接
页眉左侧无时间，右侧显示前言、目录、分部或章节标题
页脚左侧无文件路径，右侧只显示页码
```

输出文件：

```text
pep-book/final/book/full-book.md    137K
pep-book/final/book/full-book.html  149K
pep-book/final/book/full-book.pdf   33M
```

PDF 检查：

```text
pages 260
page 1 includes create0818@163.com
page 2 starts with 前言
page 3 starts with 目录
page 5 starts with 第一部分
TOC page annotations: present
no file:/// or temporary path residue
HTML table_count 77
HTML pipe_table_lines_in_html 0
PDF page 6 visual table check passed
pdf_header %PDF-1.4
```

说明：当前环境没有 `pdfinfo`，已用 pypdf 抽取文本、注解和文件头做轻量验证。PDF 非空，由 headless Chrome 分段生成，再由 pypdf/reportlab 合并、写入目录链接和页眉页脚。

结论：通过。

## 6. P6 封面 Brief

封面说明已写入：

```text
pep-book/book-meta/cover-brief.md
```

覆盖内容：

```text
书名、副标题、作者
主视觉方向
文字层级
色彩建议
禁用项
验收标准
```

结论：通过。当前阶段交付封面 brief，未生成封面图片。

## 7. P7 整书质量审计

最终校验命令：

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-13
```

结果：

```text
Checked files: 100
Errors: 0
Warnings: 0
```

整书未完成标记扫描：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

结果：无命中。

整书 anti-aistyle 风险扫描：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

结果：无命中。

manifest 覆盖：

```text
manifest_missing []
```

结论：通过。

## 8. P8 人工验收点

已准备人工抽查对象：

```text
pep-book/book-meta/preface.md
pep-book/book-meta/toc.md
pep-book/book-meta/cover-brief.md
pep-book/final/book/full-book.html
pep-book/final/book/full-book.pdf
```

建议抽查项：

```text
前言是否像这本书的入口
七个分部是否符合阅读路径
任意 5 章 HTML/PDF 是否显示舒服
封面 brief 是否符合克制 geek 风
```

结论：交付物已满足自动验收条件；人工抽查作为发布前阅读校准项保留。

## 9. 完成结论

`production-plan.md` 中的完成定义已满足：

```text
book-meta 下元文件齐全
full-book.md、full-book.html、full-book.pdf 齐全且非空
50 章全部进入整书，顺序与 toc.md 一致
最终验证 0 errors / 0 warnings
未完成标记扫描无未解释命中
anti-aistyle 风险扫描无未解释命中
book-production-audit-2026-07-13.md 已记录验证结果
```

## 10. 正文外新增内容补充审计

补充审计范围：

```text
pep-book/book-meta/title.md
pep-book/book-meta/preface.md
pep-book/book-meta/toc.md
pep-book/book-meta/cover-brief.md
pep-book/book-meta/layout-spec.md
pep-book/book-meta/production-plan.md
pep-book/final/reports/book-production-audit-2026-07-13.md
```

处理结果：

```text
production-plan.md 中的扫描正则已移入 check_book_production.py
toc.md 中第七部分导读已去掉模板化时间转场
book-production-audit-2026-07-13.md 中的扫描正则已改为脚本命令
anti-aistyle-manifest.csv 已补充 production-plan.md 和本审计报告记录
```

复核命令：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

复核结果：

```text
Checked content files: 8
Errors: 0
Warnings: 0
```
