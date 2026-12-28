# -*- coding: utf-8 -*-
# Human Rights 3C – Contemporary issue: child soldiers. A shorter, third issue.
VERSION = "v1 · 28 Dec 2026"
LAWDATE = "Law current at 28 December 2026"
BOOK = dict(n=6, code="3C", series="Booklet 6 of 6", header="HUMAN RIGHTS 3C · CHILD SOLDIERS", file="Human Rights 3C Child Soldiers",
            glance="Two questions, one argument",
            questions=["Who is a child soldier, and why does it happen?", "How effective are the responses?", "Can you answer it for marks?"],
            idea="<b>International courts can punish a commander years later; they cannot reach the child today.</b> This issue shows international law at its strongest (real convictions) and its weakest (armed groups that ignore it).",
            title="Child soldiers", strap="A third contemporary issue: children in armed conflict, the international response, and how well it protects them",
            care="This booklet deals with children in war. If anything in it affects you, talk to your teacher or the wellbeing team. Kids Helpline 1800 55 1800.",
            stamp=dict(top="NEW YORK", mids=["OPTIONAL", "25 MAY", "2000"], bot="PROTOCOL"), stamp2=("ROME STATUTE", "ART 8 · UNDER 15"))

def B(a): return ('?', a)

PARTS = []

# ------------------------------------------------------------------ PART 1
PARTS.append(dict(
 n=1, key='p1', title="The issue", colour="#1F6F8B", tint="#E4EEF5", icon="child",
 strap="Not only children with guns: cooks, porters, lookouts, messengers and children used for sex.",
 syl="contemporary issues concerning human rights: child soldiers", learnto="investigate a contemporary issue relating to human rights",
 li=["define a child soldier", "describe the scale and causes of the use of children in armed conflict"],
 ican=["define a child soldier using the Paris Principles", "give three roles children are used for", "quote the UN's verified figure with its year", "explain three reasons children are recruited"],
 terms=[("Child soldier", "Any person under 18 recruited or used by an armed force or armed group in any capacity, not only as a fighter."),
        ("Recruitment", "Enlisting a child, by force or 'voluntarily'. Under 15 it is a war crime."),
        ("Armed group", "A non-state force, such as a militia or rebel army. Not a government army."),
        ("Grave violations", "Six abuses of children in war that the UN monitors, including recruitment and use, killing and abduction."),
        ("Reintegration", "Helping a released child return to family, school and community."),
        ("Impunity", "When those responsible for a crime are never punished.")],
 recall=("From Booklets 1 and 2A: no notes", [
        ("Which court tries individuals for war crimes?", "Hint: Rome Statute", "The International Criminal Court."),
        ("What is the main weakness of the International Criminal Court?", "Hint: who makes arrests?", "It has no police: it depends on states to arrest suspects, and major powers are not members."),
        ("Which treaty sets out children's rights?", "Hint: 1989", "The Convention on the Rights of the Child.")]),
 subs=[
  dict(id="1.1", title="Who is a child soldier?",
   notes=dict(
     what="A child soldier is <b>anyone under 18</b> recruited or used by an armed force or group <b>in any role</b>: fighter, cook, porter, spy, messenger, or for sexual purposes.",
     law="The <b>Paris Principles (2007)</b> give this definition. <b>Convention on the Rights of the Child art 38</b> set the minimum age at 15; the <b>Optional Protocol (2000)</b> raised it to 18 for taking part in hostilities.",
     example="Girls are recruited too, often for forced marriage to fighters and domestic work. They are less likely to be counted or released.",
     why="A wide definition means every child taken by an armed group is a <b>victim with rights</b>, whether or not they ever carried a weapon."),
   visual=dict(kind="tree", title="What children are used for", root="Child soldiers",
     branches=[("Fighting", "Front-line combat, guarding checkpoints"), ("Support", "Cooks, porters, cleaners"), ("Intelligence", "Spies, lookouts, messengers"), ("Sexual exploitation", "Forced 'marriage' to fighters, especially girls")],
     note="Source: Paris Principles and Guidelines on Children Associated with Armed Forces or Armed Groups (2007)"),
   tasks=[("apply", "Define it", [
     ("q", "1. Define 'child soldier'.", 2, "A child soldier is any person under 18 who is recruited or used by an armed force or armed group in any capacity, including as a fighter, cook, porter, spy or for sexual purposes (Paris Principles, 2007)."),
     ("q", "2. Why does the definition include children who never fight?", 2, "Children used as porters, spies or 'wives' face the same dangers and abuse and lose the same rights to education, family and safety. A wide definition ensures they are released and supported too.")])]),
  dict(id="1.2", title="Scale and causes",
   notes=dict(
     what="Children are recruited in most of the world's conflicts, by <b>government forces and armed groups</b>. Many are abducted; others join to survive.",
     law="The UN Security Council monitors <b>six grave violations</b> against children in war (Resolution 1612, 2005). Each year the Secretary-General <b>names the parties responsible</b>.",
     example="The UN <b>verified 7,402 children</b> recruited and used in 2024, within a record <b>41,370 grave violations</b>. In 2025 it verified 38,558 violations affecting 24,174 children.",
     why="Verified cases are only those the UN could confirm. Older estimates of up to <b>300,000</b> child soldiers are often quoted but cannot be checked."),
   visual=dict(kind="flow", title="Why children are recruited",
     steps=["War, poverty and displacement leave children unprotected", "Schools close; families are separated", "Armed groups abduct children, or offer food and safety", "Children are cheap, obedient and easy to replace"],
     notehead="The cycle", note="A released child with no school or income may be recruited again, which is why reintegration matters as much as release."),
   tasks=[("apply", "Use the evidence", [
     ("q", "1. Why is the true number of child soldiers unknown?", 2, "The UN reports only cases it can verify, and access to conflict zones is dangerous and often blocked. Armed groups hide recruitment, and girls and children in support roles are under-counted."),
     ("table", "2. Complete the table of UN figures.", ["Measure", "Figure", "Year"], [
        ["Children verified as recruited and used", B("7,402"), B("2024")],
        ["Grave violations against children verified", B("41,370 (a record)"), B("2024")],
        ["Grave violations verified, and children affected", B("38,558 violations; 24,174 children"), B("2025")]], [50, 30, 20])])]),
 ]))

# ------------------------------------------------------------------ PART 2
PARTS.append(dict(
 n=2, key='p2', title="Responses and their effectiveness", colour="#2F7A6B", tint="#E3F1EE", icon="scales",
 strap="Treaties set 18 as the line, courts have jailed commanders, and children are still recruited every year.",
 syl="contemporary issues: evaluate the effectiveness of legal and non-legal responses", learnto="evaluate the effectiveness of legal and non-legal responses to a contemporary issue",
 li=["describe the legal and non-legal responses to the use of child soldiers", "evaluate their effectiveness"],
 ican=["name three international instruments and what each requires", "use Lubanga to judge the International Criminal Court", "describe Australia's law", "give one NGO and one media response and their limits"],
 terms=[("Optional Protocol (OPAC)", "The 2000 Optional Protocol to the Convention on the Rights of the Child on children in armed conflict. In force 2002."),
        ("War crime", "A serious breach of the laws of war. Conscripting, enlisting or using children under 15 is a war crime (Rome Statute art 8)."),
        ("Monitoring and reporting mechanism", "The UN system, set up in 2005, that verifies grave violations against children in conflict."),
        ("Action plan", "A signed agreement between the UN and an armed force or group to stop recruiting children and release those it holds."),
        ("Special Court for Sierra Leone", "A court created by the UN and Sierra Leone. It was the first to convict for recruiting child soldiers."),
        ("Non-state actor", "A group that is not a government. Treaties are made by states, so such groups are hard to bind.")],
 recall=("From Part 1: no notes", [
        ("At what age does the Optional Protocol draw the line for taking part in fighting?", "Hint: not 15", "18."),
        ("How many children did the UN verify as recruited and used in 2024?", "Hint: 7,…", "7,402."),
        ("Name two roles other than fighting.", "Hint: support, intelligence", "Any two of: cook, porter, spy, lookout, messenger, forced 'wife'.")]),
 subs=[
  dict(id="2.1", title="International law and the United Nations",
   notes=dict(
     what="Treaties prohibit recruiting children; the UN <b>monitors, names and negotiates</b> with the forces responsible.",
     law="<b>CROC art 38</b> (1989); <b>Optional Protocol</b> (adopted 25 May 2000, in force 2002; over 170 parties); <b>Rome Statute art 8</b>; ILO Convention 182 (1999); Security Council <b>Resolution 1612</b> (2005).",
     example="The UN signs <b>action plans</b> with armed forces and groups. In 2024, <b>16,482</b> children formerly with armed forces or groups received protection or reintegration support.",
     why="Being <b>named</b> each year pressures governments to act. But armed groups are not parties to treaties, and many ignore the UN."),
   visual=dict(kind="timeline", title="Drawing the line at 18",
     items=[("1989", "CROC art 38", "No recruitment under 15"), ("1998", "Rome Statute", "Under 15: a war crime"), ("2000", "Optional Protocol", "No under-18s in hostilities"), ("2005", "Resolution 1612", "UN monitoring begins"), ("2007", "Paris Principles", "Wide definition; release and reintegration")],
     notice="<b>Notice:</b> the standard has risen from 15 to 18 in treaties, but the war crime in the Rome Statute still stops at 15."),
   tasks=[("apply", "The international standard", [
     ("table", "1. What does each instrument require?", ["Instrument", "Requirement"], [
        ["Convention on the Rights of the Child art 38", B("States must not recruit children under 15 or let them take a direct part in hostilities")],
        ["Optional Protocol (2000)", B("No compulsory recruitment under 18; no under-18s in hostilities; armed groups must not recruit under-18s")],
        ["Rome Statute art 8", B("Conscripting, enlisting or using children under 15 is a war crime")]], [38, 62]),
     ("q", "2. Why is it hard to make armed groups comply with these treaties?", 3,
        "Treaties are agreements between states, so non-state armed groups have not consented to them and have no international standing to lose. They operate where governments have little control, and UN monitors often cannot reach them. Pressure works only where a group wants recognition or aid.")])]),
  dict(id="2.2", title="Courts and tribunals",
   notes=dict(
     what="International courts have <b>convicted commanders</b> for using child soldiers, making it an established war crime.",
     law="<b>Special Court for Sierra Leone</b>: Charles Taylor, former President of Liberia, 50 years (2012). <b>International Criminal Court</b>: <b><i>Prosecutor v Lubanga</i> (2012)</b>, 14 years; <i>Prosecutor v Ongwen</i> (2021), 25 years.",
     example="Thomas Lubanga led a militia in the Democratic Republic of the Congo that used children under 15 to fight in 2002–03. His was the <b>ICC's first conviction</b>.",
     why="Convictions end impunity for a few and <b>deter</b> others. But trials take years, reach only those who are arrested, and come long after the harm."),
   visual=dict(kind="split", title="International courts: strengths and limits",
     left=("Strengths", ["Using child soldiers is now a proven war crime", "Leaders, even a former president, have been jailed", "Victims take part and can receive reparations", "Sends a warning to other commanders"]),
     right=("Limits", ["Lubanga: arrested 2006, convicted 2012", "Only a handful of convictions in 20 years", "Joseph Kony, wanted since 2005, has never been arrested", "Major powers are not parties to the Rome Statute"]),
     mid="Courts punish after the fact; they do not remove a child from an armed group"),
   card=dict(kind="ANCHOR H16", title="Prosecutor v Thomas Lubanga Dyilo (ICC, 2012)", sub="The International Criminal Court's first verdict was about child soldiers",
     facts=["Lubanga led the Union of Congolese Patriots, a militia in the Ituri region of the Democratic Republic of the Congo",
            "In 2002–03 its armed wing enlisted and conscripted children under 15 and used them to fight",
            "He was surrendered to the Court in 2006",
            "On 14 March 2012 he was found guilty; in July 2012 he was sentenced to 14 years"],
     law="Rome Statute art 8(2)(e)(vii): conscripting, enlisting or using children under 15", finder="Prosecutor v Lubanga",
     stat=("14 years", "the Court's first conviction and sentence"),
     how_title="How this shows an international court at work",
     how="The case proved that recruiting children is a crime a commander can be <b>personally jailed</b> for, and victims were awarded reparations. It also took <b>six years</b> from arrest to verdict, and depended on the DRC choosing to hand him over.",
     turn="Does Lubanga show that international law is effective against the use of child soldiers?",
     ans="Partly. It shows the law can be enforced against an individual and creates a deterrent. But one conviction, ten years after the crimes, did not stop recruitment: the UN still verified 7,402 cases in 2024, and other accused such as Joseph Kony have never been arrested."),
   tasks=[("apply", "Judge the courts", [
     ("q", "1. HSC 2014 Q23: Compare the roles of international and domestic courts in protecting human rights. [7 marks] Write a plan using child soldiers.", 6,
        "Plan: International courts: prosecute the most serious crimes when a state cannot or will not; ICC, Lubanga (2012), 14 years; Special Court for Sierra Leone, Taylor (2012), 50 years. Limits: slow, few cases, need states to arrest (Kony). Domestic courts: apply national law with police to enforce it; Australia: Criminal Code (Cth) Div 268 makes using child soldiers a war crime, but there have been no such prosecutions here. Compare: international courts set the standard and punish leaders; domestic courts have the power to enforce but act only where the state is willing and able.")])]),
  dict(id="2.3", title="Australia, NGOs and the media",
   notes=dict(
     what="Australia has <b>enacted the international rules</b>. NGOs and UN agencies do the practical work of <b>release and reintegration</b>; the media builds public pressure.",
     law="Australia ratified the Optional Protocol in 2006. <b><i>Criminal Code Act 1995</i> (Cth) Div 268</b> makes using, conscripting or enlisting children a war crime. Defence Force members under 18 are not deployed to fight.",
     example="<b>'Kony 2012'</b>, a film by the NGO Invisible Children, was viewed about <b>100 million times in six days</b>. Kony has still never been arrested.",
     why="Non-legal responses <b>reach children directly</b> and raise awareness fast. But attention fades, funding is uncertain, and awareness does not arrest anyone."),
   visual=dict(kind="split", title="Non-legal responses to child soldiers",
     left=("What they do", ["UNICEF and NGOs negotiate releases and run reintegration programs", "War Child and others provide schooling and counselling", "Human Rights Watch documents recruitment", "Campaigns: Red Hand Day (12 February); 'Kony 2012'"]),
     right=("Their limits", ["No power over armed groups", "Depend on access and donations", "Viral attention is brief: 'Kony 2012'", "A released child may be recruited again"]),
     mid="Legal responses punish commanders; non-legal responses help children. Neither stops recruitment while the conflict continues"),
   card=dict(kind="ANCHOR H17", title="'Kony 2012' (Invisible Children)", sub="The fastest-spreading human rights campaign, and what it could not do",
     facts=["Joseph Kony led the Lord's Resistance Army, which abducted tens of thousands of children in Uganda and nearby states",
            "The International Criminal Court issued a warrant for him in 2005",
            "On 5 March 2012 the NGO Invisible Children released a 30-minute film calling for his arrest",
            "It was viewed about 100 million times within six days"],
     law="Rome Statute art 8; ICC arrest warrant (2005)", finder="Kony 2012 (Invisible Children)",
     stat=("100 million", "views in six days; no arrest"),
     how_title="How this shows the media and NGOs",
     how="The film made millions of people aware of child soldiers and of the ICC within a week. It was criticised for <b>oversimplifying</b>, attention collapsed within months, and Kony was <b>never arrested</b>. Awareness is not enforcement.",
     turn="What does 'Kony 2012' show about the effectiveness of the media in promoting and enforcing human rights?",
     ans="It shows the media, especially social media, is highly effective at promoting awareness quickly and at pressuring governments to say they will act. It also shows it is ineffective at enforcement: publicity cannot arrest a suspect, and public attention is short-lived."),
   tasks=[("apply", "Judge the non-legal response", [
     ("q", "1. HSC 2017 Q23: Evaluate the effectiveness of both legal and non-legal responses to ONE contemporary human rights issue. [8 marks] Write a plan using child soldiers.", 7,
        "Plan: Judgement: partly effective; strongest at setting standards and punishing a few, weakest at prevention. Legal: Optional Protocol 2000 (18); Rome Statute art 8; ICC Lubanga (2012), 14 years; Taylor, 50 years; UN monitoring and action plans (16,482 children supported in 2024). Limits: armed groups not bound; Kony never arrested; 7,402 children recruited in 2024. Non-legal: UNICEF and NGO release programs; 'Kony 2012', 100 million views. Limits: no power, short attention. Link: effective for individual children and individual commanders, not for ending the practice.")])]),
 ]))

# ------------------------------------------------------------------ PART 5
PART5 = dict(
 n=3, key='p5', title="Bringing it together", colour="#C8402F", tint="#FDE7E3", icon="pencil",
 strap="How much to write, a scenario, a model seven-mark answer, your evidence and six questions.",
 syl="themes and challenges: issues of compliance and non-compliance; the effectiveness of legal and non-legal measures in protecting human rights",
 learnto="evaluate the effectiveness of legal and non-legal responses to a contemporary issue",
 marks=[("2", "Define · Identify · Outline", "Two clear sentences. Say what it is, then give one example or source.", "About 40 words"),
        ("3–4", "Outline · Describe · How", "A point, an explanation and one piece of evidence with a date.", "About 80 to 100 words"),
        ("5–6", "Explain · Discuss", "Two developed points, each with evidence. Link them to the question.", "About 150 to 180 words"),
        ("7–8", "Evaluate · Assess · Analyse", "A judgement, two or three points with evidence, and a limit or counterpoint.", "About 220 to 250 words")],
 scenario=dict(
   worked_title="Worked example: Commander Rao",
   worked="Rao commands a rebel militia in the state of Moru, which is a party to the Rome Statute. His fighters took boys of 12 and 13 from a village and used them at checkpoints. Moru's government has no control of the region.",
   rows=[("Which crime has been committed?", "Conscripting and using children under 15 in hostilities: a war crime (Rome Statute art 8)."),
         ("Which court could try him, and why?", "The International Criminal Court: Moru is a party and is unable to prosecute (complementarity)."),
         ("What must happen before a trial?", "The Court issues a warrant, and a state must arrest and surrender him. The Court has no police."),
         ("Which case is the closest precedent?", "Prosecutor v Lubanga (2012): a militia leader sentenced to 14 years for the same crime."),
         ("What helps the boys now?", "Not the trial. UN agencies and NGOs negotiate their release and provide reintegration: schooling, counselling and family tracing.")],
   yours_title="Your turn: the state of Vesna",
   yours="Vesna's national army enlists 16-year-olds, with their parents' consent, and sends some to fight a border war. Vesna has ratified the Convention on the Rights of the Child but not the Optional Protocol, and is not a party to the Rome Statute.",
   yrows=[("Has Vesna breached CROC art 38?", "No. Article 38 sets the minimum at 15."),
          ("Would it breach the Optional Protocol?", "Yes, by sending under-18s into hostilities. But Vesna has not ratified it, so it is not bound."),
          ("Is this a war crime under the Rome Statute?", "No. The war crime covers children under 15, and Vesna is not a party in any case."),
          ("What international responses are available?", "The UN can verify and name Vesna in the Secretary-General's annual report and seek an action plan; NGOs and the media can publicise it."),
          ("Which theme does this illustrate?", "State sovereignty and compliance: a state is bound only by what it consents to, so it can lawfully do what most states have agreed is wrong.")]),
 writing=dict(
   question="HSC 2019 Q23: How effective are international responses in enforcing human rights? In your answer, refer to at least ONE contemporary issue. (7 marks)",
   model=[("T", "Topic", "International responses to the use of child soldiers are partly effective: they have set a clear standard and punished some commanders, but they have not stopped recruitment."),
          ("E", "Explain", "The Optional Protocol (2000) bars under-18s from hostilities, and the Rome Statute makes using children under 15 a war crime. The UN verifies violations and names the parties responsible each year."),
          ("E", "Evidence", "In <i>Prosecutor v Lubanga</i> (2012) the International Criminal Court sentenced a Congolese militia leader to 14 years, and the Special Court for Sierra Leone sentenced Charles Taylor to 50 years."),
          ("A", "Analysis", "These convictions show international law can be enforced against individuals and can deter. However, enforcement is slow and rare: Lubanga's trial took six years, and the UN still verified 7,402 children recruited and used in 2024. Armed groups are not parties to treaties and often ignore them."),
          ("C", "Counter", "Non-binding responses have sometimes achieved more for children directly: UN action plans and NGO programs supported 16,482 released children in 2024. Yet 'Kony 2012' reached 100 million viewers without producing an arrest."),
          ("L", "Link", "International responses are therefore effective at defining and punishing the crime, and largely ineffective at enforcing children's rights while conflicts continue.")],
   wedo="HSC 2020 Q23: To what extent has compliance with international human rights law been achieved by nations? (7 marks)",
   starters=[("T", "Compliance has been achieved only to a limited extent, because…", "…most states accept the rules in law but many parties to conflicts ignore them in practice."),
             ("E", "In law, more than 170 states have ratified…", "…the Optional Protocol (2000), which bars under-18s from hostilities, and Australia enacted it in Criminal Code Div 268."),
             ("E", "In practice, the UN verified…", "…7,402 children recruited and used in 2024 and a record 41,370 grave violations against children."),
             ("A", "This gap exists because…", "…non-state armed groups are not bound by treaties, the ICC depends on states to arrest suspects, and sovereignty limits access for monitors.")],
   youdo="HSC 2023 Q24: Evaluate the effectiveness of legal responses in protecting human rights. In your answer, refer to ONE contemporary issue. (7 marks)",
   bank=["CROC art 38; Optional Protocol 2000", "Rome Statute art 8", "<i>Prosecutor v Lubanga</i> (2012): 14 years", "Charles Taylor: 50 years", "Kony: warrant 2005, never arrested", "7,402 recruited (2024)", "<i>Criminal Code Act 1995</i> (Cth) Div 268"],
   youans="Sample: Legal responses to the use of child soldiers are effective to a limited extent. They have clearly defined the wrong: the Optional Protocol (2000) bars under-18s from hostilities and the Rome Statute art 8 makes using children under 15 a war crime, which Australia has enacted in the Criminal Code Act 1995 (Cth) Div 268. They have also been enforced against individuals: the International Criminal Court sentenced Thomas Lubanga to 14 years in 2012, and Charles Taylor received 50 years. However, legal responses protect few children. The UN verified 7,402 children recruited and used in 2024. Armed groups are not parties to treaties, the Court has no police, and Joseph Kony, wanted since 2005, has never been arrested. Trials also come years after the harm. Legal responses are therefore effective at setting standards and punishing some leaders, but ineffective at protecting children during conflict, where non-legal release and reintegration programs do more."),
 evidence=dict(
   L=["<i>Criminal Code Act 1995</i> (Cth) Div 268: using, conscripting or enlisting children", "Rome Statute (1998) art 8"],
   C=["<i>Prosecutor v Lubanga</i> (ICC, 14 March 2012): 14 years", "<i>Prosecutor v Ongwen</i> (ICC, 2021): 25 years", "<i>Prosecutor v Taylor</i> (Special Court for Sierra Leone, 2012): 50 years", "ICC arrest warrant for Joseph Kony (2005)"],
   M=["'Kony 2012' (Invisible Children, 5 March 2012)", "UN News, June 2025 and June 2026: annual reports on children and armed conflict"],
   I=["Convention on the Rights of the Child (1989) art 38", "Optional Protocol on children in armed conflict (2000)", "ILO Convention 182 (1999)", "Security Council Resolution 1612 (2005)", "Paris Principles (2007)"],
   D=["UN, 2024: 7,402 children recruited and used; 41,370 grave violations", "UN, 2025: 38,558 grave violations; 24,174 children affected", "16,482 children given protection or reintegration support in 2024"],
   nonlegal="UNICEF release and reintegration programs; War Child; Human Rights Watch; Invisible Children; Red Hand Day (12 February)",
   anchors="H16 Prosecutor v Lubanga · H17 'Kony 2012'"),
 mcq=[("Under the Paris Principles, a child soldier is", ["a person under 15 who carries a weapon", "any person under 18 recruited or used by an armed force or group in any capacity", "a person under 18 who volunteers for a national army", "any child living in a conflict zone"], 1),
      ("Which instrument makes conscripting or using children under 15 a war crime?", ["The Universal Declaration of Human Rights", "The Paris Principles", "The Rome Statute", "The Refugee Convention"], 2),
      ("In Prosecutor v Lubanga (2012), the International Criminal Court", ["ordered the DRC to pay compensation", "convicted a militia leader of enlisting and using children under 15", "found the DRC government guilty of genocide", "issued its first arrest warrant"], 1),
      ("Why is it difficult to enforce international law against armed groups that recruit children?", ["Recruiting children is legal in most states", "They are not parties to treaties and operate where states have little control", "The Security Council has never considered the issue", "Children cannot give evidence in court"], 1),
      ("'Kony 2012' is best described as an example of", ["an effective legal response", "a UN action plan", "a non-legal response that raised awareness but did not lead to enforcement", "a domestic court applying international law"], 2),
      ("Which Australian law makes using child soldiers a war crime?", ["Migration Act 1958 (Cth)", "Criminal Code Act 1995 (Cth)", "Modern Slavery Act 2018 (Cth)", "Defence Act 1903 (Cth)"], 1)])
