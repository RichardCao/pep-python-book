# 第 38 章 PEP 440/508：版本与依赖声明

## 1. 本章问题

一行依赖声明看起来像字符串，其实里面有版本排序、约束求值、extras 和环境条件。工具只有读懂这门小语言，才能做稳定解析。

本章合读 PEP 440 和 PEP 508。

PEP 440 定义版本号和版本约束。PEP 508 定义依赖声明语法。二者共同支撑 `pyproject.toml`、`requirements.txt`、构建后端和依赖解析器。

## 2. 资料卡

| 字段 | PEP 440 | PEP 508 |
| --- | --- | --- |
| Title | Version Identification and Dependency Specification | Dependency specification for Python Software Packages |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 508 页面提示：它是历史文档，当前规范在 packaging.python.org 的 Dependency specifiers 页面。

## 3. PEP 440 解决什么

版本号不能按普通字符串处理。

```text
1.10
1.2
1.2.post1
1.2rc1
```

PEP 440 给版本标识符、排序规则和约束表达式一套统一语义。

常见约束：

```text
>=1.2
>=1.2,<2
~=1.4
==1.4.*
!=1.4.5
```

`~=` 表示兼容版本约束。`==1.4.*` 表示前缀匹配。`===` 是任意相等比较，使用场景很窄。

更精确地说，`~=1.4` 近似 `>=1.4, ==1.*`，`~=1.4.5` 近似 `>=1.4.5, ==1.4.*`。

## 4. 预发布、后发布、本地版本

PEP 440 也覆盖：

```text
1.0a1
1.0b1
1.0rc1
1.0.post1
1.0.dev1
1.0+local
```

这些版本形态会影响依赖解析。比如预发布版本是否参与候选集，取决于约束和工具策略。

试着把两个看似相近的版本号交给 `packaging`，依次读规范拼法、公共部分和本地段：

```python
from packaging.version import Version

for raw in ("1.0.0-alpha", "1.0.0+build"):
    version = Version(raw)
    print(version, version.public, version.local)
```

第一行是 `1.0.0a0 1.0.0a0 None`。`1.0.0-alpha` 是公共预发布版本的非规范拼法，省略的序号按 0 处理。第二行是 `1.0.0+build 1.0.0 build`。这里的加号引出本地段，不宜照搬 SemVer 对构建元数据的解释。

## 5. PEP 508 解决什么

PEP 508 定义依赖声明这一整行：

```text
requests[security,tests] >= 2.8.1, == 2.8.* ; python_version < "3.12"
```

拆开看：

```text
requests：分发包名
security,tests：extras
>= 2.8.1, == 2.8.*：版本约束
python_version < "3.12"：环境标记
```

这里写的是有名称的依赖声明。extras 选择该发行包提供的可选依赖，并非第 44 章供开发环境使用的 `[dependency-groups]`。

## 6. URL 依赖

PEP 508 支持：

```text
pip @ https://github.com/pypa/pip/archive/main.zip
```

URL 依赖适合内部项目、临时验证或受控环境。公共库需要谨慎，因为它会把解析、缓存、审计和镜像策略变得复杂。

## 7. 环境标记

marker 是布尔表达式：

```text
python_version >= "3.11"
sys_platform == "linux"
platform_machine == "x86_64"
```

当 marker 求值为 false 时，工具可以忽略这条依赖。未知变量应报错，避免拼写错误被静默吞掉。

`extra` 是特殊上下文变量，主要在项目元数据的 optional dependencies 等场景里由工具定义；不应把它当成 `python_version` 或 `sys_platform` 这样的普通环境字段随处使用。

## 8. 工程写法

库项目常见写法：

```text
requests>=2.31,<3
typing-extensions>=4.12; python_version < "3.12"
uvloop>=0.19; sys_platform != "win32"
```

应用项目可以通过锁文件固定完整依赖图。库项目应尽量表达兼容范围，给下游解析器留下选择空间。

### 先算一遍，再请工具核对

从 `1.1、1.2、1.8、2.0` 中按 `>=1.2,<2` 筛选，留下 1.2 和 1.8。把上界改为 `<1.8`，只剩 1.2。若要求还有 `python_version >= "3.11"`，在 3.10 上连这条需求都不适用，并非所有候选版本都坏了。

```python
from packaging.markers import Marker
from packaging.specifiers import SpecifierSet

versions = ["1.1", "1.2", "1.8", "2.0", "1.9rc1"]
spec = SpecifierSet(">=1.2,<2")
print(list(spec.filter(versions, prereleases=False)))
print(list(spec.filter(versions, prereleases=True)))
marker = Marker('python_version >= "3.11"')
print([marker.evaluate({"python_version": ver}) for ver in ("3.10", "3.11")])
```

这段程序的第二行输出比第一行多 `1.9rc1`，最后是 `[False, True]`。这里显式指定预发布策略，只看候选过滤。实际解析还得合并其他包提出的要求。实验使用 `packaging`，所以在项目依赖中直接声明它，不指望其他工具顺便安装。

## 9. 示例

文件：

```text
pep-book/examples/version_dependency_specifier_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/version_dependency_specifier_example.py
```

示例使用 `packaging` 解析版本、specifier、requirement 和 marker。

## 10. 工程结论

PEP 440 提供版本排序与匹配规则。PEP 508 提供依赖项语法。二者合在一起，让依赖声明能被工具可靠解析、比较和求值。工程上写清版本范围与环境条件，能显著减少跨平台安装问题。

PEP 440 和 PEP 508 都应作为历史设计文档来读。版本和依赖声明的当前规范，以 PyPA 的 Version specifiers 和 Dependency specifiers 为准。

## 练习：发行号能当小数吗？

若另有稳定版 1.10，它在 1.8 之前还是之后？换了上界还能入选吗？

对照答案：分段按数字比较，10 大于 8。它满足原约束，却不满足 `<1.8`。

## 参考资料

- PEP 440: https://peps.python.org/pep-0440/
- PEP 508: https://peps.python.org/pep-0508/
- PyPA Version specifiers: https://packaging.python.org/en/latest/specifications/version-specifiers/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
