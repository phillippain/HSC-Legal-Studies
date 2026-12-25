#!/usr/bin/env python3
"""Build the Counterpoint Trainer (counterpoint/index.html) from counterpoint/template.html.

    python3 build/build_counter.py

Reads build/counter_content.py and checks it against the Evidence Finder records.
The page holds its data; rebuild after any change.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from counter_content import ROUNDS, TOPICS, FAULTS, SPOT

NUM = re.compile(r"\d[\d,]*(?:\.\d+)?")
nums = lambda t: {n.replace(",", "").rstrip(".") for n in NUM.findall(t)}


def main():
    recs = {r["id"]: r for r in L.load_records()[0]}
    text = lambda i: json.dumps(recs[i], ensure_ascii=False)
    qs = {f"{q['y']}{q['part']}": q for q in json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8")) if q.get("topic") == "shelter"}
    bad, out = [], []
    for r in ROUNDS:
        i, cards = r["id"], [r["a"], r["b"]] + r["opts"]
        for c in cards:
            if c["rec"] and c["rec"] not in recs: bad.append(f"{i}: no record {c['rec']}")
            if not c["rec"] and c.get("k") != "vague": bad.append(f"{i}: {c['name']} has no record")
        if bad: continue
        for c in cards:
            if c["rec"]:
                for n in nums(c["name"] + " " + c["fact"]) - nums(text(c["rec"])): bad.append(f"{i}: {n} is not in {c['rec']}")
        have = nums(text(r["a"]["rec"]) + text(r["b"]["rec"]))
        for f in ("wa", "wb", "care", "ma", "mb", "pa", "pb"):
            for n in nums(r[f]) - have: bad.append(f"{i}: {f} has {n}, which is not in its records")
        for f, s in (("ma", r["ma"]), ("mb", r["mb"])):
            if ":" in s: bad.append(f"{i}: colon in {f}")
            for k in ("ka", "kb"):
                if not re.search(r[k], s, re.I): bad.append(f"{i}: {f} misses {k}")
        if len(r["opts"]) != 3 or r["side"] not in ("for", "against"): bad.append(f"{i}: options or side")
        if r["q"] not in qs: bad.append(f"{i}: no question {r['q']}"); continue
        q = qs[r["q"]]
        out.append({**r, "q": dict(y=q["y"], n=f"{q['q']}({q['part']})", t=q["t"])})
    for n, s in enumerate(SPOT):
        have = nums("".join(text(i) for i in s["rec"]))
        for f in ("j", "w", "fix"):
            for x in nums(s[f]) - have: bad.append(f"spot {n + 1}: {f} has {x}, which is not in its records")
        if ":" in s["fix"] or s["f"] not in [f[0] for f in FAULTS]: bad.append(f"spot {n + 1}: colon or fault")
    if {r["t"] for r in ROUNDS} - {t[0] for t in TOPICS}: bad.append("unknown topic")
    if bad:
        print("\n".join(bad)); sys.exit(1)
    data = dict(builtAt=datetime.date.today().isoformat(), topics=TOPICS, rounds=out, faults=FAULTS, spot=[{k: v for k, v in s.items() if k != "rec"} for s in SPOT])
    tpl = (ROOT / "counterpoint/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    page = ROOT / "counterpoint/index.html"
    page.write_text(tpl.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")), encoding="utf-8")
    print(f"{len(ROUNDS)} rounds, {len(SPOT)} weak counterpoints; wrote {page.relative_to(ROOT)} ({page.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
