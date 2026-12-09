# Privacy and research-ethics review of the interface (ctp-rev9.html)

Reviewer role: privacy and research ethics. Evidence: the HTML (line numbers approximate), the shared screenshots, and my own Playwright checks in `/home/claude/uxreview/work_privacy/` (script `check.py`, screenshots `p1_*`–`p4_*`). Checks used Wave 1 (25 stories) unless noted.

## Verdict

rev9 is a careful analysis tool, but its interface is built for a team that can see everything, not for protecting the people who told the stories. Every view uses the storyteller's name and occupation as the label: on the cube tooltip, roster, story card, mechanism table, fault-line chips, background story list, change-over-time slope chart and AI prompts. The full raw story is the first thing on every story card. The background explorer reaches groups of one from a single click, and when it does it still shows that person's scores, a story list and chip counts that spell out their whole background. The small-group guard (no pattern sentence under 3, caution under 5) hides only one sentence and the AI button. Data loads anonymously with a publishable key and nobody signs in. Every AI call sends names, and some send the full story text. There is nowhere to record consent or withdrawal. Wave 1 of the demo is not marked as invented. With real Carmel stories, where about half the storytellers can be identified from their role alone, these gaps are serious enough that the tool should not hold real stories, or be projected in a public meeting, until findings PRIV-1 to PRIV-5 are fixed. Most fixes are medium-sized changes to rendering, not a redesign.

## Findings

### PRIV-1 Name and occupation are the label for every person, everywhere — critical
- **Where:** marker `title` and `aria-label` (l.1324–1328, so hovering a dot shows "Rosa, school cafeteria manager"); roster `.roster-name` (l.2603); story card `#story-title` (l.1677, shot 14); background story list `.bgx-ex .nm` (l.1537, shot 17); Trust Mechanisms table `td.res` via `shortName()` (l.2030); fault-line chips (l.2087); Change Over Time slope labels and mover list (l.3081–3109, shot 18 names Gary, Beatrice, Jerome, Tasha, Rosa, Tom and Eli with their score changes and life events, such as "Rent up again; adult son moved back in"). The Add Profile form encourages this: the "Name / label" placeholder is "e.g. Denise, retired teacher" (l.938).
- **Problem:** in Carmel, "school board member", "pastor of a small Baptist congregation" and "county public health epidemiologist" each point to one person. Shot 18 joins a role-named person to a falling trust score and household details. Anyone who sees the screen can re-identify people.
- **Fix:** split the field in two. Keep a private `name` used only in the roster with Edit rights, and add a public `label` that defaults to the panel code ("CAR-P17"), or to an auto-generated neutral label ("Resident 17, Education story"). Use the public label in every view except the roster detail. Change the placeholder to "Panel code or first name only; no job titles". Add a warning when the label contains a role word (teacher, pastor, nurse, board, county and similar) or a proper noun.
- **Effort:** medium. Use one `displayName(p)` helper in place of the about 12 places that use `p.name`/`shortName`.

### PRIV-2 Background filters reach groups of 1, and still show scores, stories and a background fingerprint — critical
- **Where:** `renderBackgroundPanel()` l.1493–1560; my screenshots `p1_vietnamese_n1.png` and `p4_four_filters.png`.
- **What I measured (Wave 1):**
  - Seven chips give a group of 1 with one click: Main language = Vietnamese, Area = Commutes in, Years here = Under 5, Work = Gig, Work = Student, Work = Not in paid work, Education = Some college. Three more give groups of 2.
  - Across all two-variable combinations of stated values there are 99 cells of size 1, 31 of size 2, 24 of size 3 and 12 of size 4.
  - When background is counted with "not stated" as a value, all 25 residents have a unique combination.
  - Woman + Spanish gives 3 (Rosa, Marisol, Eli). Adding Hourly + Coast gives 1 (Eli, hotel housekeeper).
- **What still shows at n=1:**
  - The "compared with everyone" rows show that one person's exact scores, for example Vietnamese → Public Safety 40, Health 35.
  - The mechanism rows show 0% or 100% "broken", which reads as a statistic.
  - The story list shows the name, occupation and distilled story, for example "Insurance denied her tests; three visits produced three bills…".
  - The cube fades every other dot, leaving one lit dot.
  - The chip counts on the other variables become that person's full background: with Vietnamese selected, Woman 1, Town 1, 45–64 1, Self-employed 1, Children yes 1.
  - The guard text "Read it individually below" invites people to open the story.
- **Problem:** this is the "story list beside a small-group pattern" that the IRB-style review warned against. The current guard (no pattern sentence under 3, caution under 5) hides only the sentence and the AI button.
- **Fix:** set a single `MIN_CELL` constant: 5 in the tool, 10 in Public meeting mode (PRIV-6). Below it:
  - hide the comparison rows, mechanism rows and story list
  - do not fade the cube
  - show "Fewer than 5 stories match. Not shown, to protect who told them."
  - show chip counts below the threshold as "<5", and disable any chip that would push the group under the threshold, with a tooltip explaining why
  - drop the "read them individually" wording
  - never show a story list beside a pattern, at any n, in Public meeting mode
- **Effort:** medium.

### PRIV-3 Anonymous data reads; no sign-in or roles — critical
- **Where:** `DATA_SUPABASE_KEY = "sb_publishable_…"` and `dbGet()` l.2798–2815. "Load from Supabase" lists every community and wave (l.2879). It reads `ctp_profiles?select=*`, which includes `description` (the raw story), `name` and `background`. The AI proxy is called with a public anon key, and the comment notes the function is deployed `--no-verify-jwt` (l.2274–2300).
- **Problem:** anyone who has the HTML file can read every stored story, and can use the proxy. I did not test the live database rules, but the client has no credential beyond the publishable key. So whatever the tool can read, anyone can read. The footer (l.1130) also says the app "calls the Anthropic API directly from the browser", which no longer matches the code and misleads anyone reviewing the data flow.
- **Fix:**
  - Add Supabase Auth sign-in (magic link) before "Load from Supabase".
  - Set database row-level security so that `ctp_profiles` is readable only by signed-in members of that community's team. Expose the raw `description` column only to a "coder" role, through a view. Others get the distilled fields.
  - Require a user JWT at the proxy.
  - Fix the footer text.
- **Effort:** large (auth plus database rules), but the interface part is small: a sign-in screen and a role badge in the header.

### PRIV-4 Raw story text is shown in full on every story card, with no distilled tier — major
- **Where:** story card, "The story" block `p.story-text` = `p.desc` (l.1689, shot 14). The first thing Rosa's card shows is her raw account, including household details ("My son moved back in with me"). The roster detail also shows the full desc (l.2555). The background list falls back to `desc.slice(0,180)` when there is no distilled story (l.1537).
- **Problem:** the raw text holds health details, political views, third-party information and possible immigration-status cues, such as Marisol's "asking for help carries no risk". Everyone who clicks a dot sees all of it. No consent tier covers quotes or public display.
- **Fix:** make "Distilled" (event, repair, reading) the default content of the card. Put the raw text behind a "Show original story (coders only)" disclosure, available only to the coder role and to stories whose consent allows quotes. In Public meeting mode, remove it from the page entirely, not just hide it. Never fall back to raw text in lists.
- **Effort:** medium.

### PRIV-5 AI calls send names and full stories, including third-party data; no consent check and no notice — major
- **Where:**
  - `buildIndividualPrompt` (l.2374) and `buildMechanismPrompt` (l.1965) send `Persona name/label` and the full `desc`.
  - `buildCommunityPrompt` (l.3305) sends the name and persona summary for every resident.
  - `summarizeSubset` (l.1574) sends first names, distilled stories, repair conditions and readings. It also asks the model for `"voices": ["…each naming a resident…"]`. I captured this request: it contained "Rosa (Economic Opportunity): County promised a new school kitchen…", "Marisol (Public Safety): …she avoids calling the police".
  - `changeFacts()` (l.3162–3170) sends the names of residents whose trust was repaired or newly broken, and of movers, with quoted evidence and stories.
  - The AI also asks for background with no notice and no consent flag.
- **Problem:** the earlier review recommended consent to AI processing as its own tier. Today every story goes to a third-party model with its name attached, through an open proxy. The subset prompt then asks the model to name residents in its output, which pulls identities into the summaries people will reuse.
- **Fix:**
  - Replace names with panel codes in every prompt; the model does not need names to code a story.
  - Strip third-party names with a simple pre-send check that flags capitalised names and asks "Remove names of other people?".
  - Skip any profile whose consent does not include AI processing, and show "3 stories excluded (no AI consent)".
  - Change `voices` to "2-3 points, each citing a panel code".
  - Add a one-line notice under each AI button: "Sends distilled stories (no names) to Anthropic via Root Change's proxy."
- **Effort:** small to medium.

### PRIV-6 No "public meeting" mode; projected screens show identities and individual scores — major
- **Where:** shots 20–21 (1280×720). The roster beside the cube shows "Rosa, school cafeteria manager · Economic Opportunity focus · 35 discern · 15 scope · candor". The cube invites "Click or tap any dot to read the story". Change Over Time (shot 18) names who fell and why.
- **Problem:** coalition deliberation is a public setting. A facilitator who clicks one dot shows a neighbour's raw story to the room. Discernment scores are also sensitive here: "35 discern" next to a name reads as "this person believes misinformation".
- **Fix:** add a header toggle, "Public meeting mode", shown as a persistent coloured banner while on. In this mode:
  - hide the left column (Add Profile and the roster)
  - disable dot clicks and tooltips
  - use public labels only
  - set the minimum cell to 10
  - remove story lists, the slope-chart name labels and the movers list (show counts only)
  - show only distilled stories marked "consent: public deliberation", chosen in advance
  - turn off AI buttons and export
  Turning the mode off should ask for confirmation.
- **Effort:** medium. Most of it is CSS classes plus gating on one flag.

### PRIV-7 No place to record consent level, re-contact or withdrawal; "remove" is local only — major
- **Where:** the Add Profile form (l.938–960) and roster detail have no consent fields. The roster "×" (`.roster-remove`, l.2612) only removes the story from memory; it does not delete it from Supabase, record a withdrawal or remove it from later waves or exports. The export contains no consent data.
- **Problem:** the tiered consent the review recommended (coding, paraphrase, quotes, public deliberation, re-contact, AI processing) cannot be stored or enforced. Panel follow-up in Wave 2 needs re-contact consent. Withdrawal must reach the stored data and every derived output.
- **Fix:** add a "Consent" block, required before "Add Profile":
  - six checkboxes, all unchecked by default
  - a consent date
  - the collector's ID
  - a field for "how consent was taken" (verbal or written)

  Show consent as small badges in the roster. Replace "×" with "Withdraw…". It should ask for a reason, mark the profile `withdrawn_at`, remove its story text, and exclude it from the cube, statistics, AI calls and exports, keeping only a withdrawal record. Every other feature checks consent before using a story (PRIV-4, -5, -6).
- **Effort:** medium in the interface; it also needs new database columns.

### PRIV-8 Export downloads everything, unencrypted, with no warning — major
- **Where:** `exportData()` l.2667–2689. I downloaded the JSON. Each profile carries `name`, `desc` (the full raw story, about 270 words), `background`, `backgroundSource`, `aiCoding`, `humanReview`, `trustStory`, `personaSummary` and `panelCode`, plus the community synthesis and field validation. The filename includes the community name.
- **Problem:** this is the fullest and most identifiable copy of the data, and once on a laptop or in email it escapes any retention or withdrawal rule.
- **Fix:** offer two export types.
  - "Analysis export (de-identified)", the default: panel codes, scores, mechanisms, distilled lines and coarse background, with no names and no raw text.
  - "Full export (coders only)", which needs the coder role and a confirmation stating what it contains and where it must be stored.

  Add `consent` and `exportedBy` to the file, and a `retention_until` date.
- **Effort:** small to medium.

### PRIV-9 Demo data is not clearly marked as invented — major
- **Where:** the only invented-data labels are "Wave 2 (illustrative)", which comes from the database label, and the community description "Demo", which appears briefly in the picker status line. Wave 1 is just "Wave 1" (roster count, story card meta, shot 18 header). Nothing in the cube, the roster or the story card says the stories and backgrounds are made up. The background tooltip says "Read from the story text for the demo", but only on hover.
- **Problem:** screenshots of the demo will circulate. Viewers may take "Rosa" and "Gloria, school board member" for real Carmel residents, which is a reputational risk for Root Change and for real people with those roles. The demo community is named after a real town.
- **Fix:** add a boolean `is_demo` on the community. While it is set, show a fixed banner ("Illustrative data. These residents and stories are invented.") and a watermark on the cube. Add "(invented)" to wave labels and to the export file name and payload. Consider renaming the demo community to something like "Carmel (example)".
- **Effort:** small.

### PRIV-10 Inferred background is flagged too quietly and becomes "reported" with one click — minor
- **Where:**
  - The roster detail shows a small amber "inferred from story" badge (l.1421).
  - The background bar shows "N with inferred background" (l.1553).
  - Story cards, cube dots and the story list carry no flag, and neither do the chip counts.
  - Changing any one background field marks the whole record `reported` (l.1446), even though the other eight fields are still guesses.
  - The code comment says background is "Never inferred by the AI" (l.1353), but the demo data is inferred from the story text.
- **Problem:** inferred demographics, such as guessing language or immigration-related work from a story, are themselves a privacy and stereotyping risk. Group results built on them look like resident-reported data.
- **Fix:** store the source per field, not per record. Show inferred values in italics with a dagger in chips and in the roster. Add a filter option "Exclude inferred background" and turn it on by default. Mark the record "reported" only after a "Confirmed with resident" checkbox.
- **Effort:** medium.

### PRIV-11 The "What makes a good profile?" guidance asks for sensitive data and conflicts with the real-story workflow — minor
- **Where:** the Add Profile help (l.~915–925) asks for "Political orientation — partisan lean…", education, safety encounters with police, and "who they actually trust locally — a neighbor, a pastor, a clinician" (named third parties). The note under the form says "Use fictional or archetypal residents where possible" (l.~955).
- **Problem:** the guidance prompts CPTAs to collect political affiliation and third-party information, which the IRB-style review flagged. The "fictional residents" line dates from the persona prototype and contradicts collecting real stories, so CPTAs get no real instruction on what to leave out.
- **Fix:** rewrite the help for real storytellers:
  - "Do not record names of other people; use roles ('a nurse at the clinic')."
  - "Leave out immigration status, diagnoses and party affiliation unless the resident wants them in, and consent covers it."
  - "Stop and follow the distress protocol if…", with a link to that protocol.

  Remove the "fictional" note.
- **Effort:** small.

### PRIV-12 No distress or disclosure route, and no retention information, anywhere in the interface — minor
- **Where:** nowhere in the HTML; grep for consent, withdraw or retention finds only rubric text.
- **Problem:** the review recommended a distress and disclosure protocol and a retention policy. A CPTA pasting a story about abuse or a threat to safety gets no prompt.
- **Fix:**
  - Add a "Flag for follow-up (disclosure or distress)" checkbox on Add Profile and in the roster. A flagged story is held out of all analysis until a lead clears it.
  - Add a simple keyword check before AI coding (for example harm, deport, abuse, suicide) that suggests the flag.
  - Show "Stored until <date>; residents may withdraw at any time" in the roster header.
- **Effort:** small to medium.

### PRIV-13 Percentages and "stacked" names leak individual results — minor
- **Where:**
  - At n=1–4 the mechanism rows show 0%, 25% or 100% "broken" (shot 17, `p1`), which reads as a rate but is one or two people.
  - The story card "Also at this spot:" lists other residents' names (l.1663).
  - The "Trust Mechanisms" table lists every resident's coding by short name (l.2030).
- **Fix:** below `MIN_CELL`, show counts ("1 of 1") or nothing, not percentages. Use public labels in the "Also at this spot" list and the mechanism table (PRIV-1), and hide the table in Public meeting mode.
- **Effort:** small.

## Keep these

1. **Coarse background categories and "Not stated" as a first-class value** (l.1355–1366), with the entry note "Ask the resident; don't guess… Coarse categories only." This is the right base for privacy. Keep it, and add the cell-size rules on top.
2. **Panel codes (CAR-P01…) for matching across waves.** The tool already has a pseudonymous key, so the PRIV-1 and PRIV-5 fixes need no new identifier.
3. **Humble framing on outputs:** "A reading of one account at one moment, not a label for the person" on the story card, the small-group caution, and the prompt instruction "do not attribute views to demographics, and do not stereotype" (l.1575). Keep these, and extend the anti-stereotyping instruction to the community and change prompts.
