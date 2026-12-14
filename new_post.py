#!/usr/bin/env python3
"""Create an empty blog post.

Usage:
    python3 new_post.py "My post title"
    python3 new_post.py "My post title" --categories "derivatives pricing, monte carlo"

Creates posts/YYYY-MM-DD-my-post-title/index.qmd with the header filled in and
`draft: true`, so it stays off the public site until you delete that line.
Uses only the Python standard library.
"""

import argparse
import datetime as dt
import re
import sys
import unicodedata
from pathlib import Path

POSTS_DIR = Path(__file__).resolve().parent / "posts"

TEMPLATE = """\
---
title: "{title}"
description: ""   # one-line summary shown in post listings and link previews
date: {date}
categories: [{categories}]
jupyter: python3    # runs Python code with Anaconda's default kernel; keep this line
# image: cover.png   # optional: picture for the post card (put the file in this folder)
draft: true        # delete this line to publish the post
---

<!--
Quick reference (this comment is not shown on the site):

  Inline math $\\sigma\\sqrt{{T}}$, display math $$C_0 = e^{{-rT}}\\mathbb{{E}}[(S_T-K)^+]$$

  ```{{python}}
  #| label: fig-example
  #| fig-cap: "Caption shown under the chart."
  import matplotlib.pyplot as plt
  ```

  Image in this folder: ![Caption](picture.png)
  Callout box:          ::: {{.callout-note}} ... :::
-->

"""


def slugify(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create an empty blog post.")
    parser.add_argument("title", help="post title, in quotes")
    parser.add_argument("--categories", default="", help='comma-separated, e.g. "risk management, VaR"')
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="YYYY-MM-DD (default: today)")
    args = parser.parse_args()

    slug = slugify(args.title)
    if not slug:
        parser.error("the title must contain at least one letter or digit")
    try:
        dt.date.fromisoformat(args.date)
    except ValueError:
        parser.error("--date must look like 2026-12-31")

    folder = POSTS_DIR / f"{args.date}-{slug}"
    if folder.exists():
        print(f"Already exists: {folder}", file=sys.stderr)
        return 1

    categories = ", ".join(c.strip() for c in args.categories.split(",") if c.strip())
    title = args.title.replace('"', '\\"')
    folder.mkdir(parents=True)
    (folder / "index.qmd").write_text(
        TEMPLATE.format(title=title, date=args.date, categories=categories), encoding="utf-8"
    )
    print(f"Created {folder / 'index.qmd'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
