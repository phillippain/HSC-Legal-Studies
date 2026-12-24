"""Samples for Be the Marker (be-the-marker/).

Every sample here is TEACHER-WRITTEN for marking practice. None is student work, and the
page says so. Real student responses can be added later with source="student" (typed, with
names removed, and the mark confirmed by the teacher).

band: 0 = 21-25, 1 = 16-20, 2 = 11-15, 3 = 6-10 (index into the question's band criteria).
lv:   the band index for each of the four criteria, in the order the guidelines print them
      (understanding or knowledge, judgement, examples, response and terminology).
notes: (exact words from the text, "good" or "issue", marker's comment).

Facts come from the Evidence Finder records in `records`. Recheck if they change.
Top-band samples follow the exemplar rules (no colons, long sentences, PEARRJAM named).
"""

RECORDS = ["residential-tenancies-amendment-act-2024", "residential-tenancies-act-2010", "nsw-no-grounds-reform-2026",
           "reinsw-blames-rental-reforms-2026", "ncat-act-2013", "ncat-annual-report-2024-25",
           "lsj-2025-legal-aid-housing-demand", "taap-funding-submission-2024", "community-justice-centres-act-1983",
           "housing-act-2001", "nsw-social-housing-waiting-list-record-2026", "housing-australia-future-fund-act-2023",
           "anao-haff-2026", "icescr-1966", "homelessness-services-turning-people-away-2026"]

PARA_SETS = [
    dict(id="leasing", topic="shelter", qid="2019a", title="Protection for tenants", samples=[
        dict(k="a", band=0, lv=[0, 0, 0, 0],
             text="Legal protection for tenants has become considerably more effective in achieving justice for those securing shelter through leasing, because recent reform has given renters security of tenure, although the remedy still depends on a tenant being willing and able to enforce it. The Residential Tenancies Amendment Act 2024 (NSW), in force from 19 May 2025, amended the Residential Tenancies Act 2010 (NSW) so that a landlord must give a valid reason, such as a breach or a sale, before ending a tenancy, and it limited rent increases to once every 12 months. This protects the individual rights of more than two million renters, and NSW Government figures from May 2026 suggest the protection is working, since 84 per cent of tenancies ended at the renter's choice a year after the ban, where 45 per cent of leases had once ended with no reason given. However, a right is only as just as its remedy, and a tenant who is wrongly evicted must still apply to NCAT at a time when the Tenants' Union of NSW reports that about 24,000 people a year are turned away from tenant advice services. Legal protection is therefore effective to a significant extent in achieving justice for those securing shelter, but its remedies remain less accessible than the rights they enforce.",
             notes=[("because recent reform has given renters security of tenure, although the remedy still depends", "good", "A judgement with a reason and its limit, in the first sentence. Both 'protection' and 'remedies' from the question are covered."),
                    ("in force from 19 May 2025", "good", "Precise citation: Act, year, jurisdiction and commencement."),
                    ("This protects the individual rights", "good", "The evidence is measured against a named criterion. This is what 'using criteria' means in the top band."),
                    ("However, a right is only as just as its remedy", "good", "A counterpoint that is then supported with its own evidence."),
                    ("less accessible than the rights they enforce", "good", "The link uses a second criterion and repeats how far.")],
             verdict="Typical of a response in the top range. The judgement is informed and uses criteria, the examples are integrated into the argument, and the paragraph is sustained from first sentence to last.",
             lift="Already in the top range. A case or a second type of evidence (media or an international instrument) would widen the range of examples."),
        dict(k="b", band=1, lv=[1, 1, 1, 1],
             text="Legal protection has been mostly effective in achieving justice for people securing shelter by renting. The Residential Tenancies Amendment Act 2024 (NSW) changed the Residential Tenancies Act 2010 (NSW) so that landlords need a valid reason to end a tenancy, and rent can only be increased once every 12 months. This is effective because renters now have more security and cannot be evicted for no reason, which protects their rights. Before the change 45 per cent of leases ended with no reason given, which shows why the reform was needed. Tenants can also go to NCAT if a landlord breaks the rules, which is a remedy that is cheaper than a court. Therefore legal protection is effective in achieving justice for those securing shelter because the law has been reformed to protect tenants.",
             notes=[("mostly effective", "good", "A clear judgement that answers the question."),
                    ("which protects their rights", "good", "A criterion is used, though it is implicit and not developed."),
                    ("which shows why the reform was needed", "issue", "The figure explains why the law changed. It is not used to judge whether the law now works."),
                    ("which is a remedy that is cheaper than a court", "issue", "Remedies are mentioned but asserted. There is no evidence about NCAT and no limit."),
                    ("Therefore legal protection is effective", "issue", "One-sided. There is no counterpoint, so the judgement is sound but not informed.")],
             verdict="Typical of the 16 to 20 range. The law is accurate and relevant and there is a sound judgement, but the examples are used, not integrated, and the argument has only one side.",
             lift="Add a counterpoint with evidence (who still misses out, and why), and use a figure to judge the result of the reform."),
        dict(k="c", band=2, lv=[2, 2, 2, 2],
             text="There are many legal protections for people securing shelter. The Residential Tenancies Act protects tenants and it was changed recently so that landlords cannot evict people for no reason. This is fairer for tenants because they have more security in their home. Tenants can also go to the tribunal if they have a dispute with their landlord, such as about repairs or the bond. The tribunal can make orders that the landlord has to follow. This shows that the law is effective in protecting tenants, although some tenants might not know their rights.",
             notes=[("There are many legal protections", "issue", "The opening describes. It does not answer 'evaluate the effectiveness'."),
                    ("The Residential Tenancies Act protects tenants and it was changed recently", "issue", "Some reference to legislation, but no year, jurisdiction or detail of the change."),
                    ("This is fairer for tenants", "good", "Some judgement, with an implied criterion (justice)."),
                    ("although some tenants might not know their rights", "issue", "The start of a counterpoint, but it is a guess with no evidence.")],
             verdict="Typical of the 11 to 15 range. There is an understanding of protection and remedies and some judgement, but the references are general and most of the paragraph describes.",
             lift="Cite the Act properly, add one figure, and open with a judgement of how effective."),
        dict(k="d", band=3, lv=[3, 3, 3, 3],
             text="People who rent have rights under the law. Landlords have to follow the rules and so do tenants. If there is a problem they can go to court or a tribunal to sort it out. Renting is very expensive now and lots of people are struggling to find somewhere to live, which is not fair. The government should do more to help people who are renting. Overall the law tries to protect people but it does not always work.",
             notes=[("People who rent have rights under the law", "issue", "No law is named anywhere in the paragraph."),
                    ("Renting is very expensive now", "issue", "This drifts to affordability and opinion. The question is about legal protection and remedies."),
                    ("The government should do more", "issue", "A recommendation, not an evaluation."),
                    ("it does not always work", "good", "A general statement about effectiveness, which is what this range describes.")],
             verdict="Typical of the 6 to 10 range. Limited understanding, statements instead of judgement, and no specific examples.",
             lift="Name one Act and say what it does. That alone moves the paragraph up a range."),
    ]),
    dict(id="disputes", topic="shelter", qid="2015a", title="Resolving disputes", samples=[
        dict(k="a", band=0, lv=[0, 0, 0, 0],
             text="Dispute resolution mechanisms have been effective to a moderate extent in resolving conflict with regard to shelter, because the tribunal that hears most disputes is fast and cheap, while the informal and advisory mechanisms that surround it have been weakened. Under section 36 of the Civil and Administrative Tribunal Act 2013 (NSW), NCAT must facilitate the just, quick and cheap resolution of the real issues in proceedings, and its Annual Report 2024–25 shows the Consumer and Commercial Division finalising 50,963 matters at a clearance ratio of 96.9 per cent. This demonstrates strong resource efficiency, since conflicts between tenants and landlords are resolved without the cost and delay of a court. However, resolving a conflict quickly is not the same as resolving it fairly, because Legal Aid NSW reported a 19 per cent rise in demand for housing help in 2023–24 and has restricted eligibility, and the free mediation once offered by Community Justice Centres ended when the service closed on 30 June 2025. A party without advice may therefore accept an outcome they do not understand. Dispute resolution mechanisms are thus effective to a moderate extent, as they resolve the volume of conflict efficiently but are less accessible to the people who most need them.",
             notes=[("have been effective to a moderate extent", "good", "Answers 'to what extent' with a degree, in the question's own words."),
                    ("Under section 36 of the Civil and Administrative Tribunal Act 2013 (NSW)", "good", "A section number and a report in one sentence. Two types of evidence, integrated."),
                    ("This demonstrates strong resource efficiency", "good", "Analysis against a named criterion."),
                    ("resolving a conflict quickly is not the same as resolving it fairly", "good", "The counterpoint tests the word 'effective' itself, which shows extensive knowledge."),
                    ("the free mediation once offered by Community Justice Centres", "good", "More than one mechanism is covered, as the plural in the question requires.")],
             verdict="Typical of a response in the top range. Several mechanisms, an informed judgement of extent, integrated evidence and a sustained argument.",
             lift="Already in the top range. A named NCAT decision would add case law to the legislation and reports."),
        dict(k="b", band=1, lv=[1, 1, 1, 1],
             text="Dispute resolution mechanisms have been effective to a large extent in resolving conflict about shelter. The main mechanism is NCAT, which was set up under the Civil and Administrative Tribunal Act 2013 (NSW) to resolve disputes in a way that is just, quick and cheap. In 2024–25 NCAT received 28,193 tenancy applications, which shows that many people use it to resolve conflict with their landlord or tenant. This is effective because it is cheaper and faster than going to court, so it is accessible. Other mechanisms include negotiation and mediation, which let the parties solve the problem themselves. Legal Aid NSW also helps people with housing problems. Therefore dispute resolution mechanisms have been effective to a large extent because they give people an accessible way to resolve conflict.",
             notes=[("Dispute resolution mechanisms have been effective to a large extent in resolving conflict about shelter", "good", "A clear extent, repeated in the link."),
                    ("In 2024–25 NCAT received 28,193 tenancy applications", "good", "A relevant, accurate figure with its year."),
                    ("which shows that many people use it", "issue", "The figure shows use, not effectiveness. The analysis stops one step short."),
                    ("Other mechanisms include negotiation and mediation", "issue", "Listed, not evaluated."),
                    ("Legal Aid NSW also helps people with housing problems", "issue", "A missed chance. The same source could have supplied the counterpoint.")],
             verdict="Typical of the 16 to 20 range. Substantial knowledge and a sound judgement with relevant examples, but no limits are considered and some mechanisms are only listed.",
             lift="Ask whether a fast outcome is a fair one, and use Legal Aid's demand figures as the counterpoint."),
        dict(k="c", band=2, lv=[2, 2, 2, 2],
             text="There are different dispute resolution mechanisms for shelter, including negotiation, mediation and tribunals. NCAT is the tribunal that deals with disputes between landlords and tenants. It is cheaper and faster than a court and people do not need a lawyer. It gets thousands of applications every year. Mediation is where a third person helps the two sides to agree. These mechanisms are effective because they help people resolve conflict without going to court, but sometimes people are not happy with the outcome.",
             notes=[("There are different dispute resolution mechanisms", "issue", "Opens with a list instead of a judgement of extent."),
                    ("It gets thousands of applications every year", "issue", "A general reference. The real figure and year would count as evidence."),
                    ("Mediation is where a third person helps", "issue", "A definition. It shows some knowledge but does not answer the question."),
                    ("These mechanisms are effective because", "good", "Some judgement, with a reason.")],
             verdict="Typical of the 11 to 15 range. Some knowledge and some judgement in a structured paragraph, with general references instead of specific evidence.",
             lift="Name the Act, use one real figure, and say 'to what extent' in the first and last sentences."),
        dict(k="d", band=3, lv=[3, 3, 3, 3],
             text="When people have a conflict about shelter they can use dispute resolution. This can be things like talking to the landlord or going to a tribunal or court. Courts are very expensive and take a long time so most people do not want to go there. It is better if people can just sort it out themselves. Some landlords do not listen to tenants which makes it hard. So dispute resolution works sometimes but not all the time.",
             notes=[("This can be things like talking to the landlord", "issue", "Informal wording and no named mechanism, tribunal or law."),
                    ("It is better if people can just sort it out themselves", "issue", "Opinion without evidence."),
                    ("works sometimes but not all the time", "issue", "A general statement. It sits on the fence and gives no extent.")],
             verdict="Typical of the 6 to 10 range. Limited knowledge, general statements and no examples.",
             lift="Name NCAT and say one specific thing it does. Replace 'works sometimes' with a judgement of extent."),
    ]),
    dict(id="social", topic="shelter", qid="2016b", title="Social housing", samples=[
        dict(k="a", band=0, lv=[0, 0, 0, 0],
             text="The law has been effective only to a limited extent in dealing with issues related to social housing, because it provides a stable framework for those already housed but has not been resource efficient or responsive enough to house those who are waiting. The Housing Act 2001 (NSW) continues the NSW Land and Housing Corporation as owner of around 100,000 public dwellings and sets the object of maximising housing opportunities for people on low incomes, yet these are objects of the Act and not rights that an applicant can enforce. The consequence is visible in the housing register, which grew from 57,558 applicants in June 2022 to a record 73,121 households in October 2026, which shows that the law is not meeting society's needs. It could be argued that governments have responded, as the Housing Australia Future Fund Act 2023 (Cth) created a $10 billion fund for social and affordable housing, but the Australian National Audit Office found that only 1,432 of a targeted 40,000 homes had been delivered by May 2026. The law is therefore effective to a limited extent, since it manages social housing competently while failing to supply enough of it.",
             notes=[("has not been resource efficient or responsive enough", "good", "Two criteria named in the topic sentence. The marker knows how effectiveness will be judged."),
                    ("yet these are objects of the Act and not rights that an applicant can enforce", "good", "Shows extensive knowledge: what the Act does and what it does not do."),
                    ("which shows that the law is not meeting society's needs", "good", "The trend in the figures is turned into a judgement against a criterion."),
                    ("It could be argued that governments have responded", "good", "A counterpoint that is answered with an audited result."),
                    ("manages social housing competently while failing to supply enough of it", "good", "A precise final judgement, not just 'limited'.")],
             verdict="Typical of a response in the top range. State and Commonwealth law, an informed judgement using criteria, and integrated evidence of three types.",
             lift="Already in the top range. A media report or a tenant's case would add a human example to the statistics."),
        dict(k="b", band=1, lv=[1, 1, 1, 1],
             text="The law has had limited effectiveness in dealing with social housing. The Housing Act 2001 (NSW) is the main law, and it sets up the Land and Housing Corporation which owns public housing in NSW. The Act aims to give people on low incomes more opportunities to get housing. However, there are 73,121 households on the waiting list, which is a record, so the law is not effective at providing enough housing. The federal government has also passed the Housing Australia Future Fund Act 2023 (Cth), which is a $10 billion fund to build more social housing. This shows that the law is trying to respond to the problem. Therefore the law is effective to a limited extent in dealing with social housing because the waiting list is still very long.",
             notes=[("The law has had limited effectiveness", "good", "A clear judgement from the first sentence."),
                    ("However, there are 73,121 households on the waiting list", "good", "A relevant figure used to support the judgement."),
                    ("This shows that the law is trying to respond", "issue", "Trying is not the test. There is no evidence of what the fund has delivered."),
                    ("because the waiting list is still very long", "issue", "The link repeats the evidence. No criterion is named anywhere, so the criteria are only implicit.")],
             verdict="Typical of the 16 to 20 range. Accurate law at two levels of government and a sound judgement, with criteria that are implicit and evidence that is used more than analysed.",
             lift="Name a criterion (resource efficiency or responsiveness) and test the fund against what it has actually delivered."),
        dict(k="c", band=2, lv=[2, 2, 2, 2],
             text="Social housing is housing provided by the government or community organisations for people on low incomes. The Housing Act is the law that deals with public housing in NSW. There is a very long waiting list for social housing with over 70,000 households waiting, and some people wait for years. The government has also made a fund to build more houses. This shows that the law is not very effective because there are not enough houses for everyone who needs one.",
             notes=[("Social housing is housing provided by", "issue", "Opens with a definition. The first sentence should answer the question."),
                    ("The Housing Act is the law", "issue", "Some reference to legislation, without year, jurisdiction or what it does."),
                    ("over 70,000 households waiting", "good", "Roughly accurate, and relevant."),
                    ("This shows that the law is not very effective", "good", "Some judgement, with a reason.")],
             verdict="Typical of the 11 to 15 range. Some knowledge and some judgement, mostly description, with general references.",
             lift="Cite the Act in full, say what it does, and move the judgement to the first sentence."),
        dict(k="d", band=3, lv=[3, 3, 3, 3],
             text="Social housing is for people who cannot afford to rent or buy a house. The government gives them a house to live in which is cheaper. There are not enough houses and the waiting list is very long. This is a big issue because everyone needs somewhere to live and it is a human right. The government needs to build more houses. Therefore the law is not effective for social housing.",
             notes=[("The government gives them a house", "issue", "Limited knowledge. No law, body or program is named."),
                    ("it is a human right", "issue", "A relevant idea with no instrument named. ICESCR article 11 would make it evidence."),
                    ("Therefore the law is not effective", "issue", "A general statement. No law has been discussed, so there is nothing for the judgement to rest on.")],
             verdict="Typical of the 6 to 10 range. Limited knowledge, general statements and no examples.",
             lift="Name the Housing Act 2001 (NSW) and one figure, and the paragraph moves up a range."),
    ]),
    dict(id="reform", topic="shelter", qid="2026b", title="Law reform (2026)", samples=[
        dict(k="a", band=0, lv=[0, 0, 0, 0],
             text="Law reform has played a significant but uneven role in protecting the rights of those seeking shelter, because reform that gives renters enforceable rights has worked far better than reform that promises new homes. The Residential Tenancies Amendment Act 2024 (NSW) amended the Residential Tenancies Act 2010 (NSW) so that from 19 May 2025 a landlord must give a valid reason before ending a tenancy, which was a response to the fact that 45 per cent of leases had ended with no reason given. This reform protects individual rights, since NSW Government figures from May 2026 show that 84 per cent of tenancies ended at the renter's choice a year after the ban, although this is a government reporting on its own reform. However, reform aimed at people who cannot find a home at all has been far less effective, as the Housing Australia Future Fund Act 2023 (Cth) created a $10 billion fund for social and affordable homes, yet the Australian National Audit Office found in July 2026 that only 1,432 of a targeted 40,000 homes had been delivered. Law reform therefore protects the rights of those who already have shelter to a significant extent, but it has so far been slow and poorly resourced for those still seeking it.",
             notes=[("significant but uneven role", "good", "A judgement on 'the role of law reform' with a reason, in the first sentence. 'Evaluate' is answered straight away."),
                    ("so that from 19 May 2025", "good", "Precise citation: both Acts, the jurisdiction and the commencement date, and what the reform changed."),
                    ("This reform protects individual rights", "good", "The evidence is measured against a named criterion, and the figure judges the result of the reform."),
                    ("although this is a government reporting on its own reform", "good", "The source is weighed, not just quoted. This is what makes a judgement 'informed'."),
                    ("However, reform aimed at people who cannot find a home at all", "good", "A counterpoint with its own Act and its own audited figure. It also picks up the exact words of the question: those 'seeking' shelter."),
                    ("slow and poorly resourced", "good", "The link uses two more criteria (responsiveness and resource efficiency) and says how far.")],
             verdict="Typical of a response in the top range. The judgement is informed and uses criteria, state and Commonwealth reforms are integrated into one argument, and the paragraph is sustained from first sentence to last.",
             lift="Already in the top range. An international instrument, such as the right to adequate housing in the ICESCR, would widen the range of examples."),
        dict(k="b", band=1, lv=[1, 1, 1, 1],
             text="Law reform has played an important role in protecting the rights of people seeking shelter. The Residential Tenancies Amendment Act 2024 (NSW) reformed the Residential Tenancies Act 2010 (NSW) so that landlords must have a valid reason to end a lease and can only raise the rent once every 12 months. This protects the rights of renters because they have more security in their homes. Before the reform 45 per cent of leases ended with no reason given, and a year later 84 per cent of tenancies ended at the renter's choice. The Commonwealth has also reformed the law through the Housing Australia Future Fund Act 2023 (Cth), which set up a $10 billion fund to build social and affordable housing. Therefore law reform has been effective in protecting the rights of those seeking shelter because parliaments have changed the law to help renters and people who need housing.",
             notes=[("an important role", "good", "A clear judgement that answers the question."),
                    ("because they have more security in their homes", "good", "A criterion is used, though it is implicit and not developed."),
                    ("a year later 84 per cent of tenancies ended at the renter's choice", "good", "A figure used to judge the result of the reform, not just to describe it."),
                    ("which set up a $10 billion fund to build social and affordable housing", "issue", "This describes the reform. There is no evidence about whether the homes were built."),
                    ("Therefore law reform has been effective", "issue", "One-sided. There is no counterpoint, so the judgement is sound but not informed.")],
             verdict="Typical of the 16 to 20 range. The law is accurate and relevant and there is a sound judgement, but the second example is described, not evaluated, and the argument has only one side.",
             lift="Judge the second reform with a figure (how many homes have been delivered?), and let that become the counterpoint."),
        dict(k="c", band=2, lv=[2, 2, 2, 2],
             text="Law reform is when the law is changed to keep up with society. There have been law reforms to help people seeking shelter. The Residential Tenancies Act was changed so that landlords cannot evict tenants without a reason, which gives tenants more rights. The government has also set up a fund to build more social housing because there are not enough homes. These reforms show that the law is trying to protect people, which is good for tenants. However, law reform can take a long time and housing is still a big problem.",
             notes=[("Law reform is when the law is changed", "issue", "The opening defines a term. It does not answer 'evaluate the role'."),
                    ("The Residential Tenancies Act was changed", "issue", "Some reference to legislation, but no year, jurisdiction or date for the change."),
                    ("which gives tenants more rights", "good", "Some judgement, linking the reform to the rights in the question."),
                    ("set up a fund to build more social housing", "issue", "The fund and its Act are not named, and nothing says whether it worked."),
                    ("law reform can take a long time", "issue", "The start of a counterpoint, but it is general and has no evidence.")],
             verdict="Typical of the 11 to 15 range. There is some understanding of reform and some judgement, but the references are general and most of the paragraph describes.",
             lift="Cite the Acts properly, add one figure, and open with a judgement of how far law reform protects rights."),
        dict(k="d", band=3, lv=[3, 3, 3, 3],
             text="The law is always changing. People need somewhere to live and it is a human right to have shelter. Renting and buying a house is too expensive and many young people will never be able to afford a home. The government has changed some laws about renting but it has not fixed the problem. Homelessness is also getting worse. Law reform is important but more needs to be done.",
             notes=[("The law is always changing", "issue", "No reform is named anywhere in the paragraph."),
                    ("it is a human right to have shelter", "issue", "A relevant idea, but no instrument or law is named to support it."),
                    ("too expensive", "issue", "This drifts to affordability and opinion. The question is about the role of law reform."),
                    ("more needs to be done", "good", "A general statement about the role of law reform, which is what this range describes.")],
             verdict="Typical of the 6 to 10 range. Limited understanding, statements instead of judgement, and no specific examples.",
             lift="Name one reform and say what it changed. That alone moves the paragraph up a range."),
    ]),
]

FULL = [
    dict(id="full-top", topic="shelter", qid="2017b", title="Response X", band=0, mark=22, lv=[0, 0, 0, 0], words_note="A shortened response of about 650 words. In the exam, aim for about 1,000.",
         paras=[
             "Legal and non-legal measures are effective to a moderate extent in achieving just outcomes in the provision of shelter, because legal measures alone create enforceable rights, yet those rights reach people only where non-legal measures make them accessible, and neither has been able to supply enough homes for those in greatest need.",
             "Legal measures have been most effective in achieving just outcomes for tenants, where reform has been responsive to a growing renter population. The Residential Tenancies Amendment Act 2024 (NSW), in force from 19 May 2025, requires a landlord to give a valid reason before ending a tenancy and limits rent increases to once every 12 months, which protects the individual rights of more than two million renters. NSW Government figures from May 2026 indicate that 84 per cent of tenancies ended at the renter's choice a year after the ban, where 45 per cent of leases had previously ended with no reason given. The reform shows, however, that a just outcome for those seeking shelter can be contested by those providing it, since the Real Estate Institute of NSW argued in November 2026 that the changes had discouraged investors, although the Reserve Bank attributed weaker lending to interest rates and tax. On balance the legal measure has been highly effective for tenants, and the evidence that it has harmed supply is weak.",
             "The just outcomes promised by legislation depend on dispute resolution, and here legal and non-legal measures work only in combination. Section 36 of the Civil and Administrative Tribunal Act 2013 (NSW) directs NCAT to resolve disputes justly, quickly and cheaply, and in 2024–25 its Consumer and Commercial Division finalised 50,963 matters at a clearance ratio of 96.9 per cent, which demonstrates considerable resource efficiency. A tribunal is accessible only to a person who knows their rights, however, and that knowledge is largely supplied by non-legal measures such as the Tenants Advice and Advocacy Program, which opened more than 39,000 case files in 2023–24. The limits of this arrangement are clear, because the Tenants' Union of NSW reports that 39 per cent of demand goes unmet, so that about 24,000 people a year are turned away, while Legal Aid NSW has restricted eligibility after a 19 per cent rise in demand for housing help. Non-legal measures are therefore essential to the effectiveness of legal ones, but they are too poorly resourced to deliver just outcomes consistently.",
             "Both kinds of measure are least effective for people with no secure shelter at all. Article 11(1) of the International Covenant on Economic, Social and Cultural Rights recognises a right to adequate housing, but its obligations are of progressive realisation and it gives an applicant nothing to enforce, and the Housing Act 2001 (NSW) likewise sets objects for public housing instead of creating rights. The NSW housing register consequently reached a record 73,121 households in October 2026, and the Australian National Audit Office found that the Housing Australia Future Fund, established by Commonwealth legislation in 2023, had delivered only 1,432 of a targeted 40,000 homes by May 2026. Non-legal measures cannot fill this gap, since a UNSW survey for Homelessness Australia reported in October 2026 that almost two in three homelessness services were turning away people they would once have helped. In this area neither legal nor non-legal measures are meeting society's needs, and outcomes cannot be described as just.",
             "Legal and non-legal measures are therefore effective to a moderate extent in achieving just outcomes in the provision of shelter. Legal measures are the more effective where a person already holds a legal interest, such as a lease, because they are enforceable, while non-legal measures determine whether those rights are accessible in practice. Where a person has no shelter to begin with, both fall short, which suggests that the justice achieved by the law tracks the security a person already has more closely than the need they have.",
         ],
         notes=[("effective to a moderate extent in achieving just outcomes in the provision of shelter, because", "good", "The thesis gives an extent and deals with BOTH legal and non-legal measures, as the question requires."),
                ("which protects the individual rights of more than two million renters", "good", "Evidence tied to a criterion in the same sentence. This is integration."),
                ("On balance the legal measure has been highly effective for tenants", "good", "Each paragraph ends with its own judgement, which makes the response sustained."),
                ("here legal and non-legal measures work only in combination", "good", "The relationship between the two kinds of measure is assessed, not just each one in turn."),
                ("Article 11(1) of the International Covenant on Economic, Social and Cultural Rights", "good", "An international instrument widens the range: legislation, reports, media-reported research and a treaty."),
                ("tracks the security a person already has more closely than the need they have", "good", "The conclusion adds an insight. It does more than repeat the introduction.")],
         verdict="A top-range response (22 out of 25). Extensive knowledge of legal and non-legal measures, an informed judgement sustained through every paragraph, and integrated examples of several types. It sits in the lower half of the range because there is no case law and it is short.",
         lift="A named case and a fourth body paragraph (for example purchasing, or discrimination) would move it towards 24 or 25."),
    dict(id="full-mid", topic="shelter", qid="2017b", title="Response Y", band=2, mark=13, lv=[2, 2, 2, 2], words_note="About 310 words. In the exam, aim for about 1,000.",
         paras=[
             "There are many legal and non-legal measures that help achieve just outcomes in shelter. Legal measures are laws and courts, and non-legal measures are things like the media and charities. Overall legal measures are more effective, but both have a role.",
             "One legal measure is the Residential Tenancies Act 2010 (NSW). This Act sets out the rights and responsibilities of landlords and tenants. It was changed in 2024 so that landlords cannot evict tenants without a reason, and rent can only go up once a year. This is a just outcome for tenants because they have more security. However, some landlords are not happy with the changes.",
             "Another legal measure is NCAT. NCAT is a tribunal that resolves disputes between landlords and tenants. It is cheaper and quicker than a court, which makes it accessible for ordinary people. In 2024–25 it received over 28,000 tenancy applications. This shows that NCAT is effective because many people use it to get a just outcome.",
             "Non-legal measures are also important. The Tenants' Union gives advice to tenants about their rights, and charities help people who are homeless. The media also reports on housing issues, which makes the government take notice. These measures are effective because they help people who cannot afford a lawyer, but they do not have the power to change the law.",
             "Social housing is another issue. There is a waiting list of over 70,000 households in NSW, which shows that the law is not effective in providing shelter for everyone. The government has set up a fund to build more houses, but it has not built many yet.",
             "In conclusion, legal and non-legal measures are both effective to some extent in achieving just outcomes in the provision of shelter. Legal measures are more effective because they can be enforced, but non-legal measures help people to use the law.",
         ],
         notes=[("Overall legal measures are more effective, but both have a role", "good", "There is a position in the introduction, which gives the response some judgement."),
                ("One legal measure is the Residential Tenancies Act 2010 (NSW)", "good", "A correctly cited Act."),
                ("However, some landlords are not happy with the changes", "issue", "The start of a counterpoint, with no evidence and no answer."),
                ("This shows that NCAT is effective because many people use it", "issue", "Use is not the same as effectiveness. The figure is not analysed."),
                ("The media also reports on housing issues, which makes the government take notice", "issue", "Non-legal measures are described in general terms. No organisation's work, report or figure is used."),
                ("it has not built many yet", "issue", "A relevant point made vaguely. The fund is not named and there are no numbers."),
                ("effective to some extent", "issue", "'To some extent' avoids the judgement. How far, and for whom?")],
         verdict="A mid-range response (13 out of 25). It is structured, shows some knowledge of legal and non-legal measures and makes some judgement, with some reference to examples. Paragraphs describe more than they assess, and the non-legal half is thin.",
         lift="Give each paragraph a judgement sentence at the start and the end, add specific evidence for the non-legal measures, and replace 'to some extent' with a real extent."),
]


# Real student work. Typed by the student (PDF with a text layer), no name on the file, mark printed on the paper.
# Source: shared drive, 2. Shelter/Example:exemplars/Shelter-essay-encouraging-cooperation-to-resolve-conflict-.pdf
# The text is verbatim, including the student's own slips. Its law is as at 2022 and has not been checked.
FULL.append({
 "id": "student-2016a",
 "topic": "shelter",
 "qid": "2016a",
 "title": "Student response (2022)",
 "source": "student",
 "band": 0,
 "mark": 25,
 "lv": [
  0,
  0,
  0,
  0
 ],
 "words_note": "A real student response from 2022, typed and de-identified. About 1050 words.",
 "paras": [
  "Due to the competing interests of all parties involved in the processes pertaining to shelter, the law has significantly placed emphasis on encouraging cooperation to resolve any sort of conflict that arises. Various mechanisms have been implemented to settle disputes including the NSW Civil and Administrative Tribunal (NCAT), the Home Building Service, and legislation regarding rental bonds as well as the rights and responsibilities of landlords and tenants, all of which attempt to achieve greater compliance to ensure cooperation. Thus, through these areas, it is evident that the law, to a great extent, aims to promote cooperation as a means for achieving a resolution for matters causing conflict in regard to shelter.",
  "The establishment of NCAT under the Civil and Administrative Tribunal Act 2013 (NSW) has been a pivotal aspect of the law in resolving conflict as it provides an efficient avenue for those experiencing a wide range of tenancy disputes. NCAT highly encourages cooperation to resolve conflict through its conciliation process, whereby the disputing parties voluntarily talk about their issues in an informal meeting with the aim of reaching an agreement that both sides regard as acceptable. In such discussions, a lawyer is not required to be present, resulting in the process being less adversarial than courts and hence, encouraging greater cooperation. Further, there is a conciliator who assists by reducing animosity between the people in dispute, facilitating the achievement of an adequate resolution through increased cooperation. In addition, with the parties having a say over the final agreement, it is more likely that they will comply, reducing the possibility of additional conflict in the future. However, being voluntarily, the process is only effective if supported by both sides. Moreover, with NCAT’s jurisdiction being limited for cases of up to $15 000, except rental bond matters where it is $30 000, it cannot hear all disputes, hindering its ability to encourage cooperation to resolve other sorts of conflict that may occur for shelter. Thus, as exemplified by NCAT’s operation of conciliation, the law tremendously strives to encourage cooperation for resolving conflict.",
  "As an arm of NSW Fair Trading, the Home Building Service attempts to resolve any disputes between a consumer and trader through the use of mediation, a process which greatly encourages cooperation to achieve an outcome that is suitable for all concerned. Mediation works by having the people in dispute come together with an independent mediator who assists the parties in their negotiations. It is through this procedure that the law facilitates cooperation for the purpose of resolving conflict as both sides are immensely encouraged to assess the issue by harmoniously communicating their individual viewpoint. As identified by statistics revealed from Fair Trading, this has been highly effective, with an average of over 70% of building disputes being resolved at the initial mediation stage, demonstrating that the law substantially encourages cooperation to deal with this type of conflict. As such, with mediation resulting in both sides being satisfied, there has been a reduction of approximately 30% of the number of disputes heard by NCAT. Although, in some instances where an agreement cannot be reached, an inspector will complete an assessment. If it is their opinion that the trader is at fault, they may issue a Rectification Order, with the Home Building Act 1989 (NSW) making non-compliance unlawful. Therefore, as elucidated by the Home Building Service through its application of meditation, it is to a large extent that the law encourages cooperation to resolve conflicts between consumers and traders.",
  "For leasing, the Landlord and Tenant (Rental Bonds) Act 1977 (NSW) as administered by NSW Fair Trading stipulates that prior to moving into the premises, tenants must pay up to four weeks rent as a bond which can be used to settle a claim by the landlord in instances where the tenancy agreement is breached. This significantly encourages tenants to cooperate with the conditions of their tenancy agreement because of the monetary repercussions that occur on failure to do so as revealed in the case Groth v Kantipudi (2012), whereby the landlord was reimbursed for the tenants’ damages through the rental bond. This minimises conflict with the landlord who is given such protection. Additionally, tenants are likely to cooperate also due to the fact that the rental bonds are lodged with the Rental Bond Board who is an independent custodian of the money, as opposed to it being in direct control by the landlord where it may be wrongly used. Hence, to a substantial extent, the legislation regulating rental bonds encourages tenants to cooperate with landlords, extensively reducing conflict between the two.",
  "With the Residential Tenancies Act 2010 (NSW) and its subsequent amendments better clarifying the main rights and responsibilities of landlords and tenants, it is apparent that the law, to a large degree, endeavours to encourage the cooperation of both parties as a way of minimising conflict. Particularly, the law has improved the rights of tenants, encouraging a positive relationship with landlords, in turn lessening the likelihood of conflict. For example, as articulated by 2010 SMH Article ‘Making The Lot Of Tenants A Happy One’ , the legislation (among other things) allows for “greater flexibility for tenants to make minor alterations”, ensuring the satisfaction of tenants and thus, somewhat preventing conflict. Moreover, the Residential Tenancies Amendment (Review) Act 2018 (NSW) introduced a range of improvements, including the seven minimum standards that rental properties have to meet. By fulfilling their obligations to meet these requirements, landlords significantly improve tenants’ renting experience, in turn, prompting tenants to better cooperate and hence, this reduces conflict. Thus, the law has greatly made efforts to encourage cooperation between landlords and tenants in its aim to resolve conflict.",
  "In conclusion, the law immensely encourages cooperation to resolve conflict that occurs for shelter. This is evidenced by the method of alternative dispute resolution as employed by NCAT and the Home Building Service, whereby the contesting parties are brought together to talk about their issue in the hopes of reaching a mutually satisfactory agreement. Further, for landlords and tenants, rental bonds work to encourage tenants to cooperate, ultimately lessening the likelihood of conflict. The increased reform which makes explicit the rights and responsibilities of landlords and tenants also plays a vital role in preventing conflict by ensuring that both sides cooperate by complying with their obligations."
 ],
 "notes": [
  [
   "it is evident that the law, to a great extent, aims to promote cooperation",
   "good",
   "The introduction answers 'to what extent' and names the mechanisms the response will cover."
  ],
  [
   "the process is only effective if supported by both sides",
   "good",
   "Limits are weighed inside the paragraph, which is what makes the judgement informed."
  ],
  [
   "the law tremendously strives to encourage cooperation",
   "issue",
   "Even in a top response, 'strives' judges what the law aims to do more than what it achieves. Say how far it succeeds."
  ],
  [
   "an average of over 70% of building disputes being resolved at the initial mediation stage",
   "good",
   "A statistic used to judge effectiveness, not just to describe."
  ],
  [
   "Groth v Kantipudi (2012)",
   "good",
   "Case law, alongside legislation, media and statistics. A full range of examples, integrated."
  ],
  [
   "2010 SMH Article",
   "good",
   "Media evidence, tied to a specific change in the law."
  ],
  [
   "The increased reform which makes explicit the rights and responsibilities",
   "good",
   "The conclusion draws the paragraphs together instead of adding new material."
  ]
 ],
 "verdict": "The teacher awarded this response 25 out of 25. It answers the question in every paragraph, covers four mechanisms, weighs limits as it goes and integrates legislation, a case, media and statistics. The notes on the text were added for this tool and are not the teacher's.",
 "lift": "Nothing to lift, but note the date. It was written in 2022, so it does not include later changes such as the 2024 tenancy reforms, and its figures and monetary limits are the student's own and should be checked before you reuse them."
})


# ---- Questions that are not past HSC questions (school tasks and trial papers), with their own criteria ----
EXTRA_QUESTIONS = {
 "task-lawreform": {
  "label": "School assessment task",
  "m": 25,
  "t": "‘Law reform fails to keep pace with changing values and ethical standards.’ To what extent is this statement true in protecting those seeking and providing shelter?",
  "bands": [
   {
    "m": "21–25",
    "b": [
     "Clearly demonstrates extensive knowledge and understanding of the need for law reform to keep pace with changing values and ethical standards to protect those seeking and providing shelter",
     "Makes extensive use of relevant legislation/documents/cases/international instruments and/or media reports to illustrate points made",
     "Communicates an extensive, balanced and logical argument using appropriate legal terminology and concepts"
    ]
   },
   {
    "m": "16–20",
    "b": [
     "Demonstrates sound knowledge and understanding of the need for law reform to keep pace with changing values and ethical standards to protect those seeking and providing shelter",
     "Makes sound use of relevant legislation/documents/cases/international instruments and/or media reports to illustrate points made",
     "Communicates a logical argument using appropriate legal terminology and concepts"
    ]
   },
   {
    "m": "11–15",
    "b": [
     "Demonstrates some knowledge and understanding of the need for law reform to keep pace with changing values and ethical standards to protect those seeking and providing shelter",
     "Makes use of some relevant legislation/documents/cases/international instruments and/or media reports to illustrate points made",
     "Communicates a logical argument using appropriate legal terminology and concepts"
    ]
   },
   {
    "m": "6–10",
    "b": [
     "Demonstrates basic knowledge and understanding of the need for law reform to keep pace with changing values and ethical standards to protect those seeking and providing shelter",
     "Makes basic use of legislation/documents/cases/international instruments and/or media reports to illustrate points made",
     "Communicates using legal terminology and concepts supported by legislation, cases, media, international instruments and documents"
    ]
   },
   {
    "m": "1–5",
    "b": [
     "Demonstrates limited knowledge of the law and how it protects those seeking and providing shelter",
     "Makes limited use of legislation/documents/cases and/or media reports",
     "Provides simple description and use of legal vocabulary"
    ]
   }
  ]
 },
 "trial-2022": {
  "label": "Trial HSC 2022, Question 26(a)",
  "m": 25,
  "t": "To what extent are legal and non-legal measures effective at providing just outcomes for those seeking and providing shelter?",
  "bands": [
   {
    "m": "21–25",
    "b": [
     "Demonstrates extensive knowledge of legal and non-legal responses available for those seeking and providing shelter",
     "Makes an informed judgment about the effectiveness of legal and non-legal responses in achieving just outcomes for those seeking and providing shelter",
     "Integrates relevant examples as supporting evidence such as legislation, cases, media, international instruments and documents in the response",
     "Presents a sustained, logical and cohesive answer, using appropriate legal terminology and concepts"
    ]
   },
   {
    "m": "16–20",
    "b": [
     "Demonstrates substantial knowledge of legal and non-legal responses available for those seeking and providing shelter",
     "Makes a sound judgment about the effectiveness of legal and non-legal responses in achieving just outcomes for those seeking and providing shelter",
     "Uses relevant examples such as legislation, cases, media, international instruments and documents in the response",
     "Presents a logical and cohesive answer, using relevant legal terminology and concepts"
    ]
   },
   {
    "m": "11–15",
    "b": [
     "Demonstrates some knowledge of legal and non-legal responses available for those seeking and providing shelter",
     "Makes some judgment about the effectiveness of legal and non-legal responses in achieving just outcomes for those seeking and providing shelter",
     "Makes some reference to relevant examples such as legislation, cases, media, international instruments and documents in the response",
     "Presents a structured answer, using some relevant legal terminology and concepts"
    ]
   },
   {
    "m": "6–10",
    "b": [
     "Demonstrates limited knowledge of legal and non-legal responses available for those seeking and providing shelter",
     "Makes general statements about the effectiveness of legal and non-legal responses in achieving just outcomes for those seeking and providing shelter",
     "Makes limited reference to examples such as legislation, cases, media, international instruments and documents in the response",
     "Uses some relevant legal terminology and concepts"
    ]
   },
   {
    "m": "1–5",
    "b": [
     "Writes in general terms about law and shelter",
     "May include reference to legislation, cases, media, international instruments and documents in the response",
     "May refer to general legal terms"
    ]
   }
  ]
 }
}

# Real student work, de-identified. Sources in the shared drive, 2. Shelter/Example:exemplars/
#   student-lawreform: 'Shelter Example 1.pdf' (typed; mark 22 from the handwritten original, confirmed by Phillip on 25 Dec 2026; teacher comment from the file)
#   student-trial-2022: 'shelter 4.pdf' (handwritten scan, transcribed by Claude; 25 and the comment are on its criteria sheet)
# Text is verbatim apart from PDF ligature repairs in the first. Not fact-checked.
FULL.append({
 "id": "student-lawreform",
 "topic": "shelter",
 "qid": "task-lawreform",
 "title": "Student response (law reform)",
 "source": "student",
 "band": 0,
 "mark": 22,
 "lv": [
  0,
  0,
  0
 ],
 "words_note": "A real student response, typed and de-identified. About 980 words.",
 "paras": [
  "Law reform is mostly effective at protecting those seeking shelter. However at times it fails to adjust to changing values and ethical standards of society. Shelter is a fundamental human right as mentioned in Article 25 of the UDHR, which states that everyone has the right to an adequate standard of living. As such Australian domestic legislation should reflect the standard set by the international community in order to aim to provide safe and secure housing for citizens. However, as a result of a housing affordability crisis, access to this is becoming harder to reach for Australians.",
  "Law reform has the aimed to address issues in relation to lack of affordability such as the amendments made in 2022-23 to prohibit rental bidding. These amendments were effective at attempting to eliminate the practice to control the affordability of rental properties. The first home buyers assistance scheme has also assisted ensuring individuals seeking shelter are better provided opportunities to access it. However, both instances of law reform fail to address key issues in the housing affordability crisis, such as a lack of supply and negative gearing. As such, this lack of legislation to address issues affects the legal response an keep pace with changing values and ethical standards.",
  "Law reform introduced to prohibit the practice of renal bidding is effective at responding to ethical standards through ensuring fairer access to rental properties. Most legislation relating to tenancy agreement is found in the Residential Tenancies Act 2010 (NSW). This act aims to protect the rights of those seeking and providing shelter equally. Rental bidding is a practice that means that individuals do not have an equal access to rental properties as can be swayed by real estate agents and landlords attempting to increase prices through having competition. In 2022 the Perrottet Government banned rental bidding under amendments of Residential Agreements (solicited rental bidding) amendment 2022. This amendment meant that those providing shelter encouraging requesting or soliciting potential tenants to offer higher prices illegal and punishable through a fine of up to $5,500. This act is effective in limiting the potential exploitation of those seeking shelter reflecting the ethical standards for it to be provided. However, further law reform in this year strengthened the response from July 21 it is illegal for anyone involved in negotiations including those seeking to participate in rental bidding. This demonstrates the reforms effectiveness developing adapting legislation that meets the demands of the community as a result of the needs that arise.",
  "As a result of the housing affordability crisis the values of the community have shifted towards acknowledging the importance of legislation that aims to provide safe and affordable housing to everyone. The prevalence of rental bidding in NSW is also of significant importance as it can be seen in the gap between the rise of advertised rental rates 22% since 2020 and ABS actual rental rates 24% since 2020. This highlights the significance of the government developing legislation that’s effective to adequality address this problem which has been effective in the law reform response to rental bidding.",
  "The first home buyers assistance scheme has been mostly effective at protecting those seeking and providing shelter through assisting first home buyers. The scheme introduced this year established exemptions from stamp duty for those buying houses valued at less than $800,000. This encourages young people to buy more houses assisting providing the community with shelter that is more affordable as a result. It is an effective use of law reform that responds to the issue of housing affordability and the changing needs of the community ethics and values. This exemption targets those most disadvantaged in the housing market which is younger generations. Reports from the ABS have found that 55% of millennials currently own a house compared to 66% of Baby Boomers that did when they were the same age. This highlights the need for legislation that addresses those specifically disadvantaged by the lack of housing affordability on the market. The First Home Buyers Assistance Scheme has been effective with assisting and protecting first home buyers through making the purchase of housing more affordable for them.",
  "Despite both of these positive law reform measures both examples fail to address the rent problems created with housing affordability in Australia which is negative gearing and undersupply of houses. Without addressing these key concerns to ensure that housing is made more affordable and accessible for everyone within Australia the law reform cannot be deemed successful in protecting those seeking and providing shelter and keeping up to date with changing values and ethical standards. Negative gearing has contributed to the housing affordability crisis as it means that shelter is not being distributed equally throughout Australia. As such if law reform fails to protect these issues. Earnings from negative gearing go towards the top percentile of income earners 68% of the time and a report presented to the RBA found that if negative gearing was removed 80% of households would benefit from it. As such these figures show that law reform is needed in order to protect the right to shelter. An undersupply of houses is the main which agonises the housing affordability crisis. If the government had kept up with demand there would be a 75% increase in output of houses. Law reform that specifically targets undersupply is vital to developing a comprehensive legal framework that addresses the housing affordability crisis to ensure that the right to shelter is protected. Such law reform responses could include a further grant for strata scheme and developed projects. Legislation regarding hosing that are unoccupied and making the legal process of building houses and apartment easier to encourage the increase of shelter.",
  "Law reform has been mostly in effective at with changing ethical values and standards and has not been able to protect those seeking and providing shelter despite some success in addressing the problems in this regard."
 ],
 "notes": [
  [
   "Law reform is mostly effective at protecting those seeking shelter",
   "good",
   "A position in the first sentence, and the limit follows straight away."
  ],
  [
   "Article 25 of the UDHR",
   "good",
   "An international instrument sets the standard that the domestic law is then judged against."
  ],
  [
   "punishable through a fine of up to $5,500",
   "good",
   "Precise detail of what the reform does. The teacher's comment praises the use of legislation."
  ],
  [
   "55% of millennials currently own a house compared to 66% of Baby Boomers",
   "good",
   "Statistics used to show why the community's values have shifted."
  ],
  [
   "both examples fail to address",
   "good",
   "A whole paragraph on what the reforms leave out. This is what makes the argument balanced."
  ],
  [
   "Law reform has been mostly in effective",
   "issue",
   "The conclusion says mostly ineffective, but the introduction said mostly effective. Decide on one judgement and keep it from start to finish."
  ]
 ],
 "verdict": "The teacher awarded this response 22 out of 25. The teacher's comment was “Sound introduction, which was too long reduce it, just answer questions. Great in use of legislation and explaining these. Need to go to the next step only available to a limited number of people. A solid response combining legislation and judgements.” The notes on the text were added for this tool.",
 "lift": "A shorter introduction that only answers the question, and a conclusion that matches it. The figures and the details of the reforms are the student's own and should be checked before you reuse them."
})
FULL.append({
 "id": "student-trial-2022",
 "topic": "shelter",
 "qid": "trial-2022",
 "title": "Student response (Trial 2022)",
 "source": "student",
 "band": 0,
 "mark": 25,
 "lv": [
  0,
  0,
  0,
  0
 ],
 "words_note": "A real student response, handwritten in a Trial HSC exam, typed up and de-identified. About 700 words.",
 "paras": [
  "Legal and Non-Legal Responses are effective, to a varied extent in achieving justice for those seeking and providing shelter. Legal responses have been effective in providing just and accessible dispute resolution mechanisms, but have been ineffective in protecting the rights of marginal renters such as boarders and lodgers. With regard to non-legal responses, specialist homelessness services have been effective in assisting homeless people to obtain shelter, but are hindered by a lack of resourcing.",
  "Dispute resolution mechanisms are an integral process which achieves justice for both tenants and landlords. The NSW Civil and Administrative Tribunal was established under the Civil and Administrative Tribunal Act 2013 (NSW) and enforces the rights and responsibilities set out under the Residential Tenancies Act 2010 (NSW). NCAT is highly effective in achieving justice as it can make legally binding and enforceable decisions, and is highly accessible, as an application costs only $13–$54 dollars, and hearings can be held on the phone. This effectiveness is highlighted by the case of Lazarevska v Ozturk (2017) in which a landlord was ordered to reimburse their tenant after it was determined that they had failed to provide acceptable living conditions. However, NCAT is limited in some circumstances as tenants may fear retaliatory eviction if they bring a complaint to NCAT. This is highlighted by a Choice 2018 survey, which reported that 44% of tenants feared that they would be evicted if they were to complain to NCAT. In order to resolve this issue, legal responses must take steps to ensure that tenants are better protected against retaliatory eviction. Overall, NCAT is an effective legal response which achieves justice for those seeking and providing shelter.",
  "Furthermore, legal responses have been ineffective in protecting the rights of those seeking shelter in boarding houses. Boarding Houses are governed by the Boarding Houses Act 2012 (NSW), which sets out the rights of boarding house tenants. NSW Fair Trading defines a boarding house as ‘a residence shared by five or more people for a fee, excluding the proprietor’. Boarding house residents have less rights than regular tenants, as they can be evicted at any time, with only a week’s notice. Furthermore, boarding house regulations are rarely enforced, as local councils are responsible for monitoring, but all fines go to the state government, leaving councils little incentive to regulate them. This issue is highlighted in the Guardian 2022 article ‘regulations in Sydney’s inner west under review following fatal Newtown fire’, which points out the poor living conditions of many boarding houses and the lack of enforceability of the Boarding Houses Act 2012 (NSW). The article quotes inner west mayor Darcy Byrne as stating the current legislation is ‘unacceptable’. Overall, legal responses have failed to achieve justice for those seeking shelter in boarding houses due to a lack of enforceability and protection of individual rights.",
  "Specialist Homelessness Services (SHS) is a Non Legal response which aims to help achieve justice for homeless individuals seeking shelter. SHS is effective in achieving this goal, as it provides counseling, housing and addiction programs which effectively achieve justice. This is shown by figures from the Centre for Social Impact, which stated that in 2021, 9 out of 10 people who were homeless before accessing SHS had found housing by the end of their contact with the service. However, the effectiveness of SHS is severely hindered by a lack of resourcing from the DCJ and thus a lack of accessibility. In 2022, SHS went 27% over their budget, showing a clear need for further resourcing. Consequently, SHS is inaccessible for many individuals seeking shelter, as shown by statistics from the Productivity Commission 2022 which show that 48.2% of people attempting to access SHS were turned away. Overall, SHS is effective in achieving justice for homeless individuals seeking shelter, but is highly limited by a lack of resourcing, resulting in a lack of accessibility.",
  "In conclusion, legal and non-legal responses have been effective to a varied extent, as while dispute resolution mechanisms such as NCAT have been highly effective, boarding houses legislation has failed to protect those seeking shelter. With regard to non-legal responses, SHS effectiveness is hindered by a lack of resourcing."
 ],
 "notes": [
  [
   "are effective, to a varied extent in achieving justice",
   "good",
   "The thesis gives an extent and then says exactly where legal and non-legal responses work and where they do not."
  ],
  [
   "Lazarevska v Ozturk (2017)",
   "good",
   "A case used to show the tribunal's orders in action."
  ],
  [
   "However, NCAT is limited in some circumstances",
   "good",
   "A counterpoint with its own evidence (the survey), followed by what the law should do."
  ],
  [
   "Overall, NCAT is an effective legal response which achieves justice for those seeking and providing shelter",
   "issue",
   "This is the only place 'providing shelter' is judged. The later paragraphs deal with people seeking shelter, so the provider side is thin."
  ],
  [
   "all fines go to the state government, leaving councils little incentive to regulate them",
   "good",
   "Analysis. It explains why the Act is not enforced, instead of just saying that it is not."
  ],
  [
   "Specialist Homelessness Services (SHS) is a Non Legal response",
   "good",
   "The non-legal half of the question gets its own paragraph and its own evidence."
  ],
  [
   "48.2% of people attempting to access SHS were turned away",
   "good",
   "A statistic tied to a criterion (accessibility) in the next sentence."
  ]
 ],
 "verdict": "The teacher awarded this response 25 out of 25 and wrote “Strong analysis, well-supported judgments throughout, well done!” Notice how short it is. Every paragraph makes a judgement, proves it with evidence of different types, tests it with a counterpoint and judges again. The notes on the text were added for this tool.",
 "lift": "More on people providing shelter would make it safer against the wording of the question. It was written in 2022, so its law and figures are as they stood then and are the student's own."
})


#   student-trial-2020: 'Sheleter A 22 Sound.pdf' (handwritten scan, pages 4 to 9 transcribed by Claude; the cover with the
#   student's name and number was not used; 22 and the comments are on its criteria sheet). Not fact-checked.
EXTRA_QUESTIONS["trial-2020"] = {
 "label": "Trial HSC 2020, Question 29(b)",
 "m": 25,
 "t": "Evaluate issues of compliance and non-compliance in relation to those seeking and providing shelter.",
 "bands": [
  {
   "m": "21–25",
   "b": [
    "Demonstrates extensive understanding of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes an informed judgment, using criteria, about issues of compliance and non-compliance in relation to those seeking and providing shelter",
    "Integrates relevant examples such as legislation, cases, media reports and treaties into the response",
    "Presents a sustained, logical and cohesive answer to the question using relevant legal terminology and concepts"
   ]
  },
  {
   "m": "16–20",
   "b": [
    "Demonstrates substantial understanding of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes a sound judgment, using explicit or implicit criteria, about issues of compliance and non-compliance in relation to those seeking and providing shelter",
    "Uses relevant examples such as legislation, cases, media, international instruments and documents in the response",
    "Presents a logical and cohesive answer to the question using relevant legal terminology and concepts"
   ]
  },
  {
   "m": "11–15",
   "b": [
    "Demonstrates understanding of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes some judgment about issues of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes reference to examples such as legislation, cases, media, international instruments and documents in the response",
    "Presents a structured answer to the question using relevant legal terminology and concepts"
   ]
  },
  {
   "m": "6–10",
   "b": [
    "Demonstrates limited understanding of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes some statements about issues of compliance and non-compliance in relation to those seeking and providing shelter",
    "Makes limited reference to examples such as legislation, cases, media, international instruments and/or documents in the response",
    "Uses some relevant legal terminology"
   ]
  },
  {
   "m": "1–5",
   "b": [
    "Writes in general terms about compliance/non-compliance/shelter",
    "May include reference to examples such as legislation, cases, media reports and treaties in the response",
    "May refer to general legal terms"
   ]
  }
 ]
}
FULL.append({
 "id": "student-trial-2020",
 "topic": "shelter",
 "qid": "trial-2020",
 "title": "Student response (Trial 2020)",
 "source": "student",
 "band": 0,
 "mark": 22,
 "lv": [
  0,
  0,
  0,
  0
 ],
 "words_note": "A real student response, handwritten in a Trial HSC exam, typed up and de-identified. About 850 words.",
 "paras": [
  "Shelter law is essential in ensuring that individuals and parties seeking and providing shelter are appropriately protected. However, issues of compliance and non-compliance, as seen in legislation relating to real estate agents, strata by-laws, residential tenancies agreements and gazumping, demonstrate the only moderate effectivity of shelter law in ensuring compliance, and convey areas which require future amendments to improve rates of compliance.",
  "When purchasing shelter, it is crucial that real estate agents comply with regulations and legislation in order to ensure fairness and justice. Following many reports over several decades of inappropriate conduct which made purchasing through auctions unfair by exploiting issues of affordability and fairness, the Property Stock and Business Agent Act 2002 (NSW) was established. This legislation explicitly prohibited practices of dummy bidding and underquoting – the use of fake bidders to drive up auction prices and purposeful underquoting to deceive potential purchasers respectively – and imposed penalties of $5,500 fines and loss of commission for agents found to be endorsing or using these practices. This issue of non-compliance with these prohibitations still occurs today – “Underquoted properties continue to prevent fair auctions”, Sydney Morning Herald, 2017 – however these penalties and the introduction of compulsory bidder registry before auction significantly promote compliance and reduce non-compliance, thus protecting rights and ensuring just outcomes.",
  "Strata properties, in which several parties live and reside on one block of land with both private and common spaces, require the use of by-laws to ensure all residents comply with regulations and agreements. These by-laws are governed by the Strata Scheme Management Act 2015 (NSW). The use of model by-laws, such as smoke drift, are implemented to reflect expectations and values of society. In relation to smoke drift, residents can be issued notices of breaches if other residents report smoke drift on their private spaces. If the issue continues however, offending residents can be taken to the NSW Civil Administrative Tribunal (NCAT), where they are subject to penalties. Smoke drift offences can be fined up to $1,100 – double old penalties to reflect changing values of smoking. By using penalties for breaching of model by-laws, offenders are appropriately deterred and encouraged to comply, therefore notably promoting compliance and reducing non-compliance.",
  "The Residential Tenancies Amendment Act 2018 (NSW), amended bond and lease-breaking fees for tenants. A bond of 4 weeks rent is usually held to deter tenants from damaging property and ensure payment of rent, therefore promoting compliance with terms of the Residential Tenancies Agreement. This reform altered the break fee for tenants terminating their lease early, dependent on the time left of the agreed period of rent. Tenants are encouraged to make payments and meet agreed terms by the use of a bond, which will be returned if no breaches are reported. Tenants that do breach their RTA can be given a termination of lease notice and can be evicted, thus promoting compliance. However, the Residential Tenancies Amendment (COVID-19) Regulation 2020 placed a 60 day moratorium on evictions due to financial hardship, and requires tenants and landlords to undertake fair negotiations in good faith before applying to NCAT for an eviction notice. This increases rates of non-compliance with rent-payments, as many tenants were able to claim financial hardship despite being able to make payments. Overall, the Residential Tenancies Act does promote and ensure compliance effectively through bonds and eviction notices for breaches, however new COVID regulations do partially undermine this compliance.",
  "Another issue of compliance and non-compliance relating to real estate agents is gazumping – the action of going back on a verbal agreement to sell a property to a particular party in order to sell to another higher bidder. While gazumping isn’t illegal, it is extremely unethical and unjust, which has led to outcry over the years for it to be made illegal. This outcry and inability of shelter law to reflect expectations led to the prohibitation of gazumping in 1987 by amending the Conveyancing Act 1919. Due to the verbal nature of gazumping, in conjunction with inadequate penalties for gazumping, compliance was not common, and the reform was repealed. Gazumping is still a prominent issue today that receives notable media attention and lobbying for change – “Gazumping denies home-owners fair outcomes”, ABC News, 2015. Although gazumping is not illegal, many agents still fail to comply with the ethical standards of society. Legislative reform is essential, however it has proven difficult in the past to ensure compliance, therefore making it ineffective in promoting or ensuring just outcomes and fairness.",
  "Ultimately, the issues of compliance and non-compliance have proven to be extremely prominent in influencing how legislation is implemented day-to-day. While shelter law succeeds in encouraging and ensuring compliance relating to real estate agents and by-laws through deterring penalties, it has been only moderately effective in relation to residential tenancies agreements and has completely failed pertaining to gazumping. Legislative reform is crucial to ensure that these laws ensuring compliance remain effective, and to improve the encouragement of compliance to overcome non-compliance. In doing this, shelter law will better reflect the expectations of society and promote just outcomes."
 ],
 "notes": [
  [
   "demonstrate the only moderate effectivity of shelter law in ensuring compliance",
   "good",
   "A judgement of extent in the introduction, with the four areas the response will cover."
  ],
  [
   "Property Stock and Business Agent Act 2002 (NSW)",
   "good",
   "Legislation with what it prohibits and the penalty, so compliance can be judged."
  ],
  [
   "Sydney Morning Herald, 2017",
   "good",
   "Media evidence that non-compliance continues, weighed against the penalties."
  ],
  [
   "Strata properties, in which several parties live and reside on one block of land",
   "issue",
   "This topic sentence describes. The teacher wrote beside it, “Include judgement in topic sentences”."
  ],
  [
   "However, the Residential Tenancies Amendment (COVID-19) Regulation 2020",
   "good",
   "A counterpoint from an issue that was current when the response was written."
  ],
  [
   "as many tenants were able to claim financial hardship despite being able to make payments",
   "issue",
   "A claim with no evidence. The teacher's comment asks that all judgements be well evidenced."
  ],
  [
   "has completely failed pertaining to gazumping",
   "good",
   "The conclusion gives a different judgement for each area, which is what 'evaluate' asks for."
  ]
 ],
 "verdict": "The teacher awarded this response 22 out of 25 and wrote “Clear judgement throughout”, “Sustained response” and “Ensure all judgements are well evidenced”. It is in the top range because every area is judged and the conclusion weighs them against each other. It sits at the lower end because some topic sentences describe and some claims have no evidence. The notes on the text were added for this tool.",
 "lift": "Put the judgement in every topic sentence and support each claim with a source. There is no case law, and people seeking shelter get more attention than people providing it. It was written in 2020, so its law is as it stood then and is the student's own."
})


#   student-lawreform-2: 'Exemplar 2 Shelter.pdf' in the 2. Shelter root (handwritten scan, transcribed by Claude; the cover and the
#   criteria sheet show the student's name and number and were not used). Mark: 20 crossed out, 21 written in, with the three
#   16-20 criteria highlighted, so band is 0 (from the mark) and lv is 1, 1, 1 (from the highlighting). Not fact-checked.
FULL.append({
 "id": "student-lawreform-2",
 "topic": "shelter",
 "qid": "task-lawreform",
 "title": "Student response (law reform 2)",
 "source": "student",
 "band": 0,
 "mark": 21,
 "lv": [1, 1, 1],
 "words_note": "A real student response, handwritten, typed up and de-identified. About 890 words.",
 "paras": [
  "Law reform keeps pace with changing values and ethical standards to a moderate extent in protecting those seeking and providing shelter. Values and ethical standards concerning habitability and rights of shelter have shifted, with modern society being increasingly concerned that all people have access to safe and habitable shelter and are entitled to an adequate standard of living. This notion has been reflected in law reform concerning purchasing and residential parks, but less reflected in shelter related to aged care. Thus, it can be seen that law reform keeps pace with changing values and ethical standards to a moderate extent in protecting those seeking and providing shelter.",
  "Law reform regarding purchasing shelter has been highly effective in keeping pace with changing values and ethical standards in protecting those seeking and providing shelter. Moral and ethical standards increasingly emphasise the rights of purchasers to not get exploited by vendors. The Conveyancy Act 1919 (NSW) is the main piece of legislation governing purchasing of shelter. As such, it has been amended many times over the last decades, with amendments strengthening the right of the purchaser to be informed of the full details of the property. Further, the 2012 amendment mandates that the tenant must be informed of their right to bring a case to the NSW Civil and Administrative Tribunal in the scenario where details of the house, such as damage, are not disclosed to them prior to purchase. Further, amendments have also mandated a five-day ‘cooling off period’ where a purchase offer, once made, can be withdrawn. This law reform reflects moral and ethical standards, as it ensures purchasers are not exploited and are fully informed of any conditions of the dwelling which may negatively impact their standard of living. It can be argued that this reform does not reflect values and ethical standards calling for protection of the vendor as well as the buyer. However, protections are provided under law as a response to changing values as the vendor is entitled to 0.25% of the sale price from the buyer, ensuring protections. Thus, it can be seen that law reform has been successful to a high extent in protecting those seeking and providing shelter in conjunction with changing values and ethical standards in terms of purchasing.",
  "Further, residential park legislation has also been amended to keep pace with changing values and ethical standards, highly successfully protecting both those seeking and providing shelter. Prior to the Residential Parks Act 2012 (NSW), there were no requirements for managers of these parks and leases could be increased arbitrarily, with no limits on frequency. However, as values and ethical standards have shifted to emphasise the rights of all people to adequate shelter and standards of living, this law was reformed in the Act. Through this reform, managers are now required to attend educational courses on effectively managing a residential park as a qualification, and rental increases are capped at once every 12 months. This reflects changing values concerning the rights of all people to have access to adequate and affordable living, particularly the disadvantaged as it is often these people who live in residential parks. It can be argued that this reform does not protect providers as it forces them to undertake courses at an expense, however, these courses of effective management will often result in more satisfied tenants and thus a greater financial benefit to the manager, thus protecting their rights. Thus, it can be seen that law reform is highly successful in keeping pace with changing values and ethical standards in protecting those seeking and providing shelter in regards to residential parks.",
  "However, some ineffectiveness in law reform’s ability to keep pace with changing values and ethical standards in protecting those seeking and providing shelter can be seen in aged care facilities. Values and ethical standards of society emphasise the right of seniors to a level of dignity and standard of living. This is reflected in the Aged Care Act 2008 (NSW), which contains a charter of rights of occupants, including the right to a quiet and peaceful standard of living. However, this reform to law, while recognising the rights of aged care occupants, does not protect those seeking shelter. The Act also states that disputes are dealt with internally. This does not protect the rights of those aged people seeking shelter, as it leaves them vulnerable to an inadequate standard of living with little means of resolving this issue. This is highlighted in a 2022 episode of Four Corners, illustrating the inadequate standard of living which many aged care residents live under as a result of a lack of external dispute resolution mechanisms. This law reform thus protects aged facility owners from scrutiny, at the expense of an adequate standard of living for occupants. Thus, it can be seen that law reform concerning aged care facilities fails to keep pace with changing values and ethical standards as it does not protect the elderly as vulnerable seekers of shelter.",
  "Thus, it can be seen that law reform has been overall mostly effective in protecting the rights of those seeking and providing shelter as a reflection of changing values and ethical standards. While it has kept pace with standards regarding purchasing and residential parks, it has not reflected values of the protection of the elderly in regards to aged care."
 ],
 "notes": [
  ["This notion has been reflected in law reform concerning purchasing and residential parks, but less reflected in shelter related to aged care", "good", "The introduction answers 'to what extent' and says where reform has kept pace and where it has not. The teacher called it a sound introduction, but asked, “what about renting”."],
  ["it has been amended many times over the last decades", "issue", "The teacher praised the knowledge of this Act and its changes over time. Naming and dating the amendments would turn sound use of legislation into extensive use."],
  ["It can be argued that this reform does not reflect values and ethical standards calling for protection of the vendor", "good", "A counterpoint on the people providing shelter. Both sides of the question are answered."],
  ["Prior to the Residential Parks Act 2012 (NSW)", "issue", "Check the names and dates of Acts. The current law is the Residential (Land Lease) Communities Act 2013 (NSW). The teacher also wrote “why change” beside this section, so explain what drove the reform."],
  ["the Aged Care Act 2008 (NSW)", "issue", "Aged care is Commonwealth law, so (NSW) is wrong. The current Act is the Aged Care Act 2024 (Cth), which began after this was written."],
  ["a 2022 episode of Four Corners", "good", "Media evidence used to prove the counter-argument. It is the only source in the response that is not an Act, and there is no case."],
  ["law reform has been overall mostly effective", "issue", "The introduction said 'to a moderate extent'. Keep one judgement from start to finish."]
 ],
 "verdict": "This one sits on the line between two ranges. The teacher highlighted the 16–20 description for all three criteria and first gave it 20, then raised it to 21 out of 25. If you chose 16–20, you read it the way the criteria sheet did. The teacher's comments include “Answered all parts of question”, “Need another paragraph on those renting and/or buying units” and “Good structure – further depth”. The notes on the text were added for this tool, except where they quote the teacher.",
 "lift": "A fourth paragraph on renting or on defects in units, as the teacher asked, and a wider range of evidence. There is no case and only one media source. The law and figures are the student's own, and some are wrong, so check them before you reuse them."
})
