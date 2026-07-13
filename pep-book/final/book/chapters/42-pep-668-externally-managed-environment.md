# 第 42 节 PEP 668：为什么系统 Python 会拒绝 pip install

## 1. 本节位置

PEP 405 让项目可以拥有自己的虚拟环境。PEP 668 从另一侧补上边界：系统 Python 由发行版或外部包管理器维护时，Python 安装器不应该默认进去改文件。

PEP 668 的标题是 `Marking Python base environments as "externally managed"`。

它和 PEP 405 共同描述环境边界：PEP 405 提供 venv 隔离，PEP 668 保护系统基础环境。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 668 |
| Title | Marking Python base environments as "externally managed" |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

PEP 页面说明现行规范在 PyPA 的 Externally Managed Environments 页面。

## 3. 问题背景

发行版包管理器和 pip 可能管理同一个 Python 路径。

示例：

```text
apt install python3-requests
python3 -m pip install requests -U
```

这会让系统包管理器和 Python 安装器争夺文件所有权。

## 4. 安装器检查

PEP 668 要求 Python 专用安装器在写入环境前检查：

```text
sys.prefix == sys.base_prefix
stdlib 目录下存在 EXTERNALLY-MANAGED
```

两个条件都成立时，安装器应退出并提示错误。

## 5. 标记文件

文件名：

```text
EXTERNALLY-MANAGED
```

位置由：

```python
sysconfig.get_path("stdlib", sysconfig.get_default_scheme())
```

决定。

文件格式：

```ini
[externally-managed]
Error=Use a virtual environment or the distro package manager.
```

安装器可以根据 locale 查找本地化错误信息。

## 6. override

PEP 668 和当前规范建议安装器提供覆盖方式，例如 pip 的 `--break-system-packages`。

这个开关应默认关闭，并明确表达风险。

## 7. 推荐路径

项目依赖安装到 venv：

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

系统级软件使用发行版包管理器。

## 8. 示例

文件：

```text
pep-book/examples/externally_managed_environment_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/externally_managed_environment_example.py
```

示例不会修改系统目录，只解析临时标记文件。

## 9. 工程结论

PEP 668 给系统 Python 加了可检测边界。安装器看到外部托管标记后，应引导用户使用 venv 或发行版包管理器。对项目开发来说，这强化了一个实践：不要把项目依赖装进系统基础环境。

## 10. 读完应能判断

读完这一节，我们应该能判断：

```text
当前解释器是不是系统基础环境，而不是 venv
`EXTERNALLY-MANAGED` 标记文件为什么要放在 stdlib 目录
pip 报 externally managed 时，为什么首选创建 venv
什么时候 override 只是受控例外，不能当作日常开发习惯
为什么 PEP 668 的当前行为要查 PyPA Externally Managed Environments 规范
```

## 11. 参考资料

- PEP 668: https://peps.python.org/pep-0668/
- PyPA Externally Managed Environments: https://packaging.python.org/en/latest/specifications/externally-managed-environments/
