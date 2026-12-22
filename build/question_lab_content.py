"""Content for the Question Lab (question-lab/): directive verbs and thesis practice.

VERB_SETS    one piece of content written four ways (outline, explain, analyse, evaluate).
THESIS_SETS  three theses for one REAL past question: level 1 describes, 2 judges, 3 judges with reasons.
FENCE        a fence-sitting thesis for a real past question, with one model rewrite.

Facts in VERB_SETS come from the Evidence Finder records listed in `records`
(significance line or body). Recheck a set if one of its records changes.
Theses are arguments, not evidence, and carry no figures.
"""

VERB_SETS = [
    dict(id="no-grounds", topic="shelter", title="Ending no-grounds evictions",
         records=["residential-tenancies-amendment-act-2024", "nsw-no-grounds-reform-2026",
                  "reinsw-blames-rental-reforms-2026"],
         s=dict(
             outline="The Residential Tenancies Amendment Act 2024 (NSW) ended no-grounds evictions, limited rent increases to once every 12 months and made it easier for tenants to keep pets.",
             explain="Parliament ended no-grounds evictions because 45 per cent of leases were ending with no reason given, which meant a tenant could lose their home without being told why.",
             analyse="Requiring a valid reason shifts the balance between the two parties, since the landlord keeps the right to end a tenancy for a breach, a sale or redevelopment while the tenant gains security of tenure, which shows how the law trades some of the provider's freedom for the renter's stability.",
             evaluate="The reform has been largely effective in protecting individual rights, since 84 per cent of tenancies ended at the renter's choice a year after the ban, although this is a government's own figure and landlord groups argue that it has reduced supply.")),
    dict(id="ncat", topic="shelter", title="NCAT and shelter disputes",
         records=["ncat-act-2013", "ncat-annual-report-2024-25", "taap-funding-submission-2024"],
         s=dict(
             outline="NCAT is a tribunal that hears tenancy, social housing, strata and home building disputes in its Consumer and Commercial Division.",
             explain="NCAT hears most shelter disputes instead of the courts because section 36 of the Civil and Administrative Tribunal Act 2013 (NSW) requires it to resolve the real issues justly, quickly and cheaply.",
             analyse="The design of NCAT links low cost to high volume, since a cheap and informal process allowed 28,193 tenancy applications in 2024–25, but the same informality means that an outcome may depend on how well each party can present their own case.",
             evaluate="NCAT is highly effective in terms of resource efficiency, with a clearance ratio of 96.9 per cent in its Consumer and Commercial Division, but only moderately effective in achieving justice because about 24,000 people a year are turned away from tenant advice services.")),
    dict(id="haff", topic="shelter", title="The Housing Australia Future Fund",
         records=["housing-australia-future-fund-act-2023", "anao-haff-2026",
                  "nsw-social-housing-waiting-list-record-2026"],
         s=dict(
             outline="The Housing Australia Future Fund Act 2023 (Cth) set up a $10 billion fund whose earnings pay for social and affordable housing.",
             explain="The Commonwealth chose a fund because it owns no public housing of its own, so its main way to increase supply is to pay others to build.",
             analyse="Funding housing from investment earnings ties the supply of homes to the performance of a fund and the capacity of housing providers, which means that passing the Act and delivering homes are two separate steps.",
             evaluate="The fund has so far been ineffective in meeting society's needs, because the Australian National Audit Office found that only 1,432 of a targeted 40,000 homes had been delivered by May 2026 while the NSW social housing register reached a record 73,121 households.")),
]

THESIS_SETS = [
    dict(topic="shelter", qid="2021a", t=[
        (1, "Courts and tribunals deal with many disputes about shelter, such as tenancy and strata matters.",
            "This describes what courts and tribunals do. It never says whether they achieve justice."),
        (2, "Courts and tribunals achieve justice for people seeking shelter to some extent.",
            "It takes a position, but 'to some extent' is vague and there is no reason. A marker cannot tell what the essay will argue."),
        (3, "Courts and tribunals achieve justice for people seeking shelter to a moderate extent, because NCAT is accessible and resource efficient, yet its outcomes depend on advice and enforcement that many tenants cannot obtain.",
            "A clear extent, the question's own words, two criteria and a reason on each side. Each reason can become a paragraph."),
    ]),
    dict(topic="shelter", qid="2024b", t=[
        (1, "Affordability and social housing are two of the biggest contemporary issues in shelter today.",
            "True, but it is a statement about the issues, not about how effective legal responses are."),
        (2, "Legal responses to affordability and social housing are not effective.",
            "A judgement, but an absolute one with no reason. 'To what extent' asks for a degree."),
        (3, "Legal responses are effective only to a limited extent in addressing affordability and social housing, because governments have legislated funding and targets but have not been resource efficient or responsive enough to deliver homes at the scale required.",
            "It gives a degree, names both issues, and explains the judgement with two criteria."),
    ]),
    dict(topic="shelter", qid="2025a", t=[
        (1, "Non-compliance is when people do not follow the law, and this happens in shelter.",
            "A definition. It does not engage with the statement or say how far it is accurate."),
        (2, "This statement is accurate because some landlords and builders do not comply with the law.",
            "It agrees with the statement and gives a reason, but it does not say how far, and it does not mention the effectiveness of the law."),
        (3, "The statement is accurate to a significant extent, because non-compliance by landlords and builders means that laws protecting tenants and buyers on paper lose their force when breaches are rarely detected, although stronger regulators show that enforceability can be rebuilt.",
            "It judges the statement, links non-compliance to effectiveness through enforceability, and includes the other side."),
    ]),
    dict(topic="shelter", qid="2022a", t=[
        (1, "There are both legal and non-legal responses to issues in shelter.",
            "This only repeats the terms of the question. There is no comparison and no judgement."),
        (2, "Legal and non-legal responses are both effective in some ways and ineffective in others.",
            "This sits on the fence. The statement says legal responses are MORE effective, and the thesis never says whether that is true."),
        (3, "The statement is true to a moderate extent, because only legal responses create enforceable rights, yet those rights are often unusable without the non-legal advice and advocacy that make the law accessible.",
            "It answers the comparison in the statement, gives an extent, and uses two criteria to explain the relationship."),
    ]),
    dict(topic="shelter", qid="2023b", t=[
        (1, "Dispute resolution mechanisms include negotiation, mediation, tribunals and courts.",
            "A list. 'Assess' asks for a judgement about their role in achieving justice."),
        (2, "Dispute resolution mechanisms play an important role in achieving justice for people seeking shelter.",
            "A judgement, but with no reason, and it leaves out people PROVIDING shelter, which the question requires."),
        (3, "Dispute resolution mechanisms play a significant but uneven role in achieving justice, because low-cost tribunals give both tenants and landlords an accessible forum, while the party with more knowledge and resources is still better placed to use it.",
            "It judges the role, covers both people seeking and people providing shelter, and gives a reason for each half of the judgement."),
    ]),
    dict(topic="shelter", qid="2019b", t=[
        (1, "Law reform is the process of changing the law, and there have been many reforms in shelter.",
            "A definition followed by a fact. Nothing is assessed."),
        (2, "Law reform has been very important in protecting the rights of those seeking shelter.",
            "A judgement without a reason, and no contemporary issue, which the question demands."),
        (3, "Law reform plays a significant role in protecting the rights of those seeking shelter, because recent tenancy reforms have been responsive to renters' need for security, but in the contemporary issue of homelessness reform has been slow and has not created an enforceable right to housing.",
            "It assesses the role, names a contemporary issue, and shows where reform has and has not worked."),
    ]),
]

FENCE = [
    dict(topic="shelter", qid="2011b",
         weak="Legal measures are effective in some ways but ineffective in other ways when resolving conflicts about shelter.",
         model="Legal measures are effective to a moderate extent in resolving conflicts in regard to shelter, because tribunals offer a cheap and fast forum, but their orders are only as useful as each party's ability to obtain advice and enforce the outcome."),
    dict(topic="shelter", qid="2020a",
         weak="The legal system has had both successes and failures in addressing affordability, so it depends on how you look at it.",
         model="The legal system has been largely ineffective in addressing the affordability of shelter, because its responses have set targets and assisted buyers without being responsive enough to increase the supply of homes that people on low incomes can afford."),
    dict(topic="shelter", qid="2016b",
         weak="There are arguments for and against the effectiveness of the law in dealing with social housing.",
         model="The law is effective only to a limited extent in dealing with social housing, because it provides a clear framework for who is housed and how tenancies are managed but has not been resource efficient enough to shorten a growing waiting list."),
    dict(topic="shelter", qid="2018b",
         weak="The legal system protects some people who are securing and providing shelter but not others.",
         model="The legal system protects those securing and providing shelter to a significant extent where they hold a formal legal interest, because owners and tenants with a lease have enforceable rights, but far less where they do not, which leaves boarders and people experiencing homelessness with little enforceable protection."),
]
