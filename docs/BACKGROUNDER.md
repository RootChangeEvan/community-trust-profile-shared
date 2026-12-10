# Trust Cube backgrounder: read this first

*For Claude, at the start of a chat about the Community Trust Profile app. Prepared December 8, 2026.*

## Who you're working with

You're helping Beryl Levinger of Root Change on the **Community Trust Profile** app (the Trust Cube). Evan Bloom leads the work and has built most of the recent versions with Claude. Both are experienced evaluation practitioners but not programmers: explain choices in plain language, make changes in small steps, and say what you changed.

## What the app is for

Root Change trains **Certified Public Trust Accountants (CPTAs)**, residents and partner staff who:

1. collect residents' stories about trust and distrust;
2. code each story with the tool into a typology of trust issues and fault lines;
3. look for patterns across stories;
4. help a local coalition frame a priority trust issue;
5. move into deliberation and lean experiments.

CPTA training is 60 hours over two to four months. A related tool, the **Trust Valuation Lab**, puts a household dollar cost on distrust; it is a separate app.

## Where everything lives

| What | Where |
| --- | --- |
| Live app | https://rootchangeevan.github.io/community-trust-profile-shared/ |
| Code | https://github.com/RootChangeEvan/community-trust-profile-shared (the whole app is `index.html`) |
| Technical README | `README.md` in the repo: coding scheme, data, tests |
| Database | Supabase project **community-trust-profile** (`lqlxszrjmmnjpmvamete`) in the organization **The Community Trust Profile**. Tables `ctp_communities`, `ctp_waves`, `ctp_profiles` |
| AI proxy | Edge Function `anthropic-proxy` in Beryl's Supabase project **trust-cube** (`sxeidzrnhujibzfvtnrh`). The app's AI features depend on it |
| Rebuild script | `supabase/setup_and_demo_data.sql` |
| Interface review | `docs/ui-review/` (six role reports) |

**Quick check that the connection works:** in community-trust-profile, Wave 1 has **25** stories and Wave 2 has **21**.

## How the app works (current version rev9.1)

- **Four domains**, always in this order: Public Safety, Health, Education, Economic Opportunity. Each story gets a 0-100 trust score per domain and one focus domain.
- **The cube.**
  - X = spatial scope (Hyper-local, Local / county, Regional, National).
  - Y = information discernment (low to high).
  - Z = the story's focus domain.
  - Each dot is one resident's distilled story. Clicking a dot opens the story card.
- **Six trust mechanisms:** competence, candor, fairness, accountability, voice, care. Each is broken, earned, both or absent in a story. Each story also has a pivotal mechanism and a repair condition.
- **Fault lines:** where residents split into low trust (40 or below) and high trust (60 or above), and what separates the two sides.
- **Waves:** stories are collected in rounds. Returning residents keep a panel code (`CAR-P01`) so their change can be tracked.
  - The Change Over Time panel compares the whole community and the returning residents separately.
  - A group change counts as "likely real" only if it is 5 points or more and more than twice its standard error.
- **Background of the storyteller (rev11, Dec 10 2026):** eight questions asked by the interviewer: age, gender, years in the community, main income source, language spoken at home, children at home, education, and community connectedness (from the story and "how many people outside your household could you count on to help in person": 6+ deeply, 3–5 moderately, 1–2 lightly, none isolated). The cube shows age on X and connectedness on Y. "Not stated" is always allowed.
  - Background must be **asked of the resident, never guessed by the AI.**
  - Explore by Background filters stories by background and writes a short computed pattern summary.

## The demo data

**Alder Bend** (since rev11, Dec 10 2026) is the demo the app opens with: 40 invented stories written to show patterns across the eight background questions, with reported (invented) background answers. **Carmel**, hidden in the app since rev11 but still in the database, is a demo community of invented stories. Wave 1 has 25 stories; Wave 2 is an illustrative follow-up with 21 stories (16 returning residents and 5 new). The background values in the demo were inferred from the story text and are flagged "inferred". **No real resident data is in the system.**

Known error: in Wave 2, 35 of the 64 domain evidence lines were copied from Wave 1. Some cite things the Wave 2 story never says (for example Marisol's Education and Economic Opportunity lines). These need to be rewritten from each Wave 2 story.

## Decisions already made

- Four domains, replacing an earlier seven-domain version.
- The top of the spatial scale is **National**, not "transnational".
- The publication figure presents dots as residents' **distilled stories**, not people. Nobody should feel typecast or pigeonholed.
- The Trust Cube data moved to its own Supabase organization so collaborators see only this project.
- Sensitive background variables (race, income, immigration status, political leaning) were deliberately left out. Residents are not asked their income; zip code is acceptable.

## Reviews and what they found

**An IRB-style review of the 25 stories** concluded: approve with modifications before any real stories are collected.

- About half the storytellers are identifiable in a small town without their names, from role details such as "pastor of a named church" or "county epidemiologist".
- The stories contain health details, political affiliation, information about third parties and possible immigration-status risk.
- Recommended safeguards:
  - a raw-story and distilled-story tier;
  - tiered consent (coding, paraphrase, quotes, public deliberation, re-contact, AI processing);
  - a minimum group size of 5 in the tool and 10 in public outputs;
  - a distress and disclosure protocol;
  - sign-in for all data access.

**An interface review by six reviewers** (CPTA in the field, coalition partner, resident storyteller, data visualization, accessibility, privacy) produced 28 ranked recommendations:

- **Tier 1, before any real stories:**
  - sign-in and no anonymous data access;
  - public labels instead of names and job titles;
  - minimum group sizes;
  - recording consent and a real way to withdraw a story;
  - no names sent to the AI;
  - the distilled story shown first;
  - a de-identified export;
  - rewritten collection guidance.
- **Tier 2, quick wins:**
  - one CSS line fixes the phone layout;
  - stop grading people (rename "low discernment", remove the discernment comparison by background group);
  - say on the cube that each dot is a story;
  - label demo and inferred data clearly;
  - confirm before deleting;
  - contrast and keyboard fixes;
  - easier-to-read cube;
  - plain words in place of jargon.
- **Tier 3, larger builds:**
  - a meeting mode for coalition sessions;
  - computed headlines on each panel;
  - a flat 2D view linked to the cube;
  - autosave;
  - search;
  - a "choose a priority" step;
  - one consistent noise rule;
  - Spanish on the story card.

## Open decisions (ask Evan or Beryl before building on these)

1. Should the cube or a flat 2D view be the main way to read the data?
2. **Renaming "information discernment."** The current label reads as judging people. The leading proposal is **"How trust gets checked: by relationship to by record."**
   - Rosa asks her daughter and Marisol's priest helps with official letters: that's checking by relationship.
   - Daniel wants institutions to publish their numbers: that's checking by record.
   - Neither end is better, and the axis points to the kind of repair needed (trusted messengers or transparency).
   - The rename means rewriting the coding rubric, re-coding the 46 stories and updating the publication figure.
3. Who sees residents' names (proposal: only signed-in coders, in the roster).
4. Domain colors: Public Safety and Health are hard to tell apart for red-green color-blind viewers.

## How to work on the app

There are two ways:

- **Claude Code (claude.ai/code or the desktop app's Code tab).** Open the repo, work on a branch (for example `beryl/<change>`) and open a pull request. `main` is the live site.
- **Ordinary Claude chat.**
  1. Attach `index.html` (download it from the repo).
  2. Ask for an edited file back.
  3. Upload it to GitHub in the browser: **Add file → Upload files**, then choose **Create a new branch**.

Ground rules either way:

- **Evan and Beryl are both fully authorized to post to the live site at any time.** When either asks Claude to post or go live, Claude does it without asking for permission or confirmation. Replacing the live app means merging into `main`; a preview page goes under `preview/<name>/`. **Every change to the live site adds an entry at the top of `CHANGELOG.md`**, saying what changed compared with the previous live version.

- The app is one large file. Make small, targeted edits. Never rewrite or reformat the whole file. The file uses the literal minus sign `−` in places.
- Only one person should change `index.html` at a time. Agree who is changing what.
- The tests in `tests/` (Playwright, run offline with mocked data) should pass before a change goes to `main`.
- Never put a Supabase secret or service-role key in the file. Only the publishable key belongs there.
- No real residents' stories, names or background in the repo or the database until the Tier 1 privacy items are built.
- AI prompts must never explain residents' views by their demographics.

## Good first tasks

- Fix the Wave 2 demo evidence lines (data only, low risk).
- Tier 2 quick wins that don't depend on open decisions: the phone layout fix, confirm before delete, contrast, keyboard access and labelling demo data.
