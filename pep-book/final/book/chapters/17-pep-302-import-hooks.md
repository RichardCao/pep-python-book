# 第 17 节 PEP 302：新的 import hook

## 1. 本节位置

PEP 302 的标题是 `New Import Hooks`，目标版本是 Python 2.3。

它属于导入系统章节。虽然现代 Python 已经使用 `importlib`、`ModuleSpec`、`find_spec()` 等更新接口，PEP 302 仍是理解 import 可插拔机制的入口。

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

导入开始时，解释器会先遍历它：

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

缓存避免每次导入都重新判断路径项类型。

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

返回值是 `ModuleSpec`：

```python
return importlib.util.spec_from_loader(fullname, loader)
```

loader 负责执行模块：

```python
class Loader(importlib.abc.Loader):
    def exec_module(self, module):
        module.answer = 42
```

## 9. import 的大致流程

可以按这个顺序理解：

```text
查 sys.modules
遍历 sys.meta_path
处理 package path
遍历 sys.path
得到 ModuleSpec
创建模块对象
写入 sys.modules 并设置导入属性
执行模块代码
返回模块对象
```

实际实现细节更多，但这个顺序很重要：模块代码执行前，模块对象通常已经在 `sys.modules` 中。失败时导入系统再按规则清理。这能解释循环导入为什么会看到半初始化模块。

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
插件加载、打包工具、测试替身、代码生成、沙箱和远程模块。
```

不适合：

```text
隐藏普通依赖、绕过项目结构、在 import 阶段执行业务流程。
```

import hook 改动的是解释器查找模块的路径。它的调试成本高，应该靠清晰边界和小范围使用来控制风险。

## 12. 读完应能判断

读完这一节，我们应该能判断：

```text
何时需要 meta_path finder，何时只是普通导入路径问题
path hooks 和 path_importer_cache 分别参与哪一段搜索
为什么新代码应使用 find_spec、ModuleSpec 和 exec_module
模块为什么要在执行代码前进入 sys.modules
import hook 是否属于基础设施需求，而不是业务捷径
```

## 13. 参考资料

- PEP 302: https://peps.python.org/pep-0302/
- Python import system: https://docs.python.org/3/reference/import.html
- Python importlib: https://docs.python.org/3/library/importlib.html
