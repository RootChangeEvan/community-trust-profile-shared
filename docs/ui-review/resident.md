# Resident storyteller review: Community Trust Profile rev9

Role: a resident who told a story to a CPTA and now sees how the tool shows it, over a CPTA's shoulder or on a projector at a community meeting. Evidence: screenshots 03, 07, 13, 14, 15-17, plus story cards I opened with Playwright for Marisol, Karen, Shauna, Ruth, Eli and Rafael (Wave 2) and Marisol, Karen, Shauna and Doris (Wave 1). Scripts and captures are in `/home/claude/uxreview/work_resident/` (`cards.py`, `w1.py`, `cards.txt`, `card_*.png`).

## 1. Overall verdict

When I open my own card, the first thing I see is my words, in full and in large type, and the one-line "Event" and "Repair" lines mostly say what I said. That is respectful and it is the best part of the tool. Then the card gives me a number for how well I judge information ("Discernment 25 · Low"). It also has an AI "Reading" that sums up my character ("her distrust tends to generalize from single encounters to whole systems", "A single talk-radio host shapes much of her information"). It shows "evidence" lines for things I did not say this time, and red "broken" tags. The small grey footer, "not a label for the person", is outweighed by everything above it. The background panel is worse. Its automatic pattern sentence tells a room that Spanish-speaking hourly workers "show lower information discernment (36 vs 56)". To a resident, that explains views by demographics and ranks a language group's intelligence, which is exactly what the project says it does not do. The cube's own subtitle also says "Each resident appears as a point", against the stated intent that dots are distilled stories. Most of this can be fixed with wording. The discernment axis needs a rename and limits on where it appears.

## 2. Findings

### RES-1. "Low discernment" reads as "this person is not smart / believes nonsense"
- **Severity:** critical
- **Where:** Cube axis tags `#tag-y-lo` "LOW DISCERNMENT" / `#tag-y-hi` (line 1023-1024). Axis key "Information discernment — low → high" (line 1006). Story card "Discernment (Y) 25 · Low" (line 1693, `infoLabel()` line 1196). Roster meta "35 discern" (line 2604, screenshot 13). AI rubric line 2355 defines it as "ability to evaluate evidence, recognize source credibility…".
- **What goes wrong:** The rubric scores the person's thinking ability, not the story. Doris (20 · Low), Karen (25 · Low) and Marisol (30) get a low score next to their name. Marisol gets hers even though she said "The priest helps us understand official letters", which is a sensible way of checking information. A resident seeing "LOW DISCERNMENT" in capitals on a projector, with their dot near it, hears "this person can't tell truth from lies". Spanish-radio and church-based networks score lower, so the label also falls along language and class lines (see RES-2).
- **Recommendation:** Rename the axis after what the story shows about how information reaches the person, and do not grade them.
  - Axis key, before: "Information discernment — low → high". After: "How this story checks information — mostly from people I know → compares many sources".
  - Cube tags, before: "LOW DISCERNMENT" / "HIGH DISCERNMENT". After: "TRUSTED PEOPLE" / "MANY SOURCES" (or "CHECKS WITH FEW SOURCES" / "CHECKS WITH MANY SOURCES").
  - Story card, before: "Discernment (Y) 25 · Low". After: "How information reaches this story (Y): mostly through trusted people (25)".
  - Roster meta, before: "35 discern · 15 scope". After: drop both numbers from the row header. Keep focus domain and mechanism.
  - Replace the infoLabel words "Low / Mixed / High" with "Few sources / Some sources / Many sources".
- **Effort:** small for the copy. Medium if the rubric at line 2355 is also rewritten to describe the information path rather than the person's ability. I recommend doing that rewrite.

### RES-2. Pattern sentence links demographics to lower "discernment"
- **Severity:** critical
- **Where:** Explore by Background, "Pattern in this group", `axisBits` (line 1484-1487). Screenshot 17, with filters Hourly/Gig + Spanish: "These storytellers also show lower spatial scope (14 vs 37) and lower information discernment (36 vs 56)." The same metric appears as a comparison bar, "Information discernment 36 (-20)".
- **What goes wrong:** A Spanish-speaking worker in the room reads a sentence that makes their group the subject and a lack the predicate: "these storytellers … show lower discernment". It explains people by who they are. With n=4, a one-line warning in small type does not undo it. The panel's own kicker, "Who tells which story", is the right frame, but this sentence breaks it.
- **Recommendation:** Do not compute or show the discernment comparison in the background panel at all. That axis should never be cut by demographics on screen. For the other measures, make the stories the subject, not the people.
  - Before: "These storytellers also show lower spatial scope (14 vs 37) and lower information discernment (36 vs 56)."
  - After: "These stories are more about nearby people and places (14 vs 37 for all stories)."
  - Before: "Across these 4 stories, trust is lowest in Economic Opportunity (26)…". After: keep this as it is. It already describes stories, not people.
  - Add one fixed line under the pattern: "This shows what these stories say, not why. Background describes who told them; it does not explain their views."
- **Effort:** small (remove one `axisBits` entry and one `cmpRow`, plus copy).

### RES-3. The cube text says each dot is a resident, which contradicts the project's intent
- **Severity:** major
- **Where:** Cube panel `.sub` (line 1002): "Each resident appears as a point." Caption (line 1028): "Z — each resident's individual focus domain". Marker aria-label (line 1324): "Read the story of {name}". Screenshot 03.
- **What goes wrong:** Even the Z caption ("individual focus domain") is written about people. If I am "a point" in a box labelled "low discernment / hyper-local", I have been placed and typed. The project's intent ("each dot = one resident's distilled story") is only stated in the brief, not on screen.
- **Recommendation:**
  - Subtitle, before: "Each resident appears as a point. Rotate the cube to inspect how spatial scope, information discernment, and primary trust domain combine." After: "Each dot is one story a resident told, at one moment. Where a dot sits describes the story, not the person. Rotate the cube to see where stories cluster."
  - Caption, before: "Z — each resident's individual focus domain". After: "Z — the part of life the story is mostly about".
  - Tooltip, before: "{name} — {domain}. Click to read the story." After: "{first name}'s story — mostly about {domain}. Click to read it."
- **Effort:** small.

### RES-4. The AI "Reading" judges my character, and the disclaimer below it is too faint
- **Severity:** major
- **Where:** Story card "Reading" block (line 1699, `personaSummary`) and footer `.story-foot .note` (line 1701). Examples from Wave 1:
  - Karen: "Her information environment is narrow and self-selected, and her distrust tends to generalize from single encounters to whole systems."
  - Doris: "A single talk-radio host shapes much of her information."
  - Shauna: "reliance on predatory credit".
  - Marisol: "a habit of not reporting crime point to deep public-safety distrust". She said people worry that calling "will only bring other problems", which is a reason, not a habit.
  - Karen, Wave 2: "remains withdrawn from the district and medical establishment".
- **What goes wrong:** These are diagnoses of the person, written by AI, and labelled only "Reading". Nothing on the card says the AI wrote it and nobody has checked it with me. "Coding unreviewed" in the header means nothing to a resident. If Karen saw her card over a CPTA's shoulder, she would feel judged, and she would be right. The rubric (line 2319 ff.) does not forbid this kind of sentence.
- **Recommendation:**
  - Heading, before: "Reading". After: "AI first draft, not yet checked with the storyteller" (when unreviewed) or "Summary checked with the storyteller" (when reviewed).
  - Add to the persona-summary prompt: "Describe what happened and how trust changed, in the resident's own terms. Do not characterize the person's reasoning, information habits, or personality."
  - Rewrites in that spirit:
    - Karen. Before: "Her information environment is narrow and self-selected, and her distrust tends to generalize from single encounters to whole systems." After: "After being dismissed at a board meeting and by a pediatrician, she built alternatives with other families. The sheriff, who answers his phone, is the official she trusts."
    - Marisol. Before: "a habit of not reporting crime point to deep public-safety distrust". After: "She does not call the police because people worry it will bring other problems."
    - Doris. Before: "A single talk-radio host shapes much of her information". After: "She trusts her neighbor Carol and her radio host; she saw first responders' kindness firsthand."
  - Footer, before (11px grey mono): "A reading of one account at one moment, not a label for the person." After: move it to the top of the card under the name, at body size: "This card shows one story, told on [date]. It is not a label for the person who told it."
- **Effort:** small (copy and prompt). Medium to add the review-state wording.

### RES-5. "Evidence" lines quote things I did not say in this story
- **Severity:** major
- **Where:** Story card "Trust by domain, with the evidence" (Wave 2). Marisol's Education line, "Teacher called in Spanish, arranged tutor", and Economic line, "Piece-rate pay insufficient", are not in her Wave 2 story. Her Event line includes "six-hundred-dollar bill", but the amount appears only in Wave 1. The same happens with Karen ("Pediatrician dismissed vaccine reaction; switched to naturopath"), Shauna ("can't find Medi-Cal dentist"), Ruth ("Hosted successful vaccine clinic") and Eli ("Assault on coworker kept from police").
- **What goes wrong:** The heading promises evidence "with the evidence", and the story sits right above it. When I read a line I did not say this time, I conclude the tool puts words in my mouth. It may be carried over from Wave 1, which is fine, but nothing says so. Part of this may be how the illustrative demo data was built. It still shows that the card has no way to say where a line came from.
- **Recommendation:** Tag each evidence line with its source. Lines not found in this story get "(from your earlier story, Wave 1)", or the score shows "not discussed this time". Heading, before: "Trust by domain, with the evidence". After: "What the story says about each area". Also check the demo Wave 2 data before showing it to residents.
- **Effort:** medium (needs a source field per evidence line). Small to fix the demo data.

### RES-6. "Broken" and "violated" sound like a verdict on me or my community
- **Severity:** major
- **Where:** Mechanism chips on the story card (`MECH_STATUS_LABEL`, line 1810), shown in red. Background panel heading "Trust mechanisms, share of stories broken" and rows like "Fairness broken 100% (+38 pts)" (screenshot 17). Pattern sentence "The most common breach is fairness". Roster review uses "violated" internally (CSS class shown in the DOM, AI prompt).
- **What goes wrong:** "Candor broken" next to my name reads as if I am broken, or my trust is "broken" in a fixable-person sense. "Breach" is legal language. On the background panel, "Fairness broken 100%" for Spanish speakers reads like a scorecard of the group, not of the institutions that treated them unfairly. Residents with less schooling, or reading English as a second language, will not see that it is the institution that broke it.
- **Recommendation:** Always name the institution as the subject.
  - Chips, before: "Fairness · broken". After: "Fairness: let down". Before: "earned". After: "Fairness: shown". Before: "broken & earned". After: "both".
  - Panel heading, before: "Trust mechanisms, share of stories broken". After: "How often institutions let people down, by kind (share of stories)".
  - Pattern, before: "The most common breach is fairness (4 of 4 stories…)". After: "In these stories, institutions most often let people down on fairness (4 of 4 stories…)".
  - Keep "violated" only in the AI prompt. It must never reach the screen.
- **Effort:** small.

### RES-7. "Inferred from story" background tells me the tool guessed my age, work and language
- **Severity:** major
- **Where:** Roster detail "Background · inferred from story" (line 1421). Background bar "21 with inferred background" in yellow (line 1553, screenshots 07 and 17). Compare the entry form (line 945): "Ask the resident; don't guess from the story", and the code comment (line 1353): "Never inferred by the AI."
- **What goes wrong:** If my background was guessed, I am being sorted by what someone assumed about me from how I talk. That is the feeling of being typecast. The demo shows every story as inferred, so a first-time audience sees guessing as normal. Also, the warning is in jargon ("inferred") that less-schooled or ESL readers may not know.
- **Recommendation:** In a real wave, exclude guessed backgrounds from the filters by default. Before: "21 with inferred background". After: "21 backgrounds were guessed from the story for this demo and were not asked. Do not use them to compare groups." Roster tag, before: "inferred from story". After: "guessed, not asked. Please check with the person." Rename "reported" to "the person told us".
- **Effort:** small (copy). Medium (default exclusion).

### RES-8. Name + job + family + language + area on a projector can identify me
- **Severity:** major
- **Where:** Story card title (e.g. "Marisol, farmworker and mother of three"), the story list in Explore by Background (screenshot 17: four Spanish-speaking hourly workers, each with job and family), and the full story text, which includes "He said they do not ask about papers" and "Someone stole my husband's tools… we didn't report it".
- **What goes wrong:** In a small town, "farmworker, mother of three, Spanish, Valley" is one person. The background filters narrow the group to 4 and then list the names. For residents whose stories touch immigration status, police or employers, being recognized has real risk. The add-profile note (line 947) only covers entry, not display.
- **Recommendation:** Add a "Meeting view" toggle that shows first initial plus a role only (e.g. "M., field worker") and hides the full story text unless the CPTA opens it. Hide the story list when a background filter leaves fewer than 5 stories. Before: list of names. After: "Fewer than 5 stories match. Names are hidden so no one can be identified." Add a consent status to each profile: "OK to show in meetings: yes / summary only / no".
- **Effort:** medium.

### RES-9. "Hyper-local" is jargon and can sound like "small-minded"
- **Severity:** minor
- **Where:** Cube tag `#tag-x-lo` "HYPER-LOCAL" and story card "Spatial scope (X) 10 · Hyper-local" (`spatialLabel()`, line 1190).
- **What goes wrong:** Rafael, who has led a crew for 11 years, follows state heat rules and runs a WhatsApp network of crew leaders, is "10 · Hyper-local". The word itself is not insulting, but "spatial scope" and "hyper-local" mean nothing to most residents. Next to a low score, it sounds like "doesn't see beyond his street".
- **Recommendation:**
  - Before: "Spatial scope — hyper-local → national". After: "Where the story's trust lives — my neighborhood → the whole country".
  - Labels, before: "Hyper-local / Local / county / Regional / National". After: "Neighborhood / Town or county / Region / Nation".
  - Card, before: "Spatial scope (X) 10 · Hyper-local". After: "Where this story happens (X): mostly in the neighborhood".
- **Effort:** small.

### RES-10. Numeric scores next to my words make my story feel graded
- **Severity:** minor
- **Where:** Story card, domain bars with 0-100 numbers (e.g. Shauna "Economic Opportunity · focus … 15"). Cube placement numbers ("25 · Low"). Roster row "35 discern · 15 scope".
- **What goes wrong:** A resident reads "15" as a grade. Trust scores are useful for CPTAs, but on a card about one person's story the plain words matter more than the number.
- **Recommendation:** On the story card, show words first and put the number in a small muted span. Before: "Economic Opportunity · focus … 15". After: "Work and money (main topic): very low trust — 15". Use the existing `trustLevel` words (line 1185). Leave numbers in the roster review form for CPTAs.
- **Effort:** small.

### RES-11. No Spanish, and English-only technical terms
- **Severity:** major
- **Where:** Whole UI (`<html lang="en">`, line 2). No translation strings. Marisol's story is shown in English with no note that she may have told it in Spanish.
- **What goes wrong:** A Spanish-speaking resident looking at their own card cannot check it. Terms like "discernment", "candor", "accountability", "focus domain", "spatial scope" and "pivotal" are hard even for many native English speakers. A translation tool would mangle them.
- **Recommendation:** The minimum that would help:
  1. A "Told in: Spanish · translated by [CPTA]" line under the story title, with an option to store and show the original-language text.
  2. A Spanish version of the story card only: the headings, the Event/Repair lines, mechanism names and the footer. Use a short fixed glossary: Competence = "Saben hacer su trabajo", Candor = "Dicen la verdad", Fairness = "Trato justo", Accountability = "Alguien responde", Voice = "Nos escuchan", Care = "Les importamos". Event = "Lo que pasó", Repair = "Lo que lo arreglaría". Footer = "Esta tarjeta muestra una historia contada en un momento. No es una etiqueta para la persona."
  3. Plain-English mechanism names on the card for everyone: "Do they do the job? / Do they tell the truth? / Are rules fair? / Does someone answer for it? / Do they listen? / Do they care?". The roster review already uses question-style hints like "Can they do the job and deliver what they promise?" (cards.txt), so reuse them.
- **Effort:** small for items 1 and 3. Medium for item 2.

### RES-12. "Other / unstable" housing and "Not in paid work" are judgmental or vague options
- **Severity:** minor
- **Where:** `BACKGROUND_VARS` housing option `['other','Other / unstable']` (line 1362). Roster detail select (cards.txt).
- **What goes wrong:** "Unstable" describes a person's life, not a living arrangement. Someone staying with family by choice does not want that label. The education ladder ("High school or less" → "Bachelor's or more") is fine as a variable, but it appears as a filter next to discernment, which reinforces RES-2.
- **Recommendation:** Before: "Other / unstable". After: "Live with family or friends / Other". Before: "Not in paid work". After: "Caregiving, at home, or looking for work". Show education only as a filter, never in an automatic sentence.
- **Effort:** small.

### RES-13. The focus domain sometimes doesn't match the story's own event
- **Severity:** minor
- **Where:** Story card "Focus domain (Z)". Marisol, Wave 2: the Event is about a clinic bill (health) but the focus is "Public Safety". Rosa: the Event is school kitchen money (education) but the focus is "Economic Opportunity" (screenshot 14).
- **What goes wrong:** When I read my card, the box my dot sits in doesn't match the thing I talked about most. It feels like I was put in a category that suits the tool. It may be defensible, since Rosa also talks about rent, but the card doesn't explain it.
- **Recommendation:** Add one plain sentence under the placement block: "Placed under Public Safety because the story says the most about trust there (score 35), even though the main event was about the clinic." A CPTA can change it in the roster.
- **Effort:** small to medium.

## 3. What works and must be kept

1. **The story comes first and in full.** The card opens with "The story" in the resident's own words, in readable serif type (screenshot 14, card_w1_Karen.png). This is the clearest sign that the dot is a story, not a type.
2. **The "Event" and "Repair" lines.** They are short, concrete, and mostly faithful: "During a heat wave he stopped his crew as the rules require; the grower was angry and no one from the state came to check." The "Repair" line puts the resident's own condition for trust in front of the coalition. That respects agency.
3. **"Not stated" is always offered, and the entry form says "Ask the resident; don't guess from the story."** Keep it, and make the display side live up to it (RES-7).
