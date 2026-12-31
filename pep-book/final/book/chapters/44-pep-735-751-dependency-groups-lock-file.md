# 第 44 章 PEP 735/751：依赖组是输入，锁文件是输出

## 1. 本章位置

本章合读 PEP 735 和 PEP 751。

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

这是放在组列表中的一项，不是独立 TOML 文档：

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

## 6. 从测试组到两个文件

按时间顺序读第 39 章保存的 `lab.log`。脚本先在临时根目录的 `dist/` 下构建普通 wheel，里面的命令输出 `first`。接着第 41 章的实验把源码改为 `second`，改了入口和依赖，重装可编辑项目，却没有重建那份普通 wheel。

现在才轮到 `test = ["reading-card==1.0"]`。测试组只列一个名字，但旧 wheel 的 `Requires-Dist` 还要求 `packaging==26.4`，因此要选两个文件。

以下是命令示意。实际脚本在临时根目录的 `project/` 内运行 pip 26.1.2，`-o` 后传的是上一级 `pylock.toml` 的绝对路径：

```bash
python -m pip lock --group test -o ../pylock.toml
```

这行依赖实验预设的离线搜索目录，不是在仓库根目录直接执行的命令。pip 读取修改源码前构建的 wheel 和本地依赖。完整锁文件随实验打印，文件头有 `lock-version = "1.0"` 和 `created-by = "pip"`，后面是两个 `[[packages]]` 条目。这里的锁针对这一次解析，并未承诺包含每台机器的候选。

## 7. 判断它能不能装

脚本在临时目录销毁前把 `packages.wheels` 的文件名、来源 URL、SHA-256 和兼容标签逐一核实。`reading-card` 来自临时 `dist/`，脚本退出后地址失效；`packaging` 来自你提供的外部 wheel 目录，只要文件留在原处就还在。另一台机器未必能读到其中任何一个地址。换机器前要安排稳定来源，核实解释器、平台和环境标记，再生成并验证适用的锁。

最后在另一个无 pip 的空虚拟环境中运行 `uv pip sync --offline --python 目标解释器 pylock.toml`。uv 0.14.0 对这个格式仍有实验性提示。运行 `read-card` 得到 `first`，导入 `packaging` 得到版本 26.4。为什么没有得到第 41 章看到的 `second`？这次安装读的是构建时的文件，而不是开发目录。

```text
依赖组 → 展开引用 → 解析需求 → 选文件并锁定 → 在目标环境安装
   ↑ 环就停止          ↑ 无候选           ↑ 文件不可用或校验不符
```

能用 `tomllib` 读出来，只能证明语法可解析。要断言符合整份规范还要查各字段、来源及互斥条件。本例用真实工具交叉检验一个目标，不把一次成功当成通用合规认证。

## 8. 示例

文件：

```text
pep-book/examples/dependency_groups_lock_file_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/dependency_groups_lock_file_example.py
```

这个轻量脚本演示组展开、循环检测和字段读取。内置 TOML 只是节选，缺少可用的文件来源等信息，不用它安装。复装请运行第 39 章的完整实验。

## 9. 工程结论

PEP 735 和 PEP 751 分别处理依赖管理的输入与输出。`[dependency-groups]` 是项目作者维护的工作流依赖集合。`pylock.toml` 是工具生成的可复现安装记录。不要把锁文件当成手写配置，也不要把 dependency groups 当成发布给下游用户的 extras。

## 练习：只复制锁文件就够了吗？

另一台机器没有原来的临时目录。文件内容一字未变，可以保证离线复装吗？

对照答案：不能。散列只核对拿到的文件，不能提供文件。要保留可访问的分发物并核对目标是否受支持；换平台缺少适配文件时，应重新解析，必要时先构建。

## 参考资料

- PEP 735: https://peps.python.org/pep-0735/
- PEP 751: https://peps.python.org/pep-0751/
- PyPA Dependency Groups: https://packaging.python.org/en/latest/specifications/dependency-groups/
- PyPA pylock.toml Specification: https://packaging.python.org/en/latest/specifications/pylock-toml/
