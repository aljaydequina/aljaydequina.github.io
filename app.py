"""Portfolio site. Run:  python app.py   then open http://127.0.0.1:5000"""
import os
from datetime import date, datetime

from flask import Flask, abort, render_template, request, url_for

import content
import github

try:  # phone and references for the printed CV; this file stays on your computer
    import private
except ImportError:
    private = None

app = Flask(__name__)
FILES_DIR = os.path.join(app.static_folder, "files")

GH_USER = content.GITHUB["username"]
GH_URL = None if GH_USER.startswith("[") else f"https://github.com/{GH_USER}"


@app.url_defaults
def bust_cache(endpoint, values):
    """Add ?v=<file time> to CSS and JS links, so browsers load the new file after each deploy
    instead of a cached old one (GitHub Pages lets browsers keep files for 10 minutes)."""
    name = values.get("filename", "") if endpoint == "static" else ""
    path = os.path.join(app.static_folder, name)
    if name.endswith((".css", ".js")) and os.path.isfile(path):
        values["v"] = int(os.path.getmtime(path))


def file_url(name):
    """URL for a file in static/files/, or None if it isn't set or isn't there yet."""
    name = (name or "").removeprefix("/static/files/")   # Pages CMS saves the full public path
    if name and os.path.isfile(os.path.join(FILES_DIR, name)):
        return url_for("static", filename="files/" + name)
    return None


def resume_files():
    """Resume/CV entries whose file is actually in static/files/."""
    out = []
    for r in content.RESUME_FILES:
        url = file_url(r["file"])
        if url:
            out.append({**r, "url": url, "is_pdf": r["file"].lower().endswith(".pdf")})
    return out


def cv_on_website():
    return content.CV.get("on_website", True)


@app.context_processor
def inject_content():
    has = {
        "resume": cv_on_website() and (content.CV["show"] or bool(resume_files())),
        "requirements": bool(content.REQUIREMENTS),
        "achievements": bool(content.ACHIEVEMENTS),
    }
    # menu links for the separate pages
    nav_pages = {k: v or content.SHOW_EMPTY_PAGES for k, v in has.items()}
    if not cv_on_website():
        nav_pages["resume"] = False
    return {
        "profile": content.PROFILE,
        "contact": content.CONTACT,
        "file_url": file_url,
        "github_url": GH_URL,
        "projects_title": content.PROJECTS_TITLE,
        "has": has,
        "nav_pages": nav_pages,
        "year": date.today().year,
    }


@app.route("/")
def index():
    bg = content.BACKGROUND
    return render_template(
        "index.html",
        skills=content.SKILLS,
        background=bg if (bg["education"] or bg["experience"]) else None,
        projects=content.PROJECTS,
        gh=github.fetch(GH_USER, content.GITHUB["pinned"], content.GITHUB["limit"]),
        gh_user=GH_USER,
        splash=content.SPLASH and bool(content.PROFILE.get("initials")),
    )


def render_cv(printed=False, template="resume.html"):
    return render_template(
        template,
        files=[] if printed else resume_files(),
        cv=content.CV,
        background=content.BACKGROUND,
        skills=content.SKILLS,
        projects=content.PROJECTS,
        certificates=sorted(  # newest first, minus any the CV leaves out
            (a for a in content.ACHIEVEMENTS if a["title"] not in content.CV.get("leave_out_certificates", [])),
            key=month_key, reverse=True),
        printed=printed,
        phone=getattr(private, "PHONE", "") if printed else "",
        references=getattr(private, "REFERENCES", []) if printed else [],
    )


@app.route("/resume/")
def resume():
    if not cv_on_website():
        local_only()
    return render_cv()


def local_only():
    """Pages with phone/references: only on this computer, and never exported by build.py."""
    if private is None or request.remote_addr not in ("127.0.0.1", "::1"):
        abort(404)


@app.route("/resume/private/")
def resume_private():
    local_only()
    return render_cv(printed=True)


@app.route("/resume/ats/")
def resume_ats():
    """Plain, one-column resume that applicant tracking systems can read."""
    if not cv_on_website():
        local_only()
    return render_cv(template="resume_ats.html")


@app.route("/resume/ats/private/")
def resume_ats_private():
    local_only()
    return render_cv(printed=True, template="resume_ats.html")


def month_key(item):
    """Sort key for dates like "May 2026"; anything else sorts last."""
    try:
        return datetime.strptime(item.get("date", ""), "%b %Y")
    except ValueError:
        return datetime.min


@app.route("/requirements/")
def requirements():
    return render_template("requirements.html", items=content.REQUIREMENTS)


def grouped(items):
    """[(group, [items...]), ...] in the order each group first appears."""
    groups = {}
    for item in items:
        groups.setdefault(item.get("group") or "Other", []).append(item)
    return list(groups.items())


@app.route("/achievements/")
def achievements():
    # a specialization's courses each have their own certificate too
    count = sum(1 + len(a.get("includes", [])) for a in content.ACHIEVEMENTS)
    return render_template("achievements.html", groups=grouped(content.ACHIEVEMENTS),
                           count=count, note=content.ACHIEVEMENTS_NOTE)


@app.route("/projects/<slug>/")
def project(slug):
    projects = content.PROJECTS
    for i, p in enumerate(projects):
        if p["slug"] == slug:
            nxt = projects[(i + 1) % len(projects)] if len(projects) > 1 else None
            return render_template("project.html", p=p, number=i + 1, next_project=nxt)
    abort(404)


@app.errorhandler(404)
def not_found(_):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=True)
