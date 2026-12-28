# -*- coding: utf-8 -*-
"""Front page of the class site, and two small link pages it points to.

    python3 build/build_home.py

Writes front/index.html (shown on the Google Site Home page through a small iframe wrapper),
front/human-rights/index.html (Human Rights overview) and front/revision-and-reference/index.html.
The Google Site frames these pages in a sandbox that blocks links from replacing the whole window,
so every link opens in a new tab (<base target="_blank">).
What's New reads data/whats-new.json, the same file the old Home page used.
"""
import os, sys, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); OUT = os.path.join(ROOT, 'front')
S = 'https://sites.google.com/education.nsw.gov.au/hsc-legal-studies-at-sscbwb'
G = 'https://phillippain.github.io/HSC-Legal-Studies'
try:
    sys.path.insert(0, HERE); from analytics import inject
except Exception:
    inject = lambda t: t
CSS = """
*{box-sizing:border-box}
body{margin:0;padding:14px 14px 28px;font:17px/1.35 system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;color:#10222B;background:transparent}
.w{max-width:860px;margin:0 auto}
h1{font-size:26px;margin:0 0 4px}
h2{font-size:15px;letter-spacing:.08em;text-transform:uppercase;color:#3B5563;margin:22px 0 8px}
h2:first-child{margin-top:0}
.g{display:grid;gap:10px;grid-template-columns:repeat(2,minmax(0,1fr))}
.g.one{grid-template-columns:minmax(0,1fr)}
a.t{display:flex;align-items:center;gap:12px;min-height:72px;padding:12px 14px;border-radius:16px;background:#fff;border:2px solid #C9D6DD;border-left:10px solid var(--k);color:#10222B;text-decoration:none;font-weight:800;font-size:19px}
a.t .i{flex:none;width:44px;height:44px;border-radius:50%;background:var(--k);display:grid;place-items:center;font-size:22px}
a.t small{display:block;font-weight:600;font-size:14px;color:#3B5563}
a.t:hover,a.t:focus-visible{border-color:var(--k);outline:3px solid var(--k);outline-offset:2px}
a.b{display:flex;align-items:center;justify-content:center;gap:10px;min-height:64px;padding:10px 14px;border-radius:16px;background:#12384C;color:#fff;text-decoration:none;font-weight:800;font-size:19px}
a.b:hover,a.b:focus-visible{outline:3px solid #E06A3B;outline-offset:2px}
.wn{background:#FFF6EC;border-radius:16px;padding:12px 16px}
.wn ul{margin:0;padding-left:20px}.wn li{margin:6px 0}.wn b{color:#B4471A}.wn a{color:#0B4F6C;font-weight:700}
.wn small{font-weight:600;color:#3B5563;text-transform:none;letter-spacing:0}
details{margin-top:6px}summary{cursor:pointer;font-weight:800;min-height:44px;display:flex;align-items:center;color:#0B4F6C}
.note{font-size:14px;color:#3B5563;margin:14px 0 0}
@media (max-width:420px){.g{grid-template-columns:minmax(0,1fr)}.g.two{grid-template-columns:repeat(2,minmax(0,1fr))}a.b{font-size:17px}}
"""
def page(title, body, script=''):
    t = f'<!doctype html><html lang="en-AU"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><base target="_blank"><title>{html.escape(title)} | HSC Legal Studies</title><style>{CSS}</style></head><body><div class="w">{body}</div>{script}</body></html>'
    return inject(t)
def tile(icon, label, href, colour, sub=''):
    s = f'<small>{sub}</small>' if sub else ''
    return f'<a class="t" style="--k:{colour}" href="{href}"><span class="i" aria-hidden="true">{icon}</span><span>{label}{s}</span></a>'
def write(path, text):
    d = os.path.join(OUT, path) if path else OUT; os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf8').write(text)
WN = """<script>(function(){var U="%s/data/whats-new.json",M=["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"];
function fd(d){var p=d.split("-");return +p[2]+" "+M[+p[1]-1]}
function li(x){var l=document.createElement("li"),b=document.createElement("b");b.textContent=fd(x.date);l.appendChild(b);l.appendChild(document.createTextNode(" "));
if(x.link){var a=document.createElement("a");a.href=x.link;a.target="_blank";a.textContent=x.text;l.appendChild(a)}else l.appendChild(document.createTextNode(x.text));return l}
if(!window.fetch)return;fetch(U,{cache:"no-cache"}).then(function(r){return r.ok?r.json():Promise.reject()}).then(function(f){
var e=f.entries||[];if(!e.length)return;var a=document.getElementById("wnl"),o=document.getElementById("wno");a.textContent="";o.textContent="";
e.slice(0,3).forEach(function(x){a.appendChild(li(x))});e.slice(3,10).forEach(function(x){o.appendChild(li(x))});
document.getElementById("wnd").hidden=e.length<4;
var u=document.getElementById("wnu");if(u&&f.updated){var p=f.updated.split("-");u.textContent="updated "+(+p[2])+" "+M[+p[1]-1]}
}).catch(function(){})})();</script>""" % G
def home():
    b = '<h2>Find it</h2><div class="g two">'
    b += f'<a class="b" href="{G}/evidence.html"><span aria-hidden="true">🔍</span>Evidence Finder</a><a class="b" href="{G}/"><span aria-hidden="true">❓</span>Question Finder</a></div>'
    b += '<h2>Topics</h2><div class="g">'
    b += tile('⚖️', 'Crime', f'{S}/crime/crime-overview', '#0F766E') + tile('🌏', 'Human Rights', f'{S}/human-rights/human-rights-overview', '#1D4ED8')
    b += tile('🏠', 'Shelter', f'{S}/shelter/shelter-overview', '#B45309') + tile('👪', 'Family', f'{S}/family/family-overview', '#6D28D9') + '</div>'
    b += '<h2>More</h2><div class="g">'
    b += tile('🧰', 'Online tools', f'{S}/home/online-tools', '#0B4F6C') + tile('📝', 'Assessment tasks', f'{S}/assessment-tasks/assessment-task-1', '#BE123C')
    b += tile('📚', 'Revision and reference', f'{S}/revision/revision-and-reference', '#4D7C0F') + '</div>'
    b += f'<h2>What\'s new <small id="wnu"></small></h2><div class="wn"><ul id="wnl"><li>Open <a href="{S}/home/whats-new-archive">every change</a>.</li></ul><details id="wnd" hidden><summary>Older updates</summary><ul id="wno"></ul><p style="margin:8px 0 0"><a href="{S}/home/whats-new-archive">Every change</a></p></details></div>'
    b += '<p class="note">Links open in a new tab.</p>'
    write('', page('Home', b, WN))
def hr():
    L = [('🌱', 'Nature and development', f'{S}/human-rights/nature-development'), ('🛡️', 'Promoting and enforcing', f'{S}/human-rights/promoting-enforcing'),
         ('📰', 'Contemporary issues', f'{S}/human-rights/contemporary-issues'), ('💼', 'Human rights cases', f'{S}/human-rights/hr-cases'),
         ('📦', 'Whole-topic resources', f'{S}/human-rights/hr-whole-topic-resources')]
    b = '<h1>Human Rights</h1><h2>The topic</h2><div class="g">' + ''.join(tile(i, t, u, '#1D4ED8') for i, t, u in L) + '</div>'
    b += '<h2>Practise</h2><div class="g">' + tile('✅', 'Multiple choice', f'{G}/hr-mcq/', '#0B4F6C', 'Section I practice') + tile('🔍', 'Evidence Finder', f'{G}/evidence.html', '#0B4F6C') + '</div><p class="note">Links open in a new tab.</p>'
    write('human-rights', page('Human Rights overview', b))
def rev():
    R = [('📄', 'Past trial examinations', f'{S}/revision/past-trial-examinations'), ('🗓️', 'Pre-trial review', f'{S}/revision/pre-trial-review'),
         ('⭐', 'Crime exemplar responses', f'{S}/crime/crime-exemplar-responses'), ('✅', 'Crime multiple choice', f'{G}/crime-mcq/'),
         ('✅', 'Human Rights multiple choice', f'{G}/hr-mcq/'), ('🎲', 'Evidence games', 'https://sites.google.com/education.nsw.gov.au/legal-studies-evidence-game'),
         ('📑', 'HSC past papers', 'https://artofsmart.com.au/insights/legal-studies/hsc/', 'Art of Smart'), ('🗺️', 'Topic Map', f'{G}/mind-map/', 'The whole course on one map')]
    F = [('📰', 'Curated media summary', f'{S}/home/curated-media-summary'), ('📘', 'Textbook', 'https://drive.google.com/file/d/1O4_h7hFUbTFrNRk4VBo3i_jR38XnuU-Z/view?usp=sharing'),
         ('📜', 'Syllabus', 'https://educationstandards.nsw.edu.au/wps/wcm/connect/9fc54cbd-4498-4dfc-b1ad-d821a20d07c5/legal-studies-stage-6-syllabus-2009.pdf', 'NESA'),
         ('📊', 'BOCSAR', 'https://bocsar.nsw.gov.au/', 'NSW crime statistics'), ('🏛️', 'NSW Judicial Commission', 'https://www.judcom.nsw.gov.au/')]
    mk = lambda xs, c: ''.join(tile(x[0], x[1], x[2], c, x[3] if len(x) > 3 else '') for x in xs)
    b = '<h1>Revision and reference</h1><h2>Revise</h2><div class="g">' + mk(R, '#4D7C0F') + '</div><h2>Reference</h2><div class="g">' + mk(F, '#0B4F6C') + '</div><p class="note">Links open in a new tab.</p>'
    write('revision-and-reference', page('Revision and reference', b))
if __name__ == '__main__':
    home(); hr(); rev(); print('built front/, front/human-rights/, front/revision-and-reference/')
