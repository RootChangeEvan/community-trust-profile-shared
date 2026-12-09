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
