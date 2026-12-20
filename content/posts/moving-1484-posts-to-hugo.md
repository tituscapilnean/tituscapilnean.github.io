---
title: "I Moved 1,484 Posts to Hugo in Under an Hour. Checking Them Was the Real Work."
date: 2026-12-20 05:30:00 +0000
categories: [English, Technology, AI]
tags: [ai, agents, blogging, "2026"]
author: titus
---

Every time I wanted to publish a new article, I waited over 5 minutes for Jekyll to deploy in GitHub Actions. The post was written, the pull request was merged, and there was nothing left for me to do except wait.

Five minutes doesn't sound like much. But this is a blog, a pile of text files and images. What was it doing for five minutes?

## Why it got so slow

I have 1,484 posts here, going back to 2009. Most of them came from [a dead hosting account I rescued in March](/posts/how-i-saved-my-blog-from-the-archive/). Every deploy rebuilt every post, plus about 2,000 tag pages, and then checked the links.

In November I cut what I could. Fewer tags, link checks moved to pull requests, and deploys dropped to about 2.5 minutes. Almost 2 of those minutes were Jekyll building the site, so there wasn't much left to trim.

There was a second problem. Previewing the site on my laptop needed a whole Ruby setup, so posts I worked on with AI agents went live before I could see them on the page.

[Hugo](https://gohugo.io) solves both. It's a single program you download, and it builds a site this size in seconds.

## Under an hour

The plan sat in a GitHub issue for six weeks. Then, on a Saturday evening, I told Claude Code to go.

It took under an hour from installing Hugo to merging the pull request. The agent converted the posts, set up the [Blowfish](https://blowfish.page) theme with my colors, and rebuilt the search, the feed and the deploys. I looked at the preview and made the calls: a new headline, links to switch between English and Romanian, no more tags on the page, categories grouped so a human can actually find something.

So the AI did a migration in an hour, end of story? If I had stopped when the site built without errors, I would have shipped a broken blog.

## What a green build doesn't tell you

The first build passed in about 2 seconds. Here's what was still wrong, or went wrong along the way:

- **Half a post disappeared.** I have an old article about naming files, and it had the word Title between angle brackets. Browsers read that as a piece of HTML and hid everything after it. The page loaded and the address worked, but most of the article was gone.
- **The publishing code would have deleted my posts.** The agent updated the tool that publishes my drafts, and its first version removed the file right after publishing it. It caught that when it reviewed its own code, before running it.
- **About 35 posts had formatting problems.** Jekyll and Hugo read Markdown a bit differently, so stray asterisks showed up in the text.
- **Returning readers could have stayed on the old site.** The Jekyll theme saved pages in people's browsers, and those copies don't go away just because I changed the server.

**A green build only tells you that the code ran.**

None of these would have shown up as an error. You'd find out months later, from a reader, if you're lucky enough to have one who writes to you.

## Decide what done means

What saved this migration was a definition of done that the agent couldn't argue with. If you're about to let an AI move something you care about, this is what I'd set up first:

- **List every address before you touch anything.** My old site had 2,082 of them. Every single one had to work on the new site, or redirect to the right place.
- **Compare the content, too.** A script read all 1,484 posts on the live site and compared them with the new version. 75 were different, and the agent went through the differences and fixed the ones that were worse.
- **Test as a returning visitor.** Open the old site, switch to the new one, and see what the browser does.
- **Keep the check.** It now runs on every change I make to the blog, so an old link can't break without me knowing.

I wrote in November that [our role as builders is to write the tests and the guidelines](/posts/banning-ai-builds-a-museum/). This is what it looks like on something small. I didn't read 1,484 posts, and I wouldn't have trusted an agent that told me they were fine.

The checks still missed one. My March article linked to the migration script on GitHub, and the agent had deleted that script while cleaning up. We found it while putting together the notes for this post.

## What I got

Deploys take 59 seconds. Hugo needs about 5 of them to build the whole site, and the rest is GitHub moving files around.

The oldest part of the blog got something back, too. 1,340 links from my WordPress days, dead since I lost the hosting, work again. Someone who bookmarked one of my articles in 2010 can click it today and land in the right place.

This is the first new article on the new setup. It took about a minute to get to you.
