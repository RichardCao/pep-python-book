# 第 20 章 PEP 451：ModuleSpec

## 1. 本章位置

查找器找到了模块，加载器怎么知道该从哪里读、它是不是包？PEP 451 在 Python 3.4 引入 `ModuleSpec`，把这份导入信息交给一个对象携带。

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

在解释器里先执行 `import json as module`。查看这个模块的导入信息：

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

现代加载器的两个方法如下。这里列的是方法签名，不是独立的函数调用：

```python
create_module(spec)
exec_module(module)
```

创建模块对象和执行模块代码被拆开。

这比旧 `load_module()` 更容易维护，因为 import machinery 可以统一设置模块属性和缓存行为。

### 一次没能完成的导入

假想你的插件在导入时要先装载字典，然后读一份损坏的配置。修好配置再试，字典需要重新装载吗？本章脚本用内存模块代替插件和字典，第一次故意让插件初始化失败。

```text
查找 broken → spec → 创建对象 → 先登记 broken
  → 执行 broken → 导入 virtual → 登记、执行成功
               → 抛 RuntimeError
  → 移除 broken；保留 virtual
```

看 `exec_module` 开头的两行 `registered True`，它们说明在执行模块代码前，模块已经能用自己的名字找到自己。随后 `after failure False True` 按顺序查 `pep451_broken` 和 `pep451_virtual`。普通首次导入失败，撤掉的是失败模块的缓存项。依赖已经成功，甚至可能做过文件写入，导入系统不会替你撤销。

如果字典反过来导入插件，它能拿到登记过的对象，却未必读得到插件稍后才定义的属性。面对“部分初始化”错误，我会先画出定义和读取的先后，再决定是否把共享定义移到第三个模块。

## 9. package 和 namespace package

包的 spec 用下面这个字段记录搜索位置。可接着查看 `module.__spec__.submodule_search_locations`：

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

## 练习：只重试失败的模块

同一进程、尚未执行脚本的最终清理时，再导入一次损坏的插件。哪个模块会再次执行？

对照答案：插件要重建，仍会报错；已成功的字典命中缓存。若主动重载、清理缓存或启动另一个进程，这个预测就不再适用。

## 参考资料

- PEP 451: https://peps.python.org/pep-0451/
- Python ModuleSpec: https://docs.python.org/3/library/importlib.html#importlib.machinery.ModuleSpec
- Python import system: https://docs.python.org/3/reference/import.html
- 加载与失败清理： https://docs.python.org/3.11/reference/import.html#loading
