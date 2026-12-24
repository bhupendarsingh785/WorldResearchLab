#!/usr/bin/env python3
"""lab.py — SEETAL research lab ka toolkit.

Research karna aasan ho — queue, template, check, index, aur fetch tools.

    python3 research/lab.py list                 # queue dekho
    python3 research/lab.py new "topic"          # naya research note
    python3 research/lab.py done <slug>          # complete mark karo
    python3 research/lab.py check                # sab docs ki jaanch
    python3 research/lab.py index                # INDEX.md banao
    python3 research/lab.py gh "query"           # GitHub repo search
    python3 research/lab.py hf "query"           # HuggingFace dataset search
    python3 research/lab.py wiki "title"         # Hindi Wikipedia summary
    python3 research/lab.py browser              # Chromium: docs render + source links
    python3 research/lab.py verify               # Independent verification (docs + 278 formulas)
    python3 research/lab.py brief                # lab ki haalat ek nazar me
    python3 research/lab.py dashboard            # dashboard.html
    python3 research/lab.py search "query"       # notes me dhundo

Niyam (research/README.md): yahan sirf research — code baad me.
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

LAB = os.path.dirname(os.path.abspath(__file__))
QUEUE = os.path.join(LAB, "QUEUE.md")
INDEX = os.path.join(LAB, "INDEX.md")
TEMPLATE = os.path.join(LAB, "_template.md")
UA = "SeetalResearchLab/1.0 (https://github.com/bhupendarsingh785/seetal-llm-2)"


def _read(p):
    with open(p, encoding="utf-8") as fh:
        return fh.read()


def _write(p, s):
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(s)


AUDIT = os.path.join(LAB, "AUDIT.log")


def _audit(action, detail=""):
    """Audit trail — kaun kab kya kiya (ELN standard)."""
    try:
        with open(AUDIT, "a", encoding="utf-8") as fh:
            fh.write(f"{time.strftime('%Y-%m-%dT%H:%M:%S')} {action} {detail}\n")
    except Exception:
        pass


def _slug(topic):
    s = topic.lower().strip()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s or "note"


# ── QUEUE ─────────────────────────────────────────────────────────
def queue_rows():
    """QUEUE.md ke rows -> [{'done': bool, 'slug': str, 'text': str}]"""
    if not os.path.exists(QUEUE):
        return []
    rows = []
    for ln in _read(QUEUE).splitlines():
        m = re.match(r"\s*[-*]\s*\[( |x|X)\]\s*(.+)$", ln)
        if m:
            done = m.group(1).lower() == "x"
            text = m.group(2).strip()
            rows.append({"done": done, "text": text, "slug": _slug(text)})
    return rows


def cmd_list(_a):
    rows = queue_rows()
    if not rows:
        print("queue khaali — `lab.py new \"topic\"` se shuru karo")
        return 0
    for r in rows:
        print(f"  [{'x' if r['done'] else ' '}] {r['text']}")
    open_n = sum(1 for r in rows if not r["done"])
    print(f"\n  {len(rows)} total · {open_n} baaki · {len(rows)-open_n} complete")
    return 0


def cmd_new(a):
    topic = " ".join(a.topic)
    slug = _slug(topic)
    path = os.path.join(LAB, slug.upper().replace("-", "_") + ".md")
    if os.path.exists(path):
        print(f"pehle se hai: {os.path.basename(path)}")
    else:
        tmpl = _read(TEMPLATE) if os.path.exists(TEMPLATE) else "# {topic}\n"
        _write(path, tmpl.replace("{topic}", topic)
                          .replace("{date}", time.strftime("%Y-%m-%d")))
        print(f"note bana: research/{os.path.basename(path)}")
        _audit("new", os.path.basename(path))
    if not any(r["slug"] == slug for r in queue_rows()):
        with open(QUEUE, "a", encoding="utf-8") as fh:
            fh.write(f"- [ ] {topic}\n")
        print("queue me joda")
    return 0


def cmd_done(a):
    slug = _slug(a.slug)
    if not os.path.exists(QUEUE):
        print("QUEUE.md nahi hai")
        return 1
    lines = _read(QUEUE).splitlines()
    hit = False
    for i, ln in enumerate(lines):
        m = re.match(r"\s*[-*]\s*\[( |x|X)\]\s*(.+)$", ln)
        if m and _slug(m.group(2)) == slug:
            lines[i] = ln.replace("[ ]", "[x]", 1)
            hit = True
    if not hit:
        print(f"queue me nahi mila: {slug}")
        return 1
    _write(QUEUE, "\n".join(lines) + "\n")
    _audit("done", slug)
    print(f"done: {slug}")
    return 0


# ── CHECK — research note ki sehat ────────────────────────────────
def check_doc(path):
    """Ek doc ke problems (list of str). Khaali list = theek."""
    name = os.path.basename(path)
    # archive/charter docs — research note nahi, structure rule alag
    if name in ("README.md", "INDEX.md", "QUEUE.md", "_template.md",
                "FAILED.md", "LAB-CHARTER.md", "EXPERIMENTS.md", "NEEDS.md",
                "METHODS.md", "GRAPH.md", "EVIDENCE.md"):
        return []  # structure docs / generated (GRAPH, EVIDENCE)
    s = _read(path)
    probs = []
    if not s.lstrip().startswith("# "):
        probs.append("title (# ) nahi hai")
    if not re.search(r"(?i)sources?|source:", s):
        probs.append("sources section nahi hai")
    if not re.search(r"(?i)humare liye|humare kaam", s):
        probs.append("'humare liye' section nahi hai")
    if not re.search(r"20\d\d", s):
        probs.append("date nahi hai")
    if len(s) < 500:
        probs.append(f"bahut chhota ({len(s)} chars)")
    return probs


def cmd_check(_a):
    files = sorted(f for f in os.listdir(LAB) if f.endswith(".md"))
    bad = 0
    for f in files:
        probs = check_doc(os.path.join(LAB, f))
        if probs:
            bad += 1
            print(f"  FAIL {f}")
            for p in probs:
                print(f"       - {p}")
        else:
            print(f"  ok   {f}")
    print(f"\n{len(files)-bad}/{len(files)} docs theek")
    return 1 if bad else 0


# ── INDEX ─────────────────────────────────────────────────────────
def cmd_index(_a):
    rows = []
    for f in sorted(os.listdir(LAB)):
        if not f.endswith(".md") or f in ("INDEX.md", "README.md", "QUEUE.md",
                                           "_template.md"):
            continue
        s = _read(os.path.join(LAB, f))
        title = next((ln[2:].strip() for ln in s.splitlines()
                      if ln.startswith("# ")), f)
        dates = re.findall(r"20\d\d-\d\d-\d\d", s)
        rows.append((f, title, dates[-1] if dates else "-", len(s)))
    out = ["# Research index (auto — lab.py index)", ""]
    out.append("| file | title | date | size |")
    out.append("|---|---|---|---|")
    for f, t, d, n in rows:
        out.append(f"| `{f}` | {t} | {d} | {n} |")
    q = queue_rows()
    out.append("")
    out.append(f"Queue: {sum(1 for r in q if not r['done'])} baaki · "
               f"{sum(1 for r in q if r['done'])} complete")
    _write(INDEX, "\n".join(out) + "\n")
    _audit("index", f"{len(rows)} docs")
    print(f"INDEX.md likha ({len(rows)} docs)")
    return 0


# ── FETCH TOOLS ───────────────────────────────────────────────────
def _get(url, timeout=30):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8"))


def cmd_gh(a):
    q = urllib.parse.quote(" ".join(a.query))
    d = _get(f"https://api.github.com/search/repositories?q={q}&sort=stars&per_page=10")
    for r in d.get("items", [])[:10]:
        lic = (r.get("license") or {}).get("spdx_id") or "-"
        print(f"  {r['full_name']:45s} ⭐{r['stargazers_count']:6d} {lic:12s} "
              f"{(r.get('description') or '')[:60]}")
    print(f"  total: {d.get('total_count', 0)}")
    return 0


def cmd_hf(a):
    q = urllib.parse.quote(" ".join(a.query))
    d = _get(f"https://huggingface.co/api/datasets?search={q}&limit=10")
    for x in d[:10]:
        print(f"  {x.get('id', '?'):50s} dl {x.get('downloads', 0)}")
    return 0


def cmd_wiki(a):
    title = urllib.parse.quote(" ".join(a.query))
    u = ("https://hi.wikipedia.org/w/api.php?action=query&prop=extracts"
         f"&explaintext=1&exintro=1&titles={title}&format=json")
    d = _get(u)
    pages = d.get("query", {}).get("pages", {})
    for p in pages.values():
        print(p.get("title"), "—")
        print((p.get("extract") or "(khaali)")[:1500])
    return 0


def cmd_browser(_a):
    """Chromium se research docs + allowlisted sources jaancho."""
    import subprocess
    js = os.path.join(LAB, "browser_check.js")
    if not os.path.exists(js):
        print("browser_check.js nahi mila")
        return 1
    r = subprocess.run(["node", js], cwd=LAB)
    return r.returncode


def cmd_verify(_a):
    """Independent Verification Department — docs + 278 formula bank."""
    import subprocess
    r = subprocess.run([sys.executable, os.path.join(LAB, "verify.py")], cwd=LAB)
    return r.returncode


def _jload(name):
    p = os.path.join(LAB, name)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def cmd_brief(_a):
    """Lab ki haalat — ek nazar me."""
    rows = queue_rows()
    docs = [f for f in os.listdir(LAB) if f.endswith(".md")]
    depts = os.listdir(os.path.join(LAB, "departments")) if os.path.isdir(
        os.path.join(LAB, "departments")) else []
    ver = _jload("verification.json") or {}
    br = _jload("browser-check.json") or {}
    print("WORLD RESEARCH LAB — brief")
    print(f"  docs: {len(docs)} · departments: {len([d for d in depts if d != 'README.md'])}")
    print(f"  queue: {sum(1 for r in rows if not r['done'])} baaki / {len(rows)} total")
    print(f"  verification: {'ALL OK' if ver.get('all_ok') else 'nahi chala / fail'}")
    print(f"  browser check: {'ok' if br.get('ok') else 'nahi chala / fail'}")
    for r in rows:
        if not r["done"]:
            print(f"    [ ] {r['text']}")
    return 0


def cmd_dashboard(_a):
    """dashboard.html — lab ka poora naksha ek page me."""
    rows = queue_rows()
    ver = _jload("verification.json") or {}
    br = _jload("browser-check.json") or {}
    docs = []
    for f in sorted(os.listdir(LAB)):
        if f.endswith(".md") and f not in ("README.md", "INDEX.md", "QUEUE.md",
                                            "_template.md"):
            s = _read(os.path.join(LAB, f))
            title = next((ln[2:].strip() for ln in s.splitlines()
                          if ln.startswith("# ")), f)
            docs.append((f, title, len(s)))
    depts = []
    dd = os.path.join(LAB, "departments")
    if os.path.isdir(dd):
        for f in sorted(os.listdir(dd)):
            if f.endswith(".md") and f != "README.md":
                s = _read(os.path.join(dd, f))
                depts.append((f[:-3], next((ln[2:].strip() for ln in s.splitlines()
                                            if ln.startswith("# ")), f)))

    h = ['<!doctype html><html><head><meta charset="utf-8"><title>WorldResearchLab</title>',
         '<style>body{font-family:system-ui,sans-serif;margin:24px;max-width:1000px}',
         'table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;',
         'padding:4px 8px;text-align:left}h2{margin-top:28px}.ok{color:#0a0}',
         '.no{color:#c00}</style></head><body><h1>WorldResearchLab</h1>']
    h.append(f'<p>docs {len(docs)} · departments {len(depts)} · queue '
             f'{sum(1 for r in rows if not r["done"])} baaki</p>')
    h.append('<h2>Queue</h2><ul>')
    for r in rows:
        h.append(f'<li>{"[x]" if r["done"] else "[ ]"} {r["text"]}</li>')
    h.append('</ul><h2>Departments</h2><table><tr><th>department</th><th>title</th></tr>')
    for k, t in depts:
        h.append(f'<tr><td>{k}</td><td>{t}</td></tr>')
    h.append('</table><h2>Research notes</h2><table><tr><th>file</th><th>title</th><th>size</th></tr>')
    for f, t, n in docs:
        h.append(f'<tr><td>{f}</td><td>{t}</td><td>{n}</td></tr>')
    h.append('</table><h2>Verification</h2><p class="%s">%s</p>' % (
        'ok' if ver.get('all_ok') else 'no',
        'ALL OK' if ver.get('all_ok') else 'fail / nahi chala'))
    h.append('<p>browser check: %s</p>' % ('ok' if br.get('ok') else 'fail / nahi chala'))
    h.append('</body></html>')
    out = os.path.join(LAB, "dashboard.html")
    _write(out, "\n".join(h))
    _audit("dashboard", f"{len(docs)} docs")
    print(f"dashboard.html likha ({len(docs)} docs, {len(depts)} departments)")
    return 0


def cmd_search(a):
    """FAIR 'Findable' — notes me dhundo (lexical)."""
    import glob
    q = " ".join(a.query).lower()
    terms = [t for t in q.split() if len(t) > 1]
    if not terms:
        print("query chhota hai")
        return 1
    hits = []
    for f in sorted(glob.glob(os.path.join(LAB, "*.md")) +
                    glob.glob(os.path.join(LAB, "departments", "*.md"))):
        s = _read(f).lower()
        score = sum(s.count(t) for t in terms)
        if score:
            hits.append((score, os.path.basename(f)))
    hits.sort(reverse=True)
    for sc, f in hits[:15]:
        print(f"  {sc:4d}  {f}")
    print(f"  {len(hits)} file me mila (top 15 dikhaye)")
    return 0


def cmd_method(a):
    """METHODS.md se checklist dikhao — deep research / learning / think / analysis."""
    mp = os.path.join(LAB, "METHODS.md")
    if not os.path.exists(mp):
        print("METHODS.md nahi mila")
        return 1
    text = _read(mp)
    sections = re.split(r"^## ", text, flags=re.M)[1:]
    want = " ".join(getattr(a, "name", []) or []).lower().strip()
    if not want:
        for sec in sections:
            head = sec.splitlines()[0].strip()
            print("  -", head)
        print("\n  lab.py method research|learning|think|analysis")
        return 0
    for sec in sections:
        if want in sec.splitlines()[0].lower():
            print("## " + sec.rstrip())
            return 0
    print(f"nahi mila: {want}")
    return 1


# ---------------------------------------------------------------------------
# Queue ke pending items (24 Dec 2026): knowledge graph, evidence store,
# reproducibility check.
# ---------------------------------------------------------------------------

_META = {"README.md", "INDEX.md", "_template.md", "METHODS.md", "NEEDS.md",
         "QUEUE.md", "FAILED.md", "EXPERIMENTS.md", "LAB-CHARTER.md",
         "GRAPH.md", "EVIDENCE.md"}

_STOP = {"that", "this", "with", "from", "have", "been", "will", "they",
         "their", "there", "which", "about", "into", "than", "then", "also",
         "more", "most", "some", "such", "only", "over", "very", "when",
         "what", "were", "where", "these", "those", "other", "after", "before"}


def _note_files():
    import glob
    return [f for f in sorted(glob.glob(os.path.join(LAB, "*.md")))
            if os.path.basename(f) not in _META]


def _keywords(text):
    import re
    ws = re.findall(r"[a-zA-Z][a-zA-Z0-9_+-]{4,}", text.lower())
    return {w for w in ws if w not in _STOP}


def cmd_graph(a):
    """Knowledge graph — notes ke beech rishte (shared terms)."""
    notes = _note_files()
    kws = {os.path.basename(f): _keywords(_read(f)) for f in notes}
    edges = []
    names = list(kws)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            shared = kws[names[i]] & kws[names[j]]
            if len(shared) >= 8:
                edges.append((names[i], names[j], len(shared), sorted(shared)[:5]))
    edges.sort(key=lambda e: -e[2])
    lines = ["# Knowledge graph — notes ke beech rishte", "",
             f"Notes: {len(names)} · edges (shared terms >= 8): {len(edges)}", "",
             "| note A | note B | shared | kuch shared terms |", "|---|---|---|---|"]
    for a_, b_, n, terms in edges:
        lines.append(f"| {a_} | {b_} | {n} | {', '.join(terms)} |")
    out = os.path.join(LAB, "GRAPH.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"GRAPH.md: {len(names)} notes, {len(edges)} edges")
    return 0


def cmd_evidence(a):
    """Evidence store — claim -> source -> confidence (notes ke Sources se)."""
    import re
    rows = []
    for f in _note_files():
        t = _read(f)
        name = os.path.basename(f)
        m = re.search(r"^## Sources\s*$(.*?)(?=^## |\Z)", t, flags=re.M | re.S)
        srcs = []
        if m:
            for ln in m.group(1).splitlines():
                ln = ln.strip()
                if ln.startswith(("- ", "* ")) and len(ln) > 4:
                    srcs.append(ln[2:].strip())
        conf = "—"
        mc = re.search(r"Confidence[:*\s]+(high|medium|low)", t, flags=re.I)
        if mc:
            conf = mc.group(1).lower()
        rows.append((name, len(srcs), conf, srcs[:2]))
    rows.sort(key=lambda r: -r[1])
    lines = ["# Evidence store — claim -> source -> confidence", "",
             "| note | #sources | confidence | top sources |", "|---|---|---|---|"]
    for name, n, conf, top in rows:
        # source ko beech me mat kaato (URL tootta tha — 24 Dec 2026)
        lines.append(f"| {name} | {n} | {conf} | {'; '.join(top)} |")
    out = os.path.join(LAB, "EVIDENCE.md")
    open(out, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print(f"EVIDENCE.md: {len(rows)} notes")
    return 0


def cmd_repro(a):
    """Reproducibility check — note me likhi command ka file hai ya nahi."""
    import re
    missing, found = [], 0
    for f in _note_files():
        t = _read(f)
        for ln in t.splitlines():
            ln = ln.strip()
            if not re.match(r"(python3|node|bash)\s", ln):
                continue
            found += 1
            parts = ln.split()
            target = parts[1] if len(parts) > 1 else ""
            if not target or target.startswith("-"):
                continue
            cand = os.path.join(LAB, target)
            if os.path.exists(cand):
                continue
            if target.endswith((".py", ".js")) and not os.path.exists(cand):
                missing.append((os.path.basename(f), ln[:80]))
    print(f"commands: {found} | missing file: {len(missing)}")
    for n, c in missing[:15]:
        print(f"  {n}: {c}")
    return 1 if missing else 0


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(prog="lab.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list").set_defaults(fn=cmd_list)
    p = sub.add_parser("new"); p.add_argument("topic", nargs="+"); p.set_defaults(fn=cmd_new)
    p = sub.add_parser("done"); p.add_argument("slug"); p.set_defaults(fn=cmd_done)
    sub.add_parser("check").set_defaults(fn=cmd_check)
    sub.add_parser("index").set_defaults(fn=cmd_index)
    p = sub.add_parser("gh"); p.add_argument("query", nargs="+"); p.set_defaults(fn=cmd_gh)
    p = sub.add_parser("hf"); p.add_argument("query", nargs="+"); p.set_defaults(fn=cmd_hf)
    p = sub.add_parser("wiki"); p.add_argument("query", nargs="+"); p.set_defaults(fn=cmd_wiki)
    sub.add_parser("browser").set_defaults(fn=cmd_browser)
    sub.add_parser("verify").set_defaults(fn=cmd_verify)
    sub.add_parser("brief").set_defaults(fn=cmd_brief)
    sub.add_parser("dashboard").set_defaults(fn=cmd_dashboard)
    p = sub.add_parser("search"); p.add_argument("query", nargs="+"); p.set_defaults(fn=cmd_search)
    p = sub.add_parser("method"); p.add_argument("name", nargs="*"); p.set_defaults(fn=cmd_method)
    sub.add_parser("graph").set_defaults(fn=cmd_graph)
    sub.add_parser("evidence").set_defaults(fn=cmd_evidence)
    sub.add_parser("repro").set_defaults(fn=cmd_repro)
    a = ap.parse_args(argv)
    return a.fn(a)


if __name__ == "__main__":
    sys.exit(main())
