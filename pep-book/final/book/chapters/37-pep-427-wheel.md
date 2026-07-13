# 第 37 节 PEP 427：Wheel 安装格式

## 1. 本节问题

源码包回答“怎样构建”，wheel 回答“构建完成后怎样安装”。把这两件事分开，pip 才能在很多场景里跳过本地构建。

PEP 427 的标题是 `The Wheel Binary Package Format 1.0`。

本节讨论 Python 的安装产物。源码包回答“如何从源码构建”，wheel 回答“安装器拿到构建产物后如何安装”。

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

`METADATA` 保存项目元数据。`WHEEL` 保存 wheel 格式信息和标签。`RECORD` 保存文件清单、哈希和大小。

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

有 wheel 时，安装器可以跳过本地构建。纯 Python 包收益是速度和元数据一致性。带 C 扩展的包收益更大：用户机器不必具备完整编译环境。

维护项目时，应关注：

```text
能否构建 wheel
wheel 标签是否准确
METADATA 是否包含正确依赖
RECORD 是否完整
```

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

## 11. 读完应能判断

读完这一节，我们应该能判断：

```text
wheel 为什么是安装格式而不是源码格式
文件名标签如何表达 Python、ABI 和平台兼容性
.dist-info、METADATA、WHEEL、RECORD 各自承担什么信息
为什么有 wheel 时安装器常能跳过本地构建
什么时候应回到 PyPA Binary distribution format 查当前细节
```

## 12. 参考资料

- PEP 427: https://peps.python.org/pep-0427/
- PyPA Binary distribution format: https://packaging.python.org/en/latest/specifications/binary-distribution-format/
