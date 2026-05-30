import os
import tempfile
import shutil

from app.services.content_loader import (
    Post,
    Project,
    load_posts,
    load_post_by_slug,
    load_projects,
    load_resume,
    get_all_tags,
    search_posts,
    paginate,
)


class TestPost:
    def test_post_creation(self):
        post = Post(
            slug="test-post",
            title="Test Post",
            date="2026-05-30",
            tags=["python"],
            summary="A test",
            content_html="<p>Test</p>",
            raw_content="Test",
        )
        assert post.slug == "test-post"
        assert post.title == "Test Post"
        assert post.tags == ["python"]

    def test_post_repr(self):
        post = Post(slug="test", title="", date="", tags=[], summary="", content_html="", raw_content="")
        assert "test" in repr(post)


class TestProject:
    def test_project_creation(self):
        project = Project(name="myproj", description="desc", url="http://example.com", tags=["python"])
        assert project.name == "myproj"
        assert project.url == "http://example.com"

    def test_project_defaults(self):
        project = Project(name="myproj")
        assert project.description == ""
        assert project.url == ""
        assert project.tags == []
        assert project.featured is False

    def test_project_repr(self):
        project = Project(name="myproj")
        assert "myproj" in repr(project)


class TestLoadPosts:
    def test_load_posts_from_directory(self, temp_content_dir):
        blog_dir = os.path.join(temp_content_dir, "blog")
        posts = load_posts(blog_dir)
        assert len(posts) == 3

    def test_posts_sorted_by_date_descending(self, temp_content_dir):
        blog_dir = os.path.join(temp_content_dir, "blog")
        posts = load_posts(blog_dir)
        assert posts[0].title == "Test Post Three"
        assert posts[2].title == "Test Post One"

    def test_post_has_correct_attributes(self, temp_content_dir):
        blog_dir = os.path.join(temp_content_dir, "blog")
        posts = load_posts(blog_dir)
        post = posts[0]
        assert post.slug == "test-post-3"
        assert post.title == "Test Post Three"
        assert post.tags == ["flask", "web"]
        assert post.summary == "Summary for Test Post Three"
        assert "<h1" in post.content_html

    def test_load_posts_empty_directory(self):
        tmpdir = tempfile.mkdtemp()
        blog_dir = os.path.join(tmpdir, "blog")
        os.makedirs(blog_dir)
        posts = load_posts(blog_dir)
        assert posts == []
        shutil.rmtree(tmpdir)

    def test_load_posts_nonexistent_directory(self):
        posts = load_posts("/nonexistent/path")
        assert posts == []


class TestLoadPostBySlug:
    def test_load_existing_post(self, temp_content_dir):
        blog_dir = os.path.join(temp_content_dir, "blog")
        post = load_post_by_slug(blog_dir, "test-post-1")
        assert post is not None
        assert post.title == "Test Post One"

    def test_load_nonexistent_post(self, temp_content_dir):
        blog_dir = os.path.join(temp_content_dir, "blog")
        post = load_post_by_slug(blog_dir, "nonexistent")
        assert post is None


class TestLoadProjects:
    def test_load_projects(self, temp_content_dir):
        projects_file = os.path.join(temp_content_dir, "projects.yaml")
        projects = load_projects(projects_file)
        assert len(projects) == 1
        assert projects[0].name == "test-project"
        assert projects[0].featured is True

    def test_load_projects_nonexistent_file(self):
        projects = load_projects("/nonexistent/projects.yaml")
        assert projects == []

    def test_load_projects_empty_file(self):
        tmpdir = tempfile.mkdtemp()
        filepath = os.path.join(tmpdir, "projects.yaml")
        with open(filepath, "w") as f:
            f.write("")
        projects = load_projects(filepath)
        assert projects == []
        shutil.rmtree(tmpdir)


class TestLoadResume:
    def test_load_resume(self, temp_content_dir):
        resume_file = os.path.join(temp_content_dir, "resume.md")
        content = load_resume(resume_file)
        assert "<h1" in content
        assert "Resume" in content

    def test_load_resume_nonexistent_file(self):
        content = load_resume("/nonexistent/resume.md")
        assert content == ""


class TestGetAllTags:
    def test_get_all_tags(self):
        posts = [
            Post("a", "", "", ["python", "flask"], "", "", ""),
            Post("b", "", "", ["python"], "", "", ""),
            Post("c", "", "", ["flask", "web"], "", "", ""),
        ]
        tags = get_all_tags(posts)
        assert tags["python"] == 2
        assert tags["flask"] == 2
        assert tags["web"] == 1

    def test_get_all_tags_empty(self):
        tags = get_all_tags([])
        assert tags == {}


class TestSearchPosts:
    def test_search_by_title(self):
        posts = [
            Post("a", "Python Flask", "", [], "", "", "some content"),
            Post("b", "JavaScript Guide", "", [], "", "", "other content"),
        ]
        results = search_posts(posts, "Python")
        assert len(results) == 1
        assert results[0].slug == "a"

    def test_search_by_content(self):
        posts = [
            Post("a", "Title", "", [], "", "", "python is great"),
            Post("b", "Title", "", [], "", "", "java is cool"),
        ]
        results = search_posts(posts, "python")
        assert len(results) == 1
        assert results[0].slug == "a"

    def test_search_empty_query(self):
        posts = [Post("a", "", "", [], "", "", "")]
        results = search_posts(posts, "")
        assert len(results) == 1

    def test_search_no_results(self):
        posts = [Post("a", "Hello", "", [], "", "", "World")]
        results = search_posts(posts, "nonexistent")
        assert results == []


class TestPaginate:
    def test_paginate_first_page(self):
        items = list(range(10))
        result = paginate(items, 1, 3)
        assert result["posts"] == [0, 1, 2]
        assert result["page"] == 1
        assert result["total_pages"] == 4
        assert result["has_prev"] is False
        assert result["has_next"] is True

    def test_paginate_last_page(self):
        items = list(range(10))
        result = paginate(items, 4, 3)
        assert result["posts"] == [9]
        assert result["has_prev"] is True
        assert result["has_next"] is False

    def test_paginate_single_page(self):
        items = list(range(2))
        result = paginate(items, 1, 5)
        assert result["total_pages"] == 1
        assert result["has_prev"] is False
        assert result["has_next"] is False

    def test_paginate_empty_list(self):
        result = paginate([], 1, 5)
        assert result["total_pages"] == 1
        assert result["posts"] == []

    def test_paginate_page_out_of_range(self):
        items = list(range(5))
        result = paginate(items, 100, 3)
        assert result["page"] == 2
