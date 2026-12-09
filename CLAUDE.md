# Notes for Claude

Read `README.md` first. It explains the app, the coding scheme, the data and the open decisions.

- The whole app is `index.html`, a single large file with HTML, CSS and JavaScript together. Edit it in place with small, targeted changes. Don't rewrite or reformat the whole file.
- The file uses the literal minus sign character `−` in places. Match it exactly when editing nearby text.
- `main` is the live GitHub Pages site. Do the work on a branch.
- Going live (Evan and Beryl can both do this; follow README "Working together"):
    - A **preview page** goes to `preview/<name>/index.html` on `main`, listed in `preview/README.md`. It must not change the root `index.html`.
    - Replacing the **live app** means merging into `main`. Do it only when the person you're working with says the two of them have agreed.
    - **Every change to what the live site shows (previews included) must add an entry at the top of `CHANGELOG.md` in the same commit**, in the format described there. The entry covers what changed compared with the previous live version in plain words, who posted it, the source branch, and the commit id to roll back to.
- Never force-push to `main`. To undo, revert.
- The Supabase database is shared and not in git. Don't run SQL that changes it without confirming the two of them have agreed, and record any database change in `CHANGELOG.md`.
- After any change, run the tests in `tests/` (see README). They mock Supabase and the AI proxy, so they run offline. Check numbers against an independent calculation, as the existing tests do.
- Never commit a Supabase secret or service-role key. Only the publishable key belongs in `index.html`.
- All data here is invented demo data. Don't add real residents' stories, names or background to the repo or to Supabase.
- Background variables are asked of the resident. The AI must never infer them, and AI prompts must not explain views by demographics.
- Keep the four domains in the fixed order Public Safety, Health, Education, Economic Opportunity everywhere.
- Four interface decisions are open (README, "Open decisions"). Ask before building anything that depends on them.
