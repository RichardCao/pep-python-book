# Batch XX Review

## 1. 批次信息

```text
batch_id:
unit_ids:
theme:
reviewer:
review_date:
```

## 2. 本批目标

- [ ] 完成 5 篇公众号文章结构审阅
- [ ] 完成 5 个书稿章节结构审阅
- [ ] 完成每句话、每段代码、每段/每项信息的技术准确性核验
- [ ] 记录 cross-feedback
- [ ] 修复 blocker/high 问题
- [ ] 运行验证命令

## 3. 单元审阅记录

### Unit XXX

公众号文章：

```text
文件：
标题与选题：
开头：
主线：
示例：
表达：
总分：
状态：
```

书稿章节：

```text
文件：
章节定位：
事实准确性：
逐句/逐代码/逐信息核验：
学习路径：
示例：
出版一致性：
总分：
状态：
```

交叉反馈：

```text
是否影响另一侧：
问题编号：
处理建议：
```

## 4. 本批问题汇总

| issue_id | unit_id | severity | target | description | status |
| --- | --- | --- | --- | --- | --- |

## 5. 验证记录

运行命令：

```bash
.venv-3.11/bin/python -m py_compile $(find pep-book/examples -type f -name '*.py' | sort)
rg -n "TODO|单元标题|示例代码放在这里|官方链接：|待补|占位" pep-book/articles/wechat pep-book/book/chapters pep-book/examples
rg -n "不是.*而是|不只是.*更|问题不在.*而在|原因不在.*而在|真正|本质|关键在于|换句话说|也就是说|这就是.*意义|最终回到|归根结底|说到底|更重要的是|首先|其次|最后|最终|总结来说|综上" pep-book/articles/wechat pep-book/book/chapters
```

结果：

```text
逐句核验：
逐代码核验：
逐段/逐项信息核验：
py_compile:
placeholder scan:
anti-aistyle scan:
```

## 6. 批次结论

```text
本批是否通过：
需要进入下一轮的问题：
对 checklist/rubric 的修订建议：
```
