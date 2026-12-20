---
title: "Moving to Hugo Cut My Deploys from 5 Minutes to 1"
date: 2026-12-19 12:00:00 +0000
categories: [English, Technology]
tags: [ai, blogging, "2026"]
author: titus
---

Every time I published an article, I waited over 5 minutes for Jekyll to build my blog in GitHub Actions and put it on GitHub Pages. Then I'd notice a word I wanted to change, and I'd wait another 5 minutes.

I come from the WordPress days, where I could update a word and it would be reflected immediately, so this was painful to watch. I like efficient workflows, and here was a machine rebuilding my entire blog because I changed one word. Even on the free tier, that's a waste of resources.

Sure, you can preview a Jekyll site on your laptop, if you set up Ruby and everything else it needs. You still wait when you publish, and you wait again when you need to change something afterwards.

The idle wait was annoying, and it broke my flow and my desire to write more.

## Why I didn't go back to WordPress

So why not just go back, if it was instant?

WordPress needs a database and it needs hosting, and I've been there. At some point my hosting disappeared and my blog went with it (I don't remember exactly when or why), and I had to [rescue my articles from an archive](/posts/how-i-saved-my-blog-from-the-archive/). I don't want that overhead again, and I don't want to lose my blog again.

On GitHub Pages there's no hosting to pay for, and the blog is a folder of text files with a copy on my laptop, so one provider can't make it disappear on me.

And what do you need a CMS for, if all you do is write? When I want to change something on my site, I ask an AI to do it. **There's no point in running a complex CMS for a personal blog anymore, now that I can make changes with AI.**

## Why Jekyll is so slow

Jekyll takes your text files and turns them into a website, and GitHub Pages supports it out of the box. If you have a small blog, it does the job and you won't notice any of this.

But change one word and it goes through every article you ever wrote, and I have over 1,400 of them.

I tried to fix it with Opus. We removed most of my tags and moved some of the checks out of the way, and that got about half of the time back. Jekyll also has an incremental mode, which should rebuild only what changed, but its own documentation asks you to be [extremely cautious](https://jekyllrb.com/docs/configuration/incremental-regeneration/) with it. Maybe there's some arcane way to make Jekyll fast on GitHub Pages with this many articles, but I couldn't figure it out.

## Same GitHub Pages, faster tool

[Hugo](https://gohugo.io) does the same job as Jekyll, and it's fast. My deploys take about a minute now, and most of that is GitHub moving files around.

I kept the articles, the free hosting on GitHub Pages and the address of every article. The theme had to change, because Jekyll themes don't work in Hugo, and some articles needed small fixes, because Hugo reads Markdown a bit differently.

Claude Code did the move (Hugo has [a guide for GitHub Pages](https://gohugo.io/host-and-deploy/deploy-to-github-pages/), if you want to do it yourself). I looked at the preview and made the decisions on how the blog should look and what to do with the content. If you do the same, ask it to prove that every old link still works before you switch. People have been linking to your articles for years, and nobody will tell you when one of those links breaks.

## Should you move?

- **You're on WordPress and you only write articles:** you're running legacy tooling and paying for hosting you don't need. Consider migrating away from it.
- **You're on Jekyll with a small blog:** you're fine, stay where you are.
- **You're on Jekyll with a big archive:** you're feeling my exact pain. Move to Hugo.
- **You don't want to use GitHub Pages:** then this guide isn't for you. It's very specific to the setup I wanted, without the hosting overhead and without the risk of losing my blog again.

With WordPress, I'd change a word and see it right there. With Hugo it takes about a minute, and this is the first article I'm publishing that way.
