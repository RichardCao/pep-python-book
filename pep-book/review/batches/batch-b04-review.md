# Batch B04 Review

## 1. 批次信息

```text
batch_id: B04
unit_ids: 016;017;018;019;020
theme: 异常与导入系统
review_focus: 跨章节概念一致性
reviewer: Codex
review_date: 2026-07-08T14:02:11Z
mode: 只审阅记录，不覆盖初版文件
calibration: pep-book/review/calibration.md
```

## 2. 官方来源核对

| PEP | 官方链接 | 核对结果 |
| --- | --- | --- |
| PEP 654 | https://peps.python.org/pep-0654/ | Final / Standards Track / Python 3.11；官方页提示 canonical 文档在 docs.python.org |
| PEP 302 | https://peps.python.org/pep-0302/ | Final / Standards Track / Python 2.3；现代接口已由 importlib 取代 |
| PEP 328 | https://peps.python.org/pep-0328/ | Final / Standards Track / Python 2.4, 2.5, 2.6，与稿件一致 |
| PEP 420 | https://peps.python.org/pep-0420/ | Final / Standards Track / Python 3.3，与稿件一致 |
| PEP 451 | https://peps.python.org/pep-0451/ | Final / Standards Track / Python 3.4，与稿件一致 |

checked_at: 2026-07-08T14:02:11Z

## 3. 总体观察

B04 是一个从语言异常机制切入 import 系统的批次。内容质量整体稳定。

本批的书稿章节明显比公众号更教材化，尤其是 PEP 302/420/451 三章形成了一条导入系统演进线：

```text
PEP 302：finder/loader
PEP 420：namespace package
PEP 451：ModuleSpec
```

主要问题：

```text
1. 016/017/018 的示例命令仍使用 python3。
2. PEP 654 官方页明确提示 canonical docs 已迁移，公众号也应按校准规则补极短提示。
3. PEP 302 公众号已提示 importlib 文档取代当前说明，符合要求。
```

## 4. 单元审阅记录

### Unit 016：PEP 654

公众号文章：

```text
文件：pep-book/articles/wechat/016-pep-654-exception-groups.md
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
文件：pep-book/book/chapters/16-pep-654-exception-groups.md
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
公众号补一句：PEP 654 是历史设计文档，今天的 exception groups 和 except* 细节以官方文档为准。
示例命令统一为 .venv-3.11/bin/python pep-book/examples/exception_group_example.py。
```

### Unit 017：PEP 302

公众号文章：

```text
文件：pep-book/articles/wechat/017-pep-302-import-hooks.md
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
文件：pep-book/book/chapters/17-pep-302-import-hooks.md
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
示例命令统一为 .venv-3.11/bin/python pep-book/examples/import_hook_example.py。
当前文章已经说明新代码应使用 importlib，不应照抄旧 find_module/load_module API。
```

### Unit 018：PEP 328

公众号文章：

```text
文件：pep-book/articles/wechat/018-pep-328-absolute-relative-imports.md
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
文件：pep-book/book/chapters/18-pep-328-absolute-relative-imports.md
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
示例命令统一为 .venv-3.11/bin/python pep-book/examples/relative_import_example.py。
示例临时修改 sys.path 后恢复，副作用可接受。
```

### Unit 019：PEP 420

公众号文章：

```text
文件：pep-book/articles/wechat/019-pep-420-namespace-packages.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：5/5
总分：25/25
状态：publish_candidate
```

书稿章节：

```text
文件：pep-book/book/chapters/19-pep-420-namespace-packages.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：5/5
总分：25/25
状态：book_ready
```

建议：

```text
无需单独修订。示例已使用 .venv-3.11 命令，并用 tempfile 控制副作用。
```

### Unit 020：PEP 451

公众号文章：

```text
文件：pep-book/articles/wechat/020-pep-451-modulespec.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：5/5
总分：25/25
状态：publish_candidate
```

书稿章节：

```text
文件：pep-book/book/chapters/20-pep-451-modulespec.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：5/5
总分：25/25
状态：book_ready
```

建议：

```text
无需单独修订。它可作为导入系统章节的结构标杆。
```

## 5. B04 问题汇总

| issue_id | unit_id | severity | target | description | status |
| --- | --- | --- | --- | --- | --- |
| B04-016-W-01 | 016 | low | wechat | PEP 654 公众号可补官方 canonical docs 已迁移提示。 | open |
| B04-016-BOTH-01 | 016 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| B04-017-BOTH-01 | 017 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |
| B04-018-BOTH-01 | 018 | medium | both | 示例命令未统一为 `.venv-3.11/bin/python ...`。 | open |

## 6. B04 评分汇总

| unit_id | wechat_score | book_score | wechat_status | book_status |
| --- | ---: | ---: | --- | --- |
| 016 | 23 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 017 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 018 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 019 | 25 | 25 | publish_candidate | book_ready |
| 020 | 25 | 25 | publish_candidate | book_ready |

## 7. 验证记录

运行命令：

```bash
.venv-3.11/bin/python -m py_compile pep-book/examples/exception_group_example.py pep-book/examples/import_hook_example.py pep-book/examples/relative_import_example.py pep-book/examples/namespace_package_example.py pep-book/examples/modulespec_example.py
```

结果：

```text
py_compile: pass
```

## 8. 批次结论

```text
本批是否通过：审阅通过，主要问题是 016-018 示例命令统一和 016 的历史文档提示。
是否修改初版：否。
是否需要用户反馈：否。继续 B05-B10 审阅即可。
```

