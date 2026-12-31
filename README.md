<div align="center">

# Awesome Claude Skills

**Stop digging through GitHub. Find a Claude skill that works, and install it in one line.**

[**Search every skill**](https://shushantlakhyani.github.io/awesome-claude-skills/) · [Browse by category](#browse-by-category) · [Submit a skill](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml) · [Follow by RSS](https://shushantlakhyani.github.io/awesome-claude-skills/feed.xml)

[![Search every Claude skill](docs/preview.png)](https://shushantlakhyani.github.io/awesome-claude-skills/)

<!-- count:start -->
**30 skills and counting.** Last update: 2026-12-31. Links last checked: 2026-12-31.
<!-- count:end -->

</div>

You know the feeling. Somebody posts "this Claude skill changed how I work", you save it, and a week later you can't find it. Or you find it, and the link is dead.

This repo is the fix. Up to 10 skills get added every day. An AI reviewer opens and scans each one before it's listed, and every link gets tested daily. If a skill disappears, it comes off the list.

If it saves you an hour, star it so you can find it again.

## Newest skills

<!-- latest:start -->
| Skill | What it does for you | By | License |
| :-- | :-- | :-- | :-- |
| [**contract-review**](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/small-business/skills/contract-review) | Reads an NDA or vendor contract, points out the risky clauses in plain English and suggests what to ask for instead. It is a business read, not legal advice. | anthropics | Apache-2.0 |
| [**invoice-chase**](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/small-business/skills/invoice-chase) | Finds overdue invoices and drafts reminders that are gentle for good customers and firmer for repeat late payers. Nothing goes out until you say so. | anthropics | Apache-2.0 |
| [**slack-gif-creator**](https://github.com/anthropics/skills/tree/HEAD/skills/slack-gif-creator) | Makes small animated GIFs and emoji for Slack, with helpers for smooth motion and a check that the size is right. | anthropics | Apache-2.0 |
| [**to-questionnaire**](https://github.com/mattpocock/skills/tree/HEAD/skills/productivity/to-questionnaire) | When someone else holds the answers you need, this turns your open decision into a short questionnaire you can send them. | mattpocock | MIT |
| [**pre-mortem**](https://github.com/phuryn/pm-skills/tree/HEAD/pm-execution/skills/pre-mortem) | Imagines your launch has failed and works backwards, sorting real risks from overblown ones and the worries nobody is saying out loud. | phuryn | MIT |
| [**copy-editing**](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/copy-editing) | Tightens copy you already have in focused passes for clarity, proof and tone, without rewriting your message or making up numbers. | coreyhaines31 | MIT |
| [**accessibility**](https://github.com/addyosmani/web-quality-skills/tree/HEAD/skills/accessibility) | Audits a web page against the WCAG 2.2 accessibility guidelines and shows how to fix problems with keyboard use, contrast, labels and screen readers. | addyosmani | MIT |
| [**adding-dbt-unit-test**](https://github.com/dbt-labs/dbt-agent-skills/tree/HEAD/skills/dbt/skills/adding-dbt-unit-test) | Writes dbt unit tests with small mock inputs and expected rows, so you can check your SQL logic before it reaches the warehouse. | dbt-labs | Apache-2.0 |
| [**stripe-best-practices**](https://github.com/stripe/ai/tree/HEAD/skills/stripe-best-practices) | Stripe's own guidance for picking the right API when you add payments, subscriptions, tax or marketplaces, with safe handling of keys and webhooks. | stripe | MIT |
| [**verification-before-completion**](https://github.com/obra/superpowers/tree/HEAD/skills/verification-before-completion) | Stops Claude from saying something is fixed or passing until it has run the check and read the output. | obra | MIT |
<!-- latest:end -->

## Browse by category

<!-- categories:start -->
| Category | Skills | For when you want |
| :-- | --: | :-- |
| [AI and Agents](categories/ai-and-agents.md) | 2 | Build agents, MCP servers, prompts and more skills |
| [Business and Finance](categories/business-and-finance.md) | 3 | Sales, operations, planning and money |
| [Data and Databases](categories/data-and-databases.md) | 2 | SQL, schemas, pipelines and analysis |
| [Debugging and Testing](categories/debugging-and-testing.md) | 3 | Find the bug, prove the fix |
| [Design and Frontend](categories/design-and-frontend.md) | 2 | Interfaces that don't look like a template |
| [Development](categories/development.md) | 3 | Frameworks, languages and code quality |
| [Documents and Office](categories/documents-and-office.md) | 1 | PDFs, Word, Excel and slides |
| [Marketing and SEO](categories/marketing-and-seo.md) | 2 | Traffic, copy and conversions |
| [Media and Creative](categories/media-and-creative.md) | 2 | Video, images, audio and art |
| [Planning and Productivity](categories/planning-and-productivity.md) | 4 | Think it through before you build it |
| [Research and Science](categories/research-and-science.md) | 1 | Papers, experiments and figures |
| [Security](categories/security.md) | 2 | Reviews, audits and safer code |
| [Writing and Content](categories/writing-and-content.md) | 3 | Drafts, docs and editing |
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
