# 第 41 节 PEP 660：editable install 也走 wheel 协议

## 1. 本节位置

上一组打包章节已经把 wheel、构建 backend 和项目元数据连起来。PEP 660 接着处理开发时最常见的一条命令：`pip install -e .`。

PEP 660 的标题是 `Editable installs for pyproject.toml based builds (wheel based)`。

它补齐 PEP 517 留下的 editable install 能力，让 `pip install -e .` 可以通过现代 backend 实现。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 660 |
| Title | Editable installs for pyproject.toml based builds (wheel based) |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

## 3. editable install 目标

安装后：

```text
Python 源码仍从本地源码树导入
普通安装可见的元数据仍可见
入口点和依赖按安装结果生效
```

改 `.py` 文件通常不需要重新安装。改依赖、入口点、构建配置或 C 扩展时，需要重新安装或重新构建。

## 4. hook 接口

PEP 660 增加：

```python
def build_editable(wheel_directory, config_settings=None, metadata_directory=None):
    ...


def get_requires_for_build_editable(config_settings=None):
    ...


def prepare_metadata_for_build_editable(metadata_directory, config_settings=None):
    ...
```

它们对应 PEP 517 的 wheel 构建 hook。

## 5. editable wheel

`build_editable` 返回 wheel 文件名。这个 wheel 用作 backend 和 frontend 之间的临时通信产物。

PEP 660 要求它符合 PEP 427 wheel 格式，但不能发布、不能缓存、不能当作普通分发文件。

## 6. 元数据一致性

editable wheel 的 `Requires-Dist` 应该和普通 wheel 保持一致。PEP 660 允许增加 editable 机制自身需要的运行时依赖。

这使得 `importlib.metadata`、依赖信息和入口点尽量贴近普通安装。

## 7. 实现方式

backend 可以选择不同机制：

```text
.pth 文件
导入 hook
生成指向源码树的辅助代码
```

frontend 不需要理解每种实现细节，只处理 backend 交付的 editable wheel。

## 8. 示例

文件：

```text
pep-book/examples/editable_install_hooks_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/editable_install_hooks_example.py
```

示例创建临时 editable wheel，展示 `.pth` 和 `.dist-info`。

## 9. 工程结论

PEP 660 把 editable install 纳入现代构建协议。用户仍使用 `pip install -e .`，backend 通过标准 hook 交付一次性 editable wheel。调试时应关注 backend 支持、源码路径映射、入口点和元数据一致性。

## 10. 读完应能判断

读完这一节，我们应该能判断：

```text
editable install 为什么不能只靠把源码目录塞进 sys.path
哪些改动通常能立即生效，哪些改动需要重新安装或重新构建
editable wheel 为什么是临时通信产物，不能发布或缓存
frontend 和 backend 在 editable install 中各自负责什么
调试 `pip install -e .` 时应该先看 backend 支持、源码路径、入口点还是元数据
```

## 11. 参考资料

- PEP 660: https://peps.python.org/pep-0660/
- PEP 517: https://peps.python.org/pep-0517/
- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/
