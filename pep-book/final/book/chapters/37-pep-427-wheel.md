# 第 37 章 PEP 427：Wheel 安装格式

## 1. 本章问题

源码包回答“怎样构建”，wheel 回答“构建完成后怎样安装”。把这两件事分开，pip 才能在很多场景里跳过本地构建。

本章用 `demo_pkg` 拆文件名，用第 39 章实际构建的 `reading_card` 查内容。两者不是同一个包。

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 427 |
| Title | The Wheel Binary Package Format 1.0 |
| Status | Final |
| Type | Standards Track |
| Topic | Packaging |

wheel 文件扩展名是 `.whl`，物理格式是 ZIP。

## 3. 文件名结构

示例：

```text
demo_pkg-0.1.0-py3-none-any.whl
```

基本信息：

```text
demo_pkg：项目名
0.1.0：版本
py3：Python 标签
none：ABI 标签
any：平台标签
```

安装器可以用标签判断兼容性。

## 4. .dist-info

wheel 中必须包含 `.dist-info` 目录。常见文件：

```text
METADATA
WHEEL
RECORD
```

`METADATA` 保存项目元数据。`WHEEL` 保存 wheel 格式信息和标签。`RECORD` 保存文件清单、哈希和大小。 注意它自己的那一行：`RECORD,,` 后两个字段留空，文件不为自身记录哈希。

PEP 427 要求安装器校验 `RECORD` 中带哈希的文件。

## 5. 安装过程

PEP 427 把安装分为两个概念阶段：

```text
unpack：解包 wheel
spread：把文件分发到目标位置
```

wheel 内部结构接近安装后的布局，但安装器仍要处理脚本入口、数据文件、路径记录等细节。

## 6. 不包含什么

wheel 不要求包含：

```text
setup.py
setup.cfg
.pyc
```

这点很重要。wheel 是构建后的安装格式，不是源码构建配方。

## 7. wheel 与 egg

PEP 427 对比了 wheel 和 egg。

wheel 面向安装，egg 更偏向可导入格式。虽然部分纯 Python wheel 可以被 ZIP import 机制读取，但 PEP 不建议把 wheel 当运行时导入容器。

## 8. 工程影响

有满足版本要求且标签匹配的 wheel 时，安装器可以跳过本地构建。纯 Python 包收益是速度和元数据一致性。带 C 扩展的包收益更大：用户机器不必具备完整编译环境。

维护项目时，应关注：

```text
能否构建 wheel
wheel 标签是否准确
METADATA 是否包含正确依赖
RECORD 是否完整
```

### 对照一次真实产物

先记下第 39 章实验打印的 `reading_card-1.0-py3-none-any.whl`。末三段是兼容标签：Python 3、不要求特定 ABI、平台不限。实验用 `parse_wheel_filename` 取出标签集合，再和当前环境的 `sys_tags()` 求交集。若文件改为只提供 `cp312-cp312-win_amd64` 那种构建，我的 Linux CPython 3.11 就不能选它。

实验在退出时删掉临时目录。直接查保存的日志：搜 `Tag:` 看 `WHEEL` 的目标，搜 `card.py,` 找 `RECORD` 里收录的模块，再搜 `Requires-Dist:` 看 `METADATA` 的依赖声明。安装后测试导入时要离开源码目录，免得刚好导入手边的文件。

## 9. 示例

文件：

```text
pep-book/examples/wheel_inspection_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/wheel_inspection_example.py
```

示例会生成一个临时 wheel 并读取内部结构。

## 10. 工程结论

PEP 427 标准化了 Python 的安装产物。wheel 用文件名标签表达兼容性，用 `.dist-info` 保存元数据，用 `RECORD` 支持完整性校验。理解 wheel，可以更准确地拆分构建问题和安装问题。

PEP 427 是历史设计文档。wheel 格式的当前规范，应以 PyPA 的 Binary distribution format 为准。

例如 license 文件在 wheel 内的放置、部分签名文件的历史处理、name/version 规范化等细节，都应回到当前 PyPA 规范确认。

## 练习：把文件名改成 any 有用吗？

一个带 Windows 二进制扩展的 wheel 在 Linux 被跳过，直接改名可以解决吗？

对照答案：不能。改名不会重新编译扩展，标签可能与内容不符。找适用的构建或在具备工具链的目标上从源码构建。即使标签匹配，还得核对 Python 版本约束等条件。

## 参考资料

- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/
