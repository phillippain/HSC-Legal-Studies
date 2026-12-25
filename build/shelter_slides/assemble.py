import sys,re
n,name,short,frag,out=sys.argv[1:6]
COL={'1':'3E6B3A','6':'1B5E63','7':'8A6100','8':'B04A2F','9':'6A3D6E'}[n]   # title and section slide colour for each set
import os
s=open('build6.js' if os.path.exists('build6.js') else 'build_slide_set_6.js',encoding='utf-8').read()
m=s.index('  /* ------------------------------------------------------------ 1 title */')
head=s[:m]; tail=s[s.index('  await pres.writeFile'):]
head=head.replace('const SETCOL = "1B5E63";','const SETCOL = "'+COL+'";')
head=head.replace('Slide Set 6: Affordability',f'Slide Set {n}: {name}').replace('pres.title = "Shelter Slide Set 6: Affordability (2027 edition)"',f'pres.title = "Shelter Slide Set {n}: {name} (2027 edition)"')
extra=r'''
  const timeline = (s, items, key, hotFrom, note) => {
    s.addShape(pres.shapes.LINE, { x: 1.2, y: 2.55, w: 10.9, h: 0, line: { color: AC[key], width: 3 }, objectName: "Timeline" });
    const step = 12.1 / items.length, w = step - 0.36;
    items.forEach((it, i) => {
      const x = 0.6 + i * step, k = i >= hotFrom ? "accent2" : key;
      s.addShape(pres.shapes.OVAL, { x: x + w / 2 - 0.25, y: 2.3, w: 0.5, h: 0.5, fill: { color: AC[k] }, line: { color: C.background1, width: 2 }, objectName: "Timeline dot" });
      T(s, it[0], { x, y: 1.5, w, h: 0.6, fontFace: THEME.headFontFace, fontSize: 24, bold: true, color: AC[k], align: "center", valign: "middle" });
      card(s, x, 3.1, w, 2.5, k);
      T(s, it[1], { x: x + 0.15, y: 3.25, w: w - 0.3, h: 0.5, fontSize: 16, bold: true, color: AC[k] });
      T(s, it[2], { x: x + 0.15, y: 3.8, w: w - 0.3, h: 1.7, fontSize: 15 });
    });
    if (note) T(s, note, { x: 0.6, y: 5.9, w: 12.1, h: 0.5, fontSize: 15, italic: true, color: C.accent5 });
  };
  const flow = (s, steps, key, y = 1.6, h = 2.3, arrows = true) => {
    const n = steps.length, gap = 0.35, w = (12.1 - gap * (n - 1)) / n;
    steps.forEach((t, i) => {
      const x = 0.6 + i * (w + gap);
      card(s, x, y, w, h, key);
      s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: y + 0.2, w: 0.55, h: 0.55, fill: { color: AC[key] }, line: { color: AC[key] }, objectName: "Step number" });
      T(s, String(i + 1), { x: x + 0.2, y: y + 0.2, w: 0.55, h: 0.55, fontSize: 18, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, t, { x: x + 0.2, y: y + 0.9, w: w - 0.4, h: h - 1.05, fontSize: 15 });
      if (arrows && i < n - 1) T(s, "›", { x: x + w, y: y + h / 2 - 0.3, w: gap, h: 0.6, fontSize: 26, bold: true, color: AC[key], align: "center", valign: "middle" });
    });
  };
  // case or example card: big stat left, facts right
  const caseCard = async (s, stat, statLabel, head, facts, key, Ico, src) => {
    card(s, 0.6, 1.5, 4.4, 4.9, key);
    T(s, stat, { x: 0.9, y: 1.75, w: 3.8, h: 1.3, fontFace: THEME.headFontFace, fontSize: stat.length > 9 ? 34 : 46, bold: true, color: AC[key], valign: "middle" });
    T(s, statLabel, { x: 0.9, y: 3.15, w: 3.8, h: 3.0, fontSize: 17 });
    await col(s, 5.3, 1.5, 7.4, 4.9, "accent5", head, facts, Ico, 16);
    if (src) source(s, src);
  };
  const roadmap = (s, steps, note) => {
    const n = steps.length, gap = 0.26, w = (12.1 - gap * (n - 1)) / n, keys = ["accent1", "accent2", "accent3", "accent4", "accent5", "accent6"];
    steps.forEach((st, i) => {
      const x = 0.6 + i * (w + gap), k = keys[i];
      card(s, x, 2.0, w, 3.6, k);
      s.addShape(pres.shapes.OVAL, { x: x + w / 2 - 0.35, y: 2.3, w: 0.7, h: 0.7, fill: { color: AC[k] }, line: { color: AC[k] }, objectName: "Step number" });
      T(s, String(i + 1), { x: x + w / 2 - 0.35, y: 2.3, w: 0.7, h: 0.7, fontSize: 22, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, st[0], { x: x + 0.15, y: 3.25, w: w - 0.3, h: 0.8, fontFace: THEME.headFontFace, fontSize: 18, bold: true, color: AC[k], align: "center", valign: "middle" });
      T(s, st[1], { x: x + 0.15, y: 4.1, w: w - 0.3, h: 1.3, fontSize: 15, align: "center" });
    });
    T(s, note || "Each section opens with a Key notes slide. Copy that slide; the slides after it give the examples and figures.", { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 14, italic: true, color: C.accent5 });
  };
  const titleSlide = async (title, sub, Ico) => {
    const s = pres.addSlide({ masterName: "TITLE", sectionTitle: sec });
    s.addText(title, { placeholder: "title" }); s.addText(sub, { placeholder: "body" });
    s.addShape(pres.shapes.OVAL, { x: 10.3, y: 2.2, w: 2.3, h: 2.3, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "Icon disc" });
    s.addImage({ data: await icon(Ico, SETCOL), x: 10.9, y: 2.8, w: 1.1, h: 1.1, altText: "" });
    T(s, "Sydney Secondary College Blackwattle Bay · HSC Legal Studies", { x: 0.8, y: 6.6, w: 11, h: 0.4, fontSize: 14, color: C.background1 });
  };
  const iconRows = async (s, items) => { // 6 items in a 2 x 3 grid: [head, text, key, Icon]
    for (let i = 0; i < items.length; i++) {
      const it = items[i], c = i % 2, r = Math.floor(i / 2), x = 0.6 + c * 6.2, y = 1.5 + r * 1.68;
      card(s, x, y, 5.9, 1.45, it[2]);
      s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.4, w: 0.65, h: 0.65, fill: { color: AC[it[2]] }, line: { color: AC[it[2]] }, objectName: "Icon disc" });
      if (it[3]) s.addImage({ data: await icon(it[3]), x: x + 0.42, y: y + 0.57, w: 0.31, h: 0.31, altText: "" });
      else T(s, String(i + 1), { x: x + 0.25, y: y + 0.4, w: 0.65, h: 0.65, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle" });
      if (it[0]) { T(s, it[0], { x: x + 1.1, y: y + 0.12, w: 4.6, h: 0.42, fontSize: 16, bold: true, color: AC[it[2]], valign: "middle" }); T(s, it[1], { x: x + 1.1, y: y + 0.55, w: 4.6, h: 0.82, fontSize: 15 }); }
      else T(s, it[1], { x: x + 1.1, y: y + 0.12, w: 4.6, h: 1.2, fontSize: 16, valign: "middle" });
    }
  };
  const evidenceBank = (s, ev) => { // five groups [head, items, key]
    const xs = [0.6, 4.73, 8.85], w = 3.85;
    ev.forEach((e, i) => {
      const x = i < 3 ? xs[i] : (i === 3 ? 0.6 : 4.73), y = i < 3 ? 1.5 : 4.5, ww = i === 4 ? 7.97 : w, h = i < 3 ? 2.8 : 1.9;
      card(s, x, y, ww, h, e[2]);
      T(s, e[0], { x: x + 0.25, y: y + 0.15, w: ww - 0.5, h: 0.4, fontFace: THEME.headFontFace, fontSize: 17, bold: true, color: AC[e[2]] });
      T(s, bullets(e[1], 14), { x: x + 0.25, y: y + 0.6, w: ww - 0.5, h: h - 0.7 });
    });
    source(s, "Every record is in the class Evidence Finder, with a summary and a link to the source.");
  };
  const barChart = (s, title, labels, values, o) => s.addChart(pres.charts.BAR, [{ name: title, labels, values }], Object.assign({ x: 0.6, y: 1.5, w: 7.6, h: 4.9, barDir: "col", chartColors: [HEX.accent1], showTitle: true, title, titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: HEX.dk1, showValue: true, dataLabelPosition: "outEnd", dataLabelFontFace: "+mn-lt", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFormatCode: "#,##0", catAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 12, catAxisLabelColor: HEX.dk1, valAxisLabelFontFace: "+mn-lt", valAxisLabelFontSize: 12, valAxisLabelColor: HEX.accent5, valAxisLabelFormatCode: "#,##0", valGridLine: { color: "D9E2E4", size: 0.75 }, catGridLine: { style: "none" }, showLegend: false, valAxisMinVal: 0 }, o || {}));
  const sidePanel = (s, head, items, key, size = 16) => { card(s, 8.5, 1.5, 4.2, 4.9, key); T(s, head, { x: 8.8, y: 1.7, w: 3.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: AC[key] }); T(s, bullets(items, size), { x: 8.8, y: 2.35, w: 3.6, h: 3.9 }); };
  const sourcesSlide = (items, note) => { const s = content("Sources"); T(s, bullets(items, 14), { x: 0.6, y: 1.5, w: 7.6, h: 5.0 }); card(s, 8.5, 1.5, 4.2, 4.9, "accent1"); T(s, "Check before you quote", { x: 8.8, y: 1.7, w: 3.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent1 }); T(s, note, { x: 8.8, y: 2.35, w: 3.6, h: 3.5, fontSize: 15 }); };
'''
body=open(frag,encoding='utf-8').read()
tail=tail.replace('await pres.writeFile({ fileName: OUT });','await pres.writeFile({ fileName: OUT });')
open(out,'w',encoding='utf-8').write(head+extra+'\n'+body+'\n'+tail)
