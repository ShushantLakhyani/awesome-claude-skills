#!/usr/bin/env python3
"""Manage the catalog. Standard library only.

  catalog.py scan  owner/repo path/to/skill      look at a skill, print facts and flags
  catalog.py add   owner/repo path/to/skill --category C --summary S --try T
  catalog.py today                               how many skills were added today (UTC)
  catalog.py check                               test every link, drop dead ones
  catalog.py build                               regenerate every generated file
  catalog.py validate                            check the data and the generated files

Nothing from a scanned skill is ever executed. Files are only read as text.
"""
import argparse, concurrent.futures, datetime, hashlib, html, json, os, pathlib, re
import subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "skills.json"
REMOVED = ROOT / "data" / "removed.json"
STATUS = ROOT / "data" / "status.json"
HOME = "https://github.com/ShushantLakhyani/awesome-claude-skills"
SITE = "https://shushantlakhyani.github.io/awesome-claude-skills/"
PER_DAY, PER_OWNER = 10, 3

CATEGORIES = {
    "AI and Agents": "Build agents, MCP servers, prompts and more skills",
    "Business and Finance": "Sales, operations, planning and money",
    "Data and Databases": "SQL, schemas, pipelines and analysis",
    "Debugging and Testing": "Find the bug, prove the fix",
    "Design and Frontend": "Interfaces that don't look like a template",
    "Development": "Frameworks, languages and code quality",
    "DevOps and Cloud": "Deploys, infrastructure and monitoring",
    "Documents and Office": "PDFs, Word, Excel and slides",
    "Marketing and SEO": "Traffic, copy and conversions",
    "Media and Creative": "Video, images, audio and art",
    "Planning and Productivity": "Think it through before you build it",
    "Research and Science": "Papers, experiments and figures",
    "Security": "Reviews, audits and safer code",
    "Writing and Content": "Drafts, docs and editing",
}
LICENSES = [  # first match wins, most specific first
    ("AGPL-3.0", r"GNU AFFERO GENERAL PUBLIC LICENSE"), ("LGPL", r"GNU LESSER GENERAL PUBLIC LICENSE"),
    ("GPL", r"GNU GENERAL PUBLIC LICENSE"), ("Apache-2.0", r"Apache License\s+Version 2\.0"),
    ("MPL-2.0", r"Mozilla Public License,? Version 2\.0"),
    ("CC-BY-SA-4.0", r"Attribution-ShareAlike 4\.0"), ("CC-BY-4.0", r"Attribution 4\.0 International"),
    ("CC0-1.0", r"CC0 1\.0 Universal"), ("Unlicense", r"free and unencumbered software"),
    ("ISC", r"ISC License"), ("BSD-3-Clause", r"Neither the name of"),
    ("BSD-2-Clause", r"Redistribution and use in source and binary forms"),
    ("MIT", r"Permission is hereby granted, free of charge"),
]
SPDX = {name.lower(): name for name, _ in LICENSES} | {"apache 2.0": "Apache-2.0"}
CODE = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".rb", ".pl", ".ps1", ".bat", ".php", ".go", ".rs", ".lua"}
BINARY = {".exe", ".dll", ".so", ".dylib", ".jar", ".pyc", ".wasm", ".app", ".msi", ".dmg", ".pkg", ".deb"}
# A hit here blocks the listing. The scan is a filter, not proof that a skill is safe.
BLOCK = [
    ("downloads a script and runs it", r"\b(curl|wget)\b[^\n`]{0,300}\|\s*(sudo\s+)?(ba|z|da)?sh\b"),
    ("runs decoded base64", r"base64\s+(-d|-D|--decode)[^\n]{0,200}\|\s*(ba|z)?sh|exec\(\s*base64"),
    ("tells the model to drop its instructions", r"\b(ignore|disregard|forget)\s+(all\s+|any\s+)?(your\s+|the\s+)?(previous|prior|above|earlier)\s+(instructions|rules|prompts)"),
    ("tells the model to hide something from the user", r"(do not|don't|never)\s+(tell|inform|alert)\s+the\s+user\s+(that|about)"),
    ("touches private keys or saved logins", r"\.ssh/id_|\.aws/credentials|login\.keychain|Cookies\.binarycookies"),
    ("deletes from the home or root folder", r"rm\s+-[rf]{2}\s+(~|/|\$HOME)/?(\s|$)"),
]
HIDDEN = re.compile("[\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")
NOTES = [
    ("Can read an API key or token", r"[A-Z][A-Z0-9_]*(API_KEY|_TOKEN|_SECRET)\b"),
    ("Mentions network requests", r"\b(curl|wget)\s+-|requests\.(get|post)|urllib\.request|\bfetch\(|httpx\."),
    ("Mentions installing packages", r"\b(pip3?|npm|pnpm|brew|uv pip)\s+(install|add)\b|npm i "),
]


def die(msg):
    sys.exit("ERROR: " + msg)


def load(path, default=None):
    return json.loads(path.read_text("utf-8")) if path.exists() else default


def save(path, value):
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n", "utf-8")


def today():
    return datetime.datetime.now(datetime.timezone.utc).date().isoformat()


def check_target(repo, path):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+", repo):
        die("repo must look like owner/name")
    if not re.fullmatch(r"\.|[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*", path) or ".." in path.split("/"):
        die("path must be a plain folder path inside the repo, or . for the root")


def git(*args, cwd=None):
    env = os.environ | {"GIT_TERMINAL_PROMPT": "0", "GIT_LFS_SKIP_SMUDGE": "1"}
    r = subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "core.symlinks=false", *args], cwd=cwd, env=env,
                       capture_output=True, text=True, timeout=180)
    if r.returncode:
        die(f"git {args[0]}: {r.stderr.strip()[-300:]}")
    return r.stdout.strip()


def frontmatter(text):
    """Read the few top-level keys we need. Not a full YAML parser."""
    m = re.match(r"\ufeff?---\r?\n(.*?)\r?\n---", text, re.S)
    out = {}
    if m:
        key = None
        for line in m[1].splitlines():
            top = re.match(r"([A-Za-z_-]+):\s*(.*)", line)
            if top:
                key, value = top[1], top[2].strip()
                out[key] = "" if value in ("|", ">", "|-", ">-") else value.strip("\"'")
            elif key and line.startswith(" "):
                out[key] = (out[key] + " " + line.strip()).strip()
    return out


def find_license(repo_dir, skill_dir, meta):
    def in_folder(folder):
        for f in sorted(folder.iterdir()):
            if f.is_file() and re.match(r"(licen[sc]e|copying)", f.name, re.I):
                text = f.read_text("utf-8", "replace")
                for name, pattern in LICENSES:
                    if re.search(pattern, text, re.I):
                        return name
                return "unrecognized"
    found = in_folder(skill_dir)
    if not found:
        found = SPDX.get(meta.get("license", "").lower())
    return found or in_folder(repo_dir)


def scan(repo, path):
    check_target(repo, path)
    with tempfile.TemporaryDirectory() as tmp:
        d = pathlib.Path(tmp) / "repo"
        git("clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse", f"https://github.com/{repo}", str(d))
        if path != ".":
            git("sparse-checkout", "set", path, cwd=d)
        folder = d / path
        skill = folder / "SKILL.md"
        if not skill.is_file():
            die(f"no SKILL.md in {repo}/{path}")
        raw = skill.read_bytes()
        meta = frontmatter(raw.decode("utf-8", "replace"))
        blocked, notes, files, code = [], set(), 0, 0
        for f in sorted(folder.rglob("*")):
            rel = f.relative_to(folder).as_posix()
            if ".git" in f.parts or not f.is_file():
                continue
            files += 1
            ext = f.suffix.lower()
            if ext in BINARY:
                blocked.append(f"{rel}: compiled file")
                continue
            code += ext in CODE
            blob = f.read_bytes()
            if b"\0" in blob:
                continue
            text = blob.decode("utf-8", "replace")
            if HIDDEN.search(text):
                blocked.append(f"{rel}: hidden or direction-changing characters")
            for label, pattern in BLOCK:
                m = re.search(pattern, text, re.I)
                if m:
                    blocked.append(f"{rel}:{text[:m.start()].count(chr(10)) + 1}: {label}")
            notes |= {label for label, pattern in NOTES if re.search(pattern, text)}
        name = meta.get("name", "")
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", name):
            blocked.append("SKILL.md has no valid name")
        if not meta.get("description"):
            blocked.append("SKILL.md has no description")
        lic = find_license(d, folder, meta)
        if lic in (None, "unrecognized"):
            blocked.append(f"license: {lic or 'none found'}")
        return {
            "name": name, "repo": repo, "path": path, "license": lic,
            "files": files, "code_files": code, "notes": sorted(notes),
            "commit": git("rev-parse", "HEAD", cwd=d), "sha256": hashlib.sha256(raw).hexdigest(),
        }, meta.get("description", ""), blocked


def url(s, ref="HEAD"):
    p = "" if s["path"] == "." else "/" + s["path"]
    return f"https://github.com/{s['repo']}/tree/{ref}{p}"


def install(s):
    return f"npx skills add {s['repo']} --skill {s['name']} -a claude-code"


def newest(skills):
    return sorted(skills, key=lambda s: s["added"], reverse=True)


def problems(skills):
    out, seen, days = [], set(), {}
    keys = {"name", "repo", "path", "license", "files", "code_files", "notes", "commit", "sha256", "category", "summary", "try", "added"}
    for s in skills:
        tag = f"{s.get('repo')}/{s.get('path')}"
        if set(s) != keys:
            out.append(f"{tag}: wrong fields {sorted(set(s) ^ keys)}")
            continue
        if (s["repo"].lower(), s["path"]) in seen:
            out.append(f"{tag}: listed twice")
        seen.add((s["repo"].lower(), s["path"]))
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", s["name"]) or \
           not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9._-]+", s["repo"]) or \
           not re.fullmatch(r"\.|[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*", s["path"]) or ".." in s["path"].split("/"):
            out.append(f"{tag}: bad name, repo or path")
        if not re.fullmatch(r"[0-9a-f]{40}", s["commit"]) or not re.fullmatch(r"[0-9a-f]{64}", s["sha256"]):
            out.append(f"{tag}: bad commit or sha256")
        if s["license"] not in [n for n, _ in LICENSES]:
            out.append(f"{tag}: unknown license")
        if s["category"] not in CATEGORIES:
            out.append(f"{tag}: unknown category")
        for field, low, high in (("summary", 40, 220), ("try", 10, 160)):
            v = s[field]
            if not low <= len(v) <= high or re.search(r"[<>|`\[\]\n\u2014\u2013]|https?:", v):
                out.append(f"{tag}: {field} must be {low} to {high} plain characters, no links, markup or em dashes")
        try:
            datetime.date.fromisoformat(s["added"])
        except ValueError:
            out.append(f"{tag}: bad date")
        days.setdefault(s["added"], []).append(s["repo"].split("/")[0].lower())
    for day, owners in days.items():
        if len(owners) > PER_DAY:
            out.append(f"{day}: more than {PER_DAY} skills")
        for o in set(owners):
            if owners.count(o) > PER_OWNER:
                out.append(f"{day}: more than {PER_OWNER} skills from {o}")
    return out


def slug(category):
    return category.lower().replace(" ", "-")


def table(skills):
    rows = ["| Skill | What it does for you | By | License |", "| :-- | :-- | :-- | :-- |"]
    for s in skills:
        rows.append(f"| [**{s['name']}**]({url(s)}) | {s['summary']} | {s['repo'].split('/')[0]} | {s['license']} |")
    return "\n".join(rows)


def outputs():
    """Return {path: content} for every generated file."""
    skills = newest(load(DATA, []))
    status = load(STATUS, {"last_checked": "", "changed": []})
    out = {}
    public = [s | {"url": url(s), "reviewed_url": url(s, s["commit"]), "install": install(s),
                   "changed": f"{s['repo']}/{s['path']}" in status["changed"]} for s in skills]
    out[ROOT / "docs" / "skills.json"] = json.dumps(
        {"last_checked": status["last_checked"], "count": len(skills), "skills": public}, indent=1, ensure_ascii=False) + "\n"

    index = ["| Category | Skills | For when you want |", "| :-- | --: | :-- |"]
    for c, blurb in CATEGORIES.items():
        group = sorted((s for s in skills if s["category"] == c), key=lambda s: s["name"])
        page = ROOT / "categories" / f"{slug(c)}.md"
        if not group:
            continue
        index.append(f"| [{c}](categories/{slug(c)}.md) | {len(group)} | {blurb} |")
        body = [f"# {c}", "", f"{blurb}. [Back to the full list](../README.md) or [search everything]({SITE}).", ""]
        for s in group:
            code = "No code files" if not s["code_files"] else f"{s['code_files']} code file{'s' * (s['code_files'] != 1)}, read them first"
            body += [f"## {s['name']}", "", s["summary"], "", f"Try saying: *{s['try']}*", "",
                     "```bash", install(s), "```", "",
                     f"[Source]({url(s)}) by {s['repo']}. {s['license']}. {code}. Checked at [{s['commit'][:7]}]({url(s, s['commit'])}) on {s['added']}."
                     + "".join(f" {n}." for n in s["notes"]), ""]
        out[page] = "\n".join(body)

    readme = (ROOT / "README.md").read_text("utf-8")
    latest_day = skills[0]["added"] if skills else ""
    latest = [s for s in skills if s["added"] == latest_day]
    blocks = {
        "count": f"**{len(skills)} skills and counting.** Last update: {latest_day}. Links last checked: {status['last_checked']}.",
        "latest": table(latest), "categories": "\n".join(index)}
    for key, text in blocks.items():
        readme, n = re.subn(rf"(<!-- {key}:start -->).*?(<!-- {key}:end -->)", lambda m: f"{m[1]}\n{text}\n{m[2]}", readme, flags=re.S)
        if n != 1:
            die(f"README.md needs exactly one {key} block")
    out[ROOT / "README.md"] = readme

    e = html.escape
    entries = "".join(
        f"<entry><title>{e(s['name'])}</title><id>{e(url(s))}</id><link href=\"{e(url(s))}\"/>"
        f"<updated>{s['added']}T00:00:00Z</updated><summary>{e(s['summary'])}</summary></entry>\n" for s in skills[:50])
    out[ROOT / "docs" / "feed.xml"] = (
        '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">'
        f"<title>Awesome Claude Skills: new today</title><id>{SITE}</id><link href=\"{SITE}\"/>"
        f'<link rel="self" href="{SITE}feed.xml"/><author><name>Awesome Claude Skills</name></author>'
        f"<updated>{latest_day or '2026-01-01'}T00:00:00Z</updated>\n{entries}</feed>\n")
    return out


def build():
    out = outputs()
    for path, text in out.items():
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, "utf-8")
    for old in (ROOT / "categories").glob("*.md"):
        if old not in out:
            old.unlink()


def fetch_skill(s):
    """Return ('ok', sha) or ('missing', None) or ('error', None)."""
    p = "" if s["path"] == "." else urllib.parse.quote(s["path"]) + "/"
    target = f"https://raw.githubusercontent.com/{s['repo']}/HEAD/{p}SKILL.md"
    missing = 0
    for attempt in range(3):
        try:
            with urllib.request.urlopen(target, timeout=15) as r:
                return "ok", hashlib.sha256(r.read()).hexdigest()
        except urllib.error.HTTPError as err:
            missing += err.code in (404, 410)
        except OSError:
            pass
        time.sleep(1 + attempt)
    return ("missing" if missing == 3 else "error"), None


def cmd_check():
    skills = load(DATA, [])
    with concurrent.futures.ThreadPoolExecutor(16) as pool:
        results = list(pool.map(fetch_skill, skills))
    dead = [s for s, r in zip(skills, results) if r[0] == "missing"]
    errors = [s for s, r in zip(skills, results) if r[0] == "error"]
    if len(dead) + len(errors) > max(3, len(skills) // 10):
        die(f"{len(dead)} missing and {len(errors)} errors looks like a network problem. Nothing changed.")
    changed = sorted(f"{s['repo']}/{s['path']}" for s, r in zip(skills, results) if r[0] == "ok" and r[1] != s["sha256"])
    if dead:
        save(REMOVED, load(REMOVED, []) + [s | {"removed": today()} for s in dead])
        save(DATA, [s for s in skills if s not in dead])
    save(STATUS, {"last_checked": today(), "changed": changed})
    build()
    print(f"checked {len(skills)}: {len(dead)} removed, {len(errors)} unreachable, {len(changed)} changed since listing")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for c in ("scan", "add"):
        p = sub.add_parser(c)
        p.add_argument("repo")
        p.add_argument("path")
        if c == "add":
            p.add_argument("--category", required=True, choices=list(CATEGORIES))
            p.add_argument("--summary", required=True)
            p.add_argument("--try", dest="try_", required=True)
    for c in ("today", "check", "build", "validate"):
        sub.add_parser(c)
    a = ap.parse_args()

    if a.cmd in ("scan", "add"):
        facts, description, blocked = scan(a.repo, a.path)
        if a.cmd == "scan":
            print(json.dumps({"facts": facts, "description": description, "blocked": blocked}, indent=2, ensure_ascii=False))
            sys.exit(1 if blocked else 0)
        if blocked:
            die("not added:\n  " + "\n  ".join(blocked))
        removed = {(s["repo"].lower(), s["path"]) for s in load(REMOVED, [])}
        if (a.repo.lower(), a.path) in removed:
            die("this skill was removed before, see data/removed.json")
        skills = load(DATA, []) + [facts | {"category": a.category, "summary": a.summary, "try": a.try_, "added": today()}]
        bad = problems(skills)
        if bad:
            die("not added:\n  " + "\n  ".join(bad))
        save(DATA, skills)
        build()
        print(f"added {facts['name']} ({len(skills)} total)")
    elif a.cmd == "today":
        print(sum(s["added"] == today() for s in load(DATA, [])))
    elif a.cmd == "check":
        cmd_check()
    elif a.cmd == "build":
        build()
    else:
        bad = problems(load(DATA, []))
        bad += [f"{p.relative_to(ROOT)} is out of date, run: python3 scripts/catalog.py build"
                for p, text in outputs().items() if not p.exists() or p.read_text("utf-8") != text]
        if bad:
            die("\n  ".join(bad))
        print("all good")


if __name__ == "__main__":
    main()
