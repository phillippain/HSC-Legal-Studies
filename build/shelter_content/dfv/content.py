# -*- coding: utf-8 -*-
# Domestic and family violence and shelter: content for the site explainer (no booklet).
# Same shape as the booklet content files, so build_shelter_hubs.py can read it.
# Facts checked on 25 December 2026 against NSW Government (nsw.gov.au) tenancy pages, the NSW
# legislation site, the Tenants' Union factsheet (September 2026), AIHW Specialist homelessness
# services annual report 2024-25, Homes NSW and DSS program pages. Jo, Priya and Sam are invented.
VERSION = "v1 · 25 Dec 2026"
LAWDATE = "Law current at 25 December 2026"
HELP = ("<b>If this topic is close to home:</b> you can talk to your teacher, year adviser or school counsellor. "
        "1800RESPECT (1800 737 732) and Kids Helpline (1800 55 1800) are free and open all hours. In an emergency call 000.")

BOOK = dict(n=5, code="DFV", series="Shelter · contemporary issue", header="SHELTER · DOMESTIC AND FAMILY VIOLENCE",
            file="Shelter Domestic and Family Violence", title="Domestic and family violence",
            strap="Leaving a violent home: what tenancy law, housing policy and services do for the person who has to go",
            glance="Three questions about leaving",
            questions=["Can you end the lease?", "Where do you go?", "Can you argue it?"],
            idea="<b>Safety often depends on having somewhere else to live.</b> Tenancy law now makes it quick and free to leave a lease. "
                 "Ask the second question every time: does the law give that person anywhere to go?")

PARTS = []

PARTS.append(dict(
    n=1, key="p1", title="Ending a tenancy: s 105B and the 2025 reform", colour="#1B5E63", tint="#E3EFEF", icon="key",
    strap="A lease should never be the reason someone stays in a violent home.",
    syl="protection for tenants; law reform",
    learnto="explain how a tenant can leave or stay safely, and evaluate the 2025 reform",
    li=["outline how a <b>domestic violence termination notice</b> ends a tenancy",
        "explain what the <i>Residential Tenancies Amendment (Domestic Violence Reform) Act 2025</i> (NSW) changed",
        "evaluate how well tenancy law protects a tenant who leaves, and one who stays"],
    ican=["name the four kinds of evidence a tenant can attach",
          "explain who tells the co-tenants, and why that changed",
          "give two protections that follow the tenant after they leave",
          "use the 2019 to 2026 sequence as evidence of law reform"],
    terms=[("Domestic violence termination notice", "A notice a tenant gives the landlord or agent to end their tenancy at once, without penalty, because of domestic abuse."),
           ("Competent person", "A professional, such as a doctor, social worker or lawyer, who can sign a declaration that a tenant is a victim of domestic abuse."),
           ("Co-tenant", "Another person named on the same lease, who shares the rights and duties under it."),
           ("Break fee", "Money a tenant normally owes for ending a fixed-term lease early. It does not apply to a domestic violence termination."),
           ("Tenancy database", "A private list of tenants with a poor record, checked by agents when someone applies for a rental."),
           ("Exclusion condition", "A term of an apprehended violence order that bars a person from a named home."),
           ("Statutory review", "A check, required by an Act, of whether its provisions are working. It often leads to reform.")],
    subs=[
        dict(id="1.1", title="Leaving without penalty",
             notes=dict(
                 what="A tenant in circumstances of domestic abuse can end their tenancy <b>immediately</b>, with no notice period. "
                      "They give the landlord or agent a <b>domestic violence termination notice</b> with one piece of evidence attached.",
                 law="<i>Residential Tenancies Act 2010</i> (NSW) <b>s 105B</b>, in force since 28 February 2019. Evidence (s 105C): a certificate of conviction, "
                     "a family law injunction, a domestic violence order, or a declaration by a <b>competent person</b>.",
                 example="A tenant who has not gone to the police can ask a GP or social worker to sign a declaration. The Tribunal cannot review what the declaration says, "
                         "so the tenant is not cross-examined about the abuse.",
                 why="Before 2019 a victim on a fixed-term lease could owe <b>break fees and rent</b> for leaving. Debt and a bad rental record were reasons to stay. "
                     "The notice removes that barrier."),
             visual=dict(kind="flow", title="How a tenant leaves under s 105B",
                         steps=["Get one piece of evidence", "Give the notice to the landlord or agent", "Leave, the same day if needed",
                                "Landlord tells any co-tenants within 7 days", "No rent after the end date, no break fee"],
                         note="the tenant never has to face the Tribunal, the landlord or the perpetrator to leave.", notehead="Notice")),
        dict(id="1.2", title="The 2025 reform",
             notes=dict(
                 what="NSW Fair Trading reviewed the 2019 provisions and reported in <b>July 2025</b>. Parliament then passed a reform Act to close the gaps the review found.",
                 law="<i>Residential Tenancies Amendment (Domestic Violence Reform) Act 2025</i> (NSW), passed 22 October 2025, assented 28 October 2025, in force <b>21 September 2026</b>.",
                 example="Under the old rules the <b>victim</b> had to give the termination notice to each co-tenant, who was often the perpetrator. "
                         "Now the <b>landlord or agent</b> must tell co-tenants within 7 days, and must not pass on the notice or the evidence (s 105H).",
                 why="It shows law reform responding to how a law works in practice. It also took almost <b>eleven months</b> from assent to commencement, "
                     "and seven years from the first provisions to the fix."),
             visual=dict(kind="timeline", title="From first protection to reform",
                         items=[("2019", "Section 105B starts", "28 February: a victim can end a lease at once."),
                                ("2020", "More people can declare", "11 December: beyond doctors, to other professionals."),
                                ("2025", "Statutory review", "July: Fair Trading reports on what is not working."),
                                ("2025", "Reform Act passed", "22 October; assented 28 October."),
                                ("2026", "In force", "21 September: the changes apply.")],
                         notice="<b>Notice:</b> each step came from evidence about the step before. That is the pattern to describe when a question asks about law reform."),
             card=dict(kind="LAW REFORM", title="What the Domestic Violence Reform Act changed",
                       sub="Four fixes to a law that already existed",
                       facts=["The landlord or agent, not the victim, now notifies co-tenants, within 7 days of the end date",
                              "More professionals can sign a declaration, including lawyers, financial counsellors and workers in disability, Aboriginal, migrant and homelessness services",
                              "Only the perpetrator is liable for damage done in connection with the abuse (s 54)",
                              "It is an offence to list a victim on a tenancy database, and Fair Trading can order a listing removed (s 213A)",
                              "A victim can seek their share of the bond from co-tenants, and from the Tribunal if they refuse"],
                       law="<i>Residential Tenancies Amendment (Domestic Violence Reform) Act 2025</i> (NSW), amending the <i>Residential Tenancies Act 2010</i> (NSW) ss 54, 105B–105H, 213A",
                       finder="RTA 2010 (NSW)",
                       stat=("7 days", "for the landlord or agent to tell co-tenants, so the victim does not have to"),
                       how_title="How this shows law reform",
                       how="The 2019 law gave a right. The review found the steps around it still put victims at risk or left them with debts. "
                           "The reform changed who carries each step.",
                       turn="Which of the four fixes does most to make leaving <b>safer</b>, and which does most to make it <b>affordable</b>? Give a reason for each.",
                       ans="")),
        dict(id="1.3", title="Staying: removing the perpetrator",
             notes=dict(
                 what="Leaving is not the only option. The law can also end the <b>perpetrator's</b> tenancy so that the victim and children stay in the home.",
                 law="<i>Residential Tenancies Act 2010</i> (NSW) <b>s 79</b>: a final apprehended violence order that bars a tenant from the premises ends that person's tenancy. "
                     "The Tribunal can recognise a remaining occupant as the tenant. The order is made under the <i>Crimes (Domestic and Personal Violence) Act 2007</i> (NSW).",
                 example="Without a final order that names the home, the victim must apply to the Tribunal and show special circumstances. A tenant may change the locks once the perpetrator is legally barred.",
                 why="Staying keeps children at school and avoids homelessness. But it depends on a <b>final</b> order, which takes time, and on being able to pay the whole rent alone."),
             visual=dict(kind="split", title="Two legal paths",
                         left=("Leave", ["Domestic violence termination notice (s 105B)", "Immediate; one piece of evidence", "No break fee, no database listing",
                                         "The risk: nowhere to go"]),
                         right=("Stay", ["Final AVO with an exclusion condition (s 79)", "The perpetrator's tenancy ends", "The Tribunal can make the victim the tenant",
                                         "The risk: delay, and the full rent"]),
                         mid="Both paths end the legal tie. Neither one pays for housing.")),
    ]))

PARTS.append(dict(
    n=2, key="p2", title="Crisis housing and homelessness services", colour="#A8481F", tint="#F6E7DF", icon="house",
    strap="A notice ends a lease in a day. Finding the next home can take months.",
    syl="contemporary issue: homelessness; the role of government and non-government organisations",
    learnto="describe where a person leaving violence can go, and evaluate whether the response is adequate",
    li=["describe the main housing responses for people leaving violence",
        "distinguish legal rights from funded programs",
        "evaluate the response using service data"],
    ican=["name one NSW and one Commonwealth program and say what each provides",
          "explain why a program is weaker than a right",
          "quote two AIHW figures on family violence and homelessness",
          "judge resource efficiency and accessibility using Core and Cluster"],
    terms=[("Specialist homelessness service", "A funded agency, usually non-government, that gives crisis accommodation and support to people who are homeless or at risk."),
           ("Refuge", "Short-term crisis accommodation for people escaping violence, with support workers."),
           ("Core and Cluster", "A NSW refuge design: separate self-contained units built around a central hub of services."),
           ("Temporary accommodation", "A short emergency stay, often in a motel, paid for by Homes NSW."),
           ("Rent Choice Start Safely", "A NSW subsidy that pays part of a private rent for up to three years for a person escaping violence."),
           ("Leaving Violence Program", "A Commonwealth program giving up to $5,000 in support to a person leaving a violent partner."),
           ("Unmet demand", "Requests for help that a service cannot meet, usually because no bed is available.")],
    subs=[
        dict(id="2.1", title="Where do you go?",
             notes=dict(
                 what="No Australian law gives a person leaving violence a <b>right</b> to housing. The response is a set of <b>programs</b>, funded by governments and mostly delivered by non-government services.",
                 law="Funding flows through the <b>National Agreement on Social Housing and Homelessness</b>. Programs sit under policy, not statute, so they can be changed or capped without Parliament. "
                     "The <i>Housing Act 2001</i> (NSW) sets objects, not enforceable rights.",
                 example="<b>Rent Choice Start Safely</b> pays part of a private rent for up to three years, for a person who is eligible for social housing. "
                         "The Commonwealth <b>Leaving Violence Program</b>, permanent from 1 July 2025, gives up to $5,000, of which up to $1,500 is cash.",
                 why="Compare the two halves of the response. Section 105B is a right that works the day it is used. Housing help depends on a <b>budget</b> and a vacancy."),
             visual=dict(kind="seven", title="The main responses",
                         items=[("Refuges", "crisis beds with support, run by specialist services"),
                                ("Temporary accommodation", "a short emergency stay; no asset test after family violence"),
                                ("Rent Choice Start Safely", "NSW rent subsidy for up to three years"),
                                ("Leaving Violence Program", "Commonwealth: up to $5,000 in support"),
                                ("Priority social housing", "a faster place on the NSW Housing Register"),
                                ("Staying home safely", "an exclusion order and changed locks, so the victim stays")],
                         source="Homes NSW; Department of Social Services",
                         use="Sort these into legal rights and funded programs. How many are rights?")),
        dict(id="2.2", title="Is it enough?",
             notes=dict(
                 what="Family and domestic violence is the <b>most common main reason</b> people seek help from homelessness services. Demand is higher than the beds available.",
                 law="There is no legal duty to provide a bed. Australia has ratified the ICESCR, and <b>art 11(1)</b> recognises a right to adequate housing, but it is not part of domestic law.",
                 example="AIHW 2024–25: <b>27%</b> of clients (76,500) gave family and domestic violence as their main reason; <b>40%</b> (about 117,000) had experienced it. "
                         "Of those, 44% were already homeless when they first asked for help.",
                 why="It limits the effectiveness of every tenancy reform. A person who cannot find a bed may stay, or may leave into a car or a tent."),
             card=dict(kind="CASE STUDY", title="Core and Cluster: 49 refuges by the end of 2026",
                       sub="A funded promise, measured against its own deadline",
                       facts=["NSW committed $426.6 million over four years for 49 new women's refuges",
                              "Each has self-contained units around a hub with counselling, legal help and employment support",
                              "36 of the 49 are in regional and rural NSW; nine are Aboriginal-led",
                              "When complete they are to help about 2,900 more women and children each year",
                              "At June 2026, 15 of the 49 were operating, with all due by the end of 2026",
                              "A 2026 survey for Homelessness Australia found almost two in three services turning away people they once helped"],
                       law="No Act requires it: an executive program, delivered by community housing providers and specialist services",
                       finder="Homelessness services turning people away",
                       stat=("15 of 49", "new refuges operating at June 2026 (Department of Social Services progress report)"),
                       how_title="How this shows the limits of a non-legal response",
                       how="The program is well designed and reaches regional areas, which is a strength for accessibility. "
                           "But a program has no enforceable deadline, and a person turned away has no remedy.",
                       turn="Use this case study to judge <b>resource efficiency</b> and <b>accessibility</b>. What would you need to know before calling the program a success?",
                       ans="")),
    ]))

PART5 = dict(
    n=3, key="p5", title="Bringing it together", colour="#2F4858", tint="#E3E9EC", icon="pencil",
    strap="A worked scenario, a model paragraph, your evidence bank and a topic quiz.",
    syl="themes and challenges",
    learnto="apply the law to a scenario and write an evaluated paragraph",
    scenario=dict(
        worked_title="Worked example: Jo",
        worked="Jo rents a unit with her partner Sam on a 12-month lease with eight months to run. Sam has been violent. Jo has not gone to the police. "
               "She wants to leave this week with her two children and is worried about the lease.",
        rows=[("Can Jo end her tenancy now?", "Yes. She can give a domestic violence termination notice under s 105B, with no notice period."),
              ("What evidence does she need?", "One item. With no court order, a declaration by a competent person, such as her GP."),
              ("Does she have to tell Sam?", "No. Since 21 September 2026 the landlord or agent notifies the co-tenant within 7 days and cannot hand over her notice or evidence."),
              ("What does she owe?", "No rent after the end date and no break fee. She is not liable for damage Sam caused in connection with the abuse."),
              ("What does the law not give her?", "A home. She must rely on a refuge, temporary accommodation or a subsidy such as Rent Choice Start Safely.")],
        yours_title="Your turn: Priya",
        yours="Priya and her son live in a house she rents with her ex-partner, who is also named on the lease. A court has made a final apprehended violence order "
              "that bars him from the house. Priya wants to stay so her son can remain at his school. Her income covers about two-thirds of the rent.",
        yrows=[("What happens to her ex-partner's tenancy, and under which section?", ""),
               ("What can the Tribunal do for Priya?", ""),
               ("Can she change the locks?", ""),
               ("Which program could help with the rent, and for how long?", ""),
               ("Is this outcome just? Give one reason each way.", "")]),
    writing=dict(
        question="Evaluate the effectiveness of law reform in protecting tenants who experience domestic violence.",
        model=[("T", "Topic", "Law reform has been highly effective in removing the legal barriers to leaving a violent home, but far less effective in making sure the person who leaves is housed."),
               ("E", "Explain", "Since 28 February 2019, s 105B of the <i>Residential Tenancies Act 2010</i> (NSW) has let a tenant end a lease immediately and without penalty on one piece of evidence."),
               ("E", "Evidence", "A statutory review reported in July 2025, and the <i>Residential Tenancies Amendment (Domestic Violence Reform) Act 2025</i> (NSW), in force 21 September 2026, "
                                 "shifted the duty to notify co-tenants to the landlord, widened who can sign a declaration and made listing a victim on a tenancy database an offence."),
               ("A", "Analyse", "This is responsive and accessible law: it followed evidence of how the provisions worked, costs the tenant nothing and needs no hearing. It protects individual rights at the point of greatest risk."),
               ("C", "Counter", "However, the reform took seven years, and it ends a lease without providing a home. In 2024–25 family and domestic violence was the main reason for 27% of homelessness service clients, "
                                "and only 15 of 49 promised Core and Cluster refuges were operating at June 2026."),
               ("L", "Link", "Therefore law reform has protected the tenant's legal position effectively, but achieving justice depends on resources that tenancy law cannot supply.")],
        wedo="Assess the extent to which the law responds to changing values in protecting tenants who experience domestic violence.",
        youdo="‘Legal responses are more effective than non-legal responses.’ To what extent is this true for people leaving violent homes?"),
    evidence=dict(
        L=["<i>Residential Tenancies Act 2010</i> (NSW) ss 54, 79, 105B–105H, 213A",
           "<i>Residential Tenancies Amendment (Domestic Violence Reform) Act 2025</i> (NSW), in force 21 September 2026",
           "<i>Crimes (Domestic and Personal Violence) Act 2007</i> (NSW): apprehended violence orders",
           "<i>Housing Act 2001</i> (NSW): objects, not rights"],
        C=[],
        M=["<i>SMH</i>, homelessness services turning people away (28 October 2026)",
           "Right Help, Right Time campaign, with Domestic Violence NSW (4 November 2026)"],
        I=["ICESCR art 11(1): the right to adequate housing, ratified but not enforceable in Australia"],
        D=["NSW Fair Trading, statutory review of the domestic violence provisions (July 2025)",
           "AIHW 2024–25: family and domestic violence the main reason for 27% of clients (76,500); 40% had experienced it",
           "Core and Cluster: $426.6 million, 49 refuges; 15 operating at June 2026",
           "Rent Choice Start Safely: a rent subsidy for up to three years",
           "Leaving Violence Program (Cth): up to $5,000, permanent from 1 July 2025"],
        nonlegal="Refuges and specialist homelessness services; Domestic Violence NSW and the Tenants' Union (advocacy and advice); 1800RESPECT; media reporting of unmet demand.",
        anchors=""),
    mcq=[])
