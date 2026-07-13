# Batch B03 Review

## 1. 批次信息

```text
batch_id: B03
unit_ids: 011;012;013;014;015
theme: 语言核心语法
review_focus: 公众号吸引力与书稿语法解释
reviewer: Codex
review_date: 2026-07-08T13:59:56Z
mode: 只审阅记录，不覆盖初版文件
calibration: pep-book/review/calibration.md
```

## 2. 官方来源核对

| PEP | 官方链接 | 核对结果 |
| --- | --- | --- |
| PEP 318 | https://peps.python.org/pep-0318/ | Final / Standards Track / Python 2.4，与稿件一致 |
| PEP 498 | https://peps.python.org/pep-0498/ | Final / Standards Track / Python 3.6，与稿件一致 |
| PEP 572 | https://peps.python.org/pep-0572/ | Final / Standards Track / Python 3.8，与稿件一致 |
| PEP 570 | https://peps.python.org/pep-0570/ | Final / Standards Track / Python 3.8，与稿件一致 |
| PEP 634 | https://peps.python.org/pep-0634/ | Final / Standards Track / Python 3.10；官方页提示历史文档 |
| PEP 635 | https://peps.python.org/pep-0635/ | Final / Informational / Python 3.10，与稿件一致 |
| PEP 636 | https://peps.python.org/pep-0636/ | Final / Informational / Python 3.10，与稿件一致 |

checked_at: 2026-07-08T13:59:56Z

## 3. 总体观察

B03 是语言核心语法批次，公众号文章普遍有明确的误区纠偏入口：

```text
装饰器：函数变换挪到声明现场
f-string：表达式放回字符串现场
海象运算符：表达式里的局部复用
仅位置参数：保护 API 的外部名字
match/case：读形状，不是 switch
```

按校准口径，这批公众号基本达标。书稿章节也有足够教材结构，特别是 015 对模式类型的拆分适合作为语法章节模板。

主要问题仍是项目一致性：

```text
1. 示例命令仍使用 python3。
2. PEP 634 书稿已有历史文档提示，公众号可按校准规则补极短提示。
3. 011 的装饰器示例有 type ignore，修订稿可解释它来自 TypeVar/Callable 返回类型限制，避免读者误会。
```

## 4. 单元审阅记录

### Unit 011：PEP 318

公众号文章：

```text
文件：pep-book/articles/wechat/011-pep-318-decorators.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：4/5
表达：5/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/11-pep-318-decorators.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：4/5
出版一致性：5/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
示例命令统一为 .venv-3.11/bin/python pep-book/examples/decorator_example.py。
修订稿可补一句说明示例中的 type ignore 是为保持装饰器类型简洁，不影响运行时语义。
```

### Unit 012：PEP 498

公众号文章：

```text
文件：pep-book/articles/wechat/012-pep-498-f-strings.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：4/5
表达：5/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/12-pep-498-f-strings.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：4/5
出版一致性：5/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
示例命令统一为 .venv-3.11/bin/python pep-book/examples/f_string_example.py。
PEP 701 的后续关系已提到，当前粒度足够。
```

### Unit 013：PEP 572

公众号文章：

```text
文件：pep-book/articles/wechat/013-pep-572-assignment-expressions.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：4/5
表达：5/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/13-pep-572-assignment-expressions.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：4/5
出版一致性：5/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
示例命令统一为 .venv-3.11/bin/python pep-book/examples/assignment_expression_example.py。
公众号文章争议背景写得克制，不需要补政治化历史。
```

### Unit 014：PEP 570

公众号文章：

```text
文件：pep-book/articles/wechat/014-pep-570-positional-only.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：4/5
表达：5/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/14-pep-570-positional-only.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：4/5
出版一致性：5/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
示例命令统一为 .venv-3.11/bin/python pep-book/examples/positional_only_example.py。
```

### Unit 015：PEP 634/635/636

公众号文章：

```text
文件：pep-book/articles/wechat/015-pep-634-635-636-structural-pattern-matching.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：4/5
表达：4/5
总分：23/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/15-pep-634-635-636-structural-pattern-matching.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：4/5
出版一致性：5/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
示例命令统一为 .venv-3.11/bin/python pep-book/examples/pattern_matching_example.py。
按校准规则，公众号可补一句：PEP 634 是历史规格入口，今天的精确规则以语言参考为准。
```

## 5. B03 问题汇总

| issue_id | unit_id | severity | target | description | status |
| --- | --- | --- | --- | --- | --- |
| B03-011-BOTH-01 | 011 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| B03-011-B-01 | 011 | low | book | 装饰器示例含 `type: ignore`，书稿可解释其类型原因。 | open |
| B03-012-BOTH-01 | 012 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| B03-013-BOTH-01 | 013 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| B03-014-BOTH-01 | 014 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| R0-015-BOTH-01 | 015 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| R0-015-W-01 | 015 | low | wechat | 公众号可补 PEP 634 历史文档提示。 | open |

## 6. B03 评分汇总

| unit_id | wechat_score | book_score | wechat_status | book_status |
| --- | ---: | ---: | --- | --- |
| 011 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 012 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 013 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 014 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 015 | 23 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |

## 7. 验证记录

运行命令：

```bash
.venv-3.11/bin/python -m py_compile pep-book/examples/decorator_example.py pep-book/examples/f_string_example.py pep-book/examples/assignment_expression_example.py pep-book/examples/positional_only_example.py pep-book/examples/pattern_matching_example.py
```

结果：

```text
py_compile: pass
```

## 8. 批次结论

```text
本批是否通过：审阅通过，主要问题是示例命令统一和 015 的历史文档提示。
是否修改初版：否。
是否需要用户反馈：否。继续 B04-B10 审阅即可。
```

