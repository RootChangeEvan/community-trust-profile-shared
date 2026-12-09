# CPTA in the field: UI review of ctp-rev9.html

Reviewer role: a resident CPTA, recently trained, comfortable with a phone but not with data tools, often entering a story on a phone between conversations.
Evidence: the brief's screenshots (01, 11-14, 22-25) and my own Playwright runs at 390x844 (mobile, touch) and 1300x950, with the AI proxy first blocked and then mocked to return a valid coding. Scripts and screenshots are in `/home/claude/uxreview/work_cpta/` (`walk.py`, `phone_*.png`, `desk_*.png`).

## 1. Overall verdict

On a laptop I could get through all five tasks, but only because I already knew where things were. On a phone, which is how I would really use this, I would get stuck at least three times. (1) The demo is behind a small link called "Load from Supabase" more than a screen and a half down the page. (2) As soon as data loads, the page grows to 623px wide, so a third of the background form, the remove buttons and the story card's close button end up off-screen. (3) If the AI is unreachable, which happens on bad signal, the app will not save my story at all. It keeps the text in the box but has nowhere to put it, and it stores nothing between visits, so a phone that reloads the tab loses everything I typed. Typing the story and choosing background values is clear and well worded. The real problems are finding the demo, the phone layout, getting little confirmation that anything happened, and being able to lose work with one tap or with no tap at all. Most of the terms I see (discern, scope, directional, model read) are never explained where I see them.

## 2. Findings

### CPTA-1: No AI means no story is saved, and there is no offline or draft path
- **Severity:** critical
- **Where:** Add an Individual Profile, `#analyze-btn` click handler (~line 3259-3302); `callClaude` (~2286). Screenshot `work_cpta/phone_05b_viewport_after_tap.png`.
- **What goes wrong:** With the proxy blocked, tapping "Add Profile to Community" shows "Analyzing…" and then a red box: "Could not analyze this profile: Failed to fetch". The resident is not added to the roster in any form. The text and background values stay in the form, which is good, but I cannot save it as uncoded and move on to my next conversation. "Failed to fetch" means nothing to me. It doesn't say whether I'm offline, whether the AI is down, or whether I did something wrong. The fetch has no timeout, so on a weak connection the button can sit on "Analyzing…" with no end.
- **Why it matters:** CPTAs collect stories in community settings where signal is unreliable. If a story can only be recorded while the AI is up, stories get lost or never entered.
- **Recommendation:** If the AI call fails, add the story to the roster anyway with status "not yet coded" and no cube position, plus a "Code now" retry button on the row. Replace the raw error with plain language, for example: "Couldn't reach the AI coder. Your story is saved as not yet coded. You can code it later." Add a 30-60 second timeout.
- **Effort:** medium

### CPTA-2: Nothing persists. Reloading or a phone killing the tab loses all work, and "Changes save immediately" is misleading
- **Severity:** critical
- **Where:** Whole app. There is no `localStorage` and no `beforeunload` anywhere in the file, and Supabase is read-only (`dbGet` only). The background note in the roster detail (`backgroundDetailHtml`, ~line 1425) says "Changes save immediately and mark the background as reported."
- **What goes wrong:** A story I add, or a background value I fix, lives only in this browser tab. Mobile browsers routinely discard background tabs when I switch to the camera, a call or WhatsApp. Coming back reloads the page empty. The only way to keep work is "Export data (.json)", a small link at the bottom of the roster that I would not think to use. "Save immediately" makes me believe it is stored somewhere.
- **Recommendation:** Autosave the working session (profiles, community name, unsent form text) to `localStorage` on every change, and offer to restore it on load. Change the note to "Changes apply to this session. Export to keep them" until there is real saving. Add a visible "Unsaved work: export" reminder when there are new or edited profiles. Longer term, add write-back to Supabase.
- **Effort:** medium (localStorage autosave and restore); large (Supabase write-back)

### CPTA-3: After loading data, the phone layout breaks to 623px wide; background fields, remove buttons and the story card's close button go off-screen
- **Severity:** critical
- **Where:** Global layout at 390px. Before loading, `scrollWidth` is 390. After loading the demo, it is 623. The right column (`.cube-panel`, 600px) forces the grid wider, and the left column stretches to 622px with it. Screenshots: `shots/22-25`, `work_cpta/phone_03_after_load.png`, `phone_09_story_card.png`.
- **What goes wrong:** I measured these on the 390px phone after loading:
  - Background form: Age, Gender, Years, Work, Housing and Language are on screen. **Area, Children at home and Education sit at x=426-609, off-screen.** I would not know they exist.
  - Roster rows are cut off ("35 discern · 15 sc…"). The "×" remove button is at x=564, off-screen.
  - "Add Profile to Commun…" is cut off (shot 23).
  - The story card opens off-centre. Its title wraps and the ‹ › × controls are cut off on the right (`phone_09_story_card.png`), so I cannot see how to close it.
  - The privacy note is cut off on both edges.
- **Recommendation:** Fix the cube/right-column width so nothing is wider than the screen below 640px: `min-width:0` on the grid children, `max-width:100%` on `.cube-panel` and the stage, and scale the cube to the container. Make `.bg-grid` one column (or two) under 480px. Pin the story dialog's header controls inside the viewport. Re-test with `scrollWidth === innerWidth` after load.
- **Effort:** medium

### CPTA-4: Finding the demo is hard. It is called "Load from Supabase", it sits in step 3, and it defaults to Wave 2
- **Severity:** major
- **Where:** `#demo-btn` (line 958) in the Resident Roster header. It is 15px tall and sits at y=1328 on the phone (about 1.6 screens down) and y=1192 on the desktop (below the fold at 950px). Screenshot `01_desktop_empty.png`.
- **What goes wrong:** On first open I see "1 · Define the place" and an empty, disabled story form whose placeholder says "Enter a community name above first." Nothing says "try the demo". "Supabase" means nothing to a CPTA. After tapping it, the picker lists "Carmel · Wave 2 (illustrative) · 21 stories" first (newest wave first, ~line 2890). So I load Wave 2, see "21 of 25 recommended stories", and don't know it is not the 25-story baseline I was trained on. Counting the scroll, the demo takes 3 actions: scroll, tap "Load from Supabase", tap "Load".
- **Recommendation:** Add a clear first-run card at the top of the left column: "New here? Open the Carmel practice community" (one tap, loads Wave 1), plus "Start your own community". Rename the link to "Open a saved community". In the picker, label waves in plain words ("Carmel, first round (25 stories)") and default to Wave 1 when the roster is empty.
- **Effort:** small (rename and default); medium (first-run card)

### CPTA-5: No confirmation after adding a story, and the new resident is buried at the bottom of a nested scroll list
- **Severity:** major
- **Where:** `#analyze-btn` success path (~3286-3295); `.roster-list { max-height:520px; overflow-y:auto }` (line 180).
- **What goes wrong:** On success the form clears and the roster count changes from "21 profiles" to "22 profiles". There is no message, the new row is not highlighted, and nothing scrolls to it. With 22 residents, my new row is the last one inside a 520px box that scrolls separately from the page, so a phone user has to scroll the page and then scroll inside the box. On the desktop the page also jumped (scrollY 618 → 1133) after adding, which is disorienting. The background section stays open with values reset to "Not stated", which can look as if my background entries were lost.
- **Recommendation:** After adding, show a short message near the button: "Maria added (Health focus). View in roster · View on map". Then auto-expand and highlight the new row, scroll it into view, and pulse its cube dot. Collapse the background section after a successful add. Consider sorting newly added stories to the top, or adding a "Newest first" toggle.
- **Effort:** small to medium

### CPTA-6: No way to search or filter the roster or the cube by name
- **Severity:** major
- **Where:** Resident Roster (`renderRoster`, ~2591); Community Trust Map markers (`#marker-layer`).
- **What goes wrong:** To find "Maria" I scroll a list of 22-25 names. On the cube, each dot is about 16x20px with no label, and on the phone several dots overlap (`shots/24_phone_cube.png`). The only name hint is a `title` tooltip ("Click to read the story"), which does not show on touch. I found my resident on the cube only by tapping dots one at a time. The story card's ‹ › stepping helps once a card is open.
- **Recommendation:** Add a "Find a resident" search box above the roster that filters rows and highlights the matching dot on the cube. Add a "Show on map" button in each roster detail that rotates or highlights that resident's dot and opens the card.
- **Effort:** medium

### CPTA-7: Fixing a background value takes many scrolls, inside a box inside the page
- **Severity:** major
- **Where:** Roster detail (`renderProfileDetail`, ~2531; `backgroundDetailHtml`, ~1419). Screenshots `work_cpta/desk_07_detail.png`, `shots/13_roster_detail.png`.
- **What goes wrong:** Tapping a row expands a detail that is 1,680px tall on the phone and 2,450px on the desktop, all inside the 520px scroll box. Background is the 4th section, after "As entered", "Model read" and "Trust story", about 520px down. Getting there takes: tap row, scroll inside the box past the full story, find Background, change a dropdown. On a phone that means 3-5 scroll gestures in a small box, plus a page/box scroll conflict. The only feedback after the change is that the tiny badge next to "BACKGROUND" changes from "inferred from story" to "reported". Getting there from the story card is easier: "Review in roster" opens the right row.
- **Recommendation:** Add a "Background" summary line with an "Edit" button at the top of the roster detail (or in the story card), opening just the 9 dropdowns. Show a brief "Saved" tick next to the changed field. Don't nest the expanded detail inside the 520px scroll box: let it grow with the page, or open it as a full-screen sheet on the phone.
- **Effort:** medium

### CPTA-8: "Remove" (×) and "Clear all" delete without asking and cannot be undone
- **Severity:** major
- **Where:** `.roster-remove` handler (~2617) and `#clear-btn` handler (~2636). Neither asks for confirmation. The remove button is 22x22px, right next to the row, whose tap target is the whole row.
- **What goes wrong:** On a phone, a slightly-off tap on a row's × deletes that resident's story and coding. "Clear all" sits next to "Export data" in small link text and wipes the whole roster, the synthesis and the validation instantly. Because of CPTA-2 there is no way to recover. In contrast, loading from Supabase does ask before replacing ("…will replace the N profiles… Continue?").
- **Recommendation:** Ask for confirmation on Clear all, naming the count. For single removal, show an "Undo" message for 10 seconds. Enlarge the × to 40px and move it into the expanded detail, away from the row's tap area.
- **Effort:** small

### CPTA-9: Words I see every day are never explained where I see them
- **Severity:** major
- **Where:**
  - Roster meta line: "Economic Opportunity focus · 35 discern · 15 scope · candor · unreviewed" (shot 13).
  - Detail headings: "MODEL READ · NOT REVIEWED", "Human review of coding".
  - Evidence status options: "insufficient / mixed / directional" (`EVIDENCE_STATUSES`, line 1734).
  - Axis key: "Information discernment — low → high", "Spatial scope".
  - The "inferred from story" badge, explained only in a hover `title` (line 1421).
- **What goes wrong:** What a discernment score of 35 means, and whether "15 scope" is good or bad, is defined only in the AI prompt (~2346-2348), not in the UI. "Directional" is not an everyday word. A trailing "candor" in the roster line doesn't tell me it is the pivotal mechanism. "What each mechanism means" exists, but only in the Mechanisms panel (line 2042), not where I meet the words in the roster and story card. Hover tooltips don't work on a phone.
- **Recommendation:** Spell out the roster line in plain words: "Most concerned about: Economic Opportunity · Checks information: low-mid (35) · Thinks about: very local (15) · Key issue: honesty (candor)". The story card already does this partly with "15 · Hyper-local" and "35 · Mixed". Add tap-to-open "?" icons beside "discernment", "scope", "evidence status" and mechanism names, each with a one-sentence definition. Replace "Model read" with "AI's first reading" and "directional" with "clear lean".
- **Effort:** small (copy and labels); medium (tap-to-open help)

### CPTA-10: On first open, there is no clear "what do I do first" path, and step 1 is easy to miss
- **Severity:** minor
- **Where:** `01_desktop_empty.png`, `work_cpta/phone_01_first.png`; `#p-name` and `#p-desc` disabled until a community name is entered (~2239).
- **What goes wrong:** On a phone the first screen is a large title, a sentence about a "hypothesis for field validation, not a survey result", and an "Export brief" button (an export before I have anything). The story fields look grey and only the textarea placeholder explains why ("Enter a community name above first."). The name field has no such hint. On the desktop, the right side shows nine empty panels, each saying "Add profiles…", which looks like a lot of work before anything appears.
- **Recommendation:** Add one short "How this works: 1 name your community → 2 add a story → 3 see patterns" strip under the title, with the practice-community button (see CPTA-4). Hide "Export brief" and the empty right-hand panels until at least one profile exists, or collapse them into a single placeholder. Put the "enter a community name first" hint on the name field too.
- **Effort:** small

### CPTA-11: The cube blocks page scrolling on a phone
- **Severity:** minor
- **Where:** `.stage-wrap` has `touch-action:none` (line 234), plus a `touchstart` drag handler (~1293). The cube area is about 600px tall on the phone (shot 24).
- **What goes wrong:** When I swipe up over the cube to get to the panels below, the cube rotates instead of the page scrolling. On a 390px screen the cube fills most of the view, so I get "stuck" until I find an edge to swipe on.
- **Recommendation:** On touch, use `touch-action: pan-y` and rotate only on a horizontal drag, or require two fingers to rotate. Alternatively, add "Rotate ⟲ ⟳" buttons on small screens and leave vertical swipes to the page.
- **Effort:** small to medium

### CPTA-12: The story guidance and the privacy guidance point in different directions
- **Severity:** minor
- **Where:** "What makes a good profile?" (lines 918-932) vs. the background note (line 945) and the privacy note (line 947).
- **What goes wrong:** The help asks me to include "Education level" and "Political orientation — partisan lean…" in the story text. The background section says "Ask the resident; don't guess from the story. Coarse categories only, so no one can be identified." The privacy note says to avoid identifying details. As a new CPTA I don't know whether to write education and politics into the story, put education in the dropdown, or leave both out. The help is also a collapsed link that sits off-screen on the phone ("? WH…" in `phone_05b`).
- **Recommendation:** Rewrite the help as "What to listen for": a concrete trust moment, who they trust locally, where they get news, safety/health/school/work experiences. Remove education and political orientation from the help and point to the Background section for coarse demographics. Move the help link under the heading so it fits on a phone.
- **Effort:** small

### CPTA-13: Background entry on a phone means 18 taps through native dropdowns, and "Other…" uses a browser pop-up
- **Severity:** minor
- **Where:** `#bg-entry-grid` (`renderBgEntry`, ~1406); `wireOtherOption` uses `prompt()` (~1399).
- **What goes wrong:** Nine dropdowns at two taps each, three of them off-screen (CPTA-3). For Area or Main language, choosing "Other…" opens a browser `prompt()` box. On phones that looks like a system alert, and some in-app browsers suppress it. Cancelling silently resets the field to "Not stated".
- **Recommendation:** Use tap-chips for short option sets (Age, Gender, Years, Children, Housing). On mobile they take one tap each and show every choice at once, matching the chip style already used in Explore by Background. Replace `prompt()` with an inline text box that appears when "Other…" is chosen.
- **Effort:** medium

## Task walk-through summary (phone, 390px)

| Task | Taps / scrolls | Where I got stuck |
|---|---|---|
| 1. First open | about 2 scrolls to understand the page | No "start here"; demo not mentioned; fields disabled without an obvious reason (CPTA-4, -10) |
| 2. Load demo | about 1.5 screens of scrolling + 2 taps | "Load from Supabase" is not recognisable as the demo; it defaults to Wave 2 (21); then the layout widens (CPTA-3, -4) |
| 3. Add story + background | about 4 taps to type, 1 to open Background, 18 for 9 dropdowns, 1 to add (about 24) | 3 fields off-screen; with AI off, cannot save at all (CPTA-1, -3, -13) |
| 4. Find resident, open card | 2-4 scrolls (page and inner list), then trial-and-error taps on cube dots | No search, no highlight of the new story; card controls off-screen (CPTA-5, -6, -3) |
| 5. Fix background | 1 tap + 3-5 inner scrolls + 2 taps | Background buried 4th in a long nested detail; only a tiny badge as feedback; not actually saved (CPTA-7, -2) |

## 3. Things that work well and must be kept

1. **The background section's wording and options.** "Ask the resident; don't guess from the story… 'Not stated' is always fine", coarse categories, and an "Other…" escape for area and language. It is respectful and quick to understand. The "inferred from story" vs "reported" badge is also a good honest signal (make it visible on touch).
2. **The story card.** Plain-language "Where it sits in the cube" boxes (e.g. "15 · Hyper-local", "35 · Mixed"), the resident's own words first, ‹ › stepping, the "Review in roster" jump that opens the right row, and the footer "A reading of one account at one moment, not a label for the person." Please extend this plain wording to the roster.
3. **Failure keeps my text, and replacing data asks first.** When coding fails, the name, story and background stay in the form, and loading a community over existing work asks for confirmation. Keep both, and apply the same care to Remove and Clear all.
