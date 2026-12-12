# 力学札记 · Ubuntu 快速上手

解压后进入 mechanics-v05 目录。在终端运行 python3 -m http.server 8000 --bind 127.0.0.1 --directory _site 后，用浏览器访问 http://127.0.0.1:8000/ 。Ctrl+C 停止。这个方式查看打包好的网页，不会重新生成。

## 修改网站

从 https://quarto.org/docs/download/ 安装符合 Ubuntu 架构的 deb 包。本项目以 Quarto 1.11.9 构建。运行 quarto preview 即可边改边看。示例代码只展示，不会执行。编辑 qmd 源文件，_site 里的文件会被覆盖。

- index.qmd 里修改姓名和自我介绍。_quarto.yml 里修改网站名、导航和页脚署名。
- styles.css 控制颜色、卡片、字体和间距。
- blog.qmd 自动汇总 posts 下的文章。新文章可复制 posts/profile 文件夹，改成英文短名称，再编辑 index.qmd 的标题、日期、简介、标签、封面和正文。换图时同时更新 image 和正文中的图片路径。无需封面时删除这两处引用。
- 在 notes 下新增章节，在 _quarto.yml 的 sidebar 和 notes/index.qmd 中添加链接。示例已演示如何直接链接到博客。
- 正文用 Markdown，行内公式写 $x$，独立公式写 $$x^2$$。模板将公式转换为 MathML，无需在线加载数学脚本。复杂宏请先检查预览。示例图片是 SVG，修改代码不会自动更新插图。
- 草稿可在文件开头两条 --- 之间单独加一行 draft: true。请将保密资料放在项目以外。

## 发布

正式上线请按 README.md 操作。_site 供本地预览，_publish 是 build.py 从指定提交生成的发布目录。

## 个人主页

首页网格图是解析函数示意图，不代表仿真输出。assets/field.svg 可替换，assets/mark.svg 是网站图标。首页的姓名、简介与按钮位于 index.qmd，主色位于 styles.css 顶部。修改姓名时也请检查 _quarto.yml 的 page-footer。

如果旧版有修改，先保留原目录，在本版中合并自己新增的 posts 子目录和 notes 章节。对同名文件先比较内容再合并，尤其是 notes/index.qmd 和 _quarto.yml。运行 quarto render 后检查页面。

## 个人栏与写作

- 在 assets 下放入方形头像 photo.jpg，把 index.qmd 里的 assets/avatar.svg 改成 assets/photo.jpg，并将替代文字改为自己的名字。个人栏在宽度超过 800 像素时吸顶，手机端随页面滚动。
- 首页默认列出最近八篇文章，修改 index.qmd 的 max-items 可以调整数量。技术博客页保留分类和双列卡片。
- 在 notes/at2.qmd 中查看公式示例。在独立公式结束的 $$ 后加一个空格和 {#eq-name}，正文用 @eq-name 引用。在 posts/profile/index.qmd 中查看图片示例。写作时使用 ![图注](image.png){#fig-demo}，正文用 @fig-demo 引用。每个标签在同一篇文章中须唯一。

## V0.4 学术写作

在项目根目录执行以下命令。创建脚本只用 Python 标准库，遇到同名目录会退出，不会覆盖原稿。

    python3 new_post.py bfgs-notes "整体式求解中的 BFGS"
    quarto preview

编辑 posts/bfgs-notes/index.qmd。预览时可直接访问预览地址下的 /posts/bfgs-notes/ 。完成后执行 python3 ready.py bfgs-notes，再运行 quarto render。检查 _site/index.html、技术博客列表和生成的文件，确认可公开后再部署。草稿标志不能保护源文件或其他公开附件。

- 自定义新文默认内容请改 _templates/article.qmd，保留 TITLE 与 DATE 占位符。也可直接在 posts 下手工新建目录及 index.qmd。
- 用 Zotero 等导出 BibTeX，合并到根目录 references.bib。引用键须唯一，正文可用 @miehe2010 或 [@miehe2010]。仅被引用的条目会进入本文参考文献。模板里的示例请换成当前文章实际用到的文献。
- 完整示范在 posts/at2-fem/index.qmd。查找 #def-、#prp-、.proof、#eq-、#tbl- 和 #fig- 即可定位定义、命题、证明、公式、表格和并排子图。MOOSE 代码用 ini 近似高亮。站点不执行文中代码。
- 验证示例时在 posts/at2-fem 下运行 g++ -std=c++17 check.cpp -o /tmp/at2-check 和 /tmp/at2-check。运行 python3 plot.py 会重新生成三张 SVG 和 results.csv，依赖 NumPy、Matplotlib。修改参数后请同步更新文章中的静态表格和正文。profile.i 是无量纲静态测试，未在 MOOSE 上运行。
- 用浏览器打印，选择 A4，关闭浏览器页眉页脚，开启背景图形，即可另存 PDF。附件请在 posts/at2-fem 或网页中打开。
