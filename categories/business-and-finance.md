# Business and Finance

Sales, operations, planning and money. [Back to the full list](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-claude-skills/).

## 3-statement-model

Fills in a three statement financial model template with live formulas, pausing after each stage so you can check that it balances.

Try saying: *Fill in this model template using our last three years of accounts.*

```bash
npx skills add anthropics/financial-services --skill 3-statement-model -a claude-code
```

[Source](https://github.com/anthropics/financial-services/tree/HEAD/plugins/agent-plugins/model-builder/skills/3-statement-model) by anthropics/financial-services. Apache-2.0. No code files. Checked at [18162e3](https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/model-builder/skills/3-statement-model) on 2027-01-02.

## audit-xls

Checks a spreadsheet for broken formulas, hard-coded numbers and totals that do not tie out, then lists each problem cell before changing anything.

Try saying: *My budget sheet totals look wrong. Can you check the formulas?*

```bash
npx skills add anthropics/financial-services --skill audit-xls -a claude-code
```

[Source](https://github.com/anthropics/financial-services/tree/HEAD/plugins/agent-plugins/model-builder/skills/audit-xls) by anthropics/financial-services. Apache-2.0. No code files. Checked at [18162e3](https://github.com/anthropics/financial-services/tree/18162e3e891fc005e5e44523e392e73a1a202da8/plugins/agent-plugins/model-builder/skills/audit-xls) on 2027-01-02.

## call-prep

Puts together a one page brief before a customer call, with who is attending, what has happened so far and good questions to ask.

Try saying: *Prep me for tomorrow's call. Here are my notes and the last emails.*

```bash
npx skills add anthropics/knowledge-work-plugins --skill call-prep -a claude-code
```

[Source](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/sales/skills/call-prep) by anthropics/knowledge-work-plugins. Apache-2.0. No code files. Checked at [cda82fc](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/sales/skills/call-prep) on 2027-01-01.

## contract-review

Reads an NDA or vendor contract, points out the risky clauses in plain English and suggests what to ask for instead. It is a business read, not legal advice.

Try saying: *Review this vendor agreement and tell me what to push back on.*

```bash
npx skills add anthropics/knowledge-work-plugins --skill contract-review -a claude-code
```

[Source](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/small-business/skills/contract-review) by anthropics/knowledge-work-plugins. Apache-2.0. No code files. Checked at [cda82fc](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/contract-review) on 2026-12-31.

## invoice-chase

Finds overdue invoices and drafts reminders that are gentle for good customers and firmer for repeat late payers. Nothing goes out until you say so.

Try saying: *Who owes me money? Here is my overdue invoices spreadsheet.*

```bash
npx skills add anthropics/knowledge-work-plugins --skill invoice-chase -a claude-code
```

[Source](https://github.com/anthropics/knowledge-work-plugins/tree/HEAD/small-business/skills/invoice-chase) by anthropics/knowledge-work-plugins. Apache-2.0. No code files. Checked at [cda82fc](https://github.com/anthropics/knowledge-work-plugins/tree/cda82fc853026cda5cfac488ea6d931cf5c89859/small-business/skills/invoice-chase) on 2026-12-31.

## pricing

Helps you decide what to charge for software, how to split your plans, and how to raise prices without upsetting customers.

Try saying: *I charge 9 dollars a month and want to raise it. How should I roll that out?*

```bash
npx skills add coreyhaines31/marketingskills --skill pricing -a claude-code
```

[Source](https://github.com/coreyhaines31/marketingskills/tree/HEAD/skills/pricing) by coreyhaines31/marketingskills. MIT. No code files. Checked at [47035bb](https://github.com/coreyhaines31/marketingskills/tree/47035bbd89c1b472dc54c011189d234d68e9c234/skills/pricing) on 2026-12-30.
