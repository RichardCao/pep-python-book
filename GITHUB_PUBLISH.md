# GitHub 发布说明

目标账号：

```text
https://github.com/RichardCao
```

建议仓库名：

```text
pep-python-book
```

## 本地仓库

```bash
git init
git branch -M main
git add .
git commit -m "Initial release"
```

## 创建远程仓库

当前机器没有安装 `gh` 命令。可以任选一种方式发布。

### 方式一：网页创建仓库

1. 打开 `https://github.com/new`
2. Owner 选择 `RichardCao`
3. Repository name 填 `pep-python-book`
4. 不要勾选自动生成 README、LICENSE 或 `.gitignore`
5. 创建后运行：

```bash
git remote add origin git@github.com:RichardCao/pep-python-book.git
git push -u origin main
```

如果使用 HTTPS：

```bash
git remote add origin https://github.com/RichardCao/pep-python-book.git
git push -u origin main
```

HTTPS 推送时 GitHub 会要求使用 Personal Access Token，而不是账号密码。

### 方式二：安装并登录 GitHub CLI

```bash
gh auth login
gh repo create RichardCao/pep-python-book --public --source=. --remote=origin --push
```

## PDF

`pep-book/final/book/full-book.pdf` 可以直接入库。后续如果 PDF 继续变大，建议放到 GitHub Release。
