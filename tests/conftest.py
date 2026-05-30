import os
import tempfile
import shutil

import pytest

from app import create_app
from app.config import Config


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test-secret-key"
    GITHUB_USERNAME = "test-user"


@pytest.fixture
def app():
    app = create_app(TestConfig)
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def temp_content_dir():
    tmpdir = tempfile.mkdtemp()
    blog_dir = os.path.join(tmpdir, "blog")
    os.makedirs(blog_dir)

    for i, (slug, title, date, tags) in enumerate([
        ("test-post-1", "Test Post One", "2026-05-28", ["python", "flask"]),
        ("test-post-2", "Test Post Two", "2026-05-29", ["python"]),
        ("test-post-3", "Test Post Three", "2026-05-30", ["flask", "web"]),
    ]):
        filepath = os.path.join(blog_dir, f"{slug}.md")
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(f"---\ntitle: \"{title}\"\ndate: {date}\ntags: {tags}\nsummary: \"Summary for {title}\"\n---\n\n# {title}\n\nContent of {title}.\n")

    projects_file = os.path.join(tmpdir, "projects.yaml")
    with open(projects_file, "w", encoding="utf-8") as f:
        f.write("projects:\n")
        f.write("  - name: test-project\n")
        f.write("    description: A test project\n")
        f.write("    url: https://github.com/test/test\n")
        f.write("    tags: [python]\n")
        f.write("    featured: true\n")

    resume_file = os.path.join(tmpdir, "resume.md")
    with open(resume_file, "w", encoding="utf-8") as f:
        f.write("---\n---\n\n# Resume\n\n## Experience\n\nTest experience.\n")

    yield tmpdir
    shutil.rmtree(tmpdir)


@pytest.fixture
def app_with_content(temp_content_dir):
    class ContentConfig(TestConfig):
        BLOG_DIR = os.path.join(temp_content_dir, "blog")
        PROJECTS_FILE = os.path.join(temp_content_dir, "projects.yaml")
        RESUME_FILE = os.path.join(temp_content_dir, "resume.md")

    app = create_app(ContentConfig)
    yield app


@pytest.fixture
def client_with_content(app_with_content):
    return app_with_content.test_client()
