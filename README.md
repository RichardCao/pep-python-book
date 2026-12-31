# 读懂 Python：从 PEP 看语言设计

这是一个围绕 Python PEP 的中文学习、写作和成书项目。

项目主页：https://github.com/RichardCao/pep-python-book

项目产物包括：

- 50 篇公众号纯文本文章
- 50 个书稿章节
- 一本整合后的电子书 Markdown / HTML / PDF
- 配套代码示例、审阅标准和构建脚本

这本书不把 PEP 当索引或查询手册读。它关心的是：一个 Python 特性为什么会出现，旧方案卡在哪里，哪些方案被拒绝，语言设计最终承担了哪些工程代价。

## 成品入口

[下载 v0.2.0 PDF](https://github.com/RichardCao/pep-python-book/releases/download/v0.2.0/pep-python.pdf) · [HTML](pep-book/final/book/full-book.html) · [Markdown](pep-book/final/book/full-book.md) · [发行说明](https://github.com/RichardCao/pep-python-book/releases/tag/v0.2.0)

v0.2.0（2026-12-31）共 7 部 50 章、253 页，配套 50 篇文章。新版补充了反例、练习和对照实验，重点修订了导入、异步、类型系统与打包章节。详见[第二轮修订与复验记录](pep-book/review/v0.2/repair-plan/evidence/summary.md)。

历史版本：[v0.1.0 PDF](https://github.com/RichardCao/pep-python-book/releases/download/v0.1.0/pep-python.pdf)。

```text
pep-book/final/articles/wechat/       公众号文章
pep-book/final/book/chapters/         书稿章节
pep-book/final/book/full-book.md      整书 Markdown
pep-book/final/book/full-book.html    整书 HTML
pep-book/final/book/full-book.pdf     整书 PDF
```

封面和排版元信息：

```text
pep-book/book-meta/
```

## 本地构建

推荐 Python 3.11。

```bash
python3.11 -m venv .venv-3.11
.venv-3.11/bin/python -m pip install -r requirements.txt
```

生成整书：

```bash
.venv-3.11/bin/python pep-book/tools/build_book.py --pdf
```

校验：

```bash
.venv-3.11/bin/python pep-book/tools/check_book_production.py
.venv-3.11/bin/python pep-book/tools/validate_outputs.py --scope final --strict-final --run-examples --review-date 2026-12-30
```

PDF 构建需要能在命令行运行的 `google-chrome` 和中文字体（如 Noto Sans CJK SC）。仅构建 Markdown 与 HTML 可去掉 `--pdf`。只用可信仓库源码构建和执行示例。通用校验不依赖远端 PEP API。

## 专项实验

以下为独立的可选步骤，使用 Linux、CPython 3.11，先进入上面的环境。下载轮子时需联网，运行打包实验时仅使用本地文件。请使用全新的 wheelhouse 目录。

```bash
source .venv-3.11/bin/activate
python -m pip install pip==26.1.2 mypy==2.5.0 uv==0.14.0
python pep-book/tools/type_lab.py
python -m pip download --only-binary=:all: -d wheelhouse setuptools==84.2.1 packaging==26.4 wheel==0.48.0
python pep-book/tools/packaging_lab.py wheelhouse
```

类型实验预期出现诊断；打包实验预期两次构建失败，随后验证可编辑安装、锁定和复装，脚本整体应返回 0。pip lock 与 uv 的 pylock 支持仍有实验性限制。临时目录和锁中的本地文件地址只在一次运行中有效。

第 35 章请另用 Python 3.12 运行 `pep-book/examples/type_parameter_syntax_example.py`，第 25 章另用 3.14 自由线程版对照默认状态和 `-X gil=1`。第 4 章联网统计须显式传 `--live`。更多环境说明见 [PYTHON_ENV.md](PYTHON_ENV.md)。

勘误请在项目 Issues 附章号、版次、最小输入、解释器版本和实际结果，勿附敏感信息。

## 目录结构

```text
pep-book/book-meta/          书名、前言、目录、封面 brief、排版规范
pep-book/data/               PEP 索引、文章清单、处理记录
pep-book/examples/           章节配套示例代码
pep-book/final/              最终发布内容
pep-book/review/             审阅计划、评分标准和清单
pep-book/tools/              生成、校验和构建脚本
```

本仓库不包含本地虚拟环境、下载的 Python RPM、本地外部工具仓库和中间修订稿。

## 审阅与风格

审阅计划见：

```text
pep-book/review/review-plan.md
pep-book/review/scoring-rubric.md
pep-book/review/checklist-book.md
pep-book/review/checklist-wechat.md
```

本轮执行记录见 [v0.2 工作表](pep-book/review/v0.2/README.md)。以下为旧版审计：

```text
pep-book/final/reports/full-review-audit-2026-07-13.md
pep-book/final/reports/book-production-audit-2026-07-13.md
```

写作过程中使用了 anti-aistyle-zh 做中文风格处理。仓库只记录处理口径和 manifest，不内置外部工具仓库。

## 授权

本项目使用 MIT License。你可以自由使用、复制、修改、分发、再授权和商业使用本项目内容与代码；保留版权声明和许可声明即可。
