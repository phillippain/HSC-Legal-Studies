#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the Shelter explainer hubs that follow the 2A and 2B design.

    python3 build/build_shelter_hubs.py            build every hub in HUBS
    python3 build/build_shelter_hubs.py 2C 3       build only these

Each hub reads one booklet content file (build/shelter_content/<dir>/content.py, the same
file the 2027 booklet is built from) and writes shelter-explainers/<slug>/hub.html and
p1.html ... pN.html. Each Google Sites page holds one Embed-by-URL of one of those files.
A hub with single=True (domestic and family violence) is written as one page, hub.html.

Evidence cards come from the Evidence Finder records (evidence/), Shelter-tagged only, and
are matched to a part by the Acts and cases the part names. Booklet task answers are not shown.
"""
import sys, os, re, json, html, random, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from analytics import inject          # GA4 tag
import evidence_lib

SITE = 'https://sites.google.com/education.nsw.gov.au/hsc-legal-studies-at-sscbwb'
GH = 'https://phillippain.github.io/HSC-Legal-Studies'
DRIVE = 'https://drive.google.com/file/d/%s/view'

HUBS = {
    '2C': dict(dots=[[]]*3, dir='sh4', slug='2c-other-types-of-shelter', name='2C Other types of shelter',
               lessons='Lessons 10–11', col='#6A3D6E', tint='#EFE4F0',
               drive=('19uh8PawZ6mwbfANwSq8P_5lFqWYlE4Cr', '1NZYH-z2jr3flVojbUjKfIJUDWxZyYV1H', '1v40qcYb4Jprq7wVKDmu7l_ZvxV3z9GIM'),
               prev=('2b-leasing', '2B Leasing'), next=('3-resolving-disputes', '3 Resolving disputes'),
               hsc=['2018b', '2019b', '2025b', '2026b'],
               more=[('News and cases on other types of shelter', 'shelter/protections-remedies/other-types-of-shelter'),
                     ('Video explainers', 'shelter/video-explainers')]),
    '3': dict(dots=[['shel.2.5'],['shel.2.6'],['shel.2.7'],['shel.2.8'],['shel.2.9','shel.2.10']], dir='sh5', slug='3-resolving-disputes', name='3 Resolving disputes',
              lessons='Lessons 12–14', col='#2E6B3A', tint='#E4EFE6',
              drive=('1Uzg9ID3gGzn3Zx9SV0EeJYQIHuaHXwG5', '1QnHUi97UfyhflKiK8zUgdn6OBXRghxKt', '16RH1lfwwXKHf1nHG_NJrXuNzkroc-LGC'),
              prev=('2c-other-types-of-shelter', '2C Other types of shelter'),
              next=('4a-affordability-and-social-housing', '4A Affordability and social housing'),
              hsc=['2016a', '2021a', '2022a', '2023b', '2025a', '2026a'],
              more=[('News on legal and non-legal organisations', 'shelter/protections-remedies/roles-of-legalnon-legal-organisations'),
                    ('Video explainers', 'shelter/video-explainers')]),
    '4A': dict(dots=[['shel.3.1']]*3+[['shel.3.4']]*2, dir='sh6', slug='4a-affordability-and-social-housing', name='4A Affordability and social housing',
               lessons='Lessons 16–18', col='#6A3D6E', tint='#EFE4F0',
               drive=('1xb5JAZL8A3L3bCR9DQ_LcnnCkwwOpkWN', '1VvOG72drgFpSA-qYdF3J30fwvOEokNUD', '1IZFkml_SNxhDNgPLQdS7QqeBUCwNoNu-'),
               prev=('3-resolving-disputes', '3 Resolving disputes'),
               next=('4b-homelessness-and-discrimination', '4B Homelessness and discrimination'),
               hsc=['2016b', '2020a', '2024a', '2024b', '2026b'],
               more=[('Affordability: articles and slides', 'shelter/contemporary-issues/affordability'),
                     ('Build to rent', 'shelter/contemporary-issues/affordability/build-to-rent'),
                     ('Tax policies', 'shelter/contemporary-issues/affordability/tax-policies'),
                     ('Supply initiatives', 'shelter/contemporary-issues/affordability/supply-initiatives'),
                     ('Social housing: articles and data', 'shelter/contemporary-issues/social-housing'),
                     ('Explainers and evidence sheets', 'shelter/explainersevidence-sheets')]),
    '4B': dict(dots=[['shel.3.3']]*3+[['shel.3.2']], dir='sh7', slug='4b-homelessness-and-discrimination', name='4B Homelessness and discrimination',
               lessons='Lessons 19–20', col='#A8481F', tint='#F6E7DF',
               drive=('1wVTaU_mY9yc3ulGGTtQ_J8qs_33abrAn', '11q3bclkyAstjOikBXjtRCaz6Ho3wC8ZL', '11__J05866I5JM0F3Gk7QMnZpE86rNexN'),
               prev=('4a-affordability-and-social-housing', '4A Affordability and social housing'),
               next=('domestic-and-family-violence', 'Domestic and family violence'),
               hsc=['2014a', '2023a', '2013b', '2026a'],
               more=[('Homelessness: articles and reports', 'shelter/contemporary-issues/homelessness'),
                     ('Discrimination: articles and slides', 'shelter/contemporary-issues/discrimination'),
                     ('Explainers and evidence sheets', 'shelter/explainersevidence-sheets')]),
    'DFV': dict(dots=[[], []],
                pin=[['residential-tenancies-act-2010', 'crimes-domestic-personal-violence-act-2007'],
                     ['homelessness-services-turning-people-away-2026', 'right-help-right-time-homelessness-2026', 'housing-act-2001',
                      'shelter-homelessness-evidence-sheet', 'homelessness-nsw-place-to-call-home-2025']],
                dir='dfv', slug='domestic-and-family-violence', name='Domestic and family violence',
                lessons='Runs through 2B and 4B', col='#2F4858', tint='#E3E9EC', drive=None,
                prev=('4b-homelessness-and-discrimination', '4B Homelessness and discrimination'), next=None,
                hsc=['2018a', '2019b', '2025b', '2026b'],
                more=[('News on domestic and family violence and renting', 'shelter/contemporary-issues/dfv'),
                      ('2B Leasing explainer', 'shelter/2b-leasing'),
                      ('4B Homelessness and discrimination explainer', 'shelter/4b-homelessness-and-discrimination')]),
}

# The 2026 paper is not in data/items-extended.json yet. Wording confirmed against the paper on 20 Nov 2026.
HSC_2026 = {
    '2026a': ('2026 HSC · (a)', 'Analyse the challenges facing the law in achieving justice for people seeking and providing shelter.'),
    '2026b': ('2026 HSC · (b)', 'Evaluate the role of law reform in protecting the rights of those seeking shelter.'),
}

CSS = r"""*{box-sizing:border-box}body{margin:0;font-family:Inter,Arial,sans-serif;color:#1E2A2F;background:#FBF8F3;font-size:15px;line-height:1.5}
a{color:inherit}.wrap{max-width:1000px;margin:0 auto;padding:14px 16px 30px}
.crumb{font-size:12.5px;color:#6B777D;margin-bottom:10px}.crumb a{color:#1B5E63;font-weight:600;text-decoration:none}.crumb a:hover{text-decoration:underline}
.pills{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.pill{font-size:12.5px;font-weight:600;padding:5px 11px;border:1.5px solid var(--h);color:var(--h);text-decoration:none;background:#fff}.pill:hover{background:var(--ht)}.pill.on{background:var(--h);color:#fff}
.head{background:var(--c);color:#fff;padding:18px 20px;display:flex;gap:16px;align-items:center}
.plate{width:58px;height:66px;flex:none;background:#fff;clip-path:polygon(50% 0,100% 30%,100% 100%,0 100%,0 30%);display:flex;align-items:flex-end;justify-content:center;padding-bottom:7px}
.plate span{font-family:Lora,Georgia,serif;font-weight:700;font-size:23px;color:var(--c);line-height:1}
.head h1{font-family:Lora,Georgia,serif;font-size:29px;line-height:1.12;margin:0 0 4px}.head p{margin:0;opacity:.93;font-size:14.5px}.head .meta{font-size:12px;opacity:.8;margin-top:5px;letter-spacing:.3px}
.btns{display:flex;gap:8px;flex-wrap:wrap;margin:10px 0 0}.btn{font-size:13px;font-weight:700;padding:7px 12px;border:1.5px solid var(--h);color:var(--h);background:#fff;text-decoration:none}.btn:hover{background:var(--ht)}.btn.solid{background:var(--h);color:#fff}
.box{background:#fff;border:1px solid #D9DFE2;border-top:3px solid var(--c);padding:13px 16px;margin-top:14px}
.box h2,.sec h2{font-family:Lora,Georgia,serif;font-size:19px;margin:0 0 6px;color:var(--c)}
h3.t{font-family:Lora,Georgia,serif;font-size:16px;margin:0 0 5px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
ul.tick{list-style:none;padding:0;margin:0}ul.tick li{padding:3px 0 3px 24px;position:relative}ul.tick li:before{content:"";position:absolute;left:3px;top:9px;width:9px;height:9px;background:var(--c);clip-path:polygon(50% 0,100% 40%,100% 100%,0 100%,0 40%)}
label.can{display:flex;gap:9px;align-items:flex-start;padding:3px 0;cursor:pointer}label.can input{margin-top:4px;accent-color:var(--c);width:16px;height:16px;flex:none}
.syl{display:inline-block;background:rgba(255,255,255,.18);border:1px solid rgba(255,255,255,.4);font-size:12px;padding:2px 9px;margin-top:7px}
.terms{display:grid;grid-template-columns:repeat(auto-fill,minmax(205px,1fr));gap:8px}
.term{background:var(--t);border:1px solid transparent;padding:9px 11px;cursor:pointer;min-height:66px;position:relative}
.term b{font-family:Lora,Georgia,serif;font-size:15px;display:block}.term .d{display:none;font-size:13px;margin-top:3px}.term.open{background:#fff;border-color:var(--c)}.term.open .d{display:block}.term .hint{font-size:11px;color:#6B777D}.term.open .hint{display:none}
.sec{margin-top:22px}.sechead{display:flex;align-items:center;gap:10px;margin-bottom:8px}
.door{width:40px;height:44px;flex:none;background:var(--c);color:#fff;font-family:Lora,Georgia,serif;font-weight:700;font-size:14px;display:flex;align-items:center;justify-content:center;border-radius:20px 20px 0 0}
.sechead h2{margin:0;font-size:21px;color:#1E2A2F}
.frame{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.step{background:#fff;border:1px solid #D9DFE2;border-left:5px solid var(--s);padding:10px 13px}.step .k{font-size:11px;font-weight:700;letter-spacing:1.4px;text-transform:uppercase;color:var(--s);display:flex;align-items:center;gap:6px}
.step p{margin:4px 0 0;font-size:14.5px}
.vis{background:#fff;border:1px solid #D9DFE2;padding:13px 15px;margin-top:10px}.vis h3{font-family:Lora,Georgia,serif;font-size:16px;margin:0 0 9px;color:var(--c)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:10px}.split>div{background:var(--t);padding:9px 12px}.split h4{margin:0 0 4px;font-family:Lora,Georgia,serif;font-size:15px;color:var(--c)}.split ul{margin:0;padding-left:18px;font-size:14px}
.mid{background:#1E2A2F;color:#fff;font-size:13.5px;padding:7px 12px;margin-top:8px;text-align:center}
.flow{display:flex;flex-wrap:wrap;align-items:stretch;gap:0}.fstep{flex:1 1 140px;background:var(--t);padding:9px 10px;font-size:13.5px;position:relative;margin:0 14px 6px 0;border-top:3px solid var(--c)}
.fstep:after{content:"";position:absolute;right:-13px;top:50%;margin-top:-7px;border:7px solid transparent;border-left:7px solid var(--c)}.fstep:last-child:after{display:none}
.fstep.br{border-top-color:#A3262A;background:#FBE9E9}.fstep.br:before{content:"✕ the chain breaks here";display:block;font-size:10.5px;font-weight:700;color:#A3262A;letter-spacing:.5px}
.note{font-size:13.5px;background:#FFF8E6;border-left:4px solid #9A6B00;padding:7px 11px;margin-top:8px}
.tl{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));border-top:3px solid var(--c);margin-top:6px}.tli{padding:10px 10px 4px 0;position:relative}.tli:before{content:"";position:absolute;top:-8px;left:0;width:12px;height:12px;background:var(--c);clip-path:polygon(50% 0,100% 45%,100% 100%,0 100%,0 45%)}
.tli .y{font-family:Lora,Georgia,serif;font-weight:700;font-size:17px;color:var(--c)}.tli .l{font-weight:600;font-size:13.5px}.tli .d{font-size:13px;color:#3A474D}
.seven{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:7px}.seven div{background:var(--t);padding:8px 10px;font-size:13px}.seven b{display:block;font-size:14px;color:var(--c)}
.rung{display:grid;grid-template-columns:1.1fr 1.6fr 1fr;gap:8px;align-items:center;padding:6px 9px;border-left:5px solid var(--c);background:var(--t);margin:3px 0;font-size:13.5px}.bar{height:9px;background:#D9DFE2}.bar i{display:block;height:9px;background:var(--c)}
.card{background:#fff;border:1px solid #D9DFE2;border-top:5px solid var(--c);margin-top:12px}
.card .ch{padding:12px 15px 8px}.card .kind{font-size:11px;font-weight:700;letter-spacing:1.6px;color:var(--c)}.card h3{font-family:Lora,Georgia,serif;font-size:19px;margin:2px 0 2px}.card .sub{color:#3A474D;font-size:14px}
.card .cb{display:grid;grid-template-columns:1.5fr 1fr;gap:12px;padding:0 15px 12px}.card ul{margin:4px 0 0;padding-left:18px;font-size:14px}
.stat{background:var(--t);padding:12px;text-align:center}.stat b{display:block;font-family:Lora,Georgia,serif;font-size:30px;color:var(--c);line-height:1.1}.stat span{font-size:12.5px}
.law{font-size:13px;background:#F4F6F7;padding:7px 10px;margin-top:8px}
.how{background:var(--t);padding:10px 15px;font-size:14px}.how b{color:var(--c)}
.turn{padding:9px 15px;font-size:14px;border-top:1px dashed #C9D0D3}.turn b{color:#9A6B00}
.efl{font-size:12.5px;font-weight:700;color:var(--c);text-decoration:none;border-bottom:1.5px solid var(--c)}
.evl{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px}.ev{display:flex;gap:8px;align-items:flex-start;font-size:13.5px;text-decoration:none;padding:5px 7px;background:#fff;border:1px solid #E3E7E9}.ev:hover{border-color:var(--c)}
.ev .ty{font-size:10px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:#fff;background:var(--c);padding:2px 5px;flex:none;margin-top:2px}.ev .s{font-weight:600}.ev .g{display:block;color:#5A666C;font-size:12.5px}
.quiz .q{background:#fff;border:1px solid #D9DFE2;padding:11px 14px;margin-top:8px}.quiz .q p{margin:0 0 7px;font-weight:600}
.opt{display:block;width:100%;text-align:left;font:inherit;font-size:14px;background:#F4F6F7;border:1.5px solid transparent;padding:7px 10px;margin:4px 0;cursor:pointer}.opt:hover{border-color:var(--c)}
.opt.ok{background:#E4EFE6;border-color:#2E6B3A}.opt.no{background:#FBE9E9;border-color:#A3262A}.fb{font-size:13.5px;margin-top:5px;display:none}.fb.on{display:block}
.score{font-weight:700;color:var(--c);margin-top:8px}
.hsc{background:#fff;border:1px solid #D9DFE2;border-left:5px solid #A3262A;padding:9px 13px;margin-top:7px;font-size:14.5px}.hsc .yr{font-weight:700;color:#A3262A;font-size:12.5px;letter-spacing:.5px}
.parts{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:10px}
.pcard{background:#fff;border:1px solid #D9DFE2;border-top:4px solid var(--pc);padding:12px 14px;text-decoration:none;display:flex;gap:12px}.pcard:hover{background:var(--pt)}
.pcard .door{background:var(--pc);width:34px;height:38px;font-size:14px}.pcard b{font-family:Lora,Georgia,serif;font-size:17px;display:block;line-height:1.2}.pcard .q{font-size:12px;font-weight:700;letter-spacing:1px;text-transform:uppercase;color:var(--pc)}.pcard span.s{font-size:13.5px;color:#3A474D}
.qs{margin:4px 0 0;padding-left:22px}.qs li{padding:2px 0}.qs a{color:var(--c);font-weight:600}
table.wk{border-collapse:collapse;width:100%;font-size:14px}table.wk td{border:1px solid #D9DFE2;padding:7px 10px;vertical-align:top;background:#fff}table.wk td:first-child{width:36%;font-weight:600;background:var(--t)}
.teeacl{display:grid;grid-template-columns:44px 1fr;gap:0;border:1px solid #D9DFE2;background:#fff}.teeacl div{padding:8px 10px;border-bottom:1px solid #E3E7E9;font-size:14px}.teeacl .L{font-family:Lora,Georgia,serif;font-weight:700;font-size:20px;color:#fff;text-align:center;display:flex;flex-direction:column;justify-content:center}.teeacl .L small{font-family:Inter,Arial,sans-serif;font-size:9px;font-weight:600;letter-spacing:.5px}
.lc{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:9px}.lc>div{background:#fff;border:1px solid #D9DFE2;border-top:3px solid var(--c);padding:8px 12px}.lc h4{margin:0 0 3px;font-family:Lora,Georgia,serif;color:var(--c)}.lc ul{margin:0;padding-left:18px;font-size:13.5px}
.navb{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:24px;padding-top:12px;border-top:2px solid #D9DFE2}.navb a{font-size:13.5px;font-weight:700;text-decoration:none;color:var(--h);padding:7px 12px;border:1.5px solid var(--h);background:#fff}.navb a:hover{background:var(--ht)}
.foot{font-size:11.5px;color:#7A858A;margin-top:12px}
.more{display:flex;flex-wrap:wrap;gap:8px}.more a{font-size:13.5px;font-weight:600;text-decoration:none;color:var(--c);background:var(--t);padding:7px 12px;border-left:4px solid var(--c)}.more a:hover{background:#fff;outline:1px solid var(--c)}
.band{margin-top:30px}.band .head{padding:13px 18px}.band .head h1{font-size:23px}.band .plate{width:46px;height:52px}.band .plate span{font-size:19px}
.jump{display:flex;flex-wrap:wrap;gap:6px;margin-top:12px}
.help{background:#fff;border:1px solid #D9DFE2;border-left:5px solid #A3262A;padding:10px 14px;margin-top:14px;font-size:14px}
@media(max-width:720px){.two,.frame,.split,.parts,.evl,.card .cb{grid-template-columns:1fr}.head h1{font-size:23px}}
"""

JS = r"""
document.querySelectorAll('.term').forEach(t=>t.addEventListener('click',()=>t.classList.toggle('open')));
document.querySelectorAll('.quiz').forEach(qz=>{let right=0,done=0;const n=qz.querySelectorAll('.q').length;
qz.querySelectorAll('.q').forEach(q=>{q.querySelectorAll('.opt').forEach(o=>o.addEventListener('click',()=>{if(q.dataset.done)return;q.dataset.done=1;done++;
const ok=o.dataset.ok==='1';if(ok)right++;o.classList.add(ok?'ok':'no');if(!ok)q.querySelector('.opt[data-ok="1"]').classList.add('ok');
const fb=q.querySelector('.fb');fb.classList.add('on');fb.innerHTML=(ok?'<b>Correct.</b> ':'<b>Not quite.</b> ')+fb.dataset.e;
if(done===n){qz.querySelector('.score').textContent='Score: '+right+' / '+n+(right===n?' – well done.':' – re-read the parts you missed, then try again on reload.')}}))})});
"""

STEPS = [('What it is', 'what', '#1F3864'), ('The law', 'law', '#0F6E6E'),
         ('An example', 'example', '#A8481F'), ('Why it matters', 'why', '#6A3D6E')]
TEEACL = {'T': '#1F3864', 'E': '#0F6E6E', 'A': '#6A3D6E', 'C': '#A8481F', 'L': '#A3262A'}
LCMID = [('L', 'Legislation'), ('C', 'Cases'), ('M', 'Media'), ('I', 'International'), ('D', 'Documents and data')]
TYPE_LABEL = {'legislation': 'Law', 'case': 'Case', 'report': 'Report', 'media': 'Media',
              'international': 'Treaty', 'document': 'Document'}


def esc(s):
    return html.escape(str(s), quote=False)


def att(s):
    return html.escape(str(s), quote=True)


def plain(s):
    return html.unescape(re.sub(r'<[^>]+>', '', str(s)))


def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def A(href, text, cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<a{c} target="_blank" href="{href}">{text}</a>'


# ---------------------------------------------------------------- evidence
ALL = {}        # every Evidence Finder record by id, for a hub's pinned records


def load_evidence():
    recs, problems = evidence_lib.load_records()
    out = []
    for r in recs:
        shel = any(t.startswith('shel') for t in r['core'] + r['support'])
        keys = set()
        names = [r.get('short') or '', r.get('title') or '', r.get('citation') or '']
        if r['type'] == 'legislation':
            for n in names:
                n = re.split(r'\s+[—–-]\s+', n)[0]
                n = re.sub(r'\s*\((NSW|Cth|Vic|Qld|SA|WA|Tas|NT|ACT|UK)\)', '', n).strip()
                if re.search(r'\b(Act|Regulation|Code|Bill)\b.*\d{4}', n) and len(n) > 12:
                    keys.add(n.lower())
        elif r['type'] == 'case':
            for n in names:
                m = re.search(r'\[\d{4}\]\s+[A-Z][A-Za-z]+\s+\d+', n)
                if m:
                    keys.add(re.sub(r'\s+', ' ', m.group(0)).lower())
                m = re.match(r"\s*([A-Z][\w'’.-]+(?: [A-Z][\w'’.-]+)*) v ([A-Z][\w'’.-]+)", n)
                if m and len(m.group(1)) > 3:
                    keys.add((m.group(1) + ' v ' + m.group(2)).lower())
        entry = dict(id=r['id'], type=r['type'], short=r.get('short') or r['title'],
                        sig=r.get('significance') or '', keys=keys,
                        core=r['core'], date=str(r.get('date') or ''),
                        shel_core=any(t.startswith('shel') for t in r['core']))
        ALL[r['id']] = entry
        if shel:
            out.append(entry)
    return out


def find_record(ev, text):
    """The record a card's `finder` string names (by its short title)."""
    t = text.lower().strip()
    for r in ev:
        if r['short'].lower() == t:
            return r
    for r in ev:
        s = r['short'].lower()
        if t in s or s in t:
            return r
    return None


def match_evidence(ev, text, first=(), cap=8):
    """Records whose Act or case is named in `text`; `first` go to the front."""
    t = re.sub(r'\s+', ' ', plain(text)).lower().replace('’', "'")
    hits, seen = [], set()
    for r in first:
        if r and r['id'] not in seen:
            hits.append(r)
            seen.add(r['id'])
    found = []
    for r in ev:
        if r['id'] in seen:
            continue
        pos = [t.find(k) for k in r['keys'] if k in t]
        if pos:
            found.append((0 if r['shel_core'] else 1, 0 if r['type'] == 'legislation' else 1, min(pos), r))
    found.sort(key=lambda x: x[:3])
    return (hits + [f[3] for f in found])[:cap]


def gist(s, n=118):
    s = plain(s)
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0].rstrip(',;:—–-') + '…'


def ev_cards(recs):
    return '<div class="evl">' + ''.join(
        f'<a class="ev" target="_blank" href="{GH}/evidence.html#ev-{r["id"]}"><span class="ty">{TYPE_LABEL.get(r["type"], "Source")}</span>'
        f'<span><span class="s">{esc(r["short"])}</span><span class="g">{esc(gist(r["sig"]))}</span></span></a>' for r in recs) + '</div>'


# ---------------------------------------------------------------- pieces
def visual(v):
    k = v['kind']
    h = f'<div class="vis"><h3>{esc(v["title"])}</h3>'
    if k == 'seven':
        h += '<div class="seven">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in v['items']) + '</div>'
    elif k == 'timeline':
        h += '<div class="tl">' + ''.join(
            f'<div class="tli"><div class="y">{a}</div><div class="l">{b}</div><div class="d">{d}</div></div>' for a, b, d in v['items']) + '</div>'
    elif k == 'flow':
        br = v.get('breakat')
        h += '<div class="flow">' + ''.join(
            f'<div class="fstep{" br" if br == i else ""}">{s}</div>' for i, s in enumerate(v['steps'])) + '</div>'
    elif k == 'split':
        (lt, ll), (rt, rl) = v['left'], v['right']
        h += ('<div class="split"><div><h4>' + lt + '</h4><ul>' + ''.join(f'<li>{x}</li>' for x in ll) + '</ul></div><div><h4>'
              + rt + '</h4><ul>' + ''.join(f'<li>{x}</li>' for x in rl) + '</ul></div></div>')
        if v.get('mid'):
            h += f'<div class="mid">{v["mid"]}</div>'
    elif k == 'ladder':
        for a, b, prot, n in v['rungs']:
            h += f'<div class="rung"><b>{a}</b><span>{b}</span><span>{prot}<span class="bar"><i style="width:{n * 20}%"></i></span></span></div>'
    if v.get('source'):
        h += f'<div class="foot">Source: {v["source"]}</div>'
    if v.get('notice'):
        h += f'<div class="note">{v["notice"]}</div>'
    if v.get('note'):
        h += f'<div class="note"><b>{esc(v.get("notehead", "Notice"))}:</b> {v["note"]}</div>'
    if v.get('use'):
        h += f'<div class="note">{v["use"]}</div>'
    return h + '</div>'


def case_card(cd, ev):
    r = find_record(ev, cd['finder']) if cd.get('finder') else None
    link = f' &nbsp;<a class="efl" target="_blank" href="{GH}/evidence.html#ev-{r["id"]}">Open in the Evidence Finder ↗</a>' if r else ''
    return (f'<div class="card"><div class="ch"><div class="kind">{esc(cd["kind"])}</div><h3>{cd["title"]}</h3>'
            f'<div class="sub">{cd["sub"]}{link}</div></div><div class="cb"><div><ul>'
            + ''.join(f'<li>{f}</li>' for f in cd['facts'])
            + f'</ul><div class="law"><b>The law:</b> {cd["law"]}</div></div><div><div class="stat"><b>{cd["stat"][0]}</b><span>{cd["stat"][1]}</span></div></div></div>'
            f'<div class="how"><b>{esc(cd["how_title"])}.</b> {cd["how"]}</div>'
            f'<div class="turn"><b>Think about it:</b> {cd["turn"]}</div></div>'), r


def quiz(title, terms, pool, seed, n):
    """Key-term self-check: match a definition to its term."""
    rnd = random.Random(seed)
    names = [t for t, _ in pool]
    chosen = terms if len(terms) <= n else rnd.sample(terms, n)
    h = (f'<div class="box quiz"><h2>{title}</h2><p style="margin:0;font-size:13.5px;color:#5A666C">Click an answer. '
         'You get feedback straight away; reload the page to try again.</p>')
    for i, (term, d) in enumerate(chosen, 1):
        others = [x for x in names if x != term]
        opts = rnd.sample(others, min(3, len(others))) + [term]
        rnd.shuffle(opts)
        h += (f'<div class="q"><p>{i}. Which term matches this description?<br><span style="font-weight:400">“{d}”</span></p>'
              + ''.join(f'<button class="opt" data-ok="{1 if o == term else 0}">{esc(o)}</button>' for o in opts)
              + f'<div class="fb" data-e="{att("<b>" + esc(term) + "</b>: " + plain(d))}"></div></div>')
    return h + '<div class="score"></div></div>'


def hsc_box(H, items, title, intro=''):
    h = f'<div class="box" style="--c:#A3262A"><h2>{title}</h2>'
    if intro:
        h += f'<p style="margin:0;font-size:13.5px;color:#5A666C">{intro}</p>'
    for key in H['hsc']:
        if key in HSC_2026:
            lab, text = HSC_2026[key]
        else:
            q = items[key]
            lab, text = f'{q["y"]} HSC · ({q["part"]})', q['t']
        h += f'<div class="hsc"><div class="yr">{lab}</div>{esc(text)}</div>'
    return h + '</div>'


def more_box(H):
    return ('<div class="box"><h2>News, videos and extra reading</h2><p style="margin:0 0 8px;font-size:13.5px;color:#5A666C">'
            'Older pages on this site with articles, slides and videos. Check dates: the explainer above has the current law.</p><div class="more">'
            + ''.join(A(f'{SITE}/{p}', esc(t) + ' ↗') for t, p in H['more']) + '</div></div>')


def page(title, style, body):
    return inject('<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
                  f'<base target="_blank"><title>{esc(title)}</title>'
                  '<link href="https://fonts.googleapis.com/css2?family=Lora:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">'
                  f'<style>{CSS}</style></head><body style="{style}"><div class="wrap">{body}</div><script>{JS}</script></body></html>')


# ---------------------------------------------------------------- one hub
class Hub:
    def __init__(self, code, ev, items):
        self.code, self.H, self.ev, self.items = code, HUBS[code], ev, items
        path = os.path.join(HERE, 'shelter_content', self.H['dir'], 'content.py')
        spec = importlib.util.spec_from_file_location('content_' + self.H['dir'], path)
        self.c = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.c)
        self.B = self.c.BOOK
        self.parts = self.c.PARTS + [self.c.PART5]
        self.parts[-1] = dict(self.parts[-1], strap='A worked scenario, a model paragraph, your evidence bank and a topic quiz.')
        self.url = f'{SITE}/shelter/{self.H["slug"]}'
        self.single = self.H.get('single')
        self.terms = [tuple(t) for p in self.c.PARTS for t in p['terms']]
        self.style = f'--h:{self.H["col"]};--ht:#F2F2EE'
        self.src = 'built from the 2027 booklet' if self.H['drive'] else 'written for the 2027 course'
        self.help = f'<div class="help">{self.c.HELP}</div>' if getattr(self.c, 'HELP', None) else ''

    def purl(self, i):
        return self.url + ('#p%d' % (i + 1) if self.single else '/' + slug(self.parts[i]['title']))

    def crumb(self, last=None):
        hub = f'{esc(self.code)} {esc(self.B["title"])}' if self.code != 'DFV' else esc(self.B['title'])
        tail = f'{A(self.url, hub)} › {esc(last)}' if last else hub
        return f'<div class="crumb">{A(SITE + "/home", "Home")} › {A(SITE + "/shelter/shelter-overview", "Shelter")} › {tail}</div>'

    def pills(self, on):
        h = f'<div class="pills">{A(self.url, esc(self.code) + " overview", "pill on" if on < 0 else "pill")}'
        for i, p in enumerate(self.parts):
            h += A(self.purl(i), f'{i + 1}. {esc(p["title"])}', 'pill on' if i == on else 'pill')
        return h + '</div>'

    # ---- content of a teaching part (shared by the sub-page and the single page)
    def part_body(self, i, with_quiz=True):
        p = self.parts[i]
        h = ('<div class="two"><div class="box"><h2>In this part you will</h2><ul class="tick">'
             + ''.join(f'<li>{x}</li>' for x in p['li']) + '</ul></div><div class="box"><h2>I can…</h2>'
             + ''.join(f'<label class="can"><input type="checkbox"><span>{x}</span></label>' for x in p['ican'])
             + '<div style="font-size:12px;color:#6B777D;margin-top:4px">Tick each one when you can do it without notes.</div></div></div>')
        h += ('<div class="box"><h2>Key terms</h2><p style="margin:0 0 8px;font-size:13.5px;color:#5A666C">Say the meaning to yourself, then click to check.</p><div class="terms">'
              + ''.join(f'<div class="term"><b>{a}</b><span class="hint">click to reveal</span><div class="d">{b}</div></div>' for a, b in p['terms'])
              + '</div></div>')
        text = [p['title'], ' '.join(p['li'])]
        firsts = [ALL[x] for x in self.H.get('pin', [[]] * 9)[i]]      # records named for this part
        for s in p['subs']:
            n = s['notes']
            h += (f'<div class="sec"><div class="sechead"><div class="door">{s["id"]}</div><h2>{esc(s["title"])}</h2></div><div class="frame">'
                  + ''.join(f'<div class="step" style="--s:{col}"><div class="k">{lab}</div><p>{n[k]}</p></div>' for lab, k, col in STEPS) + '</div>')
            text += [n[k] for _, k, _ in STEPS]
            if 'visual' in s:
                h += visual(s['visual'])
                text.append(json.dumps(s['visual'], ensure_ascii=False))
            if 'card' in s:
                card, rec = case_card(s['card'], self.ev)
                h += card
                firsts.append(rec)
                text += [s['card']['law'], ' '.join(s['card']['facts']), s['card']['how']]
            h += '</div>'
        recs = match_evidence(self.ev, ' '.join(text), firsts)
        if len(recs) < 6:          # top up with records filed first under this part's dot point
            dots, have = self.H['dots'][i], {r['id'] for r in recs}
            order = ['legislation', 'case', 'report', 'document', 'media', 'international']
            extra = [r for r in self.ev if r['core'] and r['core'][0] in dots and r['id'] not in have]
            extra.sort(key=lambda r: (order.index(r['type']), -int((re.findall(r'\d{4}', r['date']) or ['0'])[0])))
            recs += extra[:6 - len(recs)]
        if recs:
            h += ('<div class="box"><h2>Evidence for this part</h2><p style="margin:0 0 8px;font-size:13.5px;color:#5A666C">'
                  'Each card opens in the Evidence Finder, with a summary and the source.</p>' + ev_cards(recs) + '</div>')
        if with_quiz:
            h += quiz('Check yourself', [tuple(t) for t in p['terms']], self.terms, f'{self.code}-{i}', 5)
        return h

    # ---- content of the final part
    def bit_body(self):
        p = self.parts[-1]
        sc, w, e = p['scenario'], p['writing'], p['evidence']
        h = (f'<div class="box"><h2>{esc(sc["worked_title"])}</h2><p>{sc["worked"]}</p><table class="wk"><tbody>'
             + ''.join(f'<tr><td>{q}</td><td>{a}</td></tr>' for q, a in sc['rows']) + '</tbody></table></div>')
        h += (f'<div class="box"><h2>{esc(sc["yours_title"])}</h2><p>{sc["yours"]}</p><ol class="qs">'
              + ''.join(f'<li>{q}</li>' for q, _ in sc['yrows'])
              + '</ol><div style="font-size:12.5px;color:#6B777D">Work these through in your booklet; your teacher has the answers.</div></div>')
        h += (f'<div class="box"><h2>A model paragraph (TEEACL)</h2><p style="margin:0 0 8px"><b>Question:</b> {esc(w["question"])}</p><div class="teeacl">'
              + ''.join(f'<div class="L" style="background:{TEEACL.get(l, "#444")}">{l}<small>{esc(lab.upper())}</small></div><div>{t}</div>' for l, lab, t in w['model'])
              + '</div></div>')
        tries = [(k, w[f]) for k, f in (('Together', 'wedo'), ('On your own', 'youdo')) if w.get(f)]
        if tries:
            h += '<div class="box"><h2>Now try it</h2><ul class="tick">' + ''.join(f'<li><b>{k}:</b> {esc(q)}</li>' for k, q in tries) + '</ul></div>'
        h += ('<div class="box"><h2>Your evidence bank (LCMID)</h2><div class="lc">'
              + ''.join(f'<div><h4>{lab}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in e[k]) + '</ul></div>' for k, lab in LCMID if e.get(k))
              + '</div>' + (f'<div class="note"><b>Non-legal responses:</b> {e["nonlegal"]}</div>' if e.get('nonlegal') else '') + '</div>')
        text = ' '.join(x for k, _ in LCMID for x in e.get(k, [])) + ' ' + ' '.join(t for _, _, t in w['model'])
        recs = match_evidence(self.ev, text, cap=10)
        if recs:
            h += ('<div class="box"><h2>Find this evidence in the Evidence Finder</h2><p style="margin:0 0 8px;font-size:13.5px;color:#5A666C">'
                  'Each card opens in the Evidence Finder, with a summary and the source.</p>' + ev_cards(recs) + '</div>')
        h += hsc_box(self.H, self.items, 'Past HSC questions to practise')
        h += quiz('Check yourself: the whole topic', self.terms, self.terms, f'{self.code}-all', 8)
        return h

    def navb(self, i):
        prev = A(self.purl(i - 1), '← ' + esc(self.parts[i - 1]['title'])) if i else A(self.url, f'← {esc(self.code)} overview')
        nxt = A(self.purl(i + 1), esc(self.parts[i + 1]['title']) + ' →') if i + 1 < len(self.parts) else (
            A(f'{SITE}/shelter/{self.H["next"][0]}', 'Next: ' + esc(self.H['next'][1]) + ' →') if self.H['next'] else '')
        return (f'<div class="navb">{prev}{A(self.url, "↑ " + esc(self.code) + " overview")}'
                f'{A(SITE + "/shelter/shelter-overview", "Shelter overview")}{nxt}</div>')

    def part_page(self, i):
        p = self.parts[i]
        last = i == len(self.parts) - 1
        b = self.crumb(p['title']) + self.pills(i)
        b += (f'<div class="head"><div class="plate"><span>{p["n"]}</span></div><div><h1>{esc(p["title"])}</h1><p>{esc(p["strap"])}</p>'
              f'<div class="syl">Syllabus: {esc(p["syl"])}</div></div></div>')
        b += self.help
        b += self.bit_body() if last else self.part_body(i)
        b += self.navb(i)
        b += f'<div class="foot">Shelter {esc(self.code)}, part {i + 1} · {self.src}. {esc(getattr(self.c, "LAWDATE", ""))}</div>'
        return page(p['title'], f'--c:{p["colour"]};--t:{p["tint"]};{self.style}', b)

    def head(self):
        H, B = self.H, self.B
        plate = f'<span style="font-size:15px">{esc(self.code)}</span>' if len(self.code) > 2 else f'<span>{esc(self.code)}</span>'
        h = (f'<div class="head" style="--c:{H["col"]}"><div class="plate">{plate}</div><div><h1>{esc(B["title"])}</h1><p>{esc(B["strap"])}</p>'
             f'<div class="meta">{esc(B["series"])} · explainer · {esc(H["lessons"])}</div></div></div>')
        if H['drive']:
            h += '<div class="btns">' + ''.join(A(DRIVE % d, t, 'btn') for t, d in zip(('Slides', 'Workbook', 'Condensed'), H['drive'])) + '</div>'
        h += f'<div class="box" style="--c:{H["col"]}"><h2>The big idea</h2><div>{B["idea"]}</div></div>'
        return h

    def hub_page(self):
        H, B = self.H, self.B
        b = self.crumb() + self.pills(-1) + self.head() + self.help
        b += (f'<div class="box" style="--c:{H["col"]}"><h2>{len(self.parts)} questions to answer</h2><ol class="qs">'
              + ''.join(f'<li>{A(self.purl(i), esc(q))}&nbsp;<span style="color:#6B777D;font-size:13px">– {esc(p["title"])}</span></li>'
                        for i, (q, p) in enumerate(zip(B['questions'], self.parts))) + '</ol></div>')
        b += f'<div class="sec"><div class="sechead"><h2 style="color:{H["col"]}">The parts</h2></div><div class="parts">'
        for i, (q, p) in enumerate(zip(B['questions'], self.parts)):
            b += (f'<a class="pcard" target="_blank" href="{self.purl(i)}" style="--pc:{p["colour"]};--pt:{p["tint"]}"><span class="door">{i + 1}</span>'
                  f'<span><span class="q">{esc(q)}</span><b>{esc(p["title"])}</b><span class="s">{esc(p["strap"])}</span></span></a>')
        b += '</div></div>'
        b += hsc_box(H, self.items, 'Past HSC questions on this topic', 'Use these to test your evidence once you have worked through the parts.')
        b += f'<div style="--c:{H["col"]};--t:{H["tint"]}">{more_box(H)}</div>'
        b += (f'<div class="navb">{A(SITE + "/shelter/" + H["prev"][0], "← " + esc(H["prev"][1]))}{A(SITE + "/shelter/shelter-overview", "Shelter overview")}'
              f'{A(self.purl(0), "Start: " + esc(self.parts[0]["title"]) + " →")}</div>')
        b += f'<div class="foot">Shelter {esc(self.code)} · {self.src}. Evidence links open the Evidence Finder. {esc(getattr(self.c, "LAWDATE", ""))}</div>'
        return page(f'{self.code} {B["title"]}', f'--c:{H["col"]};--t:#F2F2EE;{self.style}', b)

    def single_page(self):
        """Everything on one page: used where a topic has no booklet of its own."""
        H, B = self.H, self.B
        b = self.crumb() + self.head()
        b += self.help
        b += (f'<div class="box" style="--c:{H["col"]}"><h2>{len(self.parts)} questions to answer</h2><ol class="qs">'
              + ''.join(f'<li><a target="_self" href="#p{i + 1}">{esc(q)}</a>&nbsp;<span style="color:#6B777D;font-size:13px">– {esc(p["title"])}</span></li>'
                        for i, (q, p) in enumerate(zip(B['questions'], self.parts))) + '</ol></div>')
        for i, p in enumerate(self.parts):
            last = i == len(self.parts) - 1
            b += (f'<div class="band" id="p{i + 1}" style="--c:{p["colour"]};--t:{p["tint"]}"><div class="head"><div class="plate"><span>{i + 1}</span></div><div>'
                  f'<h1>{esc(p["title"])}</h1><p>{esc(p["strap"])}</p><div class="syl">Syllabus: {esc(p["syl"])}</div></div></div>'
                  + (self.bit_body() if last else self.part_body(i, with_quiz=False)) + '</div>')
        b += f'<div style="--c:{H["col"]};--t:{H["tint"]}">{more_box(H)}</div>'
        b += (f'<div class="navb">{A(SITE + "/shelter/" + H["prev"][0], "← " + esc(H["prev"][1]))}{A(SITE + "/shelter/shelter-overview", "Shelter overview")}</div>')
        b += f'<div class="foot">Shelter · {esc(B["title"])} · written for the 2027 course. Evidence links open the Evidence Finder. {esc(getattr(self.c, "LAWDATE", ""))}</div>'
        return page(B['title'], f'--c:{H["col"]};--t:{H["tint"]};{self.style}', b)

    def build(self):
        out = os.path.join(ROOT, 'shelter-explainers', self.H['slug'])
        os.makedirs(out, exist_ok=True)
        files = {'hub.html': self.single_page()} if self.single else dict(
            [('hub.html', self.hub_page())] + [(f'p{i + 1}.html', self.part_page(i)) for i in range(len(self.parts))])
        for name, text in files.items():
            with open(os.path.join(out, name), 'w', encoding='utf-8') as f:
                f.write(text)
        print(f'{self.code}: {self.H["slug"]}  ' + '  '.join(f'{n} {len(t) // 1024}K' for n, t in files.items()))
        if not self.single:
            print('   sub-page slugs: ' + ', '.join(slug(p['title']) for p in self.parts))


def main():
    codes = sys.argv[1:] or list(HUBS)
    ev = load_evidence()
    ext = json.load(open(os.path.join(ROOT, 'data', 'items-extended.json'), encoding='utf-8'))
    items = {f'{q["y"]}{q["part"]}': q for q in ext if q.get('topic') == 'shelter'}
    for code in codes:
        if not os.path.exists(os.path.join(HERE, 'shelter_content', HUBS[code]['dir'], 'content.py')):
            print(f'{code}: no content file yet, skipped')
            continue
        Hub(code, ev, items).build()


if __name__ == '__main__':
    main()
