# Coalition partner review: Community Trust Profile rev9 on a projector

Reviewer role: coalition partner leading a meeting (PTA leader, pastor, chamber of commerce member) that must choose a priority trust issue, with the tool projected.

## 1. Verdict

The tool has good material for a meeting, but it is laid out as an analyst's workbench, not something to present. A room could not say within a minute what the main pattern is. When the 21 stories load at 1280x720, the screen shows the title, a data-entry form, and the top half of a 3D cube labelled "HIGH DISCERNMENT" and "HYPER-LOCAL" (work_partner/top_1280.png). No panel states a headline. The page is 8,256 px tall, about 11.5 projector screens. Fault Lines alone takes 1,730 px and Explore by Background 2,565 px. The left third of every screen is an input column. The eyebrow labels already sketch a storyline ("why trust breaks or holds", "where the community divides", "what to investigate next"), and the Mechanisms signal cards and the Change Over Time "What changed" list are close to meeting-ready. But the main finding (economic opportunity is the lowest-trust area, and fairness is the most common breach across areas) has to be pieced together from three panels. The step that should turn the pattern into a decision, Community Field Hypothesis, is empty until someone runs the AI synthesis from a button in the far-left column. Once filled, it is written for monitors and funders ("cohort recommendation", "monitor functions", "Focus-domain deficit 60/100"), not for residents. The demo data is marked "illustrative" in only a few small places, so a room could easily take the invented Carmel numbers, shown with "Confidence high", as real findings. A meeting view is the single biggest gap.

## 2. Findings

### PARTNER-1. No meeting or presentation view; the workbench is what gets projected
- **Severity:** critical
- **Where:** whole page. Two-column `.grid` with the `.workflow-step` input column (Community, Add an Individual Profile, Resident Roster) on the left of every screen. `.wrap{max-width:1280px}` (line 481). Screenshots 20, 21, work_partner/top_1280.png, top_1920.png.
- **What goes wrong:** On a projector the room spends a third of the screen on text boxes ("e.g. Denise, retired teacher", "Add Profile to Community") and a 500-word form. The analysis panels sit in an 830 px column. At 1920x1080 the page stays at about 1280 px wide with large empty margins, so projecting at a higher resolution does not make anything bigger. The facilitator has to scroll through about 11 screens with no way to jump between panels and no sense of where the room is in the story.
- **Recommendation:** Add a "Meeting view" toggle next to "Export brief". It should hide the input column, use full width, enlarge type (body 20px or more, labels 16px or more), and show one step per screen with Next/Back and a step indicator ("2 of 6: Why trust breaks"). Suggested screens:
  1. **Headline:** one sentence per finding plus a data badge (see PARTNER-3).
  2. **Where trust is lowest:** Trust by Domain with the lowest area highlighted.
  3. **Why:** the three mechanism signal cards only, without the 21-row grid.
  4. **Where we divide:** the top one or two fault lines as plain sentences, without names.
  5. **Two or three resident stories,** read aloud from the story card.
  6. **Candidate priorities and a decision prompt** (see PARTNER-4).
  7. **Optionally, what changed since last time.**
- **Effort:** large

### PARTNER-2. No panel states the main pattern; the room has to assemble it
- **Severity:** critical
- **Where:** Trust by Domain (`combinedDomainGraphic`, around line 2186; shot 04), Trust Mechanisms (shot 05), Fault Lines (shot 06).
- **What goes wrong:** Trust by Domain shows four bars, each captioned "mean NN · moderate divergence". Since every row says "moderate divergence", the caption does not tell them apart, and nothing says "Economic Opportunity is lowest (40), about 15–20 points below the others." The Fault Lines panel holds the most decision-relevant fact ("Fairness broken for 11 of 11 on the low-trust side vs 1 of 4 on the high-trust side" in Economic Opportunity), but it is the second bullet in the second of three domain blocks, about 3,000 px down. A non-specialist would not find it in a minute.
- **Recommendation:**
  - Add a one-sentence takeaway line, computed rather than AI-written, at the top of each panel. For example: "Trust is lowest in Economic Opportunity (40 of 100). The other three areas sit between 54 and 61."
  - In Mechanisms: "Unfair treatment is the most common reason trust breaks (13 of 21 stories)."
  - In Fault Lines: "The sharpest divide is in Economic Opportunity: every low-trust resident described unfair treatment."
  - Rank fault lines by strength and show only the top one by default, with "show 5 more" for the rest.
- **Effort:** medium

### PARTNER-3. Demo and inferred data are easy to mistake for findings
- **Severity:** critical
- **Where:**
  - Roster count line "Wave 2 (illustrative) · 21 profiles" (shot 20), in small mono text in the left column.
  - The story card meta line.
  - The Change Over Time labels.
  - The bgx bar badge "21 with inferred background" (10.5px).
  - None of these appear in the Community Trust Map, Trust by Domain, Mechanisms or Fault Lines headers.
  - Default load picks the newest wave (sort at line 2891), so the illustrative Wave 2 is what appears first.
- **What goes wrong:**
  - Wave 1 is just as invented but is labelled only "Wave 1".
  - Trust by Domain prints "Confidence high" and "Evidence 20/21 (95%)" for invented data, which sounds authoritative to a room.
  - In Explore by Background, the age, language and work bars are based on background "inferred from story", yet the group-vs-everyone bars carry no caveat. A room could conclude "Spanish speakers distrust X" from invented and inferred data.
- **Recommendation:**
  - When a wave is demo or illustrative (wave `notes` or community `description` is "Demo" or "Illustrative"), show a persistent banner across the top of the page and in the meeting view: "DEMO DATA: invented stories for practice. Not findings about Carmel."
  - Add a small "Illustrative" watermark on each chart.
  - Suppress or soften "Confidence high" on demo waves.
  - Put the "inferred background" notice above the comparison bars in plain words: "Background here was guessed from the story text, not asked of the resident."
- **Effort:** small (banner and copy) to medium (per-chart watermark)

### PARTNER-4. No path from pattern to a coalition decision
- **Severity:** major
- **Where:** Community Field Hypothesis (`#rec-panel`, line 1078; shot 08), Validate and Revise (line 1098; shot 09).
- **What goes wrong:** The workflow jumps from "here is the AI's focus domain" to "record field evidence later". There is nowhere to list two or three candidate priority issues, note the case for each (stories, numbers, the divide involved), record what the room chose and why, or capture who dissented. "Field-informed focus domain" is a single select of four broad domains, pre-set to Public Safety (line 3219 falls back to the first domain). It is disabled until synthesis runs, so the pre-set value can look like a choice. A coalition's priority is usually narrower than a domain ("unfair scheduling and pay cuts for hourly workers"), and the tool gives it no home.
- **Recommendation:** Add a "Choose a priority" step after the hypothesis. It would hold up to three auto-suggested candidate issues, each built from a lowest domain, its leading broken mechanism and its strongest fault line, with two linked example stories. The room could edit or add candidates and record the choice, the reasoning and open questions, then save these with the wave. Validate and Revise would then test that chosen issue.
- **Effort:** large

### PARTNER-5. The hypothesis is hidden behind an unexplained button and contradicts the loaded data
- **Severity:** major
- **Where:** `#rec-panel` empty state (lines 1078 and 3206; shot 08). "Synthesize Community Profile" button at the bottom of the left column (work_partner/p_mechanism-panel.png).
- **What goes wrong:** With 21 stories loaded, the hypothesis panel still says "Add individual profiles on the left, then generate the community profile." To a facilitator, that reads as if the data did not load. The button that fills the panel is 5,000+ px away in the other column. In a live meeting this is the moment the room expects the "so what", and it is blank. If the AI proxy is down, nothing appears at all.
- **Recommendation:**
  - When profiles are loaded but no synthesis exists, change the copy to "21 stories loaded. Generate a working hypothesis" and put a Generate button inside the panel.
  - Show the saved synthesis from the wave (`wave.synthesis`) whenever it exists, so a meeting never depends on a live AI call.
  - Prepare the hypothesis before the meeting and label it with the date it was generated.
- **Effort:** small

### PARTNER-6. Hypothesis copy is written for monitors and funders, not a room of residents
- **Severity:** major
- **Where:** `renderCommunityRecommendation` (around lines 3364–3420). Synthesis JSON fields `cohort_recommendation`, `trusted_messenger_strategy`, `monitor_functions` (line 3337 onward).
- **What goes wrong:**
  - The output opens with a strip of pills ("DISCERN 56 · …", "DISPERSION 0.xx · band"). These carry no meaning for a PTA leader.
  - Section 5, "What might work", is filled with "which type of constituency organization should nominate a monitor" and the four monitor functions ("Calculate the Cost of Distrust", "Quantify the Trust Dividend").
  - "Focus-domain deficit (inferred …): 60/100 — a community-level hypothesis for audit, not a cost figure" invites the room to ask "60 what?".
  - The community summary can run to 300 words of prose. Nobody can read that off a projector.
- **Recommendation:**
  - Add a short, resident-facing block at the top: "What we heard (3 sentences)", "The issue that keeps coming up", "Who sees it differently", "Questions to check before we act".
  - Move the coordinate strip, monitor functions, cohort advice and the deficit line into a collapsed "For the CPTA team" section.
  - Change the synthesis prompt to require reading level of about grade 8 and at most 80 words for the summary.
- **Effort:** medium

### PARTNER-7. The 3D cube is the first visual, and it is the hardest to read and the most loaded
- **Severity:** major
- **Where:** Community Trust Map (`.cube-panel`, lines 1004–1021; shots 03, 21).
- **What goes wrong:**
  - The above-the-fold image needs a three-axis legend (X, Y, Z) to decode. The dots overlap at the front of the cube, and the meaning changes as you rotate it.
  - It does not answer "where is trust low?" because trust level is not on any axis.
  - The axis tag "LOW DISCERNMENT", projected in front of residents whose stories sit on that axis, can read as calling neighbours gullible, and the pastor or PTA leader will feel that.
  - The caption is 12.5px grey (#7c85a3 on #17364f, contrast 3.4:1). It will wash out on a projector.
- **Recommendation:**
  - In the meeting view, drop the cube or move it to an optional "explore" step. Lead with Trust by Domain.
  - Rename the Y axis for public use, e.g. "How people check information: few sources → many sources", and avoid "low/high discernment" in any resident-facing label.
- **Effort:** small (reordering and labels) to medium (meeting view)

### PARTNER-8. Text size and contrast are too small for projector distance
- **Severity:** major
- **Where:** global. Measured font sizes for visible text in work_partner/run.py: most text is 10.5–14.5px (114 elements at 12.5px, 82 at 11px, 54 at 10.5px). Examples:
  - Fault-line axis "0 · distrust … trust · 100": 10.5px, #7c85a3, 3.4:1.
  - Trust scale ticks: 11px, 3.4:1.
  - Trust by Domain meta "Range / SD / Evidence": 12px, #8f97b3, 4.3:1.
  - Roster meta: 12.5px, about 2.9:1.
  - Mechanism column headers "COMP. / CANDOR / FAIR. / ACCT.": mono caps at about 11px.
- **What goes wrong:** At the back of a church hall these become unreadable. Projectors also lower contrast further, and the dark navy theme turns muddy. Red and teal cells in the mechanism grid are the main encoding, and on a washed-out projector they tend to separate poorly.
- **Recommendation:**
  - In the meeting view, set a 20px minimum body size, a 16px minimum for labels, and 4.5:1 or better contrast for all text. Offer a light, high-contrast projector theme.
  - Spell out the mechanism headers.
  - Add a symbol in the mechanism cells (x for broken, check for earned) so the meaning does not depend on colour alone.
- **Effort:** medium

### PARTNER-9. Numbers lack context, and statistics jargon fills the panels
- **Severity:** major
- **Where:**
  - Trust by Domain meta row "Range 25–75 · SD 17.1 · Evidence 20/21 (95%) · Confidence high" (shot 04).
  - "mean 54 · moderate divergence".
  - Change Over Time spatial scope "43 → 37 (−6.3)" (shot 18).
  - Background comparison "54 (+0)".
- **What goes wrong:**
  - "Mean 54" has no anchor. The Trust by Domain scale ticks run 0–100 without saying 0 = distrust and 100 = trust. Fault Lines does label its axis ("0 · distrust … trust · 100"), so the fix already exists.
  - "SD", "divergence", "evidenced mean", "dispersion", "spatial scope" and "information discernment" are analyst terms.
  - "Confidence high" sounds like statistical certainty when it actually describes evidence quality in coded stories.
- **Recommendation:**
  - Label the Trust by Domain scale ends "distrust" and "trust".
  - Replace the caption with plain words, e.g. "Average 54 out of 100. Residents disagree a fair amount (scores from 25 to 75)".
  - Hide SD in the meeting view.
  - Rename "Confidence" to "How much the stories said about this", or drop it in the meeting view.
  - Give each number a short "out of how many" note where it is missing.
- **Effort:** small

### PARTNER-10. Fault Lines and Background are too long to present and show resident names
- **Severity:** major
- **Where:** Fault Lines (shot 06; 1,730 px; three domain divides plus three or more mechanism divides, each with lists of names). Explore by Background (shot 07; 2,565 px; 21-story list below the summary).
- **What goes wrong:**
  - Six divides of equal visual weight, each with three or four bullet statistics, read as a wall. The room cannot tell which divide matters.
  - Named chips sorted into "LOW TRUST" and "HIGH TRUST" sides, shown in public, could expose or embarrass people if real or recognisable residents are in the room. The tool itself advises fictional names, but real coalitions will use real first names.
  - The mechanism divides (e.g. Voice: 2 vs 8) rest on very small groups with no caution note.
- **Recommendation:**
  - In the meeting view, show the top divide or two as a sentence and a strip of dots, without names. Add a "names hidden" default and a reveal toggle for facilitators.
  - Mark a divide as "small group, treat as a question" when either side has fewer than 5 people.
  - Collapse the Background story list by default.
- **Effort:** medium

### PARTNER-11. Mechanism vocabulary needs plain-language labels in the room
- **Severity:** minor
- **Where:** Trust Mechanisms (shot 05). Definitions sit in the collapsed "What each mechanism means" `details` (line 2042). The "Trust basis" column and the "pivotal" ring.
- **What goes wrong:** "Candor", "Accountability", "Competence", "Trust basis", "Pivotal in this account" and "Broken & earned" each need explaining. The signal cards are good, but "Candor failures span 3 of 4 focus domains" is not how a pastor would describe it.
- **Recommendation:** Pair every mechanism with a plain phrase wherever it appears, e.g. "Candor (being straight with people)", "Fairness (treating people evenly)", "Voice (being listened to)". Show the definitions open by default in the meeting view. Rename "Trust basis" to "What their most-trusted person does well".
- **Effort:** small

### PARTNER-12. The storyline order is close to right, but nothing joins the panels
- **Severity:** minor
- **Where:** panel order by `section` top position: Map 207, Trust by Domain 1157, Mechanisms 1744, Fault Lines 2793, Background 4558, Hypothesis 7156, Validate 7352, Change 7903.
- **What goes wrong:**
  - Explore by Background, a filtering tool, sits between the analysis and the hypothesis and pushes the hypothesis down by 2,500 px.
  - Change Over Time comes last, although for a returning coalition "what moved since last meeting" is often the opening question.
  - No panel ends with a pointer to the next ("So what explains the low Economic Opportunity score? → Mechanisms").
- **Recommendation:**
  - Make the eyebrows into numbered questions: 1 Where is trust lowest? 2 Why does it break? 3 Where do we disagree? 4 What might be going on? 5 What will we work on? 6 What changed?
  - Add a one-line bridge at the end of each panel.
  - Move Background after the hypothesis as an optional "dig deeper" tool.
  - Add a sticky mini-nav with these steps.
- **Effort:** small (copy and order) to medium (sticky nav)

### PARTNER-13. "Export brief" prints the whole workbench rather than a meeting handout
- **Severity:** minor
- **Where:** `#print-btn` calls `window.print()` (line 1249). Print CSS (lines 444–470) hides buttons, the cube and background chips, but keeps every panel.
- **What goes wrong:** Coalitions usually want a one- or two-page handout to send ahead of the meeting. The printout would be long and include the full mechanism grid and every fault line with names.
- **Recommendation:** Make the export match the meeting view: headline, three charts, top divide without names, candidate priorities, two short story excerpts and a demo-data banner when it applies.
- **Effort:** medium

## 3. Keep these

1. **The story card** (shot 14). The resident's own words, an "Event / Repair" distillation, and the footer "A reading of one account at one moment, not a label for the person." Reading one or two of these aloud is the most persuasive moment a meeting can have. Keep it, and link to it from every chart in the meeting view.
2. **Change Over Time "What changed" plus the noise rules** (shot 18). Plain bullets such as "returning residents moved in opposite directions — 3 rose and 4 fell — so the small average change hides real movement", "within noise" tags, and the note that "treat them as questions for the field, not findings". This is the right tone for a room and a model for the other panels.
3. **The Mechanisms signal cards** ("Most often broken", "What earns trust here", "Cuts across domains"; shot 05) and the computed, non-AI pattern sentence in Explore by Background. Both are short, plain and calculated, and should be the template for headlines across the page.
