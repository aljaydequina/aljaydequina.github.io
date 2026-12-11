"""Fetches public profile and repo data from the GitHub REST API (a token is optional).

Results are cached for an hour so the site stays under GitHub's limit of
60 unauthenticated requests per hour. If the GITHUB_TOKEN environment variable is
set (GitHub Actions sets it), requests use it and get a higher limit.
If GitHub can't be reached, the section falls back to just showing a link to the profile.
"""
import json
import os
import time
import urllib.error
import urllib.request

API = "https://api.github.com"
CACHE_SECONDS = 3600
_cache = {}

# Soft colors for the language bar; anything not listed cycles through the fallbacks.
LANG_COLORS = {
    "Python": "#6f8fb5", "JavaScript": "#d8b864", "TypeScript": "#7b9cc4",
    "HTML": "#d08c74", "CSS": "#9c8fc0", "Dart": "#6fa89a", "Java": "#b59472",
    "PHP": "#8c93b8", "C#": "#7fa37a", "C++": "#c4889c", "Kotlin": "#a58fc4",
    "Jupyter Notebook": "#d6a272",
}
FALLBACK_COLORS = ["#8aa69a", "#a3a0c4", "#c9a98a", "#8fa8bf", "#c49aa4"]


def _get(path):
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "portfolio-site"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(API + path, headers=headers)
    with urllib.request.urlopen(req, timeout=6) as resp:
        return json.load(resp)


def fetch(username, pinned=(), limit=6):
    """Return {"user", "repos", "languages"} for a username, or None on failure."""
    if not username or username.startswith("["):
        return None
    hit = _cache.get(username)
    if hit and time.time() - hit[0] < CACHE_SECONDS:
        return hit[1]

    try:
        user = _get(f"/users/{username}")
        repos = _get(f"/users/{username}/repos?per_page=100&sort=pushed")
    except (urllib.error.URLError, TimeoutError, ValueError):
        return hit[1] if hit else None

    own = [r for r in repos if not r.get("fork") and not r.get("archived")]

    # Pinned repos first (in the order given), then the most recently pushed.
    order = {name.lower(): i for i, name in enumerate(pinned)}
    picked = sorted((r for r in own if r["name"].lower() in order), key=lambda r: order[r["name"].lower()])
    rest = sorted((r for r in own if r["name"].lower() not in order),
                  key=lambda r: r["pushed_at"] or "", reverse=True)
    shown = (picked + rest)[:limit]

    counts = {}
    for r in own:
        if r.get("language"):
            counts[r["language"]] = counts.get(r["language"], 0) + 1
    total = sum(counts.values()) or 1
    languages = []
    for i, (lang, n) in enumerate(sorted(counts.items(), key=lambda kv: -kv[1])[:6]):
        languages.append({
            "name": lang,
            "count": n,
            "pct": round(n * 100 / total, 1),
            "color": LANG_COLORS.get(lang, FALLBACK_COLORS[i % len(FALLBACK_COLORS)]),
        })

    data = {
        "user": {
            "login": user["login"],
            "name": user.get("name") or user["login"],
            "avatar": user.get("avatar_url"),
            "bio": user.get("bio"),
            "url": user["html_url"],
            "public_repos": user.get("public_repos", 0),
            "followers": user.get("followers", 0),
            "following": user.get("following", 0),
        },
        "repos": [{
            "name": r["name"],
            "url": r["html_url"],
            "description": r.get("description"),
            "language": r.get("language"),
            "color": LANG_COLORS.get(r.get("language"), "#6c665b"),
            "stars": r.get("stargazers_count", 0),
            "forks": r.get("forks_count", 0),
            "updated": (r.get("pushed_at") or "")[:10],
            "homepage": r.get("homepage") or None,
        } for r in shown],
        "languages": languages,
        "repo_count": len(own),
    }
    _cache[username] = (time.time(), data)
    return data
