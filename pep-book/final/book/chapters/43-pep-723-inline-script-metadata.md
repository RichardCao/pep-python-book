# 第 43 章 PEP 723：单文件脚本也能带依赖声明

## 1. 本章位置

有些 Python 文件不会成长为包，也不会拥有完整项目目录。PEP 723 关心的就是这种脚本：它仍是单文件，但依赖和 Python 版本要求需要能被工具读懂。

PEP 723 的标题是 `Inline script metadata`。

它解决单文件脚本如何声明依赖和 Python 版本要求的问题。它仍属于打包与依赖管理专题，处理对象是一个 `.py` 文件。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 723 |
| Title | Inline script metadata |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Inline script metadata 页面。

## 3. script 块

在脚本顶层从行首写 `#`。块内有内容的行，`#` 后至少留一个空格；只写 `#` 表示一行空内容。

```python
# /// script
# requires-python = ">=3.11"
# dependencies = [
#   "requests<3",
#   "rich",
# ]
# ///
```

块内是 TOML。工具去掉注释前缀后解析。

## 4. 字段

允许字段：

```text
dependencies
requires-python
[tool]
```

`dependencies` 使用 PyPA Dependency specifiers。`requires-python` 使用版本 specifier。`[tool]` 语义接近 `pyproject.toml` 里的 `[tool]`。

## 5. 解析规则

块开头必须是：

```text
# /// script
```

结束行：

```text
# ///
```

同一类型出现多个独立的块时，工具必须报错；没有结束的块要忽略，未标准化的块不能读取。

## 6. 使用边界

适合：

```text
单文件脚本
可复现 bug 示例
内部自动化工具
gist 或邮件分享的脚本
```

不适合：

```text
多模块项目
需要发布的包
复杂构建流程
```

### 注释不会替你安装包

第 39 章实验最后生成另一份小脚本：

```python
# /// script
# dependencies = ["packaging==26.4"]
# ///
import packaging
print(packaging.__version__)
```

用普通解释器加 `-S` 隔离掉常规站点路径，这次实验在导入时报 `ModuleNotFoundError`。本轮直接用工作区的 CPython 3.11.13 运行却打印 26.2：能找到模块，不等于满足声明的 26.4。用 uv 0.14.0 的 `run --offline --no-index --find-links` 指向本地 wheel 目录，工具读声明、准备环境，随后脚本打印 26.4。

最后复制一份元数据块，用空行隔开，保留一份程序正文。uv 拒绝重复的 PEP 723 块，连导入语句都没跑到。排错时，先问失败的是读声明、准备依赖还是执行程序。

## 7. 示例

文件：

```text
pep-book/examples/inline_script_metadata_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/inline_script_metadata_example.py
```

示例解析内联 TOML 元数据。

## 8. 工程结论

PEP 723 让单文件脚本可以携带机器可读依赖信息。它不要求把脚本改造成项目，也不规定 runner 必须如何安装依赖。工具生态可以在这个格式上提供环境创建、依赖安装、IDE 配置和安全扫描。

## 练习：删掉本地 wheel 后一定失败吗？

工具曾成功跑过一次，离线重跑还能用旧环境或缓存。怎样做反证？

对照答案：在没有缓存和现成依赖的隔离目录里重试，并保持禁止联网。声明仍能解析，缺少来源会在准备环境时暴露；重复块则更早失败。

## 参考资料

- PEP 723: https://peps.python.org/pep-0723/
- PyPA Inline script metadata: https://packaging.python.org/en/latest/specifications/inline-script-metadata/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
