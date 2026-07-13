# PEP 书稿与公众号文章审阅计划

## 1. 审阅目标

本轮审阅对象：

```text
pep-book/articles/wechat/   50 篇公众号文章
pep-book/book/chapters/     50 个书稿章节
pep-book/examples/          示例代码
```

审阅目标分两条线：

```text
公众号文章：判断是否适合单篇发布，是否有阅读吸引力和转发价值。
书稿章节：判断是否适合连续阅读，是否具备章节递进、可回查性和出版稳定性。
```

两条线分开评分，但问题可以互相引用。任一侧发现的问题，都必须在 `cross-feedback.csv` 里标注是否影响另一侧。

## 2. 审阅原则

- 先判断结构，再修句子。
- 先核事实，再打磨表达。
- 公众号文章按“介于两者，偏可发布技术随笔”审阅：保留技术密度，同时要求标题、开头、结尾具备发布感。
- 书稿章节按“更教材化”审阅：补动机、概念定义、章节衔接和复习价值。
- 任何修改都要能回到官方 PEP、示例代码或项目内统一规范。
- 所有最终稿仍需符合 `pep-book/style-guide.md` 和 anti-aistyle 处理要求。
- 审阅结果不得覆盖初版文件。若需要修订稿，必须写入单独目录。
- 示例运行命令统一使用 `.venv-3.11/bin/python ...`。
- 公众号只在 typing、packaging、时间敏感 PEP 中提示“PEP 是历史文档，现行规范见官方文档/规范”。
- 时间敏感内容正式审阅时必须联网核对，并记录核对日期。

## 3. 审阅轮次

### R0：样审校准

目标：用 5 个代表单元校准评分标准。

样审单元：

```text
001 方法论
015 结构化模式匹配
025 可选 GIL
035 PEP 695 类型参数语法
039 PEP 517/518 构建系统
```

验收条件：

- 5 个单元都完成公众号和书稿双线评分。
- 每个单元至少产出 1 条可执行修改建议，若没有问题必须写明理由。
- 根据样审结果更新 checklist 或 rubric。
- `review-log.csv` 中 R0 批次全部标为 `reviewed`。
- 用户校准口径写入 `pep-book/review/calibration.md`。

### R1：结构审阅

目标：判断每个单元是否站得住。

公众号文章检查：

```text
标题是否能表达阅读收益
开头 3 段是否抓住问题
是否能脱离书稿独立阅读
主线是否清楚
代码示例是否短而有效
结尾是否给出工程判断
```

书稿章节检查：

```text
章节位置是否清楚
概念是否定义完整
前后章节是否递进
是否适合回查
示例是否服务学习路径
是否避免公众号式重复铺垫
```

验收条件：

- 50 个单元完成结构评分。
- `structure_score_wechat` 和 `structure_score_book` 均不低于 3。
- 低于 3 的单元必须进入 `needs_revision`。

### R2：事实与代码审阅

目标：逐句核对正文、逐段核对代码、逐段/逐项核对信息，确认 PEP 事实、Python 版本、示例可运行性、解释链条和工程结论都正确。

本轮技术审阅采用硬标准：

```text
每一句话都要确认正确：事实句核来源，解释句核逻辑，过渡句核是否误导。
每一段代码都要确认语法、版本、运行语义和正文解释一致。
每一段信息性内容都要确认来源、日期、状态和适用边界；包括资料卡、列表、表格、参考资料、版本/状态说明、工程结论中的信息判断。
不能只抽查重点段落。
不能只判断“大体没问题”。
不能因为错误看起来“低级”或“容易发现”就降低严重级别。
不能放过任何低级错误；发现低级错误时，必须修正、复核同批相邻内容，并记录它是否属于系统性问题。
任何低级事实错误、代码错误、版本归属错误、PEP 状态错误、链接错误，都视为 blocker。
```

检查范围：

```text
PEP 编号、标题、状态、类型、目标 Python 版本
历史 PEP 与现行规范是否区分
Specification / Rationale 是否准确
代码示例是否能运行或有版本保护
命令路径是否适配当前项目
工程结论是否过度泛化
每个资料卡字段是否与官方来源一致
每个日期、版本号、支持周期、状态缩写是否仍然有效
每个链接是否指向预期官方资料
每个“现代写法 / 历史写法 / 当前规范”边界是否说清
```

逐项核验方法：

```text
1. 先把本单元的公众号文章和书籍章节作为两个独立成品审阅。
2. 对每个自然段逐句标出核验结果；事实句必须有来源或可执行验证，解释句必须能从来源和上下文推出，叙述性引导必须确认没有暗含错误或误导。
3. 对每个代码块或内联代码判断：语法是否正确、目标 Python 版本是否支持、运行结果是否符合正文说法。
4. 对每段信息性内容逐项核对官方来源；资料卡、表格、列表、参考资料、版本/状态说明、链接、命令、路径和工程判断都在范围内。
5. 对 typing、packaging、free-threading、release、governance 等活规范主题，必须核对当前官方文档或规范，而不只看历史 PEP。
6. 对无法确认的句子、代码或信息段/信息项，不得标为通过；必须记录为 needs_source 或 needs_revision。
7. 对明显低级错误不得只做本地修补，必须回扫同批次相邻内容，确认不是模板、生成或理解链条造成的系统性错误。
```

验收条件：

- 每个精读单元至少核对官方 PEP 页面。
- typing、async、packaging、governance 单元必须额外检查“历史文档/现行规范”提示。
- 所有示例通过 `py_compile`。
- 所有可运行示例至少运行一次或注明无需运行原因。
- 每一句话都完成核验；事实句没有未确认断言，解释句和过渡句没有误导性推断。
- 每个代码块都完成语法、版本、运行语义或不可运行原因核验。
- 每段信息性内容都完成来源核验；资料卡、表格、链接、日期、版本号、命令、路径和工程判断没有未确认项。
- 低级错误为 0；若曾发现低级错误，必须有修订记录、复核记录和同批回扫结论。
- 批次报告必须列出“逐句/逐代码/逐信息核验完成”或列出未完成项。
- 任何低级事实、代码、版本、状态、链接错误未关闭时，本批不得标为 `publish_candidate` 或 `book_ready`。

### R3：表达与风格审阅

目标：让两种成品各自像自己的媒介。

公众号文章检查：

```text
移动端段落长度
开头吸引力
是否有记忆点
是否避免书稿腔
标题是否可发布
```

书稿章节检查：

```text
编号结构
术语统一
引用格式
示例路径
章节结论
是否避免公众号腔
```

验收条件：

- 全量 anti-aistyle 扫描无命中，误报需记录。
- TODO/占位类扫描无命中。
- 同一 PEP 的公众号文章和书稿章节术语一致。

### R4：全书级审阅

目标：检查整本书是否像一本书，而不是 50 篇文章拼接。

检查范围：

```text
目录顺序
章节分组
术语统一
示例索引
参考资料格式
跨章节引用
重复内容
缺失章节
```

验收条件：

- 50 个章节全部达到 `book_ready`。
- 50 篇公众号文章全部达到 `publish_candidate`。
- `cross-feedback.csv` 无 `open` 高优先级问题。
- `review-log.csv` 无 `needs_revision` 状态。

## 4. 批次安排

总计 10 个批次，每批 5 个单元。

批次定义见：

```text
pep-book/review/review-batches.csv
```

每批执行顺序：

```text
1. 打开本批 5 篇公众号文章和 5 个书稿章节
2. 按 checklist 独立评分
3. 记录 cross-feedback
4. 修改本批高优先级问题
5. 运行验证命令
6. 更新 review-log.csv
```

## 5. 状态流转

```text
ready_for_review
  -> reviewing
  -> needs_revision
  -> revised
  -> publish_candidate / book_ready
```

状态含义：

| 状态 | 含义 |
| --- | --- |
| ready_for_review | 初稿完成，等待审阅 |
| reviewing | 正在审阅 |
| needs_revision | 有必须修改的问题 |
| revised | 已修改，等待复核 |
| publish_candidate | 公众号文章可进入发布准备 |
| book_ready | 书稿章节可进入全书编排 |

公众号和书稿可以拥有不同状态。

## 6. 严重级别

| 级别 | 定义 | 处理要求 |
| --- | --- | --- |
| blocker | 事实错误、代码错误、严重误导 | 本批结束前必须修 |
| high | 结构不成立、主线断裂、关键解释缺失 | 本轮结束前必须修 |
| medium | 表达不稳、示例可增强、术语不一致 | 可进入批次修订 |
| low | 句子、格式、局部优化 | 可集中处理 |

技术准确性补充规则：

```text
低级错误一律不降级处理。
每句话、每段代码、每段/每项信息未完成核验时，不得通过技术准确性审阅。
PEP 编号/标题/状态/类型错误是 blocker。
Python 版本归属错误是 blocker。
代码无法运行且正文声称可运行是 blocker。
代码能运行但正文解释错了是 blocker。
解释句或过渡句暗含错误结论是 blocker。
把历史 PEP 当成当前规范导致误导是 blocker。
日期敏感信息未按本批 review date 复核是 high；若影响结论则升为 blocker。
```

## 7. 可执行验证命令

每批审阅后运行：

```bash
.venv-3.11/bin/python -m py_compile $(find pep-book/examples -type f -name '*.py' | sort)
rg -n "TODO|单元标题|示例代码放在这里|官方链接：|待补|占位" pep-book/articles/wechat pep-book/book/chapters pep-book/examples
rg -n "不是.*而是|不只是.*更|问题不在.*而在|原因不在.*而在|真正|本质|关键在于|换句话说|也就是说|这就是.*意义|最终回到|归根结底|说到底|更重要的是|首先|其次|最后|最终|总结来说|综上" pep-book/articles/wechat pep-book/book/chapters
```

全书级审阅后运行：

```bash
printf 'wechat '; find pep-book/articles/wechat -maxdepth 1 -type f -name '*.md' | wc -l
printf 'chapters '; find pep-book/book/chapters -maxdepth 1 -type f -name '*.md' | wc -l
printf 'manifest '; tail -n +2 pep-book/data/anti-aistyle-manifest.csv | wc -l
printf 'manifest_unique '; tail -n +2 pep-book/data/anti-aistyle-manifest.csv | cut -d, -f1 | sort -u | wc -l
```

期望结果：

```text
wechat 50
chapters 50
manifest 100
manifest_unique 100
```

## 8. 审阅产物

必须维护：

```text
pep-book/review/review-log.csv
pep-book/review/cross-feedback.csv
pep-book/review/batches/batch-XX-review.md
```

可选维护：

```text
pep-book/review/term-notes.md
pep-book/review/source-check-notes.md
```

## 9. 完成定义

完整审阅结束时必须满足：

- `review-log.csv` 中 50 个单元的公众号状态为 `publish_candidate`。
- `review-log.csv` 中 50 个单元的书稿状态为 `book_ready`。
- `cross-feedback.csv` 无 `open` 的 blocker/high 问题。
- 全量示例编译通过。
- 全量 anti-aistyle 扫描无命中，或误报已记录。
- 全量占位符扫描无命中，或误报已记录。
- 50 个单元的批次报告都明确记录逐句、逐代码、逐信息核验完成；未核验项为 0。
- 全书低级事实、代码、版本、状态、链接错误为 0；曾发现的低级错误均有关闭证据和同批回扫记录。
- 目录、章节编号、参考资料和示例路径通过抽查。
