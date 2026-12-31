# 第 36 章 PEP 405：Python 虚拟环境

## 1. 本章问题

Python 项目里最容易失控的，往往是解释器环境：哪个项目装了哪个包，哪个脚本到底用的是哪个 Python。

PEP 405 的标题是 `Python Virtual Environments`，目标版本是 Python 3.3。

从本章开始，书稿进入“打包、依赖与项目结构”部分。venv 是这部分最底层的一块：先有可隔离的解释器环境，后面的 wheel、版本约束、构建后端才有稳定落点。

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

在 CPython 3.11 的标准 `venv` 里，正常启动会加载 `site`，`sys.prefix` 指向虚拟环境，`sys.base_prefix` 指向基础解释器。加 `-S` 跳过 `site`，这两个值可能相同。CPython 3.14 改在路径初始化时设置前缀，同样的虚拟环境测试即使加 `-S` 也能看出区别。

判断是否在 venv 中：

```python
in_venv = sys.prefix != sys.base_prefix
```

因此，拿第 43 章的 `-S` 实验诊断环境时，先记下 Python 版本和启动参数，再比较前缀。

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

以下命令以 Bash 和 POSIX 路径为例，假设当前目录已有要运行的 `app.py`。激活脚本主要修改 shell 环境：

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

要并用两个版本，先准备好对应的基础解释器，再分别创建环境。激活已有环境不会就地升级其中的 Python。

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

### 装好了，导入却失败了

接下来的教学项目叫 `reading-card`，可导入的模块叫 `card`。先不激活环境，直接在仓库根目录核对目标：

```bash
.venv-3.11/bin/python -c "import sys; print(sys.executable, sys.prefix, sys.base_prefix)"
.venv-3.11/bin/python -m pip --version
.venv-3.11/bin/python -m pip show packaging
```

第一行指明进程和环境，第二行列出这个解释器找到的 pip，第三行看本书示例依赖的安装位置。若终端里的 `pip show` 有结果，编辑器运行第二、三行却找不到包，先比较两边的 `sys.executable`。还没必要卸载任何东西。第 39 章另建临时环境，把这两个名字不同的发行包和模块放进去。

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

## 练习：提示符显示已激活，仍有可能装错吗？

脚本写死了另一个解释器的绝对路径，激活后它会跟着变吗？

对照答案：不会。激活主要调整当前 shell 的搜索路径。用脚本实际调用的解释器查前缀和 `-m pip`，再决定是换入口还是换安装目标。

## 参考资料

- PEP 405: https://peps.python.org/pep-0405/
- Python venv docs: https://docs.python.org/3/library/venv.html
- PyPA Python Virtual Environments: https://packaging.python.org/en/latest/specifications/virtual-environments/
