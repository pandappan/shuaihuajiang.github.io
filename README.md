# 力学札记 · V0.5

Ubuntu 上使用 Git、Python 3.8+ 和 Quarto 1.11.9。先在本地试跑，再决定是否公开。写作细节见 WRITING.md。本项目没有内置账号、密钥或远程仓库。压缩包中保留了隐藏的 .github 和 .gitignore，请整体解压。

## 从旧版迁移

在新目录解压。若旧项目有改动，先复制整份旧项目备份，然后比较合并。最小改动为引入 .github/workflows/pages.yml、build.py、ready.py 和修正后的 new_post.py，合并 .gitignore，在 _quarto.yml 的 website 下增加 draft-mode: gone，确认 _templates/article.qmd 存在。若已有 Git 仓库，沿用其提交记录，先检查 git remote -v，不要重新初始化或替换已有远程。旧稿没有新脚本的忽略规则，请先移出未公开的文章及附件。

## 1　首次本地运行

    cd mechanics-v05
    quarto preview

按 Ctrl+C 停止。若尚未安装 Quarto，请从 https://quarto.org/docs/download/ 安装。仅看随包静态网页可用 python3 -m http.server 8000 --bind 127.0.0.1 --directory _site 。

## 2　首次提交与本地验证

以下用于刚解压的独立目录。确认 git --version 可用。若未配置身份，在 git init 后运行 git config user.name "署名" 和 git config user.email "提交邮箱"。公开仓库可使用 GitHub Settings → Emails 提供的 noreply 地址。

    git init -b main
    git status --short --untracked-files=all
    git add .github .gitignore README.md WRITING.md _quarto.yml _templates assets blog.qmd index.qmd notes posts references.bib styles.css new_post.py ready.py build.py
    git diff --cached --stat
    git diff --cached --name-only

先确认清单里没有未发表论文、私有代码、个人资料和不应共享的仿真数据。公开 Git 仓库中的历史版本也能被读取。draft: true 只控制网页，不能让已提交的源文件保密。

    git commit -m "初始化力学札记"
    python3 build.py
    python3 -m http.server 8000 --bind 127.0.0.1 --directory _publish

打开 http://127.0.0.1:8000/ ，测试首页、中文搜索、公式、知识库、AT2 文章末尾四个附件。Ctrl+C 停止。build.py 从 HEAD 解包至临时目录构建，检查 HTML 本地路径、必备页面和搜索索引。运行前需提交工作区改动。成功时替换 _publish，失败时不要发布遗留输出。不要把源稿存入 _site 或 _publish。构建检查不能识别文件实际是否保密。

## 3　选择托管与首次上线

默认接入 GitHub Pages，方便先测试访问。免费账户使用公开仓库。若不希望公开源码和提交历史，可保持本地仓库，只把 _publish 内文件上传到自己的静态托管，或选择支持私有源仓库的服务。私有源仓库也不等于网站私密。

1. 登录 https://github.com/new ，创建名为 mechanics 的空公开仓库，不添加 README、许可证或 .gitignore。先在 Settings → Pages → Build and deployment → Source 选 GitHub Actions。如果空仓库尚不能配置，先推送，再设置并在 Actions 里重跑工作流。
2. 在 Ubuntu 终端登录 GitHub。已安装 GitHub CLI 时运行 gh auth login，选 GitHub.com、HTTPS 和浏览器登录，允许配置 Git 凭据。不要将令牌写进 URL。已有 SSH 密钥也可使用 GitHub 页面提供的 SSH 地址。
3. 在项目根目录执行以下命令。这里采用 GitHub CLI 获取已登录用户名，先核对账号与目标仓库。

    gh auth status
    owner=$(gh api user --jq .login)
    echo "$owner"
    git remote add origin "https://github.com/$owner/mechanics.git"
    git remote -v

确认所有已提交的内容都能公开后，执行 git push -u origin main。以后每次推送 main 都会触发构建和部署。若使用其他仓库名，修改上述地址。只有仓库设置允许 Actions、Pages 和部署环境时部署才会成功。

4. 查看 Actions → Quarto Pages 的 build 与 deploy，打开 deploy 输出的网址。普通项目地址为 https://用户名.github.io/mechanics/ 。在网址后加 build-info.txt，与 git rev-parse HEAD 对照。手动重新发布可在 Actions → Quarto Pages → Run workflow 选择 main。
5. 如 build 失败，先复现 python3 build.py 并读日志。若 deploy 失败，检查 Pages 来源、仓库套餐、Actions 权限和 github-pages 环境分支限制。不要为此上传长期访问令牌。

## 4　每篇文章的工作流

    python3 new_post.py bfgs "整体式求解中的 BFGS"
    quarto preview

新稿位于 posts/bfgs/index.qmd，目录内的 .gitignore 默认忽略整篇新草稿。此时请另行备份草稿。不要使用 git add -f，也不要将未公开附件放进共享 assets 或 references.bib。原本已被 Git 跟踪的文件不会因添加忽略规则而停止跟踪。

    python3 ready.py bfgs
    git status --short --untracked-files=all
    git add posts/bfgs
    git diff --cached --stat
    git commit -m "新增 BFGS 学习笔记"
    python3 build.py
    git push

ready.py 将 draft 改为 false 并解除这一篇的本地忽略，不自动提交。若同时修改了文献库或其他文件，请在提交前一并检查和添加。_publish 不需要 git add。新增的附件要在正文链接或在 _quarto.yml 的 resources 中指定，再确认输出存在。云端构建不会自动运行 MOOSE 或 plot.py。

## 5　备份与恢复

在项目根目录创建备份。文件名请使用未占用的新名字。

    git bundle create ../mechanics-v05.bundle --all
    git bundle verify ../mechanics-v05.bundle
    git clone ../mechanics-v05.bundle ../mechanics-restored

恢复出的副本默认 origin 指向本地 bundle。需要推送时先核对仓库并用 git remote set-url origin 设置正确地址。bundle 仅含已提交记录，不含未跟踪或忽略的草稿。草稿和原始数据请另行备份到非公开位置。

若最新一次普通提交有误，先 git log --oneline -5 检查历史，确认工作区干净后运行 git revert --no-edit HEAD，再 python3 build.py 和 git push。不要用此办法处理泄露的密钥，历史内容仍存在。

## 6　中国大陆访问验收

使用目标读者所在网络的宽带和移动数据分别测试，不依赖开发机的访问结果。重点记录首屏、公式、搜索和附件下载。对照浏览器 Network 中的访问域名、耗时和失败请求。保留 MathML、本地 SVG 和系统字体。若 Pages 访问不稳定，可用完全相同的 _publish 内容测试其他静态托管，再决定是否购买域名或迁移。切换托管前核实服务商的域名及备案要求。

官方说明 https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages
