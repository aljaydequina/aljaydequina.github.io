"""Loads the portfolio content from the JSON files in data/. The templates read it from here.

Edit the content online in Pages CMS (https://app.pagescms.org); its forms are set up in
.pages.yml. You can also edit the JSON files in data/ by hand.

Images and PDFs go in static/files/. Pages CMS saves them there and writes their path,
e.g. "/static/files/photo.jpg", into the JSON.
Everything in static/files/ is public once the site is online, so blur or leave out
ID numbers, addresses, signatures, and other private details before uploading.
"""
import json
import os

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _load(name):
    with open(os.path.join(DATA, name + ".json"), encoding="utf-8") as f:
        return json.load(f)


PROFILE = _load("profile")
CONTACT = _load("contact")
SKILLS = {g["group"]: g.get("items", []) for g in _load("skills")}   # {"Languages": [...], ...}
BACKGROUND = _load("background")
PROJECTS = _load("projects")            # in display order
ACHIEVEMENTS = _load("achievements")
REQUIREMENTS = _load("requirements")
CV = _load("cv")
RESUME_FILES = CV.get("files", [])

_site = _load("site")
PROJECTS_TITLE = _site["projects_title"]
ACHIEVEMENTS_NOTE = _site["achievements_note"]
SHOW_EMPTY_PAGES = _site["show_empty_pages"]
SPLASH = _site.get("splash", True)      # initials screen before the homepage
GITHUB = _site["github"]
