# Live site changelog

Every time the live site changes, add an entry at the **top** of this file, in the same commit as the change. The live site is https://rootchangeevan.github.io/community-trust-profile-shared/ and anything under `preview/`.

Each entry says:

- **Date** (Pacific time), **version** and **who posted it** (Evan or Beryl).
- **What changed compared with the previous live version.** Use plain words, from the user's point of view: what looks or works differently, what was added or removed, any change to the data or the Supabase database.
- **Source:** the branch or pull request it came from.
- **To roll back:** the commit id of the previous live version.

Changes to preview pages get a short entry too, but mark them "preview only — live app unchanged".

---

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
