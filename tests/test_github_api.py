from unittest.mock import patch
from app.services.github_api import fetch_github_repos, _GITHUB_CACHE


class TestGitHubApi:
    def setup_method(self):
        _GITHUB_CACHE["data"] = None
        _GITHUB_CACHE["timestamp"] = 0

    @patch("app.services.github_api.urllib.request.urlopen")
    def test_fetch_repos(self, mock_urlopen):
        mock_resp = type("Resp", (), {
            "read": lambda self: b'[{"name":"test-repo","html_url":"https://github.com/user/test-repo","description":"A test repo","language":"Python","topics":["web"],"fork":false,"stargazers_count":5,"forks_count":1,"updated_at":"2026-05-30T00:00:00Z"}]',
            "__enter__": lambda self: self,
            "__exit__": lambda self, *a: None,
        })()
        mock_urlopen.return_value = mock_resp

        projects = fetch_github_repos("user", cache_ttl=0)
        assert len(projects) == 1
        assert projects[0]["name"] == "test-repo"
        assert projects[0]["language"] == "Python"
        assert projects[0]["stars"] == 5
        assert "Python" in projects[0]["tags"]
        assert "web" in projects[0]["tags"]

    @patch("app.services.github_api.urllib.request.urlopen")
    def test_exclude_forks(self, mock_urlopen):
        mock_resp = type("Resp", (), {
            "read": lambda self: b'[{"name":"forked","html_url":"","description":"","language":"","topics":[],"fork":true,"stargazers_count":0,"forks_count":0,"updated_at":"2026-05-30T00:00:00Z"},{"name":"original","html_url":"","description":"","language":"Python","topics":[],"fork":false,"stargazers_count":0,"forks_count":0,"updated_at":"2026-05-30T00:00:00Z"}]',
            "__enter__": lambda self: self,
            "__exit__": lambda self, *a: None,
        })()
        mock_urlopen.return_value = mock_resp

        projects = fetch_github_repos("user", cache_ttl=0)
        assert len(projects) == 1
        assert projects[0]["name"] == "original"

    @patch("app.services.github_api.urllib.request.urlopen")
    def test_caching(self, mock_urlopen):
        mock_resp = type("Resp", (), {
            "read": lambda self: b'[{"name":"cached","html_url":"","description":"","language":"Python","topics":[],"fork":false,"stargazers_count":0,"forks_count":0,"updated_at":"2026-05-30T00:00:00Z"}]',
            "__enter__": lambda self: self,
            "__exit__": lambda self, *a: None,
        })()
        mock_urlopen.return_value = mock_resp

        fetch_github_repos("user", cache_ttl=3600)
        fetch_github_repos("user", cache_ttl=3600)
        assert mock_urlopen.call_count == 1

    @patch("app.services.github_api.urllib.request.urlopen", side_effect=Exception("network error"))
    def test_network_error_returns_empty(self, mock_urlopen):
        projects = fetch_github_repos("user", cache_ttl=0)
        assert projects == []

    @patch("app.services.github_api.urllib.request.urlopen", side_effect=Exception("fail"))
    def test_network_error_returns_cached_data(self, mock_urlopen):
        _GITHUB_CACHE["data"] = [{"name": "cached-project"}]
        _GITHUB_CACHE["timestamp"] = 9999999999

        projects = fetch_github_repos("user", cache_ttl=0)
        assert len(projects) == 1
        assert projects[0]["name"] == "cached-project"

    def test_empty_username(self):
        projects = fetch_github_repos("")
        assert projects == []
