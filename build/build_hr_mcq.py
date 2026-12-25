#!/usr/bin/env python3
"""Build the Human Rights multiple choice practice tool: data/mcq-hr.json + hr-mcq/index.html.

The page is the Crime tool's template (crime-mcq/template.html) with the title, topics and
storage key swapped, so the two tools always look and work the same. Content is in hr_mcq_content.py.
"""
import json, re, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from hr_mcq_content import PAST, FIX, NEW
R = pathlib.Path(__file__).resolve().parent.parent

TOPICS = {1: ["What human rights are", "📜"], 2: ["Developing recognition", "🌱"], 3: ["Sovereignty & the world", "🌏"],
          4: ["Treaties & the Constitution", "🏛️"], 5: ["Protecting rights in Australia", "🇦🇺"]}
# syllabus tag of a past question -> topic
TOPIC_OF = {"hr.1.1": 1, "hr.1.3": 1, "hr.1.2": 2, "hr.3.1": 2,
            "hr.2.1": 3, "hr.2.2": 3, "hr.2.3": 3, "hr.2.4": 3, "hr.2.5": 3, "hr.2.6": 3,
            "hr.2.7": 4, "hr.2.8": 4,
            "hr.2.9": 5, "hr.2.10": 5, "hr.2.11": 5, "hr.2.12": 5, "hr.2.13": 5, "hr.2.14": 5}

items = json.load(open(R / "data/items-papers-tagged.json"))
items = items if isinstance(items, list) else items.get("items", items)
recs = json.load(open(R / "data/records.json"))
short = {k: v["short"] for k, v in recs.items()}
# data/records.json is not rebuilt with the Evidence Finder, so newer records are read from their own file
for f in (R / "evidence").glob("*/*.md"):
    if f.stem not in short:
        m = re.search(r"^short:\s*(.+)$", f.read_text(encoding="utf-8"), re.M)
        if m:
            short[f.stem] = m.group(1).strip()
clean = lambda s: re.sub(r"\s+", " ", s).strip()


def ev(ids):
    for i in ids:
        assert i in short, "unknown evidence id " + i
    return [{"id": i, "t": short[i]} for i in ids]


out = []
paper = [x for x in items if x["topic"] == "humanrights" and x["s"] == "I"]
missing = sorted((x["y"], x["q"]) for x in paper if (x["y"], x["q"]) not in PAST)
assert not missing, f"past questions with no explanation: {missing}"
for (y, q), (exp, ids) in PAST.items():
    it = [x for x in paper if x["y"] == y and x["q"] == q]
    assert len(it) == 1, (y, q)
    it = it[0]
    assert len(it["opts"]) == 4 and it["ans"] in "ABCD", (y, q)
    text, opts = clean(it["t"]), [clean(o[1]) for o in it["opts"]]
    if (y, q) in FIX:
        text, opts = FIX[(y, q)]
    tp = TOPIC_OF[it["core"][0]]
    out.append({"id": f"p{y}q{q}", "tp": tp, "src": f"Past HSC {y} Q{q}", "q": text, "o": opts,
                "a": "ABCD".index(it["ans"]), "x": exp, "ev": ev(ids)})
per = {}
for (t, q, c, w1, w2, w3, exp, ids) in NEW:
    per[t] = per.get(t, 0) + 1
    q, c, w1, w2, w3 = (re.sub(r"</?[ib]>", "", x) for x in (q, c, w1, w2, w3))   # the page shows questions and options as plain text
    out.append({"id": f"n{t}-{per[t]}", "tp": t, "src": "Practice question", "q": q, "o": [c, w1, w2, w3], "a": 0, "x": exp, "ev": ev(ids)})
ids_ = [q["id"] for q in out]
assert len(ids_) == len(set(ids_))
for q in out:
    assert len(set(q["o"])) == 4, q["id"]
    assert q["tp"] in TOPICS, q["id"]
out.sort(key=lambda q: (q["tp"], q["src"] != "Practice question", q["id"]))
json.dump(out, open(R / "data/mcq-hr.json", "w"), ensure_ascii=False, indent=1)

tpl = open(R / "crime-mcq/template.html", encoding="utf-8").read()


def swap(s, old, new, n=1):
    assert s.count(old) == n, f"template changed: expected {n} of {old!r}, found {s.count(old)}"
    return s.replace(old, new)


tpl = swap(tpl, "<title>Crime Multiple Choice Practice</title>", "<title>Human Rights Multiple Choice Practice</title>")
tpl = swap(tpl, "<h1>⚖️ Crime Multiple Choice Practice</h1><p>HSC Legal Studies · Section I style questions across all six Crime topics</p>",
           "<h1>🕊️ Human Rights Multiple Choice Practice</h1><p>HSC Legal Studies · Section I style questions across the whole Human Rights topic</p>")
m = re.search(r"const TOPICS=\{.*?\};", tpl)
assert m, "template changed: TOPICS"
tpl = tpl.replace(m.group(0), "const TOPICS=" + json.dumps(TOPICS, ensure_ascii=False, separators=(",", ":")) + ";")
tpl = swap(tpl, "const KEY='lsmcq-crime-v1';", "const KEY='lsmcq-hr-v1';")
tpl = swap(tpl, "new Set([1,2,3,4,5,6])", "new Set([1,2,3,4,5])", 2)
# the menu in the template is the Crime tool's; build_sitemenu.py writes this page's own
html = swap(tpl, "/*DATA*/[]", json.dumps(out, ensure_ascii=False, separators=(",", ":")))
(R / "hr-mcq").mkdir(exist_ok=True)
old = (R / "hr-mcq/index.html")
menu = re.search(r"[ \t]*<!-- SITEMENU:START.*?<!-- SITEMENU:END -->\n", old.read_text(encoding="utf-8"), re.S) if old.exists() else None
html = re.sub(r"[ \t]*<!-- SITEMENU:START.*?<!-- SITEMENU:END -->\n", lambda _: menu.group(0) if menu else "", html, count=1, flags=re.S)
old.write_text(html, encoding="utf-8")
print(len(out), "questions:", len(PAST), "past HSC,", len(NEW), "practice", {t: sum(1 for q in out if q["tp"] == t) for t in TOPICS})
