"""Upgrade exercises for the Paragraph Lab (paragraph-lab/).

Each exercise is one weak paragraph on a REAL past HSC question and a model built in the
booklet's TEEACL order. Parts: T topic sentence, E evidence, X explanation, A analysis,
C counterpoint, L link. A weak part may be empty; the model has all six.

Style rules for the models (Phillip's exemplar rules): no colons, longer flowing sentences,
a PEARRJAM criterion named in the judgement sentences. Every fact comes from the
significance line or body of the Evidence Finder records listed in `records`.
Recheck a model if one of its records changes.
"""

EXERCISES = [
    dict(
        id="leasing-reform", topic="shelter", qid="2021b",
        title="Renting reform", area="Leasing and law reform",
        records=["residential-tenancies-amendment-act-2024", "residential-tenancies-act-2010",
                 "nsw-no-grounds-reform-2026", "reinsw-blames-rental-reforms-2026"],
        weak=dict(
            T="There have been changes to renting laws in NSW.",
            E="Landlords used to be able to evict tenants for no reason and now they can't.",
            X="This is good for tenants because they have more security.",
            A="", C="",
            L="Lots of people rent so this is important."),
        model=dict(
            T="The statement is only partly accurate for leasing, because the NSW Parliament has shown that legal measures can be responsive to the needs of a growing renter population, although that response arrived slowly.",
            E="The Residential Tenancies Amendment Act 2024 (NSW), in force from 19 May 2025, amended the Residential Tenancies Act 2010 (NSW) so that a landlord must now give a valid reason, such as a breach, a sale or redevelopment, before ending a tenancy.",
            X="This abolished the no-grounds eviction for more than two million renters who could previously be asked to leave without being told why.",
            A="NSW Government figures published in May 2026 show how far the reform protects individual rights, since 45 per cent of leases once ended with no reason given whereas 84 per cent of tenancies ended at the renter's choice a year after the ban, which suggests that the law now gives tenants real security of tenure.",
            C="However, these are a government's figures about its own reform, and the Real Estate Institute of NSW argued in November 2026 that the changes discouraged investors and reduced supply, although the Reserve Bank pointed instead to interest rates and tax as the cause of weaker lending.",
            L="Legal measures can therefore respond to change to a significant extent in leasing, yet the fact that renters waited until 2025 for this central protection shows that the responsiveness of the law is real but slow."),
        why=dict(
            T="It answers the statement directly (only partly accurate), gives a reason and names a criterion (responsiveness).",
            E="The Act is named with its year and jurisdiction, and the sentence says exactly what changed and when.",
            A="The figures are used to prove something about a criterion (protection of individual rights). The words 'which suggests' turn a fact into analysis.",
            C="It admits the limits of the evidence and gives the other side, then answers it with the Reserve Bank's view.",
            L="It returns to the words of the question (respond to change) and says how far the point holds."),
    ),
    dict(
        id="tribunals-justice", topic="shelter", qid="2021a",
        title="NCAT and justice", area="Dispute resolution",
        records=["ncat-act-2013", "ncat-annual-report-2024-25", "lsj-2025-legal-aid-housing-demand",
                 "taap-funding-submission-2024"],
        weak=dict(
            T="NCAT is a tribunal that deals with disputes about housing.",
            E="It is cheaper and faster than a court.",
            X="Tenants can go there if they have a problem with their landlord.",
            A="", C="",
            L="This shows that tribunals achieve justice."),
        model=dict(
            T="Tribunals achieve justice for people seeking shelter to a moderate extent, because NCAT is accessible and resource efficient by design, yet many tenants cannot use it well without help.",
            E="Section 36 of the Civil and Administrative Tribunal Act 2013 (NSW) directs NCAT to facilitate the just, quick and cheap resolution of the real issues in proceedings.",
            X="In practice this means that ordinary shelter disputes are decided by a tribunal instead of a court, and the NCAT Annual Report 2024–25 records 28,193 tenancy applications and 12,900 social housing applications in a single year.",
            A="The Consumer and Commercial Division finalised 50,963 matters at a clearance ratio of 96.9 per cent, which demonstrates strong resource efficiency and accessibility because tens of thousands of disputes are resolved quickly and at low cost.",
            C="However, access to a hearing is not the same as a just outcome, since Legal Aid NSW recorded a 19 per cent rise in demand for housing help in 2023–24 and has had to restrict eligibility, while the Tenants' Union of NSW reports that about 24,000 people a year are turned away from tenant advice services.",
            L="Tribunals therefore achieve procedural justice efficiently, but only to a moderate extent overall, because a quick and cheap hearing delivers justice only when the person seeking shelter is able to understand and argue their case."),
        why=dict(
            T="It gives an extent (moderate), uses the question's own words (tribunals, justice, people seeking shelter) and names two criteria.",
            E="A section number and the Act's own words are stronger than 'NCAT is cheaper and faster'.",
            A="The statistic is tied to named criteria (resource efficiency and accessibility) with a reason after 'because'.",
            C="It separates access to a hearing from a just outcome, and supports the limit with two further sources.",
            L="It repeats the extent and explains the condition on which the judgement depends."),
    ),
    dict(
        id="discrimination-homelessness", topic="shelter", qid="2023a",
        title="Discrimination and homelessness", area="Contemporary issues",
        records=["anti-discrimination-act-1977", "shelter-discrimination-evidence-sheet",
                 "sydney-public-reserves-public-safety-act-2017", "icescr-1966",
                 "homelessness-services-turning-people-away-2026"],
        weak=dict(
            T="Homelessness is a big problem in Australia.",
            E="There are laws against discrimination but people still get discriminated against.",
            X="The government also moved homeless people out of Martin Place.",
            A="", C="",
            L="More needs to be done."),
        model=dict(
            T="Legal responses address discrimination and homelessness only to a limited extent, because the law prohibits discrimination on paper but is weakly enforced, and it has treated homelessness as a matter of public order more than a right to housing.",
            E="The Anti-Discrimination Act 1977 (NSW) makes it unlawful to refuse accommodation, offer worse terms or evict a person on grounds such as race, sex, disability or age, with complaints resolved through conciliation and NCAT.",
            X="The protection therefore depends on a person who has been refused a home recognising the discrimination and bringing a complaint.",
            A="Its enforceability is weak, because AHURI found in 2023 that 27 per cent of renters reported discrimination when applying for housing, and AIHW data from 2022 put the figure at 32 per cent for Aboriginal and Torres Strait Islander renters, which indicates that a complaint-based law is not protecting individual rights in practice.",
            C="Admittedly the law has at times responded quickly, as the Sydney Public Reserves (Public Safety) Act 2017 (NSW) was passed within days of the Martin Place camp forming, yet that Act gave police and Crown Lands officers the power to remove people and their belongings and so met a demand for order without addressing the need for housing.",
            L="Legal responses therefore address discrimination and homelessness to a limited extent, since the right to adequate housing in article 11(1) of the ICESCR remains an obligation of progressive realisation and only 3.9 per cent of homelessness clients who needed long-term housing received it in 2024–25."),
        why=dict(
            T="It deals with both issues named in the question and gives one clear judgement (a limited extent) with reasons.",
            E="'There are laws against discrimination' becomes a named Act with what it actually prohibits and how it is enforced.",
            A="Two sourced statistics are measured against enforceability and the protection of individual rights.",
            C="It concedes that the law can act fast, then shows why that speed did not address the issue.",
            L="It ends on the extent, and adds an international instrument and a final statistic instead of 'more needs to be done'."),
    ),
    dict(
        id="affordability-social-housing", topic="shelter", qid="2024b",
        title="The Housing Australia Future Fund", area="Affordability and social housing",
        records=["housing-australia-future-fund-act-2023", "anao-haff-2026", "housing-act-2001",
                 "nsw-social-housing-waiting-list-record-2026"],
        weak=dict(
            T="Housing is very expensive and there is not enough social housing.",
            E="The government made the Housing Australia Future Fund to build more homes.",
            X="The waiting list is very long.",
            A="", C="",
            L="So the law is not working very well."),
        model=dict(
            T="Legal responses are effective only to a limited extent in addressing affordability and social housing, because governments have created well-funded frameworks that have so far failed the test of resource efficiency by delivering few homes.",
            E="The Housing Australia Future Fund Act 2023 (Cth) established a $10 billion fund whose earnings, at least $500 million a year, pay for social and affordable housing through Housing Australia.",
            X="The Commonwealth owns no public housing of its own, so this funding model is its main lever for increasing supply.",
            A="The Australian National Audit Office reported in July 2026 that only 1,432 of a targeted 40,000 homes had been delivered, which is under 4 per cent and shows that the legislation has not been resource efficient or responsive to the scale of need.",
            C="It could be argued that a long-term fund needs time and that the states are also acting, since the Housing Act 2001 (NSW) aims to maximise housing opportunities for people on low incomes, but those aims are objects of the Act and not enforceable rights, and the NSW social housing register reached a record 73,121 households in October 2026.",
            L="Legal responses are therefore effective to a limited extent, because they establish funding and institutions without yet meeting society's need for homes that people on low incomes can actually obtain."),
        why=dict(
            T="It uses the question's words (effective, affordability, social housing), gives an extent and names a criterion.",
            E="The Act has its year and jurisdiction, and the sentence explains how the fund works in one line.",
            A="A target and an audited result are compared, then judged against resource efficiency and responsiveness.",
            C="'It could be argued' introduces the other side, and 'but' answers it with the difference between an object and a right.",
            L="It repeats the extent and finishes on a criterion (meeting society's needs)."),
    ),
]
