# Batch B05 Review

## 1. 批次信息

```text
batch_id: B05
unit_ids: 021;022;023;024;025
theme: 运行时异步并发
review_focus: 事实准确性和版本边界
reviewer: Codex
review_date: 2026-07-08T14:05:52Z
mode: 只审阅记录，不覆盖初版文件
calibration: pep-book/review/calibration.md
```

## 2. 官方来源核对

| PEP | 官方链接 | 核对结果 |
| --- | --- | --- |
| PEP 393 | https://peps.python.org/pep-0393/ | Final / Standards Track / Python 3.3；稿件关于 flexible string representation 和消除 narrow/wide build 区分的描述一致 |
| PEP 492 | https://peps.python.org/pep-0492/ | Final / Standards Track / Python 3.5；稿件关于 native coroutine、`async def`、`await` 的描述一致 |
| PEP 525 | https://peps.python.org/pep-0525/ | Final / Standards Track / Python 3.6；稿件关于 asynchronous generators 的描述一致 |
| PEP 530 | https://peps.python.org/pep-0530/ | Final / Standards Track / Python 3.6；稿件关于 async comprehensions 的描述一致 |
| PEP 567 | https://peps.python.org/pep-0567/ | Final / Standards Track / Python 3.7；稿件关于 context variables 和 asyncio task context 的描述一致 |
| PEP 703 | https://peps.python.org/pep-0703/ | Final / Standards Track / Python 3.13；官方页提示该 PEP 是历史文档，当前权威文档为 https://docs.python.org/3/howto/free-threading-python.html |

checked_at: 2026-07-08T14:05:52Z

## 3. 总体观察

B05 是目前质量最稳定的一批。021-024 的公众号和书稿都已经符合目标读者口径：有一定 Python 基础、愿意理解解释器或运行时设计细节、偏 geek 风。

这一批的主线也比较清楚：

```text
021：字符串内部表示如何影响内存和兼容性
022：async/await 把协程从生成器语义中分离出来
023：异步迭代补齐流式数据处理
024：contextvars 修复同线程多 task 的上下文隔离
025：no-GIL 是解释器和生态迁移，不是性能开关
```

主要问题集中在 PEP 703：稿件事实没有明显错误，但官方页已经把 PEP 703 标为历史设计文档，并指向 free-threading HOWTO。按已校准规则，正式输出需要补一条当前性说明。

## 4. 单元审阅记录

### Unit 021：PEP 393

公众号文章：

```text
文件：pep-book/articles/wechat/021-pep-393-flexible-string-representation.md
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
文件：pep-book/book/chapters/21-pep-393-flexible-string-representation.md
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
无需单独修订。示例命令已统一为 .venv-3.11/bin/python。
```

### Unit 022：PEP 492

公众号文章：

```text
文件：pep-book/articles/wechat/022-pep-492-async-await.md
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
文件：pep-book/book/chapters/22-pep-492-async-await.md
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
无需单独修订。文章把“async/await 是语义标记，不是线程加速器”讲清楚了。
```

### Unit 023：PEP 525/530

公众号文章：

```text
文件：pep-book/articles/wechat/023-pep-525-530-async-generators-comprehensions.md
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
文件：pep-book/book/chapters/23-pep-525-530-async-generators-comprehensions.md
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
无需单独修订。异步生成器和异步推导式的边界清楚，示例无外部副作用。
```

### Unit 024：PEP 567

公众号文章：

```text
文件：pep-book/articles/wechat/024-pep-567-contextvars.md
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
文件：pep-book/book/chapters/24-pep-567-contextvars.md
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
无需单独修订。业务建议克制，没有把 ContextVar 写成隐藏依赖容器。
```

### Unit 025：PEP 703

公众号文章：

```text
文件：pep-book/articles/wechat/025-pep-703-optional-gil.md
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
文件：pep-book/book/chapters/25-pep-703-optional-gil.md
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
补一句当前性说明：PEP 703 是历史设计文档；截至 2026-07-08，free-threading 的当前权威说明应看 Python 官方 HOWTO。
官方 HOWTO 链接：https://docs.python.org/3/howto/free-threading-python.html
```

## 5. B05 问题汇总

| issue_id | unit_id | severity | target | description | status |
| --- | --- | --- | --- | --- | --- |
| B05-025-BOTH-01 | 025 | medium | both | PEP 703 稿件需补官方 free-threading HOWTO 当前权威文档提示。 | open |

## 6. B05 评分汇总

| unit_id | wechat_score | book_score | wechat_status | book_status |
| --- | ---: | ---: | --- | --- |
| 021 | 25 | 25 | publish_candidate | book_ready |
| 022 | 25 | 25 | publish_candidate | book_ready |
| 023 | 25 | 25 | publish_candidate | book_ready |
| 024 | 25 | 25 | publish_candidate | book_ready |
| 025 | 24 | 24 | publish_candidate_after_minor_revision | book_ready_after_minor_revision |

## 7. 验证记录

运行命令：

```bash
.venv-3.11/bin/python -m py_compile pep-book/examples/unicode_representation_example.py pep-book/examples/async_await_example.py pep-book/examples/async_generator_example.py pep-book/examples/contextvars_example.py pep-book/examples/optional_gil_example.py
```

结果：

```text
py_compile: pass
```

## 8. 批次结论

```text
本批是否通过：审阅通过，021-024 可直接进入发布候选，025 需补当前权威文档提示。
是否修改初版：否。
下一步：进入 B06 类型系统基础批次。
```
