# 第 38 节 PEP 440/508：版本与依赖声明

## 1. 本节问题

一行依赖声明看起来像字符串，其实里面有版本排序、约束求值、extras 和环境条件。工具只有读懂这门小语言，才能做稳定解析。

本节合读 PEP 440 和 PEP 508。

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

PEP 440 与 SemVer 可部分对齐，但 SemVer 的 `1.0.0-alpha` 和 `1.0.0+build` 不能直接当作 PEP 440 公共版本。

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

依赖声明必须包含分发包名。extras 用于选择可选依赖组。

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

PEP 440 和 PEP 508 都应当当作历史设计文档来读。版本和依赖声明的当前规范，以 PyPA 的 Version specifiers 和 Dependency specifiers 为准。

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
版本号为什么不能按普通字符串排序
~=、==前缀匹配、!=、预发布和本地版本分别影响什么
一条 PEP 508 依赖行如何拆出名称、extras、specifier、URL 和 marker
库项目和应用项目在版本范围与锁文件上的取舍
什么时候要回到 PyPA Version/Dependency specifiers 查当前规则
```

## 12. 参考资料

- PEP 440: https://peps.python.org/pep-0440/
- PEP 508: https://peps.python.org/pep-0508/
- PyPA Version specifiers: https://packaging.python.org/en/latest/specifications/version-specifiers/
- PyPA Dependency specifiers: https://packaging.python.org/en/latest/specifications/dependency-specifiers/
