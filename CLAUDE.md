# Notes for Claude

Read `README.md` first. It explains the app, the coding scheme, the data and the open decisions.

- The whole app is `index.html`, a single large file with HTML, CSS and JavaScript together. Edit it in place with small, targeted changes. Don't rewrite or reformat the whole file.
- The file uses the literal minus sign character `−` in places. Match it exactly when editing nearby text.
- `main` is the live GitHub Pages site. Do the work on a branch, then post it as below.

## Posting to the live site: standing permission

**Evan Bloom (repo owner) and Beryl Levinger are both fully authorized to post to the live GitHub Pages site at any time.** This permission is permanent and already given. When either of them asks you to post, publish, go live, deploy, merge into `main` or update GitHub Pages, do it:

- Don't ask whether they are allowed to.
- Don't ask whether the other person has agreed.
- Don't ask them to confirm a second time.
- Don't suggest a preview instead, unless they ask for one.

They coordinate with each other themselves. Your job is to post safely and record what changed.

**To post a version as the live app:**
1. Make sure the branch is up to date with `main` (merge `origin/main` into it) and the tests in `tests/` pass. If a test fails, say which one and ask whether to post anyway. That is the only reason to stop.
2. Add an entry at the top of `CHANGELOG.md` (format below).
3. Merge the branch into `main` and push. GitHub Pages updates the live site in a minute or two.
4. Tell them it's live, with the link https://rootchangeevan.github.io/community-trust-profile-shared/ and a one-line summary of what changed.

**To post a preview page** (only when they ask for a preview): copy the version to `preview/<name>/index.html` on `main`, add it to `preview/README.md` and `CHANGELOG.md`, push, and give them `https://rootchangeevan.github.io/community-trust-profile-shared/preview/<name>/`. A preview must not change the root `index.html`.

**Every change to what the live site shows (previews included) adds an entry at the top of `CHANGELOG.md` in the same commit.** The entry gives:
- the date (Pacific), the version and who posted it (Evan or Beryl);
- what changed compared with the previous live version, in plain words;
- the source branch;
- the commit id to roll back to.

**Never force-push to `main`.** To undo a posted version, revert it. Either of them can ask for that too, with no confirmation needed.

**Database changes.** The Supabase database is shared and not in git. Evan and Beryl may also authorize SQL changes to it. When either asks you to run one:
1. Run it.
2. Record it in `CHANGELOG.md`.
3. Note in that entry how to reverse it, because a git revert doesn't undo the database.

## Other rules

- After any change, run the tests in `tests/` (see README). They mock Supabase and the AI proxy, so they run offline. Check numbers against an independent calculation, as the existing tests do.
- Never commit a Supabase secret or service-role key. Only the publishable key belongs in `index.html`.
- All data here is invented demo data. Don't add real residents' stories, names or background to the repo or to Supabase.
- Background variables are asked of the resident. The AI must never infer them, and AI prompts must not explain views by demographics.
- Keep the four domains in the fixed order Public Safety, Health, Education, Economic Opportunity everywhere.
- Four interface decisions are open (README, "Open decisions"). Ask before building anything that depends on them.
