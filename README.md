<div align="center">

# Awesome Claude Skills

**Stop digging through GitHub. Find a Claude skill that works, and install it in one line.**

[**Search every skill**](https://shushantlakhyani.github.io/awesome-claude-skills/) · [Browse by category](#browse-by-category) · [Submit a skill](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml) · [Follow by RSS](https://shushantlakhyani.github.io/awesome-claude-skills/feed.xml)

[![Search every Claude skill](docs/preview.png)](https://shushantlakhyani.github.io/awesome-claude-skills/)

<!-- count:start -->
**20 skills and counting.** Last update: 2026-12-30. Links last checked: 2026-12-30.
<!-- count:end -->

</div>

You know the feeling. Somebody posts "this Claude skill changed how I work", you save it, and a week later you can't find it. Or you find it, and the link is dead.

This repo is the fix. Up to 10 skills get added every day. An AI reviewer opens and scans each one before it's listed, and every link gets tested daily. If a skill disappears, it comes off the list.

If it saves you an hour, star it so you can find it again.

## Newest skills

<!-- latest:start -->
| Skill | What it does for you | By | License |
| :-- | :-- | :-- | :-- |
| [**humanizer**](https://github.com/blader/humanizer/tree/HEAD/skills/humanizer) | Takes a draft that sounds like a robot wrote it and makes it sound like you again, without changing your facts, numbers or point. | blader | MIT |
| [**internal-comms**](https://github.com/anthropics/skills/tree/HEAD/skills/internal-comms) | Gives your work updates, company newsletters and FAQ answers a clear shape, so you're not staring at a blank page on Friday afternoon. | anthropics | Apache-2.0 |
| [**canvas-design**](https://github.com/anthropics/skills/tree/HEAD/skills/canvas-design) | Makes posters and other still artwork as PNG or PDF files, starting from a short design idea and then drawing it out. | anthropics | Apache-2.0 |
| [**mcp-builder**](https://github.com/anthropics/skills/tree/HEAD/skills/mcp-builder) | A step by step guide for building an MCP server in Python or TypeScript, so Claude can work with a service or API you care about. | anthropics | Apache-2.0 |
| [**teach**](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/teach) | Turns a folder into your own little classroom, with short lessons, quizzes and notes on what you've learned so far. | mattpocock | MIT |
| [**cold-email**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/cold-email) | Helps you write short cold emails and follow-ups that sound like a person, and keep them out of the spam folder. | coreyhaines31 | MIT |
| [**pricing**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/pricing) | Helps you decide what to charge for software, how to split your plans, and how to raise prices without upsetting customers. | coreyhaines31 | MIT |
| [**test-driven-development**](https://github.com/obra/superpowers/tree/HEAD/skills/test-driven-development) | Keeps Claude honest about testing: it writes a failing test first, watches it fail, and only then writes the code to make it pass. | obra | MIT |
| [**playwright-cli**](https://github.com/microsoft/playwright-cli/tree/HEAD/skills/playwright-cli) | Lets Claude drive a real browser from the command line to click through your site, fill in forms and take screenshots. Needs the Playwright CLI. | microsoft | Apache-2.0 |
| [**fp-check**](https://github.com/trailofbits/skills/tree/HEAD/plugins/fp-check/skills/fp-check) | Checks whether a reported security bug is real by tracing how input reaches it, then gives a true or false positive verdict with evidence. | trailofbits | CC-BY-SA-4.0 |
<!-- latest:end -->

## Browse by category

<!-- categories:start -->
| Category | Skills | For when you want |
| :-- | --: | :-- |
| [AI and Agents](categories/ai-and-agents.md) | 2 | Build agents, MCP servers, prompts and more skills |
| [Business and Finance](categories/business-and-finance.md) | 1 | Sales, operations, planning and money |
| [Data and Databases](categories/data-and-databases.md) | 1 | SQL, schemas, pipelines and analysis |
| [Debugging and Testing](categories/debugging-and-testing.md) | 2 | Find the bug, prove the fix |
| [Design and Frontend](categories/design-and-frontend.md) | 1 | Interfaces that don't look like a template |
| [Development](categories/development.md) | 2 | Frameworks, languages and code quality |
| [Documents and Office](categories/documents-and-office.md) | 1 | PDFs, Word, Excel and slides |
| [Marketing and SEO](categories/marketing-and-seo.md) | 2 | Traffic, copy and conversions |
| [Media and Creative](categories/media-and-creative.md) | 1 | Video, images, audio and art |
| [Planning and Productivity](categories/planning-and-productivity.md) | 2 | Think it through before you build it |
| [Research and Science](categories/research-and-science.md) | 1 | Papers, experiments and figures |
| [Security](categories/security.md) | 2 | Reviews, audits and safer code |
| [Writing and Content](categories/writing-and-content.md) | 2 | Drafts, docs and editing |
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
