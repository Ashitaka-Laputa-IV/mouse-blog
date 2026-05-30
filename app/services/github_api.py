import urllib.request
import json
import os
import time


_GITHUB_CACHE = {"data": None, "timestamp": 0}
_CACHE_TTL = 3600


def fetch_github_repos(username, exclude_forks=True, cache_ttl=_CACHE_TTL):
    if not username:
        return []

    now = time.time()
    if _GITHUB_CACHE["data"] is not None and (now - _GITHUB_CACHE["timestamp"]) < cache_ttl:
        return _GITHUB_CACHE["data"]

    url = f"https://api.github.com/users/{username}/repos?sort=updated&per_page=100"
    headers = {
        "Accept": "application/vnd.github.v3+json",
        "User-Agent": "mouse-blog",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"token {token}"

    req = urllib.request.Request(url, headers=headers)

    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            repos = json.loads(resp.read().decode("utf-8"))
    except Exception:
        return _GITHUB_CACHE["data"] or []

    if exclude_forks:
        repos = [r for r in repos if not r.get("fork", False)]

    projects = []
    for repo in repos:
        language = repo.get("language") or ""
        topics = repo.get("topics", [])
        tags = [language] + topics if language else topics
        tags = [t for t in tags if t]

        projects.append({
            "name": repo["name"],
            "description": repo.get("description") or "",
            "url": repo["html_url"],
            "tags": tags,
            "language": language,
            "stars": repo.get("stargazers_count", 0),
            "forks": repo.get("forks_count", 0),
            "updated_at": repo.get("updated_at", "")[:10],
        })

    projects.sort(key=lambda p: p["updated_at"], reverse=True)

    _GITHUB_CACHE["data"] = projects
    _GITHUB_CACHE["timestamp"] = now
    return projects
