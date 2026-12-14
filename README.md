# GN Operation and research: personal blog

A static website built with [Quarto](https://quarto.org): write posts in Markdown with LaTeX math and
Python code, preview them on your Mac, and publish for free on GitHub Pages.

## Running Quarto

Quarto is installed in `~/Applications/quarto`. In the Terminal, run it by its full path:

```bash
cd ~/Desktop/"BLOG "                              # the folder name ends with a space
~/Applications/quarto/bin/quarto preview          # opens the site in your browser and reloads as you edit
```

Tip: to type just `quarto`, add `export PATH="$HOME/Applications/quarto/bin:$PATH"` to your `~/.zshrc`.
In VS Code, the **Quarto** extension adds a Preview button. If it can't find Quarto, set its
`quarto.path` setting to `~/Applications/quarto/bin/quarto`.

## Writing a post

```bash
python3 new_post.py "My post title" --categories "risk management, VaR"
```

This creates `posts/YYYY-MM-DD-my-post-title/index.qmd` with the header filled in. Then:

1. Write the post below the header. Put images and data files in the same folder.
2. Preview it with `quarto preview`. Drafts are visible in the preview only.
3. When it's ready, **delete the `draft: true` line** to publish it.

Header fields: `title`, `description` (the one-liner shown in listings and link previews), `date`,
`categories` (they become filters on the Blog page) and optional `image` (picture for the post card).
Keep `jupyter: python3`: it makes Python code run with Anaconda.

Posts can include:

- **Math:** `$\sigma\sqrt{T}$` inline, `$$ ... $$` for displayed equations
- **Python code:** a ```` ```{python} ```` block. The code runs when the site is built, and its output (tables, charts) appears in the post.
  Results are saved in `_freeze/`, and code reruns only when you edit that post.
- **Charts with captions:** add `#| fig-cap: "Caption"` as the first line of the code block
- **Images:** `![Caption](picture.png)`

## Publishing

The site is online at **https://filippognt.github.io**. Its files are stored in the GitHub
repository [FilippoGnT/filippognt.github.io](https://github.com/FilippoGnT/filippognt.github.io).

To put a new or edited post online:

```bash
cd ~/Desktop/"BLOG "
~/Applications/quarto/bin/quarto render     # runs your posts' Python code and updates _freeze/
git add .
git commit -m "New post: my title"
git push
```

GitHub then rebuilds and publishes the site, which takes about a minute
(`.github/workflows/publish.yml`; progress is shown in the repository's **Actions** tab).
GitHub does **not** run Python, so always run `quarto render` before pushing a post that contains code.

## Custom domain (optional)

1. Buy a domain, e.g. `yourname.com`, for about €10–15/year (Cloudflare Registrar, Porkbun, Namecheap…).
2. On GitHub: **Settings → Pages → Custom domain**: enter it, add the DNS records GitHub shows at your registrar,
   then tick *Enforce HTTPS*.
3. Create a file named `CNAME` in this folder containing just the domain. Add `- CNAME` under
   `resources:` in `_quarto.yml`, and set `site-url` to `https://yourname.com`.

## Customising

| What | Where |
|---|---|
| Site name, menu, footer, social links | `_quarto.yml` |
| Home page introduction | `index.qmd` |
| About page and photo | `about.qmd`, `assets/` |
| Disclaimer and privacy notice | `disclaimer.qmd` |
| Colours and fonts | `styles/light.scss`, `styles/dark.scss`, `styles/common.css` |
| Settings shared by all posts (author, comments…) | `posts/_metadata.yml` |

Optional extras:
- **Comments:** use [giscus](https://giscus.app). The settings to uncomment are in `posts/_metadata.yml`.
- **Newsletter:** e.g. Buttondown or Substack. Add the signup link to the navbar in `_quarto.yml`.
- **Visitor statistics:** e.g. GoatCounter, which uses no cookies.

If you add comments, a newsletter or statistics, update the privacy section of `disclaimer.qmd`.
