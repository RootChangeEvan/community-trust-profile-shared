-- APPLIED to the live database on 2026-12-09 (04:35 UTC); see CHANGELOG.md. Do not run again.
-- Undo: supabase/backup_2026-12-09_story_text_before.json holds the earlier text.
-- Carmel demo: add a closing paragraph to 30 stories that shows each storyteller's
-- connection to the community (the basis for the cube's Y position). Demo data only.
-- Run once in the SQL Editor of the community-trust-profile project.
begin;
update public.ctp_profiles p set description = $story$I've run the kitchen at Bayview Elementary for nineteen years. I know every kid by name, and I know which ones eat breakfast with us because there's nothing at home. The teachers there, I'd trust them with my own grandkids. When the money runs short, they buy snacks out of their own pockets.

What I don't trust is the people who decide things from far away. Three years ago the county supervisors promised us a new kitchen with bond money. We had the meeting, they had the poster with the drawing, everybody clapped. Then the money went to a parking structure downtown and nobody ever came back to explain. I still have the flyer on my refrigerator, so I remember.

Prices are another thing. My paycheck went up two percent last year and my rent went up nine. My son works two jobs and still can't get an apartment of his own. I don't think anybody in charge of the economy is thinking about people like us.

When my blood pressure went up, the nurse at the clinic sat with me for half an hour and explained the medicine in Spanish. I go back because of her.

The police, it depends. The school officer at Bayview is kind with the kids and eats lunch with them sometimes. But when my neighbor's car was broken into, they took two days to come and never called back.

I mostly get my news from the Spanish-language TV station and from what the other moms say in the parking lot. If something sounds wrong, I ask my daughter. She checks it on her phone.

I've lived on the same street for twenty years. My neighbors and I watch each other's houses, and parents from school stop me at the market just to talk.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r1' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I spent thirty-four years in public education. The last twelve were as principal at Carmel Valley High. I believe in public schools the way some people believe in church. I've watched them change lives, mine included. My father never finished eighth grade.

My worry now is the economics underneath them. When I retired we had eleven teaching openings, and we filled six. Young teachers can't afford to live within forty minutes of here. One of my best hires, a chemistry teacher, left for Sacramento after his landlord sold the duplex. A school is only as good as the people who can afford to stay in the community, and right now the housing market is quietly hollowing us out.

On politics, I'm a lifelong independent. The local school board is mostly decent people doing an unpaid job, but I've grown wary of state-level mandates that arrive without funding. I don't think anyone is lying exactly. I just think they announce things and leave the cost to us.

My cardiologist caught a blockage early two years ago. I trust her completely. I'm less sure about the hospital system's billing office. It took four phone calls to get an itemized bill.

I've always had a good relationship with the sheriff's office. When a threat was called in to the high school, deputies were on campus in six minutes, and they briefed me honestly afterward. I'd trust them in a crisis.

I read the Monterey paper, the Sunday New York Times, and Education Week. I've always tried to read people I disagree with, too.

I still have coffee with a few retired teachers every Thursday, and former students say hello at the grocery store. I'm not as involved as I used to be, but I'm not a stranger here.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r2' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've been an ER nurse at the regional hospital for eleven years. The medicine itself I trust. The doctors I work with are careful, the protocols are evidence-based, and during COVID I watched colleagues work sixteen-hour shifts without complaint. When people say the health system doesn't care, I want to tell them they never saw that unit at three a.m.

What I don't trust is the money side. Last spring a man came in with chest pain and tried to leave before his workup because he was afraid of the bill. His insurance had denied a cardiology referral the month before. We kept him, and it was a heart attack. I think about him a lot. The insurers and the private-equity groups buying up clinics make decisions that have nothing to do with patients.

My daughter is in second grade and I like her teacher a lot. I'm less sure about the district. They changed the reading curriculum twice in three years and never explained why.

Politically I lean progressive, but I'm tired of both parties treating health care like a slogan. I vote, but I don't expect much.

In the ER I work next to paramedics and police every night. The paramedics I'd trust with my life. Some officers bring people in with real care, and a few treat patients in crisis like suspects. It depends on who shows up.

I get my news from NPR on my commute and from medical journals when I have the energy. I'm skeptical of anything that goes viral. I've seen too many patients come in after following advice from a video.

Outside work, my circle is mostly other nurses and a couple of families from my kids' soccer team. We trade rides and childcare when someone's in a bind.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r3' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$My family's run cattle in the upper valley since 1931. Four generations. I'll tell you what trust looks like out here. It's a handshake with the feed supplier and the neighbor who shows up with his tractor when your well pump dies.

Government is another story. Six years ago the state changed the water rules. Somebody in Sacramento who has never seen my land decided how much I can pump. We went to the hearings. They had their minds made up before we sat down. I'm a registered Republican, but honestly I don't trust either party past the county line.

The clinic in town closed two years ago. Now the nearest doctor is fifty minutes away. My wife had a fall last winter and we waited three hours in that emergency room. I don't blame the doctors. I blame whoever decided small towns didn't need care.

The economy's a mixed bag. Beef prices have been decent, but four packing companies control the whole market, and the feed bill doubled. My banker's been good to me. He's local and he knows the operation.

Schools I don't have a strong opinion on. My grandkids go to the little valley school and seem to do fine.

Out here the sheriff's deputy is forty minutes away on a good day. When somebody stole a trailer off my place, he took a report and that was the end of it. The volunteer fire company, though, those are my neighbors, and they saved my barn in 2020.

I listen to farm radio and read the cattlemen's newsletter. I don't do the internet much.

Out here everybody knows everybody. I help run the 4-H fair every summer, and I can name every family on our road going back three generations.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r4' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I'm twenty-three and I'm finishing my associate's degree at the community college while I work about thirty hours a week at a café on Ocean Avenue. Honestly, the college has been the best thing in my life. My statistics professor stayed after class every Tuesday to help me, and she's the reason I'm applying to transfer to a UC.

The economy is where it all feels rigged. I have eleven thousand dollars in student loans from a for-profit school I went to right after high school. It promised job placement and then shut down. My tips are good in the summer and terrible in the winter. Rent for a room in a shared house is twelve hundred dollars. Everyone my age I know has some kind of side hustle, and none of us thinks we'll own a home.

Politics feels like theater to me. I voted in the last election mostly because my roommate dragged me. I follow a few political creators on TikTok, but I check what they say against actual news sites when it seems extreme.

I don't really go to the doctor. I'm healthy, so I haven't thought about it much.

I walk home after closing the café around ten. A couple of times guys followed me, and I didn't call the police because I honestly didn't think they'd come. My roommates and I share our locations instead.

The people I trust most are my roommates and my professor. I'd probably trust a new institution if someone I knew vouched for it.

Besides my roommates, my professor and a few regulars at the café, I don't really know many people here yet.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r5' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I work in the lettuce and strawberry fields in the valley, mostly from March to November. My husband works there too. We have three children, and the oldest is in sixth grade.

My children's teachers are good to us. Last year my son's teacher called me herself, in Spanish, because he was falling behind in reading. She found him a tutor, and now he reads to his little sisters at night. When the school sends something home, I believe it.

The clinic is harder. When my youngest had a high fever, we waited four hours. The doctor spoke only English, and the interpreter was on a phone. I didn't understand the instructions for the medicine. Then a bill came for six hundred dollars, even though they told me it would be covered. I still don't know what happened. Now I try home remedies first and only go if it's very bad.

The politicians come before elections and take pictures in the fields. After that we never see them. When there was smoke from the fires, nobody told us to stop working. The foreman decided.

I don't call the police unless I have to. When someone stole my husband's tools from the truck, we didn't report it. People here worry that calling will only bring other problems.

We earn by the box, and it's never enough. The contractor sometimes pays late.

I hear news from the Spanish radio station and from the women at church. The priest helps us understand official letters.

Our family is close with two other families from the fields. We take turns watching the children, and at church people know us by name.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r6' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I bought this hardware store from old Mr. Petersen in 2004. We've survived two recessions, a pandemic, and a big-box store opening twelve miles away. We survived because people around here still want somebody who can tell them which valve they need.

The local credit union saved me in 2020. They extended my line of credit on a phone call because they've known me for twenty years. The big national bank I used before wouldn't return my emails. So I trust local business, local banking, and people who show up.

City and county government I've about given up on. Last year I needed a permit to put a small awning over the entrance. It took seven months and three different departments that didn't talk to each other. Meanwhile I watched a developer with connections get a forty-unit project approved in six weeks. Tell me that's not who you know.

Schools I don't know much about. My kids graduated a long time ago and seemed to turn out fine.

My doctor's fine. I go once a year. I don't have strong feelings about the health system one way or the other.

The police are the one part of the city I'll defend. When somebody smashed my front window at two in the morning, an officer was there in ten minutes and stayed until I got it boarded up.

I watch the local evening news and read the Pine Cone. I listen to some talk radio, though I know it's mostly opinion. I'm a conservative, but a practical one.

I've coached Little League for fifteen years and I'm in the Rotary. Most of my customers I've known for twenty years, and they know my family.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r7' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've practiced family medicine here for fifteen years. I trust medicine as a discipline, but I also know its limits. My job is helping patients make decisions under uncertainty, and I try to be honest when I don't know something.

What erodes trust, in my experience, is politics landing on top of medicine. During the pandemic I had long-term patients stop seeing me because of something a county supervisor said on the radio. I spent more time debunking than doctoring. Then the state's public health messaging changed so often that even I had trouble keeping up. I understand why. The science was moving. But no one ever said that plainly.

The economics worry me too. Our practice was nearly bought by a private-equity group last year. They promised investment, but I've seen what happens in other towns: shorter visits, more volume, fewer nurses. We said no, but I don't know how long independent practices can survive.

My kids are in public school, and I'm generally pleased. Their science teacher is excellent.

I read the medical literature, the Atlantic, and two local papers. I try not to read comments.

I've worked with the fire department on overdose response, and they're excellent partners. They carry naloxone and they follow up. I feel differently about how police handle patients in a mental health crisis. Two of mine ended up in jail instead of care.

My patients trust me because I've known them for years. I don't take that for granted. Trust in health care is personal before it's institutional.

Outside the practice I'm in a book group and part of my kids' school community, so I see a lot of people around town. I know more people as patients than as friends, though.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r8' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I drive the number 22 bus, and I've been a union rep for six years. I trust my union because I've seen it work. When the transit authority tried to cut our break time, we pushed back, and we won.

The employer is another story. Management announced a new scheduling system that was supposed to be fairer. It turned out to be a way to squeeze more hours out of fewer drivers. Our overtime went up, our sick calls went up, and our turnover went way up. They hired consultants who never drove a bus. I don't believe anything management says until I see it in a signed contract.

On politics, I'm a Democrat and pretty active. I know our county supervisor and our state assemblywoman by first name because the union endorses. Some of them deliver and some don't, but at least we can call.

My health insurance through the union is decent. My doctor caught my diabetes early, and the program they put me in really helped. I'm down twenty pounds.

The schools are okay. My niece lives with us, and she's had some good teachers and some bad ones.

Drivers have been assaulted on my route twice this year. Transit police said they'd add patrols, and we saw them for about two weeks. I've stopped expecting them to be there.

I read the union newsletter and listen to public radio, and I watch the news with my wife. We argue about it, which is healthy.

Between the union hall, my church and my wife's family nearby, I'm not short on people. If something goes wrong, I have a few calls I can make.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r9' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I pulled my two kids out of public school three years ago. It wasn't one thing. During remote learning I finally saw what they were being taught, and I didn't recognize the values. When I raised it at a board meeting, I got three minutes at a microphone and then nobody followed up. I felt dismissed as a crazy mom.

Now we homeschool through a co-op with eight other families. It's the best decision we ever made.

I'm also very skeptical of the medical establishment. My son had a bad reaction after a vaccine when he was a baby. The pediatrician brushed it off and said it was a coincidence. Maybe it was, but the way they refused to even consider it told me everything. We now see a naturopath, and we research everything ourselves.

Politically I'm conservative. I think both state and federal government have overreached. I don't believe official statistics the way I used to.

Economically we're fine. My husband is an electrician with steady work, and I trust our local businesses. I make a point of buying from them.

I do trust our sheriff. He answers his phone, and he came out to speak to our co-op families about safety. That's more than the school district ever did.

I get most of my information from podcasts and a few Substack writers I trust. I know people say that's an echo chamber, but I've been lied to by the mainstream before.

The co-op families are our people now. We meet three days a week and show up for each other with meals and rides. Beyond that circle, I'm not very involved in town.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r10' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I moved here from San Francisco in 2021 when my company went remote. I work for a cloud infrastructure firm and my wife is a UX designer. Financially we're very comfortable, and I know that puts us in a different position than a lot of people here.

The thing that surprised me was the schools. We assumed a wealthy area meant great public schools. Our daughter's third-grade class has twenty-nine kids. When we asked the district for data on reading outcomes, it took two months and a records request to get a spreadsheet that didn't answer the question. I'm a data person. When an institution won't show me its numbers, I assume the numbers are bad.

Politics I hold loosely. I'm a centrist and vote mostly on competence. Local government seems slow but basically honest.

Health care has been fine for us. Our pediatrician is responsive, and we have good insurance through my employer. I'm aware that's not everyone's experience.

I trust markets as mechanisms, but I'm skeptical of a lot of what the tech industry promises. I've built some of it.

Public safety seems solid from what I can tell. Response times are published, the crime data is online, and when our car was broken into, the police came out the same day. That's the transparency I wish the schools had.

I read widely: the Economist, a few newsletters, and local news through the Pine Cone. I try to look at primary sources. I'm newer to town, so I don't have many local relationships yet. That's something I'm working on.

Most of my friends are still in San Francisco. Here, I know a few parents from my daughter's class, and that's about it.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r11' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I'm seventy-nine, and I was a librarian at the Harrison Memorial Library for thirty-one years. I believe in public institutions, and I still volunteer at the library two mornings a week teaching seniors to use their phones.

What frightens me now is the money world. Last year a man called claiming to be from my bank, and he knew my account number. I almost gave him my password. My grandson stopped me. When I called the real bank, they said they couldn't tell me how my information got out. Then they charged me a fee to issue a new card. Three of the women in my book club have lost money to scams. One lost twelve thousand dollars. The banks act as though it's our fault.

I trust my doctors. I've had the same internist for twenty years, and she always explains things.

Schools I hold in high regard. I watched generations of children come through the library for homework help. The teachers I knew were dedicated.

Politics is more mixed. I've voted in every election since 1968. Locally I think people mean well. Nationally it's become a shouting match.

I reported the scam call to the police. The officer was polite, but he told me frankly there was nothing they could do. I understand, but it left me feeling that nobody is guarding the door.

I read the paper every morning, the real paper, and I listen to public radio. I check claims against two sources. Old librarian habit.

Between the library, my church and my book club, I know half the town by name. People still stop me on the sidewalk to ask for a book recommendation.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r12' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've been in construction twenty-two years, foreman for the last eight. Two years ago I fell off scaffolding and fractured my wrist and two ribs. That's when I learned how things really work.

The workers' comp doctor saw me for five minutes. He said I could go back to light duty in two weeks, and I couldn't even hold a fork. The insurance company picked that doctor, not me. I had to get a lawyer just to get physical therapy approved. My own family doctor told me privately the first doctor was wrong, but it took four months to fix the paperwork. I don't trust the system when the doctor works for whoever is paying.

The economy is tight but steady. There's always building here. The problem is contractors who pay late. I've gone six weeks without a check on one job.

My kids go to the public schools, and they're doing well. My daughter wants to be an engineer. Her math teacher pushed her into the advanced class.

Politics, I don't pay much attention. I've noticed that the city inspectors move faster for the big developers.

On job sites I deal with the fire marshal. He's strict but fair, and I respect that. Police I keep my distance from. My nephew got stopped three times in one month driving the same street to work.

I watch Univision news and some YouTube, and I follow the union's Facebook page. My compadre, who has been in construction thirty years, is who I ask about everything.

Since the injury, I mostly stay home after work. Besides my compadre and my family, I don't see many people.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r13' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I take care of elderly people in their homes, mostly folks with dementia. I love the work and I hate the pay. I make nineteen dollars an hour through an agency. The agency bills the families forty-two. Last year they "lost" two weeks of my hours, and I had to fight to get paid. I had to borrow from a payday place to make rent, and I'm still paying that back.

So when people talk about the economy getting better, I don't know what they're talking about. It's not better for me.

I see the health system from the inside, kind of. Some of the nurses who come out are wonderful. Others rush through, and I end up doing their job without the credential. My own insurance is Medi-Cal, and finding a dentist who takes it is impossible.

My son is in fourth grade, and his teacher is great. She texts me pictures of his work. The school feels like the one place that's on my side.

I don't vote much anymore. I voted for change twice, and nothing changed for people like me.

My street has gotten rough. There were shots fired last summer, and the police came, asked questions, and nothing came of it. I keep my son inside after dark now.

I get my news from Facebook and from the other aides. We have a group chat. Sometimes I believe things that turn out not to be true, but most of the time the group knows what's going on.

Between work and my son, I don't have time for much else. The aides in the group chat are my main connection, and I've never met most of them in person.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r14' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've pastored Greater Grace for fourteen years. We're about a hundred and twenty families, mostly working people, and a good number of us have roots in the South.

The issue my members bring to me most is the schools. Year after year our boys are the ones sent to the office. Our boys are the ones suspended for the same thing another child gets a warning for. Two years ago I brought the numbers to the district. I had a meeting with the superintendent, and she listened politely. Then nothing changed. One of our young men was nearly expelled last spring for a hallway scuffle. I stood beside his mother at that hearing. These children notice who is protected and who isn't.

I do trust the medical community more than many in my congregation. When the vaccines came, we hosted a clinic in our fellowship hall with a doctor who looked like us, and over a hundred people came.

Politically I'm a Democrat, but I'm clear-eyed about it. Promises are made to churches like mine every election season.

We run a small food pantry, and the need has doubled in two years. People are working and still short.

Some of the same young men the schools push out end up getting stopped by police. The new chief came to a listening session at our church, and I'll give her credit for showing up. But trust gets built by what happens on the street, not in my fellowship hall.

I read the local paper, Christianity Today, and a few Black-owned news outlets. I talk to my members every day. That's my best source.

I've baptized, married and buried people from the same families. When something happens to one of our members, I usually hear about it within the hour.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r15' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I'm twenty-two. I work at a surf shop near the beach and do some delivery driving on the side. Honestly, school didn't do much for me. I have ADHD, and nobody figured that out until senior year. By then I'd checked out. One counselor actually cared, but she had four hundred students.

Politics is just not something I trust at all. It's rich old people arguing about stuff that doesn't touch my life. I didn't vote in the last election, and I don't really plan to. Nothing I've seen makes me think it matters. Most of my news is from Reddit and YouTube. I know a lot of it is garbage, but so is the regular news.

Money-wise, I'm getting by, barely. Delivery apps keep changing how they pay. One month I make decent money, the next they cut the rate per mile. It feels like they just do whatever they want because there are always more drivers.

I haven't been to a doctor in a few years. I'm not anti-doctor or anything. I just don't have insurance through work, and I'm young.

Cops in town mostly hassle us for parking overnight at the beach lot. One time a lifeguard and a fire crew pulled a guy out of a rip current right in front of me. Those people I respect.

My friends and my boss are the people I trust. My boss lets me take off when the waves are good, and he lent me money once when my car broke down.

Besides my boss and a couple of friends from work, I don't really know anyone here. I don't know my neighbors, and I'm not part of any group.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r16' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've served on the school board for six years. Before that I was a PTA president, and before that, a parent who was frustrated, like everybody else. Being on the inside has changed how I see things.

I trust our teachers and most of our principals. What I've learned to distrust is how politics now comes into the boardroom. Two years ago a group from outside the county organized to flood our meetings over library books. Most of them didn't have kids in our schools. One of my colleagues stopped running because of the threats she received. I've been called names I won't repeat. I used to think local politics was the last place people could disagree decently. I'm not sure anymore.

The state funding formula is a constant frustration. They tell us how much we're getting in January, then change it in June.

Health-wise, our district partnered with the county health clinic to place a nurse at every school. It's one of the best things we've done, and I trust that partnership.

Economically, our families are split. Some are very wealthy, and many are struggling. The district has to serve both, and that's hard.

When the threats started, I called the sheriff's office. They took it seriously, sent a deputy to our next two meetings, and followed up with me personally. That restored some of my faith.

I read everything: board documents, three papers, and the parent Facebook groups, which are a mix of real concerns and rumors.

I grew up two streets from where I live now. Between the PTA, the board and my kids' teams, I know most families in the district. I can't go to the grocery store without three conversations.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r17' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I did two tours, one in Iraq and one in Afghanistan. I came home with a bad back and some things I don't talk about much. I trust the guys I served with more than anybody alive.

The VA is where my trust broke. I waited eight months for a spine specialist. When I finally got in, they'd lost my imaging, and I had to start over. A buddy of mine waited so long for mental health care that, well, he's not here anymore. When they say the system has improved, I want to believe it, but I've seen the files. The community care program has been better, and my local doctor actually calls me back.

Politics, every politician loves veterans on Veterans Day. They pass a bill, take a picture, and the waiting lists stay the same. I'm an independent. I vote for whoever actually shows up at the VFW.

Economically I'm okay. I have my disability check and part-time work as a security guard. It's not much, but it's steady.

I don't have kids, so I can't speak to the schools.

I work security, so I see how the police operate up close. Most officers are solid, and they come fast when I call. I trust them about the way I trusted a good platoon sergeant.

I get my news from a few veteran groups online, Fox sometimes, and the local paper. I've learned to be careful. There's a lot of junk targeted at vets.

I don't get out much. Besides a couple of guys from my old unit who live nearby, I keep to myself.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r18' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I spent thirty years in banking, the last eight as a regional vice president. I understand money, and I believe our financial institutions are, on the whole, well regulated and sound. People like to blame the banks, but most of what I saw was careful, competent work.

Where I've lost confidence is with our school district, frankly. Two years ago voters approved a hundred-and-ten-million-dollar facilities bond. I voted for it. I sit on the citizens' oversight committee now, and I can tell you the reporting is poor. Change orders aren't documented clearly. One project came in forty percent over budget, and the explanation was a single paragraph. I'm not alleging anything improper. I'm saying that if I'd run a branch that way, I'd have been fired.

Politically I'm a moderate Republican, a dying breed. I find local officials mostly reasonable to work with.

Health care has been good to me. I had breast cancer six years ago and received excellent treatment at Stanford. I trust that system.

I've never had reason to doubt our police or fire services. When a wildfire came close a few years ago, the evacuation orders were clear and well timed.

I read the Wall Street Journal, the Financial Times, and our local paper. I follow the bond committee documents closely. I like primary sources.

I'm on the oversight committee, I'm in a hiking group, and I have dinner with friends from the bank most weeks. I know a fair number of people, mostly through civic things.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r19' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I teach special education at the middle school. I love my kids and my colleagues, and I'd fight for either. The district office I don't trust.

Every year it's the same. I write an IEP that says a child needs a one-on-one aide. Then the district comes back and says the budget doesn't allow it. Legally they're not supposed to make that call on budget, but they find a way. Last year I had a student go three months without the aide he was entitled to. His mother called me crying. I had to tell her to file a complaint against my own employer.

The state is no better. They pass mandates and we get the paperwork, but not the staff.

I see a lot of health stuff with my students. The school-based therapists are great, but the outside agencies have waitlists that run six months.

Financially I'm okay, but I couldn't buy a house here on a teacher's salary. My partner and I rent in Seaside. Half the young teachers I know are planning to leave.

Some of my students have had police called on them at school for behavior that is part of their disability. One boy was handcuffed at twelve. That shapes how I feel about officers on campus.

I read Education Week, follow special ed advocacy groups, and listen to a couple of podcasts. When the district sends out a press release, I read it carefully and assume something is left out.

My colleagues and I are close, and I'm in a parent advocacy group for special ed families. I have a solid circle, even if I'm not involved much beyond school.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r20' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I opened my pharmacy eleven years ago. We're one of the last independent pharmacies in the county. My customers trust me, and I take that seriously. I know their names and their medications, and I call them when their refills are late.

The system that's killing us is the pharmacy benefit managers. These middlemen decide what I'm reimbursed, and often it's less than what I paid for the drug. Last month I lost money on forty percent of the prescriptions I filled. Three independents in the county have closed in five years. When we go, older people lose the pharmacist who notices when two prescriptions will interact.

I trust the medical science. I trust most of the doctors who send me prescriptions. I have serious concerns about how drugs are priced.

My children are in the public schools, and I've been happy. My daughter's chemistry teacher is the reason she wants to go into medicine.

I follow politics closely, and I'm somewhat disappointed. Every year someone promises PBM reform, and every year the lobbyists win.

We've been broken into twice for controlled substances. The police came quickly both times, but nothing ever came of it. I put in my own cameras and a safe.

I read pharmacy trade publications, the local paper, and BBC News. I check health claims against the literature because customers ask me about things they see online every day.

I sponsor the youth soccer team, and customers invite me to their kids' graduations. After eleven years, this town is home.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r21' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I'm seventy-four and retired from the phone company. I live alone since my husband passed. I listen to talk radio most of the day, and I watch the evening news on cable.

I'll be honest. I don't trust the medical people the way I used to. During COVID they told us one thing, then another. They shut down my church but kept the liquor stores open. My doctor wanted me to get all the shots, and I got the first two, but then I read about the side effects and stopped. I don't know who to believe anymore. When my husband was in the hospital, they had him on so many drugs he didn't know me. I think they were just trying things.

The politicians are worse. Washington is a swamp, and so is Sacramento. Nobody's looking out for regular people.

Money's tight. Social Security doesn't stretch like it used to. My grocery bill has gone up something terrible.

The schools teach things I don't agree with, from what I hear. My grandkids live in Arizona, so I don't see it firsthand.

I feel safe on my street, and I trust the sheriff. When I fell last year, the fire department came in minutes, and those young men were so kind to me.

My neighbor, Carol, checks on me. She's the one I trust. And my radio host. He tells it like it is.

Since my husband passed, I don't get out much. Carol is about the only person I see most weeks, and my children live out of state.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r22' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've cleaned rooms at one of the big resorts on the coast for nine years. We clean sixteen rooms a shift now. It used to be twelve. They raised the number when they cut staff in the pandemic, and they never brought the people back.

I don't trust the company. They said the cuts were temporary. They said the new app for assigning rooms would make it easier. It made it faster for them and harder for us. Last year they changed the health plan, and my share went up eighty dollars a month. Nobody asked us.

My daughter is in high school. Her counselor helped her apply for a summer program at the university, and she got in. I trust that school.

The clinic, it depends who you see. One doctor listens and the other one looks at the computer the whole time.

I haven't followed politics since the election. They talk about the hospitality industry on TV, but they're talking about the owners, not us.

When a guest grabbed one of the housekeepers, hotel security handled it and the police were never called. The company wanted it kept quiet. I don't think anyone would protect us if something happened.

I get my news on WhatsApp from family and friends, and from the Spanish station. My sister-in-law works at the same hotel. We talk every day, and she always knows what's really happening.

I work so many shifts that I don't have time for anyone besides my family and my sister-in-law. I don't really know people outside the hotel.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r23' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I've worked in county public health for twelve years. I trust the science. I've done the analyses and I know how carefully we work. What I've learned to distrust is what happens to that science once it reaches the political level.

During the pandemic I prepared a recommendation on school reopening, with data, confidence intervals, and caveats. By the time it reached the press conference, the caveats were gone and the message had been shaped to fit what the board of supervisors wanted to hear. Then when guidance had to change, we looked like we'd been lying. I've watched trust in my department collapse, and a lot of it was self-inflicted by leaders who overpromised certainty.

Since then, two supervisors have tried to cut our budget as payback. Some of my colleagues have left the field.

Schools I trust. The superintendent worked closely with us, and the teachers were heroic.

Economically I'm comfortable but not rich. I see the economic gradient in every health dataset I analyze.

I work closely with emergency services during disasters. During the floods, the county's emergency operations center was the best-run thing I've seen in government: clear roles and honest briefings. I trust our first responders.

I read journals, CDC reports, and a range of news outlets from left to right on purpose. I want to know what people are hearing.

I have good friends from work and from my running club, and I'm active at my kids' school. Most of my connections run through work, though.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r24' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I opened my salon eight years ago after working in other people's salons for ten. I have six employees now, most of them family or friends from church.

My kids are my pride. My son is at UC Davis studying engineering, and my daughter is a junior at the high school. The teachers pushed them both, and the school helped us with financial aid forms I couldn't understand. I trust that school with my whole heart.

The health system confuses me. Last year I had pain in my stomach. The doctor ordered tests, but the insurance said no. I went to urgent care, and they sent me to the ER. Three visits and three bills, and nobody explained anything. My English is good for business but not for medical words. Now I wait until it's very bad.

During the pandemic I got a small-business loan, and it saved us. But the bank first said no. It was the Vietnamese business association that helped me apply again.

Politics, I don't trust much. They visit our community before elections and then forget us.

After the attacks on Asian elders in the news, I worried about my mother walking to the store. The police came and spoke at our business association, but I don't know if they would really come fast for us.

I read Vietnamese news online and watch some local TV. My business association has a group chat where we share information. That's my main source.

Most of my employees are family or friends from church, and I help run the business association. When someone in our community needs help, they usually call me first.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 1 and p.profile_key = 'r25' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I run a crew of twelve in the strawberry fields. I've done this for eleven years. The workers trust me because I don't lie to them about the pay or the hours.

This fall the heat was bad, and the state rules say we stop at a certain temperature. The county sent texts in Spanish, which is new. But the grower wanted to finish the field. I stopped my crew anyway and the grower was angry. Nobody from the state came to check.

The sheriff has a new deputy who speaks Spanish. He gave me his card. I haven't called him. People still worry. One man on my crew got a ticket for a broken taillight and was asked where he lives. Maybe it means nothing.

The clinic in town is better now. The navigator helped two of my workers.

My kids are in school here and they are doing well.

I get news from the radio and from the other crew leaders. We have a WhatsApp group.

My wife's family lives close by, and we see the same families at church and at our kids' games. If we need help, there's always someone.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 2 and p.profile_key = 'r26' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I was a nurse at the regional hospital for thirty-five years. Now I drive older people from my church to appointments.

The best thing that has happened this year is the clinic reopening in the valley with the navigator. I've watched people who wouldn't go to a doctor go because Lupe called them. She knows everybody's grandmother.

What still bothers me is the billing. I sat with a woman who got three bills for one visit. The navigator fixed it, but she shouldn't have had to.

The sheriff and the fire department have always been good to our seniors.

I read the paper and talk to everyone at church. I can usually tell which rumors are wrong because I know the people involved.

I've lived in this valley all my life. Between church, the hospital and the people I drive, I know just about everyone.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 2 and p.profile_key = 'r27' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I drive for two apps, mostly evenings and airport runs. Last month one of them changed how it pays for airport trips. I found out when my weekly total dropped by a hundred and forty dollars. There was an email. It said the change would "improve earnings opportunities."

I don't trust the apps. I trust the other drivers. We have a group chat where we warn each other.

I went back to the community college for an HVAC certificate. The instructor is great and there's a job board.

The police are fine with me. I've been pulled over once in four years.

I don't go to the doctor. I don't have insurance that's worth anything.

The drivers' group chat is about the only community I'm part of. I don't know my neighbors, and I work when everybody else is free.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 2 and p.profile_key = 'r28' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I started teaching fourth grade at Bayview in August. I love it. The other teachers took me in, and the principal visits my room every week.

I commute fifty minutes each way because I can't afford anything closer. I've heard about the teacher housing plan. If it doesn't happen, I don't know if I can stay more than two years.

I like that the district publishes reading data now. My class's numbers will be on there. That's scary, but fair.

I'm on my parents' health insurance until I'm twenty-six.

I get my news from Instagram and from my teacher friends. I try to check things that sound too extreme.

Because I commute, I don't really know anyone here outside of school yet. My friends are back where I live.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 2 and p.profile_key = 'r29' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
update public.ctp_profiles p set description = $story$I coordinate the Vietnamese business association. Most of our members own nail salons, restaurants, and small shops.

Last spring our members were afraid for their parents after the attacks on Asian elders in the news. We asked the police for a walking patrol and they said yes. The officer learned some Vietnamese words. Our parents feel safer walking now.

The county interpreter line has also helped many members at the clinic.

The banks are still hard. Two members were turned down for loans even with good records, then approved after we helped them reapply.

I trust the people in our association and our temple. I read Vietnamese news and the local paper.

I grew up here, and my parents' friends watched me grow up. Between the association and the temple, I'm in touch with hundreds of families.$story$ from public.ctp_waves w where p.wave_id = w.id and w.wave_number = 2 and p.profile_key = 'r30' and p.community_id = 'c6fb2981-f02b-4823-84b2-27a6dafba990';
commit;
