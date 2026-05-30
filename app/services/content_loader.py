import os
import glob
from datetime import datetime

import frontmatter
import yaml

from app.services.markdown_engine import render_markdown


class Post:
    def __init__(self, slug, title, date, tags, summary, content_html, raw_content):
        self.slug = slug
        self.title = title
        self.date = date
        self.tags = tags or []
        self.summary = summary or ""
        self.content_html = content_html
        self.raw_content = raw_content

    def __repr__(self):
        return f"<Post {self.slug}>"


class Project:
    def __init__(self, name, description="", url="", tags=None, featured=False):
        self.name = name
        self.description = description or ""
        self.url = url or ""
        self.tags = tags or []
        self.featured = featured

    def __repr__(self):
        return f"<Project {self.name}>"


def _parse_post(filepath, slug):
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            post = frontmatter.load(f)
    except Exception:
        return None

    title = post.metadata.get("title", slug.replace("-", " ").title())
    date_str = post.metadata.get("date", "")
    if isinstance(date_str, datetime):
        date = date_str
    elif date_str:
        date = datetime.strptime(str(date_str), "%Y-%m-%d")
    else:
        date = datetime.fromtimestamp(os.path.getmtime(filepath))

    tags = post.metadata.get("tags", [])
    if isinstance(tags, str):
        tags = [t.strip() for t in tags.split(",")]

    summary = post.metadata.get("summary", "")
    content_html = render_markdown(post.content)
    raw_content = post.content

    return Post(
        slug=slug,
        title=title,
        date=date,
        tags=tags,
        summary=summary,
        content_html=content_html,
        raw_content=raw_content,
    )


def load_posts(blog_dir):
    posts = []
    pattern = os.path.join(blog_dir, "*.md")
    for filepath in sorted(glob.glob(pattern), reverse=True):
        slug = os.path.splitext(os.path.basename(filepath))[0]
        post = _parse_post(filepath, slug)
        if post is not None:
            posts.append(post)

    posts.sort(key=lambda p: p.date, reverse=True)
    return posts


def load_post_by_slug(blog_dir, slug):
    filepath = os.path.join(blog_dir, f"{slug}.md")
    if not os.path.exists(filepath):
        return None
    return _parse_post(filepath, slug)


def load_projects(projects_file):
    if not os.path.exists(projects_file):
        return []
    with open(projects_file, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)

    if not data or "projects" not in data:
        return []

    projects = []
    for item in data["projects"]:
        projects.append(Project(
            name=item.get("name", ""),
            description=item.get("description", ""),
            url=item.get("url", ""),
            tags=item.get("tags", []),
            featured=item.get("featured", False),
        ))
    return projects


def load_resume(resume_file):
    if not os.path.exists(resume_file):
        return ""
    with open(resume_file, "r", encoding="utf-8") as f:
        post = frontmatter.load(f)
    return render_markdown(post.content)


def get_all_tags(posts):
    tag_counts = {}
    for post in posts:
        for tag in post.tags:
            tag_counts[tag] = tag_counts.get(tag, 0) + 1
    return tag_counts


def search_posts(posts, query):
    query = query.lower().strip()
    if not query:
        return posts
    results = []
    for post in posts:
        searchable = f"{post.title} {post.summary} {post.raw_content}".lower()
        if query in searchable:
            results.append(post)
    return results


def paginate(posts, page, per_page):
    total = len(posts)
    total_pages = max(1, (total + per_page - 1) // per_page)
    page = max(1, min(page, total_pages))
    start = (page - 1) * per_page
    end = start + per_page
    return {
        "posts": posts[start:end],
        "page": page,
        "total_pages": total_pages,
        "has_prev": page > 1,
        "has_next": page < total_pages,
        "total": total,
    }
