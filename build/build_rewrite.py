#!/usr/bin/env python3
"""Build the Rewrite Lab (rewrite-lab/index.html) and the feedback sheet maker (rewrite-lab/teacher.html).

    python3 build/build_rewrite.py

Reads build/rewrite_content.py, checks its numbers against the Evidence Finder records, and adds the Shelter
questions and criteria from data/. Both pages hold their data; rebuild after any change.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from rewrite_content import COMMENTS, PRAISE

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
nums = lambda t: {n.replace(",", "").rstrip(".") for n in NUM.findall(t)}


def main():
    recs = {r["id"]: r for r in L.load_records()[0]}
    bad, codes = [], [c["c"] for c in COMMENTS]
    if len(set(codes)) != len(codes): bad.append("a letter code is used twice")
    for c in COMMENTS:
        miss = [r for r in c["rec"] if r not in recs]
        if miss: bad.append(f"{c['c']}: no record {miss}"); continue
        have = nums(" ".join(json.dumps(recs[r], ensure_ascii=False) for r in c["rec"]))
        old = {"1997"} if c["c"] == "T" else set()      # the out-of-date Act in the example is meant to be wrong
        for part in (c["ex"]["b"], c["ex"]["a"], c["ex"]["n"], c["tr"]["w"], c["tr"]["h"], c["tr"]["a"]):
            for n in nums(part) - have - old: bad.append(f"{c['c']}: {n} is not in its records")
        for part in (c["ex"]["a"], c["tr"]["a"]):
            if ":" in part: bad.append(f"{c['c']}: colon in a model")
        assert len(c["do"]) == 3 and c["src"] in ("script", "added")
    if bad:
        print("\n".join(bad)); sys.exit(1)
    guide = json.loads((ROOT / "data/guidelines.json").read_text(encoding="utf-8"))
    qs = []
    for it in json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8")):
        if it.get("topic") != "shelter": continue
        g = (guide.get(f"{it['y']}|{it['s']}|Q{it['q']}({it['part']})") or {}).get("criteria") or []
        qs.append(dict(id=f"{it['y']}{it['part']}", y=it["y"], q=it["q"], part=it["part"], m=it["m"], t=it["t"], bands=[dict(m=b["m"], b=b["b"]) for b in g[:5]]))
    qs.sort(key=lambda q: (-q["y"], q["part"]))
    slim = [{k: v for k, v in q.items() if k != "bands"} for q in qs]
    keep = [{k: v for k, v in c.items() if k != "rec"} for c in COMMENTS]
    for name, data in (("template.html", dict(comments=keep, questions=slim)), ("teacher-template.html", dict(comments=keep, praise=PRAISE, questions=qs))):
        data["builtAt"] = datetime.date.today().isoformat()
        tpl = (ROOT / "rewrite-lab" / name).read_text(encoding="utf-8")
        assert tpl.count("__DATA__") == 1
        out = ROOT / "rewrite-lab" / ("index.html" if name == "template.html" else "teacher.html")
        out.write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
        print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")
    print(f"{len(COMMENTS)} comments ({sum(c['src'] == 'script' for c in COMMENTS)} from marked scripts), {len(PRAISE)} praise comments, {len(qs)} questions")


if __name__ == "__main__":
    main()
