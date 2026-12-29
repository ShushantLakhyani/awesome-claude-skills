"use strict";
const $ = (id) => document.getElementById(id);
const el = (tag, cls, text) => {
  const node = document.createElement(tag);
  if (cls) node.className = cls;
  if (text) node.textContent = text;
  return node;
};
let skills = [];

function card(s) {
  const li = el("li");
  const h = el("h2");
  const a = el("a", "", s.name);
  a.href = s.url;
  h.append(a);
  const code = s.code_files ? `${s.code_files} code file${s.code_files === 1 ? "" : "s"}` : "No code files";
  const row = el("div", "cmd");
  const cmd = el("code", "", s.install);
  cmd.tabIndex = 0;
  const copy = el("button", "", "Copy");
  copy.type = "button";
  copy.setAttribute("aria-label", `Copy install command for ${s.name}`);
  copy.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(s.install);
      copy.textContent = "Copied";
    } catch {
      getSelection().selectAllChildren(cmd);
      copy.textContent = "Selected";
    }
    setTimeout(() => { copy.textContent = "Copy"; }, 1500);
  });
  row.append(cmd, copy);
  li.append(h, el("p", "", s.summary), el("p", "try", `Try: “${s.try}”`),
    el("p", "meta", [s.repo.split("/")[0], s.category, s.license, code].join(" · ")));
  if (s.notes.length) li.append(el("p", "meta", s.notes.join(". ") + "."));
  if (s.changed) {
    const p = el("p", "warn", "Changed since we checked it. ");
    const old = el("a", "", "See the version we checked");
    old.href = s.reviewed_url;
    p.append(old);
    li.append(p);
  }
  li.append(row);
  return li;
}

function render() {
  const query = $("q").value.trim();
  const words = query.toLowerCase().split(/\s+/).filter(Boolean);
  const cat = $("cat").value;
  const found = skills.filter((s) =>
    (!cat || s.category === cat) && (!$("nocode").checked || !s.code_files) && words.every((w) => s.text.includes(w)));
  found.sort($("sort").value === "name"
    ? (a, b) => a.name.localeCompare(b.name)
    : (a, b) => b.added.localeCompare(a.added));
  // Matches in the name come first.
  if (words.length) found.sort((a, b) => words.some((w) => b.name.includes(w)) - words.some((w) => a.name.includes(w)));
  $("list").replaceChildren(...found.map(card));
  $("status").textContent = found.length
    ? `${found.length} of ${skills.length} skills`
    : "Nothing matches yet. Try a shorter word, or clear the filters.";
  const params = new URLSearchParams();
  if (query) params.set("q", query);
  if (cat) params.set("category", cat);
  history.replaceState(null, "", params.size ? `?${params}` : location.pathname);
}

async function start() {
  try {
    const res = await fetch("skills.json");
    if (!res.ok) throw new Error(res.status);
    skills = (await res.json()).skills;
  } catch {
    $("status").textContent = "The list didn't load. Refresh the page to try again.";
    return;
  }
  for (const s of skills) s.text = [s.name, s.summary, s.try, s.category, s.repo].join(" ").toLowerCase();
  for (const c of [...new Set(skills.map((s) => s.category))].sort()) $("cat").append(new Option(c, c));
  const params = new URLSearchParams(location.search);
  $("q").value = params.get("q") || "";
  $("cat").value = params.get("category") || "";
  if ($("cat").selectedIndex < 0) $("cat").value = "";
  for (const id of ["q", "cat", "sort", "nocode"]) $(id).addEventListener("input", render);
  render();
}
start();
