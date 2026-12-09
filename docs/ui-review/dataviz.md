# Data visualization review: Community Trust Profile rev9

Reviewer role: data visualization specialist. Evidence comes from screenshots 03-19 and my own Playwright measurements (scripts and images in `/home/claude/uxreview/work_dataviz/`: `measure.py`, `tags.py`, `slope.py`, `cube_front_w1.png`, `cube_side_w1.png`, `cube_default_w1.png`, `change_health.png`). Note: the default load picks the first wave in the dropdown, which is Wave 2 (21 stories). So screenshots 03-17 show Wave 2. I ran my cube measurements on both waves.

## 1. Verdict

The 2D charts are mostly honest and some are strong. The Fault Lines dot strips, the mechanism matrix and the two-view Change Over Time design (whole community plus returning residents, with a stated noise rule) show careful thinking about small samples. The 3D cube is the weak point. Its Z axis repeats what color already shows, because each compartment is a domain and each dot is colored by its domain. The cost is real. At any angle other than straight on, a dot's position on screen mixes spatial scope, discernment and domain, so you cannot read a value without rotating. The markers are flat discs, so they disappear when you turn the cube to see the compartments side-on. And 13 of 25 Wave 1 dots overlap another dot at the default angle. Across panels, the uncertainty rules are uneven. Domain changes get a "likely real / within noise" test, but mechanism changes, the "repaired for 6 of 16" headline, the spread headline and the group-versus-everyone rows get no test at all. Color meaning also drifts: red is used for Public Safety, broken, low trust, fell, and Wave 2. My recommendation is to make a 2D X-Y view the default reading surface, linked to the cube. Apply one noise rule everywhere a difference is shown. Keep red and teal for valence only.

## 2. Findings

### DV-1 The cube's Z axis repeats color, and the projection mixes up the axes
- Severity: major
- Where: Community Trust Map, `section.cube-panel`, shots 03, 16, 21, 24. `renderCubeMarkers()` around line 1312, `domainZ()` line 1172, default `rotX=-20, rotY=35` line 1260.
- Problem: Z is "focus domain, four non-ordinal compartments", and every marker is filled with its domain color. So Z adds no information that color doesn't already give. What 3D adds is projection: at the default angle, a dot's horizontal screen position is a mix of spatial scope and compartment depth. Two residents with the same spatial scope but different domains appear at different horizontal positions. A CPTA cannot answer "who is hyper-local and low-discernment?" from the default view, which is the question the axes exist for. Rotated to straight-on (`rotX=0, rotY=0`, `cube_front_w1.png`), the same data reads at once as a clean X-Y scatter. Placing categories along a spatial axis also suggests an order (Public Safety at the back, Economic Opportunity at the front) that the caption itself says does not exist. Wave 1 puts 13 of 25 dots in the front Economic Opportunity slab, so that compartment visually dominates.
- Recommendation: make a linked 2D view the primary reading surface:
  - **Main view:** an X-Y scatter. X = spatial scope 0-100 with band ticks at 20/45/65 (Hyper-local / Local-county / Regional / National, from `spatialLabel()`). Y = discernment 0-100 with band ticks at 30/70 (Low / Mixed / High, from `infoLabel()`). Dot fill = focus domain, with a white 1.5px stroke.
  - **Faceted view:** a 4-panel small-multiple version of the same scatter, one panel per domain in fixed order. Each panel shows that domain's dots in color over gray "ghost" dots for everyone else, so you can still compare.
  - **Color-by switch** on the scatter: focus domain | trust in [domain] (rust ≤40 / gray / teal ≥60, the Fault Lines cuts) | [mechanism] broken / earned / not evident. This is what shows fault lines spatially. For example, the Public Safety divide reports discernment 44 vs 69 and scope 22 vs 51, and colored dots would show that as two clusters.
  - **Keep 3D for:** the orientation and "signature shape" moment (opening a workshop, a report cover, the CPTA brand metaphor), as a toggle ("3D view") that opens front-on. Add "Front / Side / Top" preset buttons so any rotation lands on a readable 2D projection.
- Effort: large for the facets and color-by switch. Small for a front-on default and preset buttons.

### DV-2 Markers are flat discs that vanish when the cube is turned side-on, and the depth cue is weak
- Severity: major
- Where: `.marker` CSS around line 271. Each marker is only `translateZ(z)` and is never turned to face the viewer.
- Problem: at side view (`rotY=90`, the only angle where the four compartments separate cleanly), I measured marker widths of 0.4-1.6 px. The dots are edge-on slivers (`cube_side_w1.png`). So the instruction "rotate the cube to inspect" fails exactly where rotation should pay off. At the default angle, perspective changes marker size only from 13.9 to 16.3 px (about 15%), which is too little to judge depth. The glow (`box-shadow ... currentColor`) and 0.82 opacity, behind translucent slab fills, also wash out the domain colors.
- Recommendation: billboard the markers. Append `rotateY(${-rotY}deg) rotateX(${-rotX}deg)` after `translateZ` in each marker's transform, and update it in `applyRotation()`. Drop the colored glow and use full opacity with a 1.5px light stroke. If 3D stays, add a depth cue that doesn't depend on color, such as fading dots in back compartments to 60% opacity.
- Effort: small.

### DV-3 Measured overlap: about half the dots touch another, and two axis labels sit on top of data
- Severity: major
- Where: cube, shots 03 and 21. `.axis-tag` placement lines 1021-1024.
- Problem: measured with marker bounding boxes, counting a pair as overlapping when centers are closer than the sum of the two radii, and as heavy when closer than half that sum.

  | View | Wave 1 (n=25) | Wave 2 (n=21) |
  |---|---|---|
  | Default -20/35 | 7 pairs, 13 dots touching another, 2 more than 50% covered | 4 pairs, 7 touching, 0 |
  | Front X-Y | 6 pairs, 9 touching, 4 more than 50% covered | 7 pairs, 9 touching, 2 |
  | Mirror -20/-35 | 10 pairs, 11 touching, 6 more than 50% covered | 3 pairs, 6 touching, 0 |

  Because scores move in 5-point steps, exact ties happen in the data: Wave 1 has two (x, y, domain) ties, at (50, 85, Economic Opportunity) and (35, 70, Education). The ±6.5px hash jitter (`jitter()`, line 1305) hides that these are two people. The HYPER-LOCAL tag overlaps 4 markers and HIGH DISCERNMENT overlaps 3. Both are placed in the middle of the front face (`translate3d(-40px,181px,176px)`), not on an edge. With 25-40 stories per wave this will get worse.
- Recommendation:
  - Shrink markers from 18 to 12 px.
  - Replace random jitter with deterministic stacking: draw exact ties as one dot with a small count badge ("2"), and offset them in a small ring.
  - Move the axis tags outside the cube's edges, beside the band ticks.
  - Keep the existing `storyStacked` logic (line 1287), which lists other residents under the click point. It is the right fallback.
- Effort: small to medium.

### DV-4 The axes have no scale; the band labels exist in code but are not drawn
- Severity: minor
- Where: cube grid (`.face`, `background-size:34px` = 10 units). Axis key lines 1013-1016. Story card shot 14 shows "15 · Hyper-local", "35 · Mixed".
- Problem: the grid lines are unlabeled, and the axes show only their end words (hyper-local / national, low / high discernment). The story card uses five spatial and three discernment bands ("Mixed" at 35), but the map never shows where those bands start and end. The reader can't relate a dot to a band or to the numbers quoted in Fault Lines ("discernment averages 44 vs 69").
- Recommendation: in the 2D views (and on the cube's front edges), draw band boundaries as light lines at the `spatialLabel` and `infoLabel` cut-points, with band names centered between them. Draw a 0/50/100 numeric tick at each end and the middle.
- Effort: small.

### DV-5 Color: weak domain swatches, color-blind confusions, and red with five meanings
- Severity: major
- Where: `--c-*` tokens lines 24-27, `--rust` line 18, `--teal` line 19, `--brass` line 16. Page background `#17364f`.
- Problem:
  - **Contrast:** Public Safety `#A6432F` and Health `#3F6E5B` reach only 2.07:1 and 2.14:1 against the page background, below the 3:1 WCAG guideline for graphical objects. This affects the legend dots, the slab-label dots and the roster and story-list edge bars, which have no stroke. The cube markers pass only because of their white border.
  - **Color-blind simulation** (CIELAB ΔE; below about 20 is hard to tell apart on small marks): deuteranopia makes Public Safety vs Economic Opportunity ΔE 19. Protanopia makes Public Safety vs Health ΔE 18.
  - **Center marker:** the community-center brass `#FFB500` is a lighter tone of the same gold hue as Economic Opportunity `#B8863F` (ΔE 42). It is placed inside a compartment, where gold sits on gold.
  - **Red overload:** red means Public Safety (brick), broken mechanism (matrix, shot 05), low-trust side (Fault Lines dots, shot 06), "fell 10+" (slope chart, shot 19), and "Wave 2" (mechanism change bars, `.mbar .b` line 762). Teal means both "earned" and "rose", and also "+19 pts" of breakage in Background (see DV-9).
- Recommendation:
  - Reserve rust and teal for valence only (worse / better, broken / earned).
  - Pick four domain hues that are not red or green and are equally light. For example blue `#6C8EDB` (Education), purple `#B07CC6` (Public Safety), ochre `#D19A3E` (Economic Opportunity), cyan-gray `#5FA8B8` (Health). Check them with a CVD simulator, aiming for ΔE ≥ 25.
  - Always pair color with the domain's text label or initial (PS / H / E / EO) in legends and in the 2D facets.
  - Show waves as hollow (earlier) vs filled (later) in neutral tones, never as red.
  - Make the community center a crosshair, not a gold dot (DV-6).
- Effort: small (CSS tokens) plus checking.

### DV-6 The "community center" mixes computed means with an AI choice
- Severity: minor
- Where: `renderCubeMarkers()` lines 1331-1345, `centroid` set at line 3449. Legend at line 1036 lists "Community center" even before one exists (shots 03, 16).
- Problem: X and Y are the means of spatial scope and discernment, but Z is the compartment the synthesis chose (`result.focus_domain`), and field validation can move it (line 3248). Drawn as a large dot among residents, it looks like a computed location in all three dimensions. With skewed data (13 of 25 Economic Opportunity), the mean point can also sit in empty space.
- Recommendation: in the 2D views, draw the center as dashed crosshair lines at the mean spatial scope and mean discernment, labeled "community average". State the chosen focus domain as text, not position. Hide the legend entry until a center exists.
- Effort: small.

### DV-7 Trust by Domain: the range bar shows extremes and hides shape; the divergence label never changes
- Severity: major
- Where: Trust by Domain, shot 04. `combinedDomainGraphic()` around line 2187. `divergenceBand()` line 1744 (SD 8-18 = "moderate").
- Problem: the band is min-to-max, so two extreme residents set its width. Health and Education both show 25-80 although their SDs differ (12.7 vs 15.6). All four domains read "moderate divergence", so the label gives no information in this dataset. The chart also hides the most important shape. Economic Opportunity is skewed low (11 residents at 40 or below vs 4 at 60 or above in the Fault Lines strip, shot 06), but its bar (15-80, mean 40) looks like a broad, even spread. The note's "narrow band = agreement" holds only if there are no outliers.
- Recommendation: replace each range bar with a stacked dot plot. Use one dot per evidenced resident, stacked vertically at its 5-point score and filled with the domain color. Draw the mean as a white tick and the IQR as a thin band behind the dots. Add dashed lines at 40 and 60, as in Fault Lines, and label the counts at each end ("11 ≤40 · 4 ≥60"). Use one shared 0-100 axis for all four rows, with ticks at 0/25/50/75/100. Then the dispersion panel and the Fault Lines strips use the same visual language, and could share one component.
- Effort: medium.

### DV-8 Fault Lines strips: tied scores pile up, there is no domain key, and claims rest on n=2
- Severity: major
- Where: Fault Lines, shot 06. `faultCardHtml()` around line 2070 (12px dots, jitter of ±1.2 score units and ±3px), `describeSeparators()` around line 1881 (`|d| >= 0.4`, sides of only 2 allowed), `pick()` line 2111 (sorted by strength).
- Problem:
  - Scores sit on a 5-point grid, so several residents often share a value. A 12px dot is about 1.4 units wide, and the ±1.2-unit / ±3px jitter makes clumps you cannot count. The Public Safety high cluster around 65-70 and the Economic Opportunity low cluster around 20-25 show "several" dots, not how many.
  - The cards have no domain color swatch and are ordered by strength (Public Safety, Economic Opportunity, Education), while every other panel uses the fixed order Public Safety, Health, Education, Economic Opportunity.
  - Separator sentences fire on tiny sides, for example "Candor broken for 2 of 2 on the low-trust side vs 4 of 13" (Education, low side n=2). The counts are shown, which is honest, but the sentence carries the same weight as one based on 6 vs 9.
  - Experience divides (Candor, Accountability, Voice) have no graphic at all.
- Recommendation:
  - Draw the strip as a Wilkinson stacked dot plot (identical scores stack upward). Use 10px dots, strip height up to about 60px, and keep the rust / gray / teal fill.
  - Add the domain swatch to each card title. Keep cards in canonical domain order and show strength as a small rank badge ("strongest divide").
  - Only state a separator when each side has at least 3 residents. Otherwise append "(only 2 residents; a lead, not a pattern)".
  - For mechanism divides, add a mini X-Y scatter (scope × discernment) with broken residents in rust and earned residents in teal. That is the linked view DV-1 asks for.
- Effort: medium.

### DV-9 Group compared with everyone: the group is part of "everyone", there's no noise test, and the colors are reversed for breakage
- Severity: major
- Where: Explore by Background, shots 15 and 17. `cmpRow()` around line 1522, `.bgx-cmp .v.up/.down` line 862, small-group warning line 1534.
- Problem:
  - "Everyone" (`subsetStats(profiles)`) includes the group itself, which shrinks every difference toward zero. With 7 of 21 in the group, a true gap of 24 points shows as about 16.
  - The difference is colored green or red whenever |d| ≥ 5, whatever the group size. In shot 15 (n=7), "Candor broken 57% (+19 pts)" and "Fairness broken 86% (+24 pts)" appear in teal-green, the "better" color, although more breakage is worse.
  - No row shows its own n. Domain means use only evidenced stories, so a row can rest on fewer stories than the "7" in the header.
  - The small-group warning appears only below 5 stories (shot 17, n=4). At n=7 (shot 15) the summary states "16 points lower than everyone" with no caution. Yet the Change Over Time panel uses a 2×SE rule.
  - The track has no tick marks, and trust domains, discernment, scope and percentages share one unlabeled 0-100 track.
- Recommendation:
  - Compare the group with **the rest of the roster** (not the whole).
  - Per row, show: group dot (domain color), rest-of-roster tick, a thin ±2SE whisker on the group dot, the row n ("n=6"), and a "within noise" / "likely different" tag using the same `sig()` rule as Change Over Time (`|d| ≥ 5` and `> 2·SE`). For mechanism shares, use the SE of a difference in proportions.
  - Color the difference text by valence: for "broken" rows, higher = rust; for trust rows, higher = teal.
  - Draw a light 0/50/100 axis under each block. Put discernment and scope in their own small block labeled "not trust scores".
- Effort: medium.

### DV-10 Change Over Time, whole-community dumbbells: the chart shows ranges, but the verdict uses SE
- Severity: major
- Where: shots 18-19. `dumbbellSvg()` around line 3080, `commShift()` around line 2990.
- Problem:
  - Each row shows two min-max ranges and two means. The "likely real / within noise" verdict comes from the standard error, which is not drawn, so the reader can't see why +5.6 (Education) is noise. The wide ranges also make every shift look tiny.
  - Axis labels 0/25/50/75/100 repeat under all six rows.
  - For the two non-domain rows (Information discernment, Spatial scope), the Wave 2 dot is light gray (`#c9cfe3`), nearly the same as the hollow Wave 1 dot.
  - The same measure gets two different estimates in different places with no explanation. Health is "+4.6 within noise" in the community row but "+5 likely real" in the panel headline. The "What changed" list then shows both in neighboring bullets.
- Recommendation: add or replace with a **change-estimate chart**:
  - One row per measure, in fixed order: four domains, then a divider, then the two axes.
  - X = change in points from -30 to +30, with a shaded ±5 "below the noise floor" band and a zero line.
  - Two marks per row: hollow circle = whole community Δ with ±2SE whisker; filled circle in the domain color = returning-panel mean Δ with ±2SE whisker.
  - Right-hand text: "+4.6 / +5.0 · panel likely real".
  - This shows both estimates and the rule in one view. Keep the level dumbbell as a secondary "where each wave sits" view, with one shared axis at the top.
- Effort: medium.

### DV-11 Returning-residents slope chart: flat lines overplot, and the Health "likely real" rests on 4 people
- Severity: minor
- Where: `slopeSvg()` around line 3120. Shot 19 and my `change_health.png`.
- Problem:
  - Lines that share both endpoints are offset by only 2.2 px, with 1.2-2.2px strokes, so they read as one thicker line. In shot 19, Rosa and Tom (both 35 → 25) look like a single heavy line.
  - In Health, 11 of 16 residents did not change at all, and those flat gray lines stack.
  - The per-resident Health deltas are 11×0, +5, +10, +20, +20, +25. The +5 mean flagged "likely real" comes from four people, and the +5 resident is drawn gray, as "held steady". A sign count (5 up, 0 down) is a fairer summary at this n than a mean with SE on a lumpy 5-step scale.
  - Teal / red here mean rose / fell, the third meaning for those colors.
- Recommendation:
  - Add a companion **per-resident change strip**: x = Δ from -30 to +30, one dot per resident stacked at its value, colored rust (≤-10), gray (-5 to +5), teal (≥+10), with names on hover. Label it "11 unchanged · 1 +5 · 4 rose 10+ · 0 fell".
  - Where lines coincide, draw one line with stroke width scaled to the count and a "×2" label at the right end.
  - Put the up / steady / down counts before the mean in the headline, and add "sign: 5 up, 0 down".
- Effort: medium.

### DV-12 Mechanism change table: bars scaled to the largest value and no noise test on shares or repairs
- Severity: major
- Where: shots 18-19, "Trust mechanisms" table. `renderChange()` around line 3110 (`width = share/maxShare`), headlines in `computeChange()` around line 3030.
- Problem:
  - Bar lengths are scaled to the largest share (Fairness 68% fills the whole bar), while Background and the matrix footers use 0-100%. The same percentage looks different from panel to panel.
  - Broken-share changes get no noise flag, although they come from different samples (25 vs 21). By a two-proportion SE, Care 44% → 14% is about 2.4 SE (would pass the tool's rule), but Candor 60% → 38% is about 1.5 SE (would not). Both are shown the same way.
  - The headline "Candor was repaired for 6 of 16 returning residents" sits among SE-tested headlines with no test. With 6 repaired and 2 newly broken, a sign test gives p ≈ 0.29.
  - The "spread 18 → 13" headline uses `|ΔSD| ≥ 5` with no test either. The SE of an SD at n of about 20 is about 3 points.
  - Wave 2 is drawn in rust, which reads as "broken".
- Recommendation:
  - Redraw as a dot pair on a fixed 0-100% axis: hollow gray = earlier wave, filled neutral = later wave, with a thin connector, the counts ("15/25 → 8/21"), and a noise tag from a two-proportion test (|Δ| ≥ 10 pts and > 2·SE).
  - For returning residents, show repaired vs newly broken as a small diverging bar (newly broken to the left in rust, repaired to the right in teal) with net = repaired − newly broken. Tag it "likely real" only if a sign test on repaired vs newly broken would pass (for example net ≥ 4 with no more than 1 newly broken at n≈16). Otherwise mark it "within noise".
  - Give the repair and spread headlines the same tag as the other headlines.
- Effort: medium.

### DV-13 Trust Mechanisms matrix: good structure, but the summary row is hard to read
- Severity: minor
- Where: shot 05. `renderMechanismMatrix()` around line 2018. Footer "13↓ 2↑" in 11px mono.
- Problem: the matrix reads well, and the pivotal ring and pivotal-first sorting make it scannable. But the column totals that the "Most often broken" callout depends on are tiny arrows in small text, and you can't compare across columns at a glance. Broken-and-earned cells (diagonal split) aren't counted separately in the footer.
- Recommendation: add a column-head summary chart. Above each mechanism column, draw a small diverging bar from a shared zero: broken count to the left in rust, earned count to the right in teal, on the same scale for all six, with the number at each end. Show "both" as a hatched segment. Keep the cell matrix underneath.
- Effort: small to medium.

### DV-14 Charts don't say which wave they show
- Severity: minor
- Where: cube, Trust by Domain, Mechanisms, Fault Lines, Background headers (shots 03-17).
- Problem: the default load picks the first dropdown option, Wave 2 (21 stories). None of these panels states the wave or n in its header. The only place it appears is the story card ("Wave 2 (illustrative) · 1 of 21", shot 14). A CPTA comparing a printout with a colleague's could be looking at different waves without knowing it.
- Recommendation: add a one-line data label under each panel title, for example "Carmel · Wave 2 (illustrative) · 21 stories · 21 coded". Make it part of print and export.
- Effort: small.

## 3. Keep

1. **Fault Lines strips with the 40 / 60 cut zones and named residents on each side** (shot 06). They show the distribution, not just a mean, link the numbers to people, and give counts. Make this the shared visual language for Trust by Domain as well (DV-7).
2. **The two-view Change Over Time design and its plain noise rule** (shots 18-19). It separates "who was asked" effects (whole community) from real movement (returning panel), the 10-point individual move threshold matches the 5-step coding, and the "within noise" tags plus the closing "how to read this" note are honest. Extend the same rule to every comparison (DV-9, DV-12).
3. **The mechanism matrix with the pivotal-mechanism ring, sorted by pivotal mechanism** (shot 05). It is a compact, complete, per-resident view that makes the "most often broken" and "cuts across domains" callouts checkable.
