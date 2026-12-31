# 第 40 章 PEP 621：项目元数据进入 pyproject.toml

## 1. 本章问题

构建系统可以很多，但项目名、版本、Python 要求、依赖和入口点不应该只属于某个后端的私有配置。PEP 621 要解决的是项目元数据的共同位置。

PEP 621 的标题是 `Storing project metadata in pyproject.toml`。

它把项目元数据标准化到 `[project]` 表中，衔接 PEP 517/518 提供的 `pyproject.toml` 基础。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 621 |
| Title | Storing project metadata in pyproject.toml |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

## 3. project 表

下面用不同片段介绍字段。不要把多个 `[project]` 表直接拼接。这里假设项目根目录已有 `README.md`：

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
description = "A tiny demo package"
readme = "README.md"
requires-python = ">=3.11"
dependencies = ["requests>=2.31,<3"]
```

这些字段映射到 Python package core metadata。

## 4. 常用字段

从 Poetry、setuptools 私有配置或 Flit 配置迁移时，可以先问：哪些信息是项目公共元数据，哪些只是某个 backend 或工具自己的配置。前者应尽量进入 `[project]`，后者仍留在 `[tool.*]` 或 backend 专属位置。

```toml
[project]
name = "demo-pkg"
version = "0.1.0"
license = "MIT"
authors = [
  { name = "Ada", email = "ada@example.com" },
]
keywords = ["packaging", "demo"]
classifiers = [
  "Programming Language :: Python :: 3",
]
```

当前规范中，`license` 使用 SPDX license expression 字符串，必要时配合 `license-files`。PEP 621 早期的 `{ text = ... }` / `{ file = ... }` 表格写法已经不适合作为新项目示例。

`urls`：

```toml
[project.urls]
Homepage = "https://example.com"
Repository = "https://github.com/example/demo-pkg"
```

## 5. dependencies

以下是 `[project]` 节选，需与项目名和版本等字段合并。依赖项使用 PyPA Dependency specifiers 语法：

```toml
[project]
dependencies = [
  "requests>=2.31,<3",
  "typing-extensions; python_version < '3.12'",
]
```

可选依赖组：

```toml
[project.optional-dependencies]
dev = ["pytest>=8", "ruff>=0.5"]
docs = ["mkdocs>=1.6"]
```

## 6. entry points

命令行脚本：

```toml
[project.scripts]
demo = "demo_pkg.cli:main"
```

GUI 脚本和一般 entry point 也有对应表。

具体说，GUI 脚本使用 `[project.gui-scripts]`，一般 entry point 使用 `[project.entry-points]`。不要把 `console_scripts` 再嵌到 `[project.entry-points]` 下面；命令行脚本已经有 `[project.scripts]`。

## 7. dynamic

动态字段必须显式列出：

```toml
[project]
name = "demo-pkg"
dynamic = ["version"]
```

PEP 621 规定 `name` 不能动态生成。静态字段已经写出时，backend 必须尊重它，不能同时把它列入 `dynamic`。

### 对着 wheel 找回声明

沿用 `reading-card`。打开第 39 章实验的输出，先看构建成功那一段。版本写到哪儿去了？命令 `read-card` 又在哪里？

| 输入位置 | 实际产物 | 这一步还没发生的事 |
| --- | --- | --- |
| project.version | METADATA 中的 Version: 1.0 | 没有安装任何命令 |
| project.dependencies | Requires-Dist: packaging==26.4 | 还没为用户安装依赖 |
| project.scripts | entry_points.txt 中的 read-card = card:main | 启动脚本由安装器生成 |
| dependency-groups.test | 不进这些发布字段 | 消费者不会自动加入测试组 |

再往后找第二处故意失败。保留 `version = "1.0"`，同时声明 `dynamic = ["version"]`，setuptools 在读取配置时拒绝为同一字段接受两种来源。与第 39 章第一次失败不同，这一次后端已经能导入，重装构建依赖不会解决矛盾。

## 8. 示例

文件：

```text
pep-book/examples/project_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/project_metadata_example.py
```

示例用 `tomllib` 读取 `[project]`。

## 9. 工程结论

PEP 621 给项目元数据一个标准位置。新项目应该优先把名称、版本、Python 要求、依赖、入口点和链接写入 `[project]`。动态字段要用 `dynamic` 明示，避免构建工具替用户猜。

PEP 621 是历史设计文档。`[project]` 元数据的当前规范，以 PyPA 的 pyproject.toml specification 为准。
当前规范已吸收 PEP 639 等后续变化。本章讲的是 PEP 621 建立的 `[project]` 基础边界，具体字段细节要回到 PyPA 当前规范确认。

## 练习：只删 version 行就够了吗？

保留动态声明，能否保证后端仍生成 1.0？

对照答案：不能。声明只是授权后端提供值，还要安排具体来源。若版本本来就固定，删掉动态列表里的 version 最直接，再构建核对 Version。

## 参考资料

- PEP 621: https://peps.python.org/pep-0621/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
- PyPA license expression spec: https://packaging.python.org/en/latest/specifications/license-expression/
