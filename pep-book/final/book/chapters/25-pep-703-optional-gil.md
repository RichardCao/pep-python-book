# 第 25 节 PEP 703：让 GIL 成为可选项

## 1. 本节问题

前面几节从 `async/await`、异步生成器和 `contextvars` 看 Python 如何组织并发代码。PEP 703 把问题推到更底层：如果 CPython 不再依赖一把全局解释器锁，并发能力和复杂度会怎样重新分配？

GIL 常被说成“限制 Python 多线程并行的锁”。这个说法没错，但容易把 PEP 703 读成一条性能新闻。

本节要换一个问题：GIL 原来替谁承担了复杂度？当它变成可选项，这些复杂度会被重新分配到哪里？

## 2. 资料卡

| 字段 | 值 |
| --- | --- |
| PEP | 703 |
| Title | Making the Global Interpreter Lock Optional in CPython |
| Status | Final |
| Type | Standards Track |
| Python-Version | 3.13 |

截至 2026-07-13，free-threading 的现行行为应以 Python 官方文档和 PEP 779 为准。PEP 703 是历史设计记录，解释的是设计方向：Python 3.13 提供实验性 free-threaded 构建；Python 3.14 起进入官方支持但仍是可选构建，不是默认构建。具体运行状态、扩展模块行为和构建配置要查对应版本文档。

## 3. GIL 曾经简化了什么

如果一个系统里有一把全局锁，我们很容易只看见它挡路。

对 CPU 密集的 Python 多线程来说，GIL 的确限制了多个线程同时执行 Python 字节码。但在 CPython 的历史里，它也让很多内部假设变得简单：

```text
引用计数更新少了并发写压力
核心容器内部状态少了同时修改机会
C 扩展可以在持有 GIL 时直接操作 Python 对象
解释器内部全局结构不用处处面对多线程交错
```

所以 no-GIL 没有删掉复杂度，而是在移动复杂度。

## 4. 解释器接住的成本

CPython 对象生命周期高度依赖引用计数。

过去在 GIL 保护下，很多引用计数增减可以比较直接。free-threaded 构建里，多个线程可能同时接触同一个对象，引用计数就需要新的安全策略。

核心容器也会受到影响。`list`、`dict`、`set` 太常见，解释器不能假设同一时刻只有一个 Python 线程在操作相关内部状态。

不过这不等于我们可以依赖容器并发修改的稳定语义。官方文档把这些内部保护当成当前实现行为，而不是未来保证。共享状态能不用就不用，必须共享时仍然应该显式加锁或换成消息传递。

这部分成本落在解释器实现上：更细的同步、更复杂的对象管理、更谨慎的性能权衡。

## 5. 扩展生态接住的成本

Python 性能生态依赖大量扩展模块。

很多扩展历史上默认“持有 GIL 时操作 Python 对象是安全的”。free-threaded 构建会迫使扩展重新检查这些假设。

这会影响：

```text
C API 使用方式
对象生命周期管理
wheel 发布策略
兼容性标记
测试矩阵
```

这也是 PEP 703 选择 optional 的原因之一。生态不能靠一次版本发布同时完成迁移。

## 6. 应用项目接住的成本

应用开发者最关心性能，但需要先看的往往是共享状态。

过去某些多线程代码“看起来没问题”，可能只是因为 GIL 降低了并行交错的机会。free-threaded Python 让并行更真实，也让数据竞争更真实。

项目需要重新确认：

```text
哪些对象会被多个线程共享
哪些状态需要锁或队列保护
是否能用不可变数据减少共享
是否真的需要线程级并行
```

## 7. optional 的设计取舍

构建时会用到类似入口：

```bash
./configure --disable-gil
```

这不是普通性能开关。它会改变解释器并发假设，也会影响 ABI、包发布和依赖兼容。

这里要分清三层意思：

```text
解释器构建是否支持 free-threading
当前运行进程里的 GIL 是否真的处于禁用状态
导入的 C 扩展是否明确支持 free-threading
```

Python 文档提供了检查运行状态和构建配置的入口。free-threaded 构建仍可在运行时启用 GIL；导入未声明支持 free-threading 的 C 扩展时，也可能重新启用 GIL。这些边界会直接影响测试矩阵和依赖选择。

直接删除 GIL 的叙事更干脆，但 Python 生态承受不了这种切换。传统带 GIL 构建仍然简单、稳定、兼容性更好；free-threaded 构建提供新的并行能力和迁移路径。

PEP 703 的取舍在这里：让未来并行能力进入主线，但不假装迁移成本不存在。

## 8. 性能应该怎样判断

no-GIL 打开的是能力窗口，不是性能保证。

如果程序主要等待网络、磁盘或数据库，瓶颈可能不在 GIL。如果程序大量调用已经释放 GIL 的原生扩展，收益要测量。如果程序 CPU 密集、Python 层线程明显、共享状态设计清楚，free-threaded 构建才更值得评估。

## 9. 示例

文件：

```text
pep-book/examples/optional_gil_example.py
```

运行：

```bash
.venv-3.11/bin/python pep-book/examples/optional_gil_example.py
```

运行后重点观察：示例不会切换解释器构建模式，它只是检查当前解释器是否暴露 GIL 状态 API，并用线程跑一段 CPU 计算。

也就是说，这个示例不是 free-threaded 构建的性能验证。它在当前 `.venv-3.11` 下运行，只用于说明：运行时 GIL 状态需要显式检查；项目里的共享状态风险需要另行审查，不能从这个示例直接推出。

## 10. 读完应能判断

读完这一节，我们应该能判断：

```text
程序瓶颈是否真的来自 GIL
依赖库是否支持 free-threaded 构建
共享状态是否有明确同步策略
发布和测试矩阵是否能承受双模式
继续使用带 GIL 构建是否更稳妥
```

## 11. 参考资料

- PEP 703: https://peps.python.org/pep-0703/
- PEP 779: https://peps.python.org/pep-0779/
- Python free-threading HOWTO: https://docs.python.org/3/howto/free-threading-python.html
- Python C API thread state docs: https://docs.python.org/3/c-api/threads.html
