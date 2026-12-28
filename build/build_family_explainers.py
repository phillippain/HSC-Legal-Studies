# -*- coding: utf-8 -*-
"""Family explainer pages for the class site (GitHub Pages), built from the booklet content files.

    python3 build/build_family_explainers.py

Reads build/family_content/<fam1|fam2a|...>/content.py (the same files that build the booklets and decks)
and writes family-explainers/index.html (overview), family-explainers/<slug>/index.html (a short landing page per booklet),
family-explainers/<slug>/<n>-<part>/index.html (one page per part, notes folded), and .../check-yourself/ and .../write-about-it/.
build/family_content/site_pages.json lists the part pages (name, Site path, GitHub Pages address) for setting up the Google Site.
Drive file ids for the Slides / Workbook / Condensed buttons go in build/family_content/drive_ids.json.
Extra resources carried over from the old Family pages go in build/family_content/extras.json.
"""
import os, sys, re, html, json, glob, importlib.util
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, 'family_content'); OUT = os.path.join(ROOT, 'family-explainers')
SITE = 'https://sites.google.com/education.nsw.gov.au/hsc-legal-studies-at-sscbwb'
PAGES_URL = 'https://phillippain.github.io/HSC-Legal-Studies'
EV = PAGES_URL + '/evidence.html#ev-'
BOOKS = [('fam1', '1', '1-the-nature-of-family-law', '#0E7C97', '#fff'), ('fam2a', '2A', '2a-divorce-and-separation', '#D9503F', '#fff'),
         ('fam2b', '2B', '2b-domestic-violence', '#0A4F63', '#fff'), ('fam2c', '2C', '2c-courts-dispute-resolution-ngos-and-the-media', '#3C8A4E', '#fff'),
         ('fam3a', '3A', '3a-same-sex-relationships-and-parental-responsibility', '#F5B82E', '#17323B'), ('fam3b', '3B', '3b-surrogacy-birth-technologies-care-and-protection', '#3FA9BD', '#10303A')]
def site(slug):
    # Links between these pages point at the GitHub Pages address. The Google Site shows each page in a sandboxed frame
    # that blocks target="_top" (nothing happens) and blanks the frame if it navigates to another address. So inside a
    # frame the script in JS fetches the next page and writes it into the same frame; opened directly, links work normally.
    return f'{PAGES_URL}/family-explainers/' if slug == 'family-overview' else f'{PAGES_URL}/family-explainers/{slug}/'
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
TEE = dict(T='#0A4F63', E='#0E7C97', A='#2F7A44', C='#C8402F', L='#8A6200')
TEEN = dict(T='Topic', E='Explain', A='Analysis', C='Counter', L='Link')

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:Nunito,Arial,sans-serif;font-size:16px;line-height:1.55;color:#17323B;background:#F4FAFB;--pc:#0E7C97;--pt:#E2F3F7;--leaf:#4C9A5B}
h1,h2,h3,h4,.hd{font-family:"Baloo 2",Nunito,sans-serif;line-height:1.12;margin:0}
a{color:#0A6177}b{font-weight:800}
.wrap{max-width:920px;margin:0 auto;padding:0 16px 60px}
.hero{position:relative;overflow:hidden;background:var(--sky);color:var(--ink);border-radius:0 0 26px 26px;padding:26px 22px 150px;margin:0 -16px}
.hero svg{position:absolute;left:0;bottom:0;width:100%;height:150px}
.kick{font-weight:800;letter-spacing:.14em;text-transform:uppercase;font-size:13px;color:var(--kick)}
.pill{display:inline-flex;align-items:center;gap:9px;background:#fff;color:#0A4F63;border-radius:999px;padding:4px 16px 4px 5px;font-weight:800;margin:10px 0 6px}
.pill i{font-style:normal;width:36px;height:36px;border-radius:50%;background:#F5B82E;color:#17323B;display:grid;place-items:center;font:800 18px "Baloo 2",sans-serif}
.hero h1{font-size:clamp(30px,6vw,50px);font-weight:800;max-width:15em}
.hero p{margin:8px 0 0;max-width:34em;font-weight:600;font-size:17px;position:relative}
.btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;position:relative}
.btn{display:inline-block;background:#fff;color:#0A4F63;font-weight:800;text-decoration:none;border-radius:12px;padding:8px 14px;font-size:15px;border:2px solid #fff}
.btn.alt{background:transparent;color:var(--ink);border-color:var(--ink)}
.crumb{font-size:14px;font-weight:700;margin:12px 0 0}.crumb a{text-decoration:none}
.care{background:#FFF3D1;border-radius:14px;padding:12px 16px;margin:16px 0 0;font-size:15px}
.idea{background:#fff;border:2px solid #0E7C97;border-radius:16px;padding:14px 18px;margin:18px 0}
.idea .lab,.lab{font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:12.5px;color:#3D6C7A}
.tabs{top:0;z-index:5;background:#F4FAFB;padding:10px 0;display:flex;flex-wrap:wrap;gap:8px;margin:6px 0 4px}
.tabs a{flex:none;display:flex;align-items:center;gap:7px;text-decoration:none;font-weight:800;font-size:14.5px;color:#17323B;background:#fff;border:2px solid var(--c);border-radius:999px;padding:5px 14px 5px 5px;min-height:44px}
.tabs a i{font-style:normal;width:30px;height:30px;border-radius:50%;background:var(--c);color:#fff;display:grid;place-items:center;font:800 15px "Baloo 2",sans-serif}
.tabs a.on{background:var(--c);color:#fff}.tabs a.on i{background:#fff;color:var(--c)}
.part{border-left:4px solid var(--leaf);padding-left:20px;margin:26px 0 0 14px;scroll-margin-top:70px}
.pb{position:relative;background:var(--pc);color:#fff;border-radius:20px;padding:16px 20px}
.pb .node{position:absolute;left:-48px;top:50%;margin-top:-25px;width:50px;height:50px;border-radius:50%;background:#F5B82E;border:4px solid #F4FAFB;color:#17323B;display:grid;place-items:center;font:800 26px "Baloo 2",sans-serif}
.pb .k{font-weight:800;letter-spacing:.12em;text-transform:uppercase;font-size:12.5px;color:#FFE08A}
.pb h2{font-size:clamp(24px,4.6vw,32px);font-weight:800}.pb p{margin:4px 0 0;font-weight:600}
.box{border-radius:16px;padding:14px 18px;margin:14px 0}
.goals{background:var(--pt)}.goals ul{margin:6px 0 0;padding-left:20px}.goals h3,.terms h3,.fig h3{font-size:20px;color:var(--pc);font-weight:800}
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 22px}
.terms{background:#fff;border:2px solid var(--pc)}.terms dl{margin:8px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 22px}
.terms dt{font:800 17px "Baloo 2",sans-serif;color:var(--pc)}.terms dd{margin:0;font-size:15px}
.sub{position:relative;margin:26px 0 0;scroll-margin-top:70px}
.sub>h3{position:relative;font-size:clamp(21px,4vw,26px);font-weight:800;color:var(--pc);margin-bottom:10px}
.sub>h3 .n{position:absolute;left:-41px;top:50%;margin-top:-17px;width:34px;height:34px;border-radius:50%;background:var(--leaf);border:3px solid #F4FAFB;color:#fff;display:grid;place-items:center;font:800 12.5px "Baloo 2",sans-serif}
.notes{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.nc{background:#fff;border:2px solid var(--nc);border-radius:14px;padding:11px 15px}
.nc:nth-child(1){--nc:#0E7C97}.nc:nth-child(2){--nc:#4C9A5B}.nc:nth-child(3){--nc:#E0A21A}.nc:nth-child(4){--nc:#E0604F}
.nc .h{display:flex;align-items:center;gap:8px;font-weight:800;margin-bottom:3px}.nc .h i{font-style:normal;width:22px;height:22px;border-radius:50%;background:var(--nc);color:#fff;display:grid;place-items:center;font-size:13px}
.nc:nth-child(3) .h i{color:#17323B}
.fig{background:#fff;border:2px dashed var(--pc);overflow-x:auto}
.src{font-size:13.5px;color:#3D6C7A;margin-top:8px}
.tree{display:flex;flex-direction:column;align-items:center;margin-top:10px;min-width:560px}
.troot{background:var(--pc);color:#fff;font-weight:800;border-radius:999px;padding:5px 20px}
.tstem{width:4px;height:14px;background:var(--leaf)}.tbar{height:4px;background:var(--leaf);border-radius:2px}
.tbr{display:grid;gap:8px;width:100%}.tb{display:flex;flex-direction:column;align-items:center;text-align:center;font-size:14.5px;line-height:1.35}
.tb>i{width:4px;height:12px;background:var(--leaf)}.tb div{background:var(--pt);border-radius:13px;padding:8px 9px;width:100%;flex:1}
.tb:nth-child(4n+2) div{background:#FFF3D1}.tb:nth-child(4n+3) div{background:#E6F3E9}.tb:nth-child(4n+4) div{background:#FDE7E3}.tb b{display:block}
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
.card{position:relative;background:#EDF2F3;border-radius:18px;padding:16px 18px;margin:14px 0}
.card.anchor{background:var(--pt)}
.card.anchor:before{content:"";position:absolute;left:-36px;top:18px;width:20px;height:20px;border-radius:50% 50% 50% 0;transform:rotate(45deg);background:#F5B82E;border:3px solid #F4FAFB}
.tag{display:inline-block;background:#5A6F78;color:#fff;font-weight:800;font-size:12.5px;letter-spacing:.08em;border-radius:999px;padding:2px 12px}
.card.anchor .tag{background:var(--pc)}
.card h4{font-size:21px;color:var(--pc);font-weight:800;margin:6px 0 0}.card .sb{font-weight:700;color:#3D6C7A}
.cg{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:14px;margin-top:10px}
.cg ul{margin:4px 0 0;padding-left:19px}.cg li{margin:3px 0}
.law{font-size:14.5px;margin-top:8px}
.stat{display:flex;align-items:baseline;gap:10px;border-top:2px dotted #7FB3C0;margin-top:10px;padding-top:8px}.stat b{font:800 30px "Baloo 2",sans-serif;color:var(--pc);white-space:nowrap}.stat span{font-size:14.5px;color:#3D6C7A}
.how{background:#fff;border-radius:14px;padding:12px 15px}
details{margin-top:10px;border-top:2px dotted #7FB3C0;padding-top:8px}
summary{cursor:pointer;font-weight:800;min-height:44px;display:flex;align-items:center;gap:8px;list-style:none}
summary::-webkit-details-marker{display:none}
summary:after{content:"Show answer";margin-left:auto;flex:none;background:var(--pc);color:#fff;border-radius:999px;padding:3px 13px;font-size:13.5px}
details[open] summary:after{content:"Hide"}
.ans{color:#0B5A3C;font-style:italic;margin:4px 0 0}
table{width:100%;border-collapse:collapse;font-size:15px;margin-top:8px}td,th{border-bottom:1px solid #C5DDE3;padding:7px 8px;vertical-align:top;text-align:left}th{color:var(--pc);font-size:13px;text-transform:uppercase;letter-spacing:.05em}
td:first-child{font-weight:700;width:38%}
.scroll{overflow-x:auto}
.mrow{display:flex;gap:10px;margin:8px 0}.tee{flex:none;width:28px;height:28px;border-radius:50%;color:#fff;display:grid;place-items:center;font:800 15px "Baloo 2",sans-serif}
.mrow .l{font-size:12px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;color:#3D6C7A;display:block}
.q{font:800 19px "Baloo 2",sans-serif;color:#17323B}
.bank{background:#FFF3D1;border-radius:12px;padding:8px 13px;margin:8px 0;font-size:15px}
.ev{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 22px}.ev h4{font-size:15px;display:flex;align-items:center;gap:7px;border-bottom:1px solid #C5DDE3;padding-bottom:3px}
.ev h4 i{font-style:normal;width:24px;height:24px;border-radius:50%;background:var(--pc);color:#fff;display:grid;place-items:center;font-size:13px}.ev ul{margin:5px 0 0;padding-left:18px;font-size:15px}
.mcq{background:#fff;border-radius:14px;padding:12px 15px;margin:10px 0}.mcq p{margin:0 0 6px;font-weight:800}
.mcq button{display:flex;gap:9px;align-items:flex-start;width:100%;text-align:left;font:inherit;color:inherit;background:#F4FAFB;border:2px solid #C5DDE3;border-radius:12px;padding:8px 11px;margin:5px 0;cursor:pointer;min-height:44px}
.mcq button i{font-style:normal;flex:none;width:24px;height:24px;border-radius:50%;border:2px solid #0E7C97;display:grid;place-items:center;font-weight:800;font-size:13px}
.mcq button.ok{background:#E6F3E9;border-color:#2F7A44}.mcq button.no{background:#FDE7E3;border-color:#C8402F}
.mcq .fb{font-weight:800;margin-top:4px;min-height:1.4em}
.more a{display:block;background:#fff;border-radius:12px;padding:9px 13px;margin:6px 0;text-decoration:none;font-weight:700}
.vid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}.vid iframe{width:100%;aspect-ratio:16/9;border:0;border-radius:12px}
.foot{margin-top:34px;font-size:14px;color:#3D6C7A}
.grid6{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:14px}
.bk{display:block;text-decoration:none;color:#17323B;background:#fff;border-radius:18px;padding:16px 18px;border-top:8px solid var(--c)}
.bk .num{display:inline-grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--c);color:var(--f);font:800 20px "Baloo 2",sans-serif}
.bk h3{font-size:21px;margin:8px 0 4px;font-weight:800}.bk ul{margin:6px 0 0;padding-left:18px;font-size:15px}.bk .go{display:inline-block;margin-top:10px;font-weight:800;color:#0A6177}
.otree{width:100%;height:auto;display:block}
.hero.sm{padding:20px 22px 122px}.hero.sm svg{height:150px}.hero.sm p{max-width:30em}.hero.sm svg>path:last-child{display:none}.hero.sm h1{font-size:clamp(27px,5.4vw,42px);margin-top:6px}
.sec{font-size:24px;font-weight:800;color:#0A4F63;margin:24px 0 0}
.pager{display:flex;justify-content:space-between;gap:12px;margin:30px 0 0;font-weight:800}.pager a{text-decoration:none;background:#fff;border:2px solid #0E7C97;border-radius:999px;padding:8px 16px;min-height:44px;display:flex;align-items:center}
.tools{display:flex;align-items:center;gap:12px;margin:8px 0 0;font-size:14.5px;color:#3D6C7A}
.tools button{font:800 14.5px Nunito,Arial,sans-serif;color:#0A4F63;background:#fff;border:2px solid #0A4F63;border-radius:999px;padding:6px 16px;min-height:40px;cursor:pointer}
details.fold{border:2px solid #C5DDE3;background:#fff;border-radius:14px;padding:0;margin:8px 0 0}
details.fold>summary{padding:6px 12px 6px 14px;min-height:48px}
details.fold>summary:after{content:"Open";background:#E2F3F7;color:#0A4F63}
details.fold[open]>summary:after{content:"Close"}
details.fold[open]{border-color:var(--pc)}
details.fold .fin{padding:0 14px 14px}
details.fold .fin>.box,details.fold .fin>.card{margin:0}
details.fold.wide .fin{padding:0 8px 8px}
details.fold .fin>.fig{border:0;padding:6px 8px}details.fold .fin>.fig>h3{display:none}
.fd{flex:none;width:14px;height:14px;border-radius:50%}
.ft{display:block}.fk{display:block;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:#3D6C7A;font-weight:800;line-height:1.2}
.nc.one{--nc:#0E7C97}
.tdl{margin:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px 22px}.tdl dt{font:800 17px "Baloo 2",sans-serif;color:var(--pc)}.tdl dd{margin:0;font-size:15px}
details.fold.res .more a{background:#F4FAFB}
.tabs a.on{background:var(--c);color:#fff}
@media (max-width:350px){.tabs{flex-wrap:wrap !important}}
@media (max-width:640px){.tabs{position:sticky;gap:5px;flex-wrap:nowrap;justify-content:flex-start}.tabs .tn{display:none}.tabs a{padding:4px;min-height:42px;min-width:42px;justify-content:center}.tabs a i{width:30px;height:30px}.tdl{grid-template-columns:minmax(0,1fr)}.hero.sm{padding-bottom:84px}.hero.sm svg{height:84px}.pager a{font-size:14.5px;padding:8px 13px}}
@media (max-width:640px){.g2,.terms dl,.notes,.split,.cg,.ev,.grid6,.vid{grid-template-columns:minmax(0,1fr)}.part{margin-left:10px;padding-left:16px}.pb .node{left:-42px;width:44px;height:44px;margin-top:-22px;font-size:22px}.sub>h3 .n{left:-35px;width:30px;height:30px;margin-top:-15px;font-size:11px}.card.anchor:before{left:-30px}td:first-child{width:auto}}
#viewer{display:none;position:fixed;inset:0;z-index:50;background:#F4FAFB;flex-direction:column}#viewer.on{display:flex}
.vbar{display:flex;align-items:center;gap:12px;padding:8px 12px;background:#17323B;color:#fff}.vbar b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#vback{flex:none;font:800 15px Nunito,Arial,sans-serif;color:#17323B;background:#fff;border:0;border-radius:999px;padding:8px 16px;min-height:44px;cursor:pointer}
#vframe{flex:1;width:100%;border:0;background:#fff}html.vopen{overflow:hidden}
"""
JS = """
document.querySelectorAll('.mcq').forEach(function(m){var done=false;m.querySelectorAll('button').forEach(function(b){b.addEventListener('click',function(){if(done)return;var ok=b.dataset.ok==='1';b.classList.add(ok?'ok':'no');var fb=m.querySelector('.fb');if(ok){done=true;fb.textContent='Correct.';}else{fb.textContent='Not quite. Try again.';}});});});
var oa=document.getElementById('openall');if(oa){oa.addEventListener('click',function(){var on=oa.getAttribute('aria-pressed')!=='true';document.querySelectorAll('details.fold').forEach(function(d){d.open=on;});oa.setAttribute('aria-pressed',on?'true':'false');oa.textContent=on?'Close all':'Open all';});}
(function(){if(window.top===window)return;var P='__PAGES__/family-explainers/';document.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;var a=e.target.closest?e.target.closest('a'):null;if(!a)return;var h=a.getAttribute('href')||'';if(h.indexOf(P)!==0||a.getAttribute('target')==='_blank')return;e.preventDefault();fetch(h,{cache:'no-cache'}).then(function(r){if(!r.ok)throw 0;return r.text();}).then(function(t){document.open();document.write(t);document.close();window.scrollTo(0,0);}).catch(function(){window.open(h,'_blank');});});})();
(function(){document.addEventListener('click',function(e){if(e.ctrlKey||e.metaKey||e.shiftKey)return;var a=e.target.closest?e.target.closest('a[data-view]'):null;if(!a)return;e.preventDefault();var v=document.getElementById('viewer');if(!v){v=document.createElement('div');v.id='viewer';v.setAttribute('role','dialog');v.setAttribute('aria-modal','true');v.innerHTML='<div class="vbar"><button type="button" id="vback">\u2190 Back to the page</button><b id="vtitle"></b></div><iframe id="vframe" title="Viewer" allow="fullscreen"></iframe>';document.body.appendChild(v);v.querySelector('#vback').addEventListener('click',function(){v.classList.remove('on');v.querySelector('#vframe').src='about:blank';document.documentElement.classList.remove('vopen');if(v._from)v._from.focus();});}v._from=a;v.querySelector('#vtitle').textContent=a.getAttribute('data-vt')||a.textContent;v.querySelector('#vframe').src=a.getAttribute('data-view');v.classList.add('on');document.documentElement.classList.add('vopen');v.querySelector('#vback').focus();});document.addEventListener('keydown',function(e){var v=document.getElementById('viewer');if(e.key==='Escape'&&v&&v.classList.contains('on'))v.querySelector('#vback').click();});})();
""".replace('__PAGES__', PAGES_URL)
def scene(code, sky):
    sun = '#fff' if sky.upper() == '#F5B82E' else '#F5B82E'
    return f'''<svg viewBox="0 0 760 150" preserveAspectRatio="xMidYMax slice" aria-hidden="true"><circle cx="690" cy="26" r="24" fill="{sun}"/><path d="M0 70C120 30 280 34 420 68S670 100 760 56V150H0z" fill="#3FA9BD" opacity=".9"/><path d="M0 106C150 70 320 80 470 106S690 122 760 100V150H0z" fill="#4C9A5B"/><path d="M0 134C200 112 420 120 760 130V150H0z" fill="#2F7A44"/><g fill="none" stroke="#DFF3E4" stroke-width="5" stroke-linecap="round"><path d="M560 140V58"/><path d="M560 112C560 88 506 92 506 66"/><path d="M560 112C560 88 614 92 614 66"/></g><circle cx="506" cy="60" r="11" fill="#fff"/><circle cx="560" cy="50" r="11" fill="#fff"/><circle cx="614" cy="60" r="11" fill="#fff"/><g fill="#fff"><circle cx="150" cy="96" r="8"/><rect x="143.500" y="105" width="13" height="24" rx="6.500"/><circle cx="172" cy="107" r="6"/><rect x="167" y="114" width="10" height="16" rx="5"/><circle cx="194" cy="96" r="8"/><rect x="187.500" y="105" width="13" height="24" rx="6.500"/></g><path d="M70 30l15 19-15 19-15-19z" fill="#F26B5B"/></svg>'''
def page(title, body, sky='#0E7C97', ink='#fff', desc=''):
    kick = '#FFE08A' if ink == '#fff' else '#0A4F63'
    t = f'''<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{html.escape(title)} | HSC Legal Studies: Family</title><meta name="description" content="{html.escape(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700;800&family=Nunito:ital,wght@0,400;0,600;0,700;0,800;1,400&display=swap">
<style>{CSS}</style></head><body style="--sky:{sky};--ink:{ink};--kick:{kick}"><div class="wrap">{body}</div><script>{JS}</script></body></html>'''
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
def fold(label, inner, kind='', dot='', cls=''):
    d = f'<i class="fd" style="background:{dot}"></i>' if dot else ''
    k = f'<span class="fk">{kind}</span>' if kind else ''
    return f'<details class="fold {cls}"><summary>{d}<span class="ft">{k}{label}</span></summary><div class="fin">{inner}</div></details>'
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
    # pages on the class GitHub site open in the in-page viewer; Drive and outside sites refuse to load inside it, so they open a new tab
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
    h = f'<p class="crumb"><a href="{site("family-overview")}" target="_self">← Family overview</a> &nbsp;·&nbsp; <a href="{site(slug)}" target="_self">← {code} {B["title"]}</a></p>'
    h += '<nav class="tabs" aria-label="Pages in this booklet">'
    for key, path, name, short, p in pgs:
        lab = key if key.isdigit() else ('✓' if key == 'check' else '✎')
        col = p['colour'] if key.isdigit() else ('#2F7A44' if key == 'check' else '#C8402F')
        on = ' class="on" aria-current="page"' if key == cur else ''
        h += f'<a href="{site(path)}" target="_self" title="{short}" style="--c:{col}"{on}><i>{lab}</i><span class="tn">{short}</span></a>'
    return h + '</nav>'
def pager(code, slug, pgs, cur):
    keys = [p[0] for p in pgs]; i = keys.index(cur)
    prev = (site(pgs[i - 1][1]), pgs[i - 1][3]) if i else (site(slug), f'Booklet {code}')
    bi = [b[1] for b in BOOKS].index(code)
    nxt = (site(pgs[i + 1][1]), pgs[i + 1][3]) if i < len(pgs) - 1 else ((site(BOOKS[bi + 1][2]), f'Booklet {BOOKS[bi + 1][1]}') if bi < 5 else (site('family-overview'), 'Family overview'))
    return f'<p class="pager"><a href="{prev[0]}" target="_self">← {prev[1]}</a><a href="{nxt[0]}" target="_self">{nxt[1]} →</a></p>'
OPENALL = '<p class="tools"><button type="button" id="openall" aria-pressed="false">Open all</button><span>Tap a row to open it.</span></p>'
def write_page(path, title, body, sky, ink, desc):
    d = os.path.join(OUT, path); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(page(title, body, sky, ink, desc))
def foot(c): return f'<p class="foot">Sydney Secondary College Blackwattle Bay · HSC Legal Studies · {c.LAWDATE} · {c.VERSION}</p>'
def part_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK
    h = hero(code, sky, f'Family {code} · {B["title"]} · Part {p["n"]} of {len(c.PARTS)}', p['title'], p['strap'], small=True) + nav(code, slug, B, pgs, key)
    if B.get('care'): h += f'<div class="care"><b>Look after yourself.</b> {B["care"]}</div>'
    h += OPENALL + f'<section class="part" style="--pc:{p["colour"]};--pt:{p["tint"]}">'
    goals = f'<div class="g2"><div><div class="lab">You are learning to</div><ul>{"".join(f"<li>{x}</li>" for x in p["li"])}</ul></div><div><div class="lab">By the end you can</div><ul>{"".join(f"<li>{x}</li>" for x in p["ican"])}</ul></div></div><p class="src">Syllabus: {p["syl"]}</p>'
    h += fold('What you will learn', goals) + fold(f'Key terms ({len(p["terms"])})', '<dl class="tdl">' + ''.join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in p['terms']) + '</dl>')
    cols = ['#0E7C97', '#4C9A5B', '#E0A21A', '#E0604F']
    for s in p['subs']:
        h += f'<div class="sub" id="s{s["id"].replace(".", "-")}"><h3><span class="n">{s["id"]}</span>{s["title"]}</h3><div class="nc one"><div class="h"><i>1</i>What it is</div>{s["notes"]["what"]}</div>'
        for i, (k, lab) in enumerate(STEPS[1:]): h += fold(lab, s['notes'][k], dot=cols[i + 1])
        if s.get('visual'): h += fold(s['visual']['title'], visual(s['visual']), kind='Diagram', dot=p['colour'], cls='wide')
        if s.get('card'):
            cd = s['card']; h += fold(cd['title'], card(cd), kind=cd['kind'].title().replace('Anchor F', 'Anchor F'), dot='#F5B82E', cls='wide anchorf' if cd['kind'].startswith('ANCHOR') else 'wide')
        h += '</div>'
    r = extras_fold(code, key, 'More resources for this part')
    if r: h += f'<div class="sub"><h3><span class="n">+</span>Go further</h3>{r}</div>'
    h += '</section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Part {p["n"]}: {plain(p["title"])}', h, sky, ink, plain(p['strap']))
def check_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK; sc = p['scenario']
    h = hero(code, sky, f'Family {code} · {B["title"]}', 'Check yourself', 'A scenario to apply the law to, then six multiple-choice questions.', small=True) + nav(code, slug, B, pgs, key)
    h += OPENALL + '<section class="part" style="--pc:#2F7A44;--pt:#E6F3E9">'
    worked = f'<p style="margin-top:0">{sc["worked"]}</p><div class="scroll"><table>' + ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in sc['rows']) + '</table></div>'
    h += f'<div class="sub"><h3><span class="n">1</span>Apply it to a scenario</h3>' + fold(sc['worked_title'].replace('Worked example: ', ''), worked, kind='Worked example', dot='#2F7A44', cls='wide')
    h += f'<div class="card"><span class="tag">YOUR TURN</span><h4>{sc["yours_title"].replace("Your turn: ", "")}</h4><p>{sc["yours"]}</p><p><b>Answer each question yourself first, then check.</b></p>' + ''.join(f'<details><summary>{a}</summary><p class="ans">{b}</p></details>' for a, b in sc['yrows']) + '</div></div>'
    h += '<div class="sub"><h3><span class="n">2</span>Six questions</h3>'
    for i, (q, opts, a) in enumerate(p['mcq']):
        h += f'<div class="mcq"><p>{i + 1}. {q}</p>' + ''.join(f'<button type="button" data-ok="{1 if j == a else 0}"><i>{"ABCD"[j]}</i><span>{o}</span></button>' for j, o in enumerate(opts)) + '<div class="fb" aria-live="polite"></div></div>'
    h += '</div></section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Check yourself', h, sky, ink, f'Scenario and multiple-choice questions for Family {code}: {plain(B["title"])}.')
def writing_page(c, code, slug, sky, ink, pgs, entry):
    key, path, name, short, p = entry; B = c.BOOK; w, ev = p['writing'], p['evidence']
    h = hero(code, sky, f'Family {code} · {B["title"]}', 'Write about it', 'A model paragraph, sentence starters, a past HSC question and the evidence to use.', small=True) + nav(code, slug, B, pgs, key)
    h += OPENALL + '<section class="part" style="--pc:#C8402F;--pt:#FDE7E3">'
    h += f'<div class="sub"><h3><span class="n">1</span>A model paragraph</h3><div class="card anchor"><span class="tag">MODEL</span><p class="q" style="margin:8px 0">{w["question"]}</p>' + ''.join(f'<div class="mrow">{tee(l)}<div><span class="l">{nm}</span>{t}</div></div>' for l, nm, t in w['model']) + '</div></div>'
    starters = '<p style="margin-top:0">Finish each sentence starter, then check.</p>' + ''.join(f'<details><summary><span class="tee" style="background:{TEE[l]}">{l}</span>{a}</summary><p class="ans">{b}</p></details>' for l, a, b in w['starters'])
    h += f'<div class="sub"><h3><span class="n">2</span>Practise with sentence starters</h3><p class="q">{w["wedo"]}</p>' + fold('Sentence starters and answers', starters, dot='#E0A21A', cls='wide') + '</div>'
    h += f'<div class="sub"><h3><span class="n">3</span>Your paragraph</h3><div class="card"><span class="tag">HSC QUESTION</span><p class="q" style="margin:8px 0">{w["youdo"]}</p><div class="bank"><b>Word bank:</b> {" · ".join(w["bank"])}</div><details><summary>Write your own paragraph first</summary><p class="ans">{w["youans"]}</p></details></div></div>'
    cells = ''.join(f'<div><h4><i>{k}</i>{lab}</h4><ul>' + ''.join(f'<li>{x}</li>' for x in ev[k]) + '</ul></div>' for k, lab in [('L', 'Legislation'), ('C', 'Cases'), ('M', 'Media'), ('I', 'International instruments'), ('D', 'Data and documents')] if ev.get(k))
    evh = f'<div class="ev">{cells}</div><p style="margin:10px 0 0"><b>Non-legal responses:</b> {ev["nonlegal"]}</p><p class="src">Find every item in the <a href="{PAGES_URL}/evidence.html" data-view="{PAGES_URL}/evidence.html" data-vt="Evidence Finder">Evidence Finder</a>.</p>'
    h += f'<div class="sub"><h3><span class="n">4</span>Evidence for this booklet</h3><p class="note" style="margin-top:0"><b>Anchors to learn well:</b> {ev["anchors"]}</p>' + fold('The full evidence list', evh, dot='#0E7C97', cls='wide') + '</div>'
    r = extras_fold(code, key, 'More writing resources')
    if r: h += f'<div class="sub"><h3><span class="n">+</span>Go further</h3>{r}</div>'
    h += '</section>' + pager(code, slug, pgs, key) + foot(c)
    write_page(path, f'{code} Write about it', h, sky, ink, f'Model paragraph, practice and evidence for Family {code}: {plain(B["title"])}.')
MANIFEST = []
def book_page(d, code, slug, sky, ink):
    c = load(d); B = c.BOOK; ids = IDS.get(code, {}); pgs = pages_of(c, slug)
    btn = ''.join(f'<a class="btn{" alt" if i else ""}" href="{drive(ids[k])}" target="_blank" rel="noopener">{lab}</a>' for i, (k, lab) in enumerate([('slides', 'Slides (PDF)'), ('workbook', 'Workbook'), ('condensed', 'Condensed workbook'), ('pptx', 'Slides (PowerPoint)')]) if ids.get(k))
    h = hero(code, sky, 'HSC Legal Studies · Option 3: Family', B['title'], B['strap'], pill=f'<div class="pill"><i>{code}</i>{B["series"]}</div>', btn=btn)
    h += f'<p class="crumb"><a href="{site("family-overview")}" target="_self">← Family overview</a></p>'
    if B.get('care'): h += f'<div class="care"><b>Look after yourself.</b> {B["care"]}</div>'
    h += f'<div class="idea"><div class="lab">The idea to carry through</div><p style="margin:4px 0 0;font-size:18px">{B["idea"]}</p></div>'
    h += '<h2 class="sec">Start here: one page for each part</h2><div class="grid6">'
    for key, path, name, short, p in pgs:
        if key.isdigit():
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:{p["colour"]};--f:#fff"><span class="num">{p["n"]}</span><h3>{p["title"]}</h3><div>{p["strap"]}</div><ul>' + ''.join(f'<li>{s["title"]}</li>' for s in p['subs']) + '</ul><span class="go">Open part ' + str(p['n']) + ' →</span></a>'
        elif key == 'check':
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:#2F7A44;--f:#fff"><span class="num">✓</span><h3>Check yourself</h3><div>Apply the law to a scenario, then answer six multiple-choice questions.</div><span class="go">Open →</span></a>'
        else:
            h += f'<a class="bk" href="{site(path)}" target="_self" style="--c:#C8402F;--f:#fff"><span class="num">✎</span><h3>Write about it</h3><div>A model paragraph, sentence starters, a past HSC question with a sample answer, and the evidence list.</div><span class="go">Open →</span></a>'
    h += '</div>'
    r = extras_fold(code, '0', 'Resources for the whole booklet')
    if r: h += '<h2 class="sec">Go further</h2>' + r
    i = [b[1] for b in BOOKS].index(code); prev = BOOKS[i - 1] if i else None; nxt = BOOKS[i + 1] if i < 5 else None
    h += '<p class="pager">' + (f'<a href="{site(prev[2])}" target="_self">← Booklet {prev[1]}</a>' if prev else '<span></span>') + (f'<a href="{site(nxt[2])}" target="_self">Booklet {nxt[1]} →</a>' if nxt else '<span></span>') + '</p>' + foot(c)
    write_page(slug, B['title'], h, sky, ink, B['strap'])
    for e in pgs:
        (part_page if e[0].isdigit() else check_page if e[0] == 'check' else writing_page)(c, code, slug, sky, ink, pgs, e)
        MANIFEST.append(dict(book=code, name=e[2], path='family/' + e[1], slug=e[1].split('/')[-1], url=f'{PAGES_URL}/family-explainers/{e[1]}/'))
    return c
PAST = [("2026", "Analyse the challenges facing the law in achieving justice for family members.", "Evaluate the role of law reform in achieving just outcomes for family members."),
        ("2025", "'Non-compliance challenges the effectiveness of the law.' To what extent is this statement accurate in relation to families?", "Assess the interrelationship between changing community values and the achievement of just outcomes for families. In your answer, you must refer to at least ONE contemporary issue."),
        ("2024", "Analyse the role of state and federal governments in responding to the rights of family members.", "To what extent are legal responses effective in addressing the issues of surrogacy and birth technologies?"),
        ("2023", "To what extent does family law respond to the changing nature of parental responsibilities?", "Assess the effectiveness of the law in protecting victims of domestic violence."),
        ("2022", "'Legal responses are more effective than non-legal responses in achieving justice.' To what extent is this statement true in relation to families?", "Evaluate the effectiveness of the law in encouraging cooperation to resolve issues concerning families. Support your response with reference to at least ONE issue."),
        ("2021", "To what extent do courts and dispute resolution methods achieve justice for family members?", "'Legal measures often fail to respond to change.' Assess this statement with reference to the need to protect family members."),
        ("2020", "Evaluate the effectiveness of the legal system in addressing issues relating to care and protection of children.", "'Compliance with the law can be difficult to achieve.' To what extent is this statement true in relation to family law?"),
        ("2019", "Evaluate the effectiveness of legal responses in achieving justice for parties involved in relationship breakdowns.", "Assess the role of law reform in achieving just outcomes for family members. In your response, refer to at least ONE contemporary issue."),
        ("2018", "Evaluate how effective changes to family law have been in reflecting changing community values.", "To what extent are legal processes effective in dealing with issues in family relationships?"),
        ("2017", "'The legal system is constantly changing as it seeks to achieve justice.' Evaluate this statement with respect to at least one contemporary issue concerning family law.", "Assess the effectiveness of both legal and non-legal measures in achieving just outcomes for family members."),
        ("2016", "To what extent does the law encourage cooperation to resolve conflict in families?", "Evaluate the effectiveness of the law in dealing with issues related to birth technologies and surrogacy."),
        ("2015", "To what extent is law reform regarding alternative family relationships a reflection of changing values?", "Assess the effectiveness of legal and non-legal responses in dealing with domestic violence.")]
THEMES = ["the role of the law in encouraging cooperation and resolving conflict in regard to family", "issues of compliance and non-compliance", "changes to family law as a response to changing values in the community", "the role of law reform in achieving just outcomes for family members and society", "the effectiveness of legal and non-legal responses in achieving just outcomes for family members"]
def overview(mods):
    pos = [(150, 300), (300, 170), (470, 96), (650, 96), (820, 170), (970, 300)]
    t = '<svg class="otree" viewBox="0 0 1120 520" role="img" aria-label="The six Family booklets as branches of one tree"><path d="M0 470C250 410 700 420 1120 470V520H0z" fill="#4C9A5B"/><g fill="none" stroke="#2F7A44" stroke-width="9" stroke-linecap="round"><path d="M560 480V300"/>'
    for x, y in pos: t += f'<path d="M560 {390 if y > 250 else 330 if y > 150 else 300}C560 {y + 60} {x} {y + 90} {x} {y + 34}"/>'
    t += '</g>'
    for (d, code, slug, col, ink), (x, y), m in zip(BOOKS, pos, mods):
        words = m.BOOK['title'].split(); mid = (len(words) + 1) // 2 if len(m.BOOK['title']) > 22 else len(words)
        lines = [' '.join(words[:mid]), ' '.join(words[mid:])]
        t += f'<a href="{site(slug)}" target="_self"><circle cx="{x}" cy="{y}" r="42" fill="{col}"/><text x="{x}" y="{y + 10}" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="28" fill="{ink}">{code}</text>'
        for i, ln in enumerate(l for l in lines if l): t += f'<text x="{x}" y="{y - (74 if lines[1] else 56) + i * 19}" text-anchor="middle" font-family="Nunito, sans-serif" font-weight="800" font-size="15.500" fill="#17323B">{html.escape(ln)}</text>'
        t += '</a>'
    t += '<rect x="470" y="478" width="180" height="36" rx="18" fill="#17323B"/><text x="560" y="502" text-anchor="middle" font-family="Baloo 2, sans-serif" font-weight="800" font-size="18" fill="#fff">Family</text></svg>'
    cards = ''
    for (d, code, slug, col, ink), m in zip(BOOKS, mods):
        parts = m.PARTS
        cards += f'<a class="bk" href="{site(slug)}" target="_self" style="--c:{col};--f:{ink}"><span class="num">{code}</span><h3>{m.BOOK["title"]}</h3><div>{m.BOOK["strap"]}</div><ul>' + ''.join(f'<li>{p["title"]}</li>' for p in parts) + '</ul><span class="go">Open the booklet →</span></a>'
    past = ''.join(f'<tr><td style="width:4.500em">{y}</td><td style="font-weight:400">(a) {a}<br>(b) {b}</td></tr>' for y, a, b in PAST)
    tools = [('Evidence Finder', '/evidence.html', 'Every case, Act, article and report, tagged to the syllabus'), ('Question Finder', '/index.html', 'Past HSC questions by topic and year'), ('All the online tools', '/tools/', 'Writing tools, games and quizzes')]
    h = f'''<header class="hero">{scene('', '#0E7C97')}<div class="kick">HSC Legal Studies · Option 3</div><h1 style="margin-top:8px">Family</h1><p>Through contemporary examples, investigate the legal nature of family relationships and how well the law achieves justice. One extended response in the HSC, worth 25 marks.</p></header>
<div class="idea"><div class="lab">How to use these pages</div><p style="margin:4px 0 0">Each booklet opens to a short page with one link for each part. A part page gives the key idea of every section; tap a row to open the law, an example, why it matters, the diagram and the case. Finish each booklet with <b>Check yourself</b> (a scenario and six questions) and <b>Write about it</b> (a model paragraph and a past HSC question). The pages hold everything in the class booklets and slides.</p></div>
<section class="box fig" style="--pc:#0E7C97"><h3>The six booklets</h3>{t}<p class="src">Tap a booklet to open it.</p></section>
<div class="grid6">{cards}</div>
<section class="box terms" style="--pc:#0E7C97;margin-top:22px"><h3>Themes and challenges</h3><p style="margin:6px 0 0">HSC questions are usually built from these five themes combined with the content. Use them in every response.</p><ul>{''.join(f'<li>{x}</li>' for x in THEMES)}</ul></section>
<div style="--pc:#C8402F;margin-top:14px">{fold('Past HSC questions: Family, 2015 to 2026', '<p style="margin:0">You answer one question, (a) or (b).</p><div class="scroll"><table>' + past + '</table></div>', dot='#C8402F', cls='wide')}</div>
<section class="box goals" style="--pc:#2F7A44;--pt:#E6F3E9"><h3>Tools</h3><div class="more">{''.join(f'<a href="{PAGES_URL}{u}" data-view="{PAGES_URL}{u}" data-vt="{n}">{n}<br><span style="font-weight:400">{dsc}</span></a>' for n, u, dsc in tools)}</div></section>
<div style="--pc:#0E7C97">{extras_fold('0', '0', 'Resources for the whole topic')}</div><p class="foot">Sydney Secondary College Blackwattle Bay · HSC Legal Studies · {mods[0].LAWDATE}</p>'''
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'index.html'), 'w', encoding='utf8').write(page('Family overview', h, desc='HSC Legal Studies Option 3: Family. Six explainer pages, themes and challenges, and past HSC questions.'))
if __name__ == '__main__':
    mods = [book_page(*b) for b in BOOKS]; overview(mods)
    json.dump(MANIFEST, open(os.path.join(SRC, 'site_pages.json'), 'w', encoding='utf8'), indent=1)
    print('built', len(mods) + 1 + len(MANIFEST), 'pages; evidence links available for', len(SHORT), 'records')
