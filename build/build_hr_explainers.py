# -*- coding: utf-8 -*-
"""Human Rights explainer pages for the class site (GitHub Pages), built from the booklet content files.

    python3 build/build_hr_explainers.py

Reads build/hr_content/<hr1|hr2a|...>/content.py (the same files that build the booklets and decks) and writes
hr-explainers/index.html (overview), hr-explainers/<slug>/ (a landing page per booklet), hr-explainers/<slug>/<n>-<part>/ (one page per part,
notes folded, with the HSC questions for that part and sample answers), and .../check-yourself/ and .../write-about-it/.
build/hr_content/site_pages.json lists every page (name, Site path, GitHub Pages address) for setting up the Google Site.
Drive file ids for the Slides / Workbook / Condensed buttons are in build/hr_content/drive_ids.json; extra resources in extras.json.

No link opens a new tab. Inside the Google Site frame the frame must never change address (the Site blanks it), so:
 links between these pages fetch the next page and write it into the same document;
 the Evidence Finder, Question Finder and other tools open in a viewer layer inside the page, with a Back button;
 Drive files open in a new tab (tested live 28 Dec 2026: Drive shows blank inside the viewer, because its sign-in is blocked in a nested frame).
"""
import textwrap, os, sys, re, html, json, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, 'hr_content'); OUT = os.path.join(ROOT, 'hr-explainers')
SITE = 'https://sites.google.com/education.nsw.gov.au/hsc-legal-studies-at-sscbwb'
PAGES_URL = 'https://phillippain.github.io/HSC-Legal-Studies'
EV = PAGES_URL + '/evidence.html#ev-'
BOOKS = [('hr1', '1', '1-nature-and-development', '#C8402F', '#fff'), ('hr2a', '2A', '2a-international-responses', '#23395B', '#fff'),
         ('hr2b', '2B', '2b-australian-responses', '#2F7A6B', '#fff'), ('hr3a', '3A', '3a-modern-slavery', '#F5B82E', '#23395B'),
         ('hr3b', '3B', '3b-asylum-seekers-and-refugees', '#7B3F8C', '#fff'), ('hr3c', '3C', '3c-child-soldiers', '#1F6F8B', '#fff')]
def site(slug):
    # Links between these pages point at the GitHub Pages address. The Google Site shows each page in a sandboxed frame
    # that blocks target="_top" (nothing happens) and blanks the frame if it navigates to another address. So inside a
    # frame the script in JS fetches the next page and writes it into the same frame; opened directly, links work normally.
    return f'{PAGES_URL}/hr-explainers/' if slug == 'hr-overview' else f'{PAGES_URL}/hr-explainers/{slug}/'
def load(d):
    spec = importlib.util.spec_from_file_location('content_' + d, os.path.join(SRC, d, 'content.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def jload(name, default):
    p = os.path.join(SRC, name)
    return json.load(open(p, encoding='utf8')) if os.path.exists(p) else default
IDS = jload('drive_ids.json', {}); EXTRAS = jload('extras.json', {})
# Evidence Finder: short name -> record id
SHORT = {}
for f in glob.glob(os.path.join(ROOT, 'evidence', '*', '*.md')):
    m = re.search(r'^short:\s*(.+)$', open(f, encoding='utf8').read(1500), re.M)
    if m: SHORT[m.group(1).strip().strip('"')] = os.path.basename(f)[:-3]
try:
    sys.path.insert(0, HERE); from analytics import inject
except Exception:
    inject = lambda t: t
STEPS = [('what', 'What it is'), ('law', 'The law'), ('example', 'An example'), ('why', 'Why it matters')]
TEE = dict(T='#23395B', E='#1F6F8B', A='#2F7A6B', C='#C8402F', L='#8A6200', P='#23395B')
TEEN = dict(T='Topic', E='Explain', A='Analysis', C='Counter', L='Link')

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Nunito,Arial,sans-serif;font-size:16px;line-height:1.55;color:#23395B;background:#F3F8FA;--pc:#1F6F8B;--pt:#E4EEF5;--leaf:#23395B}
h1,h2,h3,h4,.hd{font-family:"Baloo 2",Nunito,sans-serif;line-height:1.12;margin:0}
a{color:#1F4F7A}b{font-weight:800}
.wrap{max-width:920px;margin:0 auto;padding:0 16px 60px}
.hero{position:relative;overflow:hidden;background:var(--sky);color:var(--ink);border-radius:0 0 26px 26px;padding:26px 22px 150px;margin:0 -16px}
.hero svg{position:absolute;left:0;bottom:0;width:100%;height:150px}
.kick{font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:13px;color:var(--kick)}
.pill{display:inline-flex;align-items:center;gap:9px;background:#fff;color:#23395B;border-radius:999px;padding:4px 16px 4px 5px;font-weight:800;margin:10px 0 6px}
.pill i{font-style:normal;width:36px;height:36px;border-radius:50%;background:#F5B82E;color:#23395B;display:grid;place-items:center;font:800 18px "Baloo 2",sans-serif}
.hero h1{font-size:clamp(30px,6vw,50px);font-weight:800;max-width:15em}
.hero p{margin:8px 0 0;max-width:34em;font-weight:600;font-size:17px;position:relative}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;position:relative}
.btn{display:inline-block;background:#fff;color:#23395B;font-weight:800;text-decoration:none;border-radius:12px;padding:8px 14px;font-size:15px;border:2px solid #fff}
.btn.alt{background:transparent;color:var(--ink);border-color:var(--ink)}
.crumb{font-size:14px;font-weight:700;margin:12px 0 0}.crumb a{text-decoration:none}
.care{background:#FFF3D1;border-radius:14px;padding:12px 16px;margin:16px 0 0;font-size:15px}
.idea{background:#fff;border:2px solid #1F6F8B;border-radius:16px;padding:14px 18px;margin:18px 0}
.idea .lab,.lab{font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:12.5px;color:#4A5D7A}
.tabs{top:0;z-index:5;background:#F3F8FA;padding:10px 0;display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 4px}
.tabs a{flex:none;display:flex;align-items:center;gap:7px;text-decoration:none;font-weight:800;font-size:14.5px;color:#23395B;background:#fff;border:2px solid var(--c);border-radius:999px;padding:5px 14px 5px 5px;min-height:44px}
.tabs a i{font-style:normal;width:30px;height:30px;border-radius:50%;background:var(--c);color:#fff;display:grid;place-items:center;font:800 15px "Baloo 2",sans-serif}
.tabs a.on{background:var(--c);color:#fff}.tabs a.on i{background:#fff;color:var(--c)}
.part{border-left:4px solid var(--leaf);padding-left:20px;margin:26px 0 0 14px;scroll-margin-top:70px}
.pb{position:relative;background:var(--pc);color:#fff;border-radius:20px;padding:16px 20px}
.pb .node{position:absolute;left:-48px;top:50%;margin-top:-25px;width:50px;height:50px;border-radius:50%;background:#F5B82E;border:4px solid #F3F8FA;color:#23395B;display:grid;place-items:center;font:800 26px "Baloo 2",sans-serif}
.pb .k{font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:12.5px;color:#FFE08A}
.pb h2{font-size:clamp(24px,4.6vw,32px);font-weight:800}.pb p{margin:4px 0 0;font-weight:600}
.box{border-radius:16px;padding:14px 18px;margin:14px 0}
.goals{background:var(--pt)}.goals ul{margin:6px 0 0;padding-left:20px}.goals h3,.terms h3,.fig h3{font-size:20px;color:var(--pc);font-weight:800}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 22px}
.terms{background:#fff;border:2px solid var(--pc)}.terms dl{margin:8px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 22px}
.terms dt{font:800 17px "Baloo 2",sans-serif;color:var(--pc)}.terms dd{margin:0;font-size:15px}
.sub{position:relative;margin:26px 0 0;scroll-margin-top:70px}
.sub>h3{position:relative;font-size:clamp(21px,4vw,26px);font-weight:800;color:var(--pc);margin-bottom:10px}
.sub>h3 .n{position:absolute;left:-41px;top:50%;margin-top:-17px;width:34px;height:34px;border-radius:50%;background:var(--leaf);border:3px solid #F3F8FA;color:#fff;display:grid;place-items:center;font:800 12.5px "Baloo 2",sans-serif}
.notes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.nc{background:#fff;border:2px solid var(--nc);border-radius:14px;padding:11px 15px}
.nc:nth-child(1){--nc:#1F6F8B}.nc:nth-child(2){--nc:#4C9A5B}.nc:nth-child(3){--nc:#E0A21A}.nc:nth-child(4){--nc:#E0604F}
.nc .h{display:flex;align-items:center;gap:8px;font-weight:800;margin-bottom:3px}.nc .h i{font-style:normal;width:22px;height:22px;border-radius:50%;background:var(--nc);color:#fff;display:grid;place-items:center;font-size:13px}
.nc:nth-child(3) .h i{color:#23395B}
.fig{background:#fff;border:2px dashed var(--pc);overflow-x:auto}
.src{font-size:13.5px;color:#4A5D7A;margin-top:8px}
.tree{display:flex;flex-direction:column;align-items:center;margin-top:10px;min-width:560px}
.troot{background:var(--pc);color:#fff;font-weight:800;border-radius:999px;padding:5px 20px}
.tstem{width:4px;height:14px;background:var(--leaf)}.tbar{height:4px;background:var(--leaf);border-radius:2px}
.tbr{display:grid;gap:8px;width:100%}.tb{display:flex;flex-direction:column;align-items:center;text-align:center;font-size:14.5px;line-height:1.35}
.tb>i{width:4px;height:12px;background:var(--leaf)}.tb div{background:var(--pt);border-radius:13px;padding:8px 9px;width:100%;flex:1}
.tb:nth-child(4n+2) div{background:#FFF3D1}.tb:nth-child(4n+3) div{background:#E3F1EE}.tb:nth-child(4n+4) div{background:#FDE7E3}.tb b{display:block}
.tl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-top:4px solid var(--leaf);margin-top:16px;min-width:600px}
.tl div{position:relative;padding:10px 10px 0 0;font-size:14.5px}.tl div:before{content:"";position:absolute;top:-9px;left:0;width:14px;height:14px;border-radius:50%;background:var(--pc);border:2px solid #fff}
.tl b{display:block;font:800 22px "Baloo 2",sans-serif;color:var(--pc)}.tl strong{display:block}
.flow{display:flex;align-items:stretch;gap:6px;margin-top:10px;min-width:600px}
.flow div{flex:1;background:var(--pt);border:2px solid var(--pc);border-radius:13px;padding:9px;font-weight:700;font-size:14.5px;text-align:center;display:flex;align-items:center;justify-content:center}
.flow span{display:flex;align-items:center;color:var(--pc);font-weight:800}
.note{background:var(--pt);border-radius:12px;padding:9px 13px;margin-top:10px;font-size:15px}
.split{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:10px}.split>div{background:var(--pt);border-radius:13px;padding:10px 14px;min-width:0}
.split h4{font-size:17px;color:var(--pc);border-bottom:2px solid var(--pc);padding-bottom:3px;margin-bottom:5px}.split ul{margin:0;padding-left:18px}
.mid{text-align:center;font-weight:800;border:2px dashed var(--pc);border-radius:999px;padding:5px 12px;margin-top:10px;font-size:15px}
.card{position:relative;background:#EEF1F6;border-radius:18px;padding:16px 18px;margin:14px 0}
.card.anchor{background:var(--pt)}
.card.anchor:before{content:"";position:absolute;left:-36px;top:18px;width:20px;height:20px;border-radius:50% 50% 50% 0;transform:rotate(45deg);background:#F5B82E;border:3px solid #F3F8FA}
.tag{display:inline-block;background:#5A6F78;color:#fff;font-weight:800;font-size:12.5px;letter-spacing:.08em;border-radius:999px;padding:2px 12px}
.card.anchor .tag{background:var(--pc)}
.card h4{font-size:21px;color:var(--pc);font-weight:800;margin:6px 0 0}.card .sb{font-weight:700;color:#4A5D7A}
.cg{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:14px;margin-top:10px}
.cg ul{margin:4px 0 0;padding-left:19px}.cg li{margin:3px 0}
.law{font-size:14.5px;margin-top:8px}
.stat{display:flex;align-items:baseline;gap:10px;border-top:2px dotted #8FA3C0;margin-top:10px;padding-top:8px}.stat b{font:800 30px "Baloo 2",sans-serif;color:var(--pc);white-space:nowrap}.stat span{font-size:14.5px;color:#4A5D7A}
.how{background:#fff;border-radius:14px;padding:12px 15px}
details{margin-top:10px;border-top:2px dotted #8FA3C0;padding-top:8px}
summary{cursor:pointer;font-weight:800;min-height:44px;display:flex;align-items:center;gap:8px;list-style:none}
summary::-webkit-details-marker{display:none}
summary:after{content:"Show answer";margin-left:auto;flex:none;background:var(--pc);color:#fff;border-radius:999px;padding:3px 13px;font-size:13.5px}
details[open] summary:after{content:"Hide"}
.ans{color:#0B5A3C;font-style:italic;margin:4px 0 0}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}td,th{border-bottom:1px solid #D5DCE8;padding:7px 8px;vertical-align:top;text-align:left}th{color:var(--pc);font-size:13px;text-transform:uppercase;letter-spacing:.05em}
td:first-child{font-weight:700;width:38%}
.scroll{overflow-x:auto}
.mrow{display:flex;gap:10px;margin:8px 0}.tee{flex:none;width:28px;height:28px;border-radius:50%;color:#fff;display:grid;place-items:center;font:800 15px "Baloo 2",sans-serif}
.mrow .l{font-size:12px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:#4A5D7A;display:block}
.q{font:800 19px "Baloo 2",sans-serif;color:#23395B}
.bank{background:#FFF3D1;border-radius:12px;padding:8px 13px;margin:8px 0;font-size:15px}
.ev{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 22px}.ev h4{font-size:15px;display:flex;align-items:center;gap:7px;border-bottom:1px solid #D5DCE8;padding-bottom:3px}
.ev h4 i{font-style:normal;width:24px;height:24px;border-radius:50%;background:var(--pc);color:#fff;display:grid;place-items:center;font-size:13px}.ev ul{margin:5px 0 0;padding-left:18px;font-size:15px}
.mcq{background:#fff;border-radius:14px;padding:12px 15px;margin:10px 0}.mcq p{margin:0 0 6px;font-weight:800}
.mcq button{display:flex;gap:9px;align-items:flex-start;width:100%;text-align:left;font:inherit;color:inherit;background:#F3F8FA;border:2px solid #D5DCE8;border-radius:12px;padding:8px 11px;margin:5px 0;cursor:pointer;min-height:44px}
.mcq button i{font-style:normal;flex:none;width:24px;height:24px;border-radius:50%;border:2px solid #1F6F8B;display:grid;place-items:center;font-weight:800;font-size:13px}
.mcq button.ok{background:#E3F1EE;border-color:#2F7A6B}.mcq button.no{background:#FDE7E3;border-color:#C8402F}
.mcq .fb{font-weight:800;margin-top:4px;min-height:1.4em}
.more a{display:block;background:#fff;border-radius:12px;padding:9px 13px;margin:6px 0;text-decoration:none;font-weight:700}
.vid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.vid iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:12px}
.foot{margin-top:34px;font-size:14px;color:#4A5D7A}
.grid6{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:14px}
.bk{display:block;text-decoration:none;color:#23395B;background:#fff;border-radius:18px;padding:16px 18px;border-top:8px solid var(--c)}
.bk .num{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--c);color:var(--f);font:800 20px "Baloo 2",sans-serif}
.bk h3{font-size:21px;margin:8px 0 4px;font-weight:800}.bk ul{margin:6px 0 0;padding-left:18px;font-size:15px}.bk .go{display:inline-block;margin-top:10px;font-weight:800;color:#1F4F7A}
.otree{width:100%;height:auto;display:block}
.hero.sm{padding:20px 22px 122px}.hero.sm svg{height:150px}.hero.sm p{max-width:30em}.hero.sm svg>path:last-child{display:none}.hero.sm h1{font-size:clamp(27px,5.4vw,42px);margin-top:6px}
.sec{font-size:24px;font-weight:800;color:#23395B;margin:24px 0 0}
.pager{display:flex;justify-content:space-between;gap:12px;margin:30px 0 0;font-weight:800}.pager a{text-decoration:none;background:#fff;border:2px solid #1F6F8B;border-radius:999px;padding:8px 16px;min-height:44px;display:flex;align-items:center}
.tools{display:flex;align-items:center;gap:12px;margin:8px 0 0;font-size:14.5px;color:#4A5D7A}
.tools button{font:800 14.5px Nunito,Arial,sans-serif;color:#23395B;background:#fff;border:2px solid #23395B;border-radius:999px;padding:6px 16px;min-height:40px;cursor:pointer}
details.fold{border:2px solid #D5DCE8;background:#fff;border-radius:14px;padding:0;margin:8px 0 0}
details.fold>summary{padding:6px 12px 6px 14px;min-height:48px}
details.fold>summary:after{content:"Open";background:#E4EEF5;color:#23395B}
details.fold[open]>summary:after{content:"Close"}
details.fold[open]{border-color:var(--pc)}
details.fold .fin{padding:0 14px 14px}
details.fold .fin>.box,details.fold .fin>.card{margin:0}
details.fold.wide .fin{padding:0 8px 8px}
details.fold .fin>.fig{border:0;padding:6px 8px}details.fold .fin>.fig>h3{display:none}
.fd{flex:none;width:14px;height:14px;border-radius:50%}
.ft{display:block}.fk{display:block;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:#4A5D7A;font-weight:800;line-height:1.2}
.nc.one{--nc:#1F6F8B}
.tdl{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 22px}.tdl dt{font:800 17px "Baloo 2",sans-serif;color:var(--pc)}.tdl dd{margin:0;font-size:15px}
details.fold.res .more a{background:#F3F8FA}
.tabs a.on{background:var(--c);color:#fff}
@media (max-width:350px){.tabs{flex-wrap:wrap !important}}
@media (max-width:640px){.tabs{position:sticky;gap:5px;flex-wrap:nowrap;justify-content:flex-start}.tabs .tn{display:none}.tabs a{padding:4px;min-height:42px;min-width:42px;justify-content:center}.tabs a i{width:30px;height:30px}.tdl{grid-template-columns:minmax(0,1fr)}.hero.sm{padding-bottom:84px}.hero.sm svg{height:84px}.pager a{font-size:14.5px;padding:8px 13px}}
@media (max-width:640px){.g2,.terms dl,.notes,.split,.cg,.ev,.grid6,.vid{grid-template-columns:minmax(0,1fr)}.part{margin-left:10px;padding-left:16px}.pb .node{left:-42px;width:44px;height:44px;margin-top:-22px;font-size:22px}.sub>h3 .n{left:-35px;width:30px;height:30px;margin-top:-15px;font-size:11px}.card.anchor:before{left:-30px}td:first-child{width:auto}}
.hero.sm{padding-bottom:156px}@media (max-width:640px){.hero.sm{padding-bottom:90px}}
.mks{margin-right:6px}
.pill{color:#23395B}.pill i{background:var(--bc);color:var(--bi)}
.btn{color:#23395B;border-color:#23395B}.btn.alt{background:rgba(255,255,255,.55);color:#23395B;border-color:#23395B}
.part{border-left:4px dotted #23395B}
.sub>h3 .n{background:#fff;border:2px dashed #23395B;color:#23395B;box-shadow:0 0 0 3px #F3F8FA}
.card.anchor:before{border-radius:50%;transform:rotate(-12deg);background:#fff;border:2px solid #2F4FA3;box-shadow:inset 0 0 0 2px #fff,inset 0 0 0 3.5px #2F4FA3}
.card.anchor .tag{background:none;color:#B8321F;border:1.6px solid #B8321F;outline:1px solid #B8321F;outline-offset:2px;border-radius:3px;font-family:"DM Mono",monospace;font-weight:500;transform:rotate(-2deg)}
.tstem,.tbar,.tb>i{background:#23395B}.tl{border-top:4px dotted #23395B}
.seven{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;margin-top:10px}.seven div{background:var(--pt);border-radius:13px;padding:9px 11px;font-size:14.5px}.seven b{display:block;font:800 21px "Baloo 2",sans-serif;color:var(--pc)}
.mks{display:inline-block;margin-left:8px;font:500 12px "DM Mono",monospace;letter-spacing:.08em;text-transform:uppercase;color:#B8321F;border:1.5px solid #B8321F;outline:1px solid #B8321F;outline-offset:2px;border-radius:3px;padding:0 7px;transform:rotate(-3deg);white-space:nowrap}
.hq{background:#fff;border-radius:14px;padding:10px 14px;margin:8px 0}.hq p{margin:0;font-weight:700}.hq .ptab{font-weight:400}
.mgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.mg{background:#FFF0D6;border-radius:14px;padding:12px}.mg:nth-child(2){background:#E4EEF5}.mg:nth-child(3){background:#E3F1EE}.mg:nth-child(4){background:#FDE7E3}
.mgs{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:50%;border:2px solid #2F4FA3;box-shadow:inset 0 0 0 2.5px #fff,inset 0 0 0 3.5px #2F4FA3;color:#2F4FA3;font:500 9px "DM Mono",monospace;letter-spacing:.08em;text-transform:uppercase;transform:rotate(-9deg);background:#fff;line-height:1;text-align:center}.mgs b{display:block;font:500 19px "DM Mono",monospace}
.mg h4{font-size:16px;margin:8px 0 2px}.mg p{margin:0;font-size:14.5px}.mg em{display:block;font-size:13.5px;color:#4A5D7A;margin-top:3px}
#viewer{display:none;position:fixed;inset:0;z-index:50;background:#F3F8FA;flex-direction:column}#viewer.on{display:flex}
.vbar{display:flex;align-items:center;gap:12px;padding:8px 12px;background:#23395B;color:#fff}.vbar b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#vback{flex:none;font:800 15px Nunito,Arial,sans-serif;color:#23395B;background:#fff;border:0;border-radius:999px;padding:8px 16px;min-height:44px;cursor:pointer}
#vframe{flex:1;width:100%;border:0;background:#fff}html.vopen{overflow:hidden}
@media (max-width:640px){.seven,.mgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
"""
JS = """
document.querySelectorAll('.mcq').forEach(function(m){var done=false;m.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){if(done)return;var ok=b.dataset.ok==='1';b.classList.add(ok?'ok':'no');var fb=m.querySelector('.fb');if(ok){done=true;fb.textContent='Correct.';}else{fb.textContent='Not quite. Try again.';}});});});
var oa=document.getElementById('openall');if(oa){oa.addEventListener('click',function(){var on=oa.getAttribute('aria-pressed')!=='true';document.querySelectorAll('details.fold').forEach(function(d){d.open=on;});oa.setAttribute('aria-pressed',on?'true':'false');oa.textContent=on?'Close all':'Open all';});}
(function(){if(window.top===window)return;var P='__PAGES__/hr-explainers/';document.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;var a=e.target.closest?e.target.closest('a'):null;if(!a)return;var h=a.getAttribute('href')||'';if(h.indexOf(P)!==0||a.getAttribute('target')==='_blank')return;e.preventDefault();fetch(h,{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){document.open();document.write(t);document.close();window.scrollTo(0,0);}).catch(function(){window.open(h,'_blank');});});})();
(function(){document.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;var a=e.target.closest?e.target.closest('a[data-view]'):null;if(!a)return;e.preventDefault();var v=document.getElementById('viewer');if(!v){v=document.createElement('div');v.id='viewer';v.setAttribute('role','dialog');v.setAttribute('aria-modal','true');v.innerHTML='<div class="vbar"><button type="button" id="vback">\u2190 Back to the page</button><b id="vtitle"></b></div><iframe id="vframe" title="Viewer" allow="fullscreen"></iframe>';document.body.appendChild(v);v.querySelector('#vback').addEventListener('click',function(){v.classList.remove('on');v.querySelector('#vframe').src='about:blank';document.documentElement.classList.remove('vopen');if(v._from)v._from.focus();});}v._from=a;v.querySelector('#vtitle').textContent=a.getAttribute('data-vt')||a.textContent;v.querySelector('#vframe').src=a.getAttribute('data-view');v.classList.add('on');document.documentElement.classList.add('vopen');v.querySelector('#vback').focus();});document.addEventListener('keydown',function(e){var v=document.getElementById('viewer');if(e.key==='Escape'&&v&&v.classList.contains('on'))v.querySelector('#vback').click();});})();
""".replace('__PAGES__', PAGES_URL)
def stamp(cx, cy, r, top, mids, bot, col, rot, fid):
    r2 = r * 0.69; rt = r * 0.76; rb = r * 0.94
    t = f'<defs><path id="{fid}t" d="M{cx - rt} {cy}a{rt} {rt} 0 0 1 {2 * rt} 0"/><path id="{fid}b" d="M{cx - rb} {cy}a{rb} {rb} 0 0 0 {2 * rb} 0"/></defs><g transform="rotate({rot} {cx} {cy})" opacity=".85"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="{r * 0.08:.1f}"/><circle cx="{cx}" cy="{cy}" r="{r2:.1f}" fill="none" stroke="{col}" stroke-width="{r * 0.03:.1f}"/>'
    t += f'<text font-family="DM Mono, monospace" font-size="{r * 0.175:.1f}" letter-spacing="{r * 0.035:.1f}" fill="{col}" text-anchor="middle"><textPath href="#{fid}t" startOffset="50%">{top}</textPath></text><text font-family="DM Mono, monospace" font-size="{r * 0.175:.1f}" letter-spacing="{r * 0.05:.1f}" fill="{col}" text-anchor="middle"><textPath href="#{fid}b" startOffset="50%">★ {bot} ★</textPath></text>'
    for i, m in enumerate(mids): t += f'<text x="{cx}" y="{cy + r * [-0.28, 0.06, 0.4][i]:.1f}" text-anchor="middle" font-family="DM Mono, monospace" font-size="{r * [0.145, 0.3, 0.3][i]:.1f}" fill="{col}">{m}</text>'
    return t + '</g>'
STAMPS = {}
def scene(code, sky):
    sun = '#F5B82E'; hill = '#C8402F' if sky.upper() in ('#F5B82E', '#FBD9A5') else sky
    st = STAMPS.get(code) or dict(top='UNITED NATIONS', mids=['ADOPTED', '10 DEC', '1948'], bot='PARIS')
    pos = [(470, 104), (520, 70), (575, 50), (632, 50), (686, 70), (730, 104)]
    g = '<path d="M470 104C490 84 500 78 520 70S556 54 575 50S614 46 632 50S672 60 686 70S722 92 730 104" fill="none" stroke="#23395B" stroke-width="2.6" stroke-dasharray="0.1 7.5" stroke-linecap="round"/>'
    for (d, c, sl, col, ink), (x, y) in zip(BOOKS, pos):
        on = c == code; dash = '' if on else 'stroke-dasharray="4 3"'
        g += f'<circle cx="{x}" cy="{y}" r="{15 if on else 12}" fill="{col if on else "#FFF4E2"}" stroke="{"#fff" if on else "#23395B"}" stroke-width="{2.5 if on else 1.6}" {dash}/><text x="{x}" y="{y + 4}" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="{12 if on else 9.5}" fill="{ink if on else "#23395B"}">{c}</text>'
    return f'''<svg viewBox="0 0 760 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><circle cx="640" cy="128" r="34" fill="{sun}"/><path d="M0 122C150 96 320 102 470 122S690 134 760 118V150H0z" fill="#E98A5B"/><path d="M0 138C200 122 420 128 760 136V150H0z" fill="{hill}"/>{g}{stamp(86, 82, 40, st['top'], st['mids'], st['bot'], '#2F4FA3', -13, 'st')}</svg>'''
def page(title, body, sky='#1F6F8B', ink='#fff', desc=''):
    kick = '#7A2A1E'; bc, bi = sky, ink; sky, ink = '#FBD9A5', '#23395B'
    t = f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} | HSC Legal Studies: Human Rights</title><meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=DM+Mono:wght@500&family=Nunito:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap">
<style>{CSS}</style></head><body style="--sky:{sky};--ink:{ink};--kick:{kick};--bc:{bc};--bi:{bi}"><div class="wrap">{body}</div><script>{JS}</script></body></html>'''
    return inject(t)
def tree(root, branches):
    n = len(branches)
    h = ''.join(f'<div class="tb"><i></i><div><b>{a}</b>{b}</div></div>' for a, b in branches)
    return f'<div class="tree"><div class="troot">{root}</div><div class="tstem"></div><div class="tbar" style="width:calc({100 - 100 / n:.3f}% - {8 * (n - 1) / n:.2f}px)"></div><div class="tbr" style="grid-template-columns:repeat({n},minmax(0,1fr))">{h}</div></div>'
def visual(v):
    k = v['kind']; h = f'<section class="box fig"><h3>{v["title"]}</h3>'
    if k == 'tree': h += tree(v['root'], v['branches']) + (f'<div class="src">{v["note"]}</div>' if v.get('note') else '')
    elif k == 'timeline': h += '<div class="tl">' + ''.join(f'<div><b>{a}</b><strong>{b}</strong>{c}</div>' for a, b, c in v['items']) + '</div>' + (f'<div class="note">{v["notice"]}</div>' if v.get('notice') else '')
    elif k == 'flow': h += '<div class="flow">' + '<span>→</span>'.join(f'<div>{s}</div>' for s in v['steps']) + '</div>' + (f'<div class="note"><b>{v.get("notehead", "Note")}:</b> {v["note"]}</div>' if v.get('note') else '')
    elif k == 'split':
        L, R = v['left'], v['right']
        h += '<div class="split">' + ''.join(f'<div><h4>{x[0]}</h4><ul>' + ''.join(f'<li>{i}</li>' for i in x[1]) + '</ul></div>' for x in (L, R)) + f'</div><div class="mid">{v["mid"]}</div>'
    elif k == 'seven': h += '<div class="seven">' + ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in v['items']) + '</div>' + (f'<div class="src">{v["source"]}</div>' if v.get('source') else '')
    return h + '</section>'
def card(c):
    anchor = c['kind'].startswith('ANCHOR'); rid = SHORT.get(c['finder'])
    finder = f'<div class="law">Evidence Finder: <a href="{EV}{rid}" data-view="{EV}{rid}" data-vt="Evidence Finder"><b>{c["finder"]}</b></a></div>' if rid else ''
    return f'''<section class="card {'anchor' if anchor else ''}"><span class="tag">{c['kind']}</span><h4>{c['title']}</h4><div class="sb">{c['sub']}</div>
<div class="cg"><div><div class="lab">The facts</div><ul>{''.join(f'<li>{f}</li>' for f in c['facts'])}</ul><div class="law"><b>Law:</b> {c['law']}</div>{finder}<div class="stat"><b>{c['stat'][0]}</b><span>{c['stat'][1]}</span></div></div>
<div class="how"><div class="lab">{c['how_title']}</div><p style="margin:4px 0 0">{c['how']}</p><details><summary>Your turn: {c['turn']}</summary><p class="ans">{c['ans']}</p></details></div></div></section>'''
def slugify(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s)).lower().replace('&', ' and ').replace("'", '').replace('’', '')
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
def plain(s): return html.unescape(re.sub(r'<[^>]+>', '', s))
def tee(l): return f'<span class="tee" style="background:{TEE[l]}">{l}</span>'
def drive(fid): return f'https://drive.google.com/file/d/{fid}/view'
def dview(fid): return f'https://drive.google.com/file/d/{fid}/preview'
def fold(label, inner, kind='', dot='', cls=''):
    d = f'<i class="fd" style="background:{dot}"></i>' if dot else ''
    k = f'<span class="fk">{kind}</span>' if kind else ''
    return f'<details class="fold {cls}"><summary>{d}<span class="ft">{k}{label}</span></summary><div class="fin">{inner}</div></details>'
def marks(q): return re.sub(r'\s*\[(\d+) marks?\]', lambda m: f' <span class="mks">{m.group(1)} mark{"" if m.group(1) == "1" else "s"}</span>', q)
def practise(s):
    """The workbook questions for one section, each with its sample answer behind a tap."""
    h = ''; n = 0; hsc = 0
    for kind, title, blocks in s.get('tasks', []):
        for b in blocks:
            if not isinstance(b, tuple): continue
            if b[0] == 'q':
                q = re.sub(r'^\d+\.\s*', '', b[1]); n += 1; hsc += 'HSC 20' in q
                h += f'<div class="hq"><p>{marks(q)}</p><details><summary>Write your answer first</summary><p class="ans">{b[3]}</p></details></div>'
            elif b[0] == 'table':
                n += 1; cell = lambda v: v[1] if isinstance(v, tuple) else v
                tb = '<div class="scroll"><table><tr>' + ''.join(f'<th>{x}</th>' for x in b[2]) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{cell(v)}</td>' for v in r) + '</tr>' for r in b[3]) + '</table></div>'
                h += f'<div class="hq"><p>{re.sub(r"^[0-9]+[.] *", "", b[1])}</p><details><summary>Try it, then see the completed table</summary>{tb}</details></div>'
            elif b[0] == 'flowq':
                n += 1; steps = [x[1] if isinstance(x, tuple) else x for x in b[2]]
                h += f'<div class="hq"><p>{re.sub(r"^[0-9]+[.] *", "", b[1])}</p><details><summary>Try it, then see the completed chain</summary><div class="scroll"><div class="flow">' + '<span>→</span>'.join(f'<div>{x}</div>' for x in steps) + '</div></div></details></div>'
    if not n: return None
    return (f'{n} question{"s" if n != 1 else ""}' + (f', {hsc} from past HSC papers' if hsc else '') + ', with sample answers', h)
def pages_of(c, slug):
    """Every page of one booklet after the landing page: (key, path, menu name, short tab label, part)."""
    out = []
    for p in c.PARTS: out.append((str(p['n']), f'{slug}/{p["n"]}-{slugify(p["title"])}', f'Part {p["n"]}: {plain(p["title"])}', plain(p['title']), p))
    out.append(('check', f'{slug}/check-yourself', 'Check yourself', 'Check yourself', c.PART5))
    out.append(('write', f'{slug}/write-about-it', 'Write about it', 'Write about it', c.PART5))
    return out
def extras_for(code, key):
    x = EXTRAS.get(code) or {}
    return {k: [i for i in x.get(k, []) if str(i.get('part', '0')) == str(key)] for k in ('videos', 'files', 'links')}
def view_attr(u, title):
    m = re.search(r'drive\.google\.com/(?:file/d/|open\?id=)([\w-]+)', u)
    if u.startswith(PAGES_URL): return f' data-view="{html.escape(u)}" data-vt="{html.escape(title)}"'
    return ' target="_blank" rel="noopener"'
def extras_inner(x):
    h = ''
    if x.get('videos'): h += '<div class="lab" style="margin-top:6px">Videos</div><div class="vid">' + ''.join(f'<iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/{v["id"]}" title="{html.escape(v.get("title", "Video"))}" allowfullscreen></iframe>' for v in x['videos']) + '</div>'
    for key, lab in (('files', 'Files'), ('links', 'Further reading')):
        if x.get(key): h += f'<div class="lab" style="margin-top:10px">{lab}</div><div class="more">' + ''.join(f'<a href="{html.escape(i["url"])}"{view_attr(i["url"], i["title"])}>{html.escape(i["title"])}</a>' for i in x[key]) + '</div>'
    return h
def extras_fold(code, key, label):
    x = extras_for(code, key); n = sum(len(v) for v in x.values())
    return fold(f'{label} ({n})', extras_inner(x), cls='res') if n else ''
def hero(code, sky, kick, title, strap, pill='', btn='', small=False):
    return f'''<header class="hero{' sm' if small else ''}">{scene(code, sky)}<div class="kick">{kick}</div>{pill}<h1>{title}</h1><p>{strap}</p>{f'<div class="btns">{btn}</div>' if btn else ''}</header>'''
def nav(code, slug, B, pgs, cur):
    h = f'<p class="crumb"><a href="{site("hr-overview")}" target="_self">← Human Rights overview</a> &nbsp;·&nbsp; <a href="{site(slug)}" target="_self">← {code} {B["title"]}</a></p>'
    h += '<nav class="tabs" aria-label="Pages in this booklet">'
    for key, path, name, short, p in pgs:
        lab = key if key.isdigit() else ('✓' if key == 'check' else '✎')
        col = p['colour'] if key.isdigit() else ('#2F7A6B' if key == 'check' else '#C8402F')
        on = ' class="on" aria-current="page"' if key == cur else ''
        h += f'<a href="{site(path)}" target="_self" title="{short}" style="--c:{col}"{on}><i>{lab}</i><span class="tn">{short}</span></a>'
    return h + '</nav>'
def pager(code, slug, pgs, cur):
    keys = [p[0] for p in pgs]; i = keys.index(cur)
    prev = (site(pgs[i - 1][1]), pgs[i - 1][3]) if i else (site(slug), f'Booklet {code}')
    bi = [b[1] for b in BOOKS].index(code)
    nxt = (site(pgs[i + 1][1]), pgs[i + 1][3]) if i < len(pgs) - 1 else ((site(BOOKS[bi + 1][2]), f'Booklet {BOOKS[bi + 1][1]}') if bi < len(BOOKS) - 1 else (site('hr-overview'), 'Human Rights overview'))
    return f'<p class="pager"><a href="{prev[0]}" target="_self">← {prev[1]}</a><a href="{nxt[0]}" target="_self">{nxt[1]} →</a></p>'
OPENALL = '<p class="tools"><button type="button" id="openall" aria-pressed="false">Open all</button><span>Tap a row to open it.</span></p>'
def write_page(path, title, body, sky, ink, desc):
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(page(title, body, sky, ink, desc))
def foot(c): return f'<p class="foot">Sydney Secondary College Blackwattle Bay · HSC Legal Studies · {c.LAWDATE} · {c.VERSION}</p>'
def part_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK
    h = hero(code, sky, f'Human Rights {code} · {B["title"]} · Part {p["n"]} of {len(c.PARTS)}', p['title'], p['strap'], small=True) + nav(code, slug, B, pgs, key)
    if B.get('care'): h += f'<div class="care"><b>Look after yourself.</b> {B["care"]}</div>'
    h += OPENALL + f'<section class="part" style="--pc:{p["colour"]};--pt:{p["tint"]}">'
    goals = f'<div class="g2"><div><div class="lab">You are learning to</div><ul>{"".join(f"<li>{x}</li>" for x in p["li"])}</ul></div><div><div class="lab">By the end you can</div><ul>{"".join(f"<li>{x}</li>" for x in p["ican"])}</ul></div></div><p class="src">Syllabus: {p["syl"]}</p>'
    h += fold('What you will learn', goals) + fold(f'Key terms ({len(p["terms"])})', '<dl class="tdl">' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in p['terms']) + '</dl>')
    cols = ['#1F6F8B', '#4C9A5B', '#E0A21A', '#E0604F']
    for s in p['subs']:
        h += f'<div class="sub" id="s{s["id"].replace(".", "-")}"><h3><span class="n">{s["id"]}</span>{s["title"]}</h3><div class="nc one"><div class="h"><i>1</i>What it is</div>{s["notes"]["what"]}</div>'
        for i, (k, lab) in enumerate(STEPS[1:]): h += fold(lab, s['notes'][k], dot=cols[i + 1])
        if s.get('visual'): h += fold(s['visual']['title'], visual(s['visual']), kind='Diagram', dot=p['colour'], cls='wide')
        if s.get('card'):
            cd = s['card']; h += fold(cd['title'], card(cd), kind=cd['kind'].title().replace('Anchor F', 'Anchor F'), dot='#F5B82E', cls='wide anchorf' if cd['kind'].startswith('ANCHOR') else 'wide')
        pr = practise(s)
        if pr: h += fold(pr[0], pr[1], kind='Practise', dot='#C8402F', cls='wide')
        h += '</div>'
    r = extras_fold(code, key, 'More resources for this part')
    if r: h += f'<div class="sub"><h3><span class="n">+</span>Go further</h3>{r}</div>'
    h += '</section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Part {p["n"]}: {plain(p["title"])}', h, sky, ink, plain(p['strap']))
def check_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK; sc = p['scenario']
    h = hero(code, sky, f'Human Rights {code} · {B["title"]}', 'Check yourself', 'A scenario to apply the law to, then six multiple-choice questions.', small=True) + nav(code, slug, B, pgs, key)
    h += OPENALL + '<section class="part" style="--pc:#2F7A6B;--pt:#E3F1EE">'
    worked = f'<p style="margin-top:0">{sc["worked"]}</p><div class="scroll"><table>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in sc['rows']) + '</table></div>'
    h += f'<div class="sub"><h3><span class="n">1</span>Apply it to a scenario</h3>' + fold(sc['worked_title'].replace('Worked example: ', ''), worked, kind='Worked example', dot='#2F7A6B', cls='wide')
    h += f'<div class="card"><span class="tag">YOUR TURN</span><h4>{sc["yours_title"].replace("Your turn: ", "")}</h4><p>{sc["yours"]}</p><p><b>Answer each question yourself first, then check.</b></p>' + ''.join(f'<details><summary>{a}</summary><p class="ans">{b}</p></details>' for a, b in sc['yrows']) + '</div></div>'
    h += '<div class="sub"><h3><span class="n">2</span>Six questions</h3>'
    for i, (q, opts, a) in enumerate(p['mcq']):
        h += f'<div class="mcq"><p>{i + 1}. {q}</p>' + ''.join(f'<button type="button" data-ok="{1 if j == a else 0}"><i>{"ABCD"[j]}</i><span>{o}</span></button>' for j, o in enumerate(opts)) + '<div class="fb" aria-live="polite"></div></div>'
    h += '</div></section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Check yourself', h, sky, ink, f'Scenario and multiple-choice questions for Human Rights {code}: {plain(B["title"])}.')
def writing_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK; w, ev = p['writing'], p['evidence']
    h = hero(code, sky, f'Human Rights {code} · {B["title"]}', 'Write about it', 'How much to write, a model answer, sentence starters, a past HSC question and the evidence to use.', small=True) + nav(code, slug, B, pgs, key)
    h += OPENALL + '<section class="part" style="--pc:#C8402F;--pt:#FDE7E3">'
    if p.get('marks'):
        h += '<div class="sub"><h3><span class="n">0</span>How much to write</h3><p style="margin:0 0 8px">Read the marks first: they tell you how much to write.</p><div class="mgrid">' + ''.join(f'<div class="mg"><span class="mgs"><span><b>{m}</b>marks</span></span><h4>{verb}</h4><p>{how}</p><em>{eg}</em></div>' for m, verb, how, eg in p['marks']) + '</div></div>'
    h += f'<div class="sub"><h3><span class="n">1</span>A model {"answer" if w.get("frame") else "paragraph"}</h3><div class="card anchor"><span class="tag">MODEL</span><p class="q" style="margin:8px 0">{w["question"]}</p>' + ''.join(f'<div class="mrow">{tee(l)}<div><span class="l">{nm}</span>{t}</div></div>' for l, nm, t in w['model']) + '</div></div>'
    starters = '<p style="margin-top:0">Finish each sentence starter, then check.</p>' + ''.join(f'<details><summary><span class="tee" style="background:{TEE[l]}">{l}</span>{a}</summary><p class="ans">{b}</p></details>' for l, a, b in w['starters'])
    h += f'<div class="sub"><h3><span class="n">2</span>Practise with sentence starters</h3><p class="q">{w["wedo"]}</p>' + fold('Sentence starters and answers', starters, dot='#E0A21A', cls='wide') + '</div>'
    h += f'<div class="sub"><h3><span class="n">3</span>Your answer</h3><div class="card"><span class="tag">HSC QUESTION</span><p class="q" style="margin:8px 0">{w["youdo"]}</p><div class="bank"><b>Word bank:</b> {" · ".join(w["bank"])}</div><details><summary>Write your own answer first</summary><p class="ans">{w["youans"]}</p></details></div></div>'
    cells = ''.join(f'<div><h4><i>{k}</i>{lab}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in ev[k]) + '</ul></div>' for k, lab in [('L', 'Legislation'), ('C', 'Cases'), ('M', 'Media'), ('I', 'International instruments'), ('D', 'Data and documents')] if ev.get(k))
    evh = f'<div class="ev">{cells}</div><p style="margin:10px 0 0"><b>Non-legal responses:</b> {ev["nonlegal"]}</p><p class="src">Find every item in the <a href="{PAGES_URL}/evidence.html" data-view="{PAGES_URL}/evidence.html" data-vt="Evidence Finder">Evidence Finder</a>.</p>'
    h += f'<div class="sub"><h3><span class="n">4</span>Evidence for this booklet</h3><p class="note" style="margin-top:0"><b>Anchors to learn well:</b> {ev["anchors"]}</p>' + fold('The full evidence list', evh, dot='#1F6F8B', cls='wide') + '</div>'
    r = extras_fold(code, key, 'More writing resources')
    if r: h += f'<div class="sub"><h3><span class="n">+</span>Go further</h3>{r}</div>'
    h += '</section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Write about it', h, sky, ink, f'Model paragraph, practice and evidence for Human Rights {code}: {plain(B["title"])}.')
MANIFEST = []
def book_page(d, code, slug, sky, ink):
    c = load(d); B = c.BOOK; ids = IDS.get(code, {}); pgs = pages_of(c, slug); STAMPS[code] = B.get('stamp')
    btn = ''.join(f'<a class="btn{" alt" if i else ""}" href="{drive(ids[k])}" target="_blank" rel="noopener">{lab}</a>' for i, (k, lab) in enumerate([('slides', 'Slides (PDF)'), ('workbook', 'Workbook'), ('condensed', 'Condensed workbook'), ('pptx', 'Slides (PowerPoint)')]) if ids.get(k))
    h = hero(code, sky, 'HSC Legal Studies · Core Part II: Human Rights', B['title'], B['strap'], pill=f'<div class="pill"><i>{code}</i>{B["series"]}</div>', btn=btn)
    h += f'<p class="crumb"><a href="{site("hr-overview")}" target="_self">← Human Rights overview</a></p>'
    if B.get('care'): h += f'<div class="care"><b>Look after yourself.</b> {B["care"]}</div>'
    h += f'<div class="idea"><div class="lab">The idea to carry through</div><p style="margin:4px 0 0;font-size:18px">{B["idea"]}</p></div>'
    h += '<h2 class="sec">Start here: one page for each part</h2><div class="grid6">'
    for key, path, name, short, p in pgs:
        if key.isdigit():
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:{p["colour"]};--f:#fff"><span class="num">{p["n"]}</span><h3>{p["title"]}</h3><div>{p["strap"]}</div><ul>' + ''.join(f'<li>{s["title"]}</li>' for s in p['subs']) + '</ul><span class="go">Open part ' + str(p['n']) + ' →</span></a>'
        elif key == 'check':
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:#2F7A6B;--f:#fff"><span class="num">✓</span><h3>Check yourself</h3><div>Apply the law to a scenario, then answer six multiple-choice questions.</div><span class="go">Open →</span></a>'
        else:
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:#C8402F;--f:#fff"><span class="num">✎</span><h3>Write about it</h3><div>How much to write, a model answer, sentence starters, a past HSC question with a sample answer, and the evidence list.</div><span class="go">Open →</span></a>'
    h += '</div>'
    r = extras_fold(code, '0', 'Resources for the whole booklet')
    if r: h += '<h2 class="sec">Go further</h2>' + r
    i = [b[1] for b in BOOKS].index(code); prev = BOOKS[i - 1] if i else None; nxt = BOOKS[i + 1] if i < 5 else None
    h += '<p class="pager">' + (f'<a href="{site(prev[2])}" target="_self">← Booklet {prev[1]}</a>' if prev else '<span></span>') + (f'<a href="{site(nxt[2])}" target="_self">Booklet {nxt[1]} →</a>' if nxt else '<span></span>') + '</p>' + foot(c)
    write_page(slug, B['title'], h, sky, ink, B['strap'])
    for e in pgs:
        (part_page if e[0].isdigit() else check_page if e[0] == 'check' else writing_page)(c, code, slug, sky, ink, pgs, e)
        MANIFEST.append(dict(book=code, name=e[2], path='human-rights/' + e[1], slug=e[1].split('/')[-1], url=f'{PAGES_URL}/hr-explainers/{e[1]}/'))
    return c
PAST = [("2026", [(3, "Describe how the United Nations promotes human rights."), (5, "Explain how the division of powers outlined in the Australian Constitution protects human rights. Include examples in your answer."), (7, "Assess the effectiveness of courts in protecting human rights. In your answer, refer to ONE contemporary issue.")]),
        ("2025", [(3, "How has the recognition of peace rights changed over time?"), (5, "Explain how the media influences changes in human rights. Include examples in your answer."), (7, "How do legal measures protect human rights? Support your answer with an example.")]),
        ("2024", [(2, "Define the term self-determination."), (6, "In relation to human rights, discuss the extent to which the Australian Constitution reflects changing values and ethical standards."), (7, "Analyse the impact of state sovereignty on a contemporary human rights issue.")]),
        ("2023", [(2, "Identify TWO features of human rights."), (2, "Outline the right to universal education."), (4, "How does the High Court of Australia protect human rights?"), (7, "Evaluate the effectiveness of legal responses in protecting human rights. In your answer, refer to ONE contemporary issue.")]),
        ("2022", [(2, "Identify TWO human rights explicitly included in the Australian Constitution."), (3, "Outline the role played by non-government organisations in promoting human rights."), (4, "Explain how the recognition of ONE human right has developed over time."), (6, "'The United Nations plays a significant role in the protection of human rights.' Discuss this statement.")]),
        ("2021", [(2, "Define human rights."), (2, "How are environmental rights recognised?"), (4, "Using an example, describe the relationship between state sovereignty and human rights."), (7, "Discuss the effectiveness of Australian legal responses in enforcing human rights.")]),
        ("2020", [(3, "How has the International Covenant on Civil and Political Rights contributed to the development of human rights?"), (5, "Explain the role of intergovernmental organisations in enforcing human rights. Use an example to support your answer."), (7, "To what extent has compliance with international human rights law been achieved by nations?")]),
        ("2019", [(4, "Outline how the right to universal suffrage has developed over time."), (4, "How does the United Nations promote human rights?"), (7, "How effective are international responses in enforcing human rights? In your answer, refer to at least ONE contemporary issue.")]),
        ("2018", [(2, "List TWO features of human rights."), (2, "Why is self-determination a human right?"), (5, "Explain how the separation of powers can protect human rights in Australia. Use an appropriate example to support your answer."), (6, "How effective have non-government organisations and the media been in promoting human rights? Use appropriate examples to support your answer.")]),
        ("2017", [(3, "Outline how trade unionism can protect labour rights."), (4, "Describe how the common law in Australia promotes and enforces human rights. Use an appropriate example to support your answer."), (8, "Evaluate the effectiveness of both legal and non-legal responses to ONE contemporary human rights issue.")]),
        ("2016", [(2, "Outline how international human rights are incorporated into Australian domestic law."), (6, "Discuss whether Australia should have a Charter of Rights."), (7, "'The law aims to protect human rights. However, human rights are not always enforced in practice.' Assess this statement with reference to ONE contemporary issue.")]),
        ("2015", [(3, "Explain how the Australian Human Rights Commission OR another independent statutory authority promotes human rights."), (5, "Outline the role of law reform in the abolition of slavery."), (7, "Compare the contributions of common law and statute law in enforcing human rights.")])]
THEMES = ["the changing understanding of the relationship between state sovereignty and human rights", "issues of compliance and non-compliance in relation to human rights", "the development of human rights as a reflection of changing values and ethical standards", "the role of law reform in protecting human rights", "the effectiveness of legal and non-legal measures in protecting human rights"]
def overview(mods):
    pos = [(120, 330), (290, 200), (470, 120), (660, 120), (840, 200), (1000, 330)]
    t = '<svg class="otree" viewBox="0 0 1120 470" role="img" aria-label="The six Human Rights booklets as stops on one route"><circle cx="930" cy="430" r="90" fill="#F5B82E"/><path d="M0 410C250 360 700 372 1120 414V470H0z" fill="#E98A5B"/><path d="M0 446C300 418 700 424 1120 444V470H0z" fill="#C8402F"/>'
    t += '<path d="M120 330C180 270 230 230 290 200S410 135 470 120S600 105 660 120S790 170 840 200S960 280 1000 330" fill="none" stroke="#23395B" stroke-width="5" stroke-dasharray="0.1 13" stroke-linecap="round"/>'
    for (d, code, slug, col, ink), (x, y), m in zip(BOOKS, pos, mods):
        lines = textwrap.wrap(m.BOOK['title'], 17)
        t += f'<a href="{site(slug)}" target="_self"><circle cx="{x}" cy="{y}" r="46" fill="#FFF4E2" stroke="#23395B" stroke-width="2.5" stroke-dasharray="7 5"/><circle cx="{x}" cy="{y}" r="36" fill="{col}"/><text x="{x}" y="{y + 10}" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="27" fill="{ink}">{code}</text>'
        for i, ln in enumerate(lines): t += f'<text x="{x}" y="{y - 43 - len(lines) * 19 + i * 19}" text-anchor="middle" font-family="Nunito, sans-serif" font-weight="800" font-size="15.500" fill="#23395B">{html.escape(ln)}</text>'
        t += '</a>'
    t += '</svg>'
    cards = ''
    for (d, code, slug, col, ink), m in zip(BOOKS, mods):
        cards += f'<a class="bk" href="{site(slug)}" target="_self" style="--c:{col};--f:{ink}"><span class="num">{code}</span><h3>{m.BOOK["title"]}</h3><div>{m.BOOK["strap"]}</div><ul>' + ''.join(f'<li>{p["title"]}</li>' for p in m.PARTS) + '</ul><span class="go">Open the booklet →</span></a>'
    past = ''.join(f'<tr><td style="width:4.500em">{y}</td><td style="font-weight:400">' + '<br>'.join(f'{q} <span class="mks">{n} marks</span>' for n, q in qs) + '</td></tr>' for y, qs in PAST)
    tools = [('Evidence Finder', '/evidence.html', 'Every case, Act, article and report, tagged to the syllabus'), ('Human Rights multiple choice', '/hr-mcq/', '125 Section I practice questions'), ('Question Finder', '/index.html', 'Past HSC questions by topic and year'), ('All the online tools', '/tools/', 'Writing tools, games and quizzes')]
    h = f'''<header class="hero">{scene('', '#FBD9A5')}<div class="kick">HSC Legal Studies · Core Part II</div><h1 style="margin-top:8px">Human Rights</h1><p>Investigate what human rights are and how well legal systems protect them in practice. In the HSC: 15 marks of short answers and about five multiple-choice questions.</p></header>
<div class="idea"><div class="lab">How to use these pages</div><p style="margin:4px 0 0">Each booklet opens to a short page with one link for each part. A part page gives the key idea of every section; tap a row to open the law, an example, why it matters, the diagram, the case and the <b>practice questions with sample answers</b>. Finish each booklet with <b>Check yourself</b> (a scenario and six questions) and <b>Write about it</b> (how much to write, a model answer and a past HSC question). The pages hold everything in the class booklets and slides.</p></div>
<section class="box fig" style="--pc:#23395B"><h3>The six booklets</h3>{t}<p class="src">Tap a booklet to open it. Modern slavery (3A) is our main contemporary issue; 3B and 3C are shorter.</p></section>
<div class="grid6">{cards}</div>
<section class="box terms" style="--pc:#23395B;margin-top:22px"><h3>Themes and challenges</h3><p style="margin:6px 0 0">The longer questions are usually built from these five themes. Booklet 3A links modern slavery to every one.</p><ul>{''.join(f'<li>{x}</li>' for x in THEMES)}</ul></section>
<div style="--pc:#C8402F;margin-top:14px">{fold('Past HSC questions: Human Rights, 2015 to 2026', '<p style="margin:0">Section II Part A: you answer every question. Each one appears beside the content it tests in the booklet pages.</p><div class="scroll"><table>' + past + '</table></div>', dot='#C8402F', cls='wide')}</div>
<section class="box goals" style="--pc:#2F7A6B;--pt:#E3F1EE"><h3>Tools</h3><div class="more">{''.join(f'<a href="{PAGES_URL}{u}" data-view="{PAGES_URL}{u}" data-vt="{n}">{n}<br><span style="font-weight:400">{dsc}</span></a>' for n, u, dsc in tools)}</div></section>
<div style="--pc:#23395B">{extras_fold('0', '0', 'Resources for the whole topic')}</div><p class="foot">Sydney Secondary College Blackwattle Bay · HSC Legal Studies · {mods[0].LAWDATE}</p>'''
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(page('Human Rights overview', h, '#C8402F', '#fff', desc='HSC Legal Studies Core Part II: Human Rights. Six booklets as web pages, themes and challenges, and past HSC questions.'))
if __name__ == '__main__':
    mods = [book_page(*b) for b in BOOKS]; overview(mods)
    json.dump(MANIFEST, open(os.path.join(SRC, 'site_pages.json'), 'w', encoding='utf8'), indent=1)
    print('built', len(mods) + 1 + len(MANIFEST), 'pages; evidence links available for', len(SHORT), 'records')
