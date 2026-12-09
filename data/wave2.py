"""Illustrative Carmel Wave 2: six months after Wave 1.

Between-wave events (scripted so the comparison view has real movement to show):
- County "Open Books": bond spending and change orders posted monthly; a bilingual meeting on the
  Bayview kitchen, which was funded in the next budget.
- School district published reading-outcome data and piloted restorative discipline.
- The valley clinic reopened two days a week with a bilingual community health navigator;
  the county added a phone interpreter line in Vietnamese and Spanish.
- Sheriff added a Spanish-speaking community liaison; police created an elder-fraud desk.
- City consolidated permits into one counter.
- Rents kept rising; the coastal resort cut more hours; delivery apps changed pay again.
- The transit union won a contract with scheduling protections.

Usage: python3 wave2.py wave1_coded.json out.json
"""
import json, sys, copy

W1 = json.load(open(sys.argv[1]))
by_id = {p['id']: p for p in W1['profiles']}
ANCH = [10, 25, 40, 50, 60, 75, 90]
MECH = ['competence', 'candor', 'fairness', 'accountability', 'voice', 'care']
V, A, B = 'violated', 'affirmed', 'both'

def entry(score, conf, status, evidence, behavioral=True, direct=True, risk='medium'):
    if status == 'insufficient':
        return {"score": 50, "anchor": 50, "confidence": "low", "evidence_status": "insufficient",
                "evidence": "No direct evidence in the profile.", "direct_evidence": False,
                "behavioral_evidence": False, "generalization_risk": "high"}
    return {"score": score, "anchor": min(ANCH, key=lambda a: abs(a - score)), "confidence": conf,
            "evidence_status": status, "evidence": evidence, "direct_evidence": direct,
            "behavioral_evidence": behavioral, "generalization_risk": risk}

def mechs(d):
    out = {k: {"status": "absent", "evidence": ""} for k in MECH}
    for k, (st, ev) in d.items():
        out[k] = {"status": st, "evidence": ev}
    return out

PS, HE, ED, EO = 'public_safety', 'health', 'education', 'economic_opportunity'

# ---------------- returning panel members ----------------
# id: (desc, persona_summary, domain changes, focus, info, spatial, mechanisms, pivotal, basis, story, repair)
RETURNING = {
 'r1': ("""Six months on, something happened I didn't expect. The county put the bond spending on a website, every month, and they held a meeting at Bayview with an interpreter. A supervisor stood up and said the kitchen money had been moved, and that was wrong, and that it's in next year's budget. They showed the line in the budget. I took the flyer off my refrigerator. I'll put it back if the kitchen doesn't get built.

Rent went up again, though. My son moved back in with me. Prices keep going and nobody at that meeting could say anything about that.

The nurse at the clinic is still there. The police are the same. When the store on our corner was robbed, they came quickly this time, but nobody followed up.""",
  "Rosa's trust in county government moved after officials admitted the diverted bond money and showed the kitchen in the budget, though she is waiting to see it built. Rising rent keeps her economic distrust sharp.",
  {EO: entry(25, 'high', 'directional', 'Rent up again; adult son moved back in'),
   ED: entry(75, 'high', 'directional', 'Kitchen restored in budget after public admission; trusts teachers', risk='low')},
  EO, 35, 15,
  dict(candor=(A, 'Supervisor admitted the bond money was moved wrongly'), accountability=(B, 'Kitchen back in the budget; robbery not followed up'), fairness=(V, 'Rent keeps rising faster than pay'), care=(A, 'Clinic nurse still explains things in Spanish')),
  'candor', 'care',
  'At a bilingual meeting, a supervisor admitted the kitchen money had been moved wrongly and showed it in next year’s budget.',
  'The kitchen actually gets built, and rent stops outrunning wages.'),
 'r2': ("""Two more of my former teachers left this year, both for the same reason: rent. The county is talking about building teacher housing on district land, and I went to the hearing. It was a real hearing; they changed the plan after teachers spoke. But talk isn't a building.

The bond reporting is much better now. I can see what was spent and why. I'd give the district credit for that.

My cardiologist moved to another practice. I followed her. The sheriff's office is as solid as ever.""",
  "Tom still believes deeply in the schools and credits the district's new openness, but rising housing costs keep pulling teachers away, deepening his economic worry.",
  {EO: entry(25, 'high', 'directional', 'Two more teachers left over rent; housing plan only proposed', risk='low'),
   ED: entry(80, 'high', 'directional', 'Public schools trusted; bond reporting now clear', risk='low')},
  EO, 75, 45,
  dict(competence=(A, 'Sheriff reliable; cardiologist he followed to a new practice'), candor=(A, 'Bond reporting now shows what was spent and why'), fairness=(V, 'Teachers priced out of the community'), voice=(A, 'Housing plan changed after teachers spoke')),
  'fairness', 'competence',
  'Two more teachers left over rent, even as a teacher-housing hearing changed its plan after teachers spoke.',
  'Teacher housing gets built, not just discussed.'),
 'r4': ("""The clinic in town opened back up two days a week. They hired a woman from the valley, Lupe, to help people get appointments and rides. My wife saw the doctor there for her follow-up and didn't have to make the fifty-minute drive. That counts for something.

Water rules haven't changed, and nobody from Sacramento has come out here. Feed is still high. The packers still set the price.

The deputy came faster this time when somebody cut my fence. Still no arrest. The volunteer fire company is the same good people.""",
  "Hank's view of health care improved after the town clinic reopened with a local navigator, while his distrust of distant regulators and concentrated markets is unchanged.",
  {HE: entry(60, 'high', 'directional', 'Clinic reopened two days a week with a local navigator'),
   PS: entry(50, 'medium', 'mixed', 'Deputy came faster; still no arrest; trusts volunteer firefighters', behavioral=False)},
  EO, 35, 30,
  dict(fairness=(V, 'Packers set prices; feed still high'), voice=(V, 'Still no say on water rules'), care=(A, 'Clinic reopened with a valley navigator'), competence=(B, 'Deputy faster, still no arrest')),
  'care', 'care',
  'The town clinic reopened two days a week with a local navigator, so his wife’s follow-up was close to home.',
  'Keep the clinic open, and let ranchers help write the water rules.'),
 'r6': ("""The clinic has a promotora now, Lupe. She speaks Spanish and she sat with me and explained the bill from before. It was a mistake. They took it away. When my daughter had an ear infection, Lupe made the appointment and the doctor used an interpreter in the room, not on a phone.

The sheriff has a new deputy who speaks Spanish and came to our church. He said they do not ask about papers when you report a crime. Some people believe him. I am still careful.

The smoke came again in September. This time the county sent a text in Spanish. The foreman still decided when we stopped.

The work pays the same. The contractor still pays late.""",
  "Marisol's trust in the clinic rose after a Spanish-speaking navigator fixed a wrongful bill and made care understandable. She is cautiously testing a new sheriff's liaison while her pay and working conditions are unchanged.",
  {HE: entry(55, 'medium', 'directional', 'Navigator fixed a wrong bill; in-person interpreter'),
   PS: entry(35, 'medium', 'directional', 'Spanish-speaking liaison visited church; still cautious; smoke alert came')},
  PS, 30, 10,
  dict(candor=(A, 'Navigator explained the old bill, which was a mistake'), accountability=(A, 'The wrongful bill was taken away'), voice=(A, 'Interpreter in the room, not on a phone'), fairness=(V, 'Piece rate unchanged; contractor still pays late'), care=(B, 'Spanish smoke alert came; foreman still decides')),
  'voice', 'care',
  'A Spanish-speaking clinic navigator found that her six-hundred-dollar bill was a mistake and had it removed.',
  'Warnings and care in Spanish keep coming, and reporting a crime stays safe.'),
 'r7': ("""The city finally put all the permits at one counter. I needed a sign permit in the spring and it took nine days. One person handled it start to finish and gave me her direct line. I told her that was the first time in twenty years I didn't want to throw something at City Hall.

I still think the big developers get treated differently. But this was a real change and I'll say so.

Business is flat. The credit union is still there for me. The police were good again when someone tried the back door.""",
  "Gary's trust in local government rose after permits were consolidated into one counter with a named contact, though he still suspects favoritism toward large developers.",
  {EO: entry(65, 'medium', 'directional', 'Permit took nine days with one named contact; credit union still backs him')},
  EO, 45, 25,
  dict(competence=(A, 'One counter handled his permit in nine days'), accountability=(A, 'One person owned his permit and gave her direct line'), fairness=(B, 'Process fairer for him; developers still favored'), care=(A, 'Credit union and police still show up')),
  'accountability', 'care',
  'His sign permit took nine days at the new single counter, handled start to finish by one person.',
  'Keep one office accountable, and apply the same speed to everyone.'),
 'r9': ("""We got the contract. It took a strike vote to get there, but the scheduling rules are written down now, with limits on split shifts. I'll believe management when the next schedule comes out and matches the contract. So far it does.

Patrols on my route still come and go. A driver was spit on last month and the transit police didn't show for forty minutes.

My doctor and the diabetes program are still good. I'm down thirty pounds now.""",
  "Jerome's trust in his employer rose modestly once scheduling protections were written into a contract, while his confidence in transit police has not recovered.",
  {EO: entry(45, 'high', 'directional', 'Contract wins scheduling protections; trusts it only on paper'),
   PS: entry(25, 'high', 'directional', 'Transit police took forty minutes after a driver was assaulted', behavioral=False)},
  EO, 55, 35,
  dict(candor=(B, 'Schedules now match the contract; past spin remembered'), accountability=(V, 'Transit police slow after an assault on a driver'), voice=(A, 'Union won written scheduling protections'), competence=(A, 'Diabetes program working')),
  'voice', 'voice',
  'After a strike vote, the union won scheduling protections written into the contract, and so far schedules match it.',
  'Management keeps honoring the contract, and patrols actually show up.'),
 'r10': ("""Nothing has changed for us. We're still homeschooling and it's going well. I heard the district now posts reading scores online. I looked; the numbers aren't great, which tells me what I already thought.

The board did start a follow-up form after public comment. I filled it out. I got an email saying my comment was received. That's it.

The sheriff is still the one official who calls me back.""",
  "Karen remains withdrawn from the district and medical establishment; new district transparency confirmed her concerns rather than easing them.",
  {ED: entry(25, 'high', 'directional', 'Comment form produced only an automated reply; still homeschooling')},
  ED, 25, 40,
  dict(candor=(B, 'District posts scores; they confirm her concerns'), voice=(V, 'Comment form produced only an automated receipt'), accountability=(A, 'Sheriff still calls her back')),
  'voice', 'accountability',
  'The board added a follow-up form for public comment; she filled it out and got only an automated receipt.',
  'A real person responds to parents’ concerns.'),
 'r11': ("""The district did it. There's a dashboard now with reading outcomes by grade and school, updated each term. Our school's third-grade numbers aren't great, but they're published, and there's a plan attached with a date to check back. That's what I wanted.

We've started to meet people. I joined the parent advisory group, which is how I learned the class size problem is about state funding, not the principal.

Police and the pediatrician are as good as before.""",
  "Daniel's trust in the school district rose sharply once it published outcome data with a plan attached, and joining a parent group has given him local relationships.",
  {ED: entry(65, 'high', 'directional', 'District publishes reading outcomes each term with a plan')},
  ED, 85, 80,
  dict(candor=(A, 'District now publishes reading outcomes by grade and school'), accountability=(A, 'Published plan with a date to check back'), competence=(A, 'Police and pediatrician still responsive'), voice=(A, 'Parent advisory group explains the funding constraints')),
  'candor', 'candor',
  'The district launched a reading-outcomes dashboard with a plan and a check-back date, which was exactly what he had asked for.',
  'Keep publishing the numbers, especially when they are bad.'),
 'r12': ("""Two good things. The police department set up an elder-fraud desk, and a detective came to the library to teach us what scam calls sound like. She gave us a number to call. And my friend who lost twelve thousand dollars got most of it back after the state changed the rules on bank reimbursements.

My own bank still charged me that card fee and never explained the leak. So I moved my account to the credit union.

The doctor is the same. I still check everything against two sources.""",
  "Beatrice's sense of being unprotected eased after police created an elder-fraud desk and a friend recovered scam losses, though she moved her own account after her bank never explained a data leak.",
  {PS: entry(60, 'medium', 'directional', 'Police elder-fraud desk taught seniors and gave a direct number'),
   EO: entry(45, 'medium', 'directional', 'Friend reimbursed under new rule; she moved banks after unexplained leak')},
  EO, 85, 50,
  dict(competence=(A, 'Detective taught seniors to spot scam calls'), candor=(V, 'Her bank never explained the leak'), accountability=(B, 'Friend reimbursed; her own bank never owned it'), care=(A, 'Elder-fraud desk gave them a number to call')),
  'accountability', 'candor',
  'Police set up an elder-fraud desk and a detective came to teach seniors, while her own bank never explained its leak.',
  'Banks own their failures the way the new fraud desk owns the problem.'),
 'r14': ("""The agency cut my hours from forty to thirty-two. They said the county reimbursement rate dropped. Maybe it did, but they still bill the families the same. I picked up weekend shifts at a care home to make it up. I see my son less.

His teacher is still the best thing in our life. She stays late on Thursdays so I can come by after work.

The police put more patrols on our street after the shooting. Things are quieter. I still keep him in after dark, but I let him play out front in the afternoon now.""",
  "Shauna's economic strain deepened after her agency cut her hours while billing the same, though more patrols on her street have eased her fear somewhat.",
  {EO: entry(15, 'high', 'directional', 'Hours cut to thirty-two while agency bills families the same'),
   PS: entry(40, 'medium', 'directional', 'More patrols after the shooting; street quieter'),
   ED: entry(70, 'high', 'directional', 'Teacher stays late on Thursdays so she can visit', risk='low')},
  EO, 30, 20,
  dict(fairness=(V, 'Hours cut while the agency bills the same'), candor=(V, 'Agency blames the county rate and shows nothing'), care=(A, 'Teacher stays late so she can come by'), competence=(A, 'Extra patrols made the street quieter')),
  'fairness', 'care',
  'Her agency cut her hours from forty to thirty-two, blaming the county rate, while still billing families the same.',
  'Pay and billing are transparent, so she can see where the money goes.'),
 'r15': ("""Something has started to move. The district adopted a restorative discipline pilot at the middle school, and they asked two of our parents to sit on the planning team. Suspensions at that school are down this semester. It's one school, and it's a pilot, but they acted on the numbers I brought.

The new police chief kept coming back. She meets with us monthly now. Stops of our young men haven't changed much yet.

The food pantry line is longer again.""",
  "Pastor Ruth's trust in the district rose after it adopted a restorative pilot with parents from her congregation on the planning team, though she wants to see it reach every school.",
  {ED: entry(55, 'high', 'directional', 'Restorative pilot with congregation parents on planning team'),
   PS: entry(45, 'medium', 'directional', 'Chief meets monthly; stops not yet changed', behavioral=False),
   EO: entry(35, 'medium', 'directional', 'Pantry line longer again')},
  ED, 70, 35,
  dict(fairness=(B, 'Suspensions down at the pilot school; disparities elsewhere'), voice=(A, 'Parents from her church on the planning team'), accountability=(A, 'District acted on the numbers she brought'), care=(A, 'Chief keeps coming back monthly')),
  'voice', 'care',
  'The district adopted a restorative discipline pilot and put two parents from her congregation on the planning team.',
  'Expand the pilot to every school, with families still at the table.'),
 'r19': ("""I have to say, the bond reporting turned around. Since the spring, every change order is posted with a reason, a cost, and who approved it. The forty-percent overrun got a full accounting at a public meeting, and the contractor gave back part of the fee. That's how it should work.

I'm still on the oversight committee. We're arguing about the right things now.

Health and public safety, nothing new; both still excellent.""",
  "Ingrid's trust in the school district recovered substantially once bond change orders were documented publicly and an overrun was fully accounted for.",
  {ED: entry(65, 'high', 'directional', 'Change orders posted with reason, cost and approver; overrun accounted for')},
  ED, 85, 75,
  dict(competence=(A, 'Health care and evacuation planning still excellent'), candor=(A, 'Every change order posted with a reason'), accountability=(A, 'Overrun fully accounted for; contractor refunded part')),
  'accountability', 'competence',
  'After the overrun, every bond change order was posted with reason, cost and approver, and the contractor refunded part of the fee.',
  'Keep the reporting at this standard after the attention fades.'),
 'r20': ("""It's worse. The district hired a consultant to "streamline" special education services, and the first thing they did was reduce aide hours across the board. I had two students lose aides this fall. The state complaint from last year was resolved in the family's favor, and the district still hasn't changed the practice.

The restorative pilot at the other middle school is good. I wish they'd done something like that for us.

Rent went up again. My partner and I are looking at jobs in Sacramento.""",
  "Tasha's distrust of the district office deepened after a consultant-led cut to aide hours, even after a state complaint went in the family's favor, and housing costs may push her out of the community.",
  {ED: entry(25, 'high', 'directional', 'Aide hours cut district-wide after consultant review'),
   EO: entry(30, 'medium', 'directional', 'Rent up again; considering leaving the area')},
  ED, 70, 35,
  dict(fairness=(V, 'Aide hours cut across the board'), accountability=(V, 'State complaint won; practice unchanged'), candor=(V, "'Streamlining' meant cutting services"), care=(B, 'Restorative pilot good elsewhere; her students lost aides')),
  'accountability', 'care',
  'A consultant’s “streamlining” cut aide hours district-wide; two of her students lost aides even after a state complaint was won.',
  'The district follows the rulings and honors students’ legal entitlements.'),
 'r23': ("""They cut more hours at the resort. Now some of us are on call, and they text us the night before if we work. I lost almost a day a week. They said it was the season. It wasn't the season last year.

The union is trying to organize us. I signed the card. My sister-in-law signed too.

The clinic has a new navigator who called me about my blood pressure check. That surprised me. My daughter's counselor is still helping her with college.""",
  "Eli's economic distrust deepened after the resort cut more hours and moved housekeepers to on-call schedules; she has turned to union organizing, while a clinic navigator has improved her view of health care.",
  {EO: entry(15, 'high', 'directional', 'More hours cut; on-call scheduling by text'),
   HE: entry(55, 'medium', 'directional', 'Clinic navigator called her about a blood pressure check')},
  EO, 40, 20,
  dict(candor=(V, "'Seasonal' cuts that were not seasonal"), fairness=(V, 'Lost nearly a day a week; on-call by text'), voice=(B, 'Never consulted; now organizing a union'), care=(A, 'Clinic navigator called her; counselor still helps her daughter')),
  'fairness', 'candor',
  'The resort cut more hours and put housekeepers on call by text the night before, calling it seasonal when it was not.',
  'Stable schedules, an honest reason for changes, and a voice through a union.'),
 'r25': ("""The county started an interpreter phone line in Vietnamese. When I had the follow-up for my stomach, the clinic used it, and for the first time I understood what the doctor said. The insurance still denied one test, but the navigator helped me appeal and we won.

The police started a walking patrol near the shops after our association asked. My mother walks to the store again.

The school is still wonderful. My daughter got into Davis like her brother.""",
  "Charlie's trust in health care rose once a Vietnamese interpreter line and a navigator made care understandable, and a walking patrol requested by her business association eased her fear for her mother.",
  {HE: entry(55, 'medium', 'directional', 'Vietnamese interpreter line; navigator won an insurance appeal'),
   PS: entry(55, 'medium', 'directional', 'Walking patrol added after business association asked')},
  HE, 45, 30,
  dict(candor=(A, 'For the first time she understood what the doctor said'), accountability=(A, 'Navigator helped her win an insurance appeal'), voice=(A, 'Police added a patrol after the association asked'), care=(A, 'Her mother walks to the store again')),
  'voice', 'care',
  'With a new Vietnamese interpreter line and a navigator, she understood her doctor for the first time and won an insurance appeal.',
  'Keep interpreters and navigators available, and keep listening to the association.'),
 'r24': ("""The department is rebuilding. We started publishing our forecasts with the uncertainty ranges right on the front page, plain language, and the board agreed to stop editing the caveats out. It took a public fight. Our budget was restored after the clinic reopenings showed results.

The flood season was quiet. Our emergency operations team ran two drills with the schools.

I'm still careful about what reaches the press conference, but I'm less cynical than I was.""",
  "Megan's trust in how public health science is communicated recovered after the board agreed to publish forecasts with their uncertainty intact and restored her department's budget.",
  {HE: entry(80, 'high', 'directional', 'Forecasts now published with uncertainty; budget restored', risk='low')},
  HE, 95, 80,
  dict(competence=(A, 'Emergency operations drills with schools'), candor=(A, 'Forecasts published with uncertainty intact'), accountability=(A, 'Budget restored after clinic results')),
  'candor', 'candor',
  'After a public fight, the board agreed to publish health forecasts with their uncertainty intact and restored the department’s budget.',
  'Leaders keep the caveats in, even when the news is unwelcome.'),
}

# ---------------- new residents ----------------
NEW = [
 ('r26', 'Rafael, farmworker crew leader', """I run a crew of twelve in the strawberry fields. I've done this for eleven years. The workers trust me because I don't lie to them about the pay or the hours.

This fall the heat was bad, and the state rules say we stop at a certain temperature. The county sent texts in Spanish, which is new. But the grower wanted to finish the field. I stopped my crew anyway and the grower was angry. Nobody from the state came to check.

The sheriff has a new deputy who speaks Spanish. He gave me his card. I haven't called him. People still worry. One man on my crew got a ticket for a broken taillight and was asked where he lives. Maybe it means nothing.

The clinic in town is better now. The navigator helped two of my workers.

My kids are in school here and they are doing well.

I get news from the radio and from the other crew leaders. We have a WhatsApp group.""",
  "Rafael is a protective crew leader whose trust depends on who enforces rules in the fields; he values new Spanish-language outreach but is not yet ready to rely on the sheriff.",
  {PS: entry(35, 'medium', 'directional', 'Has the new deputy’s card but has not called; crew still wary'),
   HE: entry(60, 'medium', 'directional', 'Navigator helped two workers'),
   ED: entry(60, 'medium', 'directional', 'Kids doing well in local schools', behavioral=False),
   EO: entry(30, 'high', 'directional', 'Grower pushed crew to work in heat; no state check')},
  PS, 40, 10,
  dict(fairness=(V, 'Grower pushed past heat limits; nobody enforced the rule'), accountability=(V, 'No state inspector came'), voice=(A, 'County heat texts now come in Spanish'), care=(B, 'Navigator helped workers; grower angry he stopped')),
  'accountability', 'candor',
  'During a heat wave he stopped his crew as the rules require; the grower was angry and no one from the state came to check.',
  'Someone actually enforces the heat rules in the fields.'),
 ('r27', 'Joan, retired nurse and church volunteer', """I was a nurse at the regional hospital for thirty-five years. Now I drive older people from my church to appointments.

The best thing that has happened this year is the clinic reopening in the valley with the navigator. I've watched people who wouldn't go to a doctor go because Lupe called them. She knows everybody's grandmother.

What still bothers me is the billing. I sat with a woman who got three bills for one visit. The navigator fixed it, but she shouldn't have had to.

The sheriff and the fire department have always been good to our seniors.

I read the paper and talk to everyone at church. I can usually tell which rumors are wrong because I know the people involved.""",
  "Joan is a trusted health broker for older residents who credits the clinic navigator with bringing people back to care while remaining critical of confusing billing.",
  {HE: entry(65, 'high', 'directional', 'Navigator brought reluctant seniors back to care'),
   PS: entry(70, 'medium', 'directional', 'Sheriff and fire department good to seniors', behavioral=False),
   ED: entry(50, 'low', 'insufficient', ''),
   EO: entry(45, 'medium', 'directional', 'Seniors confused and burdened by billing', behavioral=False)},
  HE, 70, 30,
  dict(care=(A, 'Navigator calls people who would not otherwise go'), candor=(V, 'Three bills for one visit, never explained'), competence=(A, 'Thirty-five years seeing good clinical care')),
  'care', 'care',
  'She watched seniors who avoided doctors return to care because the new clinic navigator called them personally.',
  'Bills that are clear the first time, so a navigator is not needed to fix them.'),
 ('r28', 'Andre, rideshare driver', """I drive for two apps, mostly evenings and airport runs. Last month one of them changed how it pays for airport trips. I found out when my weekly total dropped by a hundred and forty dollars. There was an email. It said the change would "improve earnings opportunities."

I don't trust the apps. I trust the other drivers. We have a group chat where we warn each other.

I went back to the community college for an HVAC certificate. The instructor is great and there's a job board.

The police are fine with me. I've been pulled over once in four years.

I don't go to the doctor. I don't have insurance that's worth anything.""",
  "Andre distrusts the platforms that set his pay and relies on fellow drivers; he is investing in a trade certificate at the community college as a way out.",
  {EO: entry(20, 'high', 'directional', 'App cut airport pay; weekly total down $140'),
   ED: entry(70, 'medium', 'directional', 'HVAC certificate program and job board'),
   PS: entry(55, 'low', 'directional', 'Few police contacts; no problems', behavioral=False),
   HE: entry(40, 'low', 'directional', 'Avoids doctors; inadequate insurance')},
  EO, 50, 40,
  dict(candor=(V, "Pay cut described as 'improving earnings opportunities'"), fairness=(V, 'Pay changed with no say'), competence=(A, 'Instructor and job board at the college')),
  'candor', 'competence',
  "An app cut his airport pay without warning and called it an 'earnings opportunity'; he lost $140 that week.",
  'Pay changes explained in advance, in plain numbers.'),
 ('r29', 'Sofia, first-year teacher', """I started teaching fourth grade at Bayview in August. I love it. The other teachers took me in, and the principal visits my room every week.

I commute fifty minutes each way because I can't afford anything closer. I've heard about the teacher housing plan. If it doesn't happen, I don't know if I can stay more than two years.

I like that the district publishes reading data now. My class's numbers will be on there. That's scary, but fair.

I'm on my parents' health insurance until I'm twenty-six.

I get my news from Instagram and from my teacher friends. I try to check things that sound too extreme.""",
  "Sofia is an early-career teacher who trusts her school and welcomes the district's transparency, but housing costs may decide whether she stays.",
  {ED: entry(75, 'high', 'directional', 'Principal visits weekly; values published reading data'),
   EO: entry(30, 'high', 'directional', 'Fifty-minute commute; cannot afford local rent'),
   HE: entry(50, 'low', 'insufficient', ''),
   PS: entry(50, 'low', 'insufficient', '')},
  EO, 60, 40,
  dict(candor=(A, 'District publishes reading data, including her class'), fairness=(V, 'Cannot afford to live where she teaches'), care=(A, 'Colleagues took her in; principal visits weekly')),
  'fairness', 'care',
  'A first-year teacher who loves her school commutes fifty minutes each way because she cannot afford rent nearby.',
  'Teacher housing gets built before she has to leave.'),
 ('r30', 'Hoa, business association coordinator', """I coordinate the Vietnamese business association. Most of our members own nail salons, restaurants, and small shops.

Last spring our members were afraid for their parents after the attacks on Asian elders in the news. We asked the police for a walking patrol and they said yes. The officer learned some Vietnamese words. Our parents feel safer walking now.

The county interpreter line has also helped many members at the clinic.

The banks are still hard. Two members were turned down for loans even with good records, then approved after we helped them reapply.

I trust the people in our association and our temple. I read Vietnamese news and the local paper.""",
  "Hoa is a community broker whose trust grew when police and the county responded to her association's requests, while banks remain a barrier for members.",
  {PS: entry(65, 'high', 'directional', 'Police added the walking patrol the association asked for'),
   HE: entry(60, 'medium', 'directional', 'County interpreter line helping members at the clinic', behavioral=False),
   EO: entry(40, 'medium', 'directional', 'Members denied loans until association helped reapply'),
   ED: entry(50, 'low', 'insufficient', '')},
  PS, 60, 35,
  dict(voice=(A, 'Police acted on the association’s request'), care=(A, 'Officer learned Vietnamese words; elders walk again'), fairness=(V, 'Members denied loans until the association stepped in')),
  'voice', 'care',
  'When her association asked for a walking patrol to protect elders, the police said yes and the officer learned some Vietnamese.',
  'Banks treat members the way police now respond to the association.'),
]

profiles2 = []
order = ['r1','r2','r4','r6','r7','r9','r10','r11','r12','r14','r15','r19','r20','r23','r24','r25']
for i, pid in enumerate(order):
    w1 = by_id[pid]
    desc, summ, dom, focus, info, spat, mech, piv, basis, story, repair = RETURNING[pid]
    ds = copy.deepcopy(w1['domainScores']); ds.update(dom)
    assert ds[focus]['evidence_status'] != 'insufficient', pid
    m = mechs(mech); assert m[piv]['status'] != 'absent', pid
    profiles2.append({"id": pid, "panelCode": 'CAR-P%02d' % (int(pid[1:])), "name": w1['name'], "desc": desc,
        "domainScores": ds, "focusDomain": focus, "infoLevel": info, "spatial": spat, "personaSummary": summ,
        "mechanisms": m, "pivotalMechanism": piv, "trustBasis": basis, "trustStory": story, "repairCondition": repair,
        "humanReview": {"status": "unreviewed", "note": "", "reviewedAt": None}})
for pid, name, desc, summ, dom, focus, info, spat, mech, piv, basis, story, repair in NEW:
    m = mechs(mech); assert m[piv]['status'] != 'absent', pid
    assert dom[focus]['evidence_status'] != 'insufficient', pid
    profiles2.append({"id": pid, "panelCode": 'CAR-P%02d' % (int(pid[1:])), "name": name, "desc": desc,
        "domainScores": dom, "focusDomain": focus, "infoLevel": info, "spatial": spat, "personaSummary": summ,
        "mechanisms": m, "pivotalMechanism": piv, "trustBasis": basis, "trustStory": story, "repairCondition": repair,
        "humanReview": {"status": "unreviewed", "note": "", "reviewedAt": None}})
for p in profiles2:
    assert set(p['domainScores']) == {PS, HE, ED, EO}, p['id']
out = {"schema": "community-trust-profile-v6-waves", "communityName": "Carmel", "profiles": profiles2}
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print('wave 2 profiles:', len(profiles2), '| returning', len(order), '| new', len(NEW))
