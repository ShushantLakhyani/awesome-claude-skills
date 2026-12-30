# Security

Reviews, audits and safer code. [Back to the full list](../README.md) or [search everything](https://shushantlakhyani.github.io/awesome-claude-skills/).

## differential-review

A security review of a code change: what it touches, what it could break, whether tests cover it, and a written report.

Try saying: *Review this pull request for security problems*

```bash
npx skills add trailofbits/skills --skill differential-review -a claude-code
```

[Source](https://github.com/trailofbits/skills/tree/HEAD/plugins/differential-review/skills/differential-review) by trailofbits/skills. CC-BY-SA-4.0. No code files. Checked at [c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/differential-review/skills/differential-review) on 2026-12-29.

## fp-check

Checks whether a reported security bug is real by tracing how input reaches it, then gives a true or false positive verdict with evidence.

Try saying: *My scanner says line 88 has SQL injection. Is that actually real?*

```bash
npx skills add trailofbits/skills --skill fp-check -a claude-code
```

[Source](https://github.com/trailofbits/skills/tree/HEAD/plugins/fp-check/skills/fp-check) by trailofbits/skills. CC-BY-SA-4.0. No code files. Checked at [c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/fp-check/skills/fp-check) on 2026-12-30.
