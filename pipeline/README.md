# Blog pipeline

Turns an idea into a published post on this blog, in Titus's own voice, through an interview, spoken or written. It's a [swamp](https://github.com/swamp-club/swamp) repo inside the blog repo. Hugo ignores this folder, and changes here don't trigger a deploy.

## Pieces

- **`extensions/behaviors/blog_interview.ts`**: behavior type `@tituscapilnean/blog-interview`, with five methods:
  - `create_stub`: writes `../content/posts/<slug>.md` with `draft: true` from the stub template (adopts an existing stub, never overwrites)
  - `ask`: opens an interview question in the browser, reads it aloud, records and transcribes the spoken answer, and appends it to the stub's Interview section
  - `record_answer`: the written option. Stores an answer typed in chat, word for word, the same way `ask` stores a spoken one
  - `lint`: hard rules (no em or en dashes, `+0000` dates, quoted year tags, one language category, `author: titus`, no placeholders) fail the run; buzzwords, filler, length and pre-AI style ratios are warnings
  - `publish`: strips the working notes, sets the date, drops `draft: true` so the same file becomes the post, and archives the full stub
- **`models/@tituscapilnean/blog-interview/blog-pipeline.yaml`**: the behavior every stage calls
- **`models/@swamp/software-factory/blog-factory.yaml`**: the lifecycle, on `@swamp/software-factory`. One work item per post; the work item is the post slug.
- **`agent-constraints/blog-*.md`**: rules for the research, interview, review and publish stages

## The lifecycle

capture, stubbing, research, interview, outline approval (Titus), drafting, adversarial voice review, revising, fact-check, lint, final approval (Titus picks the date), publishing, pull request. Titus merges.

```bash
cd pipeline
swamp extension pull @swamp/software-factory   # once per clone
swamp behavior run blog-factory describe       # render the machine
swamp behavior run blog-factory start --input workItem=<slug>
swamp behavior run blog-factory status --input workItem=<slug>
```

Drive it with the `software-factory` skill (installed by the pull) and the `titus-blog-voice` skill.

## Voice or written interview

Say which one you want when you start a post ("written interview"), and it's recorded as `interviewMode` with the idea. Without a choice it's voice. You can switch between questions.

## Privacy

Interview answers and audio are swamp runtime data under `.swamp/`, which is git-ignored. The blog repo is public; only the code, definitions and stage rules are committed.
