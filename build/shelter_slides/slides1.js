  section("Start here");
  await titleSlide("Slide Set 1: The Nature of Shelter", "Option: Shelter · Part 1 of the syllabus\n2027 edition, rebuilt December 2026. Law current at 12 November 2026.", fa.FaDoorOpen);
  {
    const s = content("What the syllabus asks");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "Students learn about", ["The definition of 'shelter'", "The right to shelter", "The obligation to provide shelter", "Types of shelter"], fa.FaBook);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "The big idea for this set", ["The law protects tenure, not need", "The person with the most secure shelter has the most legal protection of it", "Watch for this idea in every part of the option"], fa.FaLightbulb);
    source(s, "NESA, Legal Studies Stage 6 Syllabus (2009), Option 5: Shelter, Part 1: The nature of shelter.");
  }
  { const s = content("Where this set goes"); roadmap(s, [["Definition", "What 'shelter' means, and why the definition matters"], ["The right", "Recognised in international law, not enforceable here"], ["The obligation", "What each level of government does"], ["Types", "The forms shelter takes and the law for each"], ["Judging it", "Your verdict and the evidence to prove it"]]); }

  /* ---------------------------------------------------------------- 1 */
  section("1 Definition of shelter");
  await divider("Definition of shelter", "More than a roof: a home a person can afford, is safe in, and can stay in", fa.FaHome);
  await notes("Definition of shelter", [["Shelter is more than a roof.", "It is protection from the elements and a place to live, and at its widest it means adequate housing."], ["No Australian Act defines it.", "The fullest definition is international: ICESCR article 11(1) and the UN committee's General Comment No 4."], ["Adequate housing has seven elements.", "They are security of tenure, services, affordability, habitability, accessibility, location and cultural adequacy."], ["The definition sets the test.", "If shelter is only a roof the law looks effective, but if it is adequate housing the law looks much weaker."], ["A house is a home and an asset.", "The law protects the asset precisely, while its protection of housing as shelter is newer and thinner."]], [["Adequate housing", "housing that meets the seven elements"], ["Tenure", "the legal basis on which a person occupies a home"], ["Security of tenure", "protection from being forced out unfairly"]], ["ICESCR art 11(1) (1966)", "CESCR General Comment No 4 (1991)", "ABS Census 2021: 122,494 homeless"], "accent1");
  {
    const s = content("Adequate housing: the seven elements");
    stats(s, [["1", "Security of tenure: legal protection from forced eviction", "accent1"], ["2", "Services: water, energy and sanitation", "accent2"], ["3", "Affordability: housing costs leave enough for other needs", "accent3"], ["4", "Habitability: safe, dry and with enough space", "accent4"], ["5", "Accessibility: usable by people with disability and other groups in need", "accent5"], ["6", "Location: near work, school and health care", "accent6"], ["7", "Cultural adequacy: respects cultural identity", "accent1"]], 1.5, 2.3, 4);
    card(s, 9.9, 4.1, 2.8, 2.3, "accent2");
    T(s, "Use it", { x: 10.15, y: 4.3, w: 2.3, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent2 });
    T(s, "These seven elements are ready-made criteria for judging any shelter law.", { x: 10.15, y: 4.85, w: 2.3, h: 1.4, fontSize: 15 });
    source(s, "UN Committee on Economic, Social and Cultural Rights, General Comment No 4 (1991), para 8.");
  }
  {
    const s = content("A home or an asset?");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "Housing as an asset", ["A house is the main way Australian households build wealth", "Registered title is indefeasible: Real Property Act 1900 (NSW) s 42", "The family home is free of capital gains tax", "Rising prices reward people who already own"], fa.FaCoins, 16);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "Housing as shelter", ["A house is also a place to live", "Protection of housing as shelter is newer and thinner", "Residential Tenancies Act 2010 (NSW), strengthened in 2024", "Rising prices lock out people who are seeking shelter"], fa.FaHome, 16);
    source(s, "Values are shifting: the 2026 Budget limited negative gearing for established homes bought after budget night, from 1 July 2027.");
  }
  await (async () => { const s = content("Example: the 'home owners' welfare state'"); await caseCard(s, "86%", "the gap between outright owners' and renters' disposable income once the income a home gives its owner is counted", "What the research shows", ["Standard income figures ignore living rent-free and untaxed capital gains", "On the standard measure the gap is 34%", "The family home is exempt from capital gains tax and from the Age Pension assets test", "Tax-free housing draws money into housing and lifts prices", "The law rewards people who already own a home"], "accent3", fa.FaChartBar, "Siminski and Wilkins, using HILDA data, reported by ABC News, 13 August 2025; Income Tax Assessment Act 1997 (Cth), main residence exemption."); })();

  /* ---------------------------------------------------------------- 2 */
  section("2 The right to shelter");
  await divider("The right to shelter", "Recognised in international law. Not enforceable in an Australian court", fa.FaGlobe);
  await notes("The right to shelter", [["Housing is a human right.", "International law recognises everyone's right to an adequate standard of living, including housing."], ["The UDHR declares the right.", "Article 25(1) of the Universal Declaration of Human Rights (1948) states it, but a declaration is not a binding treaty."], ["The ICESCR binds Australia.", "Australia ratified the Covenant in 1975, and article 11(1) commits it to progressive realisation of the right."], ["Australia is a dualist system.", "A treaty has no effect in an Australian court until Parliament puts it into an Act, and article 11 has not been enacted."], ["So the right is not justiciable.", "No person can ask an Australian court for a home, and UN committees can only recommend."]], [["Ratify", "to formally agree to be bound by a treaty"], ["Dualist system", "a treaty needs an Act before courts can apply it"], ["Justiciable", "able to be decided by a court"]], ["UDHR art 25(1) (1948)", "ICESCR arts 2(1), 11(1) (1966)", "Grootboom (2000), South Africa"], "accent2");
  { const s = content("How the right developed"); timeline(s, [["1948", "UDHR art 25", "Declares the right. Not binding"], ["1966", "ICESCR art 11", "A binding treaty, in force from 1976"], ["1975", "Australia ratifies", "Bound in international law"], ["1991", "Seven elements", "General Comment No 4 says what adequate housing means"], ["2026", "UN review", "Recommendations made to Australia on 17 February"]], "accent2", 5, "Notice: every step is international. Not one of them is an Australian Act."); source(s, "In 2026 the UN committee urged a rights-based national housing strategy, more social housing and a national Human Rights Act."); }
  {
    const s = content("Where the right stops");
    flow(s, ["The treaty is adopted (ICESCR, 1966)", "Australia ratifies it (1975)", "Parliament has not enacted article 11", "Courts cannot apply it", "No remedy for the person"], "accent2", 1.6, 2.2);
    card(s, 0.6, 4.15, 12.1, 2.25, "accent5");
    T(s, "The enforceability gap", { x: 0.9, y: 4.3, w: 6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent5 });
    T(s, "There is no right to housing in the Constitution, no national Human Rights Act and none in NSW. Australia has not ratified the Optional Protocol, so a person cannot complain to the UN committee either. Rights exist only in pieces: tenancy law, discrimination law and housing policy.", { x: 0.9, y: 4.85, w: 11.5, h: 1.45, fontSize: 16 });
    source(s, "The chain breaks at step 3. The ACT will recognise a right to housing from January 2027, but with no new complaint mechanism.");
  }
  await (async () => { const s = content("Case: Grootboom, a right a court can enforce"); await caseCard(s, "s 26", "of South Africa's Constitution gives everyone a right of access to adequate housing that a court can apply", "What happened", ["Irene Grootboom and about 900 others were evicted and living on a sports field", "Constitutional Court (2000): the housing programme was unreasonable because it did nothing for people in desperate need", "The court did not order a house for each person", "Contrast: in Tanudjaja v Canada (2014) a right-to-housing claim was struck out as not justiciable", "The gap in Australia is a choice of legal design"], "accent4", fa.FaGavel, "Government of the Republic of South Africa v Grootboom (2000), Constitutional Court of South Africa; Tanudjaja v Canada (Attorney General) 2014 ONCA 852."); })();

  /* ---------------------------------------------------------------- 3 */
  section("3 The obligation to provide shelter");
  await divider("The obligation to provide shelter", "Two levels of government share the job. Neither has a legal duty a person can enforce", fa.FaLandmark);
  await notes("The obligation", [["Responsibility is shared.", "The Constitution gives the Commonwealth no power over housing, so housing is a residual power of the states."], ["The Commonwealth holds the money.", "It uses its tax and social security powers and gives the states tied grants under section 96."], ["NSW makes most of the law.", "The State is responsible for tenancy, planning, strata, conveyancing and public housing."], ["The obligation is political, not legal.", "Governments set targets and create funds, but none of these is a duty that a person can enforce."], ["Accountability is non-legal.", "A missed target has no legal consequence, so pressure comes from audits, the media and elections."]], [["Residual power", "a power left with the states"], ["Tied grant", "Commonwealth money given on conditions (s 96)"], ["Target", "a goal a government sets for itself, not a duty"]], ["Constitution ss 51, 96", "Housing Act 2001 (NSW)", "HAFF Act 2023 (Cth); ANAO 2026"], "accent3");
  {
    const s = content("Who does what");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent4", "Commonwealth", ["Tax settings: negative gearing and capital gains tax", "Commonwealth Rent Assistance", "Deposit schemes for first home buyers", "Housing Australia Future Fund", "Funding to the states (s 96)"], fa.FaGlobe, 16);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent1", "New South Wales", ["Residential tenancy law", "Planning and development law", "Public housing and Homes NSW", "Strata, conveyancing and land titles", "Stamp duty and its concessions"], fa.FaMapMarkerAlt, 16);
    source(s, "Shared: national agreements, the National Housing Accord and homelessness funding. Split responsibility lets each level blame the other.");
  }
  {
    const s = content("Is the obligation being met?");
    barChart(s, "National Housing Accord: homes to March 2026", ["Completed", "Needed to be on track"], [307635, 420000], { chartColors: [HEX.accent3], valAxisMaxVal: 500000 });
    sidePanel(s, "Targets, not duties", ["The Accord's target is 1.2 million homes in five years from 1 July 2024", "The Accord is an agreement, not a law", "The Housing Act 2001 (NSW) states objects, not rights", "No one can sue because a target was missed"], "accent2");
    source(s, "National Housing Accord figures to March 2026: 307,635 completed against about 420,000 needed to be on track.");
  }
  await (async () => { const s = content("Example: targets without duties"); await caseCard(s, "1,432", "of a targeted 40,000 Housing Australia Future Fund homes had been delivered by May 2026: under 4%", "What it shows", ["The Housing Australia Future Fund Act 2023 (Cth) set up a fund whose returns pay for social and affordable homes", "The Australian National Audit Office, an independent auditor, reported the figure in July 2026", "No person on a waiting list has a legal claim because the target was missed", "The only consequence is scrutiny: an audit, media reporting and political pressure"], "accent2", fa.FaSearch, "Australian National Audit Office (July 2026); Housing Australia Future Fund Act 2023 (Cth)."); })();

  /* ---------------------------------------------------------------- 4 */
  section("4 Types of shelter");
  await divider("Types of shelter", "The kind of shelter you have decides how much the law protects it", fa.FaBuilding);
  await notes("Types of shelter", [["Shelter is classified by tenure.", "The main types are owning, renting privately, social housing, boarding, residential parks, aged care and squats."], ["Each type has its own Act.", "There is no single 'Shelter Act', so the type of shelter decides which law and which court or tribunal applies."], ["Owners have the strongest protection.", "A registered owner's title is indefeasible under section 42 of the Real Property Act 1900 (NSW)."], ["Tenants have substantial protection.", "The Residential Tenancies Act 2010 (NSW) has been stronger since no-grounds evictions ended on 19 May 2025."], ["Protection falls as need rises.", "Boarders and lodgers are outside the tenancy Act, and a person sleeping rough is covered by no shelter law at all."]], [["Indefeasibility", "registered title cannot be defeated by an earlier unregistered claim"], ["Tenant", "has a lease and exclusive possession"], ["Boarder or lodger", "pays to live there without exclusive possession"]], ["Real Property Act 1900 (NSW) s 42", "Residential Tenancies Act 2010 (NSW)", "Boarding Houses Act 2012 (NSW)"], "accent4");
  {
    const s = content("How Australians are housed");
    stats(s, [["31%", "of households own their home outright", "accent6"], ["35%", "own with a mortgage", "accent1"], ["31%", "rent, privately or in social housing", "accent2"]], 1.5, 2.3, 3);
    card(s, 0.6, 4.1, 12.1, 2.3, "accent5");
    T(s, "Why the type matters", { x: 0.9, y: 4.25, w: 6, h: 0.5, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent5 });
    T(s, "A person's type of shelter decides which law applies, which tribunal or court hears a dispute, and how secure they are. Two in three households hold the most protected kind of shelter.", { x: 0.9, y: 4.8, w: 11.5, h: 1.5, fontSize: 17 });
    source(s, "Australian Bureau of Statistics, Census 2021 (figures are approximate).");
  }
  {
    const s = content("Six ways to be housed, six laws");
    s.addTable([[th("Type of shelter"), th("Main law"), th("One feature")],
      [{ text: "Owner-occupied home", options: { bold: true } }, "Real Property Act 1900 (NSW)", "Registered title is indefeasible (s 42)"],
      [{ text: "Private rental", options: { bold: true } }, "Residential Tenancies Act 2010 (NSW)", "Lease and bond; ends only on stated grounds since 2025"],
      [{ text: "Social housing", options: { bold: true } }, "Housing Act 2001 (NSW) and the tenancy Act", "Rent set by income; long waiting list"],
      [{ text: "Boarding house", options: { bold: true } }, "Boarding Houses Act 2012 (NSW)", "Occupancy agreement, not a lease; registered premises only"],
      [{ text: "Residential park", options: { bold: true } }, "Residential (Land Lease) Communities Act 2013 (NSW)", "Own the home, rent the site"],
      [{ text: "Aged care", options: { bold: true } }, "Aged Care Act 2024 (Cth)", "Commonwealth-funded; Statement of Rights"]],
      tableOpts({ y: 1.5, colW: [2.9, 4.6, 4.6], rowH: 0.66 }));
    source(s, "Squats have no Act of their own: a person occupying land without permission is governed by trespass law.");
  }
  {
    const s = content("The tenure ladder");
    const rungs = [["Registered owner", "Real Property Act 1900 (NSW) s 42", "Near absolute", "accent6"], ["Strata owner", "Strata Schemes Management Act 2015 (NSW)", "Strong, plus by-laws", "accent1"], ["Tenant", "Residential Tenancies Act 2010 (NSW)", "Substantial", "accent3"], ["Boarder or lodger", "Boarding Houses Act 2012 (NSW), registered premises only", "Thin", "accent2"], ["Person sleeping rough", "Trespass and public space law", "None", "accent5"]];
    rungs.forEach((r, i) => {
      const y = 1.5 + i * 0.98, x = 0.6 + i * 0.45, w = 12.1 - i * 0.9;
      card(s, x, y, w, 0.84, r[3]);
      s.addShape(pres.shapes.OVAL, { x: x + 0.2, y: y + 0.15, w: 0.54, h: 0.54, fill: { color: AC[r[3]] }, line: { color: AC[r[3]] }, objectName: "Rung number" });
      T(s, String(i + 1), { x: x + 0.2, y: y + 0.15, w: 0.54, h: 0.54, fontSize: 17, bold: true, color: C.background1, align: "center", valign: "middle" });
      T(s, [{ text: r[0], options: { bold: true, color: AC[r[3]], fontSize: 17, breakLine: true } }, { text: r[1], options: { fontSize: 14 } }], { x: x + 0.95, y, w: w - 3.6, h: 0.84, valign: "middle" });
      T(s, r[2], { x: x + w - 2.6, y, w: 2.4, h: 0.84, fontSize: 16, bold: true, color: AC[r[3]], align: "right", valign: "middle" });
    });
    source(s, "The higher the rung, the stronger the legal protection. The law protects tenure, not need.");
  }
  {
    const s = content("Four people, four levels of protection");
    flow(s, ["Lin owns her unit. Her registered title cannot be defeated by an earlier unregistered claim", "Sam rents a flat. Since 19 May 2025 his landlord needs a ground set out in the Act to end the lease", "Jo pays weekly for a room where the owner also lives. Jo is a lodger, outside the tenancy Act", "Kai sleeps in a park. No shelter law protects Kai; move-on and trespass laws apply"], "accent4", 1.6, 2.75, false);
    card(s, 0.6, 4.65, 12.1, 1.75, "accent2");
    T(s, "What this shows", { x: 0.9, y: 4.78, w: 6, h: 0.45, fontFace: THEME.headFontFace, fontSize: 20, bold: true, color: C.accent2 });
    T(s, "The four people need shelter equally, but the law gives them very different protection because each holds a different kind of tenure. Kai has the greatest need and no protection at all.", { x: 0.9, y: 5.28, w: 11.5, h: 1.05, fontSize: 16 });
    source(s, "Real Property Act 1900 (NSW); Residential Tenancies Act 2010 (NSW); Boarding Houses Act 2012 (NSW).");
  }

  /* ---------------------------------------------------------------- 5 */
  section("5 Judging it");
  await divider("Judging it", "Your verdict and the evidence to prove it", fa.FaBalanceScale);
  await notes("Judging it", [["The right exists only on paper.", "Australia accepted the right to housing in international law but has never made it enforceable at home."], ["This is a choice, not a necessity.", "Grootboom shows that a country can let a court test its government's housing programme."], ["There is a counter-argument.", "Tanudjaja shows the view that housing policy involves budgets that elected governments should control."], ["Protection follows tenure.", "The people with the greatest need have the least legal protection, which limits how far the law achieves justice."], ["Build every paragraph the same way.", "Judge the law against a criterion, then give a law, a figure and a counterpoint."]], [["Enforceability", "whether the rule can be made to work"], ["Equality", "treating people without unfair difference"], ["Non-legal response", "action outside the law, such as an audit or the media"]], ["ICESCR art 11(1)", "Grootboom; Tanudjaja", "ANAO: 1,432 of 40,000 homes"], "accent6");
  {
    const s = content("How effective is the law?");
    s.addTable([[th("Criterion"), th("Strength"), th("Limit")],
      [{ text: "Protection of rights", options: { bold: true } }, "Australia ratified the ICESCR in 1975", "Article 11 has never been enacted"],
      [{ text: "Enforceability", options: { bold: true } }, "Owners and tenants can enforce their rights", "No one can ask a court for a home"],
      [{ text: "Equality", options: { bold: true } }, "Tenants' protection grew in 2024 and 2025", "Lodgers and people sleeping rough are left out"],
      [{ text: "Resource efficiency", options: { bold: true } }, "Governments fund housing through s 96 grants and the HAFF", "1,432 of 40,000 HAFF homes by May 2026"],
      [{ text: "Meeting society's needs", options: { bold: true } }, "Two in three households own their home", "122,494 people were homeless at the 2021 Census"]],
      tableOpts({ y: 1.5, colW: [2.9, 4.6, 4.6], rowH: 0.72 }));
    source(s, "Write your verdict in one sentence: to what extent does Australian law provide a right to shelter?");
  }
  {
    const s = content("Worked example: Amira");
    card(s, 0.6, 1.5, 12.1, 1.15, "accent5");
    T(s, "Amira, 19, paid weekly for a room in a share house where the owner also lived. The owner sold the house and gave her five days to leave. She is now staying on a friend's couch.", { x: 0.9, y: 1.5, w: 11.5, h: 1.15, fontSize: 16, valign: "middle" });
    s.addTable([[th("Question"), th("Answer")],
      [{ text: "What type of shelter did she have?", options: { bold: true } }, "A room as a lodger. She had no lease and no exclusive possession"],
      [{ text: "Which law applied?", options: { bold: true } }, "Not the Residential Tenancies Act 2010 (NSW). Only her agreement with the owner"],
      [{ text: "Is she homeless now?", options: { bold: true } }, "Yes, under the ABS definition: no secure tenure and no control over the space"],
      [{ text: "Can she enforce a right to shelter?", options: { bold: true } }, "No. ICESCR article 11 is not part of Australian law"],
      [{ text: "Who has an obligation to help?", options: { bold: true } }, "NSW through Homes NSW and homelessness services; the Commonwealth through income support"]],
      tableOpts({ y: 2.85, colW: [4.2, 7.9], rowH: 0.58, fontSize: 14 }));
    source(s, "From Shelter booklet 1, Part 5. Now try the second scenario in your workbook: Dev and Priya.");
  }
  { const s = content("Activities"); await iconRows(s, [[null, "Define shelter in one sentence, then list the seven elements of adequate housing", "accent1"], [null, "Explain, using dualism, why a person cannot rely on ICESCR article 11 in a NSW court", "accent2"], [null, "Sort ten housing powers into Commonwealth and New South Wales", "accent3"], [null, "Rank Lin, Sam, Jo and Kai on the tenure ladder and name the law for each", "accent4"], [null, "Use Grootboom and Tanudjaja as the two sides of an argument about an enforceable right", "accent5"], [null, "Explain why the right to shelter is not provided for in Australian law (one TEEACL paragraph)", "accent6"]]); }
  { const s = content("Evidence bank for the nature of shelter"); evidenceBank(s, [["Legislation", ["Real Property Act 1900 (NSW) s 42", "Residential Tenancies Act 2010 (NSW)", "Housing Act 2001 (NSW)", "Housing Australia Future Fund Act 2023 (Cth)", "Constitution ss 51, 96"], "accent1"], ["Cases", ["Government of the Republic of South Africa v Grootboom (2000)", "Tanudjaja v Canada (Attorney General) 2014 ONCA 852"], "accent2"], ["International", ["UDHR art 25(1) (1948)", "ICESCR arts 2(1), 11(1) (1966)", "CESCR General Comment No 4 (1991)", "UN review of Australia (17 February 2026)"], "accent3"], ["Non-legal", ["ANAO audit; media reporting", "UN committee recommendations"], "accent4"], ["Documents and reports", ["ABS Census 2021: 122,494 people homeless", "ANAO (July 2026): 1,432 of 40,000 HAFF homes", "National Housing Accord: 307,635 homes to March 2026"], "accent5"]]); }
  sourcesSlide(["Universal Declaration of Human Rights (1948) art 25(1); International Covenant on Economic, Social and Cultural Rights (1966) arts 2(1), 11(1)", "UN Committee on Economic, Social and Cultural Rights, General Comment No 4 (1991)", "Real Property Act 1900, Residential Tenancies Act 2010, Boarding Houses Act 2012 and Housing Act 2001 (NSW)", "Housing Australia Future Fund Act 2023 (Cth); Australian National Audit Office (July 2026)", "Siminski and Wilkins, reported by ABC News (13 August 2025)", "Australian Bureau of Statistics, Census 2021", "Grootboom (2000); Tanudjaja v Canada (2014)", "SSC Blackwattle Bay, Shelter booklet 1: The nature of shelter (2027 edition)"], "Housing figures change every quarter. Check the Evidence Finder for the newest Accord, HAFF and waiting list numbers before you quote them.");
