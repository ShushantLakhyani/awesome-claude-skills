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

## security-threat-model

Reads your code and writes a short threat model showing what is worth protecting, how someone could attack it and what to fix first.

Try saying: *Threat model the upload service in this repo.*

```bash
npx skills add openai/skills --skill security-threat-model -a claude-code
```

[Source](https://github.com/openai/skills/tree/HEAD/skills/.curated/security-threat-model) by openai/skills. Apache-2.0. No code files. Checked at [49f948f](https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/security-threat-model) on 2027-01-01.

## variant-analysis

Once you have found one bug, this helps you hunt down its cousins elsewhere in the code and decide which ones are real.

Try saying: *We found a missing permission check. Are there others like it?*

```bash
npx skills add trailofbits/skills --skill variant-analysis -a claude-code
```

[Source](https://github.com/trailofbits/skills/tree/HEAD/plugins/variant-analysis/skills/variant-analysis) by trailofbits/skills. CC-BY-SA-4.0. No code files. Checked at [c8b8821](https://github.com/trailofbits/skills/tree/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/plugins/variant-analysis/skills/variant-analysis) on 2027-01-02.
