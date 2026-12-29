<div align="center">

# Awesome Claude Skills

**Stop digging through GitHub. Find a Claude skill that works, and install it in one line.**

[**Search every skill**](https://shushantlakhyani.github.io/awesome-claude-skills/) · [Browse by category](#browse-by-category) · [Submit a skill](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml) · [Follow by RSS](https://shushantlakhyani.github.io/awesome-claude-skills/feed.xml)

[![Search every Claude skill](docs/preview.png)](https://shushantlakhyani.github.io/awesome-claude-skills/)

<!-- count:start -->
**10 skills and counting.** Last update: 2026-12-29. Links last checked: 2026-12-29.
<!-- count:end -->

</div>

You know the feeling. Somebody posts "this Claude skill changed how I work", you save it, and a week later you can't find it. Or you find it, and the link is dead.

This repo is the fix. Up to 10 skills get added every day. An AI reviewer opens and scans each one before it's listed, and every link gets tested daily. If a skill disappears, it comes off the list.

If it saves you an hour, star it so you can find it again.

## Newest skills

<!-- latest:start -->
| Skill | What it does for you | By | License |
| :-- | :-- | :-- | :-- |
| [**frontend-design**](https://github.com/anthropics/skills/tree/HEAD/skills/frontend-design) | Gives Claude the eye of a design lead, so your pages get their own type, color and layout instead of that same AI look. | anthropics | Apache-2.0 |
| [**skill-creator**](https://github.com/anthropics/skills/tree/HEAD/skills/skill-creator) | Walks you through building your own skill, testing it on real prompts and improving it until it holds up. | anthropics | Apache-2.0 |
| [**pdf**](https://github.com/anthropics/skills/tree/HEAD/skills/pdf) | Handles the PDF chores: merge, split, rotate, pull out text and tables, fill in forms, and read scanned pages. | anthropics | Apache-2.0 |
| [**systematic-debugging**](https://github.com/obra/superpowers/tree/HEAD/skills/systematic-debugging) | Stops Claude from guessing at fixes. It has to find the root cause first, then change one thing and prove it worked. | obra | MIT |
| [**grilling**](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/grilling) | Claude interviews you about your plan, question by question, until the weak spots are out in the open. | mattpocock | MIT |
| [**vercel-react-best-practices**](https://github.com/vercel-labs/agent-skills/tree/HEAD/skills/react-best-practices) | Vercel's own performance rules for React and Next.js, sorted by impact, so Claude fixes the slow stuff that matters first. | vercel-labs | MIT |
| [**differential-review**](https://github.com/trailofbits/skills/tree/HEAD/plugins/differential-review/skills/differential-review) | A security review of a code change: what it touches, what it could break, whether tests cover it, and a written report. | trailofbits | CC-BY-SA-4.0 |
| [**supabase-postgres-best-practices**](https://github.com/supabase/agent-skills/tree/HEAD/skills/supabase-postgres-best-practices) | Postgres know-how from the Supabase team covering slow queries, indexes, table design and access rules. Works with any Postgres. | supabase | MIT |
| [**seo-audit**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/seo-audit) | Works through why a site isn't ranking, from crawling and speed to titles and content, and tells you what to fix first. | coreyhaines31 | MIT |
| [**scientific-visualization**](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/scientific-visualization) | Makes honest, readable, publication-ready figures in Python, with checks for color contrast, uncertainty and export settings. | K-Dense-AI | MIT |
<!-- latest:end -->

## Browse by category

<!-- categories:start -->
| Category | Skills | For when you want |
| :-- | --: | :-- |
| [AI and Agents](categories/ai-and-agents.md) | 1 | Build agents, MCP servers, prompts and more skills |
| [Data and Databases](categories/data-and-databases.md) | 1 | SQL, schemas, pipelines and analysis |
| [Debugging and Testing](categories/debugging-and-testing.md) | 1 | Find the bug, prove the fix |
| [Design and Frontend](categories/design-and-frontend.md) | 1 | Interfaces that don't look like a template |
| [Development](categories/development.md) | 1 | Frameworks, languages and code quality |
| [Documents and Office](categories/documents-and-office.md) | 1 | PDFs, Word, Excel and slides |
| [Marketing and SEO](categories/marketing-and-seo.md) | 1 | Traffic, copy and conversions |
| [Planning and Productivity](categories/planning-and-productivity.md) | 1 | Think it through before you build it |
| [Research and Science](categories/research-and-science.md) | 1 | Papers, experiments and figures |
| [Security](categories/security.md) | 1 | Reviews, audits and safer code |
<!-- categories:end -->

## What's a skill?

A folder with a `SKILL.md` file inside. That file teaches Claude how to do one job well, like filling in PDFs or reviewing code. Claude reads it only when the job comes up, so you can keep plenty installed.

## Install one

Every listing gives you a line like this. Run it in your project folder:

```bash
npx skills add anthropics/skills --skill frontend-design -a claude-code
```

It uses the open source [skills CLI](https://github.com/vercel-labs/skills), which needs Node.js 22.20 or newer. The CLI sends anonymous usage data. Set `DISABLE_TELEMETRY=1` first if you'd rather it didn't.

No terminal? Download the skill's folder from its source link, zip it, and upload it in Claude's settings under skills.

## How a skill earns its spot

- It has a real `SKILL.md`, an open license, and a public source you can read.
- Its files pass a scan for the ugly stuff: scripts piped straight into a shell, hidden characters, instructions to deceive you, compiled files.
- It does something specific, and does it better than a one-line prompt would.
- No paid spots. Ever. And no more than 3 skills from one owner in a day, so nobody floods the list.

## Stay safe

A skill is instructions Claude will follow, and sometimes code it will run. The scan catches obvious problems. It can't prove a skill is safe, and authors can change a skill after it's listed. The search site marks the ones whose `SKILL.md` has changed.

So open the source before you install. Start with skills that have no code files. Never paste passwords or keys into one. More in [SECURITY.md](SECURITY.md).

## Use the data

The whole list is one file: [`skills.json`](https://shushantlakhyani.github.io/awesome-claude-skills/skills.json). No key, no signup. Build something with it.

## Add your skill

Made one? Found one? [Tell us about it](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml). It takes a minute, and you don't need to touch any code. Details are in [CONTRIBUTING.md](CONTRIBUTING.md).

## The fine print

This is an independent community project. It isn't made, sponsored or endorsed by Anthropic. Claude is a trademark of Anthropic.

The code and the list here are under the [MIT License](LICENSE). The skills are not ours: each belongs to its author, stays in its own repo and keeps its own license. Want yours taken down or corrected? See [DISCLAIMER.md](DISCLAIMER.md). What we collect about you: nothing. See [PRIVACY.md](PRIVACY.md).
