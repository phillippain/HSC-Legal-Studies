  section("Start here");
  await titleSlide("Slide Set 9: Discrimination", "Option: Shelter · Contemporary issues\n2027 edition, rebuilt December 2026. Law current at 12 November 2026.", fa.FaUserFriends);
  {
    const s = content("What the syllabus asks");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "Students learn about", ["Contemporary issues concerning shelter: discrimination", "Legal and non-legal responses to the issue", "How effective those responses are in achieving justice"], fa.FaBook);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "The big idea for this set", ["Four Acts say you cannot be refused a home for who you are", "Proving it is left to you", "So ask: does the law give the person a home, a remedy, or only a rule?"], fa.FaLightbulb);
    source(s, "NESA, Legal Studies Stage 6 Syllabus (2009), Option 5: Shelter, Part III.");
  }
  { const s = content("Where this set goes"); roadmap(s, [["The law", "What is prohibited, and on what grounds"], ["Enforcing it", "The complaint path and who uses it"], ["The gap", "What happens, compared with what is reported"], ["New challenges", "Rental technology and law reform"], ["Judging it", "Your verdict and the evidence to prove it"]]); }

  /* ---------------------------------------------------------------- 1 */
  section("1 The law");
  await divider("The law against discrimination", "State and Commonwealth Acts make it unlawful to refuse a person a home for who they are", fa.FaBook);
  await notes("The law", ["It is unlawful to refuse a person accommodation, offer it on worse terms, or evict them because of a protected attribute", "NSW and the Commonwealth both prohibit it. A person may use one law or the other, not both for the same act", "The Commonwealth Acts give effect to treaties, so this is international law made domestic", "The Acts work ground by ground. If your reason is not a listed ground, the law does not protect you", "Source of income and homelessness are not grounds, so refusing someone for being on Centrelink is lawful"], [["Protected attribute", "a ground such as race, sex, disability or age"], ["Accommodation", "includes renting, boarding and social housing"], ["Ground", "the listed reason the law covers"]], ["Anti-Discrimination Act 1977 (NSW)", "Racial Discrimination Act 1975 (Cth) s 12", "Disability Discrimination Act 1992 (Cth) s 25"], "accent1");
  {
    const s = content("What is unlawful");
    flow(s, ["Refusing a person accommodation", "Offering it on worse terms", "Evicting them", "Because of a protected attribute"], "accent1", 1.6, 2.0, false);
    card(s, 0.6, 3.95, 12.1, 2.45, "accent2");
    T(s, "Example", { x: 0.9, y: 4.1, w: 3, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent2 });
    T(s, "An agent who refuses an applicant because of an assistance dog is discriminating on the ground of disability. The Act treats this as disability discrimination.", { x: 0.9, y: 4.65, w: 11.5, h: 1.6, fontSize: 18 });
    source(s, "Disability Discrimination Act 1992 (Cth) ss 25, 54A.");
  }
  {
    const s = content("Two layers of protection");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "New South Wales", ["Anti-Discrimination Act 1977 (NSW)", "Grounds: race, sex, transgender status, marital or domestic status, disability, homosexuality and age", "Each ground applies to accommodation", "Under review by the NSW Law Reform Commission"], fa.FaMapMarkerAlt, 16);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent4", "Commonwealth", ["Racial Discrimination Act 1975 s 12", "Sex Discrimination Act 1984 s 23", "Disability Discrimination Act 1992 s 25", "Age Discrimination Act 2004 s 29", "Based on treaties: CERD, CEDAW and the CRPD"], fa.FaGlobe, 16);
    source(s, "A person may complain under State or Commonwealth law, but not both for the same act.");
  }
  {
    const s = content("The grounds, and what they leave out");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent6", "Covered", ["Race", "Sex", "Disability, including an assistance animal", "Age", "Marital or domestic status", "Transgender status and homosexuality (NSW)"], fa.FaCheck, 16);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "Not covered", ["Source of income: being refused for receiving Centrelink payments is lawful", "Homelessness or accommodation status", "Submissions to the NSW review have asked for new grounds, including these"], fa.FaTimes, 16);
    source(s, "Anti-Discrimination Act 1977 (NSW); NSW Law Reform Commission review (second consultation closed 2 October 2026).");
  }

  /* ---------------------------------------------------------------- 2 */
  section("2 Enforcing it");
  await divider("Enforcing the law", "No agency checks rental applications. The person refused must notice it, prove it and pursue it", fa.FaGavel);
  await notes("Enforcing it", ["Discrimination law is enforced by individual complaint, not by an inspector", "In NSW: a written complaint to Anti-Discrimination NSW within 12 months, then conciliation, then NCAT", "Commonwealth: a complaint to the Australian Human Rights Commission within 24 months, then the Federal Court", "The Commission can conciliate but cannot order anything. NCAT can award damages up to $100,000", "The person must do all this while still looking for somewhere to live"], [["Conciliation", "a guided meeting to reach agreement"], ["Complaint model", "the victim must start and prove the case"], ["Damages", "money ordered to make up for a wrong"]], ["Anti-Discrimination NSW, then NCAT", "Australian Human Rights Commission Act 1986 (Cth)", "Senthilkumaran v Gosan (No 2) [2023] NSWSC 442"], "accent2");
  {
    const s = content("A discrimination complaint in NSW");
    flow(s, ["An applicant is refused, or a tenant is evicted", "Written complaint to Anti-Discrimination NSW within 12 months", "Investigation and conciliation", "If unresolved, the complaint is referred to NCAT", "Order: damages, an apology or a change of practice"], "accent2");
    card(s, 0.6, 4.3, 12.1, 2.1, "accent5");
    T(s, "The Commonwealth path", { x: 0.9, y: 4.45, w: 6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent5 });
    T(s, "Complaint to the Australian Human Rights Commission within 24 months. Conciliation first; the Commission cannot order anything. Then the Federal Court, which can award damages but carries a risk of paying the other side's costs.", { x: 0.9, y: 5.0, w: 11.5, h: 1.3, fontSize: 16 });
    source(s, "Anti-Discrimination Act 1977 (NSW); Australian Human Rights Commission Act 1986 (Cth).");
  }
  await (async () => { const s = content("Case: Senthilkumaran v Gosan (No 2)"); await caseCard(s, "NCAT first", "The Supreme Court would not let Parliament's complaint scheme be bypassed", "What happened", ["A boarding house resident alleged racial discrimination", "He took the claim to the Supreme Court", "The Court held he had to use the statutory path: Anti-Discrimination NSW, then NCAT", "Strength: a specialist, low-cost path exists", "Limit: the person with the least resources must run it themselves, step by step"], "accent4", fa.FaGavel, "Senthilkumaran v Gosan (No 2) [2023] NSWSC 442."); })();
  await (async () => { const s = content("Case: CPX26 v New South Wales"); await caseCard(s, "Arguable", "A disability discrimination claim against the State as landlord", "What happened", ["A mother and child in social housing said the home did not suit their disabilities", "They used the Commonwealth path and went to the Federal Court", "The Court held the claim was arguable: a serious question to be tried", "It refused urgent rehousing orders and sent the parties to mediation", "Discrimination law reaches the State, but a court will not allocate scarce housing"], "accent1", fa.FaGavel, "CPX26 v State of New South Wales [2026] FCA 352; Disability Discrimination Act 1992 (Cth) ss 5, 6, 25."); })();

  /* ---------------------------------------------------------------- 3 */
  section("3 The gap");
  await divider("The gap", "The distance between what the law prohibits and what is ever reported", fa.FaArrowsAltH);
  await notes("The gap", ["Surveys show discrimination in renting is common", "Formal complaints are counted in hundreds", "An applicant is rarely told why they missed out, so proof is hard", "The groups most affected are Aboriginal and Torres Strait Islander renters and people with disability", "The gap between prohibition and enforcement is your main argument"], [["Under-reporting", "most incidents never become complaints"], ["Burden of proof", "who has to prove the case"], ["Prohibition", "a rule that says 'you must not'"]], ["AHURI 2023: 27% of renters", "AIHW 2022: 32% of Aboriginal renters", "AHRC 2023: 476 race complaints, all areas"], "accent3");
  {
    const s = content("How common is it?");
    barChart(s, "Renters who report discrimination (%)", ["All renters, when applying", "Aboriginal and Torres Strait Islander renters", "People with disability"], [27, 32, 21], { chartColors: [HEX.accent3], valAxisMaxVal: 40, dataLabelFormatCode: "0", valAxisLabelFormatCode: "0" });
    sidePanel(s, "Set it against complaints", ["The Australian Human Rights Commission received only 476 race complaints across all areas in 2023", "Five Acts prohibit discrimination in accommodation in NSW", "The rule is clear and the remedies are real, but everything depends on the victim acting"], "accent2");
    source(s, "AHURI (2023); Australian Institute of Health and Welfare (2022); Australian Bureau of Statistics (2021); Australian Human Rights Commission (2023).");
  }
  {
    const s = content("Why so few complaints?");
    await iconRows(s, [["No reason given", "An applicant is rarely told why they missed out", "accent2", fa.FaQuestion], ["Proof", "The person refused must prove the reason was a protected attribute", "accent4", fa.FaSearch], ["Time", "They are still looking for somewhere to live", "accent3", fa.FaClock], ["Cost and risk", "The Federal Court carries a risk of paying the other side's costs", "accent5", fa.FaCoins], ["No inspector", "No agency checks rental applications or agents' decisions", "accent1", fa.FaEyeSlash], ["A weak first step", "The Australian Human Rights Commission can conciliate but cannot make orders", "accent6", fa.FaHandshake]]);
  }

  /* ---------------------------------------------------------------- 4 */
  section("4 New challenges");
  await divider("New challenges", "Rental technology, and a 1977 Act under review", fa.FaLaptop);
  await notes("New challenges", ["Rental application platforms collect large amounts of personal data and score applicants", "A program can screen people out with no person deciding to discriminate", "The scoring methods are not disclosed, which makes proof even harder", "The NSW Law Reform Commission is reviewing the Anti-Discrimination Act 1977", "Law reform is slow: the technology has arrived before the law has changed"], [["Rental technology", "apps and platforms used to apply for a home"], ["Screening", "sorting applicants before a person looks"], ["Law reform", "changing the law to fit new conditions"]], ["AHURI Final Report 454 (2026)", "NSW Law Reform Commission review", "Anti-Discrimination Act 1977 (NSW)"], "accent4");
  await (async () => { const s = content("Screened out by software"); await caseCard(s, "50 fields", "of personal data collected by rental platforms, which score applicants by undisclosed methods", "Why it matters", ["Discrimination law was written for a person making a decision", "A platform can rank applicants so that some are never seen", "No one tells the applicant how they were scored", "Proof was already the hardest part of a complaint", "This is the law lagging behind technology: a responsiveness problem"], "accent4", fa.FaLaptop, "AHURI Final Report 454 (2026), rental technology and tenant data. The figure is 'about 50' data fields."); })();
  { const s = content("A 1977 Act under review"); timeline(s, [["1975", "Commonwealth", "Racial Discrimination Act, based on the CERD treaty"], ["1977", "NSW", "The Anti-Discrimination Act is passed"], ["1984 to 2004", "More grounds", "Sex, disability and age Acts follow, ground by ground"], ["2023", "Review begins", "Terms of reference given to the NSW Law Reform Commission on 19 June 2023"], ["2025 to 2026", "Consultation", "First paper on 20 May 2025; second consultation closed on 2 October 2026"]], "accent1", 3, "Submissions have asked for new grounds, including homelessness. The review was still under way in November 2026."); source(s, "NSW Law Reform Commission, review of the Anti-Discrimination Act 1977 (NSW)."); }

  /* ---------------------------------------------------------------- 5 */
  section("5 Judging it");
  await divider("Judging it", "Your verdict and the evidence to prove it", fa.FaBalanceScale);
  await notes("Judging it", ["The law states the right clearly, and the remedies are real", "Enforcement depends on the victim, so most discrimination is never tested", "The grounds leave out the people most often refused: those on income support or without a home", "Non-legal responses (research and submissions) expose the gap and drive the review", "Judge with a criterion, then give a law, a figure and a counterpoint"], [["Enforceability", "whether the rule can be made to work"], ["Accessibility", "whether people can actually use the remedy"], ["Equality", "treating people without unfair difference"]], ["Anti-Discrimination Act 1977 (NSW)", "AHURI 2023: 27% of renters", "Senthilkumaran v Gosan (No 2) [2023]"], "accent6");
  {
    const s = content("How effective is the law?");
    s.addTable([[th("Criterion"), th("Strength"), th("Limit")],
      [{ text: "Protection of rights", options: { bold: true } }, "Five Acts prohibit discrimination in accommodation", "Source of income and homelessness are not grounds"],
      [{ text: "Enforceability", options: { bold: true } }, "NCAT can award damages up to $100,000", "The Commission cannot order anything"],
      [{ text: "Accessibility", options: { bold: true } }, "Complaints are free to lodge and conciliation comes first", "The victim must notice, prove and pursue it"],
      [{ text: "Responsiveness", options: { bold: true } }, "The 1977 Act is under review", "Rental technology arrived before any reform"],
      [{ text: "Meeting society's needs", options: { bold: true } }, "Treaties made into domestic law", "27% of renters report it; complaints are in the hundreds"]],
      tableOpts({ y: 1.5, colW: [2.9, 4.6, 4.6], rowH: 0.72 }));
    source(s, "Write your verdict in one sentence: to what extent does the law protect people from discrimination when seeking shelter?");
  }
  { const s = content("Activities"); await iconRows(s, [[null, "List the grounds in the NSW Act, then name two reasons for refusal the law does not cover", "accent1"], [null, "Put the five steps of a NSW complaint in order and name the time limit", "accent2"], [null, "Compare the NSW and Commonwealth paths: who can make orders, and what does each risk?", "accent3"], [null, "Use two figures to show the gap between discrimination and complaints", "accent4"], [null, "Should homelessness be a protected ground? Give one argument each way", "accent5"], [null, "Evaluate the effectiveness of the law in protecting people from discrimination in shelter (one TEEACL paragraph)", "accent6"]]); }
  { const s = content("Evidence bank for discrimination"); evidenceBank(s, [["Legislation", ["Anti-Discrimination Act 1977 (NSW)", "Racial Discrimination Act 1975 (Cth) s 12", "Disability Discrimination Act 1992 (Cth) ss 25, 54A", "Sex (1984) and Age (2004) Discrimination Acts (Cth)"], "accent1"], ["Cases", ["Senthilkumaran v Gosan (No 2) [2023] NSWSC 442", "CPX26 v NSW [2026] FCA 352"], "accent2"], ["International", ["CERD, CEDAW and the CRPD: the treaties behind the Commonwealth Acts", "ICESCR art 11(1)"], "accent3"], ["Non-legal", ["AHURI research", "Submissions to the Law Reform Commission review"], "accent4"], ["Documents and reports", ["AHURI 2023: 27% of renters report discrimination", "AIHW 2022: 32% of Aboriginal and Torres Strait Islander renters", "AHURI Final Report 454 (2026): rental technology"], "accent5"]]); }
  sourcesSlide(["Anti-Discrimination Act 1977 (NSW)", "Racial Discrimination Act 1975, Sex Discrimination Act 1984, Disability Discrimination Act 1992 and Age Discrimination Act 2004 (Cth)", "AHURI (2023), discrimination in the rental market", "AHURI Final Report 454 (2026), rental technology and tenant data", "Australian Institute of Health and Welfare (2022); Australian Bureau of Statistics (2021)", "Australian Human Rights Commission, complaint statistics (2023)", "NSW Law Reform Commission, review of the Anti-Discrimination Act 1977", "SSC Blackwattle Bay, Shelter booklet 4B: Homelessness and discrimination (2027 edition)"], "The NSW review may produce a Bill in 2027. Check the Evidence Finder before you quote the grounds or the complaint path.");
