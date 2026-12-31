# Python 环境约定

本项目允许在当前目录安装需要的 Python 版本，并在必要时用 venv 进行版本切换。

## 约定

- 不修改系统默认 Python。
- 需要特定 Python 版本时，优先安装到当前目录下的 `.python-versions/`。
- 虚拟环境统一放在 `.venvs/` 或当前任务专用的 `.venv/`。
- 进入某个学习单元、示例或实验前，先确认所需 Python 版本。
- 如果已有可用解释器，例如 `python3.10`、`python3.11`、`python3.12`，优先直接用它创建 venv。

## 常用命令

查看当前 Python：

```bash
python3 --version
which python3
```

使用指定解释器创建 venv：

```bash
python3.11 -m venv .venvs/py311
source .venvs/py311/bin/activate
python --version
```

退出 venv：

```bash
deactivate
```

## 本地安装 Python 的建议目录

如果系统没有所需版本，可以把源码编译安装到当前目录：

```bash
mkdir -p .python-versions
```

示例安装前缀：

```bash
./configure --prefix="$PWD/.python-versions/3.12.0" --enable-optimizations
make -j"$(nproc)"
make install
```

然后创建 venv：

```bash
.python-versions/3.12.0/bin/python3.12 -m venv .venvs/py312
source .venvs/py312/bin/activate
```

## 当前项目内的 Python 3.11

以下是作者机器的历史配置，不随仓库分发。新环境请先按 README 建立虚拟环境。

```text
.local-python/python3.11/usr/bin/python3.11
```

来源：

```text
Rocky Linux 9 仓库 rpm，解包到当前项目目录
版本：Python 3.11.13
```

对应 venv：

```text
.venv-3.11
```

激活：

```bash
source .venv-3.11/bin/activate
python --version
python -m pip --version
```

不激活也可以直接运行：

```bash
.venv-3.11/bin/python --version
.venv-3.11/bin/python pep-book/examples/exception_group_example.py
```

说明：

- `.local-python/` 和 `.venv-3.11/` 是本地环境目录，已加入 `.gitignore`。
- 本地解释器使用 `patchelf` 写入 rpath，避免每次手动设置 `LD_LIBRARY_PATH`。
- `.venv-3.11` 已补 pip，可用于运行需要 Python 3.10/3.11 语法的示例。

## 针对 PEP 学习项目

涉及语法特性的示例需要匹配最低 Python 版本。例如：

- `match/case`：Python 3.10+
- `ExceptionGroup` 和 `except*`：Python 3.11+
- 类型参数语法 `class Box[T]`：Python 3.12+

后续运行示例或写文章时，应优先使用满足该 PEP 要求的 venv。

## 修订版实验

通用环境依赖见 `requirements.txt`，包含解析版本与标记需要的 `packaging`。静态实验锁定 mypy 2.5.0，打包实验另需 pip 26.1.2 和 uv 0.14.0。3.12 及自由线程解释器须单独准备，不能靠激活 3.11 环境改变解释器构建。
