# 第 44 节 PEP 735/751：依赖组是输入，锁文件是输出

## 1. 本节位置

本节合读 PEP 735 和 PEP 751。

PEP 735 定义 `[dependency-groups]`。PEP 751 定义 `pylock.toml` 锁文件格式。前者是人维护的依赖意图，后者是工具解析后的安装记录。

## 2. 资料卡

| 字段 | PEP 735 | PEP 751 |
| --- | --- | --- |
| Title | Dependency Groups in pyproject.toml | A file format to record Python dependencies for installation reproducibility |
| Status | Final | Final |
| Type | Standards Track | Standards Track |
| Topic | Packaging | Packaging |

PEP 751 页面提示它是历史文档，当前规范在 PyPA 的 pylock.toml Specification 页面。依赖组当前规范也应以 PyPA Dependency Groups 页面为准。

## 3. dependency-groups

示例：

```toml
[dependency-groups]
test = ["pytest", "coverage"]
docs = ["sphinx", "sphinx-rtd-theme"]
typing = ["mypy", "types-requests"]
typing-test = [
  { include-group = "typing" },
  { include-group = "test" },
  "useful-types",
]
```

每个组是列表。字符串项必须是有效依赖 specifier。

## 4. include-group

include 表：

```toml
{ include-group = "test" }
```

它把目标组内容插入当前位置。PEP 735 要求 include 不能形成循环。

## 5. 与 extras 的区别

extras 位于：

```toml
[project.optional-dependencies]
```

它会进入发布元数据。

dependency groups 位于：

```toml
[dependency-groups]
```

它们不作为发行包元数据发布，也不隐式安装当前项目。

## 6. pylock.toml

PEP 751 文件名：

```text
pylock.toml
pylock.<name>.toml
```

基础字段：

```toml
lock-version = "1.0"
requires-python = ">=3.12"
dependency-groups = ["test"]
created-by = "example-locker"
```

`lock-version` 必须存在。

## 7. packages

锁文件用 `[[packages]]` 记录解析后的包：

```toml
[[packages]]
name = "requests"
version = "2.32.3"

[[packages.wheels]]
name = "requests-2.32.3-py3-none-any.whl"

[packages.wheels.hashes]
sha256 = "..."
```

PEP 751 支持记录 wheel、sdist、VCS、目录、archive 等来源或分发物信息；`packages.marker` 描述安装条件，hash 字段用于完整性校验。

## 8. 示例

文件：

```text
pep-book/examples/dependency_groups_lock_file_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/dependency_groups_lock_file_example.py
```

示例展开依赖组，并读取极简锁文件。

## 9. 工程结论

PEP 735 和 PEP 751 分别处理依赖管理的输入与输出。`[dependency-groups]` 是项目作者维护的工作流依赖集合。`pylock.toml` 是工具生成的可复现安装记录。不要把锁文件当成手写配置，也不要把 dependency groups 当成发布给下游用户的 extras。

## 10. 读完应能判断

读完这一节，我们应该能判断：

```text
`[dependency-groups]` 和 `[project.optional-dependencies]` 的发布边界有什么不同
`include-group` 为什么是插入语义，为什么不能形成环
`pylock.toml` 为什么应由工具生成，而不是手写维护
锁文件里哪些字段描述输入环境，哪些字段描述解析后的包
什么时候应该查 PyPA Dependency Groups 和 pylock.toml 当前规范
```

## 11. 参考资料

- PEP 735: https://peps.python.org/pep-0735/
- PEP 751: https://peps.python.org/pep-0751/
- PyPA Dependency Groups: https://packaging.python.org/en/latest/specifications/dependency-groups/
- PyPA pylock.toml Specification: https://packaging.python.org/en/latest/specifications/pylock-toml/
