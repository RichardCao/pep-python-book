# 第 39 章 PEP 517/518：Build Backend 与 pyproject.toml

## 1. 本章问题

前面几章已经讨论了 wheel、版本约束和依赖声明。到了构建阶段，问题换了一层：安装工具拿到一个源码目录后，怎样知道该先准备哪些构建依赖，又该调用哪个构建系统？

本章的主问题是：Python 打包生态怎样从可执行的 `setup.py` 入口，走向 frontend/backend 分工明确的构建协议？

## 2. 旧入口为什么会绕成圈

想象一个源码包还没有 wheel，pip 必须先构建它。

可构建它本身又可能需要 setuptools、wheel、Cython，甚至某个项目自己的构建后端。问题就卡在这里：pip 要怎么知道这些构建依赖？

老路通常绕到 `setup.py`。工具执行它，试图从里面拿到构建信息。

这条路有一个鸡生蛋问题。执行 `setup.py` 可能就需要先安装构建依赖；但我们正是为了知道构建依赖才去执行它。

## 3. PEP 518：先把构建依赖放到静态位置

PEP 518 先把这个问题拆出来：项目需要一个静态位置，提前声明最小构建需求。

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
```

这段 TOML 的价值不在字段多漂亮，而在它可以先读。

这里的 `wheel` 只是示例依赖，不是所有现代 setuptools 项目都必须显式写它。重点是：构建依赖被放到了工具能提前读取的位置。

frontend 不必先执行项目代码，就能知道要创建什么构建环境，先安装哪些构建依赖。

这里的 frontend 是用户直接调用的工具，比如 pip 或 build。它负责准备环境、装依赖、调用构建接口。

## 4. PEP 517：把构建后端标准化

只知道依赖还不够。Python 生态里不只有 setuptools。flit、hatchling、poetry-core 都可能成为构建实现。

PEP 517 接着把“谁来构建”写进同一个表。

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

build backend 是生成 wheel 或 sdist 的实现。frontend 不需要理解每个 backend 的内部配置，只要按标准 hook 调用它。

下面是钩子签名，不是实现。除了构建入口，还有查询额外需求和预先准备元数据的可选钩子：

```python
def get_requires_for_build_wheel(config_settings=None):
    ...

def get_requires_for_build_sdist(config_settings=None):
    ...

def build_wheel(wheel_directory, config_settings=None, metadata_directory=None):
    ...

def build_sdist(sdist_directory, config_settings=None):
    ...

def prepare_metadata_for_build_wheel(metadata_directory, config_settings=None):
    ...
```

`get_requires_for_build_wheel` 和 `get_requires_for_build_sdist` 允许 backend 声明构建 wheel 或 sdist 还需要的额外依赖。`[build-system].requires` 是 bootstrap 构建依赖；hook 返回的是更具体构建步骤可能需要的补充依赖。

`build_wheel` 生成 wheel，`build_sdist` 生成源码分发，`prepare_metadata_for_build_wheel` 允许 frontend 在完整构建前先拿元数据。

这组 hook 不是为了让函数名更统一。它改变的是责任边界。

## 5. frontend/backend 的边界

以 pip 默认的隔离构建为例，前端负责：

```text
创建隔离构建环境
安装构建依赖
调用标准 hook
接收 wheel 或 sdist
```

backend 负责：

```text
读取项目配置
处理构建细节
生成构建产物
提供元数据
```

这个拆分让 pip 这类工具不必内置每个构建系统的细节，也让新的 backend 不必伪装成旧的 `setup.py` 接口。

## 6. build isolation 解决的鸡生蛋问题

`[build-system]` 的实际收益不只是“配置集中”。frontend 可以先读静态 TOML，创建隔离构建环境，再安装 `requires` 中声明的构建依赖，最后调用 backend hook。

这避开了旧路里的循环：

```text
想执行 setup.py 获取构建信息
执行 setup.py 又需要先安装构建依赖
构建依赖却藏在 setup.py 运行逻辑里
```

隔离构建环境还减少了另一个问题：用户当前环境里偶然安装的包，不应悄悄影响源码包能否构建。构建是否成功，应该尽量由项目声明的构建需求决定。

### 实验：装过的包怎么又找不到了？

教学项目 `reading-card` 只有一个模块。为了看清导入时机，我在 setuptools 前放了一层薄薄的后端 `bridge.py`，先导入 `packaging`，再把钩子交给 `setuptools.build_meta`。普通项目若无此需求，不必多包这一层。

下面只是配置节选。包括命令入口和依赖组的完整初始配置见 `pep-book/tools/packaging_lab.py` 的 `PROJECT`，脚本会在临时目录里自动生成项目。

```toml
[build-system]
requires = ["setuptools==84.2.1"]
build-backend = "bridge"
backend-path = ["."]

[project]
name = "reading-card"
version = "1.0"
dependencies = ["packaging==26.4"]
```

按前言准备专项环境和本地 wheel 目录。在仓库根目录激活环境后，用 `python pep-book/tools/packaging_lab.py wheelhouse > lab.log 2>&1` 保存输出。等脚本成功退出，再从日志第一条调用 `pip wheel` 的命令开始读。`Getting requirements to build wheel` 阶段已有 `No module named 'packaging'`，最后才是 `Cannot import 'bridge'`。只看末行，很容易去改原本正确的模块名。

```text
pip 读 build-system.requires → 隔离环境装入 setuptools
   → 导入 bridge → 缺 packaging，尚未取得动态构建需求
   → 补齐 requires 后重试 → 取需求 → 生成元数据 → 生成 wheel
安装端读 wheel 的 Requires-Dist → 为应用准备运行依赖
```

脚本随后把 `"packaging==26.4"` 也列进上方的 `requires`。第二次构建得到 `reading_card-1.0-py3-none-any.whl`。查日志里的归档内容，`METADATA` 仍列出应用声明的 `packaging`，不列 `setuptools`。同一个名字出现两次是因为安装时间不同；实验特意保留运行依赖以便对照，若只有后端用它，就不必让用户也安装。

## 7. 为什么不直接继续用 setup.py

`setup.py` 曾经合理。它给 Python 项目一个可编程入口，能处理复杂构建。

问题是可执行入口也把依赖发现、环境准备和构建行为缠在了一起。

今天更准确的说法是：`setup.py` 作为 setuptools 配置文件并没有被简单废弃；不推荐的是直接运行 `python setup.py install/develop/sdist/bdist_wheel` 这类命令，把构建和安装绕回旧入口。

PEP 517/518 没有否定复杂构建，而是把复杂性放回 backend，把 frontend 和 backend 之间的协议固定下来。

没有 `pyproject.toml` 或没有指定 `build-backend` 时，前端可能选用默认的兼容后端。不要据此断定前端一定会直接运行 `setup.py` 命令；回退策略要对照具体工具和版本。

## 8. 今天怎么判断

现代项目至少应该能写出这样的构建声明：

```toml
[build-system]
requires = ["setuptools>=68"]
build-backend = "setuptools.build_meta"
```

或者：

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

选 backend 时，我们不只看命令短不短。更该看它是否支持项目需要的元数据、包发现、扩展模块、editable install、动态版本和发布流程。

读 PEP 517/518 时，需要把它们当成设计记录。今天查 `[build-system]`、`build-backend`、hook 行为和 `pyproject.toml` 的当前互操作细节，应回到 PyPA 的当前规范和工具文档。

## 9. 示例

文件：

```text
pep-book/examples/build_backend_pyproject_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/build_backend_pyproject_example.py
```

运行后重点观察：frontend 在执行项目代码前，就能从 TOML 里读到哪些构建信息。

## 10. 资料卡

| 字段 | PEP 517 | PEP 518 |
| --- | --- | --- |
| Title | A build-system independent format for source trees | Specifying Minimum Build System Requirements for Python Projects |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

这两份 PEP 是现代 Python 构建协议的设计记录。当前 `pyproject.toml` 表结构、build-system interface 和具体 frontend 行为，应结合 PyPA specification 与工具文档阅读。

## 练习：能靠动态钩子自救吗？

若只在 `get_requires_for_build_wheel` 的返回列表里补上缺包，原实验能通过吗？

对照答案：不能。调用钩子前先得导入定义它的后端。要么补静态构建依赖，要么把那次导入推迟到前端装好动态需求以后。关闭隔离能改变现象，却没有修好项目声明。

## 参考资料

- PEP 517: https://peps.python.org/pep-0517/
- PEP 518: https://peps.python.org/pep-0518/
- PyPA pyproject.toml specification: https://packaging.python.org/en/latest/specifications/pyproject-toml/
- PyPA build-system table: https://packaging.python.org/en/latest/specifications/pyproject-toml/#declaring-build-system-dependencies-the-build-system-table
- pip 构建流程： https://pip.pypa.io/en/stable/reference/build-system/
