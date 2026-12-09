# Notes for Claude

Read `README.md` first. It explains the app, the coding scheme, the data and the open decisions.

- The whole app is `index.html`, a single large file with HTML, CSS and JavaScript together. Edit it in place with small, targeted changes. Don't rewrite or reformat the whole file.
- The file uses the literal minus sign character `−` in places. Match it exactly when editing nearby text.
- `main` is the live GitHub Pages site. Work on a branch and open a pull request.
- After any change, run the tests in `tests/` (see README). They mock Supabase and the AI proxy, so they run offline. Check numbers against an independent calculation, as the existing tests do.
- Never commit a Supabase secret or service-role key. Only the publishable key belongs in `index.html`.
- All data here is invented demo data. Don't add real residents' stories, names or background to the repo or to Supabase.
- Background variables are asked of the resident. The AI must never infer them, and AI prompts must not explain views by demographics.
- Keep the four domains in the fixed order Public Safety, Health, Education, Economic Opportunity everywhere.
- Four interface decisions are open (README, "Open decisions"). Ask before building anything that depends on them.
