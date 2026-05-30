from datetime import timezone

from flask import Blueprint, render_template, current_app, request, url_for

from app.services.content_loader import (
    load_posts,
    load_post_by_slug,
    get_all_tags,
    search_posts,
    paginate,
)
from app.services.seo import generate_meta, generate_post_meta, generate_og_tags
from feedgen.feed import FeedGenerator

blog_bp = Blueprint("blog", __name__)


@blog_bp.route("/")
def list_posts():
    page = request.args.get("page", 1, type=int)
    query = request.args.get("q", "")
    tag = request.args.get("tag", "")

    all_posts = load_posts(current_app.config["BLOG_DIR"])
    posts = all_posts

    if tag:
        posts = [p for p in posts if tag in p.tags]

    if query:
        posts = search_posts(posts, query)

    pagination = paginate(posts, page, current_app.config["POSTS_PER_PAGE"])
    all_tags = get_all_tags(all_posts)

    meta = generate_meta(
        title=f"Blog - {current_app.config['SITE_NAME']}",
        description="Blog posts",
        url=f"{current_app.config['SITE_URL']}/blog",
    )

    return render_template(
        "blog/list.html",
        pagination=pagination,
        tags=all_tags,
        meta=meta,
        query=query,
        active_tag=tag,
    )


@blog_bp.route("/<slug>")
def show_post(slug):
    post = load_post_by_slug(current_app.config["BLOG_DIR"], slug)
    if post is None:
        meta = generate_meta(
            title="404 - Not Found",
            description="Page not found",
            url=f"{current_app.config['SITE_URL']}/blog/{slug}",
        )
        return render_template("404.html", meta=meta), 404

    meta = generate_post_meta(post, current_app.config["SITE_URL"], current_app.config["SITE_NAME"])
    og_tags = generate_og_tags(meta)

    return render_template("blog/post.html", post=post, meta=meta, og_tags=og_tags)


@blog_bp.route("/feed.xml")
def rss_feed():
    posts = load_posts(current_app.config["BLOG_DIR"])
    fg = FeedGenerator()
    fg.title(current_app.config["SITE_NAME"])
    fg.description(current_app.config["SITE_DESCRIPTION"])
    fg.link(href=current_app.config["SITE_URL"])

    for post in posts[:10]:
        fe = fg.add_entry()
        fe.title(post.title)
        fe.link(href=f"{current_app.config['SITE_URL']}/blog/{post.slug}")
        fe.description(post.summary or post.title)
        fe.published(post.date.replace(tzinfo=timezone.utc))

    return fg.rss_str(), 200, {"Content-Type": "application/xml"}
