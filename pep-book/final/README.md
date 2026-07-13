# Final Output Area

```text
created_at: 2026-07-10
purpose: 发布候选稿与成书候选稿
```

`pep-book/final/` 是最终输出区。

`pep-book/revised/` 仍是修订工作区，允许保留中间稿、样张和待迁移内容。进入 `final/` 的文件才视为发布候选。

## Directory Layout

```text
pep-book/final/articles/wechat/
pep-book/final/book/chapters/
pep-book/final/reports/
```

## WeChat Articles

公众号文章输出到：

```text
pep-book/final/articles/wechat/*.txt
```

要求：

```text
纯文本 .txt
第一行摘要，不超过 60 字
第二行作者按
无空行
无 Markdown 标题
无 fenced code block
示例命令只放在文末附录式说明中
已经按 anti-aistyle-zh 规则低介入处理
```

## Book Chapters

书稿章节输出到：

```text
pep-book/final/book/chapters/*.md
```

要求：

```text
Markdown
前 1/3 先建立问题和设计压力
资料卡默认后移
示例部分说明运行后观察什么
包含“读完应能判断”
有参考资料
已经按 anti-aistyle-zh 规则低介入处理
```

## Validation

每批进入 `final/` 前，先在 `revised/` 或 `samples/` 通过校验。

进入 `final/` 后，需要运行：

```bash
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-07-10
```

## Human Checkpoints

按逻辑块推进，每完成一个块，在 `pep-book/final/reports/` 写一份检查记录。

检查重点：

```text
公众号是否像独立文章
书稿是否有回看价值
当前规范和时间敏感内容是否已复核
示例命令是否可运行
是否有明显 AI 腔或讲义腔
```
