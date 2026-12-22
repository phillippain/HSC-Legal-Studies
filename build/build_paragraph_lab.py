#!/usr/bin/env python3
"""Build the Paragraph Lab (paragraph-lab/index.html) from paragraph-lab/template.html.

    python3 build/build_paragraph_lab.py

Reads, for each topic in TOPICS:
  data/items-extended.json   the past extended-response questions
  data/guidelines.json       their band criteria
  evidence/**.md             Evidence Finder records whose core tags belong to the topic
  build/paragraph_lab_content.py   the upgrade exercises

The page holds its data; there is no live fetch. Rebuild after the Evidence Finder,
the guidelines or the exercises change.
"""
import json, re, sys, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))
import evidence_lib as L
from paragraph_lab_content import EXERCISES

# topic key -> label, tag prefix, section in the paper, marks, paragraph word target
TOPICS = {
    "shelter": dict(label="Shelter", prefix="shel.", section="III", marks=25, words=[180, 260]),
}
MATCH_TYPES = {"legislation", "case", "international", "report"}
GENERIC = {"act", "the act", "report", "nsw", "census"}


def names_for(r):
    """Names a student might type for this record, lower case, longest first."""
    out = set()
    short = re.sub(r"\([^)]*\)", "", r.get("short") or "").strip()
    cite = r.get("citation") or ""
    if r["type"] == "legislation":
        for m in re.finditer(r"((?:[A-Z][A-Za-z'’\-]*|of|and|the|for|to|in|\([A-Za-z\- ]+\)) )+(?:Act|Law|Code) \d{4}", cite):
            out.add(m.group(0))
    elif r["type"] == "case":
        t = re.split(r"[\[(]", r["title"])[0].strip()
        if " v " in t:
            out.add(t)
        if short:
            out.add(short)
    elif r["type"] == "international":
        out.add(short)
        out.add(re.split(r",", cite)[0])
    elif r["type"] == "report" and short:
        out.add(short)
    clean = []
    for n in out:
        n = re.sub(r"\s+", " ", n).strip(" .,").lower()
        n = re.sub(r"^(the|s \d+[a-z]*) ", "", n)
        if len(n) >= 6 and n not in GENERIC:
            clean.append(n)
    return sorted(set(clean), key=len, reverse=True)


def main():
    items = json.loads((ROOT / "data/items-extended.json").read_text(encoding="utf-8"))
    guide = json.loads((ROOT / "data/guidelines.json").read_text(encoding="utf-8"))
    recs, problems = L.load_records()
    data = {"builtAt": datetime.date.today().isoformat(), "topics": {}}
    for key, tp in TOPICS.items():
        qs = []
        for it in items:
            if it.get("topic") != key:
                continue
            g = guide.get(f"{it['y']}|{it['s']}|Q{it['q']}({it['part']})") or {}
            bands = g.get("criteria") or []
            qs.append(dict(id=f"{it['y']}{it['part']}", y=it["y"], q=it["q"], part=it["part"], m=it["m"],
                           t=it["t"], dir=it.get("dir") or "", quoted=bool(it.get("quoted")),
                           cg=it.get("cg") or [], sg=it.get("sg") or [], bands=bands))
        qs.sort(key=lambda q: (-q["y"], q["part"]))
        ev = []
        for r in recs:
            if not any(t.startswith(tp["prefix"]) for t in r["core"]):
                continue
            ev.append(dict(id=r["id"], type=r["type"], short=r.get("short") or r["title"],
                           cite=(r.get("citation") or "")[:160], sig=r["significance"], crit=r["criteria"],
                           names=names_for(r) if r["type"] in MATCH_TYPES else []))
        ids = {e["id"] for e in ev} | {r["id"] for r in recs}
        ex = []
        for e in EXERCISES:
            if e["topic"] != key:
                continue
            assert any(q["id"] == e["qid"] for q in qs), f"{e['id']}: no question {e['qid']}"
            missing = [i for i in e["records"] if i not in ids]
            assert not missing, f"{e['id']}: unknown records {missing}"
            for part in "TEXACL":
                assert e["model"][part], f"{e['id']}: model part {part} is empty"
                assert ":" not in e["model"][part], f"{e['id']}: colon in model part {part}"
            ex.append(e)
        data["topics"][key] = dict(label=tp["label"], marks=tp["marks"], words=tp["words"],
                                   questions=qs, evidence=ev, exercises=ex)
        print(f"{key}: {len(qs)} questions, {sum(1 for q in qs if q['bands'])} with criteria, "
              f"{len(ev)} evidence records ({sum(1 for e in ev if e['names'])} matchable), {len(ex)} exercises")
    tpl = (ROOT / "paragraph-lab/template.html").read_text(encoding="utf-8")
    assert tpl.count("__DATA__") == 1
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    out = ROOT / "paragraph-lab/index.html"
    out.write_text(tpl.replace("__DATA__", blob), encoding="utf-8")
    print(f"wrote {out.relative_to(ROOT)} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
