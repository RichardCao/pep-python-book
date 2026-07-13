# 第 36 节 PEP 405：Python 虚拟环境

## 1. 本节问题

Python 项目里最容易失控的，往往是解释器环境：哪个项目装了哪个包，哪个脚本到底用的是哪个 Python。

PEP 405 的标题是 `Python Virtual Environments`，目标版本是 Python 3.3。

从本节开始，书稿进入“打包、依赖与项目结构”部分。venv 是这部分最底层的一块：先有可隔离的解释器环境，后面的 wheel、版本约束、构建后端才有稳定落点。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 405 |
| Title | Python Virtual Environments |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

用户入口：

```bash
python -m venv .venv
```

## 3. pyvenv.cfg

PEP 405 定义了虚拟环境识别方式。解释器启动时，会在可执行文件旁边或上一级目录查找 `pyvenv.cfg`。

典型内容：

```text
home = /path/to/base/python
include-system-site-packages = false
version = 3.11.13
```

`home` 指向基础 Python 安装。解释器据此区分虚拟环境和基础环境。

## 4. prefix 与 base_prefix

虚拟环境中：

```python
import sys

print(sys.prefix)
print(sys.base_prefix)
```

`sys.prefix` 指向 venv，`sys.base_prefix` 指向基础解释器。

判断是否在 venv 中：

```python
in_venv = sys.prefix != sys.base_prefix
```

这个判断常用于调试、工具输出和环境诊断。

## 5. 路径拆分

PEP 405 的布局规则可以概括为：

```text
stdlib：基础 Python
headers：基础 Python
site-packages：虚拟环境
```

这样做能避免复制完整标准库，又能保持项目依赖隔离。

一个很小的虚拟环境可以只包含：

```text
Python 可执行文件或符号链接
pyvenv.cfg
site-packages
激活脚本
```

## 6. activation 的角色

激活脚本主要修改 shell 环境：

```bash
source .venv/bin/activate
```

它会把 `.venv/bin` 放到 `PATH` 前面。脚本运行时，也可以直接调用解释器：

```bash
.venv/bin/python -m pip install packaging
.venv/bin/python app.py
```

自动化场景建议使用显式路径，少依赖 shell 当前状态。

## 7. system site packages

默认情况下，venv 不读取系统 `site-packages`。

如果配置：

```text
include-system-site-packages = true
```

系统包路径会被加入搜索路径，但虚拟环境自己的包优先。

工程项目通常保持默认隔离。打开该选项前，应确认系统包是受控输入。

## 8. 多版本环境

本项目允许在当前目录安装需要的 Python 版本，并通过 venv 切换版本。

示例：

```bash
python3.11 -m venv .venv-3.11
python3.12 -m venv .venv-3.12
```

调用时指定解释器：

```bash
.venv-3.11/bin/python -V
.venv-3.12/bin/python -V
```

这比只依赖 `python` 命令更容易复现。

## 9. 示例

文件：

```text
pep-book/examples/venv_layout_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/venv_layout_example.py
```

示例只读取当前环境信息。

## 10. 工程结论

PEP 405 让虚拟环境成为标准库的一部分。它通过 `pyvenv.cfg` 和 `sys.prefix` 规则定义解释器身份，通过独立 `site-packages` 隔离项目依赖。理解这套布局后，可以用脚本可靠地创建、检测和切换环境。

PEP 405 是标准库 venv 的设计来源；当前互操作细节应同时看 Python `venv` 文档和 PyPA 的 Python Virtual Environments 规范。

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
当前解释器是否运行在虚拟环境里
pyvenv.cfg、sys.prefix、sys.base_prefix 分别说明什么
激活脚本和直接调用 .venv/bin/python 的差别
什么时候应该保持系统 site-packages 隔离
多 Python 版本项目为什么要显式指定解释器路径
```

## 12. 参考资料

- PEP 405: https://peps.python.org/pep-0405/
- Python venv docs: https://docs.python.org/3/library/venv.html
- PyPA Python Virtual Environments: https://packaging.python.org/en/latest/specifications/virtual-environments/
