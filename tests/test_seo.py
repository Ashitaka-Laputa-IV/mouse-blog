from app.services.seo import generate_meta, generate_post_meta, generate_og_tags


class TestGenerateMeta:
    def test_basic_meta(self):
        meta = generate_meta("Title", "Description", "http://example.com")
        assert meta["title"] == "Title"
        assert meta["description"] == "Description"
        assert meta["url"] == "http://example.com"

    def test_meta_with_keywords(self):
        meta = generate_meta("T", "D", "U", keywords=["python", "flask"])
        assert meta["keywords"] == "python, flask"

    def test_meta_without_keywords(self):
        meta = generate_meta("T", "D", "U")
        assert meta["keywords"] == ""

    def test_meta_with_author(self):
        meta = generate_meta("T", "D", "U", author="Mouse")
        assert meta["author"] == "Mouse"


class TestGeneratePostMeta:
    def test_post_meta(self):
        from app.services.content_loader import Post
        post = Post(
            slug="test",
            title="Test Post",
            date="2026-05-30",
            tags=["python"],
            summary="A summary",
            content_html="",
            raw_content="",
        )
        meta = generate_post_meta(post, "http://example.com", "MyBlog")
        assert "Test Post" in meta["title"]
        assert "MyBlog" in meta["title"]
        assert meta["url"] == "http://example.com/blog/test"
        assert "python" in meta["keywords"]

    def test_post_meta_no_tags(self):
        from app.services.content_loader import Post
        post = Post(slug="t", title="T", date="", tags=[], summary="S", content_html="", raw_content="")
        meta = generate_post_meta(post, "http://example.com", "Blog")
        assert meta["keywords"] == ""


class TestGenerateOgTags:
    def test_og_tags(self):
        meta = generate_meta("Title", "Desc", "http://example.com", author="Mouse")
        og = generate_og_tags(meta)
        assert 'og:title' in og
        assert 'og:description' in og
        assert 'og:url' in og
        assert 'og:type' in og
        assert 'og:author' in og

    def test_og_tags_without_author(self):
        meta = generate_meta("Title", "Desc", "http://example.com")
        og = generate_og_tags(meta)
        assert 'og:author' not in og
