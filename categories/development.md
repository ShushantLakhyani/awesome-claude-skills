# Development

Frameworks, languages and code quality. [Back to the full list](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-claude-skills/).

## playwright-cli

Lets Claude drive a real browser from the command line to click through your site, fill in forms and take screenshots. Needs the Playwright CLI.

Try saying: *Open my local site, try the signup form and tell me what breaks.*

```bash
npx skills add microsoft/playwright-cli --skill playwright-cli -a claude-code
```

[Source](https://github.com/microsoft/playwright-cli/tree/HEAD/skills/playwright-cli) by microsoft/playwright-cli. Apache-2.0. No code files. Checked at [030f1f2](https://github.com/microsoft/playwright-cli/tree/030f1f2d2e9462631507ec8a4957d79d5f9ae5c5/skills/playwright-cli) on 2026-12-30. Can read an API key or token. Mentions installing packages. Mentions network requests.

## vercel-react-best-practices

Vercel's own performance rules for React and Next.js, sorted by impact, so Claude fixes the slow stuff that matters first.

Try saying: *Review this Next.js page and make it load faster*

```bash
npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices -a claude-code
```

[Source](https://github.com/vercel-labs/agent-skills/tree/HEAD/skills/react-best-practices) by vercel-labs/agent-skills. MIT. No code files. Checked at [18e8440](https://github.com/vercel-labs/agent-skills/tree/18e8440f8e9eebe072fe1617bf19af957e942a97/skills/react-best-practices) on 2026-12-29. Mentions installing packages. Mentions network requests.
