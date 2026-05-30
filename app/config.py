import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-key-change-in-production")
    CONTENT_DIR = os.environ.get(
        "CONTENT_DIR",
        os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content"),
    )
    BLOG_DIR = os.path.join(CONTENT_DIR, "blog")
    PROJECTS_FILE = os.path.join(CONTENT_DIR, "projects.yaml")
    RESUME_FILE = os.path.join(CONTENT_DIR, "resume.md")
    POSTS_PER_PAGE = int(os.environ.get("POSTS_PER_PAGE", "5"))
    SITE_NAME = os.environ.get("SITE_NAME", "My Blog")
    SITE_DESCRIPTION = os.environ.get("SITE_DESCRIPTION", "A minimalist personal blog")
    SITE_URL = os.environ.get("SITE_URL", "http://localhost:5000")
    SITE_AUTHOR = os.environ.get("SITE_AUTHOR", "")
    GITHUB_USERNAME = os.environ.get("GITHUB_USERNAME", "")
