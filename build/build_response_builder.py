#!/usr/bin/env python3
"""Build the Response Builder (response-builder/index.html) from response-builder/template.html.

    python3 build/build_response_builder.py

Plans and times a 25-mark option response. Reads data/items-extended.json (questions and
tags), data/guidelines.json (band criteria), data/syllabus.json (dot points) and the
Evidence Finder records whose core tags belong to the topic. The page holds its data;
rebuild after the Evidence Finder changes.
"""
import json, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L

TOPICS = {"shelter": dict(label="Shelter", prefix="shel.", syl="shelter", marks=25, minutes=45, words=1000)}


def main():
    items = json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8"))
    guide = json.loads((ROOT / "data/guidelines.json").read_text(encoding="utf-8"))
    syl = json.loads((ROOT / "data/syllabus.json").read_text(encoding="utf-8"))
    recs, _ = L.load_records()
    data = {"builtAt": datetime.date.today().isoformat(), "topics": {}}
    for key, tp in TOPICS.items():
        areas = []
        for sec in syl["topics"][tp["syl"]]["sections"]:
            for p in sec.get("points", []):
                areas.append(dict(id=p["id"], label=p["label"].split(" — ")[0], sec=sec["label"]))
        qs = []
        for it in items:
            if it.get("topic") != key:
                continue
            g = guide.get(f"{it['y']}|{it['s']}|Q{it['q']}({it['part']})") or {}
            bands = g.get("criteria") or []
            assert len(bands) >= 4 and all(len(b["b"]) >= 4 for b in bands[:3]) and len(bands[3]["b"]) >= 3, it["y"]  # three older questions print only three points in the 6-10 range
            qs.append(dict(id=f"{it['y']}{it['part']}", y=it["y"], q=it["q"], part=it["part"], m=it["m"], t=it["t"],
                           dir=it.get("dir") or "", quoted=bool(it.get("quoted")), tags=(it.get("core") or []) + (it.get("support") or []),
                           core=it.get("core") or [], cg=it.get("cg") or [], bands=bands))
        qs.sort(key=lambda q: (-q["y"], q["part"]))
        ev = []
        for r in recs:
            core = [t for t in r["core"] if t.startswith(tp["prefix"])]
            if not core:
                continue
            ev.append(dict(id=r["id"], type=r["type"], short=r.get("short") or r["title"], sig=r["significance"],
                           core=core, th=[t for t in r["themes"] if t.startswith(tp["prefix"])], crit=r["criteria"],
                           d=str(r.get("date") or "")[:4]))
        data["topics"][key] = dict(label=tp["label"], marks=tp["marks"], minutes=tp["minutes"], words=tp["words"],
                                   areas=areas, questions=qs, evidence=ev)
        print(f"{key}: {len(qs)} questions, {len(areas)} dot points, {len(ev)} evidence records")
    tpl = (ROOT / "response-builder/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = ROOT / "response-builder/index.html"
    out.write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
