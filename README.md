# Personal Portfolio (Python + Flask)

## Run it

**Option A — Flask (live; edits to `content.py` show on refresh):**

```bash
.venv\Scripts\python.exe app.py
```

Open http://127.0.0.1:5000

**Option B — VS Code "Go Live" (Live Server):** Live Server can't run Python, so it
serves the exported copy in `dist/` (set in `.vscode/settings.json`). Export first, then
click **Go Live**:

```bash
.venv\Scripts\python.exe build.py
```

Run `build.py` again after each change to `content.py`, then refresh.

On a new computer, set it up first:

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Put your info in

Everything is in **`content.py`**. Replace anything in `[square brackets]`.

| What | Where in `content.py` |
|---|---|
| Name, bio, photo | `PROFILE` |
| Skills (grouped) | `SKILLS` |
| Education and experience (home page) | `BACKGROUND` |
| Resume & CV page — `/resume/` (off the website while `CV["on_website"]` is `False`) | `CV`, `RESUME_FILES` |
| Requirements page — `/requirements/` | `REQUIREMENTS` |
| Achievements page — `/achievements/` | `ACHIEVEMENTS` |
| Projects (each gets its own page) | `PROJECTS` |
| GitHub (profile loads automatically) | `GITHUB["username"]` |
| Email and social links | `CONTACT` |

While `SHOW_EMPTY_PAGES = True`, the Resume & CV, Requirements, and Achievements pages
appear in the menu even when empty, showing "will be posted here soon". Set it to `False`
before going online to hide any page that still has nothing in it.

Files (resume PDF, certificates, photo, screenshots) go in **`static/files/`**.
Write only the file name in `content.py`, e.g. `"file": "resume.pdf"`.
Everything in that folder is public once the site is online, so remove ID numbers,
addresses, and signatures first.

## Put it online for free (GitHub Pages)

`.github/workflows/pages.yml` runs `build.py` on GitHub and publishes `dist/`
every time you push to `main`. Links are relative, so any repo name works.

1. Push this folder to a **public** GitHub repo (GitHub Desktop: *Publish repository*,
   untick *Keep this code private*).
2. On GitHub: **Settings → Pages → Source: GitHub Actions**.
3. **Actions → Deploy to GitHub Pages → Run workflow** for the first deploy.

After that, every push updates the site. GitHub repo data is fetched at build time,
so use **Run workflow** again to refresh it without changing anything.
