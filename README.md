# <:3 )~ Blog

一个极简主义个人博客，基于 Python 和 Flask 构建，灵感来自 [BearBlog](https://bearblog.dev) 的设计哲学。

无追踪器。无 JavaScript。无冗余。只有文字。

## 功能

- **首页** - 个人介绍与导航
- **博客** - Markdown 驱动的文章，支持标签、搜索、分页和 RSS 订阅
- **项目** - 通过 GitHub API 自动同步
- **简历** - Markdown 渲染的专业页面
- **深色主题** - 等宽字体、极简 CSS、响应式设计
- **SEO 优化** - Meta 标签和 Open Graph 支持
- **代码高亮** - 基于 Pygments 的语法高亮

## 技术栈

- Python 3.14 + Flask
- Markdown + Frontmatter
- 纯 CSS（无框架、无 JS）
- GitHub API 项目列表

## 快速开始

```bash
# 安装依赖
pip install -r requirements.txt

# 开发服务器
python run.py

# 生产服务器
python serve.py
```

访问 http://127.0.0.1:5000

## 添加内容

### 新建博客文章

在 `content/blog/` 目录下创建 `.md` 文件：

```markdown
---
title: "文章标题"
date: 2026-05-30
tags: [标签1, 标签2]
summary: "简要描述"
---

正文内容...
```

### 项目展示

项目通过 GitHub API 自动获取，在 `app/config.py` 中配置用户名。

### 简历

编辑 `content/resume.md`，使用标准 Markdown 格式。

## 项目结构

```
mouse-blog/
├── app/
│   ├── config.py
│   ├── routes/
│   ├── services/
│   ├── templates/
│   └── static/
├── content/
│   ├── blog/
│   ├── projects.yaml
│   └── resume.md
├── tests/
├── requirements.txt
├── run.py
└── serve.py
```

## 许可证

MIT
