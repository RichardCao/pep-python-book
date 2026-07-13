# 《读懂 Python：从 PEP 看语言设计》成书生产计划

作者署名：加菲假肥

版本形态：电子书优先，交付 Markdown、HTML、PDF。

封面方向：克制 geek 风，以“被批注过的 PEP 草案 / 语言设计文档”为主视觉，不使用未经授权的 Python 官方 logo。

## 1. 总目标

把已经完成审阅的 50 个书稿章节整理为一本可阅读、可校验、可继续维护的电子书。

最终产物：

```text
pep-book/book-meta/title.md
pep-book/book-meta/preface.md
pep-book/book-meta/toc.md
pep-book/book-meta/cover-brief.md
pep-book/book-meta/layout-spec.md
pep-book/book-meta/production-plan.md
pep-book/final/book/full-book.md
pep-book/final/book/full-book.html
pep-book/final/book/full-book.pdf
pep-book/final/reports/book-production-audit-2026-07-13.md
```

## 2. 不变前提

```text
书名：《读懂 Python：从 PEP 看语言设计》
作者署名：加菲假肥
章节来源：pep-book/final/book/chapters/
公众号文章不参与成书合并
新增前言、目录导读、封面文案、封底文案也必须经过 anti-aistyle 处理
技术事实、代码、版本、链接仍按 review-plan.md 的技术准确性硬标准执行
```

## 3. 阶段门禁

### P0：输入冻结

目的：确认成书使用的是最终审阅后的章节，不混入草稿或 revised 版本。

执行：

```bash
find pep-book/final/book/chapters -maxdepth 1 -name '*.md' | sort
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-13
```

产物：

```text
输入章节清单
最终校验结果
```

验收：

```text
章节数 = 50
validate_outputs.py 输出 Errors: 0
validate_outputs.py 输出 Warnings: 0
review-log.csv 中 50 个单元都有 final book path
```

失败处理：

```text
章节缺失：停止合并，先补齐 final/book/chapters
校验失败：停止合并，先修正文稿或示例
```

### P1：元信息文件

目的：把书名、作者、版本形态、版权提示、阅读对象和生产规则固定下来。

执行：

```text
创建 title.md
创建 layout-spec.md
创建 cover-brief.md
```

产物：

```text
pep-book/book-meta/title.md
pep-book/book-meta/layout-spec.md
pep-book/book-meta/cover-brief.md
```

验收：

```text
title.md 含书名、作者、版本、日期
layout-spec.md 含 Markdown/HTML/PDF 的排版规则
cover-brief.md 含封面主视觉、文字层级、禁用项、验收标准
三份文件无未完成标记
三份文件通过 anti-aistyle 风险扫描
```

### P2：目录与分部导读

目的：把 50 章从平铺列表整理成可学习的路径。

建议分部：

```text
第一部分：读 PEP 之前
第二部分：控制流与语言表达
第三部分：模块、导入与运行时
第四部分：类型系统的扩张
第五部分：打包、构建与项目元数据
第六部分：发布节奏、治理与生态边界
第七部分：失败的 PEP 也值得读
```

执行：

```text
创建 toc.md
为每一部分写 150 到 300 字导读
为 50 章建立章节编号、标题、源文件路径
确认每章只出现一次
```

产物：

```text
pep-book/book-meta/toc.md
```

验收：

```text
50 章全部进入 toc.md
无重复章节
无缺失章节
每一部分都有导读
每个章节标题适合书籍目录，不只是文件名
每个源文件路径存在
```

可验证命令：

```bash
find pep-book/final/book/chapters -maxdepth 1 -name '*.md' | wc -l
rg -n "pep-book/final/book/chapters/" pep-book/book-meta/toc.md
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

### P3：前言

目的：说明为什么通过 PEP 读 Python，以及读者应该怎样使用本书。

执行：

```text
创建 preface.md
说明阅读对象：有 Python 基础、对技术好奇、偏 geek
说明本书不是 PEP 查询手册，也不是语法速查
说明阅读方法：先看问题，再看取舍，再回到今天写代码的边界
```

产物：

```text
pep-book/book-meta/preface.md
```

验收：

```text
前言能解释本书定位
不做空泛励志
不堆术语
不出现 AI 味强的正反两面套话
通过 anti-aistyle 风险扫描
无未经来源支持的事实断言
```

### P4：整书合并

目的：生成完整 Markdown 书稿。

执行：

```text
创建或更新合并脚本
按 toc.md 顺序拼接 title.md、preface.md、分部导读和 50 章
统一章节标题层级
保留每章参考资料
```

产物：

```text
pep-book/final/book/full-book.md
```

验收：

```text
full-book.md 存在
包含书名、作者、前言、目录、7 个部分、50 章
章节顺序与 toc.md 一致
没有草稿路径或未完成标记
代码块围栏成对闭合
```

可验证命令：

```bash
rg -n "^# |^## " pep-book/final/book/full-book.md
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

### P5：HTML 与 PDF

目的：生成可阅读的电子书格式。

执行：

```text
优先使用项目环境已有工具
如缺少转换工具，先记录依赖，再安装到当前 venv 或项目工具链
从 full-book.md 生成 full-book.html
从 full-book.html 或 full-book.md 生成 full-book.pdf
```

产物：

```text
pep-book/final/book/full-book.html
pep-book/final/book/full-book.pdf
```

验收：

```text
HTML 可打开
PDF 可生成且非空
标题、前言、目录、章节标题可见
代码块不破版
抽查 5 章显示正常
```

可验证命令：

```bash
test -s pep-book/final/book/full-book.html
test -s pep-book/final/book/full-book.pdf
```

### P6：封面 brief 定稿

目的：为后续封面设计或图片生成提供可执行说明。

执行：

```text
在 cover-brief.md 中固定视觉方向、文字层级、颜色、禁用项
可选：生成一版封面草图或封面图片
```

产物：

```text
pep-book/book-meta/cover-brief.md
可选：pep-book/final/book/cover.png
```

验收：

```text
封面文字包含书名、副标题、作者
缩略图下书名仍可读
不使用未经授权的 Python 官方 logo
不做培训课风格
不做明显 AI 插画感装饰
```

### P7：整书质量审计

目的：在交付前确认整书生成成功，也能经得起验收。

执行：

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-13
.venv-3.11/bin/python pep-book/tools/check_book_production.py
```

产物：

```text
pep-book/final/reports/book-production-audit-2026-07-13.md
```

验收：

```text
validate_outputs.py 结果为 0 errors / 0 warnings
未完成标记扫描无命中，或误报已记录
anti-aistyle 风险扫描无命中，或误报已记录并解释
目录路径、章节数量、输出文件存在性全部通过
```

### P8：人工验收点

目的：让成书包装在最终定稿前有一次人工校准。

建议人工抽查：

```text
前言是否像这本书的入口
目录分部是否符合阅读路径
第一部分导读是否能把读者带进书
任意 5 章 PDF/HTML 是否舒服
封面 brief 是否符合“克制 geek 风”
```

验收结论：

```text
通过：进入正式发布包整理
小修：只修 book-meta、full-book 和样式，不回改 50 章正文
大修：明确问题范围，再决定是否回到章节内容层
```

## 4. 完成定义

全部完成必须同时满足：

```text
book-meta 下 5 个元文件齐全
full-book.md、full-book.html、full-book.pdf 齐全且非空
50 章全部进入整书，顺序与 toc.md 一致
最终验证 0 errors / 0 warnings
未完成标记扫描无未解释命中
anti-aistyle 风险扫描无未解释命中
book-production-audit-2026-07-13.md 记录所有验证结果
```

## 5. 下一步执行顺序

```text
1. 执行 P0，冻结输入并记录基线
2. 执行 P1，生成 title.md、layout-spec.md、cover-brief.md
3. 执行 P2，生成 toc.md 和 7 个分部导读
4. 执行 P3，生成 preface.md
5. 等待一次人工快速确认目录、前言、封面方向
6. 执行 P4-P7，生成整书并完成审计
```
