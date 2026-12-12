# AGENTS.md — cn-skywalker.github.io 强制规则

## 发帖格式
- 文件名 `_posts/YYYY-MM-DD-中文标题.md`；front matter 不写 layout，必须带 `permalink: /posts/<年>/<日>/<英文slug>/`，`tags:`/`categories:` 用 YAML 列表。
- `categories` 只填 `_data/blog_categories.yml` 中的一个 `name`（四类取一），否则列表里不显示分类徽章。系列文章另加 `series: <系列名>`、`series_no: <序号>`、`short: <短标题>`。改了地址的旧文章用 `redirect_from:` 保留跳转。
- 论文/成果页放 `_publications/`（`collection: publications`，正文为英文摘要）。

## 数学公式（kramdown + MathJax v3，违反必坏）
- 行内公式一律 `$$...$$`，禁止 `$...$`（kramdown 会吃掉 `\{` `\}` `\|` 的反斜杠，并把 `}` 后的 `_` 配对成 `<em>`）。
- 行内公式内禁止裸竖线 `|`（会触发表格解析），用 `\lvert/\rvert/\lVert/\rVert`；行间块公式内 `|` 不受限。
- 数学环境内禁止中文；翻译/整理时公式 LaTeX 逐字符保留，`\tag{n}` 原样，禁止重推编号。
- 推送后抽查线上正文：`<em>`、`<table>` 应为 0（无 JS 抓取看到原始 LaTeX 属正常，不是故障）。

## 提交与推送
- 提交信息：`博客:新增…`、`博客:更新…`、`学术报告:新增…`、`论文成果:新增…`、`配置:…`（中文冒号，无空格）。
- 推送前先 `git pull --rebase`（多机推送被拒属常态）。

## Python 与 OCR
- 本仓库 Python 脚本用 conda sci 环境：`D:/miniconda3/envs/sci/python.exe`。
- 含反斜杠字面量的 Python 代码必须先用 Write 写成 .py 文件再执行，禁止 bash heredoc 内联（会吃一层反斜杠，`\r` 变回车符）。
- 论文/图片 OCR 一律用 glm-ocr skill（`~/.zcode/skills/glm-ocr`，纯标准库，key 读环境变量 `ZHIPU_API_KEY`）。

## 博客页面结构（2026-12 改版）
- 入口 `/posts/`（`_pages/posts/index.html`，布局 `_layouts/blog.html`）；四个分类页 `/posts/<slug>/`（`_pages/posts/<slug>.html`）。旧的 `/year-archive/`、`/categories/`、`/tags/` 自动跳转到 `/posts/`。
- 列表页的标签与搜索筛选由 `assets/js/blog/posts.js` 完成；标签链接形如 `/posts/#tag=<标签>`。无脚本时显示完整列表。
- 样式：`_sass/layout/_blog.scss`（列表页）、`_article.scss`（文章页）、`_blog_shared.scss`（分类徽章、标签胶囊、序号圆点）。分类配色是 `_sass/theme/_default_light.scss`、`_default_dark.scss` 里的 `--blog-cat-<a-d>-fg/bg`。新增或调整分类时，数据文件、配色变量、`.blog-cat--<key>` 三处一起改。
- 站点地图 `/sitemap/`（`_pages/sitemap.html`）：栏目列表是手工维护的，新增栏目页时在里面加一行；文章、论文、专利、报告的条目由站点数据自动生成。
- 文章正文里从行首开始的 HTML 块（如 `<details>`），其内部分段和块级 Markdown 不解析，段落会连在一起（线上如此）。需要块内分段时在开标签上写 `markdown="1"`，这会改变块内公式的处理方式，改后须推送抽查。

## 本机预览（改模板后先本地看效果，再推送）
- 本机没有 Ruby，也不能用 Docker 构建镜像；用 conda 环境 `jekyll` 里的预览脚本代替：
  `D:/miniconda3/envs/jekyll/python.exe scripts/preview_site.py`（整站渲染到 `%TEMP%/blog-redesign/_site`），加 `--serve --port 4100` 后在浏览器打开 http://127.0.0.1:4100/ ；`--lint <文件…>` 只查 Liquid 语法，`--sass` 只编译样式。
- 页面里的样式表和脚本地址取自站点地址 `url`。加 `--serve` 时脚本自动让页面改从本地服务器加载，所以本地看到的是新编译的样式；只渲染不加 `--serve` 时地址仍是线上的，打开渲染结果看到的是线上旧样式。需要指定别的地址时用 `--url <地址>`。
- 该环境只装了 python-liquid、libsass、PyYAML（另用 PATH 上的 pandoc 转换正文），与写作无关的脚本仍用 sci 环境；装包前先征得同意，且只用 pip。
- 预览与线上的差别：正文由 pandoc 转换，行内公式会独占一行，代码无高亮，`{: .notice }` 不生效。预览通过不等于线上通过，最终以推送后的线上页面为准。
- 预览用的 Liquid 是 Python 实现，比线上宽松。2026-12 改版推送时，`where_exp` 里的 `and` 预览没有查出，线上构建失败。推送后到仓库的 Actions 页面确认 “pages build and deployment” 成功；构建失败时不会有新的部署记录，完整日志需要仓库管理权限才能查看。
- 模板写法按线上环境（Jekyll 3.10 / Liquid 4）的保守写法：不用 `{% liquid %}`、`{% render %}`、`{% echo %}`，不用 `push/pop/shift/unshift/concat` 过滤器；筛选用 `where_exp`，不用 `where`。`where_exp` 的表达式只能是一个比较，不能写 `and`、`or`（多个条件就连用两次筛选）；条件里不能用 `%` 取余，要用 `modulo` 过滤器。这两条预览脚本会检查。
- 已在线上环境逐个验证可用：`where_exp` 里用 `==`、`!=`、`contains`、下标（如 `p.categories[0]`）和不带比较符的表达式；`group_by_exp`；`sort: "属性"`；`modulo`、`ceil`、`truncate`、`strip`、`url_encode`；`slice` 用负数位置；`{% break %}`、`{% continue %}`。
