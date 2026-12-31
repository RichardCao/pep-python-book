# 第 19 章 PEP 420：隐式命名空间包

## 1. 本章位置

两个项目都想提供 `acme.plugins` 下的模块，谁来放 `__init__.py`？PEP 420 允许它们各自提供一部分，称为一个 portion。导入时，这些分散的目录可以共同组成一个命名空间包。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 420 |
| Title | Implicit Namespace Packages |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.3 |

PEP 420 建立在 PEP 302 import hook 基础上，并影响后续 `importlib` 设计。

## 3. 术语

| 术语 | 含义 |
| --- | --- |
| regular package | 有 `__init__.py` 的传统 package |
| namespace package | 由导入系统隐式创建的 package |
| portion | namespace package 的一个组成目录或资源 |
| distribution | 可单独安装的一组模块 |

namespace package 的重点是 portion 可以分布在不同位置。

## 4. 旧方案

PEP 420 之前，常见方式是在包的 `__init__.py` 中调用 `pkgutil.extend_path()`：

```python
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
```

早期 setuptools 还提供过 `pkg_resources.declare_namespace()`。

这些方案都需要在 `__init__.py` 中执行代码。多个 distribution 共同提供同一个 namespace 时，`__init__.py` 文件会变成冲突点。

## 5. PEP 420 的方案

namespace package 不包含 `__init__.py`。

导入系统扫描 parent path 时：

```text
找到 foo/__init__.py -> regular package
找到 foo.py 或扩展模块 -> module
找到 foo/ 目录但无 __init__.py -> 记录 portion，继续扫描
扫描结束后若记录到 portion -> 创建 namespace package
```

这种设计把 namespace package 的构造交给 import machinery。

## 6. __path__

namespace package 有 `__path__`。

它由导入系统维护。先按第 8 节搭好两个项目，在没有任何 `__init__.py` 的情况下试：

```python
import acme.plugins

print(acme.plugins.__path__)
```

多个 portion 会共同出现在这个路径里。

## 7. 动态路径计算

PEP 420 要求 namespace package 的 `__path__` 能响应 parent path 的变化。

再建一个同样没有初始化文件的 `project3/acme/plugins/gamma.py`。在三个项目的共同父目录启动解释器，按上例导入前两个插件所在的包，先执行 `import sys`：

```python
sys.path.append("project3")
import acme.plugins.gamma
```

当新的 parent path 出现时，导入系统需要能发现新的 portion。

实现可以缓存，但必须检测 parent path 是否变化。

## 8. 和 regular package 的差异

| 项目 | regular package | namespace package |
| --- | --- | --- |
| `__init__.py` | 有 | 没有 |
| portion | 单一目录层级 | 可来自多个位置 |
| `__file__` | 通常指向初始化文件 | 没有对应的单个源文件；属性可能不存在，也可能为 `None` |
| 初始化代码 | 可写在 `__init__.py` | 不存在 |
| `__path__` | 包目录 | 导入系统维护的路径集合 |

namespace package 一旦创建，在 Python 层仍是 package，可以继续导入子模块。

### 一份空文件让插件消失了

搭两个目录。`project1/acme/plugins/alpha.py` 和 `project2/acme/plugins/beta.py` 各放一个插件，起初没有任何 `__init__.py`。把两个项目根加入搜索路径，分别按正序、逆序启动新进程。

| project1/acme 的变化 | 先查谁 | plugins 路径数 | 找到的名字 |
| --- | --- | --- | --- |
| 无 | 任一 | 2 | alpha、beta |
| 新增空的 __init__.py | project1 | 1 | alpha |
| 保留这个文件 | project2 | 1 | alpha |

最后一行最值得查。查找器先把 project2 的目录记作候选，继续走，直到 project1 出现一个常规包。于是它选择常规包，先记下的目录没有参与合并。只在同一个进程里交换路径，可能看到第 17 章留下的旧缓存。

## 9. 打包含义

PEP 420 对打包影响很大。

多个 distribution 可以共同提供：

```text
acme.auth
acme.payment
acme.analytics
```

它们共享 `acme` 这个 namespace，但不需要争抢 `acme/__init__.py`。

这特别适合插件生态和组织级命名空间。

## 10. 示例

文件：

```text
pep-book/examples/namespace_package_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/namespace_package_example.py
```

脚本会打印 `acme` 是否有 `__file__` 及其值。在 CPython 3.11 中，命名空间包可以打印 `True None`。要找组成目录，看 `__path__`；再用 `find_spec` 判断两个模块是否都可见。

## 11. 工程结论

namespace package 适合多个独立发布单元共享命名空间。

不适合：

```text
普通业务包
需要包初始化代码的 package
靠省略 __init__.py 让结构看起来更短
```

使用 namespace package 时，应明确它服务于“分布式所有权”。

## 练习：文件放到另一边

删掉 project1 的标记，只在 `project2/acme` 下加 `__init__.py`。新进程先查 project1，会找到谁？

对照答案：只找到 beta。先遇到的候选目录不能阻止后面的常规包胜出。这里假设包初始化代码没有自行扩展搜索路径。

## 参考资料

- PEP 420: https://peps.python.org/pep-0420/
- Python import system: https://docs.python.org/3/reference/import.html
