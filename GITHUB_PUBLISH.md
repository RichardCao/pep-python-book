# GitHub 发布说明

仓库：[RichardCao/pep-python-book](https://github.com/RichardCao/pep-python-book)，默认分支为 `main`。发行标签使用 `v主版本.次版本.修订号`，PDF 附件统一命名为 `pep-python.pdf`。

## v0.2.0

- [发行说明](https://github.com/RichardCao/pep-python-book/releases/tag/v0.2.0) · [PDF 下载](https://github.com/RichardCao/pep-python-book/releases/download/v0.2.0/pep-python.pdf)
- [本次验收记录](pep-book/review/v0.2/repair-plan/evidence/summary.md) · [成品 SHA-256](pep-book/review/v0.2/repair-plan/evidence/G3/outputs.sha256)
- 历史附件：[v0.1.0 PDF](https://github.com/RichardCao/pep-python-book/releases/download/v0.1.0/pep-python.pdf)

## 核对发布附件

在仓库根目录运行，需要已登录的 GitHub CLI：

```bash
set -e
download_dir=$(mktemp -d)
gh release download v0.2.0 -p pep-python.pdf -D "$download_dir"
git show v0.2.0:pep-book/final/book/full-book.pdf > "$download_dir/tag.pdf"
cmp "$download_dir/tag.pdf" "$download_dir/pep-python.pdf"
sha256sum "$download_dir/pep-python.pdf"
```

后续发行前，先同步扉页、介绍稿和 README 的版本信息，按 [README](README.md) 重新构建并验收。获得发布授权后，从通过验收的提交创建新标签和 Release。重新下载附件并核对，保留旧标签与附件。
