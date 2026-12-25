#!/usr/bin/env python3
"""Build the Introduction and Conclusion Lab (intro-lab/index.html) from intro-lab/template.html.

    python3 build/build_ends.py

Reads build/ends_content.py, checks it, and adds the Shelter questions from data/items-extended.json.
The page holds its data; rebuild after any change.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from ends_content import KINDS, KEEP, CUT, FAULTS, PAIRS, MODELS
from marker_content import FULL, EXTRA_QUESTIONS

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
nums = lambda t: {n.replace(",", "").rstrip(".") for n in NUM.findall(t)}
words = lambda t: len(t.split())


def main():
    recs = {r["id"]: r for r in L.load_records()[0]}
    real = {f["id"]: json.dumps(f, ensure_ascii=False) for f in FULL}
    qs = {f"{q['y']}{q['part']}": q for q in json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8")) if q.get("topic") == "shelter"}
    bad = []

    def figures(where, texts, rec):
        miss = [r for r in rec if r not in recs]
        if miss: bad.append(f"{where}: no record {miss}"); return
        have = nums(" ".join(json.dumps(recs[r], ensure_ascii=False) for r in rec))
        for n in set().union(*(nums(t) for t in texts)) - have: bad.append(f"{where}: {n} is not in its records")

    for c in CUT:
        if c.get("real"):
            for t, _ in c["s"]:
                if t not in real[c["real"]]: bad.append(f"{c['id']}: not in {c['real']}: {t[:50]}")
        else: figures(c["id"], [t for t, _ in c["s"]], c.get("rec", []))
        kinds = [k for _, k in c["s"]]
        if set(kinds) - set(KINDS) or "answer" not in kinds: bad.append(f"{c['id']}: kinds")
        if ":" in c["fix"] or words(c["fix"]) > 80: bad.append(f"{c['id']}: fix has a colon or {words(c['fix'])} words")
        if c.get("q") and c["q"] not in qs: bad.append(f"{c['id']}: question")
    for n, p in enumerate(PAIRS, 1):
        if p.get("real"):
            for t in (p["i"], p["c"]):
                if t not in real[p["real"]]: bad.append(f"pair {n}: not in {p['real']}")
        else: figures(f"pair {n}", [p["i"], p["c"], p["fix"]], p.get("rec", []))
        if p["f"] not in [f[0] for f in FAULTS] or ":" in p["fix"]: bad.append(f"pair {n}: fault or colon")
        if not p.get("real") and p.get("q") not in qs: bad.append(f"pair {n}: question")
    for k, (i, c) in MODELS.items():
        if k not in qs: bad.append(f"model {k}: no question")
        for part, t in (("introduction", i), ("conclusion", c)):
            if ":" in t or not 40 <= words(t) <= 80: bad.append(f"model {k}: {part} has a colon or {words(t)} words")
            figures(f"model {k}", [t], [])
    if bad:
        print("\n".join(bad)); sys.exit(1)
    ql = sorted((dict(id=k, y=q["y"], n=f"{q['q']}({q['part']})", t=q["t"]) for k, q in qs.items()), key=lambda q: (-q["y"], q["n"]))
    task = {f["id"]: EXTRA_QUESTIONS[f["qid"]]["t"] for f in FULL if f.get("qid") in EXTRA_QUESTIONS}
    keep = lambda d: {**{k: v for k, v in d.items() if k != "rec"}, **({"qt": task[d["real"]]} if d.get("real") else {})}
    data = dict(builtAt=datetime.date.today().isoformat(), kinds=KINDS, keep=KEEP, cut=[keep(c) for c in CUT], faults=FAULTS, pairs=[keep(p) for p in PAIRS], models=MODELS, questions=ql)
    tpl = (ROOT / "intro-lab/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    page = ROOT / "intro-lab/index.html"
    page.write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
    print(f"{len(CUT)} introductions to cut, {len(PAIRS)} pairs, {len(MODELS)} model pairs, {len(ql)} questions; wrote {page.relative_to(ROOT)} ({page.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
