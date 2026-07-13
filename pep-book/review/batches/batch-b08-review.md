# Batch B08 Review

## 1. 批次信息

```text
batch_id: B08
unit_ids: 036;037;038;039;040
theme: 环境打包基础
review_focus: packaging 规范和命令准确性
reviewer: Codex
review_date: 2026-07-08T14:15:16Z
mode: 只审阅记录，不覆盖初版文件
calibration: pep-book/review/calibration.md
```

## 2. 官方来源核对

| PEP | 官方链接 | 核对结果 |
| --- | --- | --- |
| PEP 405 | https://peps.python.org/pep-0405/ | Final / Standards Track / Python 3.3；稿件关于 `pyvenv.cfg`、`sys.prefix`、`sys.base_prefix` 和系统包隔离的描述一致 |
| PEP 427 | https://peps.python.org/pep-0427/ | Final / Standards Track / Topic: Packaging；官方页提示当前 wheel 规范在 PyPA Binary distribution format |
| PEP 440 | https://peps.python.org/pep-0440/ | Final / Standards Track / Topic: Packaging；官方页提示当前版本规范在 PyPA Version specifiers |
| PEP 508 | https://peps.python.org/pep-0508/ | Final / Standards Track / Topic: Packaging；官方页提示当前依赖规范在 PyPA Dependency specifiers |
| PEP 517 | https://peps.python.org/pep-0517/ | Final / Standards Track / Topic: Packaging；稿件关于 frontend/backend、hook、build isolation 的描述一致 |
| PEP 518 | https://peps.python.org/pep-0518/ | Final / Standards Track / Topic: Packaging；稿件关于 `[build-system]` 和 `requires` 的描述一致 |
| PEP 621 | https://peps.python.org/pep-0621/ | Final / Standards Track / Topic: Packaging；官方页提示当前规范在 PyPA pyproject.toml specification |
| PyPA specs | https://packaging.python.org/en/latest/specifications/ | 当前 Python packaging 规范入口 |

checked_at: 2026-07-08T14:15:16Z

## 3. 总体观察

B08 是书稿里很关键的工程批次。它把前面语言层的 PEP 拉回实际项目：

```text
036：解释器环境隔离
037：安装产物 wheel
038：版本与依赖声明语言
039：构建前端与构建后端解耦
040：项目元数据统一到 [project]
```

内容整体具备直接发布潜力，示例命令统一，示例代码只读环境或使用临时目录，没有持久副作用。

主要问题是 packaging 类 PEP 的当前规范入口。PEP 427/440/508/621 官方页已经明确提示 PEP 是历史文档，当前规范在 PyPA specs；037/038/040 稿件需要补这个入口。039 虽未在 PEP 页显示同样提示，但 packaging 当前实践仍应给 PyPA specs 入口。036 建议补 Python `venv` 文档作为当前操作文档。

另有 R0 已记录的 039 书稿问题仍成立：书稿比公众号更薄，应补 build isolation 和构建依赖鸡生蛋问题。

## 4. 单元审阅记录

### Unit 036：PEP 405

公众号文章：

```text
文件：pep-book/articles/wechat/036-pep-405-venv.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：4/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/36-pep-405-venv.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：4/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
补 Python venv 文档链接，作为 PEP 405 之外的当前操作入口。
```

### Unit 037：PEP 427

公众号文章：

```text
文件：pep-book/articles/wechat/037-pep-427-wheel.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：4/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/37-pep-427-wheel.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：4/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
补当前性提示：PEP 427 是历史设计文档，当前 wheel 规范看 PyPA Binary distribution format。
```

### Unit 038：PEP 440/508

公众号文章：

```text
文件：pep-book/articles/wechat/038-pep-440-508-version-dependency-specifiers.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：4/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/38-pep-440-508-version-dependency-specifiers.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：4/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
补当前性提示：PEP 440/508 是历史文档，当前规范分别看 PyPA Version specifiers 和 Dependency specifiers。
```

### Unit 039：PEP 517/518

公众号文章：

```text
文件：pep-book/articles/wechat/039-pep-517-518-build-backend-pyproject.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：3/5
总分：23/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/39-pep-517-518-build-backend-pyproject.md
章节定位：5/5
事实准确性：5/5
学习路径：4/5
示例：5/5
出版一致性：4/5
总分：23/25
状态：book_ready_after_minor_revision
```

建议：

```text
公众号和书稿补 PyPA pyproject/build-system 当前规范入口。
书稿按 R0-039-B-01 补一小节 build isolation 与构建依赖鸡生蛋问题。
```

### Unit 040：PEP 621

公众号文章：

```text
文件：pep-book/articles/wechat/040-pep-621-project-metadata.md
标题与选题：5/5
开头：5/5
主线：5/5
示例：5/5
表达：4/5
总分：24/25
状态：publish_candidate_after_minor_revision
```

书稿章节：

```text
文件：pep-book/book/chapters/40-pep-621-project-metadata.md
章节定位：5/5
事实准确性：5/5
学习路径：5/5
示例：5/5
出版一致性：4/5
总分：24/25
状态：book_ready_after_minor_revision
```

建议：

```text
补当前性提示：PEP 621 是历史设计文档，当前项目元数据规范看 PyPA pyproject.toml specification。
```

## 5. B08 问题汇总

| issue_id | unit_id | severity | target | description | status |
| --- | --- | --- | --- | --- | --- |
| B08-036-BOTH-01 | 036 | low | both | venv 稿件可补 Python venv 当前文档入口。 | open |
| B08-037-BOTH-01 | 037 | medium | both | PEP 427 官方页已标为历史文档，稿件需补 PyPA wheel 当前规范提示。 | open |
| B08-038-BOTH-01 | 038 | medium | both | PEP 440/508 官方页已标为历史文档，稿件需补 PyPA version/dependency specifiers 当前规范提示。 | open |
| B08-039-BOTH-01 | 039 | medium | both | PEP 517/518 稿件需补 PyPA pyproject/build-system 当前规范入口。 | open |
| R0-039-B-01 | 039 | medium | book | 书稿比公众号更薄，可补 build isolation 和构建依赖鸡生蛋问题。 | open |
| B08-040-BOTH-01 | 040 | medium | both | PEP 621 官方页已标为历史文档，稿件需补 PyPA pyproject.toml 当前规范提示。 | open |

## 6. B08 评分汇总

| unit_id | wechat_score | book_score | wechat_status | book_status |
| --- | ---: | ---: | --- | --- |
| 036 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 037 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 038 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 039 | 23 | 23 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |
| 040 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |

## 7. 验证记录

运行命令：

```bash
.venv-3.11/bin/python -m py_compile pep-book/examples/venv_layout_example.py pep-book/examples/wheel_inspection_example.py pep-book/examples/version_dependency_specifier_example.py pep-book/examples/build_backend_pyproject_example.py pep-book/examples/project_metadata_example.py
```

结果：

```text
py_compile: pass
```

## 8. 批次结论

```text
本批是否通过：审阅通过，但 packaging 当前规范入口必须统一补齐。
是否修改初版：否。
下一步：进入 B09 打包治理交界批次。
```
