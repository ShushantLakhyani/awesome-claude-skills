<div align="center">

# Awesome Claude Skills

**Stop digging through GitHub. Find a Claude skill that works, and install it in one line.**

[**Search every skill**](https://shushantlakhyani.github.io/awesome-claude-skills/) · [Browse by category](#browse-by-category) · [Submit a skill](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml) · [Follow by RSS](https://shushantlakhyani.github.io/awesome-claude-skills/feed.xml)

[![Search every Claude skill](docs/preview.png)](https://shushantlakhyani.github.io/awesome-claude-skills/)

<!-- count:start -->
**50 skills and counting.** Last update: 2027-01-02. Links last checked: 2027-01-02.
<!-- count:end -->

</div>

You know the feeling. Somebody posts "this Claude skill changed how I work", you save it, and a week later you can't find it. Or you find it, and the link is dead.

This repo is the fix. Up to 10 skills get added every day. An AI reviewer opens and scans each one before it's listed, and every link gets tested daily. If a skill disappears, it comes off the list.

If it saves you an hour, star it so you can find it again.

## Newest skills

<!-- latest:start -->
| Skill | What it does for you | By | License |
| :-- | :-- | :-- | :-- |
| [**audit-xls**](https://github.com/anthropics/financial-services/tree/HEAD/plugins/agent-plugins/model-builder/skills/audit-xls) | Checks a spreadsheet for broken formulas, hard-coded numbers and totals that do not tie out, then lists each problem cell before changing anything. | anthropics | Apache-2.0 |
| [**3-statement-model**](https://github.com/anthropics/financial-services/tree/HEAD/plugins/agent-plugins/model-builder/skills/3-statement-model) | Fills in a three statement financial model template with live formulas, pausing after each stage so you can check that it balances. | anthropics | Apache-2.0 |
| [**career-document-architect**](https://github.com/lyndonkl/claude/tree/HEAD/skills/career-document-architect) | Drafts or reviews the documents for academic applications, such as research and teaching statements and CVs, against what the call asks for. | lyndonkl | MIT |
| [**animation-vocabulary**](https://github.com/emilkowalski/skills/tree/HEAD/skills/animation-vocabulary) | Gives you the proper name for a movement you can only describe, so you know what to ask a designer or Claude for. | emilkowalski | MIT |
| [**gsap-scrolltrigger**](https://github.com/greensock/gsap-skills/tree/HEAD/skills/gsap-scrolltrigger) | GSAP's own guide to animations that respond to scrolling, including pinned sections, parallax and sideways scroll effects. | greensock | MIT |
| [**diagnosing-bugs**](https://github.com/mattpocock/skills/tree/HEAD/skills/engineering/diagnosing-bugs) | Makes Claude build a quick test that reproduces your bug before it guesses at a cause, then narrow it down one step at a time. | mattpocock | MIT |
| [**launch**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/launch) | Helps you plan a product or feature launch, from checking it is ready to choosing channels, Product Hunt preparation and what to do afterwards. | coreyhaines31 | MIT |
| [**interview-me**](https://github.com/addyosmani/agent-skills/tree/HEAD/skills/interview-me) | Asks you one question at a time, each with its best guess, until it is clear what you really want before anything gets made. | addyosmani | MIT |
| [**prisma-client-api**](https://github.com/prisma/skills/tree/HEAD/prisma-client-api) | Prisma's own reference for reading and writing data with Prisma Client, including filters, relations, transactions and safe raw SQL. | prisma | MIT |
| [**variant-analysis**](https://github.com/trailofbits/skills/tree/HEAD/plugins/variant-analysis/skills/variant-analysis) | Once you have found one bug, this helps you hunt down its cousins elsewhere in the code and decide which ones are real. | trailofbits | CC-BY-SA-4.0 |
<!-- latest:end -->

## Browse by category

<!-- categories:start -->
| Category | Skills | For when you want |
| :-- | --: | :-- |
| [AI and Agents](categories/ai-and-agents.md) | 2 | Build agents, MCP servers, prompts and more skills |
| [Business and Finance](categories/business-and-finance.md) | 6 | Sales, operations, planning and money |
| [Data and Databases](categories/data-and-databases.md) | 4 | SQL, schemas, pipelines and analysis |
| [Debugging and Testing](categories/debugging-and-testing.md) | 4 | Find the bug, prove the fix |
| [Design and Frontend](categories/design-and-frontend.md) | 5 | Interfaces that don't look like a template |
| [Development](categories/development.md) | 3 | Frameworks, languages and code quality |
| [DevOps and Cloud](categories/devops-and-cloud.md) | 2 | Deploys, infrastructure and monitoring |
| [Documents and Office](categories/documents-and-office.md) | 2 | PDFs, Word, Excel and slides |
| [Marketing and SEO](categories/marketing-and-seo.md) | 4 | Traffic, copy and conversions |
| [Media and Creative](categories/media-and-creative.md) | 2 | Video, images, audio and art |
| [Planning and Productivity](categories/planning-and-productivity.md) | 6 | Think it through before you build it |
| [Research and Science](categories/research-and-science.md) | 1 | Papers, experiments and figures |
| [Security](categories/security.md) | 4 | Reviews, audits and safer code |
| [Writing and Content](categories/writing-and-content.md) | 5 | Drafts, docs and editing |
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
