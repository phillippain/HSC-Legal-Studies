#!/usr/bin/env python3
"""Build the Question Lab (question-lab/index.html) from question-lab/template.html.

    python3 build/build_question_lab.py

Reads data/items-extended.json (questions), data/guidelines.json (top-band criteria)
and build/question_lab_content.py (verb sets, thesis sets, fence-sitters).
The page holds its data; rebuild after any of them change.
"""
import json, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from question_lab_content import VERB_SETS, THESIS_SETS, FENCE

TOPICS = {"shelter": dict(label="Shelter", marks=25)}


def main():
    items = json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8"))
    guide = json.loads((ROOT / "data/guidelines.json").read_text(encoding="utf-8"))
    ids = {r["id"] for r in L.load_records()[0]}
    data = {"builtAt": datetime.date.today().isoformat(), "topics": {}}
    for key, tp in TOPICS.items():
        qs = []
        for it in items:
            if it.get("topic") != key:
                continue
            g = guide.get(f"{it['y']}|{it['s']}|Q{it['q']}({it['part']})") or {}
            top = (g.get("criteria") or [{}])[0]
            qs.append(dict(id=f"{it['y']}{it['part']}", y=it["y"], q=it["q"], part=it["part"], m=it["m"], t=it["t"],
                           dir=it.get("dir") or "", quoted=bool(it.get("quoted")), cg=it.get("cg") or [],
                           top=top.get("b") or [], topm=top.get("m") or ""))
        qs.sort(key=lambda q: (-q["y"], q["part"]))
        qid = {q["id"] for q in qs}
        verbs = [v for v in VERB_SETS if v["topic"] == key]
        for v in verbs:
            assert set(v["s"]) == {"outline", "explain", "analyse", "evaluate"}, v["id"]
            assert not [i for i in v["records"] if i not in ids], f"{v['id']}: unknown record"
        thesis = [t for t in THESIS_SETS if t["topic"] == key]
        for t in thesis:
            assert t["qid"] in qid and sorted(x[0] for x in t["t"]) == [1, 2, 3], t["qid"]
        fence = [f for f in FENCE if f["topic"] == key]
        for f in fence:
            assert f["qid"] in qid, f["qid"]
        data["topics"][key] = dict(label=tp["label"], marks=tp["marks"], questions=qs, verbs=verbs,
                                   thesis=[dict(qid=t["qid"], t=[dict(l=a, s=b, why=c) for a, b, c in t["t"]]) for t in thesis],
                                   fence=fence)
        print(f"{key}: {len(qs)} questions, {len(verbs)} verb sets, {len(thesis)} thesis sets, {len(fence)} fence-sitters")
    tpl = (ROOT / "question-lab/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = ROOT / "question-lab/index.html"
    out.write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
