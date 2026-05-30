from unittest.mock import patch


class TestRoutes:
    def test_homepage(self, client):
        response = client.get("/")
        assert response.status_code == 200
        assert b"My Blog" in response.data

    def test_blog_list(self, client_with_content):
        response = client_with_content.get("/blog/")
        assert response.status_code == 200
        assert b"Test Post" in response.data

    def test_blog_post(self, client_with_content):
        response = client_with_content.get("/blog/test-post-1")
        assert response.status_code == 200
        assert b"Test Post One" in response.data

    def test_blog_post_not_found(self, client_with_content):
        response = client_with_content.get("/blog/nonexistent")
        assert response.status_code == 404

    def test_blog_search(self, client_with_content):
        response = client_with_content.get("/blog/?q=python")
        assert response.status_code == 200

    def test_blog_tag_filter(self, client_with_content):
        response = client_with_content.get("/blog/?tag=python")
        assert response.status_code == 200

    def test_blog_pagination(self, client_with_content):
        response = client_with_content.get("/blog/?page=1")
        assert response.status_code == 200

    @patch("app.routes.projects.fetch_github_repos")
    def test_projects_page(self, mock_fetch, client_with_content):
        mock_fetch.return_value = [
            {"name": "test-project", "description": "A test", "url": "https://github.com/test", "tags": ["python"], "language": "Python", "stars": 0, "forks": 0, "updated_at": "2026-05-30"}
        ]
        response = client_with_content.get("/projects/")
        assert response.status_code == 200
        assert b"test-project" in response.data

    def test_resume_page(self, client_with_content):
        response = client_with_content.get("/resume/")
        assert response.status_code == 200
        assert b"Resume" in response.data

    def test_rss_feed(self, client_with_content):
        response = client_with_content.get("/blog/feed.xml")
        assert response.status_code == 200
        assert b"rss" in response.data.lower()

    def test_404_page(self, client):
        response = client.get("/nonexistent-page")
        assert response.status_code == 404
