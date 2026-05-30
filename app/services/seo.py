def generate_meta(title, description, url, author="", keywords=None):
    keywords_str = ", ".join(keywords) if keywords else ""
    return {
        "title": title,
        "description": description,
        "url": url,
        "author": author,
        "keywords": keywords_str,
    }


def generate_post_meta(post, site_url, site_name):
    title = f"{post.title} - {site_name}"
    description = post.summary or post.title
    url = f"{site_url}/blog/{post.slug}"
    keywords = post.tags if post.tags else []
    return generate_meta(
        title=title,
        description=description,
        url=url,
        author=site_name,
        keywords=keywords,
    )


def generate_og_tags(meta):
    tags = [
        f'<meta property="og:title" content="{meta["title"]}">',
        f'<meta property="og:description" content="{meta["description"]}">',
        f'<meta property="og:url" content="{meta["url"]}">',
        f'<meta property="og:type" content="article">',
    ]
    if meta.get("author"):
        tags.append(f'<meta property="og:author" content="{meta["author"]}">')
    return "\n".join(tags)
