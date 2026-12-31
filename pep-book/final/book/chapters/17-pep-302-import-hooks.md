# 第 17 章 PEP 302：新的 import hook

## 1. 本章位置

模块不在磁盘上，能不能直接 `import`？试着让一个查找器只认一个名字。PEP 302 在 Python 2.3 引入的钩子如今仍能看到，接口则已换成 `find_spec()` 等新写法。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 302 |
| Title | New Import Hooks |
| Status | Final |
| Type | Standards Track |
| Python-Version | 2.3 |

PEP 页面提示：语言参考和 `importlib` 文档现在取代 PEP 302 的当前说明。

## 3. 旧方案

PEP 302 之前，定制 import 常见方式是替换内置 `__import__`。

这个入口过大：

```text
要处理 sys.modules
要处理包和子模块
要处理路径搜索
要处理内置模块和冻结模块
要保持错误语义
```

很多扩展需求只想改变模块查找或加载的一小段，却被迫接管整个导入函数。

## 4. finder 和 loader

PEP 302 拆出两个角色：

| 角色 | 责任 |
| --- | --- |
| finder | 判断能否找到模块 |
| loader | 创建或加载模块 |

原始协议中，finder 暴露 `find_module()`，loader 暴露 `load_module()`。

现代协议中，finder 通常实现 `find_spec()`，loader 实现 `create_module()` 和 `exec_module()`。

接口名字变了，分工仍在。

## 5. sys.meta_path

`sys.meta_path` 是 meta hook 列表。

普通导入先查 `sys.modules`。已有完整模块就复用；值为 `None` 时抛出 `ModuleNotFoundError`；没有这个键，才按顺序询问 `sys.meta_path` 上的查找器。假设已创建 `finder`，这样把它排在最前：

```python
import sys

sys.meta_path.insert(0, finder)
```

meta hook 可以在常规 `sys.path` 搜索前处理模块导入。

这适合内存模块、远程模块、插件系统、打包器和测试隔离。

## 6. sys.path_hooks

`sys.path_hooks` 面向路径项。

一个 `sys.path` 项可能是目录，也可能是 zip 文件或自定义标记。path hook 根据路径项返回 importer。

结果会缓存到：

```python
sys.path_importer_cache
```

这里缓存的是路径项对应的查找器或 `None`，不是 `sys.modules` 里的模块对象。

## 7. 包和 __path__

导入子模块时，finder 会收到包的 `__path__`。

这让包可以控制自己的子模块搜索位置。后来的 namespace package、zipimport、插件包机制都和这条线有关。

理解 `__path__` 后，很多包级导入行为会清楚很多：包不仅是目录，也是一组可供导入系统继续搜索的位置。

## 8. 现代写法

新代码应使用 `importlib`：

```python
import importlib.abc
import importlib.util

class Finder(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        ...
```

找到目标模块且已准备好 `loader` 时，把 `find_spec` 方法体内的省略号换成这一行，返回 `ModuleSpec`。若不负责这个名字，返回 `None` 让其他查找器接手：

```python
return importlib.util.spec_from_loader(fullname, loader)
```

loader 负责执行模块：

```python
class Loader(importlib.abc.Loader):
    def exec_module(self, module):
        module.answer = 42
```

## 9. 第二次查询去哪了？

在一次全新的进程里，让 `MemoryFinder` 只为 `pep302_virtual` 打印查询，并为它返回内存加载器。其余名字返回 `None`，让下一位查找器接手。运行本章的脚本，记下 `find` 的行数。

第一次没有缓存，导入系统依次询问 `sys.meta_path` 上的查找器。内存查找器给出规格，导入系统据此创建、登记并执行模块。第二次输出 `cached True`，没有第二行 `find`。这次连查找器都没问。

只有走到基于路径的查找器时，才需要看搜索目录。顶层模块通常查 `sys.path`，子模块查父包的 `__path__`。第 18 章会换一个程序入口，让这个区别显形。脚本在 `finally` 里撤下自定义查找器并清除示例模块，不把一次实验带到下一次。

## 10. 示例

文件：

```text
pep-book/examples/import_hook_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/import_hook_example.py
```

示例注册一个 meta path finder，从内存中提供 `pep302_virtual` 模块。

## 11. 工程结论

import hook 是基础设施工具。

适合：

```text
插件加载、打包工具、测试替身和代码生成。导入钩子管不到已经拿到的模块引用，不能单靠它隔离不受信任的代码。
```

不适合：

```text
隐藏普通依赖、绕过项目结构、在 import 阶段执行业务流程。
```

import hook 改动的是解释器查找模块的路径。它的调试成本高，应该靠清晰边界和小范围使用来控制风险。

## 练习：只撤查找器

第一次导入成功后撤下查找器，保留缓存。第二次导入会失败吗？再把缓存条目设成 `None` 呢？

对照答案：完整模块仍在缓存时导入成功。显式的 `None` 会让导入报 `ModuleNotFoundError`，与删除键、重新开始搜索不同。只在独立进程试验。

## 参考资料

- PEP 302: https://peps.python.org/pep-0302/
- Python import system: https://docs.python.org/3/reference/import.html
- Python importlib: https://docs.python.org/3/library/importlib.html
- 模块缓存： https://docs.python.org/3.11/reference/import.html#the-module-cache
