# Personal Portfolio (Python + Flask)

## Run it

**Option A — Flask (live; edits to `data/*.json` show after restarting it):**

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

Run `build.py` again after each change in `data/`, then refresh.

On a new computer, set it up first:

```bash
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Put your info in

The content is in the JSON files in **`data/`** (`content.py` only loads them).

**Admin (Pages CMS):** go to https://app.pagescms.org, sign in with GitHub, and open this
repo. Only accounts that can write to the repo can edit. Each form matches a file:

| Form in Pages CMS | File |
|---|---|
| Profile (name, bio, photo) | `data/profile.json` |
| Projects (each gets its own page) | `data/projects.json` |
| Skills (grouped) | `data/skills.json` |
| Education & experience (home page) | `data/background.json` |
| Achievements page — `/achievements/` | `data/achievements.json` |
| Requirements page — `/requirements/` | `data/requirements.json` |
| Contact (email and social links) | `data/contact.json` |
| Resume & CV page — `/resume/` (off the website while *Put the Resume & CV page on the website* is off) | `data/cv.json` |
| Site settings (GitHub username, empty pages) | `data/site.json` |

**Save** commits the change to `main`, and the site redeploys in about a minute.
After editing online, run `git pull` before changing files on your computer.
The forms are set up in `.pages.yml`; a new field in the JSON needs a line there too.

While *Show empty pages in the menu* is on, the Requirements and Achievements pages
appear in the menu even when empty, showing "will be posted here soon". Turn it off
to hide any page that still has nothing in it.

Files (resume PDF, certificates, photo, screenshots) go in **`static/files/`**.
Pages CMS uploads them there for you. Everything in that folder is public once the site
is online, so remove ID numbers, addresses, and signatures first.

## Put it online for free (GitHub Pages)

`.github/workflows/pages.yml` runs `build.py` on GitHub and publishes `dist/`
every time you push to `main`. Links are relative, so any repo name works.

1. Push this folder to a **public** GitHub repo (GitHub Desktop: *Publish repository*,
   untick *Keep this code private*).
2. On GitHub: **Settings → Pages → Source: GitHub Actions**.
3. **Actions → Deploy to GitHub Pages → Run workflow** for the first deploy.

After that, every push updates the site. GitHub repo data is fetched at build time,
so use **Run workflow** again to refresh it without changing anything.
