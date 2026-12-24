#!/usr/bin/env python3
"""Build Evidence Recall (evidence-recall/index.html) from evidence-recall/template.html.

    python3 build/build_recall.py

Reads build/recall_content.py and checks it against the Evidence Finder records.
The page holds its data; rebuild after any change.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from recall_content import CARDS, FIX, TOPICS, KINDS

WORDS = {"two": "2", "three": "3", "five": "5", "six": "6", "ten": "10", "twelve": "12", "one": "1"}
NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")


def nums(t):
    return {n.replace(",", "").rstrip(".") for n in NUM.findall(t)}


def main():
    recs = {r["id"]: r for r in L.load_records()[0]}
    bad = []
    topics = [t[0] for t in TOPICS]
    seen = set()
    for c in CARDS:
        i = c["id"]
        if i in seen: bad.append(f"{i}: twice")
        seen.add(i)
        if i not in recs: bad.append(f"{i}: no such record"); continue
        if c["t"] not in topics or c["k"] not in KINDS: bad.append(f"{i}: topic or kind")
        src = " ".join(json.dumps(recs[x], ensure_ascii=False) for x in [i] + c.get("also", []))
        have = nums(src)
        for f in ("a", "use", "q", "clue", "note", "name"):
            for n in nums(c.get(f, "")) - have:
                bad.append(f"{i}: {f} has {n}, which is not in the record")
        for w in (w for w in WORDS if re.search(rf"\b{w}\b", c["a"], re.I)):
            if not re.search(rf"\b{w}\b", src, re.I) and WORDS[w] not in have: bad.append(f"{i}: answer says {w}, not in the record")
        low = c["clue"].lower()
        if any(y in c["clue"] for y in c["yr"]): bad.append(f"{i}: the clue gives the year")
        if all(any(re.search(rf"\b{re.escape(w)}\b", low) for w in g) for g in c["need"]): bad.append(f"{i}: the clue gives the name")
        if ":" in c["use"]: bad.append(f"{i}: colon in the model sentence")
        for k in c["keys"]:
            if not re.search(k, c["a"], re.I): bad.append(f"{i}: the model answer misses its own key {k}")
    for f in FIX:
        if f["card"] not in seen: bad.append(f"fix: {f['bad']}")
        n = next(c["name"] for c in CARDS if c["id"] == f["card"])
        if bool(f.get("ok")) != (n == f["bad"]): bad.append(f"fix: ok flag wrong for {f['bad']}")
    if bad:
        print("\n".join(bad)); sys.exit(1)
    data = dict(builtAt=datetime.date.today().isoformat(), topics=TOPICS, kinds=KINDS, cards=CARDS, fix=FIX)
    tpl = (ROOT / "evidence-recall/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = ROOT / "evidence-recall/index.html"
    out.write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    print(f"{len(CARDS)} cards ({sum(1 for c in CARDS if c.get('core'))} in the starter set), {len(FIX)} citations to fix")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
