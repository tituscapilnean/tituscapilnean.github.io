# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What This Is

Personal blog at https://tituscapilnean.ro, built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme, hosted on GitHub Pages. About 1,480 posts since 2009 in Romanian and English.

## Commands

```bash
git submodule update --init   # once per clone: the theme
hugo server -D                # local preview with live reload, drafts included
bash tools/test.sh            # production build into public/ plus the site check
```

Use the Hugo version pinned in `.github/actions/hugo/action.yml`. `themes/blowfish/config.toml` lists the versions the theme supports.

## Architecture

- **`content/posts/`**: every post, as `<slug>.md`. Served at `/posts/<slug>/`. Drafts sit here too, with `draft: true`
- **`content/about.md`, `content/timeline.md`**: pages
- **`content/categories/`, `content/tags/`**: only for terms that need a custom URL, text or redirects
- **`content/legacy/`**: redirects from the Jekyll pagination (`/page2/`) to `/page/2/`
- **`config/_default/`**: site config, theme params, menu
- **`layouts/`**: overrides of the theme. Never edit `themes/blowfish`, it's a submodule
- **`data/category_themes.yaml`**: groups on the Categories page
- **`assets/css/schemes/titus.css`, `assets/css/custom.css`**: brand colors and styles
- **`static/`**: served as is. Post images are in `static/assets/img/posts/YEAR/SLUG/`, linked as `/assets/img/posts/...`
- **`tools/check_site.py`**: fails if any URL the site ever served breaks, or a post has no language category
- **`.github/workflows/`**: `pages-deploy.yml` builds and deploys on push to main; `pr-check.yml` builds, then runs the site check and HTML-Proofer on pull requests
- **`pipeline/`**: separate swamp repo for writing posts: idea, voice interview, draft, review, fact-check, publish, PR (`blog-factory`). Hugo and CI ignore it. See `pipeline/README.md`

## Post Frontmatter

```yaml
---
title: "Post Title"
date: YYYY-MM-DD HH:MM:SS +0000
categories: [English, AI]
tags: [tag1, tag2, "2026"]
author: titus
---
```

- **Language:** every post has exactly one of `English` or `Romanian` as its first category. The language switch and the Categories page depend on it.
- **Topic:** add at least one topic that already exists (see `data/category_themes.yaml`). Don't create a category for fewer than 3 posts. There is no catch-all category on purpose.
- **Tags** aren't shown to readers. They feed related posts and the tag pages, which stay online for old links.
- **Dates** are in UTC (`+0000`). Hugo leaves out posts dated in the future, and nothing rebuilds the site when the date arrives.
- **Quote year numbers** in tags (`"2026"`).

## Known Gotchas

- **"Updated" dates are set by hand.** Add `lastmod: YYYY-MM-DD HH:MM:SS +0000` after a real edit to a published post. Git history is ignored, so bulk edits don't change dates.
- **Never change a published URL without a redirect.** Add the old path to `aliases` in the new page. If it's in `tools/production-urls.txt`, add it to `tools/moved-urls.txt` too.
- **Keep `static/sw.min.js`.** It removes the service worker the Jekyll site installed in readers' browsers.
- **The theme ships precompiled Tailwind.** A utility class the theme doesn't already use does nothing; write plain CSS in `assets/css/custom.css`.
- **`content/legacy/_content.gotmpl`:** the `build` map needs `render` set explicitly, or no page is generated.
- **Old post frontmatter** may have `# BROKEN_IMAGES` or `# EMBED_ISSUES` comments: media that was missing from the WordPress backup.

## Git Workflow

Always create a feature branch, never commit directly to `main`:

```bash
git checkout -b branch-name
# make changes, commit
gh pr create --title "..." --body "..."
# merge via PR
```

## History

The blog moved from WordPress to Jekyll in 2026 (`migrate.py`), then to Hugo (issue #31). Both sets of migration scripts are in the git history.
