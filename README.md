# Community Trust Profile (the Trust Cube)

A single-file web app that supports Root Change's Certified Public Trust Accountant (CPTA) work. CPTAs collect residents' stories about trust and distrust, code each story, look for patterns and fault lines, and help a local coalition frame a priority trust issue. The coalition then moves to deliberation and lean experiments.

- **Live app:** https://rootchangeevan.github.io/community-trust-profile-shared/
- **The whole app is `index.html`.** There is no build step. Open it in a browser and it runs.
- **Current version:** rev11 (December 10, 2026).

> **Demo data only.** The Alder Bend stories (and the hidden Carmel ones) and their background values are invented. Do not enter real residents' stories until the Tier 1 privacy items in `docs/ui-review/privacy.md` are done (sign-in, consent, public labels instead of names, minimum group sizes).

## What the app does

| Panel | What it shows |
| --- | --- |
| Community | Opens with the Alder Bend demo (40 invented stories) loaded and labelled as demo data. Load another wave from Supabase or import a saved file. Carmel is hidden (`HIDDEN_WAVE_IDS`) |
| Add an Individual Profile | Paste a story; the AI codes it. Optional background of the storyteller |
| Resident Roster | Every story, its coding, human review and editable background |
| Community Trust Map | The 3D cube. Click any dot to open the story card |
| Trust by Domain | Average and spread of trust in each domain |
| Trust Mechanisms, Fault Lines | Removed from the page in December 2026 (code kept, switched off). Mechanisms are still coded and shown on each story card |
| Explore by Background | Filter by storyteller background; computed pattern summary; story list |
| Community Field Hypothesis | AI synthesis of the wave |
| Validate and Revise | Record what field checks found |
| Change Over Time | Compare two waves: whole community and returning residents |

## The coding scheme

- **Four domains** (in this order everywhere): Public Safety `#A6432F`, Health `#3F6E5B`, Education `#5C7FB8`, Economic Opportunity `#B8863F`. Each story gets a 0-100 trust score per domain and one focus domain.
- **Cube axes (since December 2026):** the user picks X and Y from four ordered background answers (rev11.5): age (youth to senior), years in the community (recent arrival to long-term resident), education (high school or less to bachelor's or more) and community connectedness (isolated to deeply connected). X and Y can't be the same. Every visit starts on the default, X age and Y connectedness, and a "Reset to default axes" button returns to it (rev11.8–11.9). Z (focus domain) is fixed. The AI hypothesis doesn't use the axes. Both come from the resident's background answers; a dot whose answer is not stated sits in the middle of that axis and is drawn hollow. The coded measures below are still recorded by the AI coding and kept in exports, but are no longer shown anywhere on screen, sent to the synthesis, or counted in the overall dispersion index (now the average spread of the four domains).
- **Coded measures (the earlier cube axes)**
  - X, spatial scope (0-100): Hyper-local < 20, Local / county < 45, Regional < 65, National 65-100.
  - Y, information discernment (0-100): Low < 30, Mixed < 70, High. **Under review:** likely to be renamed to how trust gets checked, "by relationship to by record". See Open decisions.
  - Z, the focus domain: four compartments with no order.
- **Six mechanisms:** competence, candor, fairness, accountability, voice, care. Each is absent, violated (shown as "broken"), affirmed ("earned") or both. Each story also has a pivotal mechanism, a trust basis, a short trust story (event) and a repair condition.
- **Fault lines:** domain divides compare residents scoring 40 or below with those at 60 or above. Mechanism divides compare broken and earned, with at least two residents on each side.
- **Change over time:** a resident has moved if they shift 10 points or more. A group change is "likely real" only if it is at least 5 points and more than twice its standard error. The community view uses everyone in each wave; the panel view uses only matched residents (panel codes such as `CAR-P01`).
- **Background (eight questions, rev11):** age (18–29, 30–44, 45–64, 65+), gender (man, woman, other), years in the community (under 5, 5–14, 15+), main income source (salaried employment, hourly or gig work, self-employed, looking for work, student, retiree, other), language spoken at home (English, Spanish, other), children at home, education (high school or less, some college, bachelor's or more), and community connectedness. Connectedness is classified by the interviewer from the story and the answer to "If you needed help unexpectedly, how many people in your community, outside your household, could you count on to help you in person?" (6+ deeply, 3–5 moderately, 1–2 lightly, none isolated). "Not stated" is always allowed. Background must be **asked of the resident, never inferred by the AI.**
- **Small groups:** no pattern sentence or AI summary below 3 stories, and a caution below 5. The review recommends raising this to 5 (10 in public meetings).

## Data: Supabase

- **Project:** `community-trust-profile`, URL `https://lqlxszrjmmnjpmvamete.supabase.co`, in its own organization "The Community Trust Profile" (Free plan).
- **Tables:** `ctp_communities`, `ctp_waves`, `ctp_profiles`.
- **Access:** row-level security is on. Anyone can read communities marked `is_demo`, and nothing else. Nobody can write through the public API. The app is read-only; there is no save-to-database path yet.
- **Key:** the app holds the publishable key only. It is designed to be public. Never commit a secret or service-role key.
- **Rebuild from scratch:** run `supabase/setup_and_demo_data.sql` in the SQL Editor of an empty project. It creates the tables, rules and the demo (1 community, 2 waves, 46 stories), then checks the result against checksums of the original data.
- **Free plan:** the project pauses after about a week without use. Restore it with one click in the dashboard; no data is lost.

## AI

The app calls Claude through a Supabase Edge Function proxy owned by a colleague (`sxeidzrnhujibzfvtnrh.supabase.co/functions/v1/anthropic-proxy`), via `callClaude(context, prompt, maxTokens)`, which returns parsed JSON. The proxy currently has no sign-in and no rate limit.

Prompt rules already in place:

- The AI treats computed numbers as given.
- It describes only changes that clear the noise rule.
- It grounds explanations in residents' own stories.
- It must not attribute views to demographics or stereotype.

## Files

| Path | What it is |
| --- | --- |
| `index.html` | The app (rev10). This is what GitHub Pages serves |
| `supabase/setup_and_demo_data.sql` | Tables, access rules and demo data for a new project |
| `data/alder_bend_set2.py`, `data/build_alder_bend.py` | The 40 invented Alder Bend stories now in use (second set, rev11.22: coding, scores and the full 370–440-word story texts, written so that patterns show clearly in the cube) and the script that builds `data/demo40_coded.json` and `supabase/2026-12-11_alder_bend_set2_demo.sql` (run that SQL after the setup script to add Alder Bend to a fresh database). `python3 data/build_alder_bend.py --report` prints the pattern summary. The first set (`data/alder_bend_stories.py` with `data/alder_bend_long.py`) is kept for reference only |
| `data/demo25_coded.json` | Wave 1: 25 coded Carmel stories (hidden in the app since rev11) |
| `data/wave2.json` | Illustrative Wave 2: 21 stories, 16 returning residents |
| `data/background.py` | Demo background values for each story |
| `data/mech_codes.py`, `data/wave2.py` | Scripts that built the demo coding and Wave 2 |
| `tests/` | Browser tests with Playwright (see below) |
| `figure/` | Scripts that draw the publication figure of the cube (SVG, PNG, PDF) |
| `docs/ui-review/` | Six role-based reviews of the interface (December 2026) |
| `docs/BACKGROUNDER.md` | One-file briefing to attach to a new Claude chat about this project |
| `CHANGELOG.md` | What changed each time the live site was updated, and how to roll back |
| `preview/` | Preview pages: work-in-progress versions published beside the live app |

## Running the tests

The tests open `index.html` in headless Chromium and replace Supabase and the AI proxy with fixed responses, so they need no network.

```bash
pip install playwright && python -m playwright install chromium
python tests/test9.py index.html data/demo25_coded.json /tmp          # background filters and export
python tests/test7.py index.html data/demo25_coded.json data/wave2.json /tmp   # change over time
python tests/test8.py index.html data/demo25_coded.json /tmp          # click a dot to open its story
python tests/test6.py index.html data/demo25_coded.json /tmp          # loading waves end to end
python tests/test10.py index.html data/demo25_coded.json              # app opens with the Carmel demo loaded and labelled
python tests/test11.py index.html data/demo25_coded.json              # hidden waves (Carmel Wave 2) stay out of the app
python tests/test12.py index.html data/demo40_coded.json              # rev11: eight questions, connectedness axis, Alder Bend demo
python tests/test13.py index.html data/demo40_coded.json              # rev11.20: spreadsheet (CSV) import
python tests/screenshots.py                                          # screenshots of every panel at three sizes
```

Each test also checks its numbers against an independent Python calculation.

## Working together

**Evan and Beryl are both fully authorized to post to the live site, at any time, without asking each other or confirming with Claude.** They coordinate between themselves. Claude posts when either asks (see `CLAUDE.md`).

- **Do the work on a branch.** `main` is the live site. Make a branch (`evan/...` or `beryl/...`) and push your work there.
- **Two ways to go live:**
    - **The live app itself.** Merge the branch into `main`. This replaces what everyone sees at the main link.
    - **A preview page,** when you want others to see something without replacing the live app. Copy the version to `preview/<name>/index.html` on `main` and list it in `preview/README.md`. It appears at `https://rootchangeevan.github.io/community-trust-profile-shared/preview/<name>/`.
- **Every time the live site changes, add an entry at the top of `CHANGELOG.md` in the same commit.** It says what changed compared with the previous live version, who posted it, where it came from, and the commit id to roll back to.
- **Nothing is lost.** Every posted version stays in the history and can be restored by reverting. Never force-push to `main`, because that erases history.
- **The database is shared and isn't in git.** Evan or Beryl can authorize SQL changes. Record each one in `CHANGELOG.md` with how to reverse it, because a revert in GitHub doesn't undo a database change.
- **One file means collisions.** Two people editing `index.html` at once will conflict. Agree who is changing what before starting, and keep changes small.
- **Run the tests before merging.** Add or update a test for anything that changes numbers.
- **Bump the version** in the file's title and the export `schema` string when the data shape changes.

## Open decisions (December 2026)

From the interface review. Evan decides these; check before building on them:

1. Should the cube or a flat 2D view be the main way to read the data?
2. Rename "information discernment" (and words like "broken") so the screens don't grade people. This also changes the coding rubric and the publication figure.
3. Who sees residents' names: the roster only, for signed-in coders.
4. Domain colors: Public Safety and Health are hard to tell apart for red-green color-blind viewers.

## Known issues

- **Wave 2 demo evidence:** 35 of its 64 domain evidence lines were copied from Wave 1. Some cite things the Wave 2 story doesn't say, for example Marisol's Education and Economic Opportunity lines. Fix these in `data/wave2.json` and in Supabase.
- **Phone layout:** on a 390px phone the page lays out 623px wide. The one-line fix is `grid-template-columns: minmax(0,1fr)` for the grid below 900px. See `docs/ui-review/a11y.md`.
- **Nothing is saved:** a reload loses unsaved work, and a story can't be kept if the AI call fails.
- The full ranked list of 28 recommendations is in the review doc Evan holds; the six source reports are in `docs/ui-review/`.
