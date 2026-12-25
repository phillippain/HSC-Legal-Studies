  section("Start here");
  await titleSlide("Slide Set 8: Homelessness", "Option: Shelter · Contemporary issues\n2027 edition, rebuilt December 2026. Law current at 12 November 2026.", fa.FaCampground);
  {
    const s = content("What the syllabus asks");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent1", "Students learn about", ["Contemporary issues concerning shelter: homelessness", "Legal and non-legal responses to the issue", "How effective those responses are in achieving justice"], fa.FaBook);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "The big idea for this set", ["The person with the greatest need has the least legal protection", "For each response ask: does it give the person a home, a remedy, or only a rule to obey?"], fa.FaLightbulb);
    source(s, "NESA, Legal Studies Stage 6 Syllabus (2009), Option 5: Shelter, Part III.");
  }
  { const s = content("Where this set goes"); roadmap(s, [["The problem", "Defining, counting and explaining homelessness"], ["Moving people on", "Law about homeless people: public order powers"], ["Helping people", "Law for homeless people: strategies and services"], ["Non-legal responses", "Services, advocates and the media"], ["Judging it", "Your verdict and the evidence to prove it"]]); }

  /* ---------------------------------------------------------------- 1 */
  section("1 The problem");
  await divider("The problem", "Most homelessness is hidden. How you define it decides how much of it you see", fa.FaSearch);
  await notes("The problem", [["Homelessness is more than sleeping rough.", "The ABS counts five groups, including people in severely overcrowded homes, who are the largest group in NSW."], ["There is no right to be housed.", "No Australian Act defines homelessness or gives a person a legal right to a home."], ["Say what a figure counts.", "The Census is one night every five years and undercounts rough sleeping, while the Street Count sees only rough sleepers."], ["Structure decides how many.", "Structural causes, such as too few affordable homes and low incomes, decide how many people become homeless."], ["Triggers decide who.", "Personal triggers, such as family violence, illness or job loss, decide which people it happens to."]], [["Rough sleeping", "living on the street or in a tent or car"], ["Severe overcrowding", "a home needing four or more extra bedrooms"], ["Structural cause", "a cause in the system, not the person"]], ["ICESCR art 11(1)", "Census 2021: 122,494 homeless", "NSW Street Count 2026: 2,308"], "accent1");
  {
    const s = content("Five groups the Census counts");
    flow(s, ["Sleeping rough", "In supported accommodation for the homeless", "Staying temporarily with other households", "Living in boarding houses", "In severely overcrowded homes"], "accent1", 1.6, 2.1, false);
    stats(s, [["122,494", "people homeless in Australia on Census night 2021", "accent2", 30], ["35,011", "of them in NSW", "accent5", 30], ["14,640", "in severely overcrowded homes in NSW: the largest group", "accent3", 30], ["963", "sleeping rough in NSW on Census night", "accent4", 30]], 4.0, 2.35, 4);
    source(s, "Australian Bureau of Statistics, Census of Population and Housing 2021. The Census undercounts rough sleeping.");
  }
  {
    const s = content("Rough sleeping in NSW is rising");
    barChart(s, "People counted sleeping rough: NSW Street Count", ["2020", "2023", "2024", "2025", "2026"], [1319, 1623, 2037, 2192, 2308], { chartColors: [HEX.accent2], valAxisMaxVal: 2500 });
    sidePanel(s, "Read the chart", ["Up 75% since 2020, and a record in 2026", "Regional areas rose fastest in 2024", "The Street Count sees only rough sleepers, the smallest group", "The NSW Homelessness Strategy was released in August 2025; the count still rose 5% the next year"], "accent2");
    source(s, "Homes NSW, Street Count 2020 to 2026.");
  }
  {
    const s = content("Why people become homeless");
    await col(s, 0.6, 1.5, 5.6, 4.9, "accent5", "Structural causes", ["Shortage of social and affordable housing", "Rents rising faster than incomes", "Income support below the cost of renting", "Discrimination in the rental market", "Eligibility rules, such as visa status"], fa.FaCity);
    await col(s, 7.1, 1.5, 5.6, 4.9, "accent2", "Personal triggers", ["Family and domestic violence", "Relationship or family breakdown", "Mental or physical illness", "Job loss or debt", "Leaving care, hospital or prison"], fa.FaUser);
    source(s, "The trigger decides who; the structure decides how many. If the cause is structural, the response must add homes and income, not only services.");
  }
  {
    const s = content("Who is most at risk?");
    stats(s, [["27%", "of people seeking help gave family and domestic violence as the main reason, the most common (AIHW 2024–25)", "accent2"], ["7,325", "women aged 55 and over were homeless on Census night 2021, up from 5,234 in 2011", "accent4"], ["67,900", "clients of NSW homelessness services in 2023–24", "accent1"], ["350 a day", "requests for help went unmet nationally in 2024–25", "accent3", 32]], 1.5, 2.3, 2);
    source(s, "Australian Institute of Health and Welfare, Specialist Homelessness Services reports; ABS Census 2021.");
  }

  /* ---------------------------------------------------------------- 2 */
  section("2 Law about homeless people");
  await divider("Law about homeless people", "The law that reaches a rough sleeper fastest is the law that tells them to move", fa.FaShieldAlt);
  await notes("Law about homeless people", [["Public order law applies first.", "A person with no home lives in public space, so the law that governs them is the law about behaviour in public places."], ["Police can move people on.", "Under LEPRA s 197 police may direct a person to move on if they are obstructing, harassing or causing fear."], ["Parliament can act within days.", "In 2017 it passed the Sydney Public Reserves (Public Safety) Act to clear a camp of rough sleepers in Martin Place."], ["There is no duty to house.", "That Act lets officers remove people and property, but it contains no duty to offer accommodation first."], ["These laws move the problem.", "They are immediate and enforceable, but they shift rough sleepers elsewhere and do not solve homelessness."]], [["Move-on direction", "a police order to leave a public place"], ["Public order law", "rules about behaviour in public space"], ["Duty", "something the law requires a body to do"]], ["LEPRA 2002 (NSW) s 197", "Sydney Public Reserves (Public Safety) Act 2017 (NSW)", "Guardian Australia: Pari Nikau (2025)"], "accent2");
  {
    const s = content("Two public order laws");
    await col(s, 0.6, 1.5, 5.9, 4.9, "accent5", "Move-on directions", ["Law Enforcement (Powers and Responsibilities) Act 2002 (NSW) s 197", "Police may direct a person in a public place to move on if they are obstructing, harassing or causing fear", "It protects other people's use of public space"], fa.FaWalking, 16);
    await col(s, 6.8, 1.5, 5.9, 4.9, "accent2", "The Martin Place Act", ["Sydney Public Reserves (Public Safety) Act 2017 (NSW)", "Police and Crown Lands officers can direct a person to leave a CBD reserve and can remove property", "Failing to comply is an offence", "There is no duty to offer accommodation first"], fa.FaLandmark, 16);
    source(s, "Both laws are enforceable at once. Housing law is not.");
  }
  {
    const s = content("Martin Place, 2017");
    flow(s, ["A camp of rough sleepers grows in Martin Place", "The City of Sydney says it has no power to remove it", "Parliament passes a new Act within days", "The camp disperses before the Act starts", "Rough sleeping in the city rises again"], "accent2");
    card(s, 0.6, 4.3, 12.1, 2.1, "accent3");
    T(s, "Days", { x: 0.9, y: 4.45, w: 2.6, h: 1.8, fontFace: THEME.headFontFace, fontSize: 48, bold: true, color: C.accent3, valign: "middle" });
    T(s, "to pass a law to move people; years to build them a home. Parliament can act in a week when homelessness becomes visible and embarrassing. It chose a public order power, not a housing duty.", { x: 3.6, y: 4.45, w: 8.8, h: 1.8, fontSize: 17, valign: "middle" });
    source(s, "Sydney Public Reserves (Public Safety) Act 2017 (NSW).");
  }
  await (async () => { const s = content("Moved on every morning"); await caseCard(s, "Pari Nikau", "slept at Central Station after leaving hospital in 2025", "What his story shows", ["Police moved him on each morning", "As a New Zealand citizen he was shut out of most housing help", "A structural cause (visa eligibility) met a personal trigger (illness)", "The move-on power worked exactly as written, and he was still homeless", "A law made about homeless people, not for them"], "accent4", fa.FaUser, "Guardian Australia (8 August 2025); LEPRA 2002 (NSW) s 197."); })();

  /* ---------------------------------------------------------------- 3 */
  section("3 Law for homeless people");
  await divider("Law for homeless people", "Strategies, funded services and priority housing: help, but not a right", fa.FaHandsHelping);
  await notes("Law for homeless people", [["Governments fund and plan.", "They pay non-government services to provide crisis beds and support, and they set strategies and targets."], ["Help is not a right.", "None of this gives an individual a legal right to a bed or a home."], ["NSW has a strategy.", "The Homelessness Strategy 2025–2035 aims to make homelessness 'rare, brief and not repeated'."], ["A strategy is policy, not law.", "It cannot be enforced in court, and services cannot house people in homes that do not exist."], ["Leaving violence is easier than finding a home.", "A tenant escaping domestic violence can end a lease at once under s 105B, but the law does not give them somewhere to go."]], [["Housing First", "a home first, then support"], ["Priority housing", "a faster place on the register for urgent need"], ["Policy", "a government plan, not an enforceable law"]], ["NSW Homelessness Strategy 2025–2035", "Residential Tenancies Act 2010 (NSW) s 105B", "AIHW: 3.9% got long-term housing"], "accent3");
  {
    const s = content("What the law provides");
    await iconRows(s, [["A strategy", "NSW Homelessness Strategy 2025–2035 (August 2025): 'rare, brief and not repeated'", "accent1", fa.FaMap], ["Funded services", "A national agreement: about $400 million a year from the Commonwealth, matched by the states", "accent3", fa.FaCoins], ["Priority housing", "Urgent need goes ahead on the register under the Housing Act 2001 (NSW)", "accent5", fa.FaListOl], ["Leaving violence", "Residential Tenancies Act 2010 (NSW) s 105B: end a tenancy immediately, without penalty (since 28 February 2019)", "accent4", fa.FaDoorOpen], ["A Bill, not a law", "Human Rights Bill 2025 (NSW) includes a housing right. Sent to a committee in March 2026", "accent2", fa.FaFileAlt], ["What is missing", "No Act gives any person a right to be housed, or a body a duty to house them by a set time", "accent6", fa.FaTimes]]);
  }
  {
    const s = content("Do the services end homelessness?");
    barChart(s, "Clients who were homeless when support began, 2024–25", ["Homeless at the start", "Still homeless at the end"], [90400, 56400], { chartColors: [HEX.accent3], valAxisMaxVal: 100000 });
    sidePanel(s, "Read the chart", ["More than six in ten were still homeless when support ended", "Only 3.9% of people needing long-term housing received it", "About 350 requests a day went unmet", "Services cannot house people in homes that do not exist"], "accent3");
    source(s, "Australian Institute of Health and Welfare, Specialist Homelessness Services 2024–25.");
  }
  await (async () => { const s = content("A birth in a tent"); await caseCard(s, "Too late", "a system that recognised the need but did not act in time", "Sydney Morning Herald, 5 May 2026", ["A woman lived in a tent through her pregnancy and went into labour still homeless", "Homes NSW, emergency accommodation and welfare support all existed", "None reached her before the crisis", "The register then held more than 68,000 households", "With no enforceable right, no one had a duty to house her by a certain time", "The media, a non-legal response, made the failure public"], "accent2", fa.FaNewspaper, "Housing Act 2001 (NSW): objects, not rights; ICESCR art 11(1); Convention on the Rights of the Child art 27."); })();

  /* ---------------------------------------------------------------- 4 */
  section("4 Non-legal responses");
  await divider("Non-legal responses", "Charities run the beds, count the gaps and write the reform plans. They cannot pass a budget", fa.FaHeart);
  await notes("Non-legal responses", [["NGOs deliver most services.", "Non-government organisations run most refuges, outreach and support, mostly with government money."], ["They measure and campaign.", "They also collect data on the problem and campaign for governments to change law and policy."], ["The media adds pressure.", "Journalists turn the findings of services and researchers into public pressure on governments."], ["They reach people the law misses.", "Non-legal responses are fast, flexible and trusted, so they help people the legal system does not reach."], ["They treat the result, not the cause.", "They respond to the housing shortage after the event, and they have no legal power to change it."]], [["NGO", "a non-government organisation"], ["Advocacy", "campaigning to change law or policy"], ["Open letter", "a public letter meant to pressure a leader"]], ["Homelessness Australia and UNSW (2026)", "Right Help, Right Time (November 2026)", "Per Capita: 6,437 supportive homes"], "accent4");
  {
    const s = content("Five jobs non-legal responses do");
    await iconRows(s, [["Deliver", "Specialist services run refuges, outreach and support", "accent1", fa.FaBed], ["Measure", "Homelessness NSW analyses Street Count and waitlist data; Anglicare surveys rents", "accent3", fa.FaChartBar], ["Propose", "Per Capita: 6,437 supportive homes by 2033, returning $1.39 for each dollar", "accent5", fa.FaLightbulb], ["Campaign", "Right Help, Right Time: an open letter to the Premier, 4 November 2026", "accent4", fa.FaBullhorn], ["Expose", "The Guardian on Pari Nikau; the Herald on a birth in a tent", "accent2", fa.FaNewspaper], ["The limit", "Almost two in three services were turning away people they once would have helped (UNSW, October 2026)", "accent6", fa.FaExclamation]]);
  }
  {
    const s = content("Checking a campaign against the data");
    s.addTable([[th("Right Help, Right Time claims"), th("What it rests on"), th("Verdict")],
      ["Rough sleeping is up 75% in five years", "Street Count: 1,319 (2020) to 2,308 (2026)", { text: "Official count", options: { bold: true, color: C.accent6 } }],
      ["The priority waitlist has doubled", "Government data: 5,800 (June 2021) to 12,478 (March 2026)", { text: "Official count", options: { bold: true, color: C.accent6 } }],
      ["Nearly 700,000 people are at risk", "An economic model (696,442), not a headcount", { text: "A model", options: { bold: true, color: C.accent2 } }],
      ["$1 billion would avoid up to $2.1 billion in costs", "No costing was published", { text: "Not shown", options: { bold: true, color: C.accent2 } }]],
      tableOpts({ y: 1.5, colW: [4.6, 5.3, 2.2], rowH: 0.72 }));
    card(s, 0.6, 5.5, 12.1, 0.9, "accent4");
    T(s, "Launched at NSW Parliament on 4 November 2026 by Uniting, NCOSS, Mission Australia, Homelessness NSW and others, ahead of the 2027 State election. Its strongest claims rest on government figures.", { x: 0.9, y: 5.5, w: 11.5, h: 0.9, fontSize: 14, valign: "middle" });
    source(s, "Right Help, Right Time campaign (November 2026). A good response weighs its sources.");
  }

  /* ---------------------------------------------------------------- 5 */
  section("5 Judging it");
  await divider("Judging it", "Your verdict and the evidence to prove it", fa.FaBalanceScale);
  await notes("Judging it", [["The enforceable law does not house anyone.", "Move-on powers can be enforced at once, but they give a homeless person only a rule to obey."], ["The helpful responses are not enforceable.", "Strategies and funded services help, but the person in need cannot enforce them in court."], ["No one has a duty to act in time.", "Because there is no right to housing in Australian law, no body is required to house a person by a set time."], ["Non-legal responses fill gaps.", "They provide services and apply pressure, but they depend on government money to keep going."], ["Homelessness is where other failures end up.", "It is the result of failures in affordability and social housing, so it cannot be solved on its own."]], [["Enforceable", "a court can make someone comply"], ["Responsiveness", "how quickly the law reacts to a need"], ["Accessibility", "whether people can actually use the help"]], ["Sydney Public Reserves (Public Safety) Act 2017", "AIHW 2024–25: 56,400 of 90,400 still homeless", "SMH, a birth in a tent (2026)"], "accent6");
  {
    const s = content("A home, a remedy or a rule?");
    s.addTable([[th("Response"), th("What it gives"), th("Strength"), th("Limit")],
      ["Move-on powers and the 2017 Act", { text: "A rule to obey", options: { bold: true, color: C.accent2 } }, "Immediate and enforceable", "Moves the problem; no duty to house"],
      ["Homelessness Strategy 2025–2035", "A plan", "Prevention and Housing First", "Policy, not law; rough sleeping still rose"],
      ["Funded services", "Support, sometimes a bed", "Reach people quickly", "Six in ten still homeless at the end"],
      ["Section 105B (leaving violence)", "A way out of a lease", "No penalty, immediate", "Nowhere guaranteed to go"],
      ["NGOs and the media", "Pressure and proposals", "Fast, trusted, flexible", "No legal power; depend on funding"]],
      tableOpts({ y: 1.5, colW: [3.5, 2.6, 2.9, 3.1], rowH: 0.74 }));
    source(s, "Write your verdict in one sentence: to what extent does the law achieve justice for people who are homeless?");
  }
  { const s = content("Activities"); await iconRows(s, [[null, "Explain why the definition of homelessness includes far more than sleeping rough", "accent1"], [null, "Sort ten causes of homelessness into structural causes and personal triggers", "accent2"], [null, "Martin Place 2017: what did Parliament choose to do, and what did it choose not to do?", "accent3"], [null, "Use two AIHW figures to judge whether funded services end homelessness", "accent4"], [null, "Check one claim from an advocacy campaign against an official source", "accent5"], [null, "Evaluate the effectiveness of legal and non-legal responses to homelessness (one TEEACL paragraph)", "accent6"]]); }
  { const s = content("Evidence bank for homelessness"); evidenceBank(s, [["Legislation", ["LEPRA 2002 (NSW) s 197", "Sydney Public Reserves (Public Safety) Act 2017 (NSW)", "Residential Tenancies Act 2010 (NSW) s 105B", "Human Rights Bill 2025 (NSW): not yet law"], "accent1"], ["Media", ["Guardian Australia, Pari Nikau (8 August 2025)", "SMH, a birth in a tent (5 May 2026)", "SMH, services turning people away (28 October 2026)"], "accent2"], ["International", ["ICESCR art 11(1): adequate housing", "Convention on the Rights of the Child art 27"], "accent3"], ["Cases", ["CPX26 v NSW [2026] FCA 352"], "accent4"], ["Documents and reports", ["Census 2021: 122,494 homeless; 35,011 in NSW", "NSW Street Count: 1,319 (2020) to 2,308 (2026)", "AIHW 2024–25: about 350 unmet requests a day"], "accent5"]]); }
  sourcesSlide(["Australian Bureau of Statistics, Census of Population and Housing 2021", "Homes NSW, Street Count 2020 to 2026", "Australian Institute of Health and Welfare, Specialist Homelessness Services 2023–24 and 2024–25", "NSW Government, Homelessness Strategy 2025–2035 (August 2025)", "Homelessness Australia and UNSW (October 2026)", "Per Capita for Homelessness NSW (October 2026)", "Right Help, Right Time campaign (November 2026)", "Guardian Australia (8 August 2025); Sydney Morning Herald (5 May and 28 October 2026)", "SSC Blackwattle Bay, Shelter booklet 4B: Homelessness and discrimination (2027 edition)"], "Homelessness estimates from the 2026 Census were not available when this set was written. Check the Evidence Finder for newer counts.");
