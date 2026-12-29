# Security

## Before you install any skill

- Open the source and read `SKILL.md`. If it asks Claude to do something unrelated to its job, walk away.
- Read every code file it ships. If you can't, pick a skill with no code files.
- Install it in one project first, not everywhere.
- Keep Claude's permission prompts on, and don't hand a skill passwords or keys it doesn't clearly need.

## What our scan does, and doesn't

It reads each skill's files as text and blocks a listing for things like piping a download into a shell, running decoded text, hidden characters, instructions to deceive the user, compiled files, or a missing license. It never runs the skill.

It can miss things. Each listing records the exact commit that was scanned. The install command fetches the newest version, which may be different.

## Report a dangerous skill

If it's harming people right now, [open an issue](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=fix-listing.yml) so others see it. Also report it to the skill's author and to GitHub.

## Report a hole in this repo or its site

Please use a [private security report](https://github.com/ShushantLakhyani/awesome-claude-skills/security/advisories/new), not a public issue.
