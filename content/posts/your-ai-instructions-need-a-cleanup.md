---
title: "Your AI Instructions Need a Cleanup"
date: 2026-12-21 12:00:00 +0000
categories: [English, AI]
tags: [ai, agents, prompting, "2026"]
author: titus
---

On December 20 I had some free time, so I asked Claude to audit the instruction files behind my agents, and then I reviewed the changes.

I had been thinking about it for a few weeks, since the new generation of models came out (Claude Opus 5.5, GPT-6.3 Astra, Kimi K3.1 Pro). Giving them a goal worked better than micromanaging them. Meanwhile, my instructions were getting bloated with over-engineered methods, and I started to wonder if the methods we bring as operators were slowing things down.

It was time for a cleanup.

## What I found

The audit proposed 17 edits, and 10 of them were about stale facts or instructions that contradicted each other.

One brief was for tax loss harvesting in crypto, and it was still asking for work I had already finished. After the cleanup it went from about 1,400 words to 700. Another file described a workflow as steps 0 to 9 and left out step 10, which happens to be the one where the agent shows you the drafts.

I took 13 of the edits. The other 4 were for one project, and I left that one as it was.

## How it got messy

When the models were weaker, operators did the extra work for them. We gave them exact snippets, detailed steps and a plan to follow, and it made sense back then. But who goes back to delete those steps when the next model doesn't need them? Who checks if the project is even open anymore?

I didn't, and I would bet you didn't either.

The old instructions don't just sit there. Daniel Williams wrote [a good piece](https://claudecodefornoncoders.substack.com/p/is-claude-getting-worse-or-did-it) about workflows that break after a model upgrade, and one line sums it up:

> A model that follows instructions more closely will follow those pushes more closely too, including where they no longer fit.

Anthropic saw some of this in its own testing. The [prompting guide for Claude Fable 5.2](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2) says some instructions designed for earlier models "raised cost, caused side effects, or no longer had an effect."

## Writing it louder

Sure, the new models follow instructions better. They can still work around a rule, and when that happens, most people write it again in caps and then repeat it everywhere.

**If you have to caps lock a rule and repeat it every time, it's like water: it will find a leak.**

In November I wrote about [my agent tagging the whole SDR team](/posts/agent-tagged-the-whole-sdr-team/), and how I turn incidents into rules that harden over time. I would add something to that now: the rules need to be mechanical. The prompt won't save you if the model works around it.

## The cleanup

So here's what I would do with your instruction files:

- **Delete what's stale.** Finished work, old facts, and instructions that contradict each other.
- **Delete the prescriptive methods.** Give the model a goal instead.
- **Turn repeatable actions into scripts.** Ask the model to write the code and run it, instead of writing long stories for prompts.
- **Restrict permissions.** I do it wherever I can without hindering the task.
- **Add a hard check where a specific task needs one.** I don't build general ones. Blasting a channel with more than 20 people is a good place for it.

What's left for the model is the reasoning, building new scripts, and handling the exceptions.

You can tell it works because the agent wastes fewer steps, it spends less time on a task, and the task works with less effort.

So ask your agent to audit its own instructions, then go delete what you don't need.
