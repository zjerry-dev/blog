# Jerry 的技术笔记

个人博客，纯静态 HTML/CSS，无需 Node 或任何构建工具，直接打开 `index.html` 即可预览。

## 目录结构

```
blog/
├── index.html          首页（简介 / 文章列表 / 项目）
├── about.html          关于页
├── assets/style.css    全站样式
├── build/gen.py        页面生成器（改内容后重跑）
└── posts/              文章页（生成产物）
```

## 怎么加一篇文章

1. 打开 `build/gen.py`
2. 在 `POSTS` 列表里照现有格式添加一项（`slug / title / date / tags / summary / body`）
3. 把顶部开关改为 `SHOW_POSTS = True`
4. 运行：

```bash
python build/gen.py
```

5. 会生成 `posts/<slug>.html`，首页自动出现卡片

## 本地预览

```bash
python -m http.server 8091 --directory .
```

然后访问 <http://127.0.0.1:8091/>。

## 部署到 GitHub Pages

```bash
git add .
git commit -m "init blog"
git branch -M main
git remote add origin https://github.com/<你的用户名>/blog.git
git push -u origin main
```

推送后在仓库 **Settings → Pages**：

- Source 选 `Deploy from a branch`
- Branch 选 `main` / 目录选 `/ (root)`
- 保存，等 1~2 分钟

访问地址：`https://<你的用户名>.github.io/blog/`

> 如果要绑定自己的域名，在 Pages 里填 Custom domain，并在域名服务商加一条 CNAME 记录。

## 说明

- 站点不依赖任何 CDN 或第三方 JS，离线可看
- 文章内容与代码示例均为个人整理，用于学习记录
