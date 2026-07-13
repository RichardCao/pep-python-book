# 第 19 节 PEP 420：隐式命名空间包

## 1. 本节位置

PEP 420 的标题是 `Implicit Namespace Packages`，目标版本是 Python 3.3。

它属于导入系统章节。它处理 package 的所有权问题：一个逻辑 package 可以由多个目录、多个 distribution、多个系统包共同提供。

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

PEP 420 之前，常见方式是 `pkgutil.extend_path()`：

```python
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)
```

setuptools 也提供 `pkg_resources.declare_namespace()`。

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

它由导入系统维护，不需要手写列表。

```python
import acme.plugins

print(acme.plugins.__path__)
```

多个 portion 会共同出现在这个路径里。

## 7. 动态路径计算

PEP 420 要求 namespace package 的 `__path__` 能响应 parent path 的变化。

示例：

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
| `__file__` | 通常有 | 通常没有 |
| 初始化代码 | 可写在 `__init__.py` | 不存在 |
| `__path__` | 包目录 | 导入系统维护的路径集合 |

namespace package 一旦创建，在 Python 层仍是 package，可以继续导入子模块。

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

示例用临时目录创建两个 portion，并导入同一个 namespace 下的两个模块。

## 11. 工程结论

namespace package 适合多个独立发布单元共享命名空间。

不适合：

```text
普通业务包
需要包初始化代码的 package
靠省略 __init__.py 让结构看起来更短
```

使用 namespace package 时，应明确它服务于“分布式所有权”。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
一个包目录缺少 __init__.py 是错误还是 namespace package 设计
portion、distribution 和 namespace package 分别指什么
namespace package 的 __path__ 为什么可能来自多个位置
动态修改 parent path 后导入系统应如何发现新 portion
何时需要分布式所有权，何时普通 regular package 更清楚
```

## 13. 参考资料

- PEP 420: https://peps.python.org/pep-0420/
- Python import system: https://docs.python.org/3/reference/import.html
