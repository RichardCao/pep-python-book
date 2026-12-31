# Contributing

这个项目的主要产物是中文技术文章和书稿。提交修改时请尽量保持范围清楚。

## 修改正文

- 最终书稿章节在 `pep-book/final/book/chapters/`
- 最终公众号文章在 `pep-book/final/articles/wechat/`
- 章节示例代码在 `pep-book/examples/`

修改涉及事实、版本、PEP 状态、代码示例或链接时，需要同时说明依据。

## 本地验证

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-12-30
```

如果修改了整书结构或封面，请重新构建：

```bash
.venv-3.11/bin/python pep-book/tools/build_book.py --pdf
```

## 写作标准

审阅标准见：

```text
pep-book/review/review-plan.md
pep-book/review/scoring-rubric.md
pep-book/review/checklist-book.md
pep-book/review/checklist-wechat.md
```

技术准确性采用硬标准：每一句话、每段代码、每段信息都要能被核验。低级事实、版本、状态、链接或代码错误按 blocker 处理。

改动类型或打包示例时，按 README 的专项实验复现正例和预期失败。修订证据及发布门槛见 `pep-book/review/v0.2/README.md`。
