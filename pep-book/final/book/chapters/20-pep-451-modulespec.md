# 第 20 节 PEP 451：ModuleSpec

## 1. 本节位置

PEP 451 的标题是 `A ModuleSpec Type for the Import System`，目标版本是 Python 3.4。

它继续整理 PEP 302 之后的导入系统，把模块导入信息集中到 `ModuleSpec` 对象中。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 451 |
| Title | A ModuleSpec Type for the Import System |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.4 |

现代 `importlib` 代码基本围绕 spec、finder、loader 协作。

## 3. PEP 302 后的问题

PEP 302 把导入系统拆成 finder 和 loader。

但模块相关信息分散在多处：

```text
loader 持有部分加载信息
模块对象上有 __loader__、__file__、__path__
finder 和 loader 之间靠约定传递状态
```

PEP 451 引入 `ModuleSpec`，让 finder 返回一个完整导入描述。

## 4. ModuleSpec 包含什么

常见字段：

| 字段 | 含义 |
| --- | --- |
| `name` | 模块全名 |
| `loader` | 加载器 |
| `origin` | 模块来源 |
| `submodule_search_locations` | package 的子模块搜索位置 |
| `has_location` | 是否有可定位资源 |
| `cached` | 字节码缓存位置 |

查看：

```python
import importlib.util

spec = importlib.util.find_spec("json")
print(spec.name, spec.origin)
```

## 5. origin

PEP 451 将 origin 作为显式概念。

origin 描述模块来自哪里：

```text
built-in
frozen
文件路径
自定义 loader 解释的资源
```

它不必等同于文件系统路径。

## 6. location 语义

PEP 451 讨论的 location 是更具体的可定位资源；在 `ModuleSpec` 上，常见的判断入口是 `has_location` 以及相关的 `origin`、`cached` 等字段。

源码模块通常有文件路径，所以有 location。内置模块没有普通文件路径，但仍有 origin。

这个区分让 import 系统不再把 `__file__` 当万能来源字段。

## 7. __spec__

导入后的模块会有：

```python
module.__spec__
```

这让运行时可以追踪导入计划。

调试时可以检查：

```python
module.__spec__.origin
module.__spec__.loader
module.__spec__.submodule_search_locations
```

## 8. create_module 和 exec_module

PEP 451 配合现代 loader 协议：

```python
create_module(spec)
exec_module(module)
```

创建模块对象和执行模块代码被拆开。

这比旧 `load_module()` 更容易维护，因为 import machinery 可以统一设置模块属性和缓存行为。

## 9. package 和 namespace package

package 的 spec 会设置：

```python
submodule_search_locations
```

regular package、namespace package、自定义 package loader 都可以通过它描述子模块搜索位置。

这把 PEP 420 的 namespace package 和 PEP 302 的 hook 机制放进同一套对象模型。

## 10. 示例

文件：

```text
pep-book/examples/modulespec_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/modulespec_example.py
```

示例展示 `find_spec()` 和用 spec 创建内存模块。

## 11. 工程结论

写普通应用时，不需要频繁操作 `ModuleSpec`。

遇到这些场景时要理解它：

```text
自定义 import hook
插件加载器
调试模块来源
处理 namespace package
分析打包工具行为
```

`ModuleSpec` 是 import 系统的计划对象。它让模块导入从隐式约定转向结构化数据。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
ModuleSpec 描述的是模块本身还是导入计划
origin、has_location、cached 和 __file__ 各自能说明什么
什么时候应该检查 module.__spec__ 而不是只看 __file__
create_module 和 exec_module 分别承担什么职责
submodule_search_locations 如何描述 package 和 namespace package
```

## 13. 参考资料

- PEP 451: https://peps.python.org/pep-0451/
- Python ModuleSpec: https://docs.python.org/3/library/importlib.html#importlib.machinery.ModuleSpec
- Python import system: https://docs.python.org/3/reference/import.html
