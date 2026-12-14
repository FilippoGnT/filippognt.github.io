# CLAUDE.md

Personal blog ("GN Operation and research") about derivatives pricing, risk management and macroeconomic commentary,
built as a Quarto website and published to GitHub Pages.

## Ground rule: the owner writes all content

Never write, draft or rewrite posts or page prose (home intro, About text) unless the owner explicitly asks for that piece.
Claude's job here is the site itself: structure, configuration, styling, tooling and publishing.
Placeholder text is marked `TODO` for the owner to fill in.

## Commands

The folder name ends with a space (`~/Desktop/BLOG `): always quote paths.
Quarto is not on PATH, and Anaconda must come first on PATH for posts with Python code:

```bash
cd "/Users/filippognoato/Desktop/BLOG "
PATH="/opt/anaconda3/bin:$PATH" ~/Applications/quarto/bin/quarto render    # full build into _site/
PATH="/opt/anaconda3/bin:$PATH" ~/Applications/quarto/bin/quarto preview   # live preview
python3 new_post.py "Title" --categories "a, b"                             # new draft post skeleton
```

Test structural changes on a copy of the site in the scratchpad, so no test posts end up in `posts/`.

## Layout

- `_quarto.yml`: site config (navbar, footer, themes, `freeze: auto`, `resources: assets/*`)
- `index.qmd` (home, grid of recent posts), `blog.qmd` (full listing, category filters, RSS at `blog.xml`),
  `about.qmd` (trestles about template), `disclaimer.qmd` (not-investment-advice + privacy)
- `posts/<YYYY-MM-DD-slug>/index.qmd`: one folder per post; `posts/_metadata.yml` holds shared post options
- `styles/`: `light.scss`/`dark.scss` (Bootstrap variables over flatly/darkly), `common.css` (serif body text)
- `new_post.py`: stdlib-only script that writes a post skeleton with `draft: true`
- `.github/workflows/publish.yml`: renders and publishes to the `gh-pages` branch on push to `main`

## Publishing

- Live at https://filippognt.github.io: GitHub repo `FilippoGnT/filippognt.github.io`, Pages served from the
  `gh-pages` branch root. Pushing `main` runs `.github/workflows/publish.yml`, which renders and pushes `gh-pages`.
- GitHub CLI is at `~/Applications/gh/bin/gh` (not on PATH), signed in as FilippoGnT. Git in this repo authenticates
  through it via a **repo-local** credential helper (the global git config is untouched).
- Commits use the GitHub noreply email (repo-local `user.email`), so the owner's real email stays private.

## Gotchas (verified with Quarto 1.11.9)

- `jupyter: python3` must be in **each post's own front matter**. Quarto ignores it in `_metadata.yml`,
  and without it Quarto picks the stale `il_tuo_ambiente` kernel, which points to a nonexistent Anaconda path and fails.
- `freeze: auto`: CI does not run Python. Code results come from the committed `_freeze/`,
  so posts with code must be rendered locally before pushing.
- `listing.empty-message` is not a valid option. The empty-listing text is set by `language.listing-page-no-matches`.
- Files referenced only by listing options (e.g. `image-placeholder`) are not copied automatically, hence `resources: assets/*`.
- `draft: true` posts are excluded from listings, search, RSS and sitemap (only a 90-byte empty stub is written).
- Footer and navbar `.qmd` links are resolved per page, so they work from post subfolders.
- The serif post font applies only to posts: `body-classes: post` in `posts/_metadata.yml` + `body.post` selectors in `common.css`.
- `README.md` and `CLAUDE.md` are not rendered or published by Quarto (checked in `_site/`, `search.json` and `sitemap.xml`).
