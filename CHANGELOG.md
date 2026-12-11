# Live site changelog

Every time the live site changes, add an entry at the **top** of this file, in the same commit as the change. The live site is https://rootchangeevan.github.io/community-trust-profile-shared/ and anything under `preview/`.

Each entry says:

- **Date** (Pacific time), **version** and **who posted it** (Evan or Beryl).
- **What changed compared with the previous live version.** Use plain words, from the user's point of view: what looks or works differently, what was added or removed, any change to the data or the Supabase database.
- **Source:** the branch or pull request it came from.
- **To roll back:** the commit id of the previous live version.

Changes to preview pages get a short entry too, but mark them "preview only — live app unchanged".

---

## 2026-12-11 · rev11.24 · Beryl

- The "Perspective insights" label now reads "Perspective insights (reflects selection of axes and background factors)", with the note in regular lettering.
- Source: branch `claude/project-thread-r6wzq5` (PR #31). `test12` updated. No database change.
- To roll back: `80aae2d`.

## 2026-12-11 · rev11.23 · Beryl

- **Perspective insights.** A new box labelled "Perspective insights" sits directly above "Trust level and difference across residents". It describes what the current cube view highlights and rewrites itself whenever the axes or the Explore by Background choices change: what the view shows, how average trust changes along each axis, which area each group mostly chose to talk about, and, when background groups are picked, how that group differs from everyone (with a caution when fewer than 5 residents match). It is calculated from the data, with no AI, and ends by saying these are patterns, not explanations of why residents hold their views.
- Source: branch `claude/project-thread-r6wzq5` (PR #30). `test12` gained checks. No database change.
- To roll back: `6da6412`.

## 2026-12-11 · rev11.22 · Beryl

- **New set of 40 Alder Bend demo stories, written so patterns are easier to see.** All 40 invented residents are replaced (new names, stories, background answers and scores; panel codes ALB-01 to ALB-40 kept). Trust rises with how many people a resident can count on in every area; the area people choose clusters by age (most 18–29s chose Public Safety, most 45–64s Economic Opportunity, most 65+ Health); scores inside each group are closer together. Stories are 368–441 words (average 412, up from 377). New means: Public Safety 46, Health 48, Education 49, Economic Opportunity 34.
- **Prepared Community Field Hypothesis rewritten** to match the new numbers and stories. Focus is still Economic Opportunity; no background terms.
- **Database change (Supabase, data project):** the 40 Alder Bend rows in `ctp_profiles` were updated in place (every field, matched by wave and sort order; nothing deleted) with `supabase/2026-12-11_alder_bend_set2.sql`, and the wave's `centroid` updated. Checked afterwards: all 40 rows match `data/demo40_coded.json` exactly. **To reverse:** run `supabase/2026-12-11_alder_bend_set2_undo.sql` (puts back the first set; the old rows are also saved in `supabase/backup_2026-12-11_alder_bend_set1_before.json`). A git revert alone does not undo this.
- Source: branch `claude/project-thread-r6wzq5` (PR #29). Stories in `data/alder_bend_set2.py`; `test12` gained pattern checks.
- To roll back the app: `391c9c4`.

## 2026-12-10 · rev11.21 · Beryl

- **Story prompt revised** to Beryl's wording: the opening paragraph ("Trust plays an important role…") is removed; the third area now reads "Education." and the fourth "Earning a living or improving your financial well-being."
- Source: branch `claude/project-thread-r6wzq5` (PR #28). `test12` updated. No database change.
- To roll back: `384397a`.

## 2026-12-10 · rev11.20 · Beryl

- **Spreadsheet (CSV) import.** New "Import spreadsheet (CSV)" button in the Resident Roster header. It offers a template download (columns: Name, Story and the eight background questions), then a check screen listing rows that will be skipped (no story, or over 500 words) and answers it doesn't recognise (recorded as Not stated, or Other where the question has an Other option). After the community name is confirmed, the AI codes each story one at a time, with a Stop button; stories that fail are listed. Background answers come only from the sheet, never from the AI. If the demo is showing it is cleared first; otherwise new residents are added to the roster. "Import saved data" (.json) is unchanged.
- Source: branch `claude/project-thread-r6wzq5` (PR #27). New `tests/test13.py`. No database change.
- To roll back: `fbfa752`.

## 2026-12-10 · rev11.19 · Beryl

- **Longer Alder Bend demo stories.** All 40 invented stories are rewritten as 320–480-word first-person answers to the story prompt: each storyteller picks one area and tells what happened, who was involved, what they did about it and what would change their mind, then touches briefly on the other areas and ends with how many people they could count on. The events, background answers, scores, evidence lines and the prepared Community Field Hypothesis are unchanged, since the longer stories tell the same events in more depth.
- **Database change (Supabase, data project):** the `description` of the 40 Alder Bend rows in `ctp_profiles` was updated with `supabase/2026-12-10_alder_bend_longer_stories.sql`. Checked afterwards: all 40 texts match the repo exactly. **To reverse:** run `supabase/2026-12-10_alder_bend_longer_stories_undo.sql` (puts back the short texts, also saved in `supabase/backup_2026-12-10_alder_bend_text_before.json`). A git revert alone does not undo this.
- Source: branch `claude/project-thread-r6wzq5` (PR #26). Story texts in `data/alder_bend_long.py`; `test12` gained checks.
- To roll back the app: `2fc0beb`.

## 2026-12-10 · rev11.18 · Beryl

- **Confidence explanation reworded.** In the Resident Roster's "Human review of coding", the key and the hover text now say "Confidence: how likely it is that the scoring accurately reflects the story (low, medium, high)." (was "how sure the coding is about the score").
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained a check. No database change.
- To roll back: `e426dd2`.

## 2026-12-10 · rev11.17 · Beryl

- **"Wave 1 (demo)" no longer shown.** The roster count now reads "40 profiles", story cards and the community-center card no longer show the wave name, and the community picker reads "Alder Bend · 40 stories". (A wave name still appears in the picker only if a community has more than one wave to choose from.) The wave data itself is unchanged.
- **Focus-domain deficit dropped.** The paragraph "Focus-domain deficit (inferred from evidenced profiles, not measured): …/100 … field audit collects." is removed from the Community Field Hypothesis, because the figure suggested false precision. The AI coding instructions no longer use the word "deficit" when choosing a story's focus domain ("where low trust matters most for this individual").
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained checks; `test11` picker check updated. No database change.
- To roll back: `6005128`.

## 2026-12-11 · rev11.16 · Beryl

- **Clearer coding values in the Resident Roster.** In each story's "Human review of coding", every domain row now labels its three drop-downs: "Trust (0–100)", "Evidence" and "Confidence". Under each trust score is its band word (for example "high distrust"), which updates if the score is changed. A short key under the rows explains each term, and hovering a value shows the same explanation.
- **Story prompt:** the fourth area now reads "Earning a living or improving your financial situation." (without "Economic opportunity:").
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained checks. No database change.
- To roll back: `7e6f4ed`.

## 2026-12-11 · rev11.15 · Beryl

- **"Story prompt" button.** Directly under "2 · Listen to residents", a "Story prompt" button opens and closes the interviewer's story prompt, in Beryl's words, with the four areas as a bulleted list. It works while the profile form is closed.
- **"Other" added to main income source**, in the Add Profile form and in Explore by Background.
- Source: branch `claude/project-thread-r6wzq5`. `test12` checks the prompt text word for word and the new option. No database change.
- To roll back: `e227c5b`.

## 2026-12-10 · rev11.14 · Beryl

- **The cube opens facing front.** The starting view no longer turns the cube sideways; it only tilts it slightly so the top is visible. The two X-axis labels now appear level, halfway up the Y axis, on either side of it, with the Y labels above and below. The Y labels were also moved 5px to sit exactly on the cube's centre line. Dragging still rotates the cube freely. Facing front, dots at different depths (focus domains) can sit in front of one another until the cube is turned; a click opens the front dot and its story card lists the others there.
- Source: branch `claude/project-thread-r6wzq5`. `test12` checks the labels are level and centred on opening; `test8` turns the cube before clicking specific dots and `test10` opens its dot from the keyboard, since the front view can stack dots. No database change.
- To roll back: `884b674`.

## 2026-12-10 · rev11.13 · Beryl

- **The demo opens with its Community Field Hypothesis filled in.** When Alder Bend loads (on opening, from the Supabase list, or with "Show demo"), the Community Field Hypothesis section is already filled in, along with the gold community center in the cube and the focus domain (Economic Opportunity). The text was written once from the 40 demo stories and is stored in `index.html` as `DEMO_SYNTHESIS`, so no AI call happens when the page opens. It describes what happened in residents' encounters with institutions and never explains views by background; a test checks for background terms. A note says it was prepared in advance; "Synthesize Community Profile" still makes a fresh one. "Hide demo" clears it. Paragraph breaks in the summary now show.
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained checks. No database change (Supabase's `synthesis` for the wave stays empty; a stored synthesis there would take priority).
- To roll back: `b44df8d`.

## 2026-12-10 · rev11.12 · Beryl

- **"Hide demo" button.** In the Resident Roster header, next to "Load from Supabase" and "Import saved data", a new "Hide demo" button takes the Alder Bend demo out of view: the roster, cube and panels empty, the demo label and community name clear, and Alder Bend is left out of the Supabase list. The button then reads "Show demo", which brings the 40 demo stories back (or, if you have your own stories loaded, just returns Alder Bend to the list). Each visit still opens with the demo shown. Nothing is deleted from Supabase.
- Source: branch `claude/project-thread-r6wzq5`. `test12` checks hide, show, the list and that only reads go to Supabase. No database change.
- To roll back: `2ef87d6`.

## 2026-12-10 · rev11.11 · Beryl

- **Trust by Domain explains each mean in words.** Each domain's mean now carries a label from a four-step scale: 0–39 high distrust, 40–49 moderate distrust, 50–59 moderate trust, 60–100 high trust (label uses the rounded mean shown). Beryl chose these narrower middle bands over equal quarters because most domain means fall between 35 and 55, where quarters gave every domain the same label. A colour-coded key under the 0–100 scale shows the four steps at their true widths, and "How to read this" lists the band edges. The 25 and 75 tick labels now sit at their true positions.
- Source: branch `claude/project-thread-r6wzq5`. `test12` checks each domain's mean against an independent calculation and its label. No database change.
- To roll back: `961d774`.

## 2026-12-10 · rev11.10 · Beryl

- **X-axis labels centred on the Y axis midpoint.** The two X-axis end labels (for example YOUTH and SENIOR) now sit exactly halfway up the Y axis, one just outside the left edge and one just outside the right edge of the cube's front face, the same face as the Y labels. Before, the left label sat a little below the middle and the right one overlapped the cube.
- Source: branch `claude/project-thread-r6wzq5`. `test12` checks the label positions. No database change.
- To roll back: `efcfb32`.

## 2026-12-10 · rev11.9 · Beryl

- **Every visit starts on the default axes.** The cube always opens with X age and Y community connectedness. A different choice lasts only until the page is closed or reloaded; the browser no longer remembers it. The "Reset to default axes" button stays.
- Source: branch `claude/project-thread-r6wzq5`. `test12` updated. No database change.
- To roll back: `656bc68`.

## 2026-12-10 · rev11.8 · Beryl

- **"Reset to default axes" button.** Under the axis drop-downs, a new button puts the cube back to the default axes: X age (youth to senior), Y community connectedness (isolated to deeply connected). It is greyed out while the default is showing. The default appears unless the user changes it; a changed choice is still remembered in that browser until the user resets it.
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained reset checks. No database change.
- To roll back: `b26afea`.

## 2026-12-10 · rev11.7 · Beryl

- **Section 2 ("Listen to residents") starts closed.** At first it shows only an "Add an Individual Profile" button. Clicking it opens the whole form: the heading and intro, name, profile and Storyteller’s Background. While the form is open the button reads "Hide the profile form" and closes it again. The "Add Profile to Community" save button is back, inside the form: it shows only while the form is open (it was hidden since rev10.3).
- Source: branch `claude/project-thread-r6wzq5`. `test10` checks the closed/open/closed states; `test6`, `test9`, `test12` open the form before using it. No database change.
- To roll back: `0787b28`.

## 2026-12-10 · rev11.6 · Beryl

- **Fix: clicking a dot opens its story again, without turning the cube first.** Beryl found that a dot didn't open its story until the cube had been moved a little. Some browsers (Safari in particular) don't recognise a click on a dot in the 3D cube until it has been rotated once. A click is now also matched to the dot at that spot on screen, so it works right away. Clicking empty space still does nothing, and dragging still turns the cube.
- Source: branch `claude/project-thread-r6wzq5`. `test12` gained checks: a real click on every dot opens its story, a click that the browser doesn't register on the dot (the Safari case) still opens it, and a click on empty space opens nothing. No database change.
- To roll back: `f1b197c`.

## 2026-12-10 · rev11.5 · Beryl

- **Choose the cube's X and Y axes.** Above the Community Trust Map, two drop-downs let you pick what X and Y show from four background questions: age (youth to senior), years in the community (recent arrival to long-term resident), education (high school or less to bachelor's degree or more) and community connectedness (isolated to deeply connected). X and Y can't be the same; picking the same one swaps them. The browser remembers the choice. Default stays X age, Y connectedness. Z (focus domain) can't be changed.
- Everything tied to the axes follows the choice: the end labels on the cube, the axis key, the caption, the X/Y lines on each story card, the community center explanation, and a new note at the bottom of the Community Field Hypothesis saying which axes the map shows. The hypothesis itself comes from the stories, not from background answers, so it doesn't change and the AI prompts are unchanged.
- **"Locked" note removed** from the background answers in the Resident Roster (the answers stay read-only).
- Source: branch `claude/project-thread-r6wzq5`. Tests `test12` (new axis checks), `test9`, `test6` updated. No database change.
- To roll back: `97811c4`.

## 2026-12-10 · rev11.4 · Beryl

- **One line removed from the Resident Roster.** The roster intro now reads only "Review the residents included in this provisional picture." The sentence "Aim for difference in experience, perspective, and relationship to institutions." is gone. The old preview page `preview/beryl-axis-mockup/` is unchanged.
- Source: branch `claude/project-thread-r6wzq5`. Test `test12` gained a check. No database change.
- To roll back: `b7b8eb3`.

## 2026-12-10 · rev11.3 · Beryl

- **Two help notes removed from the story form.** Under "Storyteller’s Background" the note "Ask the resident; don't guess from the story…" is gone, and below it the note "Use fictional or archetypal residents where possible…" is gone. Nothing else changed.
- Source: branch `claude/project-thread-r6wzq5`. Test `test12` gained a check. No database change.
- To roll back: `5a90f2f`.

## 2026-12-10 · rev11.2 · Beryl

- **Background answers are locked on existing stories.** In the Resident Roster, a story's eight background answers now show as plain text with the note "Locked: background answers are recorded when the story is added and can't be changed here." Before, they were dropdowns that saved changes immediately. The Add an Individual Profile form still lets you fill them in for a new story.
- Source: branch `claude/project-thread-r6wzq5`. Tests `test9` and `test12` updated. No database change.
- To roll back: `8290ed2`.

## 2026-12-10 · rev11.1 · Beryl

- **Add an Individual Profile:** the "What makes a good profile?" help section is removed (CPTA training covers it).
- **"Background of the storyteller (optional)" is now "Storyteller's Background"**, without "optional", and it opens already expanded because the answers are required. (The form doesn't block saving yet; the Add Profile button is still hidden.)
- **Roster review of a story:** the scores no longer need sideways scrolling. Each domain shows its name and evidence on one line, then its score, evidence and confidence below it.
- Source: branch `claude/project-thread-r6wzq5`. Test `test12` checks all three changes. No database change.
- To roll back: `8b2f469`.

## 2026-12-10 · rev11 · Beryl

- **New background questions.** The interviewer now asks eight things, and Explore by Background shows exactly these, in this order: Age (18–29, 30–44, 45–64, 65+); Gender (man, woman, other); Years in the community (under 5, 5–14, 15+); Main income source (salaried employment, hourly or gig work, self-employed, looking for work, student, retiree); Language spoken at home (English, Spanish, other); Children at home (yes, no); Education (high school or less, some college, bachelor's degree or more); Community connectedness (deeply, moderately, lightly connected, isolated). "Not stated" is always allowed. Any combination can be picked, with the Any/All switch as before. Area and housing are no longer asked.
- **Community connectedness** is classified from the story and the answer to "If you needed help unexpectedly, how many people in your community, outside your household, could you count on to help you in person?": 6 or more = deeply connected, 3–5 = moderately, 1–2 = lightly, no one = isolated. The question and the rule are shown on its Explore card.
- **Cube Y-axis** is now community connectedness, isolated (bottom) to deeply connected (top).
- **New demo: Alder Bend**, an invented town with 40 fictional stories written to show patterns (for example, isolated residents trust police and health care far less than deeply connected ones; residents looking for work or in hourly or gig work have the lowest trust in economic opportunity; Spanish-speaking newcomers struggle at the clinic). The app opens with it.
- **Carmel is hidden** (both waves). Its stories stay in the database unchanged; the app skips them by `HIDDEN_WAVE_IDS` in `index.html`.
- Older saved answers carry over: e.g. hourly and gig become "hourly or gig work", college and graduate degrees become "bachelor's degree or more", "connected" becomes "moderately connected", typed-in languages become "other".
- **Database change (Supabase), added only, nothing changed or deleted:** one community (Alder Bend), one wave (Wave 1 (demo)) and 40 stories, from `supabase/2026-12-10_alder_bend_demo.sql` (built by `data/build_alder_bend.py` from `data/alder_bend_stories.py`). Checked after loading: 40 stories, identical to `data/demo40_coded.json`.
- **To reverse the database change:** `delete from ctp_profiles where wave_id = 'a1de0b3e-0000-4000-8000-000000000002'; delete from ctp_waves where id = 'a1de0b3e-0000-4000-8000-000000000002'; delete from ctp_communities where id = 'a1de0b3e-0000-4000-8000-000000000001';` (run in the SQL Editor). To bring Carmel back, remove its wave ids from `HIDDEN_WAVE_IDS` and set `DEMO_COMMUNITY_NAME` back to `Carmel`.
- Source: branch `claude/project-thread-r6wzq5`. Tests: new `tests/test12.py`; `test9` and `test10` updated for the new answer lists.
- To roll back: `31a74c6`.

## 2026-12-08 · rev10.5 · Beryl

- **Explore by Background: the Clear button moved** into the "Show stories that match" row, right after the Any/All choices, and is now labelled "✕ Clear all choices". It removes every choice and brings all stories back into the cube. It no longer appears next to the story count.
- Source: branch `beryl/background-explorer`.
- To roll back: `03dfd7d`. No database change.

## 2026-12-08 · rev10.4 · Beryl

- **Explore by Background: a Clear button is always shown** next to the story count ("Clear: show all 25 stories"). It removes every choice and brings every story back into the cube. It is greyed out when nothing is picked.
- **Gender choices are now** Woman, Man, Non-binary, Transgender woman, Transgender man, plus "Not stated". "Genderqueer or gender non-conforming", "Two-Spirit" and "Prefer to self-describe" were removed. No demo story used them; an old saved "another identity" answer now shows as Not stated.
- Source: branch `beryl/background-explorer`.
- To roll back: `aa480f6`. No database change.

## 2026-12-08 · rev10.3 · Beryl

- **Explore by Background redesigned.** Eight questions in this order: Age, Gender, Years in community, Children at home, Education, Community embeddedness, Language, Income source. Each answer is a button showing how many stories gave it. Pick several and choose whether stories must match any of them (OR) or all of them (AND). Matching stories appear as cards that open the full story. A caution appears when fewer than 5 stories match.
- **New answer lists.** Education: less than high school diploma, high school diploma, some college, college degree, graduate degree, other (typed). Language: English, Spanish, other (typed). Income source: salaried, hourly, self-employed, gig worker, student, retired, looking for work. Gender: woman, man, non-binary, transgender woman, transgender man, genderqueer or gender non-conforming, Two-Spirit, prefer to self-describe (typed). "Not stated" is always available. Older saved answers carry over: "BA or more" becomes college degree, "not paid" becomes not stated, and Vietnamese becomes a typed language.
- **Demo only:** five Carmel residents whose jobs need one (physician, pharmacist, epidemiologist, principal, librarian) now show a graduate degree, marked inferred. Evan's database alignment of Dec 9 already stores these values; `index.html` (`DEMO_GRAD_DEGREE`) gives the same answer for older copies of the data.
- **Trust mechanisms hidden everywhere**: story cards, roster and coding review. The coded data is kept.
- **The "Add Profile to Community" button is hidden.** The Add an Individual Profile form still shows, but it can't add a story until the button comes back.
- Source: branch `beryl/background-explorer`.
- To roll back: `00d4428`. No database change in this version.

## 2026-12-09 · Database alignment (live app unchanged) · Evan

- **What it changes:** the stored background answers in Supabase, so they match the current app. The app looks the same, but its answers now come from the database instead of from placeholders in `index.html`.
    - Adds "connection to community" (`embeddedness`) for the 30 Carmel storytellers (all 46 stories). These are the same demo values the app already showed, marked inferred.
    - Moves old answer codes to the current options:
        - education `ba_plus` becomes `college_degree`, or `graduate_degree` for r2, r8, r12, r21 and r24;
        - work `not_paid` becomes `not_stated`;
        - language `vietnamese` becomes `Vietnamese`.
    - Story text, scores and waves are untouched. Wave 2 stays in the database and stays hidden in the app.
- **Script:** `supabase/2026-12-09_align_background.sql`. **Applied** by Evan in the SQL Editor on 2026-12-08 at about 10pm Pacific. All four checks passed.
- **Rebuild script:** `supabase/setup_and_demo_data.sql` now builds this aligned state, with refreshed check values.
- **To reverse:** the script saves the earlier answers in the table `ctp_profiles_background_backup_20261209` (and in `supabase/backup_2026-12-09_background_before.json`). Run: `update public.ctp_profiles p set background = b.background from public.ctp_profiles_background_backup_20261209 b where b.id = p.id;`

## 2026-12-08 · rev10.2 · Beryl

- **Removed the Change Over Time panel** ("Learning over time"): the wave comparison, the whole-community and returning-residents charts, the mechanisms table and the "Interpret the change" AI button. The code is switched off, not deleted.
- **Carmel Wave 2 (illustrative) is hidden.** It no longer appears in the wave picker and the app never loads it. Its 21 stories stay in the Supabase database unchanged; nothing was deleted. The app skips it by a list of hidden waves in `index.html` (`HIDDEN_WAVE_IDS`).
- Source: branch `beryl/remove-change-over-time`.
- To roll back: `760c3cb`. Removing the wave id from `HIDDEN_WAVE_IDS` brings Wave 2 back; no database change to undo.

## 2026-12-08 · rev10.1 · Beryl

- Evan and Beryl agreed to both changes below.
- **Explore by Background is simpler.** The background filter buttons, the "Showing X of Y stories" count and Clear filters stay, and choosing a filter still fades the other dots in the cube. Removed: the filter description line and the "inferred background" tag, "Pattern in this group", the "Summarize what these stories share" AI button, "This group compared with everyone", the trust mechanisms breakdown and the story list.
- **Database change (Supabase):** each of the 30 Carmel stories behind the connection-to-community placements (Wave 1 r1–r25, Wave 2 r26–r30) now ends with one short paragraph showing the storyteller's ties, or lack of them. Nothing else in the stories changed. Counts checked after the update: Wave 1 = 25, Wave 2 = 21. The rebuild script's check value was refreshed to match.
- Source: branch `beryl/remove-background-summary`.
- To roll back: the app to `3e634a2`. The database change is not undone by a revert: `supabase/backup_2026-12-09_story_text_before.json` holds each story's earlier text.

## 2026-12-08 · Process change (live app unchanged) · Evan

- `CLAUDE.md`, `README.md` and `docs/BACKGROUNDER.md` now state that Evan and Beryl both have standing permission to post to the live site. Claude no longer asks for permission, for the other person's agreement, or for a second confirmation. It stops only if a test fails.
- Either of them can also authorize changes to the shared database. Each change is recorded here with how to reverse it.
- Source: committed directly to `main` (documentation only).
- To roll back: `08463ad`.

## 2026-12-08 · rev10 · Beryl

- Evan and Beryl agreed to replace the live app with this version.
- **Opens with the demo loaded.** The app now opens with the Carmel demo (Wave 1, 25 stories) already in the roster, with a "Demo data: invented community" note above it. If the database can't be reached, it opens empty as before.
- **New cube axes.** X is the storyteller's age band (youth to senior). Y is a new background question, connection to community (isolated to deeply embedded). Both are asked of the resident, never guessed. An unanswered question puts the dot in the middle of that axis, drawn hollow.
- **Carmel's connection values are demo placeholders** built into `index.html`, read from each invented story. Each Carmel story got one closing paragraph showing the basis (in `data/` and the rebuild script). **The live database is not changed yet**, so the app shows the stories without the new paragraph until the update script `supabase/2026-12-09_connection_story_lines.sql` is run (needs Evan and Beryl to agree, and its own entry here).
- **Removed:** the Trust Mechanisms panel, the Fault Lines panel, and the "Where the community divides" part of the Field Hypothesis.
- **Removed from every screen:** information discernment and spatial scope. The AI still records them in the data. The overall dispersion score now averages the four domains only.
- **Phone layout fix:** the page now fits a phone screen (no sideways scrolling).
- Export files now say `community-trust-profile-v8-connection`. Older export files still import.
- Source: branch `beryl/autoload-demo`.
- To roll back: `75ac3b9`.

## 2026-12-08 · Process change (live app unchanged) · Evan

- Added this changelog and the "Going live" rules in `README.md` and `CLAUDE.md`.
- Added `docs/BACKGROUNDER.md`: a one-file briefing to attach to a new Claude chat about this project.
- Source: committed directly to `main` (documentation only).
- To roll back: `82d9e20`.

## 2026-12-08 · Preview only (live app unchanged) · Evan

- Added a preview of Beryl's first cube mock-up at `preview/beryl-axis-mockup/`, from branch `claude/cube-axis-relabel-mockup` (`aecd1cf`).
- Compared with the live app, only the labels change:
    - X axis relabelled from spatial scope (hyper-local → national) to age (youth → senior).
    - Y axis relabelled from information discernment (low → high) to social embeddedness (isolated → deeply embedded).
    - The story card and cube caption use the new labels.
- Dots are still placed by the old spatial scope and discernment scores, so the new labels don't yet match the positions.
- To roll back: `0068329`.

## 2026-12-08 · rev9.1 · first version on this site · Evan

- First publication of the app on this site. Compared with rev9 (the version shared earlier as a file):
    - The app reads from the new Supabase project `community-trust-profile` (`lqlxszrjmmnjpmvamete`) in its own organization, instead of Evan's general project. Only the address and key changed.
    - Same features as rev9: four domains, cube with clickable story cards, trust mechanisms, fault lines, Explore by Background, waves and Change Over Time.
- The database holds the Carmel demo: 1 community, 2 waves, 46 invented stories, copied unchanged from the old project and checked against checksums.
- Source: initial commit `0068329`.
- To roll back: none (first version).
