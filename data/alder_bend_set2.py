"""Alder Bend, second set (rev11.22, December 2026): 40 invented demo stories
written so that patterns are easy to see when the stories are viewed together.

Everything here is fictional: the town, the people, the institutions and the
stories. Written to show what the Trust Cube can find, not field data.

Each story answers the current story prompt: the storyteller picks one area
and tells one experience from their own life in detail, touches briefly on
the other areas, and ends with their answer to the interviewer's question
"If you needed help unexpectedly, how many people in your community, outside
your household, could you count on to help you in person?"
6 or more = deeply connected, 3-5 = moderately, 1-2 = lightly, none = isolated.

Patterns built in (with some exceptions, as in any real set):
- Trust in every domain rises with how connected a resident is.
- Younger residents with few people to count on mostly choose public safety
  (stops, searches, reports nobody answered).
- Working-age residents with few ties mostly choose economic opportunity
  (the cannery closing, the online-only workforce center, app-set shifts,
  the permit office).
- Parents with more ties mostly choose education (the Lincoln closure).
- Residents 65 and over mostly choose health (the pharmacy closing, the
  Route 4 bus cut, the clinic's phone interpreter).
- Economic opportunity is the lowest domain overall; education varies least.

Shared places (all invented): Eastside Clinic (in-person interpreters replaced
by a phone line), the Main Street pharmacy (closed in the spring), Lincoln
Elementary (the board voted to close it), the Harlow cannery (closed last
year), the River Road warehouse (shifts by app), Officer Lena Park (community
liaison officer), the promotoras (community health workers) from St. Brigid's,
the online-only workforce center, the city permit office, the skate park,
Route 4 bus (cut), Alder Bend Community College.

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

S('b1', 'Jaylen, delivery driver', '18_29 man under_5 hourly_gig english no hs_or_less isolated', 0, 'public_safety',
  (15, 30, 35, 15),
  ('Searched at the skate park twice; his break-in report got an automatic email and nothing else',
   'Urgent care bill three times the estimate; avoids going back',
   '~Dropped out of the college\'s evening class when the app changed the busy hours',
   'App cut pay per delivery and deactivated him for two days with no one to call'),
  'fairness-:Searched at the skate park while others were left alone|accountability-:Break-in report and app deactivation went to no person|candor-:Urgent care estimate far below the bill',
  'fairness', None,
  'Officers searched his bag at the skate park twice, and when his car was broken into, the online report went nowhere.',
  'An officer who calls back about a report, and searches that are explained.',
  'Jaylen knows almost no one in Alder Bend and meets institutions only through forms, apps and stops. Each encounter taught him that no one answers, so he has stopped asking.',
  """
I picked feeling safe, because in this town I don't.

I moved here a year and a half ago for cheaper rent. I deliver food through an app, mostly nights. I don't really know anybody. My roommate moved out in the spring and I took over the lease.

Last summer I was at the skate park around eight with two guys I'd met there. Two officers walked up and told us to empty our backpacks on the bench. My phone charger, my sketch pad, a bag of chips. They didn't find anything because there was nothing to find. There was a man walking his dog right past us and another guy drinking a beer on the bench by the fountain, and nobody asked them anything. When I asked why us, one officer said, "Complaints." That's all. In August it happened again, different officers, same speech.

Then in October somebody broke my car window outside my apartment and took my jacket and the phone mount I need for work. I called the police. The woman said for property crimes I should file online. I did that night. I got an automatic email with a number. Nobody called. Nobody came to look at the glass. I swept it up myself and paid two hundred dollars for the window.

So the only two times the police and I crossed paths, once they treated me like a suspect and once they treated me like a form. I don't call them anymore. If something happens, I handle it or I let it go.

What would change my mind? An officer who calls back about a report, even to say "we can't do much." And if they search people, tell them why.

Work is the same. In the spring the app cut the pay per delivery, so I make about four dollars less an hour. In September it deactivated me for two days because a customer said the food was late. The restaurant was late, not me. There is no phone number, just a chat bot. I lost two nights of pay.

I signed up for an evening class at the community college. The teacher was decent. But when the app moved the busy hours, I couldn't make class, and I dropped it.

I went to urgent care for my wrist. They were quick. The bill came three months later, three times what the desk said. I haven't been back to a doctor since.

If something happened suddenly? Honestly, nobody. My family is in another state. I'd figure it out.
""")

S('b2', 'Sofia, warehouse picker', '18_29 woman under_5 hourly_gig spanish yes hs_or_less isolated', 0, 'public_safety',
  (15, 30, 45, 20),
  ('Asked for ID at the bus stop three times after night shifts; would not call the police',
   'Phone interpreter at the clinic during her pregnancy; she nodded without understanding',
   '~Son\'s Head Start teacher is kind; waited a year for the spot',
   'Warehouse app moves her shifts overnight; no supervisor to call'),
  'fairness-:Stopped for ID at the bus stop with no reason given|care-:Phone interpreter during prenatal visits|accountability-:No person behind the shift app',
  'fairness', None,
  'Officers asked for her ID at the River Road bus stop three times after night shifts without saying why.',
  'Officers who explain why they stop someone, and a person she could call about safety in Spanish.',
  'Sofia is a young mother with no one nearby to call. Being stopped at the bus stop made the police feel like a risk rather than a help, and every other system she meets is an app or a phone line.',
  """
I want to talk about feeling safe, because I am alone here with my son and I don't feel safe.

I came to Alder Bend two years ago with my boyfriend. We are not together now. I am twenty-one. I pick orders at the River Road warehouse, and my son Mateo is three.

My shift ends at eleven at night. I wait for the last bus on River Road, under the light by the gas station. Three times this year a police car stopped, and the officer asked me for ID. The first time I thought it was a mistake. I showed my ID. He looked at it a long time and gave it back and drove away. He didn't say why. The second time, a different officer asked what I was doing there. I said waiting for the bus, I work at the warehouse, I had my vest on. The third time I started to cry, and he said, "Calm down, it's routine."

I don't know what is routine. Nobody told me. Now I am more afraid of the car stopping than of the street. When a man yelled at me outside the laundromat in March, I didn't call the police. I walked home fast and locked the door. Who would I call? They already think I am doing something wrong.

My neighbor across the hall told me her cousin was stopped the same way and they took her to the station to check her papers, and she missed two days of work. I don't know if that is true. But when you have nobody to ask, the stories you hear are the only information you have, and they all say the same thing: stay away.

What would change my mind is an officer who explains why they stop someone. Or a person who speaks Spanish who I could call about safety, someone I know. People talk about Officer Park, but I have never seen her on River Road.

The warehouse is hard too. The shifts come through an app, and it moves my shift in the middle of the night. There is no supervisor to call, only a message that says they will answer in 48 hours.

When I was pregnant, the Eastside Clinic used the phone interpreter. The call cut out and I didn't understand about the vitamins. I said yes to everything.

Mateo finally got into Head Start after waiting a year. His teacher, Miss Ana, is very kind and sends notes in Spanish. That is the one place I feel someone knows us.

If I needed help suddenly, I have no one here. Only my son.
""")

S('b3', 'Dante, night line cook', '18_29 man 5_14 hourly_gig english no hs_or_less isolated', 0, 'public_safety',
  (15, 35, 45, 10),
  ('Stopped and patted down three times walking home from his night shift',
   '~Urgent care treated a burn well; the cost scared him',
   '~Bounced between schools in foster care; one teacher stuck by him',
   'Manager changes shifts at will; pay low; no one to complain to'),
  'fairness-:Stopped repeatedly walking home from work|accountability-:Complaints only in person during business hours|care-:No one checked on him after foster care',
  'fairness', None,
  'He has been stopped three times walking home from the diner at midnight, once patted down against a car.',
  'Officers who get to know who he is instead of stopping him again.',
  'Dante aged out of foster care and walks home alone after midnight. Repeated stops by officers who never learn his name have made the police feel like something to avoid.',
  """
I'll talk about safety, since that's what I deal with every night.

I cook nights at the diner on the highway. My shift ends at midnight, sometimes one. I walk home, about two miles, because I don't have a car and the bus stops at nine.

This year I've been stopped three times walking home. The first time two officers pulled up and asked where I was going, where I was coming from, could I prove it. I said the diner. They said, "We've had break-ins around here." The second time an officer patted me down against the car. I had my apron and my work shoes in my bag. They smelled like the fryer. He looked at them and let me go. The third time it was the same first officer, and I'm pretty sure he recognized me, and he still asked me all the same questions.

Nobody ever said sorry. Nobody said, "We see you walk home from work, have a good night."

I asked my manager if he could write a letter saying I work there, so I could show it. He laughed and said, "Just don't look suspicious." I don't know how to look less suspicious walking home from work.

I looked up how to make a complaint. It said to come to the station in person, during business hours. I sleep during business hours.

So if something happened to me, I wouldn't call them. If one of them just got to know who I am, the guy who makes their eggs, it would be different.

I aged out of foster care at eighteen. I came to Alder Bend because a foster family I liked lived here, but they moved a year later. Nobody from the agency checked on me after my birthday. School was rough. I went to five schools. One teacher at the high school, Mr. Brandt, kept calling me when I skipped, and I finished because of him.

Pay is low, and the manager moves my shifts whenever he wants. There's nobody above him to talk to. The owner lives in the city.

I burned my arm on the grill last winter and went to urgent care. They were good about it, but the bill was almost a week's pay.

If I needed help suddenly? No one. That's just how it is.
""")

S('b4', 'Riley, community college student', '18_29 other under_5 student english no some_college lightly_connected', 1, 'public_safety',
  (30, 35, 50, 35),
  ('Officer told them harassment was "just words" and drove off',
   'Campus counseling wait was six weeks when they needed it',
   '~College counselor planned their classes; the Route 4 cut nearly ended evening classes',
   'Campus library job; sees no work in the field locally'),
  'care-:Officer dismissed harassment and left|voice+:Student government won a shuttle after the bus cut|competence+:Counselor mapped out their classes',
  'care', 'competence',
  'Two men followed and harassed them from the bus stop; the officer they flagged down said it was "just words" and drove away.',
  'Officers who take harassment seriously, write it down and follow up.',
  'Riley moved to Alder Bend for the community college and knows one person well. One night downtown, and an officer who would not get out of his car, now shapes where they go.',
  """
I'm going to talk about safety, because one night changed how I move through this town.

I moved here last year for the community college's nursing prerequisites. Rent is cheaper than the city, which is the only reason. I'm nonbinary, and I knew a smaller town might be harder, but I figured I could keep my head down.

In October I was walking from the bus stop on Main to my apartment around eight. Two guys came out of the bar and started following me, yelling things about how I look, what I "really" am. One of them threw a cup. I walked faster and they kept pace for two blocks. Then I saw a patrol car stopped at the light. I knocked on the window and told the officer what was happening. The guys were right there, maybe thirty feet back.

The officer looked at them, looked at me, and said it was "just words" and that I should walk a different way home. He didn't get out of the car. He didn't take my name. When the light changed, he drove off. The guys laughed.

I don't go downtown after dark anymore. I stopped going to a study group that met at the coffee shop at night. I take the long way, or I don't go. That's what it cost me.

What would change my mind is an officer who takes a report like that seriously, writes it down, and follows up, even if nothing can be done that night. I've heard Officer Park is different. I've never met her.

The college has been the good part. My counselor, Ms. Reyes, sat with me and mapped out every class I need, semester by semester. When the Route 4 bus got cut, a lot of us couldn't get to evening classes. I went to the student government meeting and spoke, and they got the college to run a shuttle. That worked because someone listened. But it took a semester, and two people I knew dropped out first.

The campus health center is nice, but the wait for counseling was six weeks, and I needed it after that night.

I work at the campus library, about fifteen hours a week. I don't see jobs here in my field after I finish, so I'll probably leave once I'm done.

If I needed help in person, suddenly? One person. My friend Dev from class. That's it.
""")

S('b5', "Marco, mechanic's apprentice", '18_29 man 5_14 hourly_gig spanish no hs_or_less lightly_connected', 2, 'public_safety',
  (30, 45, 50, 30),
  ('Pulled over twice for "fitting a description"; hands shaking, no explanation',
   '~Clinic fine for a work injury; phone interpreter used for his mother',
   '~High school shop teacher got him the apprenticeship',
   'Apprentice wage barely above minimum; shop owner fair but hours uncertain'),
  'fairness-:Stopped twice in his car for fitting a description|candor-:Never told what the description was|competence+:Shop teacher found him the apprenticeship',
  'fairness', 'competence',
  'He was pulled over twice in one month for "fitting a description" that no one would describe.',
  'Being told why he was stopped, and officers who treat young drivers the same as everyone else.',
  'Marco is learning a trade and keeps to work and family. Two unexplained stops taught him to expect suspicion from the police, while a teacher who believed in him is why he has a future in town at all.',
  """
I'll talk about safety. More exactly, the police and me.

I'm twenty. I came here at ten with my mom. I'm an apprentice at a mechanic shop on the east side. I'm good with engines. I bought my first car last year, an old white Civic I fixed myself.

In March I got pulled over on Cedar, coming home from the shop. The officer said I "fit a description." I asked what description. He said, "Just a description." He looked at my license and registration, shone his light in the back seat, and let me go. No ticket. Two weeks later, same thing on River Road, different officer, same words. "You fit a description." This time he asked me to step out of the car, and he looked in the trunk.

Both times they were polite, I'll say that. But my hands were shaking on the wheel, and I kept thinking about what my mom said: keep your hands where they can see them, say yes sir. I hadn't done anything. I don't know what the description was. Half the cars in this town are white Civics.

I told my mom about the second time and she didn't sleep that night. She made me promise to text her every time I drive home. So now I text her from the shop, and again when I park. I'm twenty and I text my mom like a little kid, because of two traffic stops that nobody ever explained.

Now when I see a patrol car behind me, my stomach drops. If someone hit my car in a parking lot, I'd probably just leave it. I don't want to start a conversation with them.

What would change my mind is somebody telling me why. If there was a robbery and the guy drove a white car, okay, say that. And treat us the same as the older guys. My boss drives a white truck and nobody pulls him over.

The good part of my life here is the shop. Mr. Alvarez, my shop teacher at Alder Bend High, called the owner and told him I was the best student he'd had in ten years. That's how I got the apprenticeship. The owner is fair with me, but the pay is barely above minimum and some weeks there are fewer hours.

I hurt my hand on a brake job and went to the Eastside Clinic. They fixed it fine. When my mom goes, they use the phone interpreter, so I go with her to translate. It's okay because I can.

If I needed help suddenly, two people: my cousin Luis and my boss.
""")

S('b6', 'Aaliyah, pharmacy cashier', '18_29 woman 5_14 hourly_gig english yes some_college lightly_connected', 2, 'public_safety',
  (30, 45, 40, 20),
  ('Called about a man following customers; waited forty minutes on the non-emergency line',
   '~Works at the highway pharmacy; sees seniors who can\'t get there',
   'Daughter\'s preschool notices confusing; unsure about Lincoln next year',
   'Store keeps her at 29 hours to avoid benefits'),
  'accountability-:Non-emergency line on hold forty minutes; no follow-up|care-:Store manager told her to handle it herself|fairness-:Kept just under full time',
  'accountability', None,
  'When a man was following customers to their cars, she was on hold forty minutes with the police non-emergency line and no one came.',
  'A non-emergency line someone answers, and an officer who follows up.',
  'Aaliyah works the late shift at the highway pharmacy with a small daughter at home and two people she can count on. The night nobody came made her stop expecting help.',
  """
I want to talk about feeling safe, because of something that happened at work.

I'm a cashier at the pharmacy on the highway, the one everybody has to use now that Main Street closed. I work the late shift, until ten. I have a four-year-old, Nia. My mom watches her at night.

In January there was a man in the parking lot who kept following customers to their cars. Older people mostly, asking for money, getting close. One lady came back inside shaking. My manager was gone, so I called the police non-emergency number. I was on hold for forty minutes. Forty minutes. I watched him through the window the whole time. When someone finally answered, they said they would "send someone when available." Nobody came. At closing I walked to my car with my keys between my fingers.

Two weeks later the same man was back. This time a customer called 911 from her car, and an officer came in about ten minutes and talked to him. So I guess you have to call 911 to get anyone. But nobody tells you that, and I didn't want to be the person who called 911 over something that wasn't an emergency. I still don't know what the rule is.

The next day I told my manager. He said, "Just lock the door and don't engage." That was the plan.

I don't know if I should have called 911. Nobody tells you what counts. And if the non-emergency line takes forty minutes, what is it for?

So now I don't call. I walk out with the other cashier, or I wait for my cousin to pick me up. What would change my mind is a non-emergency line that somebody answers, and an officer who comes back the next day and says, "We heard about this."

The pharmacy itself tells you a lot about this town. Since Main Street closed, half my customers are seniors who came on a neighbor's ride. Some of them are buying two weeks of pills when they need three months, because that's all they can carry or afford that day. The pharmacists are good people, they try.

Work is tight. They keep me at 29 hours so they don't have to give benefits. I asked about full time and my manager laughed, nicely.

Nia's preschool is fine, but I get confused by the papers about Lincoln and next year. Nobody has said where she'll go for kindergarten.

If something happened suddenly, two people: my mom and my cousin Tasha.
""")

S('b7', 'Tyrese, looking for work', '18_29 man under_5 looking english no hs_or_less lightly_connected', 1, 'economic_opportunity',
  (45, 45, 45, 10),
  ('~Police moved him along from the library parking lot but pointed him to a shelter in the city',
   '~ER treated an infection; the bill went to collections',
   '~Library staff told him about the college\'s free GED class',
   'Sixty online applications through the workforce site and no reply; no address, no bank account'),
  'accountability-:Online job applications go nowhere|care+:Library staff helped him|fairness-:App-based hiring needs a bank account and address',
  'accountability', 'care',
  'He has sent sixty applications through the online workforce center and never heard back from a person.',
  'A real person at the workforce center who looks at his applications and tells him honestly what is wrong.',
  'Tyrese came to Alder Bend for warehouse work that never came through and now lives in his car. Job systems that never answer have taught him that applying is pointless; the library is the one place that treated him as a person.',
  """
I'll talk about work, because finding a job is the whole thing for me right now.

I came here last year because a friend said there were warehouse jobs and I could stay with him. He kicked me out after two months. Since then I've been sleeping in my car or on a couch when someone offers.

The warehouse on River Road hires through an app. The app wants a bank account and an address. I don't have either right now. So I tried the workforce center. Everybody says "go to the workforce center," but the office downtown is closed, and the workforce center is a website. I made an account at the library. I've sent sixty applications. Sixty. Warehouses, fast food, landscaping, car wash. I keep a list in my notebook.

Not one call. Not even a "no." I don't know if a person ever reads them. One time I put the library as my address, and I think that made it worse.

I tried calling the number on the website. A recording sends you back to the website.

What would change my mind is one real person who looks at my applications and tells me what's wrong with them. Even if what's wrong is me, I'd rather know. Right now it feels like applying into a hole.

I used to think if you kept trying, eventually somebody would see you. Now I think the system is built so nobody has to. You don't get a no, so you can't even ask why. You just stop hearing anything, and after a while you stop sending.

The library has been the best part of this town. Ms. Bea at the front desk saves me the computer in the corner, and she told me the community college has a free GED class on Tuesday nights. I didn't finish high school back home. I'm going to try it in January.

The police knocked on my car window twice in the library lot. The first officer told me to move. The second one also told me to move, but he gave me a paper with the shelter in the city and a number for a program. I haven't called it yet, but he didn't have to do that.

I went to the emergency room for an infection in my hand. They were fine, they fixed it. Now there's a bill in collections for nine hundred dollars.

If I needed help suddenly? One person. Ms. Bea, maybe. That's kind of sad to say.
""")

S('b8', 'Emily, nursing student', '18_29 woman 15_plus student english no some_college moderately_connected', 4, 'education',
  (55, 50, 60, 40),
  ('~Mostly trusts the police; knows several officers from high school',
   '~Clinical hours at Eastside Clinic; nurses honest about the interpreter cut',
   'Nursing instructors and the college tutoring center pulled her through anatomy',
   'Part-time barista; worried about student loans'),
  'competence+:Instructors and tutoring center helped her pass anatomy|care+:An instructor checked on her after a family death|candor+:Nurses honest about problems at the clinic',
  'competence', 'competence',
  'After failing her first anatomy exam, an instructor and the college tutoring center helped her pass the course.',
  'Keep the small classes and the evening tutoring the college has now.',
  'Emily grew up in Alder Bend and is training to be a nurse. The community college earned her trust by noticing when she was struggling and helping her through it.',
  """
I'll talk about education, because the community college is the reason I believe I'll actually become a nurse.

I'm twenty-two. I grew up here. I'm in the nursing program at Alder Bend Community College, second year, and I work at the coffee shop on Main twenty hours a week.

My first semester I failed the first anatomy exam. Not a bad grade, a real F. I sat in my car and cried and thought maybe I'm not smart enough. The next day my instructor, Ms. Okafor, emailed me. She didn't scold me. She asked me to come to her office hours and we went through every question I missed. She said I knew more than I showed, I just didn't know how to study for that kind of test. Then she walked me down the hall to the tutoring center and introduced me to the tutor by name.

I went to tutoring twice a week, Tuesday and Thursday nights, which mattered because I work days. I got a B on the next exam and an A on the final. I still have that first test in a drawer.

What made the difference wasn't only that she was nice. It was that the college had a real system behind her. The tutoring center was open at night. The tutor had taken the same class. When I missed a session, they emailed to ask if I was okay. I didn't fall through a crack, because somebody was watching the cracks.

In the spring my grandpa died. I missed a week. Ms. Okafor called, not emailed, called, to say take the time and we'll figure out the labs. They did.

So I trust the college, because they've shown me what they'll do when things go wrong. The one thing I'd ask is that they keep it this way: the small classes and the night tutoring. I've heard there might be budget cuts.

My clinical hours are at the Eastside Clinic. The nurses there are amazing teachers. They're also honest about the problems, like how the phone interpreter fails Spanish-speaking moms. I respect them more for that, but it worries me about the place.

I know a lot of the officers from high school. I mostly trust them. I know friends who aren't from here feel differently.

Money is tight. I'm taking out loans and I try not to think about the total.

If I needed help suddenly, four people: my mom, my best friend, my neighbor, and my study partner from the program.
""")

S('b9', 'Diego, college student and youth coach', '18_29 man 15_plus student spanish no some_college deeply_connected', 7, 'education',
  (75, 70, 70, 65),
  ('Officer Park coaches with him; trusts the police he knows',
   'Clinic gives free physicals to the soccer league; nurses great with the kids',
   'High school teachers and the college transfer advisor opened the way to a university',
   'Part-time job at the hardware store; owner flexible about class times'),
  'competence+:Transfer advisor built his plan to a university|care+:Teachers drove him to his placement test and wrote letters|voice+:College listened to students about the shuttle',
  'competence', 'care',
  'His high school teachers and the college transfer advisor built a plan that got him admitted to a university with credit for every class.',
  'Nothing needs repairing; he wants the transfer advising to stay.',
  'Diego has lived in Alder Bend his whole life and has many people to count on. Teachers and advisors who went out of their way for him are the reason his trust in schools is high.',
  """
I'll talk about education. It's the part of this town that has done the most for me.

I've lived in Alder Bend my whole life. I'm twenty, in my second year at the community college, and I coach the under-10 team in the youth soccer league. My parents came from Jalisco; I'm the first in my family in college.

In high school I didn't think about college at all. Mrs. Lin, my English teacher, kept me after class one day in junior year and asked what I was planning. I said work. She said, "You could do both." She helped me fill out the financial aid forms with my parents, in Spanish, at our kitchen table. When my car broke down the morning of the college placement test, Mr. Alvarez, the shop teacher, drove me there himself.

At the college, the transfer advisor, Mr. Bautista, sat with me my first week and made a plan: every class, every semester, which ones count at which university. He checked it every term. Last month I got my admission letter from the state university, with credit for every single class I took. Not one wasted.

My mom cried when I read it to her. My dad framed it, which is a little embarrassing, but okay. My younger sister is a sophomore now, and Mrs. Lin already asked her what she's planning. I told my sister to say "both."

That's why I trust the schools here. Not because they're perfect, but because people kept their word to me. When Route 4 got cut, students went to the college and they started a shuttle. They listened.

The only thing I'd ask is that they keep the transfer advising. Other students should get Mr. Bautista too.

Officer Lena Park is our assistant coach. She's at every Saturday game in a league T-shirt. When my friend got stopped walking home from a game, she drove over and talked to the other officer. I trust the police I know. I know it's different for guys who don't know her.

The league gets free sports physicals at the Eastside Clinic, and the nurses are great with the kids.

I work part time at the hardware store. Paul, the owner, schedules me around my classes.

If I needed help suddenly? Seven at least. My parents' friends, my coaches, Paul, Officer Park, my teammates, and my old teachers.
""")

S('b10', "Hannah, teacher's aide and young mom", '18_29 woman 15_plus hourly_gig english yes some_college deeply_connected', 6, 'public_safety',
  (80, 70, 60, 45),
  ('Officer Park and the neighborhood watch helped her leave a violent relationship safely',
   'Pediatrician at the clinic takes time with her son',
   '~Loves her job at Lincoln; worried what happens to aides when it closes',
   '~Aide pay low and her hours may be cut with the closure'),
  'care+:Officer Park checked on her for weeks|competence+:Officers handled the protective order carefully|accountability+:Officer followed up when the order was violated',
  'care', 'care',
  'When she left an abusive partner, Officer Park helped with the protective order, checked on her for weeks, and came at once when he showed up.',
  'Nothing to repair; she wants every officer to work the way Officer Park does.',
  'Hannah grew up here and has a wide circle. When she needed protection, the police she knew followed through, and that experience anchors her trust.',
  """
I'll talk about feeling safe and getting help. This is a good story, mostly, and I want people to hear that those exist.

I'm twenty-six. I grew up here. I'm a teacher's aide at Lincoln Elementary, and I have a son, Owen, who's five.

Two years ago I was with someone who hurt me. I won't go into it. One night it got bad and my neighbor, Mrs. Ortiz, called the police. The officer who came was Lena Park. I'd known her a little from my high school, she used to come talk to our class. She didn't rush me. She sat at my kitchen table with Owen asleep in the next room and asked what I wanted to happen. Not what she wanted. What I wanted.

She helped me with the protective order. She explained every step and drove me to the courthouse when my car wouldn't start. For a month she stopped by or texted every few days. "Just checking." The neighborhood watch, Bill and Frank and the others, started walking past my house on Tuesday nights. I didn't even ask them to.

In April he showed up anyway, in my driveway, yelling. I called 911 and an officer was there in six minutes. They arrested him. Officer Park called me the next morning to tell me what would happen next in court, and she was there when I testified.

I think about what would have happened if I'd lived somewhere I didn't know anyone, or if the first officer had just told me to calm down and left. I'm not sure I would have called the second time. The reason I trusted 911 that night in April is that the first night went the way it did. Trust is something they earned with me, one visit at a time.

I don't think every officer would have done what she did. But the ones I met did their jobs, and they did them like they cared. If I could change one thing, it would be that everyone got an officer like her, not just people who happen to know her.

Owen's pediatrician at the clinic, Dr. Shah, always takes her time with us.

I love my job at Lincoln. But with the closing, nobody has told the aides if we have jobs next year. The pay is already low; I also babysit on weekends.

If something happened suddenly, six people for sure: my mom, my sister, Mrs. Ortiz, Officer Park, and Bill and Frank from the watch.
""")

S('b11', 'Carmen, PTA president', '30_44 woman 5_14 salaried spanish yes some_college deeply_connected', 8, 'education',
  (65, 75, 50, 75),
  ('Officer Park at every school carnival; trusts the police she knows',
   'Works at the dental office; clinic does well with what it has',
   '~Teachers wonderful; board claimed "no organized opposition" with her 600-signature petition in hand',
   'Steady job with benefits'),
  'voice-:Board ignored a 600-signature petition|candor-:Board member said there was no organized opposition|care+:Teachers and parents organized together',
  'candor', 'care',
  'She delivered a 600-signature petition against the Lincoln closure, and at the vote a board member said there had been "no organized opposition."',
  'A public correction from the board, and a place on the agenda when parents organize.',
  'Carmen leads the PTA and has many people to count on. Her trust in teachers grew through the fight over Lincoln, while her trust in the board broke when it misstated what parents had done.',
  """
I'll talk about education. I'm the PTA president at Lincoln Elementary, and the closure is the story of my year.

I'm a dental assistant. I have two kids at Lincoln, in second and fourth grade. We came to Alder Bend eight years ago, and Lincoln is how I met almost everyone I know here.

When the closure was proposed in January, we had six weeks before the vote. The PTA board met in my kitchen. We decided to do it right: be respectful, be organized, show the board how many families cared. We made a petition in English and Spanish, went door to door, and stood outside the grocery store on weekends. We got six hundred signatures in two weeks. That's more than the number of kids at Lincoln.

I put the petition in a binder with a cover letter and hand-delivered it to the superintendent's office. I got a receipt from the secretary. We also asked for a slot on the board agenda to present it. We didn't get one.

At the vote, one board member said, and I wrote it down, that there had been "no organized opposition" to the closure. I was sitting in the front row with the binder in my lap. A couple of moms behind me actually gasped. I stood up and held up the binder. The chair told me I was out of order.

Afterwards, a reporter from the Gazette asked the board member about it. He said he meant "no organized alternative proposal." That isn't what he said, and it isn't true either; the budget committee wrote three.

That's when I stopped trusting the board. Not because they voted to close. Boards make hard choices. Because they said something untrue about us, to our faces, and nobody corrected it.

What would rebuild trust? A public correction. Acknowledge the petition exists. And next time parents organize, put us on the agenda.

The bright side is the teachers. We organized together, did the potlucks, wrote the letters. Mr. Ellis and Nate and the others were in it with us. Those relationships will outlast the building. I trust the teachers more now than I did a year ago.

Officer Park comes to our Halloween carnival every year. The kids love her. She did the face painting last year, very badly.

I work in health care, and our clinic does a good job with what it has.

My job is steady, with benefits. We're okay.

If I needed help suddenly, eight people for sure: PTA moms, my sister, my neighbor Gina, my comadre, Mr. Ellis from school.
""")

S('b12', 'Nate, fourth-grade teacher', '30_44 man 5_14 salaried english yes ba_plus moderately_connected', 5, 'education',
  (55, 50, 40, 60),
  ('~Police careful with children during the lockdown drill; little other contact',
   '~Family uses the clinic; long waits but no complaints',
   'Learned Lincoln was closing from the newspaper; staff told not to talk to families',
   'Teacher salary modest; tutors three evenings a week'),
  'candor-:Teachers learned of the closure from the newspaper|voice-:Staff not consulted and told not to discuss it|care+:Parents rallied around the teachers',
  'candor', 'care',
  'He learned his school was closing from a newspaper article a parent emailed him at 7 a.m.; the district then told staff not to discuss it with families.',
  'Tell staff first, or at least at the same time, and ask them before decisions are final.',
  'Nate teaches fourth grade at Lincoln. The district\'s handling of the closure broke his trust in the central office, while the parents\' response deepened his trust in the families he serves.',
  """
I'll talk about education. I teach fourth grade at Lincoln Elementary. This is my eighth year.

On a Tuesday in January, at 7 a.m., a parent emailed me an article from the Alder Bend Gazette. The headline said the district was recommending closing Lincoln. That's how I found out. I walked into the building and the principal was in the hallway holding the same printout. She hadn't been told either. The district sent a staff email at 3:40 that afternoon, after the kids were gone, calling it "preliminary" and asking us not to discuss it with families.

By then every family had read the paper.

I've thought a lot about why that hurt so much. It wasn't just the decision. It was that the people who would carry it out, the people families would come to with questions, were the last to know. Then we were told to stay quiet. Nobody asked the staff anything. We know which kids will have a forty-minute bus ride. We know which families don't have cars. Nobody wanted to know.

A mom stopped me at pickup the next day and asked if her son would still have me next year. I had to say I didn't know, and I couldn't talk about it. She looked at me like I was hiding something. I was, because I'd been told to.

That's the moment I keep coming back to. Eight years of building trust with families, and one email from the district made me look like part of the secret.

What would rebuild my trust in the central office is honesty and timing: tell staff first, or at the same time, and ask us before decisions are final.

The parents have been incredible. The PTA organized a potluck for the staff the following week. Carmen collected six hundred signatures. One dad brought coffee to the staff room every Friday for a month. The trust between families and teachers is real. It's deeper than before. It's the central office that's broken.

The police came to run our lockdown drill in the fall, and the officer was careful not to scare the kids. She sat on the rug and explained it like a game. That's about all my contact with them.

My family uses the clinic. The waits are long, but no complaints.

Teacher pay here is modest. I tutor three evenings a week to make it work. My wife works at the library.

If I needed help suddenly, five people: two colleagues, my neighbor, and a couple of parents who've become friends.
""")

S('b13', 'Priya, accountant and school parent', '30_44 woman 5_14 salaried other yes ba_plus moderately_connected', 4, 'education',
  (50, 55, 40, 55),
  ('~Police professional after a fender bender; little other contact',
   '~Pediatrician careful; clinic scheduling slow',
   'Budget committee\'s three alternatives to closing Lincoln never reached the board',
   '~Good salary; housing costs high'),
  'voice-:Committee alternatives never presented|candor-:Superintendent said all options were considered|competence+:Pediatrician careful and thorough',
  'voice', 'competence',
  'She spent eight evenings on a district budget committee whose three alternatives to closing Lincoln were never shown to the board.',
  'Put the committee\'s report in front of the board publicly and explain the choice.',
  'Priya is an accountant who volunteered her skills to the district. Being asked for help and then ignored taught her not to volunteer again.',
  """
I'll talk about education, because I gave my time to try to help the district, and it taught me not to do it again.

I'm an accountant at a firm in town. Two kids, one at Lincoln in second grade and one in middle school. We moved here from the Bay Area five years ago for a quieter life. My parents speak Gujarati at home with the kids.

When the district said last fall it might need to close a school, they asked for parent volunteers for a budget committee. I signed up right away. Honestly, I was excited. This is what I'm good at. There were nine of us: parents, a retired principal, a teacher. We met eight times, Tuesday nights, two hours each, and went line by line through the budget.

We wrote three real alternatives to closing Lincoln. One, share a principal between Lincoln and Jefferson. Two, rent Lincoln's empty wing to the county for its early childhood program, which wanted space. Three, phase the change over two years so families could plan. We costed each one. The second option alone covered about seventy percent of the gap. We wrote a twelve-page report and handed it in.

At the board meeting, the superintendent said "all options were considered" and recommended closing Lincoln. Our report was never mentioned. Not once. I went home and read the minutes from every meeting since. It never appeared on an agenda. I don't think the board ever saw it.

I'm not naive. They might have rejected our ideas. But they asked for our help and then acted as if we didn't exist. I emailed the superintendent asking what happened to the report. The answer was one line thanking me for my "engagement."

I won't volunteer again. That's the real cost. They lost the people most willing to help.

What would change my mind is if they put our report, and any other alternatives, in front of the board publicly and explained why they chose what they chose.

Other parts of life here are fine. Our pediatrician at the clinic, Dr. Shah, is careful and calls back with lab results herself, though getting an appointment takes weeks.

When someone rear-ended me on Main Street, the police were there in minutes and very professional.

We're comfortable, but a house here costs almost what it did in the city.

If I needed help suddenly, four people: two neighbors, my friend from the committee, and my sister-in-law.
""")

S('b14', 'Luz, home daycare owner', '30_44 woman 5_14 self_employed spanish yes some_college moderately_connected', 3, 'education',
  (60, 55, 40, 40),
  ('Officer Park visited the daycare; kids wave at police cars now',
   '~Promotoras help her families; phone interpreter frustrating at the clinic',
   'Board never asked childcare providers; four after-school families will lose care',
   '~State subsidy payments two months late, floated on a credit card'),
  'voice-:Board never asked childcare providers|competence-:Subsidy payments late for three years|care+:Promotoras support her families',
  'voice', 'care',
  'The Lincoln closure will cut her off from four after-school families, and no one from the board ever asked childcare providers.',
  'Ask providers before deciding, and plan for after-school care at the new school.',
  'Luz runs a home daycare near Lincoln. The board\'s decision affects her income and her families, yet no one asked people like her.',
  """
I'll talk about education, because the Lincoln closing affects my business and my families, and nobody thought about us.

I run a licensed daycare in my home. Six little ones during the day, and after school I pick up four more kids from Lincoln, which is three blocks away. I walk them back holding a rope with handles, you've seen it. Their parents work until five or six. They trust me with their kids, and I take that very seriously.

When Lincoln closes, those four kids go to the school across the highway. I can't walk there, it's too far and the highway is dangerous. I can't drive them, because I can't leave the six babies. So those families will lose me, or I lose them. Either way, four families have no after-school care, and I lose almost a third of my income.

Nobody from the board asked childcare providers anything. There are at least five of us in the Lincoln area. I went to the meeting and said this in my three minutes. A board member wrote something down. No one ever called me.

One of my moms, Marisol, works the breakfast shift and her son has asthma. She asked me, crying, what she's supposed to do. I didn't have an answer. Nobody does.

Another provider, Doña Lupe, told me she is thinking of closing her daycare if she loses her Lincoln kids. Then there are even fewer places for babies. The board saved money on one building and nobody counted what it costs the rest of us.

What would make me trust them is if they asked people like me before deciding, and made a plan: a bus that stops at the daycares, or an after-school program at the new school with enough spots.

There is another problem. The state pays me for two of the kids through the subsidy program. The payments come two months late, every time. I float it on my credit card and pay interest. I called the office; they said the system is slow. It has been slow for three years.

Good things: Officer Park came to visit the daycare once and let the kids sit in the police car and turn on the lights. They talked about it for weeks. Now they wave at every police car.

The promotoras help my families a lot, with insurance and appointments. At the clinic the phone interpreter is frustrating, but I speak English, so I help my moms when they ask.

If I needed help suddenly, three people: my mom, my husband's sister, and one of my daycare moms.
""")

S('b15', 'Marcus, ER nurse and dad', '30_44 man 15_plus salaried english yes ba_plus deeply_connected', 6, 'health',
  (75, 80, 60, 65),
  ('Works beside police in the ER; trusts how they handle crises',
   'Hospital care for his daughter\'s appendicitis was fast, honest and kind',
   '~Teachers good; unsure about the board after the Lincoln vote',
   'Union nursing job; secure'),
  'competence+:Surgeons and nurses caught his daughter\'s appendicitis early|candor+:Doctor explained the risks honestly|care+:Nurses kept him informed overnight',
  'competence', 'competence',
  'When his daughter\'s appendix nearly burst, the regional hospital moved fast, explained everything honestly, and kept him informed all night.',
  'Keep the hospital staffed so that care like his daughter\'s is not luck.',
  'Marcus is an ER nurse with deep roots. Seeing his own daughter cared for well, from the inside, strengthened his trust in local health care, though he knows the clinic struggles.',
  """
I'll talk about health. I work in it, but this story is about being on the other side, as a dad.

I'm an ER nurse at the regional hospital. Thirteen years. I grew up in Alder Bend, and my wife and I have two kids, Maya, nine, and Leo, six.

Last March, Maya woke up at two in the morning with a stomachache. Kids get stomachaches. By four she was curled up and wouldn't let me touch her right side, and I knew. We drove to the hospital. I was scared in a way I'm never scared at work.

The triage nurse, who I've worked with for years, didn't treat us like staff. She treated us like a family. The doctor examined Maya and ordered an ultrasound within twenty minutes. Appendicitis, close to rupturing. The surgeon came down himself, sat on the edge of the bed, and explained to Maya, not just to me, what would happen. He told me straight that if it ruptured, recovery would be longer, and they wanted to go now. No sugarcoating.

They operated by seven. A nurse came out every hour to tell us where things were, even when the answer was "still going." Maya came home two days later. She shows everyone her scar.

The part I keep thinking about is the honesty. At work I've seen doctors soften things until the family doesn't understand how serious it is. That night, nobody softened anything, and somehow that made me calmer, not more scared. I knew exactly where we stood. When the surgeon came out and said, "It went well, it hadn't ruptured," I believed him completely, because he hadn't told me anything rosy before.

I know how lucky that was. I know what a short-staffed night looks like, and it could have been one. What would make me trust the system even more is keeping it staffed so that care like Maya's isn't luck.

I'm also honest about the Eastside Clinic. My friend Denise works there and she's furious about the phone interpreter. I believe her. The hospital and the clinic are different worlds.

The police and I work together most nights in the ER. They handle people in crisis better than people think. I trust them.

The kids' teachers are great. I don't know what to think about the board after the Lincoln vote.

My job is union and secure. We're fine.

If I needed help suddenly, six people at least: my parents, my brother, my neighbor Joe, and two guys from my softball team.
""")

S('b16', 'Rosa, laid-off cannery packer', '30_44 woman under_5 looking spanish yes hs_or_less isolated', 0, 'economic_opportunity',
  (30, 35, 45, 5),
  ('Doesn\'t bother the police and avoids them',
   'Insurance ended; phone interpreter left her confused about her blood sugar',
   '~Son\'s teacher kind, but closure papers only in English',
   'Told jobs were safe at Christmas; cannery closed in April; workforce website in English only'),
  'candor-:Told at Christmas the jobs were safe|accountability-:Workforce center website only, mostly in English|care-:No one followed up with laid-off workers',
  'candor', None,
  'At the Christmas party her manager said the jobs were safe; the cannery closed in April, and the only help was a website in English.',
  'The truth early when a company is closing, and a Spanish-speaking person who helps her find work.',
  'Rosa came to Alder Bend for cannery work and lost it within two years. With no one to call and every system online and in English, she has come to expect nothing from employers or job programs.',
  """
I want to talk about work, because I lost my job, and since then every door has no one behind it.

I came to Alder Bend three years ago because my cousin said the cannery was hiring. I packed peaches at Harlow. It was hard work, but it was steady, and I could rent an apartment for me and my son, Javi.

At the Christmas party, the manager stood up and told us, "Your jobs are safe, next year will be a good year." We clapped. I bought Javi a bicycle on credit because of that speech. In April they closed. A letter in English and one week.

My cousin moved to Fresno for work. I stayed because Javi was in school.

After that they gave us a paper with the website of the workforce center. The office downtown was already closed. The website is in English. There is a button for Spanish, but it only changes the first page; after that, everything is English again.

Javi is twelve. He helps me at night. He reads the questions, I answer, he types. But he has homework, and he gets tired, and sometimes I see him worried, and I don't want my son to carry this. It's been a year without work. I clean houses sometimes, for cash, when someone gives me a name.

One time I went to the community center because someone said a man helps with jobs on Wednesdays. I waited two hours. He didn't come that week.

What would make me trust again: the truth, early, when a company will close. And a person who speaks Spanish, in an office, who helps me find work. Not a website.

My insurance ended with the job. I went to the clinic once and they used the phone interpreter. The doctor said something about my sugar. I didn't understand. They gave me a paper in English. I put it in a drawer.

I know I should go back. But going back means another phone that cuts out, another paper I can't read, and a bill I can't pay. When you are alone, you choose which problems you can carry. This one I leave in the drawer.

Javi's teacher is kind to him. But the papers about Lincoln closing came only in English. I found out what they said from another mom at the bus stop, two weeks later.

The police, I don't bother them. I stay away.

If I needed help suddenly, there is no one. My cousin left. I don't really know anyone here.
""")

S('b17', 'Kevin, rideshare driver', '30_44 man 5_14 hourly_gig english no some_college lightly_connected', 2, 'economic_opportunity',
  (45, 45, 50, 15),
  ('~Pulled over once; polite but no reason given',
   '~Uninsured; clinic good when he goes',
   '~Community college accounting teachers good; dropped the evening class when hours changed',
   'Deactivated by the app for eight days with no person to appeal to; rates cut'),
  'accountability-:Deactivated with no human to appeal to|fairness-:Rates cut after reinstatement|competence+:College instructors good',
  'accountability', None,
  'The rideshare app deactivated him for eight days with no reason and no person to appeal to, then cut his rates when he came back.',
  'A real person who can explain a deactivation and hear an appeal.',
  'Kevin drives for a rideshare app and has two people he can count on. Being switched off by a machine, with no one to answer, has made him distrust the platform that pays him.',
  """
I'll talk about earning a living, because driving is my whole income and this year I learned I have no say in it.

I drive for a rideshare app, mostly airport runs and the bars on Friday and Saturday nights. Six years now. Before that I worked at the cannery, until I saw what was coming and left.

In August I opened the app on a Monday morning and it said my account was "temporarily deactivated pending review." No reason. I hadn't had a complaint. My rating was 4.9. I wrote to support five times. Every time I got the same automatic message: "Our team is reviewing your account. We appreciate your patience." There is no phone number. There is no office in the valley. I drove an hour to the city to the drivers' hub and it was closed, a sign on the door with the same website.

After eight days I was back on, with no explanation. I lost about a thousand dollars that week. I paid my rent late and the landlord charged a fee. And when I came back, the rates were lower. They called it a market adjustment. Gas went up the same month. I make less than two years ago, working more hours.

I don't trust that company at all, because there's nobody to hold responsible. A machine turned me off and a machine turned me on. If there were a real person to appeal to, someone who could tell me what happened, I would feel different. Even if the answer was bad.

Other drivers have the same stories. We have a group chat. Every few weeks somebody gets switched off, and we all guess why: a bad rating, a long route, a customer who lied. Nobody knows. We're running a business for a boss we can't talk to.

My buddy says, "Go back to school." I tried. I took accounting at the community college. Good teachers, really good, one of them stayed late to help me with spreadsheets. But when the app moved the busy hours, I couldn't make the evening class, and I dropped it.

The police pulled me over once this year. "You fit a description." They were polite, I'll say that, but they never said what the description was, and I lost the passenger's tip.

I don't go to the clinic unless I'm really sick, because I don't have insurance. When I go, they're good to me.

If I needed help suddenly, two people: my brother and my friend from the college.
""")

S('b18', 'Thuy, nail technician', '30_44 woman under_5 hourly_gig other yes hs_or_less lightly_connected', 1, 'economic_opportunity',
  (35, 35, 40, 15),
  ('Didn\'t report a robbery at the salon; afraid it would cause trouble',
   'No Vietnamese interpreter at the clinic; used her daughter',
   '~Daughter\'s teacher patient; school notices hard to read',
   'Paid by commission with tips withheld; owner changes rules; license transfer stalled'),
  'fairness-:Owner withholds part of her tips|accountability-:License transfer stuck with no one to ask|care-:Daughter used as interpreter at the clinic',
  'fairness', None,
  'The salon owner keeps part of her tips and changes the commission when he likes, and her license transfer has been stuck for months.',
  'Someone she can ask about her rights at work, and a license office that answers.',
  'Thuy works in a nail salon and has one friend in town. She has no one to tell when the rules at work change against her, so she keeps quiet and keeps working.',
  """
I want to talk about work, because I work six days and still I am behind.

I came to Alder Bend two years ago with my daughter, Linh. She is eight. I am a nail technician at a salon on the highway, not my salon, another man's salon. In Vietnam I had my own small shop.

The owner pays by commission. When I started, he said forty percent and all tips are mine. In the summer he said business is slow, now thirty-five percent. In the fall he said card tips have a fee, so he keeps part. I asked how much fee. He said, "Standard." I think it is more than the fee. Some weeks I lose fifty or sixty dollars this way. Who do I ask? He is the owner. If I complain, he gives my clients to the new girl.

I want my own chair, or my own shop again. For that I need my license from the state, and to move my license from another state where I worked first. I sent the papers in May. Nothing. I called; the recording says email. I emailed three times. Nothing. It is December. The man at the beauty supply said, "They are slow, wait." I am waiting.

What would help me trust: a person I can ask about my rights at work, in Vietnamese or slow English, and a license office that answers. Then I could build something.

In March two young men came in and took money from the drawer. I didn't call the police. The owner said not to, he didn't want trouble. I was afraid too. I don't know the police here.

At the Eastside Clinic there is no Vietnamese interpreter. When I took Linh for her ear, they asked if she could translate for me. She is eight. She translated "infection" with a word that means something else, and I was scared for two days until the pharmacist explained.

Linh's teacher is very patient with her. The papers from school are hard for me to read. Linh reads them to me.

Sometimes I think the problem is the same in every place: there is a rule, but nobody tells me the rule, and when I ask, the answer is "standard" or "wait" or a recording. In the salon, at the license office, at the clinic. So I stop asking. I just work more.

If I needed help suddenly, one person: my friend Hoa, from the other salon.
""")

S('b19', 'Andre, laid-off warehouse lead', '30_44 man 5_14 looking english yes hs_or_less isolated', 0, 'economic_opportunity',
  (20, 25, 35, 5),
  ('Called about someone trying car doors; no one came',
   'Stopped taking his son to the dentist when insurance ended',
   '~Son\'s bus ride will be forty minutes after Lincoln closes',
   'Told no one would lose their job to robots; shift cut three months later; 112 applications, no replies'),
  'candor-:Manager said robots would not replace jobs|accountability-:Online applications vanish|care-:No follow-up from anyone',
  'candor', None,
  'His warehouse manager promised the new robots would not cost anyone a job; three months later his whole shift was cut.',
  'Honesty from employers, and a person who reads his resume and tells him what is wrong.',
  'Andre trained new workers at the River Road warehouse until his shift was cut. A broken promise and a job search with no replies have left him withdrawn, with no one to call.',
  """
I'll talk about work. Losing my job broke something in me, and I'm still trying to figure out how to get back.

I worked at the River Road warehouse for six years, picking, then training new pickers. I was good at it. I had a lead badge. Last year they brought in robots for picking, those big orange shelves that drive themselves. At a meeting in the break room, the site manager stood up and said, "No one's losing their job. The robots will help you, not replace you." People asked questions. He said it again, slower, like we were slow.

Three months later they cut my whole shift. Sixty people. A text message, and an email with a link to a severance form.

So that's the first thing. They told us something they must have known wasn't true.

Since then I've applied for everything on the workforce center website. Warehouses, delivery, maintenance, even fast food. I keep a spreadsheet. A hundred and twelve applications. Four automated rejections, nothing else. I called the workforce center number. It's a recording that sends you back to the website. I drove for a delivery app for a while, but my car died in the spring and I can't afford to fix it.

I don't believe what employers tell me anymore, and I don't believe anybody's reading my applications. If there was one person who would look at my resume and tell me honestly what's wrong, I'd listen.

When the insurance ended, I stopped taking my son to the dentist. He has a cavity. I feel terrible about that every time he chews on one side.

My son is at Lincoln. Next year, after it closes, his bus ride will be forty minutes each way. He's seven.

I called the police once, when someone was trying car doors on our street at night. No one came. I called back an hour later. They said a car had driven by. I never saw it.

My wife works nights at the hospital laundry, and I'm home with my son during the day. I lost touch with my coworkers. They scattered. I don't really go out. Some days I don't talk to another adult until she gets home.

I used to be the guy who showed new people where the break room was and how not to wreck their back lifting. Now I wouldn't know who to call to ask for a ride. It happened slowly and then all at once.

If I needed help suddenly? No one, really.
""")

S('b20', 'Sam, remote software tester', '30_44 other under_5 salaried english no ba_plus isolated', 0, 'public_safety',
  (15, 35, 35, 30),
  ('Officer called a hate slur on their fence "kids being kids" and took no photos',
   'Clinic portal says no new patients; no one explains how to get a doctor',
   '~No children; no view on schools',
   '~Remote job is secure but ties them to nothing local'),
  'care-:Officer dismissed vandalism with a slur|accountability-:Camera footage sent, no reply|competence-:Clinic portal closed to new patients',
  'care', None,
  'Someone tore down their pride flag twice and spray-painted a slur on their fence; the officer said it was "kids being kids" and never followed up on the camera footage.',
  'An officer who treats it as real: photos, questions, and a follow-up.',
  'Sam works remotely and knows no one in Alder Bend. One dismissive police visit after a hate incident made the town feel unsafe and pushed them further inward.',
  """
I'll talk about safety, because what happened at my house is why I've pulled back from this town.

I test software for a company in Seattle, from home. I moved to Alder Bend two years ago for cheaper rent and a yard. I'm nonbinary, and I'd lived in cities where that wasn't something I thought about every day.

Last June I hung a pride flag on my porch. Two weeks later it was torn down and thrown in the street. I put up another. In July someone tore that one down too and spray-painted a slur on my fence, in red, in letters two feet tall.

I called the police. An officer came about an hour later. He looked at the fence for maybe a minute and said it was probably "kids being kids." He didn't take photos. He didn't ask if I'd seen anyone or if I had a camera, which I did. He gave me a card with a report number and left. I followed up by email with the camera footage, which shows a pickup truck and part of a plate. I never heard back. I emailed again in August. Nothing.

I painted over the fence myself. It took two coats. I haven't put the flag back. I keep the blinds closed more than I used to, and I flinch when a truck slows down outside.

What hurt wasn't the vandalism, honestly. It was that the person whose job it was to take it seriously didn't. If an officer had treated it like a real thing, taken photos, asked questions, come back, I'd feel safer even if they never caught anyone. That's all I needed: to be treated like it mattered.

Health care hasn't been much better. I've been trying to get a primary care doctor at the clinic for a year. The portal says "no new patients." When I call, I'm told to use the portal. There's nobody to explain how a new person gets in, so I drive to urgent care in the city when I need something.

Money is fine. My job is solid, and it doesn't depend on anything here. Sometimes I think that's part of the problem: nothing ties me in.

I don't know anyone, really. Working from home doesn't help. I don't have kids, so I don't have a view on the school stuff.

If I needed help suddenly? No one. I'd call a rideshare to the ER.
""")

S('b21', 'Jess, diner waitress', '30_44 woman 5_14 hourly_gig english yes hs_or_less lightly_connected', 2, 'public_safety',
  (30, 35, 45, 30),
  ('Reported a man threatening her outside the diner; told to "call if he comes back" and nothing more',
   'Phone tree at the clinic dropped her calls; went to urgent care instead',
   '~Daughter\'s teacher caring; worried about the longer bus ride',
   'Tips shared unevenly; schedule posted Sunday night for Monday'),
  'care-:Officer brushed off a threat report|accountability-:No follow-up when the man returned|fairness-:Schedule and tips set unevenly by the manager',
  'care', None,
  'A regular customer threatened her in the diner parking lot; the officer took no report, and when the man came back nobody followed up.',
  'An officer who writes it down, checks back, and tells her what she can do.',
  'Jess is a single mother working breakfast shifts with two people to call on. A threat that the police treated as nothing made her feel she must protect herself alone.',
  """
I'll talk about feeling safe, because I don't, not at work and not walking to my car.

I've waitressed at the diner on the highway for seven years. I have a daughter, Kaylee, who's eight. Her dad isn't around.

Last spring a regular, a guy who'd always been a little too friendly, started waiting for me in the parking lot after my shift. First he just wanted to "talk." Then one morning he blocked my car door and said if I kept ignoring him, I'd be sorry. He said it smiling. I got in the passenger side and climbed over and drove away shaking.

I went to the police station that afternoon. The officer at the desk listened and asked if he'd touched me. I said no. He said there wasn't much they could do, but "call if he comes back." He didn't write anything down that I saw. He didn't ask the guy's name, and I knew it, because it's on his credit card every Tuesday.

He came back two weeks later. I called. An officer drove by about forty minutes later, after he'd gone. Nobody called me after. I asked my manager to ban him, and he said he couldn't lose customers over "a misunderstanding."

So now my cook walks me to my car. That's the safety plan: a fifty-eight-year-old man named Hal with a bad knee. If the police had written it down, run his name, told me about a restraining order, anything, I'd trust them to help next time. Right now I think they'd come after something happened, not before.

Work's tough in other ways. The manager posts the schedule Sunday night for Monday, and the tip split goes to whoever he likes that week.

When Kaylee had a fever I tried calling the clinic three times. The phone tree dropped me every time. I took her to urgent care and paid out of pocket.

Kaylee's teacher at Lincoln is wonderful, she notices everything. Next year after the closing, Kaylee will be on a bus at 7:05, and I start work at 6. I haven't figured that out yet. The district keeps saying "details to come."

I know other women at the diner have had the same kind of guy. We warn each other. One of the cooks keeps a list of plates on the fridge in the back. That's what people do when they don't think anyone official is going to help: they build their own system, and it's a list on a fridge.

If something happened suddenly, two people: my mom, and Hal from the diner.
""")

S('b22', 'Hector, former cannery mechanic', '45_64 man 15_plus looking spanish yes hs_or_less lightly_connected', 2, 'economic_opportunity',
  (40, 45, 40, 10),
  ('~Officer Park helped his son after a fender bender; otherwise little contact',
   '~Promotoras helped him enroll in coverage after the layoff',
   'Learned Lincoln was closing from Facebook before the school told parents',
   'Forty online applications, not one call; the website has no place for his skills'),
  'accountability-:Workforce center is a website with no one to talk to|competence-:Job site cannot read his skills|care+:Promotoras helped with coverage',
  'accountability', 'care',
  'After nineteen years fixing machines at the cannery, he sent forty applications through the online workforce center and never got a call.',
  'A person at the workforce center who knows what he can do and calls employers.',
  'Hector is a skilled mechanic who lost his job when the cannery closed. The online-only job system cannot see what he can do, and he has stopped believing it will.',
  """
My story is about work, about trying to find a job after the cannery.

I fixed machines at the Harlow cannery for nineteen years. Conveyors, sealers, the big pressure cookers. When something broke at two in the morning, they called me, and I came. When the cannery closed last year, they gave us a paper with the website of the workforce center. The workforce office downtown, the one with real people, had closed the year before. So everything is online.

I filled out forty applications. Forty. I count them in a notebook. Not one call. Not even a letter that says no. The website asks for a resume in a format I don't understand, and it asks me to choose my "skills" from a list, and "mechanic" is not on it in the way I am a mechanic. There is "automotive." There is "maintenance, general." I can fix a line that packs two hundred cans a minute. Where is that on the list?

My daughter, who is fifteen, helps me at night after her homework. She types and I tell her what I did. I feel bad taking her time.

One morning I drove to the old address of the workforce center to ask a person. It was an empty office with a sign on the door that said to use the website.

A man at the packing house told me they need someone who can fix their lines, but they hire through an agency, and the agency is a website again. Everyone tells me to go to a website.

What I need is a person who knows what I can do and calls the employers for me. If there was one person, I would trust the system again. Now I don't.

Other parts of my life gave me reasons to trust. When the insurance ended, the promotoras from St. Brigid's sat with me after Mass and helped me sign up for coverage. Doña Carmen called me two weeks later to make sure the card came.

My son had a fender bender last year at the light on Main. Officer Park came. She was respectful and explained everything to him in Spanish so he would not be scared.

My youngest is at Lincoln. I found out it was closing from a Facebook post before the school sent anything to the parents. That is not right.

If I needed help suddenly, two people: my compadre and my brother-in-law across town.
""")

S('b23', 'Linda, former cannery shift supervisor', '45_64 woman 15_plus looking english no some_college lightly_connected', 1, 'economic_opportunity',
  (40, 40, 45, 10),
  ('~No complaints about police; little contact',
   'Insurance ended; skipping blood pressure checks',
   '~Kids grown; schools did right by them',
   'Plant manager said the plant was safe a month before it closed; no one from the city followed up'),
  'candor-:Plant manager said the plant was safe a month before closing|accountability-:Online workforce portal gives no feedback|care-:No one followed up with laid-off workers',
  'candor', None,
  'In March the plant manager told workers the plant was safe; in April it closed, and she had passed his promise on to her crew.',
  'Honesty early, even with bad news, and real feedback on job applications.',
  'Linda supervised a cannery shift for twenty-two years. Passing on a manager\'s false promise to her crew cost her their trust and her own, and the job search since has been silence.',
  """
My story is about work and how the plant ended.

I supervised the second shift at the Harlow cannery for twenty-two years. Forty people under me. I knew their kids' names, who was going through a divorce, whose mother was sick. In March last year, the plant manager stood up at an all-hands meeting in the break room and said, and I remember the words, "The plant is safe. Orders are good. Nobody needs to be looking for another job."

A few of my people had offers from the warehouse. They turned them down after that meeting because I told them to believe him. I believed him.

The next month they announced the closing. Basically a week's notice. Corporate had been in talks for months. He knew, or he should have.

That's the part I can't get past. Not the closing. Plants close. It's that I looked my people in the eye and passed his words along. Two of them still won't talk to me, and I don't blame them. One, Rosa, told me at the grocery store that she'd bought her son a bicycle on credit because of that speech. What do you say to that?

The severance lasted four months. The city sent us a letter about the workforce center, which turned out to be a website. I've put in forty-some applications. You click submit and it disappears. No one ever calls to say no, even. I'm fifty-eight. I suspect a computer reads them and throws them out.

Nobody from the city ever followed up with us. No meeting, no job fair, no "here's who's hiring." Two hundred people lost their jobs, and it was like it didn't happen.

I spent the summer applying, and by fall I stopped telling people I was looking, because the question "any luck?" was worse than the silence.

What would change my mind is honesty, first of all. If somebody had told us in March, "It doesn't look good, start looking," I'd have trusted them, even with bad news. And now, one real person at the workforce center who gives you feedback.

My insurance ended with the job. I'm supposed to get my blood pressure checked every three months. I haven't been since summer. I'll go when I get a job.

The police? No complaints. Never had much to do with them.

My kids are grown. The schools here did right by them.

If I needed help suddenly, one person: my old friend Gary from the plant.
""")

S('b24', 'Ramón, roofing contractor', '45_64 man 15_plus self_employed spanish yes hs_or_less moderately_connected', 4, 'economic_opportunity',
  (60, 60, 55, 30),
  ('Police polite and quick when tools were stolen from his truck',
   'Promotoras helped his family get insurance and followed up',
   '~Kids\' teachers good; will drive them across the highway',
   'Permits sat six weeks while a big city company got theirs in four days; lost two jobs'),
  'fairness-:Big contractors\' permits moved faster|competence-:Permit office misfiled his application|care+:Promotoras followed up',
  'fairness', 'care',
  'His permits for two roofs sat six weeks while a large company from the city got theirs in four days; he lost both jobs.',
  'One line for everybody, and applications he can track.',
  'Ramón runs a small roofing crew and has a few people to rely on. He trusts the people he knows; his distrust is aimed at a permit office that seems to move faster for bigger firms.',
  """
My story is about work. I have a small roofing business, me and three guys. Twenty years in Alder Bend, eleven with my own company.

Last spring I had two roofs lined up for May, both houses on the west side, good jobs, almost twenty thousand dollars together. I submitted the permits at the counter on April second with everything: drawings, insurance, the fee. I asked when, and the woman said two weeks, maybe three.

Six weeks. Every week I called, and every week they said it's in the queue. The homeowners got tired of waiting, and the rain was coming in the fall, so both of them went with the big company from the city. That company got their permits in four days. I know because the same inspector told me, laughing, like it was a joke. Then I went to the counter to ask, and they said the system is "first in, first out." It isn't. When I asked to see where my application was, they couldn't find it. It was in the wrong pile.

I lost those jobs. I had to tell one of my guys there was no work for three weeks. He has three kids. That's what it costs when the city doesn't treat small businesses the same.

Now I don't believe what they tell me about time. I add two months to anything they say. I'm thinking of paying a permit expediter, a person who walks your papers through for a fee. That's money I don't have, but maybe it's the only way. Paul at the hardware store says the chamber of commerce is pushing the city to hire more clerks. I'll believe it when I see them.

What would change my mind is a permit office that tracks every application where I can see it, and the same line for everybody. If the big company waits, I wait. Fine.

Somebody stole tools from my truck last year. The police came the same afternoon, polite, took photos, told me to put in a lock box. Fair enough. They didn't find the tools, but they did their part.

The promotoras from St. Brigid's helped my wife and kids get insurance. They called after to check we were okay and the cards came. That's how it should be.

My kids go to Lincoln. Next year they go across the highway. Okay, we'll drive. The teachers have been good to them.

If I needed help suddenly, four people: my three workers and my compadre.
""")

S('b25', 'Grace, home health aide', '45_64 woman 5_14 hourly_gig other no some_college lightly_connected', 2, 'economic_opportunity',
  (35, 35, 50, 15),
  ('Never called the police; unsure they would help someone like her',
   'No Tagalog interpreter; her nursing training means she notices what she misses',
   '~Community college has no bridge program; staff pointed her elsewhere',
   'Nursing degree not recognized; paid per visit with no drive time'),
  'fairness-:Paid per visit with no drive time|accountability-:No office can explain the license steps|care-:Agency ignores aides\' letter',
  'fairness', None,
  'A nurse for eighteen years in Manila, she is paid per visit as an aide here, with no pay for driving, and no office can tell her how to get licensed.',
  'One office that explains the licensing steps, and pay for the hours she actually works.',
  'Grace is a trained nurse working as a home health aide with two friends to call on. Unpaid driving time and a licensing maze with no guide have taught her that the system does not see her skills.',
  """
I choose work, earning a living. I want to tell how my profession disappeared when I crossed the ocean.

I was a nurse in Manila for eighteen years, the last six in an intensive care unit. I trained new nurses. I came here eight years ago because the pay as an aide, even, is more than a nurse at home, and my sister's children need school fees.

Here I am a home health aide. The agency sends me to six clients a day across the valley. I bathe them, give medicines, cook, check their blood pressure. I know more about Mr. Holt's Parkinson's medicines than his doctor does, honestly. The agency pays me for each visit, not for the driving between them. Some days that is two hours I am working, in my car, using my gas, and not paid.

Last year the aides wrote a letter together asking for drive time. All of us signed. The manager said she would "take it to the owners." Six months later the answer came: no, it is industry standard. Nobody came to talk to us. Two women left for the warehouse, where at least the clock runs the whole time.

My nursing degree is not recognized here. To get a license I need my transcripts evaluated, an exam, and bridge classes. It costs thousands, and the classes are in the day, in the city. I asked the workforce center website, and it gave me a list of links. One was broken. One was for another state. I called the state board; it was a recording. I asked at the community college; they were kind, but they don't have that program.

Nobody is responsible for the question. So I keep working as an aide, and my skills are going to sleep.

What would change my mind is one office that can tell me the steps to become a nurse again, and pay for the hours I really work.

At the clinic, my English is good, but sometimes the doctor speaks fast, and there is no Tagalog interpreter. I miss things, and I'm a nurse! Once the doctor changed my thyroid pill and I only understood when I read the bottle.

I have never called the police. I don't know if they would help someone like me, and I don't want to find out.

If I needed help suddenly, two people: my friend Joy, who is also an aide, and my cousin in the next town.
""")

S('b26', 'Tom, food truck owner', '45_64 man 15_plus self_employed english yes hs_or_less moderately_connected', 5, 'economic_opportunity',
  (50, 50, 50, 30),
  ('~Police help with festival parking; one officer rude about his truck\'s spot',
   '~Clinic fine for check-ups; waits long',
   '~Kids\' teachers excellent; board doesn\'t explain',
   'Permit for his second truck took six months; fee raised mid-application without notice'),
  'competence-:Permit office lost his health inspection|candor-:Fee raised with no notice|fairness-:Small businesses wait longest',
  'competence', None,
  'The permit for his second food truck took six months: the office lost his inspection and raised the fee mid-application without telling him.',
  'Fees fixed when he applies, and one person who follows his application from start to end.',
  'Tom has run a food truck in Alder Bend for twenty years and has a handful of people to count on. A slow, disorganized permit process cost him thousands and his patience with the city.',
  """
I want to tell about my business. Twenty years in Alder Bend, and the city still makes it hard.

I have the burger truck by the park and, finally, this year, a second truck by the college. I saved five years for that truck. My son was going to run it.

I applied for the permit in January. They needed a health inspection. The inspector came, passed it, signed the paper. Then the permit office lost the inspection. I had to schedule it again. Five more weeks. Then in April, halfway through, I came to pay the fee, and they said it was seven hundred dollars. It was four hundred when I applied. They changed it in March. Nobody told me. No letter, nothing on the website I could find.

Six months to approve. I was paying for a truck that sat in my driveway, plus insurance. My son took a job at the warehouse while he waited, and now he likes the steady paycheck and won't come back. That six months cost me maybe twelve thousand dollars and my succession plan.

I'm not a big company. I can't have a lawyer call them. I went myself, every two weeks. They weren't rude. They just didn't know. Nobody knew where anything was. Every visit, a new person, starting from zero.

I kept a folder by the end: copies of the inspection, the receipt for the first fee, a page with every date I came in and who I talked to. Twenty-two visits. When I finally got the permit, the clerk said, "See, it worked out." It did not work out. I just outlasted it.

The other truck owners have the same stories. Ernesto with the taco truck waited six months too. We joke that the permit office is the slowest kitchen in town.

What would make me trust them again: tell me the fee when I apply and keep it, and have one person who follows my application from start to end.

At the summer festival the police help us with parking. Most of them are fine and buy lunch. One young officer made me move the truck three times in one morning for no reason I could see. So, mixed.

The clinic is fine for check-ups. You wait a long time.

My kids went to Lincoln and the youngest is still there. The teachers are excellent. The board, I don't know. They don't explain anything; they announce.

If I needed help suddenly, five people: my wife's brothers, two other truck owners, and my neighbor.
""")

S('b27', 'Yolanda, night security guard', '45_64 woman 5_14 hourly_gig spanish yes hs_or_less isolated', 0, 'economic_opportunity',
  (30, 25, 40, 5),
  ('Feels police treat guards like nobody; avoids them',
   'Skipped her own checkups; phone interpreter confused her about a test',
   '~Daughter\'s teachers good; school notices in English',
   'Overtime cut and moved to nights with one day\'s notice; new hires on days at lower pay'),
  'fairness-:Moved to nights while new hires got days|candor-:"Orders from above" with no explanation|accountability-:Main office never answers',
  'fairness', None,
  'With one day\'s notice the company cut all overtime and moved her to nights, then hired two new guards on days at lower pay.',
  'An explanation, two weeks\' notice, and seniority respected.',
  'Yolanda guards a shopping center at night and has no one nearby to call. Being moved without explanation while cheaper hires took her shift taught her that loyalty earns nothing.',
  """
I choose work, earning a living, because this year my job changed overnight and nobody could tell me why.

I work security at the shopping center. Nine years in Alder Bend, six with this company. I am reliable. I have never missed a shift.

In July, on a Thursday, my supervisor called and said: starting Saturday, no more overtime for anybody, and you are moved to nights, ten to six. One day's notice. Overtime was how we paid the rent; it was maybe a third of my money. And nights means I don't see my daughter. I sleep when she is home. She makes her own breakfast at fourteen.

I asked my supervisor why. He said, "Orders from above." I asked who is above. He said he didn't know, the company is in another state now. I called the main office number. It went to a voicemail that was full. A coworker who has been there longer said the company lost a contract and is cutting costs, but nobody official ever said that.

The worst part: they hired two new guards on days, at lower pay. So it is not that there is no work. They gave it to someone cheaper and moved us.

I don't trust the company anymore. If they had explained, if they gave us two weeks, if they let the people with years keep the day shift, I would understand. Business is business. But treat us fair.

My husband left three years ago. My sister went back to Mexico. The other guards on nights, we don't really know each other; we pass at the door. So I have nobody to ask about another job, and no time to look.

The police come to the shopping center sometimes at night. They don't talk to us. They talk to each other. I stay out of their way.

I should go to the doctor. The clinic called about a test last year, with the phone interpreter, and I didn't understand if it was bad. I never went back. I'm always tired now.

My daughter is in eighth grade. Good teachers. The papers from school come in English, and she reads them to me, so I only know what she wants me to know.

If I needed help suddenly, there is no one. Only my daughter. And I don't want her to carry that.
""")

S('b28', 'Gurdeep, owner of a small trucking company', '45_64 man 5_14 self_employed other yes some_college moderately_connected', 3, 'economic_opportunity',
  (55, 60, 55, 30),
  ('~Police professional after a highway accident; little other contact',
   'No Punjabi interpreter; he and his wife go with his parents',
   '~Kids\' middle school teachers good',
   'Fined eleven times while his parking permit sat unprocessed for four months'),
  'fairness-:Fined while waiting on the city\'s own permit|competence-:Permit office slow|competence+:Police handled an accident well',
  'fairness', 'competence',
  'While his parking permit sat unanswered for four months, the city fined his trucks eleven times for parking without it.',
  'A time limit on permits, and fines cancelled when the delay is the city\'s.',
  'Gurdeep runs three trucks and has a few people to rely on. Being charged for a permit and then fined for not having it convinced him the city does not play fair with small firms.',
  """
I want to talk about business, because I have tried to do everything right and the city made me pay for its slowness.

I have three trucks. We haul produce from the valley to the city and back, six days a week. Nine years in Alder Bend. I have five employees, including two drivers.

The trucks need somewhere to park at night. In my first years I rented space at the cannery lot, but when Harlow closed, the new owner put up a fence. So last year I found a lot on the edge of town, on Mill Road, empty for ten years. The owner agreed to lease it to me. I applied to the city for a commercial parking permit in March. I paid the fee. I included a site plan drawn by an engineer.

Four months, no answer. I called every two weeks. "It's under review." Meanwhile I had to park somewhere, so I parked on the side of the industrial road. The city fined me eleven times for overnight commercial parking. Eleven tickets, sixty dollars each. When I went to the counter and said, "I am waiting for your permit so I can stop doing this," the woman said the fines and the permits are different departments. She could not help.

They took my money for the permit, and they took my money for not having the permit. That is not fair. A big company would have a lawyer to call them.

Finally in August the permit came. Nobody said sorry, and nobody took back the fines. I asked. They said the fines were "valid at the time."

What would make me trust them: a time limit for the permit office, and fines cancelled when the delay is theirs. That's all. I don't need special treatment. I need the same rules on both sides of the counter.

The police have been professional. When one of my drivers had an accident on the highway in fog, they handled it well and called me directly.

My parents live with us. At the Eastside Clinic there is no Punjabi interpreter, so my wife or I go with them. It's okay, because we can. Not everyone can.

My kids are at the middle school. Good teachers. Lincoln closing, I don't know much about it.

If I needed help suddenly, three people: my brother, my cousin, and my friend from the gurdwara.
""")

S('b29', 'Denise, clinic nurse', '45_64 woman 15_plus salaried english yes ba_plus deeply_connected', 9, 'health',
  (70, 60, 65, 75),
  ('Wellness checks with police go well; Officer Park knows the families',
   '~Loves her clinic and her colleagues; management overrode nurses on the interpreter cut',
   'Son\'s high school teachers strong',
   'Union job; comfortable'),
  'voice-:Management ignored nurses on the interpreter cut|candor+:She tells patients the truth about the phone line|care+:Partnership with promotoras',
  'voice', 'care',
  'Every nurse signed a letter against replacing in-person interpreters with a phone line; management did it anyway, and a child\'s dose was nearly wrong.',
  'Ask nurses before changing how patients are cared for, and bring back an interpreter in the room for children\'s visits.',
  'Denise has nursed at Eastside Clinic for seventeen years and has a wide circle. She still trusts her colleagues and the promotoras, but her trust in clinic management broke when the nurses\' warning was ignored.',
  """
I'll talk about health, because I work in it, and this year I watched my own clinic break trust with the people we serve.

I've been a nurse at Eastside Clinic for seventeen years. I love that place, and I'm angry at it.

Last winter management announced it would replace our two in-person interpreters, Señora Ruiz and Mr. Duarte, with a phone service. It saved about ninety thousand dollars a year. Every nurse on staff signed a letter saying it would fail our Spanish-speaking families, especially parents of small children. We asked for a meeting. We got fifteen minutes at the end of a staff meeting, and the director said the contract was already signed. Nobody asked the people doing the work.

Now I see moms nodding along to a phone that keeps cutting out, and I can tell they didn't understand. In February we had a near miss on a child's dose. A mother was told two teaspoons instead of half a teaspoon. A pharmacist caught it, not us. I wrote it up as an incident. I never heard back.

So I've changed how I work. I tell patients the truth: the phone line is not good, and if you don't understand, make me stop. I print instructions in Spanish on my own time. I call the promotoras from St. Brigid's when I'm worried about a family, and they go to the house. That partnership is the best thing in our clinic right now, and it's not something management built.

What would restore my trust in management: ask the nurses before you change how patients are cared for, and bring back at least one interpreter in the room for children's visits.

I want to be clear, I trust my colleagues completely. Dr. Lee, Dr. Shah, the other nurses. The care is good when the system lets it be.

I do wellness checks with the police for elderly patients who don't answer the phone. The officers come quickly, and Officer Park especially knows the families. I trust them.

My son is a junior at the high school. His teachers are strong. Lincoln closing doesn't affect us directly, but the way the board did it bothers me. Decide first, listen later. I recognize the pattern.

I have a union job, and we're comfortable.

If I needed help suddenly, nine people at least: my sister, my church friends, my coworkers, and the neighbors on both sides.
""")

S('b30', 'Paul, hardware store owner', '45_64 man 15_plus self_employed english no some_college deeply_connected', 20, 'public_safety',
  (80, 70, 65, 55),
  ('Hosts Officer Park\'s monthly coffee meetup; police follow up on what neighbors raise',
   'Same family doctor at the clinic for twenty years',
   '~Teachers great; the board could have handled Lincoln better',
   '~Business steady; permit office lost his expansion plans twice'),
  'care+:Officer Park\'s monthly coffee meetups|accountability+:Police report back on what was raised|voice+:Neighbors\' concerns shape patrols',
  'accountability', 'care',
  'Officer Park holds a monthly coffee meetup in his store, and when neighbors raised speeding on Elm Street, the police came back with results.',
  'Nothing to repair; spread the coffee meetups to other neighborhoods.',
  'Paul runs the hardware store everyone passes through and can count on dozens of people. Watching the police listen and report back at his monthly meetups is the root of his strong trust.',
  """
I'll talk about public safety, because the best thing happening in this town happens in the back of my store once a month.

My father opened this hardware store in 1979, and I took it over in 2004. Everybody comes through here eventually: contractors at seven a.m., retirees for one screw, kids buying spray paint I won't sell them.

Four years ago Officer Lena Park asked if she could hold a coffee meetup in the back of the store. First Thursday of the month, eight a.m., I supply the coffee and donuts. The first one, three people came. Now it's twenty, sometimes thirty.

People bring everything. Speeding, a barking dog, a car that's been parked too long, kids on the roof of the old cannery. What makes it work is that she writes it down, and next month she reports back. Last year the Elm Street families said cars were flying past the school at forty. She said she'd look into it. The next month she came with numbers: they'd put a speed trailer out, issued thirty-some tickets, and asked the city for a crosswalk. By spring there was a crosswalk. People saw that. Bill's neighborhood watch hands her things at the meetups too; that's how they caught the mailbox thief.

So I trust the police here, and I'll tell you why: not because they're perfect, but because they come back and tell you what they did. That's the whole thing. I know not everyone gets that. The kids who get stopped at the skate park don't come to my coffee meetups. If I could change one thing, it would be a meetup like this on the east side and one by the college.

The permit office is my headache. I'm trying to expand into the empty shop next door, and they lost my plans twice. The chamber of commerce took it to the mayor, and the city promised two more clerks. We'll see.

Dr. Lee at the clinic has been our family doctor for twenty years.

My kids went through Lincoln. The teachers were great. The board could have handled the closure better.

I'll admit my own experience is easy mode. I've lived here my whole life, I know the officers by name, and when I call, they know who's calling. The test of a police department is the people who don't have that, and I don't think we pass it yet. But the coffee meetup shows what passing would look like.

If I needed help suddenly? Twenty people. Thirty. That's the upside of running the hardware store.
""")

S('b31', 'Monica, school bus driver', '45_64 woman 15_plus hourly_gig english yes hs_or_less moderately_connected', 4, 'education',
  (50, 60, 40, 30),
  ('~Police fine at the bus yard; slow to respond to a fight at a stop',
   'Clinic nurses caught her diabetes early',
   'District redrew bus routes for the closure without asking drivers; some kids will ride 45 minutes',
   'Split shift pay; hours cut in summer'),
  'voice-:Drivers not asked about new routes|competence-:Route plan has impossible timings|care+:Teachers check on bus kids',
  'voice', 'care',
  'The district drew new bus routes for the Lincoln closure without asking any drivers; one route has kids riding forty-five minutes and an impossible turn on the highway.',
  'Ask the drivers before routes are final, and fix the timings in writing.',
  'Monica has driven a school bus for fifteen years and knows the families on her route. The district\'s closure plan, drawn without the people who drive it, broke her trust in the central office.',
  """
I'll talk about education. I don't teach, but I drive the kids there, and that's part of it.

I've driven a school bus in Alder Bend for fifteen years. Route 7, the east side, Lincoln and the middle school. I know every kid on my bus, which ones haven't eaten, which ones have a dad who just left. I wave at their parents at the stop. That's trust too.

When the board voted to close Lincoln, the district said transportation would be "redesigned to serve all families." In March they handed us the new routes. Nobody had asked a single driver. My new Route 7 picks up the Lincoln kids at 6:55 and gets them to Jefferson at 7:40. Forty-five minutes for a six-year-old. And it has me making a left turn across the highway at the Mill Road light, with a full bus, at rush hour. Anybody who drives that road knows you can't make that turn in a forty-foot bus.

I wrote it all down, every stop, every time, and gave it to the transportation office. They said they'd "review it." At the next drivers' meeting they handed out the same routes with a new date on top.

So I don't trust the central office to plan this. They didn't ask the people who know, and when we told them, they didn't change anything. What would change my mind is simple: ask the drivers before the routes are final, and fix the timings in writing. Show me the left turn is gone.

The teachers, I trust. When a kid falls asleep on my bus because they're up too early, the teacher walks out to meet them. They check on my bus kids. They're on our side.

The clinic caught my diabetes early, three years ago. The nurse kept calling me until I came in. I'm grateful.

The police are fine. Once there was a fight at a bus stop and it took them twenty minutes to come, but they handled it.

The pay is split shift, mornings and afternoons, and in summer there's nothing. I clean offices in July and August.

If I needed help suddenly, four people: my sister, two other drivers, and my neighbor.
""")

S('b32', 'Earl, warehouse forklift driver', '45_64 man under_5 hourly_gig english no hs_or_less isolated', 0, 'health',
  (25, 20, 35, 15),
  ('Called once about a break-in; officer came the next day',
   'Rationed insulin after the pharmacy closed and the clinic phone line never answered',
   '~No kids here; no view on schools',
   'Warehouse insurance has a high deductible; can\'t afford supplies'),
  'care-:No one noticed he was rationing insulin|accountability-:Clinic phone line never answered|competence-:Refill request lost',
  'accountability', None,
  'After the Main Street pharmacy closed, his insulin refill request got lost and the clinic line never answered; he rationed insulin for a week and ended up in the ER.',
  'A clinic phone that someone answers, and a check that refills actually reach the pharmacy.',
  'Earl moved to Alder Bend alone for a warehouse job and knows no one. Managing diabetes through phone trees and a pharmacy twelve miles away has left him distrustful of the whole health system.',
  """
I'll talk about health, because last winter I ended up in the emergency room over something that should have been a phone call.

I'm fifty-six. I moved here three years ago for a forklift job at the River Road warehouse after my divorce. I don't know anybody. I go to work and I go home.

I'm diabetic, type one since I was a kid. I need insulin every day. For two years I picked it up at the Main Street pharmacy, which was six blocks from my place. Then in the spring it closed. The sign said to use the highway location. That's twelve miles. I drive, so it's doable, but it means the refill has to be there when I get there.

In January I called in my refill to the clinic, because the prescription had run out and needed a new order. The phone tree had me press four numbers and then played music for twenty minutes and hung up. I tried the next day. Same. I sent a message through the portal. No answer. I drove to the clinic on my lunch break, and the woman at the desk said she'd "send it over." I drove to the highway pharmacy after work. Nothing there.

So I started stretching it. Half doses. For about a week. You're not supposed to do that, I know. On the eighth day I was throwing up at work, and a coworker drove me to the emergency room. Two nights in the hospital. The bill is still coming in pieces.

When I got out, the refill was at the pharmacy. It had been sent the day after I went to the ER.

I don't trust the clinic to handle anything now. I use urgent care in the city for anything I can. What would change my mind is a phone line someone actually answers, and somebody checking that a refill really got to the pharmacy. A text, even.

The warehouse insurance has a big deductible, so strips and pump supplies cost me a lot.

I called the police once when someone broke into my shed. The officer came the next day, looked around, and gave me a number. That was it.

I don't have kids here. I don't have a view on the schools.

If I needed help suddenly? No one. I've thought about that, after the ER. No one.
""")

S('b33', 'Walter, retired machinist', '65_plus man 15_plus retired english no hs_or_less isolated', 0, 'health',
  (30, 20, 40, 30),
  ('~Police came forty minutes after he called about a prowler; polite',
   'Pharmacy closed and Route 4 cut; went nine days without heart pills',
   '~No opinion on schools; son went to Lincoln',
   '~Pension covers him if careful; groceries up'),
  'care-:Pharmacy closed with no plan for people without cars|candor-:Told the bus cut would not affect seniors|accountability-:Clinic said he should have planned ahead',
  'care', None,
  'When the Main Street pharmacy closed and the Route 4 bus was cut the same month, mail order took nine days and he went without his heart pills.',
  'Someone checks that people without cars can still get their medicine before services are cut.',
  'Walter is a widower who no longer drives and has no one nearby. Losing the pharmacy and the bus in the same month cut him off from his medicine, and the clinic\'s response made him feel blamed.',
  """
I'll tell you about my heart pills, since that's the thing that shook me.

My wife passed four years ago. Our son is in Arizona. I've been in this house forty-one years, but the neighbors I knew are gone, and the new ones keep to themselves. I don't blame them. Everybody works.

I stopped driving two years ago because of the cataracts. I used to take the Route 4 bus to the Main Street pharmacy, which was six blocks from the stop. Last spring the pharmacy closed. The sign on the door said, "Transfer your prescriptions to our highway location or sign up for mail order." The same month, the county cut Route 4.

The county put out a notice saying the bus cut "would not affect seniors" because of the dial-a-ride. You have to call two days ahead, and half the time the line is busy. I tried four times one week.

So I signed up for mail order. The first shipment took nine days. I ran out of my heart pills on day two. I called the clinic to ask if they could give me a few to tide me over. The woman said I should have planned ahead. I hung up and sat in the kitchen a long time. For seven days I didn't take my pills. I felt my heart doing funny things at night. I didn't tell anyone, because there wasn't anyone to tell.

A lady from the food bank, Helen, found out later from somebody, and now they have volunteers who bring prescriptions to people like me. She's a good woman. But it shouldn't depend on volunteers.

What would change my mind is if somebody at the clinic or the county had checked that people without cars could still get their medicine before they shut things down. A phone call. That's all. "Mr. Walter, how will you get your pills?" Nobody asked.

I called the police once about someone in my yard at night. They came, but it took about forty minutes. A nice enough young man. Whoever it was had gone.

I don't have much opinion about the schools. My son went to Lincoln and he turned out fine.

The pension and the Social Security cover me if I'm careful. Groceries are up. I buy less meat.

If I needed help in person suddenly? No one, really. I'd call 911 and hope.
""")

S('b34', 'Carol, retired teacher', '65_plus woman under_5 retired english no ba_plus isolated', 0, 'health',
  (30, 20, 45, 25),
  ('~Never needed the police; unsure who she would call',
   'Clinic phone tree dropped her calls; portal locked her out; drove the highway at dusk for blood pressure pills',
   '~Volunteered at Lincoln; teachers wonderful, closure a shame',
   '~Pension fine'),
  'competence-:Clinic phone tree and portal failed her|care-:Pharmacy closure with no help for people who cannot drive at night|candor-:Told dial-a-ride would replace the bus',
  'competence', None,
  'The clinic\'s phone tree dropped her calls three days running and the portal locked her out, so she drove the highway at dusk, frightened, to get her blood pressure pills.',
  'A clinic phone that a person answers, and some plan for those without rides.',
  'Carol moved to Alder Bend alone after her husband died and knows no one yet. Phone trees and portals that do not work for her, and a pharmacy she cannot safely reach, have left her feeling the system was built for someone else.',
  """
I'll tell you about health, because that's where living here has frightened me.

I taught third grade for thirty-four years in Sacramento. After my husband died, I sold the house and bought a small place here because it was affordable and quiet. Two years now. It's quieter than I bargained for. I don't know my neighbors. I tried a church, but it didn't take.

Six months after I arrived, the Main Street pharmacy closed. I can drive in daylight, but the highway pharmacy is twelve miles out, and my eyes are bad on that road, with the trucks. In November it gets dark at five.

My blood pressure medicine ran low in December. I called the clinic to ask for a ninety-day supply so I could make fewer trips. The phone tree made me press numbers for ten minutes, then played music, then dropped the call. I tried three days in a row. I tried the patient portal, but it asked for a code sent to an email I couldn't open. I drove to the clinic, and they said the request had to go through the portal.

I ended up driving to the highway pharmacy at four in the afternoon, white-knuckled, and sat in the parking lot for twenty minutes afterwards, shaking. I'm seventy-four. I'm a careful person. And I felt the whole system was arranged for someone who isn't me.

They told us the dial-a-ride would replace the bus. You have to book two days ahead and you have to know where you're going to be. That's not how being sick works.

What would change my mind is a clinic phone that a person answers, and some plan for those of us without rides. A pharmacy delivery. Anything.

I spent my career making sure the slowest reader in the room wasn't left behind. I keep thinking: who is looking out for the slowest patient? It doesn't seem to be anyone's job.

I volunteered to read at Lincoln once. The teachers were wonderful, overworked like we all were. I miss my classroom. It's a shame about the closure.

I've never needed the police. I wouldn't know who to call besides 911.

My pension is fine. That's one thing I don't worry about.

If I needed help in person? No one, if I'm honest. My daughter is four hours away.
""")

S('b35', 'Dolores, retired farmworker', '65_plus woman 15_plus retired spanish no hs_or_less moderately_connected', 4, 'health',
  (50, 65, 55, 50),
  ('~Officer Park spoke at church about scams; still a little afraid of police',
   'Promotora goes with her to every clinic visit; nurses call to check on her',
   '~Grandchildren\'s teachers kind',
   '~Social Security small; rent rises every year'),
  'care+:Promotora goes with her to every visit|competence+:Nurses follow up by phone|care-:Pharmacy closure left her depending on her nephew',
  'care', 'care',
  'When the clinic replaced its interpreter with a phone line, a promotora from St. Brigid\'s began going with her to every visit, and the nurses now call to check on her.',
  'Keep the promotoras, and find a way to get medicine to people without a car.',
  'Dolores is a retired farmworker with a few people she can count on. A promotora and attentive nurses turned a frightening change at the clinic into a reason to trust it again.',
  """
I want to tell about health, about how I was afraid and then I was not afraid, because of one woman.

I worked in the fields for fifteen years and then in the cannery for fifteen more. Now I'm retired. I live alone with my cat, Canela. My nephew lives nearby. I have diabetes and my knees are bad.

For years at the Eastside Clinic there was Señora Ruiz, the interpreter. When they took her away last winter and put in the telephone, I was very scared. The first time, the voice on the phone spoke very fast, with words from another country, and I didn't understand about my sugar numbers. I went home and I cried. I thought, I can't go anymore.

At church I told Doña Carmen. She is one of the promotoras from St. Brigid's. She said, "Next time, I go with you." And she does, every time. She sits next to me. She translates, and she makes the doctor slow down. One time she said to the doctor, "Explain that again, she has a question," because she saw I had a question and was shy. She writes the instructions for me in big letters.

And after, the nurses call me at home to see if I took my pills and what my numbers are. One nurse, Denise, calls me "mija" even though I'm older than her. They know Doña Carmen, and they work together.

So now I trust the clinic again. Not because of the telephone. Because of the people. My sugar is better than it has been in five years.

The thing that is still hard is the pharmacy. When Main Street closed, I didn't know how I would get my insulin. My nephew started picking up my medicine on his way home from work. He's a good boy. But if he moves away, I don't know. What would help is a way to get medicine to people without a car, and to keep the promotoras always.

The police are better than before. Years ago I was afraid of them, and a little still. Officer Park speaks Spanish and she came to our church to talk about phone scams. She gave us her card. Two of my friends got calls from scammers after that, and they called her.

My grandchildren are in school here. The teachers are kind to them.

My Social Security is small. The rent goes up every year. I worry.

If I needed help suddenly, four people: my nephew, Doña Carmen, my friend Chela, and the neighbor.
""")

S('b36', 'Ray, retired long-haul trucker', '65_plus man under_5 retired english no hs_or_less lightly_connected', 1, 'health',
  (45, 30, 50, 40),
  ('~Police fine; never had trouble',
   'Clinic not taking new Medicare patients; drives forty minutes to his old doctor; stretches pills',
   '~No kids at home; no view on schools',
   '~Tight on Social Security'),
  'competence-:Clinic closed to new Medicare patients|accountability-:No one answers or calls back|care-:Pharmacy closure',
  'accountability', None,
  'For a year the clinic has said it is not taking new Medicare patients and to call back; nobody ever does, so he drives forty minutes to his old doctor.',
  'A clinic close by that takes him as a patient, and a phone someone answers.',
  'Ray moved to Alder Bend to be near his daughter and knows almost no one else. Unable to find a local doctor, he has fallen through a gap no one seems responsible for.',
  """
I'll talk about health, because getting medical care here has been the hardest part of moving.

I drove long haul for thirty years. When my knees went, my daughter said, "Dad, come live near us." That was three years ago. I rent a small place six blocks from her.

She's a nurse at the regional hospital and works twelve-hour shifts, so I don't like to bother her. She's got two kids of her own.

When I got here, I called the Eastside Clinic to get a new primary care doctor. They said they weren't taking new Medicare patients. I asked when they would be. They said call back in a few months. I called back every few months for a year. Same answer. The last time, I got a recording and nobody called back. I couldn't find anybody who could tell me who decides that, or where else to go.

So I'm still driving forty minutes each way to my old doctor in the city, when my knees let me and my daughter can't take me. Last winter I skipped two appointments because of fog on the highway. My blood pressure's up. My doctor wants to see me monthly. I'm going every three months.

The pharmacy on Main closed, the one I could get to. Now I wait until my daughter's day off, and she drives me to the highway. Sometimes I stretch the pills to make it.

I feel like I fell through a crack. Nobody did anything wrong to me, exactly. There's just nowhere to go, and no one whose job it is to tell you that.

What would change my mind: a clinic close by that takes me as a patient, and a phone that someone answers.

I spent thirty years on the road. You learn to trust a truck stop that's open at three in the morning when it says it is. That's all I'm asking from a clinic.

The police are fine. Never had trouble with them.

No kids at home, no opinion on the schools.

The money is tight on Social Security, but I manage. I don't eat out.

If I needed help suddenly, one person. My daughter. I don't know anybody else here yet.
""")

S('b37', 'Teresa, retired school secretary', '65_plus woman 15_plus retired english no some_college deeply_connected', 10, 'health',
  (70, 80, 60, 60),
  ('Officer Park checks on seniors on her street; she has her cell number',
   'Neighbors share rides to the highway pharmacy; her doctor of twenty years calls back',
   '~Spent 26 years at Lincoln; angry the board decided before the public meeting',
   'Pension steady; worries about young families\' rents'),
  'care+:Neighbors and doctor look out for her|competence+:Long-time doctor catches problems early|candor-:Board decided Lincoln before the meeting',
  'care', 'care',
  'When the Main Street pharmacy closed, she and her neighbor Gloria organized rides for each other, and her doctor of twenty years caught a medication problem by phone.',
  'Nothing to repair for her; she wants the same help for people without neighbors like hers.',
  'Teresa has lived in Alder Bend all her life and can call on ten people or more. Neighbors and a doctor who knows her have kept her health care working, even as she watches others go without.',
  """
I'll talk about health, because I've been lucky, and I want people to understand what made the difference.

I was the secretary at Lincoln Elementary for twenty-six years. I know half this town because I took their temperature in the front office when they were seven. I'm seventy-two now. I have high blood pressure and a thyroid that needs watching.

When the Main Street pharmacy closed last spring, I was worried. I still drive, but not at night anymore. My neighbor Gloria doesn't drive at all. So we made a deal. Every other Tuesday I drive us both to the highway pharmacy in the daylight, and we have lunch at the diner after. Her nephew takes us when I can't. Then the Lopez family next door heard about it, and now their teenager picks up prescriptions for three of us on the street when he goes to work. We call it the pill run.

In June I started feeling dizzy. I called Dr. Lee's office. A real person answered, Maria, who's been there almost as long as Dr. Lee. She said, "He'll call you back by four," and he did. He asked what I'd changed. I'd started a new cold medicine. He said stop it today, it was fighting my blood pressure pill. I felt better in two days. Twenty years he's been my doctor. He knows my voice.

So I trust my health care. But I know exactly why: I have people, and I have a doctor who knows me. Walter on the east side doesn't. He went nine days without his heart pills. That's the same pharmacy, the same clinic, a different life. What I'd ask for is a way to give the Walters of this town what Gloria and I have.

Officer Lena Park comes to our block party every summer. She knows which of us live alone. I have her cell number, and she's used it to check on me during the heat wave.

The school board, don't get me started. I went to the meeting about Lincoln with forty others, three minutes each, and afterwards a board member told me in the parking lot it had been settled a month before. The teachers are wonderful. The board treated us like an audience.

My pension is steady. I worry more about the young families and their rents.

If I needed help tomorrow? Ten people, easily. Gloria, my church group, the Lopez family, and former parents who still call me Mrs. T.
""")

S('b38', 'Helen, retired nurse and food bank volunteer', '65_plus woman 15_plus retired english no ba_plus deeply_connected', 15, 'health',
  (65, 60, 55, 70),
  ('Police partner with the food bank on wellness checks',
   '~Trusts the clinicians; sees seniors stop medicines since the pharmacy closed; county only "explores options"',
   '~Teachers deserve better than the board gave them',
   'Comfortable pension'),
  'care-:Pharmacy closure and bus cut cut seniors off from medicine|accountability-:County thanked her and did nothing|competence+:Clinicians skilled',
  'care', 'competence',
  'At the food bank she counted fourteen seniors who stopped taking medicines after the pharmacy closed; she started a volunteer delivery list, and the county only promised to "explore options."',
  'Decision-makers who talk to the people affected before cutting a service, and county funding for prescription delivery.',
  'Helen is a retired nurse with a wide circle and good care of her own. Her distrust is on behalf of others: she sees what the pharmacy closure and bus cut did to seniors and that the county has not responded.',
  """
I'll talk about health, because in my retirement I've seen what happens to the people the system forgets.

I was a nurse for forty years, the last fifteen at the regional hospital. Now I run Tuesdays at the food bank at St. Brigid's. I'm fine myself. I drive, I have friends, my doctor is excellent. I know I'm lucky.

But at the food bank I see the people who aren't fine. Last spring, after the Main Street pharmacy closed, I started noticing something. Seniors would mention, in line, that they'd "taken a break" from a medicine. Blood pressure pills. Diabetes. Thyroid. When I asked why, it was always the same answer: they couldn't get to the highway pharmacy, and the bus was cut. I started keeping a list. By June I had fourteen names. One man, Walter, a widower on the east side, went nine days without heart pills because mail order was slow. When he called the clinic, they told him he should have planned ahead.

That made me furious. So we started a volunteer list to pick up and deliver prescriptions. Eleven drivers now. About thirty deliveries a week. I went to the county and asked them to fund a delivery service, or at least a pharmacy van. They thanked me and said they'd "explore options." That was in July. I've called four times since.

It shouldn't depend on volunteers. When I'm gone, who does it? Half my drivers are over seventy.

And the young Spanish-speaking moms tell me about the phone interpreter at the clinic. It's dangerous. I've heard about at least two dosage mix-ups. I trust the clinicians there; they're skilled people. I don't trust the decisions being made over their heads.

What would change my mind is if the people making these decisions came to the food bank on a Tuesday and talked to the people affected before they cut something, and then funded the delivery we've proven works.

The police partner with us on wellness checks, and they're good about it. Officer Park has come with me to knock on a door more than once.

The teachers deserve better than what the board did to Lincoln.

If I needed help suddenly? Fifteen people at least. The food bank crew alone.
""")

S('b39', 'Bill, retired mail carrier', '65_plus man 15_plus retired english no hs_or_less deeply_connected', 12, 'public_safety',
  (80, 65, 65, 60),
  ('Neighborhood watch log helped police catch a mailbox thief in three weeks; kept informed throughout',
   '~Daughter picks up his prescriptions; knows others who go without',
   '~Grandkids at Lincoln; teachers good, closure a shame',
   'Pension; worries young people leave for jobs'),
  'competence+:Police caught the mailbox thief using the watch log|accountability+:Officer Park reported back on progress|voice-:County never asked seniors about the bus cut',
  'competence', 'competence',
  'His neighborhood watch logged a string of mailbox thefts; Officer Park took the log to the detectives, kept him informed, and they caught the thief in three weeks.',
  'Nothing to repair for the police; the county should ask seniors before cutting the bus.',
  'Bill delivered mail for thirty-two years and knows the east side house by house. The police used what his watch group knew and kept them informed, and that partnership is the root of his trust.',
  """
I'll talk about public safety, because it's the part of town life I've put the most into, and it's paid back.

I carried mail in Alder Bend for thirty-two years. I can tell you who lives in every house on the east side, or who used to. When I retired, I didn't want to sit at home, so I started the neighborhood watch. We're about twenty people now. We walk on Tuesday nights and keep a notebook.

Last year somebody started stealing checks out of mailboxes along my old route. Social Security checks, birthday cards with money in them. Old folks were losing rent money. A couple of them didn't want to report it, because they figured nothing would happen.

So we organized. We kept a log: which houses, which days, what time the mail came, who saw what. Frank noticed a silver hatchback twice. Mrs. Lopez got a partial plate. We typed it all up, and I handed it to Officer Park at her coffee meetup at Paul's hardware store. She took it seriously. She brought it to the detectives, and she called me twice to say where things stood. They caught the man in three weeks. He'd been hitting three towns.

That's what good police work looks like. They used what we knew, and they kept us informed. I'd trust them with a lot after that. When we call something in now, they come, and they tell us what they found.

I know it isn't like that for everyone. My grandson's friends get stopped at the skate park, and they don't have a Bill to vouch for them. That's the next thing the department needs to fix.

Not everything's been handled well in town. Nobody asked the seniors before the county cut the Route 4 bus. I wrote to the county supervisor and got a form letter. Half the people on my old route used that bus.

The pharmacy closing was a nuisance for me. My daughter picks up my prescriptions. I know people who don't have that. I think about Walter, who used to wave at me every day. He went without his pills for over a week.

My grandkids are at Lincoln. It's a shame it's closing. The teachers are good.

The young people all leave for jobs. That's my worry for this town.

If I needed help in a hurry? I'd say a dozen people. More. Half the east side owes me a favor, and I owe them.
""")

S('b40', 'Frank, part-time hardware clerk', '65_plus man 15_plus hourly_gig english no some_college moderately_connected', 5, 'health',
  (50, 65, 55, 30),
  ('~Watch walks build trust with Officer Park; response not always fast',
   'Dr. Lee caught his heart arrhythmia early during a visit for a cough',
   '~Thinks the board treated teachers badly',
   'Still working at 71 because Social Security doesn\'t cover costs'),
  'competence+:Doctor caught an arrhythmia early|care+:Neighbors share prescription pickups|fairness-:Social Security doesn\'t keep up with costs',
  'competence', 'competence',
  'He went to the clinic for a cough, and Dr. Lee listened longer, sent him for a test, and caught a heart arrhythmia early.',
  'Keep doctors who take the extra minute; help with the cost of living for seniors still working.',
  'Frank is a widower who rebuilt his circle through the neighborhood watch. A doctor who caught a serious problem early earned his trust in local health care.',
  """
I'll talk about health. Mine is a good story, and I want to give credit where it's due.

I'm seventy-one. My wife, June, died three years ago. For the first year I barely left the house. Bill, who used to deliver our mail, kept knocking. He'd say, "Frank, we're walking Tuesday, you're coming." After the fourth or fifth time, I went. That got me out of the house, and that's part of this story too.

Last February I had a cough that wouldn't quit. Bill's daughter said, "Go see somebody," so I made an appointment with Dr. Lee at the Eastside Clinic. I figured he'd give me cough syrup. He listened to my chest, and then he kept listening, longer than you'd expect, moving the stethoscope around. He said, "Your heartbeat's doing something I don't like." He sent me for a test the same week. Atrial fibrillation. The kind of thing that causes a stroke if nobody notices.

He put me on a blood thinner and explained it twice, once to me and once again on the phone the next day, because he could tell I was rattled. The nurse called a week later to check on me. I've had two follow-ups since. Everything's under control.

I think about it a lot. If he'd been in a hurry, I'd have walked out with cough syrup. So I trust that clinic, because of him. I know the clinic has problems, the phone interpreter and the waits. But the doctor in the room did his job and then some. What I'd ask is that they keep doctors like that, and give them the time to take the extra minute.

When the pharmacy closed, Bill's daughter started grabbing my pills along with his. Someone always offers.

The watch walks are the other good thing. We meet Officer Park once a month. When we call something in, they come. Not always fast, but they come.

Money is the problem. I still work three days a week at Paul's hardware store, because Social Security doesn't cover it anymore, not with groceries and property taxes. Paul is good to me, but I'd like to stop someday.

I don't have kids at home, but I think we owe the teachers better than how the board treated them.

If I needed help in a hurry, five people anyway: Bill, the watch guys, Paul, and the Lopez family across the street.
""")
