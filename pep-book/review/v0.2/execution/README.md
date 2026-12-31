# v0.2 执行交接 · 2026-12-30

本文留存第一轮记录。I19 后续处置、最终摘要与评分以[第二轮报告](../repair-plan/evidence/summary.md)为准。

书稿和三种成品在项目的 `pep-book/final/` 下；[对比与复评](../../../final/reports/revision-v0.2.md)。由同一个 Codex 会话分轮执行资料定位、改稿、实验和复评。没有独立外审、读者样本、人工计时或对外发布。现有工具无法证明每一句和每个示意片段都经逐项独立核验，按[评分规则](../../scoring-rubric.md)保留 I19，不能只凭任务分发版。

## 从第 15 章回查

1. [冻结表](plan/chapters.csv) C15 的任务没有更换。旧稿第 3 节第 42 行把读者注意力引向后继分支。另一个风险是缺 y 时契约改变。见 [改前结果](baseline.csv)、[问题表](../issues.csv) I01、I02。
2. [改动](changes.csv) D15 → [章稿](../../../final/book/chapters/15-pep-634-635-636-structural-pattern-matching.md) 的两个 choose 和四行输入表 → [依据](sources.csv) S15。配套 [015](../../../final/articles/wechat/015-pep-634-635-636-structural-pattern-matching.txt) 同步说明。
3. [实验表](experiments.csv) F15-3/4 → [逐块日志](logs/fences.txt) 搜 C15、M15。无守卫捕获在先，编译失败；守卫为假时 0 进入常量分支；少 y 时旧函数抛 KeyError，新函数返回 unknown。再搜 C30 对照入口拒收。这里的“旧函数”和“新函数”是同章两种实现，不是两份书各自的程序。
4. [同题复读](readthrough.csv) C15、M15、X04；[页表](pages.csv) 旧 p.87 起，新 p.83 起。S 编号是查证入口集合，网站可访问与单条主张成立分开判定。

## 关于这些记录

- [原计划快照](plan/README.md) 与两张原表保留改前口径。冻结的发布提交为 `be2772b4f01f12ede0445e0ba6907a819086b77e`，工程提交 `e80d069136a9b2aa47431dbaa2fef872c299b7d8`。后者仅变动 README。另保留工作树下载修订、原风格清单增量、未跟踪的新书介绍和修订计划。GitHub 附件重新下载比对通过，未写远端。
- [批次](batches.csv) 用唯一章号计数。原 100 行审阅和 76 条反馈仍在上两级目录，D 表按单元关联有编号的意见，旧分不继承。旧评估“分散”在同题表中记“需提示”。先看章内材料，再查题面允许的来源和工具。“独立完成”描述材料足以推导答案，不表示有一位读者做对了。部分迁移题被直接讲进新章，不能测未见过的迁移能力。
- [逐段索引](blocks.csv) 覆盖新旧标题、段落、围栏、表行和前言、目录、扉页源。按序列差分对齐，替换区可能一对多或移位，同行不是语义等价证明。用 `.venv-3.11/bin/python pep-book/review/v0.2/execution/index_blocks.py` 重建，需有旧提交。检索 CXX 和行号后回到实际文件核对。文章按单元联查，不混入章节字符数。
- [资料](sources.csv) 每章列主张和回查入口，优先看现行文档与提案小节；出版前重核版本、维护表、工具和提案状态。链接巡检去重 132 个公开地址（含片段），HTTP 和对应锚点结果见 [记录](logs/links.json)。URL 的可达性不是内容背书。虚构地址、程序常量和 GitHub 附件不计入这 132 个。
- [实验](experiments.csv) 中 R 是通用入口，F 是正文 Python 块，T 是故意拆开的类型用例，P 是临时项目的六项观测。脚本路径、临时目录已在日志中归一化。某些运行值如秒数、工作目录或 wheel 散列不保证逐次相等。日志末尾的失败示范由驱动核验，驱动退出码为 0。
- [分章复评](editorial-scores.csv) 用 A–E 五项的上限，不等于最终验收。I19 需要按块拆开复合主张，补齐每句的来源和推理、非独立片段的环境与预期、每个表项和文章联查结论；然后按顺序从 C01 起重新评 B 项、检查总分与严重度。没有把单人处理时间折算成审稿人时，也未按样章中位数虚报工时。

## 试修与版面

十章节选保留试排时的原页码，位于本地忽略目录 `pep-book/revised/v0.2/pilot-10.pdf`；同目录 `v0.1.0.pdf` 为上版备份。冻结原稿也可用 Git 提取。节选页为 01:7–12、08:46–49、09:50–54、10:55–59、15:80–85、24:122–127、33:164–167、39:190–195、45:214–216、50:229–231。不把节选的页码拿去核成品。

08–10 连读时，保留累计值与树遍历两个短例，再共用 channel：先看到暂停，换到包装器看谁承担清理，最后保留子对象引用，排除回收时清理造成的假象。第 9 章不再复印一段漏掉异常的伪展开。第 25 章保留成本分配，第 39 章保留引导难题。试排后，33 章把 batch 的结果先绑定到 stack，避免检查器从 draw 的参数类型逆推产生额外诊断。末轮把练习、答案和资料放到同一排版组，消除初次排版中散落的链接尾页。

## 复验

从仓库根目录按 README 先装通用依赖，再运行专项命令。若要复现正文检查，最后两个参数是可执行解释器路径，第二个用 3.14 自由线程构建。只对已审阅、可信的书稿使用；脚本实际执行其中的代码。

```bash
.venv-3.11/bin/python pep-book/review/v0.2/execution/audit.py /path/to/python3.12 /path/to/python3.14t
.venv-3.11/bin/python pep-book/tools/build_book.py --pdf
.venv-3.11/bin/python pep-book/tools/check_book_production.py
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-12-30
```

- 作者环境 3.11.13，额外解释器 3.12.16 与 3.14.11t。干净副本排除本地环境、中间稿和旧整书文件，在 CPython 3.11.18 新建 venv，从本地 wheel 集安装直接依赖。干净构建使用 pypdf 6.21.4、PyMuPDF 1.28.2、reportlab 5.1.0、Pillow 12.3.0。作者机器 PyMuPDF 1.28.0 把 Fit 目的地表示为一基字符串，1.28.2 返回零基整数；两种都经过同一成品检查。
- [通用入口与反向试验](logs/probes.txt)：离线默认运行不改源码与数据；另给 PEP 8 例传 --live，实测可访问，模拟请求超时能定位。隔离删除某章、某脚本、题头、答案或参考资料分别失败。改测试版次后另建 Markdown、HTML 和扉页，检查页眉与版次变化。正文中的 Bash 只做语法检查，实际执行的命令以单列实验为准。
- [类型实验](logs/clean-type.txt)：mypy 2.5.0，独立的正例、反例和换轴用例。每份输入有不同文件名，避免短时间改写等长文件触发旧缓存。另对 protocol_example、typing_protocol_example、paramspec_example 和 variadic_generics_example 四脚本运行 mypy，均通过。没有依赖另一份 3.12 下的 mypy 安装；检查目标版本和实际执行语法分开查验。
- [打包实验](logs/clean-pack.txt)：本地生成的 pylock 依赖临时路径，日志只供回查。额外缩减到 README 所列三个 wheel 并设 UV_NO_CACHE=1，仍能跑完。没有在真实系统上改动 EXTERNALLY-MANAGED 标记。第 44 章只证明本次环境复装可行，不承诺多平台锁的普适性。
