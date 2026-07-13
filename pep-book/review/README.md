# Review Workspace

本目录用于审阅 50 篇公众号文章和 50 个书稿章节。

入口文件：

```text
review-plan.md          完整审阅计划
checklist-wechat.md     公众号文章检查清单
checklist-book.md       书稿章节检查清单
scoring-rubric.md       评分与严重级别规则
review-batches.csv      批次安排
review-log.csv          每个单元的审阅状态
cross-feedback.csv      公众号与书稿之间的交叉反馈
batches/                每批审阅记录
```

推荐执行顺序：

```text
1. 读 review-plan.md
2. 用 R0 样审校准标准
3. 按 B01 到 B10 分批审阅
4. 每批复制 batches/batch-template.md 生成 batch-XX-review.md
5. 更新 review-log.csv 和 cross-feedback.csv
6. 全书级审阅后关闭所有 high/blocker 问题
```

