# 第 43 节 PEP 723：单文件脚本也能带依赖声明

## 1. 本节位置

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

格式：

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

同一类型出现多个块时，工具应报错。未知类型的块不应被读取。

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

## 9. 读完应能判断

读完这一节，我们应该能判断：

```text
一个 `.py` 文件什么时候适合内联脚本元数据
`# /// script` 块为什么选择 TOML 而不是从 import 推断依赖
`dependencies`、`requires-python` 和 `[tool]` 分别服务什么工具需求
runner 自动安装依赖时，安全风险来自哪里
什么时候脚本应该升级为 `pyproject.toml` 项目
```

## 10. 参考资料

- PEP 723: https://peps.python.org/pep-0723/
- PyPA Inline script metadata: https://packaging.python.org/en/latest/specifications/inline-script-metadata/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
