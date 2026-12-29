# Add a skill

**The easy way:** [fill in this form](https://github.com/ShushantLakhyani/awesome-claude-skills/issues/new?template=submit-skill.yml). The daily run looks at suggestions first. If the skill passes, it's listed and your issue closes on its own.

**What gets in:** a public GitHub repo with a `SKILL.md`, an open license, and one job done well.

**What doesn't:** empty wrappers around a one-line prompt, copies of somebody else's skill, anything that needs you to trust hidden code, and anything built to harm, deceive or spam people. Payment never gets a skill listed.

Suggesting your own work is fine. Just say it's yours.

## Prefer a pull request?

You need Python 3.10 or newer and git. Nothing else.

```bash
python3 scripts/catalog.py add OWNER/REPO path/to/skill --category "Development" --summary "What it does, in plain words." --try "A request that shows it off"
```

```bash
python3 scripts/catalog.py validate
```

Don't edit the lists by hand. They're built from `data/skills.json`. Write the summary yourself instead of copying the author's.

By contributing, you agree that your contribution is under this repo's [MIT License](LICENSE). Be kind to people here. Harassment, spam and personal attacks get removed.
