<div align="center">

# Awesome Claude Skills

**Stop digging through GitHub. Find a Claude skill that works, and install it in one line.**

[**Search every skill**](https://shushantlakhyani.github.io/awesome-claude-skills/) · [Browse by category](#browse-by-category) · [Submit a skill](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml) · [Follow by RSS](https://shushantlakhyani.github.io/awesome-claude-skills/feed.xml)

[![Search every Claude skill](docs/preview.png)](https://shushantlakhyani.github.io/awesome-claude-skills/)

<!-- count:start -->
**40 skills and counting.** Last update: 2027-01-01. Links last checked: 2027-01-01.
<!-- count:end -->

</div>

You know the feeling. Somebody posts "this Claude skill changed how I work", you save it, and a week later you can't find it. Or you find it, and the link is dead.

This repo is the fix. Up to 10 skills get added every day. An AI reviewer opens and scans each one before it's listed, and every link gets tested daily. If a skill disappears, it comes off the list.

If it saves you an hour, star it so you can find it again.

## Newest skills

<!-- latest:start -->
| Skill | What it does for you | By | License |
| :-- | :-- | :-- | :-- |
| [**difficult-workplace-conversations**](https://github.com/softaworks/agent-toolkit/tree/HEAD/skills/difficult-workplace-conversations) | Helps you get ready for a hard talk at work, from sorting out what actually happened to how to open, listen and follow up afterwards. | softaworks | MIT |
| [**call-prep**](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/sales/skills/call-prep) | Puts together a one page brief before a customer call, with who is attending, what has happened so far and good questions to ask. | anthropics | Apache-2.0 |
| [**customer-research**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/customer-research) | Helps you find out what customers really think, from reading interviews and reviews to planning new ones, and says how sure you can be. | coreyhaines31 | MIT |
| [**mermaid-diagrams**](https://github.com/softaworks/agent-toolkit/tree/HEAD/skills/mermaid-diagrams) | Turns a description into a diagram written in Mermaid, such as a flowchart, sequence diagram or database map that GitHub can display. | softaworks | MIT |
| [**crafting-effective-readmes**](https://github.com/softaworks/agent-toolkit/tree/HEAD/skills/crafting-effective-readmes) | Helps you write a README for the people who will actually read it, with templates for open source, team and personal projects. | softaworks | MIT |
| [**security-threat-model**](https://github.com/openai/skills/tree/HEAD/skills/.curated/security-threat-model) | Reads your code and writes a short threat model showing what is worth protecting, how someone could attack it and what to fix first. | openai | Apache-2.0 |
| [**gh-fix-ci**](https://github.com/openai/skills/tree/HEAD/skills/.curated/gh-fix-ci) | Finds why the checks on your pull request are failing in GitHub Actions, shows the relevant log lines and fixes them once you approve. Needs the gh tool. | openai | Apache-2.0 |
| [**netlify-deploy**](https://github.com/netlify/context-and-tools/tree/HEAD/skills/netlify-deploy) | Netlify's own guide to shipping a site, with preview links, settings for each branch and what to do when a deploy fails. | netlify | MIT |
| [**clickhouse-best-practices**](https://github.com/ClickHouse/agent-skills/tree/HEAD/skills/clickhouse-best-practices) | ClickHouse's own rules for designing tables, writing queries and loading data, so Claude can check your setup and say which rule it broke. | ClickHouse | Apache-2.0 |
| [**react-email**](https://github.com/resend/resend-skills/tree/HEAD/skills/react-email) | Builds HTML emails with React components that hold up across mail apps, like welcome notes, password resets and receipts. | resend | MIT |
<!-- latest:end -->

## Browse by category

<!-- categories:start -->
| Category | Skills | For when you want |
| :-- | --: | :-- |
| [AI and Agents](categories/ai-and-agents.md) | 2 | Build agents, MCP servers, prompts and more skills |
| [Business and Finance](categories/business-and-finance.md) | 4 | Sales, operations, planning and money |
| [Data and Databases](categories/data-and-databases.md) | 3 | SQL, schemas, pipelines and analysis |
| [Debugging and Testing](categories/debugging-and-testing.md) | 3 | Find the bug, prove the fix |
| [Design and Frontend](categories/design-and-frontend.md) | 3 | Interfaces that don't look like a template |
| [Development](categories/development.md) | 3 | Frameworks, languages and code quality |
| [DevOps and Cloud](categories/devops-and-cloud.md) | 2 | Deploys, infrastructure and monitoring |
| [Documents and Office](categories/documents-and-office.md) | 2 | PDFs, Word, Excel and slides |
| [Marketing and SEO](categories/marketing-and-seo.md) | 3 | Traffic, copy and conversions |
| [Media and Creative](categories/media-and-creative.md) | 2 | Video, images, audio and art |
| [Planning and Productivity](categories/planning-and-productivity.md) | 5 | Think it through before you build it |
| [Research and Science](categories/research-and-science.md) | 1 | Papers, experiments and figures |
| [Security](categories/security.md) | 3 | Reviews, audits and safer code |
| [Writing and Content](categories/writing-and-content.md) | 4 | Drafts, docs and editing |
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
