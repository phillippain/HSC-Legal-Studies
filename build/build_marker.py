#!/usr/bin/env python3
"""Build Be the Marker (be-the-marker/index.html) from be-the-marker/template.html.

    python3 build/build_marker.py

Reads data/items-extended.json (questions), data/guidelines.json (band criteria) and
build/marker_content.py (the samples). The page holds its data; rebuild after any change.
"""
import json, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from marker_content import PARA_SETS, FULL, RECORDS, EXTRA_QUESTIONS

TOPICS = {"shelter": dict(label="Shelter", marks=25)}


def check(s, text, top):
    for words, kind, note in s["notes"]:
        assert text.count(words) == 1, f"{s.get('id') or s.get('k')}: note text not found exactly once: {words!r}"
        assert kind in ("good", "issue")
    assert all(0 <= x <= 3 for x in s["lv"])
    if top and s.get("source") != "student":
        assert ":" not in text, "colon in a top-band sample"


def main():
    items = json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8"))
    guide = json.loads((ROOT / "data/guidelines.json").read_text(encoding="utf-8"))
    ids = {r["id"] for r in L.load_records()[0]}
    assert not [i for i in RECORDS if i not in ids], [i for i in RECORDS if i not in ids]
    data = {"builtAt": datetime.date.today().isoformat(), "topics": {}}
    for key, tp in TOPICS.items():
        qs = {}
        for it in items:
            if it.get("topic") != key:
                continue
            g = guide.get(f"{it['y']}|{it['s']}|Q{it['q']}({it['part']})") or {}
            qs[f"{it['y']}{it['part']}"] = dict(y=it["y"], q=it["q"], part=it["part"], m=it["m"], t=it["t"], bands=g.get("criteria") or [])
        qs.update(EXTRA_QUESTIONS)
        used = {}
        sets = [s for s in PARA_SETS if s["topic"] == key]
        for st in sets:
            q = qs[st["qid"]]; used[st["qid"]] = q
            assert len(q["bands"]) >= 4 and all(len(b["b"]) >= 4 for b in q["bands"][:4]), st["qid"]
            assert sorted(s["band"] for s in st["samples"]) == [0, 1, 2, 3], st["id"]
            for s in st["samples"]:
                check(s, s["text"], s["band"] == 0)
        full = [f for f in FULL if f["topic"] == key]
        for f in full:
            q = qs[f["qid"]]; used[f["qid"]] = q
            n = len(q["bands"][0]["b"])
            assert len(q["bands"]) >= 4 and all(len(b["b"]) == n for b in q["bands"][:4]) and len(f["lv"]) == n, f["qid"]
            check(f, "\n".join(f["paras"]), f["band"] == 0)
        data["topics"][key] = dict(label=tp["label"], marks=tp["marks"], questions=used, sets=sets, full=full)
        print(f"{key}: {len(sets)} paragraph sets ({sum(len(s['samples']) for s in sets)} samples), {len(full)} full responses")
    tpl = (ROOT / "be-the-marker/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = ROOT / "be-the-marker/index.html"
    out.write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
