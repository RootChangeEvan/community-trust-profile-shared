"""Alder Bend: 40 invented demo stories (December 2026).

Everything here is fictional: the town, the people, the institutions and the
stories. Written to show what the Trust Cube can find, not field data.

Each story ends with the storyteller's answer to the interviewer's question
"If you needed help unexpectedly, how many people in your community, outside
your household, could you count on to help you in person?" The interviewer
classifies connectedness from that answer and the story:
6 or more = deeply connected, 3-5 = moderately, 1-2 = lightly, none = isolated.

Shared places in the stories (all invented): Eastside Clinic (in-person
interpreters replaced by a phone line), the Main Street pharmacy (closed in
the spring), Lincoln Elementary (the school board voted to close it), the
Harlow cannery (closed last year), the River Road warehouse (shifts by app),
Officer Lena Park (community liaison officer), the promotoras (community
health workers) from St. Brigid's, the online-only workforce center, the city
permit office, the skate park, Route 4 bus (cut), Alder Bend Community College.

Fields of S(): key, name, background (age, gender, years, income, language,
children, education, connectedness), help count, focus domain, scores
(public safety, health, education, economic opportunity), evidence lines
(a leading ~ marks mixed evidence), mechanisms ("key+" earned, "key-" broken,
"key*" both), pivotal mechanism, trust basis, trust story, repair condition,
summary, story text.
"""

STORIES = []

def S(key, name, bg, count, focus, scores, evidence, mechs, pivotal, basis, trust_story, repair, summary, text):
    STORIES.append(dict(key=key, name=name, bg=bg.split(), count=count, focus=focus, scores=scores,
                        evidence=evidence, mechs=mechs, pivotal=pivotal, basis=basis,
                        trust_story=trust_story, repair=repair, summary=summary, text=text.strip()))

S('a1', 'Marisol, line cook', '30_44 woman under_5 hourly_gig spanish yes hs_or_less lightly_connected', 2, 'health',
  (45, 25, 40, 20),
  ('~Police polite at a traffic stop, but she would not call them for a neighbor problem',
   'Left the clinic without understanding her son\'s asthma plan after the phone interpreter dropped',
   '~Likes her son\'s teacher; afraid Lincoln closing means a long walk',
   'Hours cut with a day\'s notice; tips shared unevenly'),
  'care-:Phone interpreter dropped twice and nobody came to help|fairness-:Hours cut with a day\'s notice|voice-:No one asked parents about closing Lincoln',
  'care', 'care',
  'The clinic replaced its interpreter with a phone line; the call dropped twice and she left not knowing how to use her son\'s inhaler.',
  'A person who speaks Spanish in the room when her son is seen.',
  'Marisol\'s trust is thin and practical. A failed interpreter call at the clinic left her unsure how to care for her son, and her restaurant hours change without warning. She likes her son\'s teacher but has no one to ask how the system works.',
  """
We came to Alder Bend three years ago because my husband's cousin said there was work. I cook breakfast at a diner on the highway. The manager posts the schedule on Sunday night, and twice this month he cut my hours with one day's notice.

My son Mateo has asthma. In the spring the Eastside Clinic stopped having the interpreter lady in the room. Now they put a phone on the table. The call dropped two times while the doctor was explaining the inhaler. The doctor was in a hurry, so I said yes, yes, I understand. I didn't. I watched a video at home to learn how to use it.

Mateo's teacher at Lincoln is very kind. She sends notes in Spanish. But now they say Lincoln will close and he'll go to the school across the highway. Nobody asked us.

The police stopped me once for a broken taillight. The officer was polite. Still, if my neighbor plays music all night, I don't call. I don't want problems.

If something happened suddenly, I could count on two people: my husband's cousin and the woman upstairs who watches Mateo sometimes.
""")

S('a2', 'Teresa, retired school secretary', '65_plus woman 15_plus retired english no some_college deeply_connected', 10, 'education',
  (75, 70, 50, 55),
  ('Calls Officer Park directly; trusts the liaison program she helped start',
   'Neighbors drive her to the pharmacy twelve miles away since Main Street closed',
   '~Respects teachers, angry the board decided Lincoln before the public meeting',
   'Pension steady; worries about young families\' rents'),
  'care+:Officer Park checks on seniors on her street|candor-:Board had already decided on Lincoln before hearing the public|voice-:Three-minute comment limit at the board meeting',
  'candor', 'care',
  'She spoke at the school board meeting about Lincoln and later learned the closure had been decided a month earlier.',
  'The board publishes its options and the numbers before it decides, and comes back to explain.',
  'Teresa has deep roots and a long list of people she can call, which buffers her from the pharmacy closure and keeps her confident in local police. Her distrust is aimed at the school board, which she believes decided Lincoln\'s fate before listening.',
  """
I was the secretary at Lincoln Elementary for twenty-six years. I know half this town because I took their temperature in the front office when they were seven.

So you can imagine how I feel about the closure. I went to the board meeting with forty other people. We each got three minutes. Afterwards a board member told me in the parking lot that it had been settled a month ago. Then why have the meeting? The teachers are wonderful, but the board treated us like an audience.

Other things are fine for me. When the Main Street pharmacy closed, my neighbor Gloria started driving me to the one on the highway, and I drive her to the eye doctor. Officer Lena Park comes to our block party every summer and knows which of us live alone. I have her cell number.

My pension is steady. I worry more about the young families. My grandniece pays more than half her paycheck in rent.

If I needed help tomorrow? Ten people, easily. Probably more. Gloria, my church group, the Lopez family next door, former parents who still call me Mrs. T.
""")

S('a3', 'Darnell, app delivery driver', '18_29 man 5_14 hourly_gig english no some_college isolated', 0, 'public_safety',
  (15, 35, 45, 20),
  ('Searched at the skate park; car break-in report went into an online form with no reply',
   '~Urgent care was fine but the bill was a surprise',
   'Took classes at the community college; liked one instructor',
   'App pay per delivery dropped; deactivation with no one to call'),
  'fairness-:Searched at the skate park while older people were not|accountability-:Online report got no response; app deactivation has no human|competence+:One college instructor helped him',
  'accountability', 'competence',
  'His car was broken into; the police told him to file online, and no one ever followed up.',
  'A real person who calls back, from the police and from the delivery app.',
  'Darnell works alone through an app and has no one nearby to lean on. His encounters with police and with the delivery platform both end in silence, which hardens his distrust. A single good college instructor is his one bright spot.',
  """
I deliver food through an app. Most days I don't talk to anyone except to say "here you go." The app changed the pay last spring and now I make about four dollars less an hour, and there's no one to ask why.

Two summers ago I was at the skate park with some friends and officers came through and searched our bags. Not the old guys walking dogs, just us. Last winter somebody broke my car window and took my phone mount and my jacket. I called the police and they told me to file a report online. I did. Nobody ever called.

I took two classes at the community college. Mr. Okafor in the math class stayed late to help me, and I passed. I want to go back but I can't afford to stop working.

I went to urgent care for a sprained wrist. They were fine, but the bill came three months later and it was way more than they said.

If something happened suddenly? Honestly, nobody here. My mom is in another state. My friends from the skate park moved away. I'd figure it out.
""")

S('a4', 'Hector, former cannery mechanic', '45_64 man 15_plus looking spanish yes hs_or_less moderately_connected', 4, 'economic_opportunity',
  (60, 60, 40, 15),
  ('Officer Park helped his son after a fender bender; respectful',
   'The promotoras from St. Brigid\'s helped him enroll in coverage after the layoff',
   'Daughter\'s school is closing; he heard about it on Facebook first',
   'Workforce center went online-only; applications vanish, no human to talk to'),
  'accountability-:Online workforce center, applications disappear|care+:Promotoras helped him enroll in coverage|candor-:Heard about Lincoln on Facebook before the district told parents',
  'accountability', 'care',
  'After the Harlow cannery closed, the workforce center moved online and none of his forty applications got an answer.',
  'A person at the workforce center who knows his skills and calls employers.',
  'Hector lost a steady job when the cannery closed and now faces an online job system that never answers. His few close ties, including the church promotoras, keep his health care and his view of police steady. Economic opportunity is where his trust has collapsed.',
  """
I fixed machines at the Harlow cannery for nineteen years. When it closed, they gave us a paper with the website of the workforce center. The office downtown closed, too. Now everything is online. I filled out forty applications. Forty. Not one call.

I can fix any conveyor belt you show me, but the computer asks for a resume in a format I don't understand. My daughter helps at night after her homework.

When the insurance ended, the promotoras from St. Brigid's sat with me after Mass and helped me sign up for coverage. One of them, Doña Carmen, called me two weeks later to make sure the card came.

My youngest is at Lincoln. I found out it was closing from a Facebook post before the school sent anything.

My son had a small accident last year and Officer Park came. She was respectful and explained everything to him in Spanish. I appreciated that.

If I needed help suddenly, four people: my compadre, Doña Carmen, my neighbor Rubén, and my brother-in-law across town.
""")

S('a5', 'Anh, nail salon owner', '45_64 woman 5_14 self_employed other no hs_or_less moderately_connected', 3, 'economic_opportunity',
  (60, 45, 50, 30),
  ('Police came quickly when her salon window was broken',
   '~Video interpreter in Vietnamese worked once, failed once',
   'No children at home; nieces did well at the high school',
   'Permit office lost her renewal twice; fined for the delay'),
  'competence-:Permit office lost her renewal paperwork twice|fairness-:Fined for a delay the office caused|care+:Police came within ten minutes for the broken window',
  'fairness', 'care',
  'The city permit office lost her salon license renewal twice and then fined her for being late.',
  'The permit office tracks paperwork and waives fines when the delay is theirs.',
  'Anh\'s trust follows whether systems work for a small business owner. Police responded fast when she needed them, but the permit office\'s mistakes and fines feel unfair. Language makes health care uneven for her.',
  """
I have owned my nail salon on Main Street for eight years. Before that I worked in someone else's salon in the city.

This year the permit office lost my license renewal two times. I brought the papers in person, with copies. Then they sent me a letter that I was late and must pay a fine of three hundred dollars. I went in to explain, and the man said he cannot change it, I must write a letter. The delay was theirs.

When somebody threw a rock through my window last fall, the police came in ten minutes. The officer was kind and walked around the block to look. That was good.

At the clinic they have a video interpreter now. One time it was a Vietnamese man and it was fine. The next time they could not find Vietnamese and they used my niece on the phone. I don't want my niece to know my health.

My nieces went to Alder Bend High and both went to college. The teachers were good to them.

If I needed help suddenly, three people. My sister, my niece, and Mrs. Hoa who has the bakery next door.
""")

S('a6', 'Jordan, community college student', '18_29 other under_5 student english no some_college lightly_connected', 1, 'public_safety',
  (25, 45, 65, 35),
  ('Harassed downtown; officer shrugged it off',
   '~Campus health center helpful, but long wait for counseling',
   'Community college counselor and instructors have been supportive',
   'Part-time campus job; worries no local jobs after graduating'),
  'care-:Officer dismissed harassment report|competence+:College counselor built a plan with them|voice+:Student government listened about bus cuts',
  'care', 'competence',
  'When Jordan reported being harassed downtown, the officer said it was "just words" and drove off.',
  'Officers take harassment reports seriously and follow up.',
  'Jordan is new, young and has only one person nearby to call. The community college has earned real trust, while a dismissive police response downtown left them feeling unprotected. They doubt the local economy has a place for them.',
  """
I moved to Alder Bend two years ago for the community college's nursing prerequisites. Rent is cheaper than the city, which is the only reason.

The college has been the best part. My counselor, Ms. Reyes, sat down with me and mapped out every class I need. When Route 4 got cut, a lot of us couldn't get to evening classes, and student government got the college to run a shuttle. They actually listened.

Downtown is different. Last fall two guys followed me from the bus stop yelling things about how I look. I flagged down a patrol car. The officer said it was "just words" and that I should walk somewhere else. Then he left. I don't go downtown after dark anymore.

The campus health center is nice but the wait for counseling is six weeks.

I work at the campus library. I don't see any jobs here for after I finish, so I'll probably leave.

If I needed help in person, suddenly? One person. My roommate, Dev. That's it.
""")

S('a7', 'Walter, retired machinist', '65_plus man 15_plus retired english no hs_or_less isolated', 0, 'health',
  (40, 15, 45, 45),
  ('~Police fine when he called about a prowler, slow to arrive',
   'Pharmacy closed; Route 4 cut; went without his heart pills for nine days',
   'No children at home; thinks the schools are fine',
   'Pension and Social Security cover him; prices are up'),
  'care-:Pharmacy closed with no plan for people without cars|candor-:Told the bus cut would not affect seniors|competence-:Mail-order pills arrived late',
  'care', None,
  'When the Main Street pharmacy closed and the bus was cut, he went nine days without his heart medication.',
  'Someone checks that people without cars can still get their medicine.',
  'Walter lives alone and has no one he can call, so the pharmacy closure and bus cut hit him hard. His health trust is the lowest in the roster. The rest of his views are middling and quiet.',
  """
My wife passed four years ago. Our son is in Arizona. I've been in this house forty-one years, but the neighbors I knew are gone, and the new ones keep to themselves.

When the Main Street pharmacy closed, they said, "Use the one on the highway or get mail order." I don't drive anymore since the cataracts. They cut the Route 4 bus the same month. The mail order took nine days the first time and I went without my heart pills that whole time. When I called the clinic they said I should have planned ahead.

The county said the bus cut wouldn't affect seniors because there's a dial-a-ride. You have to call two days ahead, and half the time the line is busy.

I called the police once about someone in my yard at night. They came, but it took about forty minutes. Nice enough young man.

I don't have opinions about the schools. My son went to Lincoln, and he turned out fine.

The pension and the Social Security cover me if I'm careful.

If I needed help in person suddenly? No one, really. I'd call 911 and hope.
""")

S('a8', 'Lupe, home health aide', '45_64 woman 15_plus hourly_gig spanish yes hs_or_less deeply_connected', 8, 'economic_opportunity',
  (65, 70, 50, 25),
  ('Knows Officer Park from church; police helped a client who fell',
   'Promotora herself on weekends; trusts the clinic nurses she works beside',
   '~Kids\' teachers good; closure decision poorly explained',
   'Agency pays per visit, not drive time; no raise in four years'),
  'fairness-:Agency does not pay for drive time between clients|care+:Clinic nurses and promotoras work together|candor-:District never explained the Lincoln numbers',
  'fairness', 'care',
  'Her home care agency pays her per visit, not for the hours she drives between clients, and has not raised pay in four years.',
  'Pay for drive time and a raise that keeps up with rent.',
  'Lupe is deeply woven into her neighborhood and church, and she trusts local police and health workers she knows by name. Her distrust is economic: the agency that employs her does not count the hours she actually works.',
  """
I take care of old people in their homes. Six clients a day, spread all over the valley. The agency pays me for each visit, but not for the driving between them. Some days that's two hours I'm not paid for. No raise in four years.

On weekends I'm one of the promotoras at St. Brigid's. We help people sign up for insurance and go with them to the clinic. Since the clinic took out the interpreters, a lot of people ask us to come along. The nurses there are good; they call us when someone doesn't come back.

I know Officer Park from church. When one of my clients fell and I couldn't lift her, the officers came fast and were very gentle with her.

My two youngest go to Lincoln. The teachers are like family. The district says they have to close it to save money, but they never showed us the numbers.

If I needed help, I could call eight people at least: my sisters, my comadres from church, the other promotoras, my neighbor Lorena.
""")

S('a9', 'Kevin, IT manager at the regional hospital', '30_44 man under_5 salaried english yes ba_plus lightly_connected', 2, 'education',
  (45, 50, 35, 60),
  ('~Never needed police; reported a package theft online and heard nothing',
   '~Trusts the hospital where he works; less sure about the clinic system',
   'District posted Lincoln numbers that did not add up; no answer to his emails',
   'Good salary; housing costs high'),
  'candor-:District\'s budget numbers did not add up and emails went unanswered|accountability-:No one owned the decision|competence*:Hospital IT works, county systems do not',
  'candor', 'competence',
  'He found errors in the district\'s budget slides about closing Lincoln, emailed the board three times and never got a reply.',
  'The district corrects its numbers in public and answers parents\' questions.',
  'Kevin is a newcomer with a good salary but few local ties. He trusts systems that show their work and loses trust in those that don\'t, which is why the school district\'s unanswered emails about Lincoln sting.',
  """
We moved here for my job at the regional hospital two years ago. I run the IT department. My wife works remotely. We have a first grader at Lincoln.

When the board announced the closure, they posted a slide deck with the budget. I do spreadsheets for a living. The enrollment numbers on slide six didn't match slide eleven, and the savings were counted twice. I emailed the board, politely, three times. No reply. At the meeting they said questions should go by email.

I like Mr. Ellis, our son's teacher, a lot. That isn't the issue.

The hospital is a well-run place. The county side, the clinic scheduling system, is a mess.

I've never needed the police. Someone took a package off our porch and I filed online. Nothing came of it, which I suppose I expected.

We're fine financially, but a house here costs what it did in the city.

If something happened suddenly? Two people. Our neighbor Dave, and one of the dads from soccer. We're still new.
""")

S('a10', 'Graciela, packing house worker', '30_44 woman under_5 hourly_gig spanish yes hs_or_less isolated', 0, 'health',
  (30, 15, 35, 20),
  ('Afraid to call the police; does not know who to trust',
   'Clinic interpreter line misunderstood her; she got the wrong dose instructions',
   'Daughter\'s teacher kind, but notices come only in English',
   'Seasonal packing shifts; paid late twice'),
  'care-:Interpreter line mistranslated her daughter\'s dose|candor-:School notices only in English|fairness-:Paycheck late twice with no explanation',
  'care', None,
  'A phone interpreter at the clinic mistranslated her daughter\'s medicine dose; she found out only when the pharmacist caught it.',
  'An interpreter in the room, and written instructions in Spanish.',
  'Graciela is new, works shifting seasonal hours and has no one in town to count on. She meets every system alone, and the clinic\'s phone interpreter nearly caused a medication error. Her trust is low across the board.',
  """
I came with my two daughters a year and a half ago. I work at a packing house on River Road when there is fruit. When there isn't, nothing.

My little one had an ear infection. At the Eastside Clinic they used the phone for interpreting. The man on the phone said the medicine was two spoons. At the pharmacy on the highway, the pharmacist looked at the bottle and said, no, half a spoon. If she hadn't looked, I would have given my daughter four times too much. I cried in the car.

The school sends papers home only in English. My daughter's teacher is very sweet, but I can't read what they want me to sign.

Twice this year the paycheck came a week late. The supervisor said it was the office.

I don't call the police. I don't know anyone here who could tell me if it's safe.

If I needed help suddenly, there is no one. Only my daughters, and they're little. Everyone I know is back in Michoacán.
""")

S('a11', 'Sam, college freshman and soccer coach', '18_29 man 15_plus student english no hs_or_less deeply_connected', 7, 'public_safety',
  (65, 65, 70, 45),
  ('Officer Park coaches with him in the youth league; trusts her, less sure about other officers',
   'Team doctor and clinic sports physicals free for league kids',
   'Teachers wrote him recommendation letters; started at the community college',
   '~Part-time jobs easy to find, real careers hard'),
  'care+:Officer Park shows up at every game|fairness*:Friends searched at the skate park; he never is|competence+:Teachers helped with college applications',
  'care', 'care',
  'Officer Park helps coach his youth soccer team, and when his friend was stopped she came over and calmed things down.',
  'More officers like Park who know kids by name.',
  'Sam grew up here and is surrounded by coaches, teachers and family friends. He trusts police more than most young people in the roster because he knows an officer personally, though he sees friends treated differently.',
  """
I've lived here my whole life. I'm a freshman at the community college and I coach the under-10 team in the youth soccer league.

Officer Lena Park is our assistant coach. She's there every Saturday. When my friend Luis got stopped walking home from a game, she drove over and talked to the other officer, and it was fine. I know it's different for guys who don't know her. My friends got their bags searched at the skate park and I never have. I think about that.

My high school teachers wrote my recommendation letters and one of them drove me to my placement test. The college has been easy to get into and cheap.

The league gets free sports physicals at the Eastside Clinic, and the nurses are great with the kids.

Jobs: I work at the hardware store part time. Paul, the owner, is great. But for a real career, most people I know leave.

If I needed help suddenly? Seven at least. My parents' friends, my coaches, Paul, Officer Park, my teammates.
""")

S('a12', 'Denise, clinic nurse', '45_64 woman 15_plus salaried english yes ba_plus deeply_connected', 9, 'health',
  (70, 55, 45, 65),
  ('Works with police on wellness checks; they show up',
   '~Proud of her clinic, ashamed of the interpreter cut she argued against',
   'Teen at the high school; frustrated with the board\'s handling of Lincoln',
   'Stable union job'),
  'voice-:Clinic managers ignored nurses on the interpreter cut|candor+:She tells patients the truth about the wait|care+:Officers come quickly for wellness checks',
  'voice', 'care',
  'She and the other nurses warned management the phone interpreter line would fail Spanish-speaking patients; they cut the in-person interpreters anyway.',
  'Bring back in-person interpreters and let frontline staff weigh in on cuts.',
  'Denise is deeply connected and trusts most local institutions, but she sees health care from the inside. Her trust in her own clinic\'s leadership has dropped because they ignored nurses on the interpreter cut.',
  """
I've been a nurse at Eastside Clinic for seventeen years. I love that place, and I'm angry at it.

Last winter management replaced our two in-person interpreters with a phone service to save money. Every nurse signed a letter saying it would fail our Spanish-speaking families. They did it anyway. Now I see moms nodding along to a phone that keeps cutting out, and I know they didn't understand. We had a near miss on a child's dosage. I tell patients the truth: if you don't understand, make me stop.

I do wellness checks with the police sometimes, for elderly patients who don't answer. They come quickly, and Officer Park especially knows the families.

My son is a junior at the high school. Lincoln closing doesn't affect us directly, but the way the board did it bothers me. Decide first, listen later.

I have a union job and we're comfortable.

If I needed help suddenly, nine people at least. My sister, my church friends, my coworkers, neighbors on both sides.
""")

S('a13', 'Tomás, roofing contractor', '30_44 man 5_14 self_employed spanish yes hs_or_less moderately_connected', 5, 'economic_opportunity',
  (55, 60, 45, 30),
  ('~Police fine; slow on a tool theft',
   'Promotoras helped his family sign up for coverage',
   '~Kids\' teachers good; Lincoln closure means a longer drive',
   'Permit office backlog cost him two jobs; big contractors seem to get through faster'),
  'fairness-:Big contractors\' permits move faster|competence-:Permit office lost track of his application|care+:Promotoras followed up',
  'fairness', 'care',
  'His roofing permits sat for six weeks while a large contractor\'s were approved in days; he lost two jobs.',
  'Permits handled in order, with a clear timeline.',
  'Tomás runs a small roofing business and believes the permit office favors big contractors. His family\'s health care and his view of police are steady thanks to a handful of people he trusts.',
  """
I have a small roofing business, me and three guys. Eight years in Alder Bend.

Since spring the permit office is very slow. My permits for two roofs sat for six weeks. Meanwhile the big company from the city got theirs in four days. I know because the same inspector told me. I lost both jobs. When I asked, they said the system is "first in, first out." It isn't.

Somebody stole tools from my truck. The police took the report on the phone. Nothing happened, but they were polite.

The promotoras from St. Brigid's helped my wife and kids get insurance. They called to check we were okay. That's how it should be.

My kids go to Lincoln. Next year they go across the highway. Okay, we'll drive.

If I needed help suddenly, five people: my three workers, my brother, my compadre.
""")

S('a14', 'Elena, warehouse picker', '18_29 woman under_5 hourly_gig spanish yes hs_or_less lightly_connected', 1, 'economic_opportunity',
  (30, 30, 35, 15),
  ('Officers asked for ID at the bus stop; feels watched',
   'Clinic interpreter line was hard to follow during her pregnancy visits',
   'Toddler on the waitlist for Head Start for a year',
   'Scheduling app changes her shifts overnight; she can\'t plan childcare'),
  'fairness-:App changes shifts overnight with no recourse|care-:Interpreter line during prenatal care|accountability-:No person to talk to at the warehouse',
  'accountability', None,
  'The warehouse scheduling app moved her shifts overnight three times in a month; there is no supervisor to talk to.',
  'Schedules posted two weeks ahead and a person to talk to about changes.',
  'Elena is young, new and juggling a toddler with app-assigned warehouse shifts. She has one person to call, and in each system she meets, warehouse, clinic and police, she feels managed rather than heard.',
  """
I pick orders at the River Road warehouse. The shifts come through an app. Three times last month the app moved my shift in the middle of the night, from day to evening. I have a two-year-old. Who watches him at 6 p.m.? There's no supervisor to call. You send a message in the app and it says "we'll get back to you."

When I was pregnant I went to the Eastside Clinic. They use a phone for interpreting now. It was hard to follow, and I was embarrassed to ask again.

My son has been on the waiting list for Head Start for a year.

Two times officers asked for my ID at the bus stop. I wasn't doing anything, just waiting.

I came here at nineteen with my boyfriend. We're not together now.

If I needed help suddenly, one person. My friend Yesica from the warehouse. She has her own kids, so maybe.
""")

S('a15', 'Bill, retired mail carrier', '65_plus man 15_plus retired english no hs_or_less deeply_connected', 12, 'public_safety',
  (80, 65, 55, 55),
  ('Knows every officer; neighborhood watch works with Officer Park',
   '~Pharmacy closure an annoyance; neighbors and his daughter drive him',
   'Grandkids at Lincoln; disappointed, but thinks the teachers will land on their feet',
   'Pension fine; worries about the young people leaving'),
  'care+:Police respond to the neighborhood watch|competence+:Officers solved a string of mailbox thefts|voice-:County never asked seniors about the bus cut',
  'competence', 'care',
  'The neighborhood watch he runs worked with Officer Park to catch the person stealing from mailboxes on his old route.',
  'Keep the liaison program funded.',
  'Bill knows nearly everyone after decades as a mail carrier. His trust in police is the highest in the roster, built on the watch group he runs. The pharmacy closure barely touches him because so many people help.',
  """
I carried mail in Alder Bend for thirty-two years. I can tell you who lives in every house on the east side, or who used to.

I run the neighborhood watch. Last year somebody was stealing checks out of mailboxes on my old route. We kept a log, gave it to Officer Park, and she and the detectives caught the guy in three weeks. That's what good police work looks like.

The pharmacy closing was a nuisance. My daughter picks up my prescriptions, or Teresa's neighbor Gloria does if I ask. I know people who don't have that, though.

Nobody asked the seniors before they cut the Route 4 bus.

My grandkids are at Lincoln. It's a shame. The teachers will find spots elsewhere, they're good.

The young people all leave for jobs. That's my worry.

If I needed help in a hurry? I'd say a dozen people. More. Half the east side owes me a favor.
""")

S('a16', 'Aisha, accountant', '30_44 woman 5_14 salaried english yes ba_plus moderately_connected', 4, 'education',
  (60, 60, 35, 65),
  ('Police responsive when her car was hit',
   'Pediatrician at the clinic excellent',
   'Volunteered on the district budget committee; her alternatives to closing Lincoln were ignored',
   'Steady job; could earn more in the city'),
  'voice-:Budget committee\'s alternatives were never presented to the board|candor-:Board said it had considered all options|competence+:Pediatrician careful and thorough',
  'voice', 'competence',
  'She joined the district\'s budget committee and helped draft three alternatives to closing Lincoln; the board never discussed them.',
  'The board presents the committee\'s alternatives in public and explains its choice.',
  'Aisha gave her time and expertise to the school district and saw it ignored, which turned her into the roster\'s sharpest critic of the board. Elsewhere her experiences have been good.',
  """
I'm an accountant at a firm in town. Two kids, one at Lincoln.

When the district said it might close a school, they asked for volunteers for a budget committee. I signed up. We met eight times. We wrote three alternatives to closing Lincoln: sharing a principal, renting the empty wing to the county, and phasing in the change over two years. At the board meeting, the superintendent said "all options were considered." Our report was never even mentioned. I checked the minutes.

I won't volunteer again. That's the cost.

Our pediatrician at the clinic, Dr. Shah, is wonderful. Careful, calls back with lab results herself.

When someone rear-ended me on Main Street, the police were there in minutes and very professional.

I could make more in the city. We stay because of the people.

If I needed help suddenly, four people: two neighbors, my friend from the committee, and my sister-in-law.
""")

S('a17', 'Rick, laid-off cannery supervisor', '45_64 man 15_plus looking english no some_college lightly_connected', 2, 'economic_opportunity',
  (45, 40, 45, 10),
  ('~Neutral on police',
   'Lost insurance; skipping his blood pressure checkups',
   'No kids at home; thinks the schools are okay',
   'Applied to forty jobs through the online workforce center; nothing. Severance gone'),
  'candor-:Cannery owners said the plant was safe until the week it closed|accountability-:Online workforce portal gives no feedback|care-:No one from the city followed up with laid-off workers',
  'candor', None,
  'Harlow\'s owners told workers the plant was safe until a week before they closed it; the workforce center he was sent to is a website.',
  'Real retraining with a person who knows local employers.',
  'Rick\'s life was built around the cannery, and its sudden closing broke his trust in employers and the job system. Without work or insurance he is drifting from health care too, and he has only two people he could call.',
  """
I supervised a shift at Harlow for twenty-two years. In March the plant manager stood up at a meeting and said the plant was safe, orders were good. The next month they announced the closing. A week's notice, basically.

The severance lasted four months. The city sent us to the workforce center, which turned out to be a website. I've put in forty applications. You click submit and it disappears. No one ever calls to say no, even.

My insurance ended with the job. I'm supposed to get my blood pressure checked every three months. I haven't been since summer.

The police? No complaints. Never had much to do with them.

My kids are grown. The schools here did right by them.

My wife and I divorced a few years back. Most of my friends were from the plant, and they've scattered looking for work.

If I needed help suddenly, two people: my buddy Gary from the plant and my ex-wife, honestly.
""")

S('a18', 'Maya, barista and art student', '18_29 woman 5_14 student english no some_college moderately_connected', 4, 'public_safety',
  (40, 60, 65, 40),
  ('~Saw friends searched at the skate park; one officer helpful when her bike was stolen',
   'Campus health center and the clinic both fine',
   'Community college art program welcoming',
   'Barista wages low; hours steady'),
  'fairness-:Police sweep of the skate park|care+:One officer found her stolen bike|competence+:Art instructors excellent',
  'fairness', 'competence',
  'She watched officers sweep the skate park and search her friends; months later a different officer tracked down her stolen bike.',
  'Treat young people at the skate park the way they treat adults downtown.',
  'Maya has a solid circle of friends and coworkers and is mostly positive about the college and health care. Her view of police is split between a sweep of the skate park and one officer who helped her.',
  """
I'm in the art program at the community college and I work at the coffee shop on Main.

The skate park is where everybody hangs out. Last summer police came through twice and searched people's bags. They said there were complaints about drugs. They didn't find anything. A couple of my friends won't go there now.

Then this spring my bike got stolen from outside work. A different officer, Officer Park, actually found it two weeks later at a pawn shop and brought it to me. So I don't know. It depends who you get.

The art instructors are amazing. One of them got my work into a show in the city.

I've been fine at the clinic. Normal stuff.

Coffee shop pay isn't great but the hours are steady and my boss is fair.

If I needed help, four people: my two roommates, my manager, and my friend Jo.
""")

S('a19', 'Ernesto, food truck owner', '45_64 man 15_plus self_employed spanish yes hs_or_less deeply_connected', 15, 'economic_opportunity',
  (65, 70, 50, 40),
  ('Police helpful at events; knows officers by name',
   'Promotoras and his church; clinic nurses know his family',
   '~Kids\' schools good; Lincoln decision poorly handled',
   'Permit office backlog delayed his second truck six months'),
  'competence-:Permit office lost track of his second truck application|care+:Promotoras help his workers|fairness-:Fees changed with no notice',
  'competence', 'care',
  'The permit office took six months to approve his second food truck and raised the fee halfway through without telling him.',
  'A permit office that gives timelines and keeps its fees fixed.',
  'Ernesto is one of the most connected people in town: church, business, soccer, family. That network keeps his trust in police and health care high. His frustration is the permit office, which slowed his business for months.',
  """
I have the taco truck by the park and, finally, a second truck by the college. Twenty years in Alder Bend.

The second truck took six months to approve. They lost my health inspection once. Then halfway through they raised the fee from four hundred to seven hundred and didn't tell me until I came to pay. I'm not a big company. That six months cost me a lot.

But I have good people around me. The promotoras help my workers sign up for insurance. When my wife had surgery, half of St. Brigid's brought food.

At the summer festival the police help us with parking and they always come buy tacos. I know most of them by name.

My kids went to Lincoln and the youngest is still there. The teachers are excellent. The board, I don't know. They don't explain.

If I needed help suddenly? Fifteen people. More. My workers, my compadres, the soccer dads, the church.
""")

S('a20', 'Carol, retired teacher', '65_plus woman under_5 retired english no ba_plus isolated', 0, 'health',
  (40, 20, 55, 50),
  ('~Police polite, but she doesn\'t know anyone',
   'Pharmacy closed months after she arrived; she doesn\'t drive at night; clinic phone tree endless',
   'A former teacher herself; impressed by the Lincoln staff when she volunteered once',
   'Pension adequate'),
  'care-:Pharmacy closure with no help for people without rides|competence-:Clinic phone tree drops her calls|candor-:Told the dial-a-ride would replace the bus',
  'care', None,
  'She moved here after her husband died; within months the pharmacy closed and the bus was cut, and she can\'t get through the clinic phone tree.',
  'A way for older people without rides to get prescriptions, and a person who answers the clinic phone.',
  'Carol is a newcomer and a widow who knows no one well enough to ask for help. Like other isolated seniors in the roster, she has the lowest trust in health care, while her views of the schools stay warm.',
  """
I taught third grade for thirty-four years in Sacramento. After my husband died, I sold the house and bought a small place here because it was affordable and quiet. Two years now.

It's quieter than I bargained for. I don't know my neighbors. I tried a church but it didn't take.

The Main Street pharmacy closed six months after I arrived. I can drive in daylight, but the highway pharmacy is twelve miles and my eyes are bad on that road. The clinic phone tree makes you press numbers for ten minutes and then drops you. I've given up on the patient portal.

They told us the dial-a-ride would replace the bus. You have to book two days ahead.

I volunteered to read at Lincoln once. The teachers were wonderful, overworked like we all were. It's a shame about the closure.

My pension is fine.

If I needed help in person? No one, if I'm honest. My daughter is four hours away.
""")

S('a21', 'Luis, rideshare driver', '30_44 man 5_14 hourly_gig spanish no some_college lightly_connected', 2, 'economic_opportunity',
  (40, 45, 45, 20),
  ('Stopped twice for "fitting a description"; polite but tense',
   '~Clinic fine when he goes; avoids it because of cost',
   'Took classes at the community college; dropped out when his hours changed',
   'App cut rates; deactivated for a week with no explanation'),
  'accountability-:Deactivated by the app with no human to appeal to|fairness-:Stopped twice for fitting a description|competence+:College instructors good',
  'accountability', 'competence',
  'The rideshare app deactivated him for a week with no explanation and no one to call.',
  'An appeal to a real person, and rates that cover gas.',
  'Luis drives for an app and has only two people he could call on. The app\'s unexplained deactivation and two police stops left him wary of anyone with power over him.',
  """
I drive for a rideshare app, mostly airport runs and the bars on weekends.

In August the app deactivated me for a week. No reason. I wrote to support five times and got the same automatic message. Then I was back on, and the rates were lower. Gas went up. I make less than two years ago, working more.

The police stopped me twice in my car this year. Both times, "you fit a description." They were polite, but my hands were shaking.

I took classes at the community college for accounting. Good teachers. But when my hours changed I couldn't make the evening class.

I don't go to the clinic unless I'm really sick, because I don't have insurance. When I go, it's fine.

If I needed help suddenly, two people: my cousin Raúl and my friend from the college.
""")

S('a22', 'Brianna, retail cashier and single mom', '18_29 woman 15_plus hourly_gig english yes hs_or_less moderately_connected', 3, 'education',
  (40, 55, 35, 25),
  ('~Police came for a domestic call at her neighbor\'s and handled it well; nervous around them otherwise',
   'Clinic good for her daughter',
   'Lincoln closing means her daughter loses the after-school program she depends on',
   'Hours cut below full-time so the store avoids benefits'),
  'care-:No plan for the after-school program|fairness-:Store keeps her at 29 hours to avoid benefits|candor-:District said families would be "supported" with no details',
  'care', None,
  'Lincoln\'s after-school program lets her work until 6; the district says families will be "supported" after the closure but won\'t say how.',
  'A guaranteed after-school spot at the new school, in writing.',
  'Brianna grew up here and has a few people to count on, but juggling a cashier job and a child leaves no slack. The Lincoln closure threatens the after-school program that makes her work possible.',
  """
I grew up here. I'm a cashier at the grocery store, and I have a six-year-old, Kaylee.

She's at Lincoln. The best thing about Lincoln is the after-school program until six. Without it I can't work my shift. The district says families will be "supported in the transition." What does that mean? I asked at the meeting and nobody could tell me if the new school has room in its program.

The store keeps me at 29 hours so they don't have to give me benefits. I asked for full time and the manager laughed, nicely.

Kaylee's doctor at the clinic is great.

The police came when my neighbor's boyfriend got violent. They were good with her. But I get nervous around cops in general.

If something happened suddenly, three people: my mom, my best friend Tasha, and my neighbor Mrs. Ortiz.
""")

S('a23', 'Paul, hardware store owner', '45_64 man 15_plus self_employed english yes some_college deeply_connected', 20, 'economic_opportunity',
  (70, 65, 50, 50),
  ('Police respond quickly; he hosts the liaison\'s coffee meetups',
   'Family doctor at the clinic for decades',
   '~Kids\' teachers good; the board\'s process was poor',
   '~Business steady, but the permit office makes expansions painful'),
  'competence-:Permit office lost his expansion plans|care+:Officer Park\'s coffee meetups in his store|voice+:Chamber of commerce got the city to promise a permit fix',
  'competence', 'care',
  'His store expansion plans were lost twice by the permit office, but the chamber of commerce got the city to promise a fix.',
  'The city keeps its promise to clear the permit backlog.',
  'Paul runs the hardware store everyone passes through, and his network is enormous. He trusts local police and the clinic, and while the permit office frustrates him, he has the connections to push back.',
  """
My father opened this hardware store in 1979, and I took it over in 2004. Everybody comes through here eventually.

Officer Park holds a coffee meetup in the back of the store every month. People come with complaints about speeding, a dog, whatever. It works because people know her.

The permit office is my headache. I'm trying to expand into the empty shop next door. They lost my plans twice. But the chamber of commerce took it up with the mayor, and the city promised to hire two more permit clerks. We'll see.

Dr. Lee at the clinic has been our family doctor for twenty years.

My kids went through Lincoln. The teachers were great. The board could have handled the closure better.

Business is steady. Sam from the soccer league works for me part time.

If I needed help suddenly? Twenty people. Thirty. That's the upside of running the hardware store.
""")

S('a24', 'Marites, home caregiver', '45_64 woman under_5 hourly_gig other no ba_plus lightly_connected', 1, 'economic_opportunity',
  (45, 35, 45, 20),
  ('~Never needed police',
   'No interpreter in Tagalog; she manages in English but misses details',
   'No children here; her children are in the Philippines',
   'Nursing degree not recognized; caregiving pay low, no overtime'),
  'fairness-:Nursing degree not recognized; paid as an aide|accountability-:No one to ask about the license process|care-:Employer ignores overtime',
  'fairness', None,
  'She was a nurse for eighteen years in Manila, but her license isn\'t recognized here, so she works as a caregiver for low pay.',
  'A clear, affordable path to a nursing license, with someone to guide her.',
  'Marites is a trained nurse who works as a live-in caregiver because her credentials don\'t transfer. She has one friend nearby and sends money home. Her trust in economic opportunity is low.',
  """
I was a nurse in Manila for eighteen years. Here I am a caregiver for an old man on the hill, five days a week, living in. My nursing degree is not recognized. To get a license I need exams and classes that cost thousands and that I can't attend while working.

I asked at the workforce center website, and it sent me to a list of links.

My employer's family pays me a flat amount. When I work twelve hours, it's the same as eight.

At the clinic my English is good enough, but sometimes the doctor speaks fast, and there's no Tagalog interpreter. I miss things, and I'm a nurse!

My children are in the Philippines with my sister. I send money every month.

I've never needed the police.

If I needed help suddenly, one person. My friend Joy, who is also a caregiver, on the other side of town.
""")

S('a25', 'Andre, teacher at Lincoln Elementary', '30_44 man 5_14 salaried english yes ba_plus moderately_connected', 5, 'education',
  (55, 60, 40, 55),
  ('Police helpful with a school lockdown drill',
   'Clinic fine for his family',
   'Teachers learned about the closure from a news article; district leadership not candid with staff',
   'Teacher salary modest; second job tutoring'),
  'candor-:Teachers learned of the closure from the newspaper|voice-:Staff not consulted|care+:Parents rallied around the teachers',
  'candor', 'care',
  'Teachers at Lincoln learned their school was closing from a newspaper article before the district told them.',
  'The district tells staff and families first, and involves teachers in the transition plan.',
  'Andre teaches at the school being closed and trusts his colleagues and parents deeply. His trust in district leadership broke when staff learned of the closure from the newspaper.',
  """
I teach fourth grade at Lincoln. This is my eighth year.

We found out Lincoln was closing from an article in the Alder Bend Gazette. A parent emailed it to me at 7 a.m. The principal hadn't been told either. The district sent a staff email that afternoon. That's not how you treat people.

Parents have been incredible. They organized a potluck for the staff, they wrote letters. The trust between families and teachers is real. It's the central office that's broken.

The police came to run our lockdown drill and the officer was careful not to scare the kids.

My family uses the clinic. No complaints.

Teacher pay here is modest. I tutor three evenings a week.

If I needed help suddenly, five people: two colleagues, my neighbor, and a couple of parents who've become friends.
""")

S('a26', 'Dolores, retired farmworker', '65_plus woman 15_plus retired spanish no hs_or_less moderately_connected', 4, 'health',
  (60, 60, 50, 45),
  ('~Police better than before; Officer Park speaks Spanish',
   'Promotoras bring her to the clinic and interpret; pharmacy closure handled by her nephew',
   'Grandchildren in school; teachers kind',
   'Small Social Security; worries about rent'),
  'care+:Promotoras go with her to the clinic and interpret|care-:Pharmacy closure|competence+:Clinic nurses follow up',
  'care', 'care',
  'Since the clinic dropped in-person interpreters, a promotora from St. Brigid\'s goes with her to every appointment.',
  'Keep the promotoras funded and bring back interpreters.',
  'Dolores is an older Spanish speaker, like several residents who struggle at the clinic, but her church ties mean a promotora goes with her and her nephew fetches her medicine. Her health trust is far higher than that of isolated seniors.',
  """
I worked in the fields and then the cannery for thirty years. Now I'm retired. I live with my cat. My nephew lives nearby.

When the clinic took away the interpreters, I was scared. But Doña Carmen, the promotora from St. Brigid's, goes with me every time. She translates and she makes the doctor slow down. The nurses call me after to see if I took my pills.

When the pharmacy closed, my nephew started picking up my medicine on his way home from work.

The police are better than before. Officer Park speaks Spanish and she came to our church to talk about scams.

My grandchildren are in school here. The teachers are kind to them.

My Social Security is small. The rent goes up every year. I worry.

If I needed help suddenly, four people: my nephew, Doña Carmen, my friend Chela, and the neighbor.
""")

S('a27', 'Tyler, unemployed and couch-surfing', '18_29 man under_5 looking english no hs_or_less isolated', 0, 'public_safety',
  (10, 30, 40, 10),
  ('Moved along by police repeatedly; ticketed for sleeping in his car',
   'ER is his only care; bill went to collections',
   'Left high school elsewhere; heard the college has a GED program',
   'No callbacks from online applications; no address to list'),
  'fairness-:Ticketed for sleeping in his car|accountability-:Online job applications go nowhere|care-:ER bill sent to collections',
  'fairness', None,
  'Police ticketed him twice for sleeping in his car in a store parking lot.',
  'Somewhere legal to park and sleep, and help finding work without an address.',
  'Tyler arrived with nothing and knows no one. He is the most distrustful person in the roster, especially of police, who keep moving him on. Every system he tries assumes an address and a phone plan he doesn\'t have.',
  """
I came here last year because a friend said I could stay with him and there were warehouse jobs. He kicked me out after two months.

I've been sleeping in my car or on couches. Police knocked on my window at the grocery store lot and gave me a ticket, twice. Where am I supposed to go? They don't say.

I apply for jobs online at the library. No address, no callbacks. The workforce center is just a website.

I went to the emergency room for an infection. They were fine, but now there's a bill in collections.

I didn't finish high school back home. Someone said the college has a GED program. I might try.

If I needed help suddenly? Nobody. I don't really know anybody here.
""")

S('a28', 'Gurpreet, owner of a small trucking company', '30_44 man 5_14 self_employed other yes some_college moderately_connected', 5, 'economic_opportunity',
  (60, 50, 45, 35),
  ('Police professional at accident scenes',
   '~Clinic fine; no Punjabi interpreter for his parents',
   '~Kids\' school good; Lincoln closure poorly explained',
   'City permits for truck parking delayed; fines while waiting'),
  'fairness-:Fined for parking while his permit sat unprocessed|competence-:Permit office slow|competence+:Police professional',
  'fairness', 'competence',
  'He was fined repeatedly for parking his trucks while the city sat on his parking permit for four months.',
  'Pause fines while a permit application is pending.',
  'Gurpreet runs a trucking business and has a modest circle of family and fellow drivers. Like other self-employed residents, he blames the permit office for costing him money.',
  """
I have three trucks. We haul produce to the city and back. Eight years here.

I applied for a permit to park my trucks in a lot on the edge of town. Four months, no answer. Meanwhile I parked where I could, and the city fined me eleven times. When I complained, they said the fines and the permits are different departments.

The police have been professional. When one of my drivers had an accident on the highway, they handled it well.

My parents live with us. At the clinic there is no Punjabi interpreter, so my wife or I go with them. It's okay because we can.

My kids are at the middle school. Good teachers. Lincoln closing, I don't know much about it.

If I needed help suddenly, five people. My brother, my cousin, two of my drivers, and my friend from the gurdwara.
""")

S('a29', 'Nadia, graduate student and teaching assistant', '18_29 woman under_5 student english no ba_plus lightly_connected', 2, 'public_safety',
  (30, 45, 65, 35),
  ('Walking home from campus at night feels unsafe; streetlights out, report went nowhere',
   '~Campus clinic okay',
   'Teaching at the community college; colleagues supportive',
   'Stipend low; no local jobs in her field'),
  'accountability-:Reported broken streetlights online, nothing happened|care-:Police did not respond to a man following her|competence+:College colleagues',
  'accountability', 'competence',
  'She reported broken streetlights on her walk home three times through the city website; they are still out.',
  'Fix the lights and tell people when a report is handled.',
  'Nadia is a newcomer with a strong connection to the college and almost none elsewhere. Unanswered safety reports leave her feeling unprotected walking home at night.',
  """
I'm finishing a master's degree online and teaching two sections of English at the community college. I moved here a year ago.

The college has been good to me. The department chair checks in on me. Students are great.

The walk home is the problem. Three streetlights on Cedar Street have been out since spring. I reported them on the city website three times. Nothing. One night a man followed me for blocks. I called the non-emergency line and was on hold for twenty minutes. By then I was home.

The campus clinic is fine for a cold.

My stipend barely covers rent. There are no jobs in my field here, so I'll go wherever I get hired.

If I needed help in person, two people: a colleague in my department and my upstairs neighbor.
""")

S('a30', 'Frank, part-time hardware clerk', '65_plus man 15_plus hourly_gig english no some_college deeply_connected', 7, 'public_safety',
  (75, 70, 50, 35),
  ('Volunteers with the neighborhood watch; trusts the police',
   'Neighbors check on him; pharmacy closure manageable',
   'No kids at home; supports the teachers',
   'Works part time to make ends meet; Social Security not enough'),
  'care+:Police respond to the watch|competence+:Clinic caught his heart problem early|fairness-:Social Security doesn\'t cover rising costs',
  'care', 'care',
  'He joined the neighborhood watch after his wife died; the officers and neighbors have become his social life.',
  'Keep the watch and the liaison program going.',
  'Frank is a senior who works part time because his retirement income doesn\'t stretch. His neighborhood watch friends and coworkers make him one of the most connected people in the roster, and his trust in police and health care reflects it.',
  """
I'm seventy-one and I still work three days a week at Paul's hardware store. Social Security doesn't cover it anymore, not with what groceries cost.

After my wife died, Bill talked me into joining the neighborhood watch. Best thing I did. We walk the block on Tuesday nights and meet Officer Park once a month. When we call something in, they come.

When the pharmacy closed, Bill's daughter started grabbing mine too. Someone always offers.

The clinic caught my heart arrhythmia early. Dr. Lee was sharp about it.

I don't have kids at home, but I think we owe the teachers better than how the board's treating them.

If I needed help in a hurry, seven people anyway. The watch guys, Paul, and the Lopez family across the street.
""")

S('a31', 'Silvia, laid-off cannery packer', '45_64 woman 15_plus looking spanish yes hs_or_less lightly_connected', 2, 'economic_opportunity',
  (45, 40, 40, 10),
  ('~Police fine; keeps to herself',
   'Lost insurance; the interpreter line confused her',
   'Son at Lincoln; she didn\'t understand the English notices about the closure',
   'Can\'t navigate the online workforce center in English; no work for a year'),
  'accountability-:Online workforce center in English only|candor-:Cannery said jobs were safe|care-:School notices only in English',
  'accountability', None,
  'The workforce center is online and only in English; after a year she still has no work.',
  'A person at the workforce center who speaks Spanish and helps with applications.',
  'Silvia packed fruit at the cannery for two decades and now faces an English-only online job system. She has two people she can count on and little trust in the institutions that were supposed to help.',
  """
I packed peaches at Harlow for twenty-one years. They told us at Christmas the jobs were safe. In April they closed.

The workforce center is a website. It's in English. My son helps me at night, but he's twelve and he has homework. A year now with no work. I clean houses sometimes for cash.

My insurance ended. Once I went to the clinic and they used the phone interpreter. I didn't understand what the doctor said about my sugar.

My son goes to Lincoln. The papers about closing came only in English. I found out what they said from another mom.

The police are fine. I don't bother them, they don't bother me.

If I needed help suddenly, two people: my sister and my friend Rosa from the cannery.
""")

S('a32', 'Chris, remote software developer', '30_44 other under_5 salaried english no ba_plus isolated', 0, 'public_safety',
  (30, 35, 45, 65),
  ('Called police about vandalism of their pride flag; officer dismissive',
   'Clinic portal broken; couldn\'t find a primary doctor taking new patients',
   'No children; neutral',
   'Good remote salary; no local career needed'),
  'care-:Officer dismissed vandalism of their flag|competence-:Clinic portal broken, no doctor available|fairness-:Feels treated differently as a nonbinary resident',
  'care', None,
  'When their pride flag was torn down twice, the responding officer said it was "kids being kids."',
  'Police take bias incidents seriously and follow up.',
  'Chris earns a good remote salary but knows no one in town after two years. Their economic trust is high, but with nobody to call, every gap in policing or health care feels personal.',
  """
I write software for a company in Seattle, from home. I moved to Alder Bend during the pandemic for cheaper rent and a yard.

I don't really know anyone. Working from home doesn't help.

Someone tore down my pride flag twice. The second time they spray-painted the fence. The officer who came said it was probably "kids being kids" and didn't take photos. I haven't put the flag back.

I've been trying to get a primary care doctor at the clinic for a year. The portal says no new patients. When I call, I'm told to use the portal.

Money is fine. My job is solid, and it doesn't depend on anything here.

I don't have kids. No opinion on the school stuff.

If I needed help suddenly? No one. I'd call a rideshare to the ER.
""")

S('a33', 'Jasmine, dental assistant', '30_44 woman 5_14 salaried english yes some_college deeply_connected', 6, 'education',
  (65, 70, 40, 60),
  ('Police helpful at school events; knows the liaison',
   'Works in health care; trusts the clinic for her family',
   'PTA leader at Lincoln; the board ignored a petition with 600 signatures',
   'Steady job with benefits'),
  'voice-:Board ignored a 600-signature petition|candor-:Board claimed there was no community opposition|care+:Teachers and parents organized together',
  'voice', 'care',
  'As PTA president she delivered a petition with 600 signatures to save Lincoln; the board voted without mentioning it.',
  'The board responds to the petition publicly and includes parents in the transition.',
  'Jasmine is a PTA leader with a wide network of parents and teachers. That network keeps her trust in police and health care high, but her trust in the school board fell after it ignored a petition she organized.',
  """
I'm a dental assistant and the PTA president at Lincoln. Two kids, second and fourth grade.

When the closure was proposed, we got 600 signatures in two weeks. I hand-delivered the petition to the superintendent. At the vote, a board member said there had been "no organized opposition." I was sitting in the front row with the binder in my lap.

The teachers have been amazing. We've organized together, done the potlucks, the letters. Those relationships will outlast the building.

Officer Park comes to our Halloween carnival every year. The kids love her.

I work in health care, and our clinic does a good job with what it has.

My job is steady, with benefits. We're okay.

If I needed help suddenly, six people for sure. PTA moms, my sister, my neighbor Gina, Mr. Ellis from school.
""")

S('a34', 'Victor, security guard', '45_64 man 5_14 hourly_gig spanish yes some_college moderately_connected', 3, 'economic_opportunity',
  (55, 55, 45, 25),
  ('Works alongside police at events; respects them',
   '~Promotora helped his wife; he skips his own checkups',
   'Daughter in middle school; good teachers',
   'Security company cut overtime and changed shifts with no notice'),
  'fairness-:Company cut overtime and changed shifts|care+:Promotora helped his wife|competence+:Police professional at events',
  'fairness', 'competence',
  'His security company cut overtime and moved him to night shifts without notice.',
  'Shift changes with notice and overtime restored.',
  'Victor has a handful of close ties and steady respect for local police and health workers. Like other hourly workers in the roster, his trust drops sharply when it comes to his employer and the local job market.',
  """
I work security at the shopping center and at events. Nine years in Alder Bend.

In the summer the company cut all overtime and moved me to nights, with one day's notice. Overtime was how we paid the rent. I asked my supervisor why and he said orders from above.

I work with the police at the summer festival. They're professional. I have respect for them.

When my wife was sick, a promotora from St. Brigid's helped her get an appointment and went with her. I should go for my own checkup, but I'm always tired.

My daughter is in seventh grade. Good teachers. She wants to be a vet.

If I needed help suddenly, three people: my brother, my friend from work, and our neighbor Don Pepe.
""")

S('a35', 'Helen, retired nurse and food bank volunteer', '65_plus woman 15_plus retired english no ba_plus deeply_connected', 15, 'health',
  (70, 60, 55, 50),
  ('Police partner with the food bank; she trusts them',
   '~Trusts clinicians, but sees the pharmacy closure and interpreter cuts hurting people at the food bank',
   'Supports the teachers; the board\'s process was poor',
   'Comfortable pension'),
  'care-:Pharmacy closure and interpreter cut hurt the people she serves|competence+:Clinic clinicians skilled|care+:Food bank and police partner on wellness checks',
  'care', 'care',
  'At the food bank she sees isolated seniors who stopped taking medicines after the pharmacy closed; she started a volunteer delivery list.',
  'A county pharmacy delivery program for people without rides.',
  'Helen is deeply connected and personally well served, but through the food bank she sees who falls through the cracks: isolated seniors and new Spanish-speaking families. Her health trust is tempered by what she witnesses.',
  """
I was a nurse for forty years, the last fifteen at the regional hospital. Now I run Tuesdays at the food bank.

I'm fine myself. I drive, I have friends, my doctor is excellent. But at the food bank I see the people who aren't fine. Since the Main Street pharmacy closed, I've met at least a dozen seniors who just stopped taking their medicines because they couldn't get there. Walter, a widower on the east side, went nine days without heart pills. So we started a volunteer list to deliver prescriptions. It shouldn't depend on volunteers.

And the young Spanish-speaking moms tell me about the phone interpreter at the clinic. It's dangerous.

The police partner with us on wellness checks and they're good about it.

The teachers deserve better than what the board did.

If I needed help suddenly? Fifteen people at least. The food bank crew alone.
""")

S('a36', 'Marcus, diner cook', '18_29 man 5_14 hourly_gig english no hs_or_less isolated', 0, 'public_safety',
  (15, 35, 40, 20),
  ('Stopped and searched walking home from his late shift, more than once',
   '~Went to urgent care once; fine but expensive',
   'Aged out of foster care; school was rough',
   'Low wages, no raise, unpredictable shifts'),
  'fairness-:Stopped repeatedly walking home late|accountability-:No one to complain to|care-:Aged out of foster care with no support',
  'fairness', None,
  'He has been stopped and patted down three times walking home from his late shift at the diner.',
  'Officers stop treating young men walking home from work as suspects.',
  'Marcus aged out of foster care into a low-wage job and has no one he can count on. His encounters with police on the walk home from work have left him with the lowest public safety trust among young residents.',
  """
I cook nights at the diner on the highway. Shift ends at midnight, and I walk home because I don't have a car.

I've been stopped three times walking home. Once they patted me down. "We've had break-ins." I had my apron in my bag. Nobody ever says sorry.

I aged out of foster care at eighteen. I moved to Alder Bend because a foster family I liked lived here, but they moved away. School was rough. I bounced around a lot.

Pay is low and the manager changes my shifts whenever.

I went to urgent care once for a burn. They were fine about it, but it was expensive.

If I needed help suddenly? No one. That's just how it is.
""")

S('a37', 'Yesenia, home daycare provider', '30_44 woman 5_14 self_employed spanish yes some_college moderately_connected', 4, 'education',
  (55, 50, 40, 35),
  ('~Police fine; Officer Park visited her daycare',
   '~Promotoras helpful; interpreter line frustrating',
   'Several daycare families depend on Lincoln; board never asked providers',
   'State daycare license renewal slow; reimbursements late'),
  'voice-:Board never asked childcare providers about Lincoln|competence-:Daycare reimbursements paid late|care+:Promotoras support her families',
  'voice', 'care',
  'Half the families in her home daycare walk to Lincoln; the board never asked childcare providers how the closure would affect them.',
  'Include childcare providers in planning the transition.',
  'Yesenia runs a home daycare and knows a circle of families well. She sees the Lincoln closure through those families and feels shut out of the decision.',
  """
I run a daycare in my home. Six kids, plus after-school pickups from Lincoln for four more.

When Lincoln closes, those four kids go to the school across the highway, and I can't walk there. So those families will lose me, or I lose them. Nobody from the board asked childcare providers anything.

The state pays me for two of the kids, but the payments come two months late. I float it on my credit card.

Officer Park came to visit the daycare once and let the kids sit in the car. They talked about it for weeks.

The promotoras help my families a lot. At the clinic the phone interpreter is frustrating, but I speak English, so I help.

If I needed help suddenly, four people: my mom, my husband's sister, and two of my daycare moms.
""")

S('a38', 'Ray, retired truck driver', '65_plus man under_5 retired english no hs_or_less lightly_connected', 1, 'health',
  (50, 25, 45, 45),
  ('~Police okay; never had trouble',
   'Pharmacy closure; no doctor taking new patients; relies on his daughter who works long hours',
   'No children at home; no strong view',
   'Fixed income tight'),
  'care-:Pharmacy closure with no delivery help|competence-:Clinic not taking new Medicare patients|accountability-:No one answers the clinic phone',
  'competence', None,
  'He moved here to be near his daughter, but the clinic isn\'t taking new Medicare patients and the pharmacy closed.',
  'A doctor who will take him, and medicine delivered.',
  'Ray moved to Alder Bend to be near his daughter, who is his only local tie. Like Walter and Carol, he is an older resident without a network, and his health trust is low.',
  """
I drove long haul for thirty years. When my knees went, my daughter said, come live near us. That was three years ago.

She works twelve-hour shifts at the hospital, so I don't like to bother her. The clinic isn't taking new Medicare patients. I'm still driving forty minutes to my old doctor when my daughter can't take me.

The pharmacy on Main closed. Now I wait until my daughter's day off.

The police are fine. Never had trouble.

No kids at home, no opinion on the schools.

The money is tight on Social Security, but I manage.

If I needed help suddenly, one person. My daughter. I don't know anybody else yet.
""")

S('a39', 'Kayla, nursing student and mom', '18_29 woman 15_plus student english yes some_college deeply_connected', 6, 'education',
  (60, 70, 55, 45),
  ('~Grew up knowing local officers; mostly trusts them',
   'Clinical rotation at the clinic; nurses are her mentors',
   '~Community college excellent; son at Lincoln, worried about the closure',
   'Part-time job; hopes for nursing work locally'),
  'competence+:Nursing instructors and clinic mentors|candor-:District vague about after-school care|care+:Family and neighbors share childcare',
  'competence', 'care',
  'Her family and neighbors share childcare so she can finish nursing school at the community college; she worries the Lincoln closure will break that arrangement.',
  'Keep after-school care at the new school and plan the bus routes with parents.',
  'Kayla is young but deeply rooted, with family and neighbors sharing childcare. Unlike most young residents in the roster, her trust in police and health care is high, and the community college has earned her trust.',
  """
I'm twenty-four, in the nursing program at the community college, and I have a five-year-old at Lincoln.

My mom, my aunt and my neighbor take turns with my son so I can do my clinical hours at the Eastside Clinic. The nurses there, Denise especially, have become mentors. They're honest about how hard it is.

The college has been great. Small classes, instructors who know your name.

I'm worried about Lincoln closing. The bus to the new school leaves earlier, and my mom can't do the morning. The district keeps saying "details to come."

I grew up here, so I know a lot of the officers from high school. I mostly trust them. I know my friends who aren't from here feel differently.

If I needed help suddenly, six people: my mom, my aunt, my neighbor, two friends from nursing school, and my old softball coach.
""")

S('a40', 'Omar, laid-off warehouse worker', '30_44 man 5_14 looking english yes some_college isolated', 0, 'economic_opportunity',
  (35, 35, 35, 10),
  ('~Police neither good nor bad; called once and no one came',
   'Lost insurance; skipped his son\'s dental care',
   'Son at Lincoln; closure adds a long bus ride',
   'Laid off when the warehouse automated; online job system silent'),
  'accountability-:Online job applications vanish|candor-:Warehouse said automation wouldn\'t cut jobs|care-:No follow-up from anyone',
  'candor', None,
  'The warehouse promised automation wouldn\'t cut jobs; three months later his whole shift was let go.',
  'Honest notice from employers and a person to help him find work.',
  'Omar lost his job and his insurance and has drifted away from everyone he used to know. Like other residents looking for work, his economic trust is near the bottom, and with no one to lean on his trust is low across the board.',
  """
I worked at the River Road warehouse for six years. Last year they brought in robots for picking and told us at a meeting, "No one's losing their job." Three months later they cut my whole shift.

I've applied for everything on the workforce center website. Nothing. I drove for a delivery app for a while, but my car died.

When the insurance ended, I stopped taking my son to the dentist. I feel terrible about that.

My son is at Lincoln. Next year the bus ride will be forty minutes.

I called the police once when someone was trying car doors on our street. No one came.

My wife works nights and I'm home with my son. I lost touch with my coworkers. I don't really go out.

If I needed help suddenly? No one, really.
""")
