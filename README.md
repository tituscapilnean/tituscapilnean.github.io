# tituscapilnean.ro

Source of [tituscapilnean.ro](https://tituscapilnean.ro), a blog about AI-first marketing, growth, startups and identity, in English and Romanian. Built with [Hugo](https://gohugo.io) and the [Blowfish](https://blowfish.page) theme, hosted on GitHub Pages.

```bash
git clone --recurse-submodules https://github.com/tituscapilnean/tituscapilnean.github.io.git
hugo server -D       # local preview with drafts, at http://localhost:1313
bash tools/test.sh   # production build plus the site check
```

Use Hugo 0.172.3, the version in `.github/actions/hugo/action.yml`. See `CLAUDE.md` for how the site is put together.
