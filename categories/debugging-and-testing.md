# Debugging and Testing

Find the bug, prove the fix. [Back to the full list](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-claude-skills/).

## systematic-debugging

Stops Claude from guessing at fixes. It has to find the root cause first, then change one thing and prove it worked.

Try saying: *This test fails about one run in ten, find out why*

```bash
npx skills add obra/superpowers --skill systematic-debugging -a claude-code
```

[Source](https://github.com/obra/superpowers/tree/HEAD/skills/systematic-debugging) by obra/superpowers. MIT. 2 code files, read them first. Checked at [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/systematic-debugging) on 2026-12-29.

## test-driven-development

Keeps Claude honest about testing: it writes a failing test first, watches it fail, and only then writes the code to make it pass.

Try saying: *Add a retry to this upload function, test first.*

```bash
npx skills add obra/superpowers --skill test-driven-development -a claude-code
```

[Source](https://github.com/obra/superpowers/tree/HEAD/skills/test-driven-development) by obra/superpowers. MIT. No code files. Checked at [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/test-driven-development) on 2026-12-30.

## verification-before-completion

Stops Claude from saying something is fixed or passing until it has run the check and read the output.

Try saying: *Fix the failing login test and show me proof that it passes.*

```bash
npx skills add obra/superpowers --skill verification-before-completion -a claude-code
```

[Source](https://github.com/obra/superpowers/tree/HEAD/skills/verification-before-completion) by obra/superpowers. MIT. No code files. Checked at [522986d](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195/skills/verification-before-completion) on 2026-12-31.
