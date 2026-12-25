const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const fa = require("react-icons/fa");
const { applyTheme } = require("/mnt/skills/public/pptx/scripts/apply_theme.js");

const OUT = process.argv[2] || "deck.pptx";
const THEME = {
  name: "SSC Shelter 2027",
  headFontFace: "Cambria",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1E2A2F", lt1: "FFFFFF", dk2: "163F43", lt2: "E6F0F0",
    accent1: "1B5E63", accent2: "B04A2F", accent3: "8A6100", accent4: "6A3D6E",
    accent5: "2F4858", accent6: "3E6B3A", hlink: "1B5E63", folHlink: "6A3D6E",
  },
};
const HEX = THEME.colors;
const TINT = { accent1: "E3EFEF", accent2: "F5E6E0", accent3: "F5ECD4", accent4: "EFE4F0", accent5: "E3E9EC", accent6: "E4EEE2" };
const SETCOL = "1B5E63"; // the colour of this set's title and section slides
const FOOT = "HSC Legal Studies · Shelter · Slide Set 6: Affordability · Law current at 12 November 2026";

async function icon(Comp, hex = "FFFFFF") {
  const svg = ReactDOMServer.renderToStaticMarkup(React.createElement(Comp, { color: "#" + hex, size: 256 }));
  const buf = await sharp(Buffer.from(svg)).resize(256, 256, { fit: "contain", background: { r: 0, g: 0, b: 0, alpha: 0 } }).png().toBuffer();
  return "image/png;base64," + buf.toString("base64");
}

(async () => {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_WIDE"; // 13.33 x 7.5
  pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
  pres.title = "Shelter Slide Set 6: Affordability (2027 edition)";
  pres.author = "SSC Blackwattle Bay Legal Studies";
  const C = pres.SchemeColor;
  const AC = { accent1: C.accent1, accent2: C.accent2, accent3: C.accent3, accent4: C.accent4, accent5: C.accent5, accent6: C.accent6 };

  pres.defineSlideMaster({
    title: "TITLE", background: { color: SETCOL },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.8, y: 2.3, w: 9.2, h: 1.7, fontSize: 48, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 0.8, y: 4.25, w: 9.2, h: 1.6, fontSize: 20, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "SECTION", background: { color: SETCOL },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 2.6, y: 2.5, w: 9.8, h: 1.3, fontSize: 44, bold: true, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
      { placeholder: { options: { name: "body", type: "body", x: 2.6, y: 3.9, w: 9.8, h: 1.6, fontSize: 20, color: C.background1, align: "left", valign: "top", margin: 0 }, text: "" } },
    ],
  });
  pres.defineSlideMaster({
    title: "CONTENT", background: { color: C.background1 },
    objects: [
      { placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.4, w: 12.1, h: 0.9, fontSize: 34, bold: true, color: C.text2, align: "left", valign: "middle", margin: 0 }, text: "" } },
      { text: { text: FOOT, options: { x: 0.6, y: 7.0, w: 10.5, h: 0.3, fontSize: 10, color: C.accent5, margin: 0 } } },
    ],
    slideNumber: { x: 12.1, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: C.accent5, align: "right" },
  });

  let sec = "";
  const section = (t) => { sec = t; pres.addSection({ title: t }); };
  const T = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, color: C.text1, fontSize: 15, valign: "top" }, o));
  const content = (title) => { const s = pres.addSlide({ masterName: "CONTENT", sectionTitle: sec }); s.addText(title, { placeholder: "title" }); return s; };
  const divider = async (title, sub, Ico) => {
    const s = pres.addSlide({ masterName: "SECTION", sectionTitle: sec });
    s.addText(title, { placeholder: "title" }); s.addText(sub, { placeholder: "body" });
    s.addShape(pres.shapes.OVAL, { x: 0.8, y: 2.5, w: 1.4, h: 1.4, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "Icon disc" });
    s.addImage({ data: await icon(Ico, SETCOL), x: 1.15, y: 2.85, w: 0.7, h: 0.7, altText: "" });
    return s;
  };
  const card = (s, x, y, w, h, key) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: TINT[key] }, line: { color: TINT[key] }, objectName: "Card" });
  // big-number cards: items = [num, label, key]
  const stats = (s, items, y, h, cols, x0 = 0.6, W = 12.1) => {
    const gap = 0.3, w = (W - gap * (cols - 1)) / cols;
    items.forEach((it, i) => {
      const r = Math.floor(i / cols), c = i % cols, x = x0 + c * (w + gap), yy = y + r * (h + gap), key = it[2] || "accent1";
      card(s, x, yy, w, h, key);
      T(s, it[0], { x: x + 0.25, y: yy + 0.2, w: w - 0.5, h: h * 0.4, fontFace: THEME.headFontFace, fontSize: it[3] || 36, bold: true, color: AC[key], valign: "middle" });
      T(s, it[1], { x: x + 0.25, y: yy + 0.15 + h * 0.4, w: w - 0.5, h: h * 0.6 - 0.3, fontSize: 15 });
    });
  };
  const bullets = (arr, size = 16) => arr.map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < arr.length - 1, paraSpaceAfter: 6, fontSize: size } }));
  // column card with heading and bullets
  const col = async (s, x, y, w, h, key, head, items, Ico, size = 18) => {
    card(s, x, y, w, h, key);
    s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.25, w: 0.6, h: 0.6, fill: { color: AC[key] }, line: { color: AC[key] }, objectName: "Icon disc" });
    if (Ico) s.addImage({ data: await icon(Ico), x: x + 0.4, y: y + 0.4, w: 0.3, h: 0.3, altText: "" });
    T(s, head, { x: x + 1.0, y: y + 0.25, w: w - 1.25, h: 0.6, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: AC[key], valign: "middle" });
    T(s, bullets(items, size), { x: x + 0.3, y: y + 1.05, w: w - 0.6, h: h - 1.25 });
  };
  const source = (s, t) => T(s, t, { x: 0.6, y: 6.55, w: 12.1, h: 0.3, fontSize: 11, italic: true, color: C.accent5 });

  // Key notes slide: what to write down before the examples and data
  const notes = async (name, ideas, terms, law, key) => {
    const s = content("Key notes: " + name);
    s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x: 10.3, y: 0.55, w: 2.4, h: 0.6, rectRadius: 0.3, fill: { color: AC[key] }, line: { color: AC[key] }, objectName: "Notes badge" });
    s.addImage({ data: await icon(fa.FaPen), x: 10.5, y: 0.72, w: 0.26, h: 0.26, altText: "Pen icon" });
    T(s, "WRITE THESE DOWN", { x: 10.85, y: 0.55, w: 1.75, h: 0.6, fontSize: 12, bold: true, color: C.background1, valign: "middle" });
    const rowH = 4.8 / ideas.length;
    ideas.forEach((t, i) => {
      const y = 1.5 + i * rowH;
      card(s, 0.6, y, 7.5, rowH - 0.14, key);
      s.addShape(pres.shapes.OVAL, { x: 0.85, y: y + (rowH - 0.14) / 2 - 0.09, w: 0.18, h: 0.18, fill: { color: AC[key] }, line: { color: AC[key] }, objectName: "Dot" });
      T(s, [{ text: t[0] + " ", options: { bold: true, color: AC[key] } }, { text: t[1], options: {} }], { x: 1.25, y, w: 6.7, h: rowH - 0.14, fontSize: 14.5, valign: "middle" });
    });
    card(s, 8.4, 1.5, 4.3, 2.55, "accent5");
    T(s, "Key terms", { x: 8.65, y: 1.62, w: 3.8, h: 0.4, fontFace: THEME.headFontFace, fontSize: 18, bold: true, color: C.accent5 });
    T(s, terms.flatMap((t, i) => [{ text: t[0] + ": ", options: { bold: true, fontSize: 14 } }, { text: t[1], options: { fontSize: 14, breakLine: i < terms.length - 1, paraSpaceAfter: 6 } }]), { x: 8.65, y: 2.05, w: 3.8, h: 1.9 });
    card(s, 8.4, 4.25, 4.3, 2.05, "accent3");
    T(s, "Law and evidence to name", { x: 8.65, y: 4.37, w: 3.8, h: 0.4, fontFace: THEME.headFontFace, fontSize: 18, bold: true, color: C.accent3 });
    T(s, bullets(law, 14), { x: 8.65, y: 4.8, w: 3.8, h: 1.45 });
    source(s, "Copy these notes first. The slides that follow in this section give the examples and figures that prove each one.");
    return s;
  };
  const tableOpts = (extra) => Object.assign({ x: 0.6, w: 12.1, fontSize: 15, color: C.text1, border: { type: "solid", color: "C9D8DD", pt: 1 }, valign: "middle", margin: [0.06, 0.12, 0.06, 0.12] }, extra);
  const th = (t) => ({ text: t, options: { bold: true, color: C.background1, fill: { color: C.accent1 }, fontSize: 15 } });

  /* ------------------------------------------------------------ 1 title */
  section("Start here");
  {
    const s = pres.addSlide({ masterName: "TITLE", sectionTitle: sec });
    s.addText("Slide Set 6: Affordability", { placeholder: "title" });
    s.addText("Option: Shelter · Contemporary issues\n2027 edition, rebuilt December 2026. Law current at 12 November 2026.", { placeholder: "body" });
    s.addShape(pres.shapes.OVAL, { x: 10.3, y: 2.2, w: 2.3, h: 2.3, fill: { color: C.background1 }, line: { color: C.background1 }, objectName: "Icon disc" });
    s.addImage({ data: await icon(fa.FaHome, SETCOL), x: 10.9, y: 2.8, w: 1.1, h: 1.1, altText: "House icon" });
    T(s, "Sydney Secondary College Blackwattle Bay · HSC Legal Studies", { x: 0.8, y: 6.6, w: 11, h: 0.4, fontSize: 14, color: C.background1 });
  }
  { /* 2 syllabus */
    const s = content("What the syllabus asks");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "Students learn about", ["Contemporary issues concerning shelter: affordability", "Legal and non-legal responses to the issue", "How effective those responses are in achieving justice"], fa.FaBook);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "The big idea for this set", ["The law can change the rules faster than it can build a home", "For every response ask: does it add homes, or only change who gets them?", "And how long until anyone moves in?"], fa.FaLightbulb);
    source(s, "NESA, Legal Studies Stage 6 Syllabus (2009), Option 5: Shelter, Part III.");
  }
  { /* 3 road map */
    const s = content("Where this set goes");
    const steps = [["1", "Home ownership", "Measuring the problem and its causes", "accent1"], ["2", "Helping buyers", "Grants, guarantees and tax", "accent2"], ["3", "Supply", "Planning law and targets", "accent3"], ["4", "Leasing", "Rents, tenancy law and subsidies", "accent4"], ["5", "Social housing", "The safety net and the queue", "accent5"], ["6", "Judging it", "Non-legal responses and your verdict", "accent6"]];
    const w = 1.8, gap = 0.26;
    steps.forEach((st, i) => {
      const x = 0.6 + i * (w + gap);
      card(s, x, 2.0, w, 3.6, st[3]);
      s.addShape(pres.shapes.OVAL, { x: x + 0.55, y: 2.3, w: 0.7, h: 0.7, fill: { color: AC[st[3]] }, line: { color: AC[st[3]] }, objectName: "Step number" });
      T(s, st[0], { x: x + 0.55, y: 2.3, w: 0.7, h: 0.7, fontSize: 22, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, st[1], { x: x + 0.15, y: 3.25, w: w - 0.3, h: 0.8, fontFace: THEME.headFontFace, fontSize: 18, bold: true, color: AC[st[3]], align: "center", valign: "middle" });
      T(s, st[2], { x: x + 0.15, y: 4.1, w: w - 0.3, h: 1.3, fontSize: 15, align: "center" });
    });
    T(s, "Each section opens with a Key notes slide. Copy that slide; the slides after it give the examples and figures.", { x: 0.6, y: 5.95, w: 12.1, h: 0.4, fontSize: 14, italic: true, color: C.accent5 });
  }

  /* ------------------------------------------------------------ A home ownership */
  section("1 Home ownership");
  await divider("Home ownership", "How bad is it, and why does shelter cost so much?", fa.FaKey);
  await notes("Home ownership", [["Affordability is about income.", "Shelter is affordable when a household can pay for it and still meet its other needs, so it is measured as a share of income."], ["Housing stress has a precise test.", "Under the 30/40 rule a household is in housing stress when it spends more than 30% of its income on housing and is in the bottom 40% of incomes."], ["The problem is long term.", "Housing stress reached a record 11.2% of Australians in 2024, which shows a steady worsening and not a short shock."], ["Law shapes both demand and supply.", "Prices rise when demand grows faster than supply: tax law lifts demand from investors, and planning law limits what can be built."], ["There is no enforceable right.", "Australia has ratified the right to adequate housing in the ICESCR, but no Australian Act lets a person enforce it, so every response is a political choice."]], [["Housing stress", "the 30/40 rule"], ["Demand and supply", "who is buying, and what is built"], ["Benchmark", "a yardstick that gives a figure meaning, such as 3× income"]], ["ICESCR art 11(1)", "HILDA 2026: 11.2% in stress", "Anglicare Snapshot 2026"], "accent1");
  { /* housing stress */
    const s = content("Housing stress: the 30/40 rule");
    card(s, 0.6, 1.5, 5.6, 4.9, "accent1");
    T(s, "30 / 40", { x: 0.9, y: 1.7, w: 5.0, h: 1.3, fontFace: THEME.headFontFace, fontSize: 60, bold: true, color: C.accent1, valign: "middle" });
    T(s, [{ text: "A household is in housing stress when it spends ", options: {} }, { text: "more than 30%", options: { bold: true } }, { text: " of its disposable income on rent or mortgage ", options: {} }, { text: "and", options: { bold: true } }, { text: " sits in the ", options: {} }, { text: "bottom 40%", options: { bold: true } }, { text: " of incomes.", options: {} }], { x: 0.9, y: 3.1, w: 5.0, h: 1.6, fontSize: 17 });
    T(s, "Not simply paying over 30%: a high earner who chooses a large mortgage is not in stress.", { x: 0.9, y: 4.8, w: 5.0, h: 1.3, fontSize: 14, italic: true, color: C.accent5 });
    stats(s, [["11.2%", "of Australians in housing stress in 2024, a record in 24 years of the survey", "accent2", 32], ["7.4%", "the low point, in 2021", "accent5", 32], ["31%", "of lower-income private renters in Sydney, the highest of any mainland capital", "accent2", 32], ["26.7%", "of single-parent families, the most of any family type", "accent4", 32]], 1.5, 2.3, 2, 6.5, 6.2);
    source(s, "Melbourne Institute, HILDA Statistical Report 2026 (data to 2024).");
  }
  { /* chart */
    const s = content("Who is in housing stress?");
    s.addChart(pres.charts.BAR, [{ name: "In housing stress, 2024 (%)", labels: ["All Australians", "Mortgage holders", "Private renters", "Single-parent families", "Lower-income Sydney renters"], values: [11.2, 9.6, 23.1, 26.7, 31] }], {
      x: 0.6, y: 1.5, w: 7.6, h: 4.9, barDir: "bar", chartColors: [HEX.accent1], showTitle: true, title: "In housing stress, 2024 (%)", titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: HEX.dk1,
      showValue: true, dataLabelPosition: "outEnd", dataLabelFontFace: "+mn-lt", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFormatCode: "0.0",
      catAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 12, catAxisLabelColor: HEX.dk1, valAxisLabelFontFace: "+mn-lt", valAxisLabelFontSize: 12, valAxisLabelColor: HEX.accent5,
      valGridLine: { color: "D9E2E4", size: 0.75 }, catGridLine: { style: "none" }, showLegend: false, valAxisMaxVal: 35, valAxisMinVal: 0, catAxisOrientation: "maxMin",
    });
    card(s, 8.5, 1.5, 4.2, 4.9, "accent2");
    T(s, "Read the chart", { x: 8.8, y: 1.7, w: 3.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent2 });
    T(s, bullets(["Renters are more than twice as likely to be in stress as people with a mortgage", "The figures are a trend, not a shock: the survey follows the same households every year", "Test for every legal response in this set: has it moved these numbers?"]), { x: 8.8, y: 2.35, w: 3.6, h: 3.9 });
    source(s, "Melbourne Institute, HILDA Statistical Report 2026 (data to 2024).");
  }
  { /* six figures */
    const s = content("Affordability in six figures");
    stats(s, [["$1.76m", "Sydney median house price, 2025", "accent1"], ["16×", "house price to income, up from 9.6× in 2006. About 3× is called affordable", "accent2"], ["$800", "median weekly house rent, Sydney", "accent3"], ["1.5%", "rental vacancy rate. About 3% is a balanced market", "accent4"], ["1 in 49,000", "rental listings affordable on JobSeeker", "accent5", 30], ["12×", "rise in Sydney house prices since the early 1980s", "accent6"]], 1.5, 2.3, 3);
    source(s, "Domain 2025; SQM Research 2026; Anglicare Australia, Rental Affordability Snapshot 2026; Grattan Institute 2026.");
  }
  { /* causes */
    const s = content("Why shelter costs so much");
    await col(s, 0.6, 1.5, 5.6, 4.9, "accent2", "Demand: who is buying", ["Population growth and smaller households", "Tax concessions that reward investors", "Grants and guarantees that add to what buyers can pay", "Low interest rates until 2022", "Housing treated as an investment, not only a home"], fa.FaUsers);
    await col(s, 7.1, 1.5, 5.6, 4.9, "accent3", "Supply: what is built", ["Zoning that allows only detached houses", "Slow, uncertain approvals", "Few homes near stations and jobs", "High building and finance costs", "Social housing falling as a share of all homes"], fa.FaHardHat);
    s.addShape(pres.shapes.OVAL, { x: 6.25, y: 3.55, w: 0.8, h: 0.8, fill: { color: C.text2 }, line: { color: C.text2 }, objectName: "Law badge" });
    s.addImage({ data: await icon(fa.FaBalanceScale), x: 6.45, y: 3.75, w: 0.4, h: 0.4, altText: "Scales icon" });
    source(s, "Law sits on both sides: Income Tax Assessment Act 1997 (Cth) on demand; Environmental Planning and Assessment Act 1979 (NSW) on supply.");
  }
  { /* right */
    const s = content("Is affordable housing a right?");
    const rows = [["International law", "ICESCR art 11(1) recognises a right to adequate housing. General Comment No 4 lists affordability as part of what makes housing adequate.", "accent1", fa.FaGlobe], ["Australian law", "No Act makes that right enforceable. The Housing Act 2001 (NSW) has objects, not rights: no one can sue for a home.", "accent2", fa.FaGavel], ["So what?", "Affordability is left to tax, planning, tenancy and spending decisions. Judge each one by whether it moves the figures.", "accent5", fa.FaQuestion]];
    for (let i = 0; i < rows.length; i++) {
      const r = rows[i], y = 1.5 + i * 1.7;
      card(s, 0.6, y, 12.1, 1.4, r[2]);
      s.addShape(pres.shapes.OVAL, { x: 0.9, y: y + 0.3, w: 0.8, h: 0.8, fill: { color: AC[r[2]] }, line: { color: AC[r[2]] }, objectName: "Icon disc" });
      s.addImage({ data: await icon(r[3]), x: 1.1, y: y + 0.5, w: 0.4, h: 0.4, altText: "" });
      T(s, r[0], { x: 2.0, y: y + 0.15, w: 2.8, h: 1.1, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: AC[r[2]], valign: "middle" });
      T(s, r[1], { x: 4.9, y: y + 0.15, w: 7.5, h: 1.1, fontSize: 17, valign: "middle" });
    }
  }

  /* ------------------------------------------------------------ B buyers */
  section("2 Helping buyers");
  await divider("Helping buyers", "Grants, guarantees and forty years of argument about tax", fa.FaHandHoldingUsd);
  await notes("Helping buyers", [["Governments help buyers directly.", "First home buyers can get stamp duty relief, a grant, a deposit guarantee or shared equity from the NSW and Commonwealth governments."], ["Help can end up in the price.", "These schemes mostly add to what buyers can bid, so economists find that much of the help is capitalised into higher prices."], ["Tax law rewards investors.", "Negative gearing and the capital gains tax discount together reward people who borrow heavily to buy property that rises in value."], ["The 2026 reform limits those rewards.", "From 1 July 2027 both are limited for established homes, although property that investors already hold is grandfathered."], ["Not everyone gains.", "First home buyers face less competition from investors, but renters and people waiting for social housing gain nothing directly."]], [["Negative gearing", "deducting a rental loss from other income"], ["Capitalised", "a subsidy that ends up in the price"], ["Grandfathered", "old rules continue for what is already owned"]], ["Tax Reform No. 1 Act 2026 (Cth)", "Duties Act 1997 (NSW)", "Help to Buy Act 2024 (Cth)"], "accent2");
  { /* four schemes */
    const s = content("Four schemes for first home buyers");
    stats(s, [["$0 duty", "NSW stamp duty exemption on homes up to $800,000; concession to $1 million. Duties Act 1997 (NSW)", "accent1", 30], ["$10,000", "NSW First Home Owner Grant, new homes only. First Home Owner Grant (New Homes) Act 2000 (NSW)", "accent2", 30], ["5% deposit", "First Home Guarantee, open to all first home buyers from 1 October 2025; Sydney price cap $1.5 million. Housing Australia Act 2018 (Cth)", "accent3", 30], ["40% share", "Help to Buy: the Commonwealth takes up to 40% of a new home, 30% of an existing one. Help to Buy Act 2024 (Cth)", "accent4", 30]], 1.5, 2.3, 2);
    source(s, "Thresholds as at late 2025: check before quoting. Which scheme adds to supply? Which only adds to what buyers can bid?");
  }
  { /* what changed */
    const s = content("What changed since the old slides");
    s.addTable([[th("Then (2021 to 2023 slides)"), th("Now (2026)")],
      ["Stamp duty exemption to $650,000; concession to $800,000", "Exemption to $800,000; concession to $1 million, from 1 July 2023"],
      ["First Home Buyer Choice: pay an annual property tax instead of stamp duty (from January 2023)", "Closed to new buyers on 1 July 2023. People who opted in keep paying the tax until they sell"],
      ["First Home Guarantee with income caps and a $900,000 Sydney cap", "No income caps; Sydney cap $1.5 million, from 1 October 2025"],
      ["No Commonwealth shared equity scheme", "Help to Buy Act 2024 (Cth)"],
      ["Negative gearing and the 50% capital gains discount untouched", "Limited for established homes from 1 July 2027 (next slides)"]],
      tableOpts({ y: 1.5, colW: [6.05, 6.05], rowH: 0.75 }));
    source(s, "Revenue NSW; Property Tax (First Home Buyer Choice) Act 2022 (NSW) as amended in 2023; Housing Australia Act 2018 (Cth).");
  }
  { /* do they help */
    const s = content("Does help for buyers help?");
    await col(s, 0.6, 1.5, 5.9, 3.2, "accent6", "Strengths", ["Popular, quick to announce and simple to claim", "A smaller deposit gets a buyer in years sooner", "The grant is tied to new homes, so it nudges supply"], fa.FaThumbsUp, 16);
    await col(s, 6.8, 1.5, 5.9, 3.2, "accent2", "Limits", ["Largely capitalised into prices: Grattan Institute, Productivity Commission, Reserve Bank", "The exemption stops at $800,000; Sydney's median house is $1.76 million", "None of it reaches renters"], fa.FaThumbsDown, 16);
    card(s, 0.6, 5.0, 12.1, 1.4, "accent5");
    T(s, [{ text: "Mei and Tom ", options: { bold: true, color: C.accent5 } }, { text: "rent in Marrickville for $780 a week and want a $950,000 unit. The guarantee cuts their deposit to 5% ($47,500). They get a stamp duty concession, not the exemption. An investor who already owns three units is bidding against them.", options: {} }], { x: 0.9, y: 5.1, w: 11.5, h: 1.2, fontSize: 15, valign: "middle" });
  }
  { /* timeline */
    const s = content("Tax law: forty years of argument");
    const items = [["1985", "Quarantined", "The Hawke Government stops rental losses being deducted from wages"], ["1987", "Restored", "Negative gearing returns after two years"], ["1999", "CGT discount", "Only half of a capital gain is taxed"], ["2019", "Reform rejected", "Labor proposes limits and loses the election"], ["2026", "Tax Reform Act", "Limits for established homes from 1 July 2027"]];
    s.addShape(pres.shapes.LINE, { x: 1.2, y: 2.55, w: 10.9, h: 0, line: { color: C.accent1, width: 3 }, objectName: "Timeline" });
    items.forEach((it, i) => {
      const x = 0.6 + i * 2.46, key = i === 4 ? "accent2" : "accent1";
      s.addShape(pres.shapes.OVAL, { x: x + 0.8, y: 2.3, w: 0.5, h: 0.5, fill: { color: AC[key] }, line: { color: C.background1, width: 2 }, objectName: "Timeline dot" });
      T(s, it[0], { x, y: 1.5, w: 2.1, h: 0.6, fontFace: THEME.headFontFace, fontSize: 26, bold: true, color: AC[key], align: "center", valign: "middle" });
      card(s, x, 3.1, 2.1, 2.5, key);
      T(s, it[1], { x: x + 0.15, y: 3.25, w: 1.8, h: 0.5, fontSize: 16, bold: true, color: AC[key] });
      T(s, it[2], { x: x + 0.15, y: 3.8, w: 1.8, h: 1.7, fontSize: 15 });
    });
    T(s, "Notice: the problem was identified decades before the law changed. Reform waited for the politics.", { x: 0.6, y: 5.9, w: 12.1, h: 0.5, fontSize: 15, italic: true, color: C.accent5 });
    source(s, "Income Tax Assessment Act 1997 (Cth) s 8-1 (negative gearing) and Div 115 (capital gains discount).");
  }
  { /* 2026 reform table */
    const s = content("The 2026 tax reform");
    s.addTable([[th(""), th("Before"), th("From 1 July 2027")],
      [{ text: "Losses on an established rental home", options: { bold: true } }, "Deducted from any income, including wages", "Set only against property income"],
      [{ text: "Losses on a newly built rental home", options: { bold: true } }, "Deducted from any income", "No change: new builds keep full deductions"],
      [{ text: "Tax on a capital gain", options: { bold: true } }, "Half of the gain is taxed", "Gain indexed for inflation; 30% minimum tax on real gains"],
      [{ text: "A property held before 7:30 pm, 12 May 2026", options: { bold: true } }, "Negatively geared", "Grandfathered: the old rules continue"]],
      tableOpts({ y: 1.5, colW: [3.9, 4.0, 4.2], rowH: 0.7 }));
    card(s, 0.6, 5.2, 12.1, 1.2, "accent3");
    T(s, "Budget 12 May 2026 · Bill introduced 28 May · passed both houses 25 June with the Greens · assent 26 June 2026. Treasury modelling: about 75,000 homes move from investors to first home buyers over a decade, with about 35,000 fewer built.", { x: 0.9, y: 5.3, w: 11.5, h: 1.0, fontSize: 14, valign: "middle" });
    source(s, "Treasury Laws Amendment (Tax Reform No. 1) Act 2026 (Cth), amending the Income Tax Assessment Act 1997 (Cth).");
  }
  { /* who gains */
    const s = content("Who gains from the reform?");
    await col(s, 0.6, 1.5, 3.85, 4.9, "accent6", "Gain", ["First home buyers: less competition from investors for established homes", "Builders: new homes keep the full tax break"], fa.FaArrowUp);
    await col(s, 4.73, 1.5, 3.85, 4.9, "accent3", "Protected", ["Existing investors: everything held before 12 May 2026 is grandfathered", "Owner-occupiers: the main residence exemption, about $50 billion a year, is untouched"], fa.FaShieldAlt);
    await col(s, 8.85, 1.5, 3.85, 4.9, "accent2", "Gain nothing directly", ["Renters", "People waiting for social housing", "ACOSS: 'people with the least miss out again'"], fa.FaMinus);
    source(s, "National home values had fallen for seven months by October 2026, though higher interest rates were also at work (ABC News, 2 November 2026).");
  }

  /* ------------------------------------------------------------ C supply */
  section("3 Supply");
  await divider("Supply", "Parliament can rewrite the planning Act in a year. A home still takes years to build", fa.FaCity);
  await notes("Supply", [["Planning law controls supply.", "It decides what can be built, where it can be built, and who has the power to approve it."], ["Power has moved to the State.", "Since 2023 NSW has shifted planning decisions away from councils and towards the State in order to speed up housing."], ["An approval is not a home.", "The Housing Delivery Authority fast-tracks large projects, but a project still has to be financed and built after it is approved."], ["Supply is judged against targets.", "The National Housing Accord aims for 1.2 million homes by mid-2029, and completions so far are well behind the pace needed."], ["Governments mostly do not build.", "They change rules and tax incentives, such as those for build to rent, and then wait for the market to respond."]], [["Zoning", "rules on what may be built on land"], ["State significant", "decided by the State, not the council"], ["Build to rent", "apartments built to lease, with tax concessions"]], ["EP&A Act 1979 (NSW), amended 2025", "ANAO 2026: 307,635 of 420,000", "Build to Rent Act 2024 (Cth)"], "accent3");
  { /* pathways */
    const s = content("Planning law: who decides?");
    await col(s, 0.6, 1.5, 5.9, 4.0, "accent5", "Council pathway", ["Council or local planning panel decides", "Rezoning by the usual, slower process", "Neighbours notified; objections can trigger referral", "Local voice is strong; speed is not"], fa.FaLandmark);
    await col(s, 6.8, 1.5, 5.9, 4.0, "accent3", "Housing Delivery Authority", ["Authority recommends; the Minister declares", "Rezoning at the same time as assessment", "Council is notified and may comment", "Fast; local control is reduced"], fa.FaBolt);
    card(s, 0.6, 5.75, 12.1, 0.7, "accent1");
    T(s, "The 2025 reforms rewrote the objects of the 1979 Act to include housing supply, and wrote the Authority into the Act (Div 2.3A).", { x: 0.9, y: 5.75, w: 11.5, h: 0.7, fontSize: 14, valign: "middle" });
    source(s, "Environmental Planning and Assessment (Planning System Reforms) Act 2025 (NSW); Housing SEPP: 20–30% bonus where 10–15% is affordable housing.");
  }
  { /* HDA funnel */
    const s = content("Case study: approved is not built");
    const f = [["509", "proposals lodged with the Housing Delivery Authority", 12.1, "accent5"], ["26", "approved, about 4,700 homes", 8.4, "accent3"], ["11", "sites where building had started by October 2026", 5.2, "accent2"]];
    f.forEach((r, i) => {
      const y = 1.5 + i * 1.25, x = 0.6;
      s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w: r[2], h: 1.05, rectRadius: 0.08, fill: { color: TINT[r[3]] }, line: { color: TINT[r[3]] }, objectName: "Funnel bar" });
      T(s, r[0], { x: x + 0.3, y, w: 1.6, h: 1.05, fontFace: THEME.headFontFace, fontSize: 36, bold: true, color: AC[r[3]], valign: "middle" });
      T(s, r[1], { x: x + 2.0, y, w: r[2] - 2.2, h: 1.05, fontSize: 15, valign: "middle" });
    });
    T(s, bullets(["Set up in December 2024; Order No 12 (27 October 2026) declared 11 more projects with 4,000 or more potential homes", "32 declarations have been revoked", "Who competes? Future residents and developers want speed; councils and neighbours want a say"], 14), { x: 0.6, y: 5.3, w: 12.1, h: 1.2 });
    source(s, "Environmental Planning and Assessment Act 1979 (NSW) Div 2.3A; State Significant Development Declaration Order (No 12) 2026.");
  }
  { /* targets chart */
    const s = content("Targets and results");
    const chartOpts = (title, max) => ({ barDir: "col", chartColors: [HEX.accent5, HEX.accent2], showTitle: true, title, titleFontFace: "+mn-lt", titleFontSize: 14, titleColor: HEX.dk1, showValue: true, dataLabelPosition: "outEnd", dataLabelFontFace: "+mn-lt", dataLabelFontSize: 12, dataLabelColor: HEX.dk1, dataLabelFormatCode: "#,##0", catAxisLabelFontFace: "+mn-lt", catAxisLabelFontSize: 12, catAxisLabelColor: HEX.dk1, valAxisLabelFontFace: "+mn-lt", valAxisLabelFontSize: 12, valAxisLabelColor: HEX.accent5, valAxisLabelFormatCode: "#,##0", valGridLine: { color: "D9E2E4", size: 0.75 }, catGridLine: { style: "none" }, showLegend: true, legendPos: "b", legendFontFace: "+mn-lt", legendFontSize: 12, legendColor: HEX.dk1, valAxisMinVal: 0, valAxisMaxVal: max });
    s.addChart(pres.charts.BAR, [{ name: "Needed", labels: ["National, to March 2026"], values: [420000] }, { name: "Completed", labels: ["National, to March 2026"], values: [307635] }], Object.assign({ x: 0.6, y: 1.5, w: 4.2, h: 4.9 }, chartOpts("Accord homes", 500000)));
    s.addChart(pres.charts.BAR, [{ name: "Needed", labels: ["NSW, per year"], values: [88386] }, { name: "Completed", labels: ["NSW, per year"], values: [44700] }], Object.assign({ x: 4.9, y: 1.5, w: 4.2, h: 4.9 }, chartOpts("NSW homes a year", 100000)));
    card(s, 9.3, 1.5, 3.4, 4.9, "accent1");
    T(s, "Build to rent", { x: 9.55, y: 1.7, w: 2.9, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent1 });
    T(s, bullets(["Tax law used to add rentals: faster building deduction (2.5% to 4%), lower withholding tax (30% to 15%)", "Conditions: five-year leases, at least 10% affordable", "Governments mostly do not build: they change incentives and wait for the market"], 14), { x: 9.55, y: 2.3, w: 2.9, h: 4.0 });
    source(s, "National Housing Accord: 1.2 million homes by mid-2029, NSW share 377,000. ANAO (July 2026); NSW Department of Planning (October 2026); Build to Rent Act 2024 (Cth).");
  }

  /* ------------------------------------------------------------ D leasing */
  section("4 Leasing");
  await divider("Leasing", "Tenancy law controls how often rent rises, not how high", fa.FaFileSignature);
  await notes("Leasing", [["Renting is out of reach on a low income.", "Most low-income households rent in the private market, and almost none of the homes advertised there are affordable to them."], ["Renters now have more security.", "Since 19 May 2025 a landlord in NSW must give a valid reason before ending a lease, so no-grounds evictions have ended."], ["The law limits how often, not how much.", "Rent can rise only once every 12 months, but the law does not limit how much it can rise by."], ["Governments subsidise instead of regulating.", "Rather than control rents, governments help renters pay through Commonwealth Rent Assistance and NSW rent subsidies."], ["A subsidy does not add a home.", "Because Rent Assistance is indexed to inflation, it falls behind whenever rents rise faster than prices."]], [["No-grounds eviction", "ending a lease without a reason"], ["Rent Assistance", "a Commonwealth income supplement for renters"], ["Demand-side", "help that raises what a tenant can pay"]], ["Residential Tenancies Amendment Act 2024 (NSW)", "Anglicare 2026: 1 of 49,000", "NSW Government 2026: 45% to 84%"], "accent4");
  { /* Anglicare */
    const s = content("Renting on a low income");
    card(s, 0.6, 1.5, 5.2, 4.9, "accent4");
    T(s, "1 of 49,000", { x: 0.9, y: 1.75, w: 4.6, h: 1.2, fontFace: THEME.headFontFace, fontSize: 44, bold: true, color: C.accent4, valign: "middle" });
    T(s, "rental listings was affordable for a single person on JobSeeker", { x: 0.9, y: 3.0, w: 4.6, h: 0.9, fontSize: 17 });
    T(s, bullets(["A full-time nurse could afford 1.1% of 48,776 listings", "A worker on the minimum wage: 0.5%", "'Affordable' means rent of no more than 30% of income"], 14), { x: 0.9, y: 4.0, w: 4.6, h: 2.2 });
    await col(s, 6.1, 1.5, 6.6, 2.3, "accent1", "How the Snapshot works", ["Anglicare checks every listing advertised on one weekend against the budgets of people on income support and the minimum wage"], fa.FaSearch, 15);
    await col(s, 6.1, 4.1, 6.6, 2.3, "accent2", "Weigh the source", ["Non-legal: research by an advocacy body", "Strength: simple, repeatable, every listing. Limit: one weekend, by a campaigner"], fa.FaBalanceScale, 15);
    source(s, "Anglicare Australia, Rental Affordability Snapshot 2026.");
  }
  { /* tenancy reform */
    const s = content("What tenancy reform changed");
    s.addTable([[th(""), th("Before"), th("After (October 2024 and 19 May 2025)")],
      [{ text: "Ending a periodic lease", options: { bold: true } }, "No reason needed; 90 days' notice", "A valid reason with evidence"],
      [{ text: "End of a fixed term", options: { bold: true } }, "No reason needed; 30 days' notice", "A reason is needed; 60 or 90 days' notice"],
      [{ text: "Rent increases", options: { bold: true } }, "No single rule for every kind of lease", "Once every 12 months for all leases"],
      [{ text: "Pets", options: { bold: true } }, "Landlord's consent required", "Refusal only on permitted grounds"]],
      tableOpts({ y: 1.5, colW: [3.1, 4.3, 4.7], rowH: 0.62 }));
    stats(s, [["45%", "of leases once ended with no reason given", "accent5", 30], ["84%", "of tenancies ended at the renter's choice a year after the ban (NSW Government, May 2026: a government reporting on its own reform)", "accent6", 30]], 4.75, 1.65, 2);
    source(s, "Residential Tenancies Amendment Act 2024 (NSW), amending the Residential Tenancies Act 2010 (NSW). The law limits how often rent rises, not the amount.");
  }
  { /* rent assistance */
    const s = content("Rent assistance: two governments");
    await col(s, 0.6, 1.5, 5.9, 3.25, "accent1", "Commonwealth Rent Assistance", ["An income supplement paid by Services Australia on top of an income support payment", "For private and community housing renters", "Capped and indexed to inflation, not to rents"], fa.FaCoins, 15);
    await col(s, 6.8, 1.5, 5.9, 3.25, "accent3", "Homes NSW programs", ["Private Rental Subsidy: pays the gap between affordable and market rent, usually for up to about three years", "Rent Choice: for young people, veterans and people escaping violence", "Temporary Accommodation in a crisis"], fa.FaHandsHelping, 15);
    stats(s, [["27%", "rise above inflation over two Budgets (Grattan)", "accent6", 26], ["1.5×", "rents have grown this much faster than the maximum rate since 2001", "accent2", 26], ["2 in 3", "retirees who rent privately live in poverty", "accent4", 26]], 4.95, 1.5, 3);
    source(s, "Services Australia; Homes NSW; Grattan Institute in Sydney Morning Herald, 10 February 2025. A subsidy raises what a tenant can pay; it does not add a home.");
  }
  { /* NRAS to HAFF */
    const s = content("Affordable rentals: one scheme ends");
    const items = [["2008", "NRAS begins", "Incentives for rentals 20% below market, for ten years"], ["2014", "NRAS axed", "No new rounds; homes leave as their terms expire"], ["2023", "Future Fund Act", "Passed 14 September after seven months in the Senate"], ["June 2026", "NRAS ends", "The final 4,591 homes leave, more than 2,000 in NSW"], ["July 2026", "Audit", "1,432 of 40,000 Future Fund homes delivered"]];
    s.addShape(pres.shapes.LINE, { x: 1.2, y: 2.55, w: 10.9, h: 0, line: { color: C.accent4, width: 3 }, objectName: "Timeline" });
    items.forEach((it, i) => {
      const x = 0.6 + i * 2.46, key = i >= 3 ? "accent2" : "accent4";
      s.addShape(pres.shapes.OVAL, { x: x + 0.8, y: 2.3, w: 0.5, h: 0.5, fill: { color: AC[key] }, line: { color: C.background1, width: 2 }, objectName: "Timeline dot" });
      T(s, it[0], { x, y: 1.5, w: 2.1, h: 0.6, fontFace: THEME.headFontFace, fontSize: 22, bold: true, color: AC[key], align: "center", valign: "middle" });
      card(s, x, 3.1, 2.1, 2.5, key);
      T(s, it[1], { x: x + 0.15, y: 3.25, w: 1.8, h: 0.5, fontSize: 16, bold: true, color: AC[key] });
      T(s, it[2], { x: x + 0.15, y: 3.8, w: 1.8, h: 1.7, fontSize: 15 });
    });
    T(s, "About 36,000 NRAS rentals expired while the new Fund took years to produce homes.", { x: 0.6, y: 5.9, w: 12.1, h: 0.5, fontSize: 15, italic: true, color: C.accent5 });
    source(s, "National Rental Affordability Scheme; Housing Australia Future Fund Act 2023 (Cth); Australian National Audit Office (July 2026).");
  }

  /* ------------------------------------------------------------ E social housing */
  section("5 Social housing");
  await divider("Social housing", "The law says how a home is allocated. It does not say how many homes there must be", fa.FaBuilding);
  await notes("Social housing", [["Social housing is a safety net.", "It is rental housing provided by government or a regulated non-profit, with rent set below market and places given according to need."], ["It is a shrinking share.", "Social housing has fallen to about 4% of Australian homes, down from about 6% in 1996."], ["The law allocates but does not guarantee.", "It sets out how homes are allocated, not how many there must be, so no one can sue for a home."], ["The queue is at a record.", "At 30 September 2026 there were 72,232 households on the NSW Housing Register."], ["The Commonwealth's lever is money.", "Its Housing Australia Future Fund had delivered under 4% of its target of 40,000 homes by May 2026."]], [["Public housing", "owned by the State (Homes NSW)"], ["Community housing", "run by registered non-profits"], ["Housing Register", "the NSW waiting list"]], ["Housing Act 2001 (NSW)", "Housing Australia Future Fund Act 2023 (Cth)", "CPX26 v NSW [2026] FCA 352"], "accent5");
  { /* figures */
    const s = content("The safety net in six figures");
    stats(s, [["4%", "of Australian homes are social housing, down from about 6% in 1996", "accent5"], ["155,000", "social housing dwellings in NSW, about 100,000 of them public housing", "accent1", 32], ["72,232", "households on the NSW Housing Register at 30 September 2026, a record", "accent2", 32], ["14,155", "approved for priority housing", "accent4", 32], ["143,900", "NSW households with unmet need for social housing (Pawson, UNSW)", "accent3", 32], ["8,400", "public homes promised: Building Homes for NSW, $6.6 billion", "accent6", 32]], 1.5, 2.3, 3);
    source(s, "NSW Department of Communities and Justice (September 2026); Pawson, UNSW City Futures; Housing Act 2001 (NSW). Slide Set 7 covers social housing in depth.");
  }
  { /* HAFF */
    const s = content("The Future Fund, audited");
    card(s, 0.6, 1.5, 4.6, 4.9, "accent2");
    T(s, "Under 4%", { x: 0.9, y: 1.8, w: 4.0, h: 1.2, fontFace: THEME.headFontFace, fontSize: 48, bold: true, color: C.accent2, valign: "middle" });
    T(s, "of the target delivered in the first three years: 1,432 of 40,000 homes by May 2026", { x: 0.9, y: 3.1, w: 4.0, h: 1.3, fontSize: 17 });
    T(s, "Australian National Audit Office, July 2026", { x: 0.9, y: 5.6, w: 4.0, h: 0.5, fontSize: 12, italic: true, color: C.accent5 });
    await col(s, 5.5, 1.5, 7.2, 4.9, "accent1", "How the Fund works", ["The Commonwealth owns no public housing and cannot zone land. Its lever is money", "A $10 billion fund; at least $500 million of earnings is paid out each year", "Blocked in the Senate from February to September 2023; passed after $3 billion more was added for housing", "February 2025: about 800 homes contracted and none built", "Strength: lasting money that does not depend on each Budget. Limit: years to produce a home"], fa.FaPiggyBank, 16);
    source(s, "Housing Australia Future Fund Act 2023 (Cth); Housing Australia Act 2018 (Cth); Daily Telegraph (February 2025).");
  }

  /* ------------------------------------------------------------ F judging */
  section("6 Judging it");
  await divider("Judging it", "Non-legal responses, your verdict and the evidence to prove it", fa.FaBalanceScale);
  await notes("Judging it", [["Non-legal responses have limits.", "They measure the problem, propose solutions and pressure governments, but only Parliament can tax, zone and fund."], ["Judge against a criterion.", "Test each response for qualities such as responsiveness, resource efficiency, accessibility or the protection of rights."], ["Ask two questions each time.", "Does the response add homes or only change who gets them, and how long will it be until anyone moves in?"], ["Reform has helped some more than others.", "It has done most for buyers and for people who already rent, and least for people who have no home."], ["Build every paragraph the same way.", "Give a judgement, name a law, use a figure and then offer a counterpoint."]], [["Non-legal response", "action by NGOs, researchers and the media"], ["Criterion", "the test you judge effectiveness by"], ["LCMID", "legislation, cases, media, international, documents"]], ["Anglicare Australia", "CHIA NSW: $26 billion proposal", "Four Corners, 'Unaffordable' (2026)"], "accent6");
  { /* non-legal */
    const s = content("Non-legal responses");
    const items = [["Anglicare Australia", "Measures the problem every year with the Rental Affordability Snapshot", "accent4", fa.FaChartBar], ["CHIA NSW", "Proposes a $26 billion fund for 50,000 homes by 2050, and a 7.5% levy on short-stay rentals", "accent1", fa.FaBullhorn], ["ACOSS and Shelter NSW", "Speak for renters and people on the waiting list when reforms favour buyers", "accent2", fa.FaUsers], ["Grattan Institute", "Research showing buyer subsidies are capitalised into prices", "accent3", fa.FaUniversity], ["Four Corners", "'Unaffordable' (13 July 2026): investigative journalism that keeps the gap on the agenda", "accent5", fa.FaTv], ["The limit", "They can measure, propose and pressure. Only Parliament can tax, zone and fund", "accent6", fa.FaExclamation]];
    for (let i = 0; i < items.length; i++) {
      const it = items[i], c = i % 2, r = Math.floor(i / 2), x = 0.6 + c * 6.2, y = 1.5 + r * 1.68;
      card(s, x, y, 5.9, 1.45, it[2]);
      s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.4, w: 0.65, h: 0.65, fill: { color: AC[it[2]] }, line: { color: AC[it[2]] }, objectName: "Icon disc" });
      s.addImage({ data: await icon(it[3]), x: x + 0.42, y: y + 0.57, w: 0.31, h: 0.31, altText: "" });
      T(s, it[0], { x: x + 1.1, y: y + 0.12, w: 4.6, h: 0.42, fontSize: 16, bold: true, color: AC[it[2]], valign: "middle" });
      T(s, it[1], { x: x + 1.1, y: y + 0.55, w: 4.6, h: 0.82, fontSize: 15 });
    }
  }
  { /* verdict table */
    const s = content("Does it add homes, and how soon?");
    s.addTable([[th("Response"), th("Adds homes?"), th("Who gains"), th("How soon")],
      ["First home buyer schemes", "No (the grant: a little)", "The buyer who gets in", "At once"],
      ["2026 tax reform", "Steers investors to new builds", "First home buyers", "From 1 July 2027"],
      ["Planning reform and the Authority", "Yes, once built", "Future residents", "Years: 11 of 509 started"],
      ["Tenancy reform", "No", "Renters: security, not lower rent", "Since 19 May 2025"],
      ["Rent assistance", "No", "Low-income renters", "At once, but falls behind rents"],
      ["Future Fund and Building Homes for NSW", "Yes", "People on the register", "Years: under 4% delivered"]],
      tableOpts({ y: 1.5, colW: [3.9, 3.0, 2.8, 2.4], rowH: 0.62 }));
    card(s, 0.6, 6.3, 12.1, 0.5, "accent2");
    T(s, "A top response judges each measure against a criterion: resource efficiency, responsiveness, accessibility, protection of rights.", { x: 0.9, y: 6.3, w: 11.5, h: 0.5, fontSize: 14, valign: "middle" });
  }
  { /* activities */
    const s = content("Activities");
    const acts = [["1", "Define housing stress using the 30/40 rule, then quote two figures with their sources"], ["2", "Sort five causes of unaffordable shelter into demand and supply, naming the law involved in each"], ["3", "Complete a before and after table for the 2026 tax reform. Who gains and who gains nothing?"], ["4", "Use a target and a result to assess the National Housing Accord in one sentence"], ["5", "Watch Four Corners, 'Unaffordable' (13 July 2026). List the legal and non-legal responses it raises"], ["6", "Evaluate the effectiveness of legal and non-legal responses to housing affordability (one TEEACL paragraph)"]];
    acts.forEach((a, i) => {
      const c = i % 2, r = Math.floor(i / 2), x = 0.6 + c * 6.2, y = 1.5 + r * 1.68, key = ["accent1", "accent2", "accent3", "accent4", "accent5", "accent6"][i];
      card(s, x, y, 5.9, 1.45, key);
      s.addShape(pres.shapes.OVAL, { x: x + 0.25, y: y + 0.4, w: 0.65, h: 0.65, fill: { color: AC[key] }, line: { color: AC[key] }, objectName: "Activity number" });
      T(s, a[0], { x: x + 0.25, y: y + 0.4, w: 0.65, h: 0.65, fontSize: 20, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, a[1], { x: x + 1.1, y: y + 0.12, w: 4.6, h: 1.2, fontSize: 16, valign: "middle" });
    });
  }
  { /* evidence */
    const s = content("Evidence bank for affordability");
    const ev = [["Legislation", ["Tax Reform No. 1 Act 2026 (Cth)", "EP&A Act 1979 (NSW), as amended in 2025", "Housing Australia Future Fund Act 2023 (Cth)", "Residential Tenancies Amendment Act 2024 (NSW)"], "accent1"], ["Cases", ["CPX26 v NSW [2026] FCA 352: fair treatment, not a house", "Kelly v NSW LAHC [2026] NSWCATAP 214: subsidy cancelled, tenancy ended"], "accent2"], ["Media", ["Four Corners, 'Unaffordable' (13 July 2026)", "ABC News, prices fall for a seventh month (2 November 2026)"], "accent3"], ["International", ["ICESCR art 11(1)", "CESCR General Comment No 4"], "accent4"], ["Documents and reports", ["HILDA 2026: 11.2% in stress", "Anglicare 2026: 1 of 49,000", "ANAO 2026: 1,432 of 40,000"], "accent5"]];
    const xs = [0.6, 4.73, 8.85], w = 3.85;
    ev.forEach((e, i) => {
      const x = i < 3 ? xs[i] : (i === 3 ? 0.6 : 4.73), y = i < 3 ? 1.5 : 4.5, ww = i === 4 ? 7.97 : w, h = i < 3 ? 2.8 : 1.9;
      card(s, x, y, ww, h, e[2]);
      T(s, e[0], { x: x + 0.25, y: y + 0.15, w: ww - 0.5, h: 0.4, fontFace: THEME.headFontFace, fontSize: 17, bold: true, color: AC[e[2]] });
      T(s, bullets(e[1], 14), { x: x + 0.25, y: y + 0.6, w: ww - 0.5, h: h - 0.7 });
    });
    source(s, "Every record is in the class Evidence Finder, with a summary and a link to the source.");
  }
  { /* sources */
    const s = content("Sources");
    T(s, bullets(["Melbourne Institute, HILDA Statistical Report 2026", "Anglicare Australia, Rental Affordability Snapshot 2026", "Grattan Institute (2026), Sydney housing; and in Sydney Morning Herald, 10 February 2025", "Australian National Audit Office (July 2026), Housing Australia Future Fund and National Housing Accord", "NSW Department of Communities and Justice, Housing Register (30 September 2026)", "NSW Government (May 2026), outcomes of the end of no-grounds termination", "Revenue NSW, First Home Buyers Assistance Scheme and First Home Buyer Choice", "SSC Blackwattle Bay, Shelter booklet 4A: Affordability and social housing (2027 edition)"], 14), { x: 0.6, y: 1.5, w: 7.6, h: 5.0 });
    card(s, 8.5, 1.5, 4.2, 4.9, "accent1");
    T(s, "Check before you quote", { x: 8.8, y: 1.7, w: 3.6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent1 });
    T(s, "Prices, rents, thresholds and waiting lists change every quarter. This set states the position at 12 November 2026. Use the Evidence Finder for anything newer.", { x: 8.8, y: 2.35, w: 3.6, h: 3.5, fontSize: 15 });
  }

  await pres.writeFile({ fileName: OUT });
  await applyTheme(OUT, THEME);
  console.log("wrote", OUT);
})().catch((e) => { console.error(e); process.exit(1); });
