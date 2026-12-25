#!/usr/bin/env python3
"""Builds the "All tools" overview page: tools/index.html and tools/embed.html.

tools/index.html  sits beside the tools on GitHub Pages (relative links, same tab).
tools/embed.html  is the copy pasted into the class Google Site as embed code
                  (full web addresses, links open in a new tab, no Home button).

To add or change a tool, edit GROUPS below, then run:  python3 build/build_tools_page.py
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
LIVE = "https://phillippain.github.io/HSC-Legal-Studies/"
SITE = "https://sites.google.com/education.nsw.gov.au/hsc-legal-studies-at-sscbwb/"
HOME = SITE + "home"

# topic key -> (label, colour, tint)
TOPICS = {
    "all":     ("Whole course", "#1b2559", "#e6e9f6"),
    "crime":   ("Crime",        "#a3212b", "#fde6e7"),
    "shelter": ("Shelter",      "#1B5E63", "#E3EFEF"),
    "hr":      ("Human Rights", "#1d5fa8", "#e3eefb"),
    "family":  ("Family",       "#6A3D6E", "#f3e8f4"),
}

I = dict(
    qf='<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4M9.5 12h6M9.5 16h6"/>',
    ef='<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/>',
    map='<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H15a3 3 0 000-6H9a3 3 0 010-6h6.5"/>',
    gloss='<path d="M4 5c3-1 6-1 8 1 2-2 5-2 8-1v13c-3-1-6-1-8 1-2-2-5-2-8-1zM12 6v13"/>',
    court='<path d="M12 4v16M7.5 20h9M5 7h14M5 7l-3 7a3 3 0 006 0zM19 7l-3 7a3 3 0 006 0z"/>',
    sent='<path d="M12.5 4.5l6 6M9.5 7.5l6 6M11 9l-7.5 7.5 2 2L13 11M13 20.5h8"/>',
    yo='<circle cx="12" cy="6.5" r="3"/><path d="M12 9.5v6M8 12h8M12 15.5l-3 5M12 15.5l3 5"/>',
    hubs='<path d="M12 3l9 5-9 5-9-5zM3 12.5l9 5 9-5M3 17l9 5 9-5"/>',
    qlab='<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r=".8"/>',
    plab='<path d="M9 3h6M10 3v6l-5.5 9.5A1.7 1.7 0 006 21h12a1.7 1.7 0 001.5-2.5L14 9V3M7.5 15h9"/>',
    counter='<path d="M12 4v16M8 20h8M5 7h14M5 7l-3 7h6zM19 7l-3 7h6z"/>',
    ends='<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7.5h8M8 16.5h8M8 12h3"/>',
    rb='<circle cx="12" cy="13" r="8"/><path d="M12 9v4l2.5 2M9 2.5h6"/>',
    essay='<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>',
    rewrite='<path d="M4 8h14l-3-3M20 16H6l3 3"/>',
    marker='<circle cx="12" cy="12" r="9"/><path d="M8 12.5l3 3 5-6"/>',
    hrmcq='<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.300 3 14.700 0 18M12 3c-3 3.300-3 14.700 0 18"/>',
    mcq='<path d="M4 6.5l1.5 1.5L8 5M4 12.5l1.5 1.5L8 11M4 18.5l1.5 1.5L8 17M11.5 6.5H20M11.5 12.5H20M11.5 18.5H20"/>',
    recall='<path d="M12 5.5A3 3 0 006.5 6a3.2 3.2 0 00-2 5.5A3.3 3.3 0 006 17a3 3 0 006 1.5zM12 5.5A3 3 0 0117.5 6a3.2 3.2 0 012 5.5A3.3 3.3 0 0118 17a3 3 0 01-6 1.5M8.5 11H12M15.5 13H12"/>',
    bench='<path d="M4 20h16M6 20v-7h12v7M9 13V9h6v4"/><circle cx="12" cy="5.5" r="2"/>',
    family='<circle cx="8" cy="8" r="3"/><circle cx="17" cy="9.5" r="2.2"/><path d="M2.5 20c0-4 2-6.5 5.5-6.5s5.500 2.500 5.500 6.500M14.500 14.500c4-.8 6.500 1.500 6.500 5.500"/>',
    home='<path d="M3 11l9-7 9 7M5 10v10h14V10M10 20v-6h4v6"/>',
    arrow='<path d="M5 12h14M13 6l6 6-6 6"/>',
    search='<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.500 15.500L21 21"/>',
    bulb='<path d="M9 18h6M10 21h4M12 3a6 6 0 00-3.500 10.900V15h7v-1.100A6 6 0 0012 3z"/>',
    pen='<path d="M4 20l1-4L16 5l3 3L8 19zM14 7l3 3"/>',
    tick='<path d="M5 12.500l4.500 4.500L19 7.500"/>',
    play='<rect x="3" y="7" width="18" height="11" rx="4"/><path d="M8 10.500v4M6 12.500h4M15.500 11.500h.01M18 13.500h.01"/>',
)

HUBS = [
    ("1 The nature of shelter", "shelter/1-the-nature-of-shelter"),
    ("2A Purchasing", "shelter/2a-purchasing"),
    ("2B Leasing", "shelter/2b-leasing"),
    ("2C Other types of shelter", "shelter/2c-other-types-of-shelter"),
    ("3 Resolving disputes", "shelter/3-resolving-disputes"),
    ("4A Affordability and social housing", "shelter/4a-affordability-and-social-housing"),
    ("4B Homelessness and discrimination", "shelter/4b-homelessness-and-discrimination"),
    ("Domestic and family violence", "shelter/domestic-and-family-violence"),
]

# group: (id, heading, one line under it, icon, colour, tint, [tools])
# tool:  (icon, name, topic, path from the repo root (or a full address), what you do, when to use it)
GROUPS = [
    ("find", "Find it", "Look up a question, a piece of evidence, a term or a link between topics.", "search", "#1b2559", "#e6e9f6", [
        ("qf", "Question Finder", "all", "index.html",
         "Every HSC question from 2011 to 2026 on Crime, Human Rights, Family and Shelter. Search by content, theme, directive verb or year, then print a set as a worksheet.",
         "Use it to see how a dot point has been asked before."),
        ("ef", "Evidence Finder", "all", "evidence.html",
         "Legislation, cases, media and reports, each filed under the syllabus dot points it answers. Covers Year 11 and Year 12, with a summary of every item.",
         "Use it to choose evidence for a question and to see what you are missing."),
        ("map", "Topic Map", "all", "mind-map/",
         "An interactive map of the course. Pick a dot point to see what leads to it, where the same idea returns and where interests clash. Some links are still being checked.",
         "Use it to connect topics before a big revision session."),
        ("gloss", "Crime Glossary", "crime", "glossary/",
         "Key terms from all six Crime topics, each with its meaning and where it sits in the workbook and syllabus. Includes flashcards, a quiz and a printable list.",
         "Use it when a word in a question or the workbook is not clear."),
    ]),
    ("learn", "Learn the content", "Work through how the law operates, step by step.", "bulb", "#1B5E63", "#E3EFEF", [
        ("court", "Court Process Explorer", "crime", "court-process/",
         "Follow a criminal matter from arrest to appeal. Click any stage to see what happens, the law, who is involved and how well it works, or follow a real case through the courts.",
         "Use it to learn the difference between summary and indictable pathways."),
        ("sent", "Sentencing Simulator", "crime", "sentencing/",
         "You are the judge in six real NSW cases. Weigh the purposes of sentencing, sort the aggravating and mitigating factors and choose a penalty, then compare with the real sentence.",
         "Use it to see how sentencing decisions are actually made."),
        ("yo", "Young Offenders Pathway", "crime", "young-offenders/",
         "Set the young person's age, the offence and their history, then decide how police should respond. Shows the ladder from a warning to court under the Young Offenders Act 1997 (NSW).",
         "Use it to learn how and why the law treats young people differently."),
        ("hubs", "Shelter explainer hubs", "shelter", "HUBS",
         "Eight sets of explainer pages that follow the Shelter booklets. Each set opens with the big idea and the questions to answer, then works through the booklet one part at a time.",
         "Use them alongside the booklet, or to catch up on a lesson you missed."),
    ]),
    ("write", "Practise writing", "Build an extended response one skill at a time.", "pen", "#8A6100", "#fff1cf", [
        ("qlab", "Question Lab", "shelter", "question-lab/",
         "Work out exactly what a question is asking. Unpack the directive verb, the content and the conditions, then answer the question in one thesis sentence.",
         "Use it first, before you plan any response."),
        ("plab", "Paragraph Lab", "shelter", "paragraph-lab/",
         "Write or paste one body paragraph on a real past HSC question and have it checked for the six TEEACL moves. You can also practise by upgrading a weak paragraph.",
         "Use it to get one paragraph right before you write four."),
        ("counter", "Counterpoint Trainer", "shelter", "counterpoint/",
         "Find the evidence that cuts against a judgement, decide how much it matters, then weigh both sides in a single sentence.",
         "Use it when your feedback says your response is one-sided."),
        ("ends", "Introduction and Conclusion Lab", "shelter", "intro-lab/",
         "Cut a long introduction down to what earns marks, check that your introduction and conclusion give the same answer, then write both ends of your own essay.",
         "Use it when your introductions are long or your conclusion only repeats."),
        ("rb", "Response Builder", "shelter", "response-builder/",
         "Plan a 25-mark response step by step, from the question to your paragraphs and evidence. Then write it against the clock.",
         "Use it to practise a full Shelter response under exam timing."),
        ("essay", "Extended Response Builder", "crime", "essay-builder/",
         "Plan a 15-mark Crime response on any question from 2011 to 2026. Unpack the question, choose evidence for each paragraph and check the plan before you write.",
         "Use it to plan a full Crime response with as much support as you need."),
        ("rewrite", "Rewrite Lab", "shelter", "rewrite-lab/",
         "Turn your teacher's comments into a better paragraph. See what each comment means and how to fix it, practise the fix, then use it on your own writing.",
         "Use it straight after you get work back."),
        ("marker", "Be the Marker", "shelter", "be-the-marker/",
         "Mark paragraphs and full responses using the real HSC marking criteria, then compare your decision with the marker's. Includes 2026 HSC questions.",
         "Use it to learn what separates one mark range from the next."),
    ]),
    ("test", "Test yourself", "Check what you can do without your notes.", "tick", "#a3212b", "#fde6e7", [
        ("mcq", "Crime Multiple Choice Practice", "crime", "crime-mcq/",
         "Multiple choice questions in the style of Section I of the HSC exam, across all six Crime topics. Every question has an explanation of the right answer.",
         "Use it for quick revision and to find the topics you need to revisit."),
        ("hrmcq", "Human Rights Multiple Choice Practice", "hr", "hr-mcq/",
         "Every Human Rights multiple choice question from the HSC, 2011 to 2026, plus extra practice questions. Every question has an explanation of the right answer.",
         "Use it to revise the Human Rights topic and to find the parts you need to revisit."),
        ("recall", "Evidence Recall", "shelter", "evidence-recall/",
         "In the exam there is no Evidence Finder. Learn a core set of evidence a few pieces at a time, practise citing it correctly and use it in a sentence that makes a judgement.",
         "Use it for a few minutes a day in the weeks before a task."),
    ]),
    ("play", "Play", "Decide realistic cases and see how the law applies.", "play", "#6A3D6E", "#f3e8f4", [
        ("bench", "Court in session", "crime", "games/court-in-session/",
         "Sit on the bench in five criminal cases and make the decisions on bail, pleas, sentencing and young offenders. You get feedback on each choice and a score.",
         "Use it to revise Crime in a different way."),
        ("family", "Family matters", "family", "games/family-matters/",
         "Decide seven family law cases, with feedback on each choice and a score at the end.",
         "Use it to see family law applied to real situations."),
        ("home", "A place to call home", "shelter", "games/a-place-to-call-home/",
         "Seven cases about finding and keeping a place to live, covering renting, buying, strata, homelessness and social housing. Uses the law as at December 2026.",
         "Use it to revise Shelter, alone or in pairs."),
    ]),
]

# The writing pathway shown as a flow chart: (tool key, step label)
PATH = [("qlab", "Unpack the question"), ("ef", "Choose your evidence"), ("plab", "Build a paragraph"),
        ("counter", "Add the other side"), ("ends", "Write both ends"), ("rb", "Write to time"),
        ("marker", "Judge it like a marker"), ("rewrite", "Use your feedback")]

CSS = """
:root{--bg:#f6f5f1;--surface:#fff;--ink:#1a1d2b;--ink2:#4b5165;--line:#d9dfe2;--navy:#1b2559;--teal:#1B5E63;--gold:#ffd24a;
--shadow:0 1px 2px rgba(27,37,89,.08),0 6px 18px rgba(27,37,89,.07);
--display:"Poppins","Segoe UI",system-ui,sans-serif;--body:"Inter","Segoe UI",system-ui,sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 var(--body)}
h1,h2,h3{font-family:var(--display);line-height:1.2;margin:0}
svg.i{width:1.15em;height:1.15em;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
a{color:inherit}
:focus-visible{outline:3px solid var(--gold);outline-offset:2px}
.mast{background:linear-gradient(120deg,var(--navy),var(--teal));color:#fff}
.mast-in{max-width:1120px;margin:0 auto;padding:26px 20px 24px;position:relative}
.mast small{display:inline-flex;gap:8px;align-items:center;font-weight:700;letter-spacing:.5px;text-transform:uppercase;font-size:12px;color:var(--gold)}
.mast h1{font-size:clamp(28px,5vw,40px);margin:6px 0 4px}
.mast p{margin:0;color:#dbe7ea;max-width:720px}
.homeb{position:absolute;top:18px;right:20px;display:inline-flex;gap:7px;align-items:center;background:var(--gold);color:#1a1d2b;border-radius:999px;padding:6px 13px;font-weight:700;font-size:13px;text-decoration:none}
.homeb:hover{background:#ffe07a}
.jump{display:flex;gap:8px;flex-wrap:wrap;margin-top:18px}
.jump a{display:inline-flex;gap:7px;align-items:center;background:rgba(255,255,255,.14);color:#fff;text-decoration:none;font-weight:700;font-size:14px;padding:8px 13px;border-radius:999px}
.jump a:hover{background:rgba(255,255,255,.26)}
.jump a i{font-style:normal;font-size:12px;background:rgba(255,255,255,.22);border-radius:999px;padding:0 7px}
main{max-width:1120px;margin:0 auto;padding:20px 20px 50px}
.filt{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:2px 0 18px}
.filt span{font-weight:700;font-size:14px;color:var(--ink2);margin-right:2px}
.filt button{font:inherit;font-size:14px;font-weight:700;cursor:pointer;border:2px solid var(--line);background:var(--surface);color:var(--ink);border-radius:999px;padding:6px 13px;display:inline-flex;gap:7px;align-items:center}
.filt button b{width:10px;height:10px;border-radius:50%;background:var(--c)}
.filt button[aria-pressed="true"]{border-color:var(--c);background:var(--t)}
.path{background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:16px 18px;margin-bottom:26px}
.path h2{font-size:18px;display:flex;gap:9px;align-items:center}
.path>p{margin:4px 0 12px;color:var(--ink2);font-size:14.500px}
.steps{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(8,1fr);gap:6px;counter-reset:s}
.steps li{position:relative;counter-increment:s}
.steps a{display:flex;flex-direction:column;gap:5px;height:100%;text-decoration:none;background:#fff8e3;border:1px solid #f0dfa8;border-radius:12px;padding:10px 9px 10px 10px}
.steps a:hover{background:#fff1cf;border-color:#8A6100}
.steps a::before{content:counter(s);font:700 12px var(--display);width:20px;height:20px;border-radius:50%;background:#8A6100;color:#fff;display:grid;place-items:center}
.steps b{font:700 13.500px/1.25 var(--display)}
.steps em{font-style:normal;font-size:12px;line-height:1.3;color:#6b4b00;margin-top:auto}
.steps li:not(:last-child)::after{content:"";position:absolute;right:-7px;top:50%;width:8px;height:8px;border-top:2px solid #8A6100;border-right:2px solid #8A6100;transform:translateY(-50%) rotate(45deg);z-index:1;background:transparent}
section.g{margin-bottom:28px;scroll-margin-top:12px}
.gh{display:flex;gap:12px;align-items:center;margin-bottom:12px}
.gh .ico{width:44px;height:44px;border-radius:12px;background:var(--c);color:#fff;display:grid;place-items:center;font-size:22px;flex:none}
.gh h2{font-size:22px}
.gh p{margin:1px 0 0;color:var(--ink2);font-size:14.500px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:14px}
.card{background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);padding:16px;display:flex;flex-direction:column;gap:9px}
.card[hidden]{display:none}
.ch{display:flex;gap:12px;align-items:center}
.ch .ico{width:48px;height:48px;border-radius:14px;background:var(--t);color:var(--c);display:grid;place-items:center;font-size:25px;flex:none}
.ch h3{font-size:17.500px}
.chip{display:inline-block;margin-top:4px;font-size:11.500px;font-weight:700;letter-spacing:.3px;text-transform:uppercase;border-radius:999px;padding:1px 9px;background:var(--tt);color:var(--tc)}
.card p{margin:0;font-size:14.500px;line-height:1.5}
.card p.when{color:var(--ink2);display:flex;gap:7px;align-items:flex-start}
.card p.when svg{color:var(--c);margin-top:.2em}
.go{margin-top:auto;align-self:flex-start;display:inline-flex;gap:8px;align-items:center;background:var(--c);color:#fff;text-decoration:none;font-weight:700;font-size:14.500px;padding:8px 15px;border-radius:999px}
.go:hover{filter:brightness(1.15)}
.hubl{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:1fr 1fr;gap:6px;margin-top:auto}
.hubl a{display:flex;gap:6px;align-items:center;justify-content:space-between;text-decoration:none;font-size:13px;font-weight:700;line-height:1.25;background:var(--t);color:var(--c);border-radius:10px;padding:7px 9px;height:100%}
.hubl a:hover{background:var(--c);color:#fff}
.none{display:none;color:var(--ink2);font-size:14.500px;margin:0}
section.g.empty .grid{display:none}
section.g.empty .none{display:block}
footer{max-width:1120px;margin:0 auto;padding:0 20px 30px;color:var(--ink2);font-size:13px}
@media (max-width:980px){.steps{grid-template-columns:repeat(4,1fr);row-gap:10px}.steps li:nth-child(4)::after{display:none}}
@media (max-width:560px){.steps{grid-template-columns:repeat(2,1fr)}.steps li::after{display:none}.homeb{position:static;margin-bottom:10px}.grid{grid-template-columns:1fr}.hubl{grid-template-columns:1fr}.mast-in{padding-top:18px}}
@media print{.filt,.homeb,.jump{display:none}.card,.path{box-shadow:none;break-inside:avoid}}
""".strip()

JS = ("(function(){var bs=document.querySelectorAll('.filt button');function set(k){bs.forEach(function(b){b.setAttribute('aria-pressed',b.dataset.k===k)});"
      "document.querySelectorAll('section.g').forEach(function(s){var n=0;s.querySelectorAll('.card').forEach(function(c){var on=k==='every'||c.dataset.t===k||c.dataset.t==='all';c.hidden=!on;if(on)n++});s.classList.toggle('empty',!n)})}"
      "bs.forEach(function(b){b.addEventListener('click',function(){set(b.dataset.k)})})})();")


def svg(k):
    return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{I[k]}</svg>'


def build(embed):
    tgt = ' target="_blank" rel="noopener"' if embed else ""

    def href(path):
        if path.startswith("http"):
            return path
        return (LIVE if embed else "../") + path

    names = {t[0]: t for g in GROUPS for t in g[6]}
    n = sum(len(g[6]) for g in GROUPS)
    out = []
    out.append('<!doctype html>\n<html lang="en-AU">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1">')
    out.append("<title>All the online tools: HSC Legal Studies</title>")
    out.append('<meta name="description" content="Every HSC Legal Studies online tool in one place: what each one lets you do, when to use it and a link to open it.">')
    out.append('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>')
    out.append('<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Poppins:wght@600;700;800&display=swap" rel="stylesheet">')
    if not embed:
        out.append('<script async src="https://www.googletagmanager.com/gtag/js?id=G-11YGV11ZES"></script>\n<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("js",new Date());gtag("config","G-11YGV11ZES");</script>')
    out.append(f"<style>\n{CSS}\n</style>\n</head>\n<body>")
    out.append('<header class="mast"><div class="mast-in">')
    if not embed:
        out.append(f'<a class="homeb" href="{HOME}">{svg("home")}Home</a>')
    out.append("<small>Sydney Secondary College &middot; Blackwattle Bay Campus</small>")
    out.append("<h1>All the online tools</h1>")
    out.append(f"<p>{n} tools for HSC Legal Studies, sorted by what they help you do. Each card says what the tool does and when to use it.</p>")
    out.append('<nav class="jump" aria-label="Jump to a group">')
    for gid, head, sub, ico, c, t, tools in GROUPS:
        out.append(f'<a href="#{gid}">{svg(ico)}{head}<i>{len(tools)}</i></a>')
    out.append("</nav></div></header>\n<main>")
    out.append('<div class="filt" role="group" aria-label="Show tools for one topic"><span>Show</span>'
               '<button type="button" data-k="every" aria-pressed="true" style="--c:#1a1d2b;--t:#eceef4">All tools</button>'
               + "".join(f'<button type="button" data-k="{k}" aria-pressed="false" style="--c:{c};--t:{t}"><b></b>{lab}</button>'
                         for k, (lab, c, t) in TOPICS.items() if k != "all") + "</div>")
    # flow chart
    out.append(f'<section class="path" aria-labelledby="ph"><h2 id="ph">{svg("arrow")}Writing an extended response? Follow this path</h2>'
               "<p>Eight tools, in the order you would use them. Start at 1, or jump in at the step your feedback points to.</p><ol class=\"steps\">")
    for key, step in PATH:
        t = names[key]
        out.append(f'<li><a href="{href(t[3])}"{tgt}><b>{step}</b><em>{escape(t[1])}</em></a></li>')
    out.append("</ol></section>")
    for gid, head, sub, ico, c, t, tools in GROUPS:
        out.append(f'<section class="g" id="{gid}" style="--c:{c};--t:{t}" aria-labelledby="h-{gid}">')
        out.append(f'<div class="gh"><span class="ico">{svg(ico)}</span><div><h2 id="h-{gid}">{head}</h2><p>{sub}</p></div></div>')
        out.append('<div class="grid">')
        for key, name, topic, path, what, when in tools:
            lab, tc, tt = TOPICS[topic]
            out.append(f'<article class="card" data-t="{topic}">')
            out.append(f'<div class="ch"><span class="ico">{svg(key)}</span><div><h3>{escape(name)}</h3><span class="chip" style="--tc:{tc};--tt:{tt}">{lab}</span></div></div>')
            out.append(f"<p>{escape(what)}</p>")
            out.append(f'<p class="when">{svg("tick")}<span>{escape(when)}</span></p>')
            if path == "HUBS":
                out.append('<ul class="hubl">' + "".join(
                    f'<li><a href="{SITE + p}"{tgt if embed else " target=" + chr(34) + "_blank" + chr(34) + " rel=" + chr(34) + "noopener" + chr(34)}>{escape(l)}{svg("arrow")}</a></li>' for l, p in HUBS) + "</ul>")
            else:
                out.append(f'<a class="go" href="{href(path)}"{tgt} aria-label="Open {escape(name)}">Open the tool{svg("arrow")}</a>')
            out.append("</article>")
        out.append("</div>")
        out.append('<p class="none">No tools in this group for that topic yet.</p>')
        out.append("</section>")
    out.append("</main>")
    out.append("<footer>Sydney Secondary College Blackwattle Bay &middot; HSC Legal Studies. Tools marked Whole course show for every topic.</footer>")
    out.append(f"<script>{JS}</script>\n</body>\n</html>\n")
    return "\n".join(out)


def main():
    d = ROOT / "tools"
    d.mkdir(exist_ok=True)
    for name, embed in (("index.html", False), ("embed.html", True)):
        (d / name).write_text(build(embed), encoding="utf-8")
    # every tool path must exist in the repo
    missing = [t[3] for g in GROUPS for t in g[6] if t[3] != "HUBS" and not t[3].startswith("http")
               and not ((ROOT / t[3]).is_file() or (ROOT / t[3] / "index.html").is_file())]
    assert not missing, "missing tool pages: " + ", ".join(missing)
    print(f"tools page: {sum(len(g[6]) for g in GROUPS)} tools in {len(GROUPS)} groups -> tools/index.html and tools/embed.html")


if __name__ == "__main__":
    main()
