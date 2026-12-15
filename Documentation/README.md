# Documentation

| Folder / file | What |
|---|---|
| [`docs/`](docs) | **the documentation site** (Markdown, built with MkDocs + Material for MkDocs). Start at [`docs/index.md`](docs/index.md) |
| `mkdocs.yml` | site settings: navigation (page order), theme, colours, extensions |
| `requirements-docs.txt` | what's needed to build the site |
| [`samples/`](samples) | curated real outputs from the acceptance runs (camera photos, report CSVs); see its README |
| `oshe-pnp-docs/` | the **old** hand-written HTML site (superseded on 2026-11-18, kept for reference) |
| `site/` | build output, not in git |

The pages read fine on GitHub too, but the site adds search, navigation, the results videos and
the theme.

## Read it locally

Needs Python **3.14 or older** (3.15 can't install MkDocs' YAML library yet). In PowerShell, from
the repository folder:

```powershell
py -3.14 -m pip install -r Documentation/requirements-docs.txt
py -3.14 -m mkdocs serve -f Documentation/mkdocs.yml
```

Open **http://127.0.0.1:8000/**. Saving a page reloads the browser. `Ctrl+C` stops it.

## Publishing (GitHub Pages)

The site is live at **[pnp.oshe.io](https://pnp.oshe.io)**. `.github/workflows/docs.yml` builds it
with `--strict` on every change to `Documentation/` and publishes it from **OSHE-Github/OSHE-PnP**'s
`main` (switched on with the repository variable `PUBLISH_DOCS` = `true`; the custom domain is set in
the repository's Settings -> Pages). A change goes live a minute or two after it is merged there:
watch the **docs** run on the Actions tab. If a build fails (for example a broken link), the site
keeps the previous version.

Browsers keep a page for up to 10 minutes, so press **Ctrl + F5** (or use a private window) to see a
change straight away.

## Writing pages

- One task per page, numbered steps, short sentences, "you".
- Callouts: `!!! warning "Title"`, `!!! tip`, `!!! danger`, `!!! note` (indented body).
- Images go in `docs/assets/`; videos and GIFs in `docs/assets/media/`.
- A new page must be added to `nav:` in `mkdocs.yml` (and to the table on the home page).
- Every build page starts with the parts, inserts and fasteners it needs, so a builder can gather
  them before starting that sub-assembly.
- Name the team only in the project credits (Project page, README), not in build steps.
- Before committing: `py -3.14 -m mkdocs build --strict -f Documentation/mkdocs.yml` must pass
  (it fails on broken links and anchors).
- Mark unfinished things with an **Ongoing** warning box, never with placeholders like `xxxx`.
