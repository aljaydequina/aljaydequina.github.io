"""Exports the site as plain HTML into dist/ so it works without running Python.

    python build.py

Every link is made relative, so dist/ works anywhere: VS Code Live Server,
double-clicking index.html, GitHub Pages (any repo name), Netlify, or Vercel.

GitHub data is fetched once at build time, so rebuild to refresh it.
Run this again after every change to content.py.
"""
import os
import re
import shutil

import content
from app import app

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")

# href="/..." / src="/..." / data="/..." — site-absolute URLs, not "//cdn..." ones
ABSOLUTE_URL = re.compile(r'\b(href|src|data)="(/(?!/)[^"]*)"')


def relativize(html, out_path):
    """Rewrite site-absolute URLs so they work from where this page sits in dist/."""
    up = "../" * out_path.count("/")

    def fix(m):
        path, hash_, frag = m.group(2).partition("#")
        if path.endswith("/"):
            path += "index.html"     # folders need an explicit file when opened from disk
        return f'{m.group(1)}="{up}{path.lstrip("/")}{hash_}{frag}"'

    return ABSOLUTE_URL.sub(fix, html)


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    pages = {"/": "index.html", "/404-page": "404.html"}
    for name in ("resume", "requirements", "achievements"):
        if name == "resume" and not content.CV.get("on_website", True):
            continue
        pages[f"/{name}/"] = f"{name}/index.html"
    for p in content.PROJECTS:
        pages[f"/projects/{p['slug']}/"] = f"projects/{p['slug']}/index.html"

    client = app.test_client()
    for path, out in pages.items():
        resp = client.get(path)
        if resp.status_code not in (200, 404):
            raise SystemExit(f"{path} returned {resp.status_code}")
        target = os.path.join(OUT, out)
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(relativize(resp.get_data(as_text=True), out))
        print("wrote", out)

    shutil.copytree(app.static_folder, os.path.join(OUT, "static"))
    open(os.path.join(OUT, ".nojekyll"), "w").close()  # lets GitHub Pages serve every file as-is
    print("done ->", OUT)


if __name__ == "__main__":
    main()
