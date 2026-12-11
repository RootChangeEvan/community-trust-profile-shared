"""Dec 10 2026: the eight interviewer questions, the connectedness Y-axis, and the Alder Bend demo (40 stories).
Usage: python3 tests/test12.py index.html data/demo40_coded.json [outdir]"""
import json, sys, re, os
from collections import Counter
from playwright.sync_api import sync_playwright
page, coded = os.path.abspath(sys.argv[1]), sys.argv[2]
outdir = sys.argv[3] if len(sys.argv) > 3 else None
d = json.load(open(coded)); P = d['profiles']; n = len(P)
CW1, CW2 = '33a4e6c0-68d0-43ac-9b87-32f95a66b17a', 'bd232da7-4b65-46d6-9791-bc7bc1f5a172'
wave = lambda i, num, lab, cnt: {"id": i, "wave_number": num, "label": lab, "notes": None, "schema_version": d['schema'], "centroid": d['centroid'], "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": cnt}]}
carmel = {"id": "c1", "name": "Carmel", "description": "Demo", "is_demo": True, "ctp_waves": [wave(CW1, 1, 'Wave 1', 25), wave(CW2, 2, 'Wave 2 (illustrative)', 21)]}
legacy = {"id": "c3", "name": "Old answers demo", "description": "x", "is_demo": True, "ctp_waves": [wave("legacy", 1, 'Old', 1)]}
alder = {"id": "c2", "name": "Alder Bend", "description": "Invented demo", "is_demo": True, "ctp_waves": [wave("ab1", 1, 'Wave 1 (demo)', n)]}
rows = [{"profile_key": p['id'], "sort_order": i, "panel_code": p['panelCode'], "name": p['name'], "description": p['desc'], "focus_domain": p['focusDomain'],
         "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'], "domain_scores": p['domainScores'],
         "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'], "trust_story": p['trustStory'],
         "repair_condition": p['repairCondition'], "human_review": p['humanReview'], "background": p['background'], "background_source": "reported"} for i, p in enumerate(P)]
# an old Carmel-style row, to check older answers carry over
legacy_row = dict(rows[0], profile_key='old1', name='Old answers', background={"gender": "nonbinary", "language": "Vietnamese", "work": "gig", "education": "graduate_degree", "embeddedness": "few_ties", "age_band": "65_plus"})
fails, asked, errs = [], [], []
def check(name, ok, got=''):
    print(('PASS ' if ok else 'FAIL ') + name, got if not ok or got else ''); ok or fails.append(name)
EXPECT = [
  ('Age', ['18–29', '30–44', '45–64', '65+']),
  ('Gender', ['Man', 'Woman', 'Other']),
  ('Years in the community', ['Under 5', '5–14', '15+']),
  ('Main income source', ['Salaried employment', 'Hourly or gig work', 'Self-employed', 'Looking for work', 'Student', 'Retiree', 'Other']),
  ('Language spoken at home', ['English', 'Spanish', 'Other']),
  ('Children at home', ['Yes', 'No']),
  ('Education', ['High school or less', 'Some college', 'Bachelor’s degree or more']),
  ('Community connectedness', ['Deeply connected', 'Moderately connected', 'Lightly connected', 'Isolated'])]
KEYS = ['age_band', 'gender', 'years_here', 'work', 'language', 'children_home', 'education', 'connectedness']
VALS = {'age_band': ['18_29', '30_44', '45_64', '65_plus'], 'gender': ['man', 'woman', 'other'], 'years_here': ['under_5', '5_14', '15_plus'],
        'work': ['salaried', 'hourly_gig', 'self_employed', 'looking', 'student', 'retired', 'other'], 'language': ['english', 'spanish', 'other'],
        'children_home': ['yes', 'no'], 'education': ['hs_or_less', 'some_college', 'ba_plus'],
        'connectedness': ['deeply_connected', 'moderately_connected', 'lightly_connected', 'isolated']}
mean = lambda a: sum(a) / len(a)
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 1000})
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda dl: dl.accept())
    pg.route('https://fonts.**', lambda r: r.abort()); pg.route('**/anthropic-proxy', lambda r: r.abort())
    def rest(r):
        u = r.request.url; asked.append(u)
        if 'ctp_communities' in u: body = [alder] if 'name=eq.Alder%20Bend' in u else [alder, carmel, legacy] if 'name=eq' not in u else []
        elif 'wave_id=eq.legacy' in u: body = [legacy_row]
        else: body = rows
        r.fulfill(status=200, content_type='application/json', body=json.dumps(body))
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', rest)
    pg.goto('file://' + page); pg.wait_for_timeout(800)
    check('opens with the 40 Alder Bend stories', pg.locator('.roster-row').count() == n, pg.locator('.roster-row').count())
    check('asks for Alder Bend by name', any('name=eq.Alder%20Bend' in u for u in asked))
    check('community name and demo label', pg.input_value('#community-name') == 'Alder Bend' and 'invented community' in pg.inner_text('#demo-note'))
    check('Y axis labels', pg.inner_text('#tag-y-hi') == 'DEEPLY CONNECTED' and pg.inner_text('#tag-y-lo') == 'ISOLATED')
    check('axis key names connectedness', 'Community connectedness' in pg.inner_text('.axis-key'))
    cards = pg.locator('.bgx-card h4').all_inner_texts()
    check('eight questions in Beryl\'s order', cards == [e[0] for e in EXPECT], cards)
    for (title, opts), key in zip(EXPECT, KEYS):
        card = pg.locator('.bgx-card', has=pg.locator('h4', has_text=re.compile('^' + re.escape(title) + '$')))
        chips = card.locator('.bgx-chip').evaluate_all("els => els.map(e => [e.firstChild.textContent.trim(), e.querySelector('small').textContent])")
        labels = [c[0] for c in chips]
        counts = [int(c[1]) for c in chips]
        expect_counts = [sum(1 for p in P if p['background'][key] == v) for v in VALS[key]] + [0]
        check(f'{title}: answers', labels == opts + ['Not stated'], labels)
        check(f'{title}: counts match Python', counts == expect_counts, (counts, expect_counts))
    check('connectedness card quotes the question', 'how many people in your community' in pg.locator('.bgx-note').inner_text())
    ent = pg.locator('#bg-entry-grid select[data-bg-new="connectedness"] option').all_text_contents()
    check('Add Profile form asks connectedness', ent == ['Not stated'] + EXPECT[7][1], ent)
    check('Add Profile form has exactly 8 questions', pg.locator('#bg-entry-grid select').count() == 8)
    # cube placement: deeply connected dots sit higher (smaller top) than isolated ones
    tops = {p['id']: float(pg.locator(f'#marker-layer .marker[data-pid="{p["id"]}"]').evaluate('e => parseFloat(e.style.top)')) for p in P}
    deep = [tops[p['id']] for p in P if p['background']['connectedness'] == 'deeply_connected']
    iso = [tops[p['id']] for p in P if p['background']['connectedness'] == 'isolated']
    check('cube: deeply connected above isolated', max(deep) < min(iso), (max(deep), min(iso)))
    check('cube: no hollow dots (all answers stated)', pg.locator('#marker-layer .marker.unplaced').count() == 0)
    # AND filter: Spanish at home and Under 5 years
    card = lambda t: pg.locator('.bgx-card', has=pg.locator('h4', has_text=re.compile('^' + re.escape(t) + '$')))
    card('Language spoken at home').locator('.bgx-chip', has_text='Spanish').click()
    card('Years in the community').locator('.bgx-chip', has_text='Under 5').click(); pg.wait_for_timeout(150)
    want = [p['name'] for p in P if p['background']['language'] == 'spanish' and p['background']['years_here'] == 'under_5']
    got = pg.locator('.bgx-story .nm').all_inner_texts()
    check('AND: Spanish + under 5 years', got == want, (got, want))
    check('AND: cube fades the rest', pg.locator('#marker-layer .marker.filtered-out').count() == n - len(want))
    check('small-group caution', pg.locator('.bgx-warn').count() == (1 if len(want) < 5 else 0))
    if outdir: pg.locator('#bgx-panel').screenshot(path=outdir + '/explore_and.png')
    pg.click('[data-bgx-mode="or"]'); pg.wait_for_timeout(150)
    wor = [p for p in P if p['background']['language'] == 'spanish' or p['background']['years_here'] == 'under_5']
    check('OR: Spanish or under 5 years', pg.locator('.bgx-story').count() == len(wor), (pg.locator('.bgx-story').count(), len(wor)))
    pg.click('#bgx-clear'); pg.wait_for_timeout(150)
    check('clear brings all back', pg.locator('#marker-layer .marker.filtered-out').count() == 0)
    # story card shows connectedness on Y
    iso1 = [p for p in P if p['background']['connectedness'] == 'isolated'][0]
    pg.locator(f'#marker-layer .marker[data-pid="{iso1["id"]}"]').click(force=True); pg.wait_for_timeout(300)
    place = pg.locator('.story-place').inner_text()
    check('story card: Connectedness (Y) Isolated', 'connectedness (y)' in place.lower() and 'Isolated' in place, place.replace('\n', ' | '))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    # rev11.5: choose X and Y axes
    # rev11.11: Trust by Domain reads each mean on Beryl's four-step scale (0-39, 40-49, 50-59, 60-100)
    def level(m): return 'high distrust' if m < 40 else 'moderate distrust' if m < 50 else 'moderate trust' if m < 60 else 'high trust'
    for key in ['public_safety', 'health', 'education', 'economic_opportunity']:
        vals = [p['domainScores'][key]['score'] for p in P if p['domainScores'][key].get('evidence_status') != 'insufficient']
        m = int(sum(vals) / len(vals) + 0.5) if vals else None  # JS Math.round
        summ = pg.locator('.combined-summary', has=pg.locator(f'[data-trust-level="{key}"]')).inner_text()
        shown = int(re.search(r'mean (\d+)', summ).group(1))
        check(f'rev11.11: {key} mean {shown} labelled {level(shown)}', shown == m and pg.inner_text(f'[data-trust-level="{key}"]') == level(shown), (summ, m))
    check('rev11.11: scale key shows the four steps in order', pg.locator('.trust-key span').all_inner_texts() == ['HIGH DISTRUST', 'MODERATE DISTRUST', 'MODERATE TRUST', 'HIGH TRUST'], pg.locator('.trust-key span').all_inner_texts())
    check('axes: default X age, Y connectedness', pg.input_value('#axis-x-select') == 'age_band' and pg.input_value('#axis-y-select') == 'connectedness')
    check('axes: four choices on each picker', pg.locator('#axis-x-select option').all_inner_texts() == ['Age', 'Years in the community', 'Education', 'Community connectedness'])
    check('axes: X labels youth/senior', pg.inner_text('#tag-x-lo') == 'YOUTH' and pg.inner_text('#tag-x-hi') == 'SENIOR')
    # rev11.14: on opening, the cube faces front (no side-to-side turn), so the X labels look level and centred on the Y axis
    bx1, bx2 = pg.locator('#tag-x-lo').bounding_box(), pg.locator('#tag-x-hi').bounding_box()
    by1, by2 = pg.locator('#tag-y-hi').bounding_box(), pg.locator('#tag-y-lo').bounding_box()
    cy = lambda b: b['y'] + b['height'] / 2; cx = lambda b: b['x'] + b['width'] / 2
    check('rev11.14: X labels level on screen', abs(cy(bx1) - cy(bx2)) <= 2, (cy(bx1), cy(bx2)))
    gap_l, gap_r = cx(by1) - (bx1['x'] + bx1['width']), bx2['x'] - cx(by1)
    check('rev11.14: X labels sit the same distance either side of the Y axis', abs(gap_l - gap_r) <= 4 and abs(cx(by1) - cx(by2)) <= 3, (gap_l, gap_r))
    check('rev11.14: X labels between the Y labels', cy(by1) < cy(bx1) < cy(by2))
    # rev11.10: X labels sit at the vertical midpoint of the Y axis (cube is 340 tall, so centre 170), one on each side
    def tagbox(i):
        return pg.evaluate(f"(() => {{ const e = document.getElementById('{i}'); const m = new DOMMatrix(getComputedStyle(e).transform); return [m.m41, m.m42, m.m43, e.offsetWidth, e.offsetHeight]; }})()")
    xl, xh = tagbox('tag-x-lo'), tagbox('tag-x-hi')
    check('rev11.10: X labels centred on the Y midpoint', abs(xl[1] + xl[4] / 2 - 170) <= 1 and abs(xh[1] + xh[4] / 2 - 170) <= 1, (xl, xh))
    check('rev11.10: X labels outside the left and right edges, same face as Y labels', xl[0] + xl[3] <= 0 and xh[0] >= 340 and xl[2] == xh[2] == tagbox('tag-y-hi')[2])
    def lefts_tops():
        return {p['id']: pg.locator(f'#marker-layer .marker[data-pid="{p["id"]}"]').evaluate('e => [parseFloat(e.style.left), parseFloat(e.style.top)]') for p in P}
    pg.select_option('#axis-x-select', 'education'); pg.wait_for_timeout(150)
    lt = lefts_tops()
    ed = lambda v: [lt[p['id']][0] for p in P if p['background']['education'] == v]
    check('axes: X = education places dots left to right', max(ed('hs_or_less')) < min(ed('some_college')) and max(ed('some_college')) < min(ed('ba_plus')), (len(ed('hs_or_less')), len(ed('some_college')), len(ed('ba_plus'))))
    check('axes: education tags', pg.inner_text('#tag-x-lo') == 'HIGH SCHOOL OR LESS' and pg.inner_text('#tag-x-hi') == 'BACHELOR’S DEGREE OR MORE', (pg.inner_text('#tag-x-lo'), pg.inner_text('#tag-x-hi')))
    check('axes: caption follows', 'education' in pg.inner_text('.cube-caption') and 'age' not in pg.inner_text('#cap-x'))
    pg.select_option('#axis-y-select', 'years_here'); pg.wait_for_timeout(150)
    lt = lefts_tops()
    yr = lambda v: [lt[p['id']][1] for p in P if p['background']['years_here'] == v]
    check('axes: Y = years puts long-term residents on top', max(yr('15_plus')) < min(yr('5_14')) and max(yr('5_14')) < min(yr('under_5')))
    check('axes: years tags', pg.inner_text('#tag-y-hi') == 'LONG-TERM RESIDENT' and pg.inner_text('#tag-y-lo') == 'RECENT ARRIVAL')
    pg.select_option('#axis-y-select', 'education'); pg.wait_for_timeout(150)
    check('axes: X and Y never the same (swap)', pg.input_value('#axis-y-select') == 'education' and pg.input_value('#axis-x-select') == 'years_here', (pg.input_value('#axis-x-select'), pg.input_value('#axis-y-select')))
    pg.locator(f'#marker-layer .marker[data-pid="{P[0]["id"]}"]').click(force=True); pg.wait_for_timeout(300)
    place = pg.locator('.story-place').inner_text()
    check('axes: story card follows', 'years in the community (x)' in place.lower() and 'education (y)' in place.lower(), place.replace('\n', ' | '))
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    if outdir: pg.locator('.cube-panel').first.screenshot(path=outdir + '/cube_years_education.png')
    # real mouse clicks (not forced) on every dot must open its story, for each axis choice
    def click_sweep():
        bad = []
        for i in range(pg.locator('#marker-layer .marker').count()):
            m = pg.locator('#marker-layer .marker').nth(i); m.scroll_into_view_if_needed(); bb = m.bounding_box()
            pg.mouse.click(bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2); pg.wait_for_timeout(100)
            if not pg.locator('#story-dialog').is_visible(): bad.append(i)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(60)
        return bad
    check('dots open their story on a real click (years x education)', click_sweep() == [])
    pg.reload(); pg.wait_for_timeout(800)
    check('rev11.9: every visit starts on the default axes', pg.input_value('#axis-x-select') == 'age_band' and pg.input_value('#axis-y-select') == 'connectedness' and pg.locator('#axis-reset').is_disabled())
    pg.select_option('#axis-x-select', 'years_here'); pg.select_option('#axis-y-select', 'education'); pg.wait_for_timeout(150)
    # rev11.16: each review value is labelled and explained
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    det = pg.locator('.roster-detail').first
    labs = det.locator('.rv-lab').all_inner_texts()
    check('rev11.16: every score row labelled', labs.count('TRUST (0–100)') == 4 and labs.count('EVIDENCE') == 4 and labs.count('CONFIDENCE') == 4, labs[:3])
    p0 = P[0]['domainScores']
    def lvl(m): return 'high distrust' if m < 40 else 'moderate distrust' if m < 50 else 'moderate trust' if m < 60 else 'high trust'
    check('rev11.16: band word under each score', [det.locator(f'[data-review-band="{k}"]').inner_text() for k in ['public_safety','health','education','economic_opportunity']] == [lvl(p0[k]['score']) for k in ['public_safety','health','education','economic_opportunity']])
    det.locator('[data-review-score="health"]').select_option('70'); pg.wait_for_timeout(100)
    check('rev11.16: band word follows a changed score', det.locator('[data-review-band="health"]').inner_text() == 'high trust')
    check('rev11.18: Confidence wording', 'how likely it is that the scoring accurately reflects the story' in det.locator('.rv-key').inner_text() and det.locator('label.rv-cell[title^="Confidence: how likely it is that the scoring accurately reflects the story"]').count() == 4)
    check('rev11.16: key explains the terms', all(w in det.locator('.rv-key').inner_text() for w in ['directional', 'mixed', 'insufficient', 'low, medium, high']))
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    check('rev11.8: reset button enabled when axes differ from default', pg.locator('#axis-reset').is_visible() and pg.locator('#axis-reset').is_enabled())
    pg.click('#axis-reset'); pg.wait_for_timeout(150)
    check('rev11.8: reset puts back age and connectedness', pg.input_value('#axis-x-select') == 'age_band' and pg.input_value('#axis-y-select') == 'connectedness')
    check('rev11.8: reset disables itself; nothing stored', pg.evaluate("localStorage.getItem('ctp_axes')") is None and pg.locator('#axis-reset').is_disabled())
    pg.reload(); pg.wait_for_timeout(800)
    check('rev11.8: default axes after reload', pg.input_value('#axis-x-select') == 'age_band' and pg.input_value('#axis-y-select') == 'connectedness')
    check('axes: back to defaults', pg.inner_text('#tag-y-hi') == 'DEEPLY CONNECTED' and pg.inner_text('#tag-x-lo') == 'YOUTH')
    check('dots open their story on a real click (default axes)', click_sweep() == [])
    # rev11.6: Safari can miss the dot as the click target until the cube is rotated once.
    # Simulate that: the click lands on the cube background at the dot's position, no drag first.
    def miss_sweep():
        bad = []
        for i in range(pg.locator('#marker-layer .marker').count()):
            m = pg.locator('#marker-layer .marker').nth(i); bb = m.bounding_box()
            x, y = bb['x'] + bb['width'] / 2, bb['y'] + bb['height'] / 2
            pg.evaluate('''([x, y]) => { const w = document.getElementById('stage-wrap');
                w.dispatchEvent(new MouseEvent('mousedown', {clientX:x, clientY:y, bubbles:true}));
                w.dispatchEvent(new MouseEvent('mouseup', {clientX:x, clientY:y, bubbles:true})); }''', [x, y])
            pg.wait_for_timeout(80)
            if not pg.locator('#story-dialog').is_visible(): bad.append(i)
            pg.keyboard.press('Escape'); pg.wait_for_timeout(50)
        return bad
    pg.reload(); pg.wait_for_timeout(800)
    check('rev11.6: click on a dot before any rotation opens it even when the browser misses the dot', miss_sweep() == [])
    pg.evaluate('''() => { const w = document.getElementById('stage-wrap'); const r = w.getBoundingClientRect();
        w.dispatchEvent(new MouseEvent('mousedown', {clientX:r.left+5, clientY:r.top+5, bubbles:true}));
        w.dispatchEvent(new MouseEvent('mouseup', {clientX:r.left+5, clientY:r.top+5, bubbles:true})); }''')
    pg.wait_for_timeout(100)
    check('rev11.6: click on empty space opens nothing', not pg.locator('#story-dialog').is_visible())
    if outdir:
        pg.locator('.cube-panel, #cube-panel, .map-panel').first.screenshot(path=outdir + '/cube.png') if pg.locator('.cube-panel, #cube-panel, .map-panel').count() else None
    # rev11.15: Story prompt button directly under "2 · Listen to residents", text verbatim
    kick = pg.locator('section.profile-step .step-kicker')
    check('rev11.15: Story prompt button right after the section 2 heading', pg.evaluate("document.querySelector('section.profile-step .step-kicker').nextElementSibling.id") == 'story-prompt-toggle' and pg.inner_text('#story-prompt-toggle') == 'Story prompt')
    check('rev11.15: prompt hidden until clicked', pg.locator('#story-prompt').is_hidden())
    pg.click('#story-prompt-toggle'); pg.wait_for_timeout(100)
    sp = pg.inner_text('#story-prompt')
    want = ["We would like to hear a story from your own life about a time when trust—or a lack of trust—made a difference.",
            "Choose one of the following areas that is meaningful to you:",
            "Feeling safe in your community and getting help when you need it.", "Getting health care or making decisions about your health.",
            "Education.", "Earning a living or improving your financial well-being.",
            "Your story can be about a positive or negative experience. It does not need to be dramatic."]
    check('rev11.15: prompt text verbatim, four areas as a list', all(w in sp for w in want) and pg.locator('#story-prompt li').count() == 4 and pg.locator('#profile-form').is_hidden())
    pg.click('#story-prompt-toggle'); pg.wait_for_timeout(100)
    check('rev11.16: fourth area no longer starts with "Economic opportunity"', 'Economic opportunity' not in sp)
    check('rev11.21: opening "Trust plays an important role" paragraph removed', 'Trust plays an important role' not in sp and sp.strip().startswith('We would like'))
    check('rev11.15: prompt closes again', pg.locator('#story-prompt').is_hidden())
    wopts = pg.locator('#bg-entry-grid select[data-bg-new="work"] option').all_text_contents()
    check('rev11.15: Add Profile form offers Other income', wopts[-1] == 'Other' and len(wopts) == 8, wopts)
    # rev11.19: longer stories, within the 500-word limit, shown in full
    wc = [len(p['desc'].split()) for p in P]
    check('rev11.19: every story 300-500 words', min(wc) >= 300 and max(wc) <= 500, (min(wc), max(wc)))
    check('rev11.19: every story ends with the count-on-people answer', all(any(w in p['desc'].strip().split('\n')[-1].lower() for w in ['help', 'count on', 'hurry', 'suddenly']) for p in P))
    # rev11.22: second story set, built for clearer patterns (checked from the data, independently of the app)
    import statistics as _st
    from collections import Counter as _C
    check('rev11.22: new set (b keys), average length not below the old set (377 words)', all(p['id'].startswith('b') for p in P) and _st.mean(wc) >= 377, round(_st.mean(wc)))
    _lv = ['isolated', 'lightly_connected', 'moderately_connected', 'deeply_connected']
    _m = {d: [_st.mean(p['domainScores'][d]['score'] for p in P if p['background']['connectedness'] == l) for l in _lv] for d in ['public_safety', 'health', 'education', 'economic_opportunity']}
    check('rev11.22: trust rises with connectedness in every domain', all(v[0] < v[1] < v[2] < v[3] for v in _m.values()), _m)
    _top = {a: _C(p['focusDomain'] for p in P if p['background']['age_band'] == a).most_common(1)[0][0] for a in ['18_29', '45_64', '65_plus']}
    check('rev11.22: focus areas cluster by age band', _top == {'18_29': 'public_safety', '45_64': 'economic_opportunity', '65_plus': 'health'}, _top)
    # rev11.23: Perspective insights above "Trust level and difference across residents", recomputed when the view changes
    import statistics as _st2
    def _grp(key, rows):
        out = {}
        for p in rows:
            v = p['background'][key]; out.setdefault(v, []).append(_st2.mean(p['domainScores'][d]['score'] for d in ['public_safety', 'health', 'education', 'economic_opportunity']))
        return {k: int(_st2.mean(v) + 0.5) for k, v in out.items()}  # JS Math.round, not banker's rounding
    pi = pg.inner_text('#perspective-text') if pg.locator('#perspective-text').count() else ''
    order = pg.evaluate("(() => { const k = [...document.querySelectorAll('.dispersion-panel .section-kicker')].map(e => e.textContent.trim()); return k; })()")
    check('rev11.23: "Perspective insights" label sits directly above "Trust level and difference across residents"', order[:2] == ['Perspective insights (reflects selection of axes and background factors)', 'Trust level and difference across residents'] and pg.evaluate("document.getElementById('perspective-insights').nextElementSibling.textContent.trim()") == 'Trust level and difference across residents', order)
    gc = _grp('connectedness', P)
    check('rev11.23: default view describes trust by connectedness (numbers checked independently)', f"from {gc['isolated']} out of 100 in the Isolated group to {gc['deeply_connected']} out of 100 in the Deeply connected group" in pi and 'arranged by age from left to right and by community connectedness from bottom to top' in pi, pi[:300])
    check('rev11.23: default view names the age clusters', 'in the 18–29 group, 7 of 10 chose Public Safety' in pi and 'in the 65+ group, 7 of 8 chose Health' in pi, pi)
    check('rev11.23: says it describes, not explains', 'do not explain why' in pg.inner_text('#perspective-insights'))
    pg.select_option('#axis-x-select', 'education'); pg.wait_for_timeout(200)
    pi2 = pg.inner_text('#perspective-text'); ge = _grp('education', P)
    check('rev11.23: changing an axis rewrites the insights', pi2 != pi and 'arranged by education from left to right' in pi2 and f"from {ge['hs_or_less']} out of 100 in the High school or less group to {ge['ba_plus']} out of 100 in the Bachelor’s degree or more group" in pi2, pi2[:300])
    pg.click('#axis-reset'); pg.wait_for_timeout(200)
    check('rev11.23: resetting the axes restores the default insights', pg.inner_text('#perspective-text') == pi)
    pg.click('.bgx-chip[data-bgx-key="age_band"][data-bgx-val="65_plus"]'); pg.wait_for_timeout(200)
    pi3 = pg.inner_text('#perspective-text'); old = [p for p in P if p['background']['age_band'] == '65_plus']
    eo_all = round(_st2.mean(p['domainScores']['economic_opportunity']['score'] for p in P)); eo_old = round(_st2.mean(p['domainScores']['economic_opportunity']['score'] for p in old))
    check('rev11.23: a background filter rewrites the insights for that group', f'highlights the {len(old)} residents who match your background choices (Age: 65+), out of {len(P)} in the full group' in pi3 and '7 of these 8 residents chose to talk about Health' in pi3 and f'Their biggest difference from all residents is in Economic Opportunity, where their average trust is {eo_old} out of 100, compared with the full group’s mean of {eo_all}.' in pi3 and 'everyone' not in pi3.lower() and 'fewer than 5 residents' in pi3, pi3)
    pg.click('.bgx-chip[data-bgx-key="work"][data-bgx-val="student"]'); pg.wait_for_timeout(200)
    check('rev11.23: no match gives a plain message', pg.inner_text('#perspective-text').startswith('No residents match'), pg.inner_text('#perspective-text'))
    pg.click('#bgx-clear'); pg.wait_for_timeout(200)
    check('rev11.23: clearing the filter restores the default insights', pg.inner_text('#perspective-text') == pi)
    # rev11.17: the words "Wave 1 (demo)" are not displayed anywhere
    rc = pg.locator('#roster-count').inner_text()
    check('rev11.17: roster count has no wave label', 'Wave' not in rc and rc.strip().startswith(str(n)), rc)
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    check('rev11.17: page text has no "Wave 1 (demo)"', 'Wave 1 (demo)' not in pg.inner_text('body'))
    pg.locator('.marker:not(.centroid)').first.focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
    st = pg.locator('#story-dialog .story-text').inner_text() if pg.locator('#story-dialog .story-text').count() else ''
    first = next((p for p in P if p['panelCode'] in pg.locator('#story-dialog .meta').inner_text()), None)
    check('rev11.19: story card shows the whole story', first is not None and ' '.join(st.split()) == ' '.join(first['desc'].split()), len(st.split()))
    smeta = pg.locator('#story-dialog .meta').inner_text() if pg.locator('#story-dialog .meta').count() else ''
    check('rev11.17: story meta has no wave label', 'Wave' not in smeta, smeta)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(100)
    # rev11.13: the demo opens with its Community Field Hypothesis already filled in, with no AI call
    pg.reload(); pg.wait_for_timeout(900)
    summ = pg.locator('.community-summary-text').inner_text() if pg.locator('.community-summary-text').count() else ''
    check('rev11.13: hypothesis filled in on open', 'Alder Bend' in summ and pg.locator('#rec-demo-note').count() == 1, summ[:80])
    check('rev11.17: no focus-domain deficit paragraph', 'deficit' not in pg.inner_text('body').lower() and pg.locator('.deficit-line').count() == 0)
    check('rev11.13: focus is Economic Opportunity', any('Economic Opportunity' in x for x in pg.locator('.coord-pill').all_inner_texts()))
    check('rev11.13: means quoted in the text match the panel', all(f'{lab} {m}' in summ for lab, m in [('Public Safety', 46), ('Health', 48), ('Education', 49), ('Economic Opportunity', 34)]))
    check('rev11.13: no AI call on open', not any('anthropic-proxy' in u for u in asked))
    rec_text = pg.evaluate("(() => { const c = document.getElementById('rec-content').cloneNode(true); c.querySelectorAll('#rec-axes-note').forEach(e => e.remove()); return c.textContent; })()")
    words = re.findall(r"[A-Za-z’']+", rec_text.lower())
    banned = {'young', 'younger', 'older', 'senior', 'seniors', 'youth', 'elderly', 'women', 'woman', 'men', 'man', 'gender', 'spanish', 'latino', 'latina', 'immigrant', 'immigrants', 'newcomer', 'newcomers', 'isolated', 'connected', 'connectedness', 'retiree', 'retirees', 'retired', 'student', 'students', 'salaried', 'gig', 'degree', 'age', 'aged'}
    check('rev11.13: hypothesis never explains views by background', not (set(words) & banned), set(words) & banned)
    check('rev11.13: community center shown', pg.locator('#marker-layer .marker.centroid').count() == 1)
    # rev11.12: Hide demo / Show demo
    methods = []; pg.on('request', lambda r: methods.append(r.method) if 'supabase.co' in r.url else None)
    check('rev11.12: Hide demo button shown', pg.inner_text('#hide-demo-btn') == 'Hide demo')
    pg.click('#hide-demo-btn'); pg.wait_for_timeout(300)
    check('rev11.12: hiding empties the roster and cube', pg.locator('.roster-row').count() == 0 and pg.locator('#marker-layer .marker').count() == 0, (pg.locator('.roster-row').count(), pg.locator('#marker-layer .marker').count()))
    check('rev11.12: demo label and name gone', pg.locator('#demo-note').is_hidden() and pg.input_value('#community-name') == '')
    check('rev11.12: Trust by Domain back to empty state', pg.locator('.dispersion-empty').count() == 1)
    check('rev11.13: hiding the demo clears the hypothesis', pg.locator('.community-summary-text').count() == 0 and pg.locator('.rec-empty').count() == 1)
    check('rev11.12: button now says Show demo', pg.inner_text('#hide-demo-btn') == 'Show demo' and pg.get_attribute('#hide-demo-btn', 'aria-pressed') == 'true')
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    hopts = pg.locator('#db-community option').all_inner_texts()
    check('rev11.12: demo left out of the Supabase list while hidden', not any('Alder Bend' in o for o in hopts), hopts)
    pg.click('#db-cancel-btn')
    pg.click('#hide-demo-btn'); pg.wait_for_timeout(600)
    check('rev11.12: Show demo brings the 40 stories back', pg.locator('.roster-row').count() == n and pg.input_value('#community-name') == 'Alder Bend' and pg.locator('#demo-note').is_visible() and pg.inner_text('#hide-demo-btn') == 'Hide demo')
    check('rev11.12: nothing written to Supabase', all(m == 'GET' for m in methods), set(methods))
    # picker: Carmel hidden entirely, Alder Bend listed
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    opts = pg.locator('#db-community option').all_inner_texts()
    check('rev11.17: picker option has no "Wave 1 (demo)"', not any('Wave 1 (demo)' in o for o in opts), opts)
    check('picker: Carmel hidden, Alder Bend listed', len(opts) == 2 and 'Alder Bend' in opts[0] and not any('Carmel' in o for o in opts), opts)
    check('never asks for Carmel stories', not any(CW1 in u or CW2 in u for u in asked))
    # older answers carry over
    pg.select_option('#db-community', index=1); pg.click('#db-load-btn'); pg.wait_for_timeout(500)
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    bg = {k: pg.locator(f'[data-bg-value="{k}"]').inner_text() for k in KEYS}
    check('existing story: background locked (no selects)', pg.locator('[data-bg-for] select').count() == 0)
    check('rev11.5: "Locked" note removed', 'Locked:' not in pg.inner_text('body'))
    if pg.locator('#profile-form').is_hidden(): pg.click('#profile-toggle'); pg.wait_for_timeout(100)
    check('Add Profile form: background still editable', pg.locator('#bg-entry-grid select').count() == 8 and pg.locator('#bg-entry-grid select:disabled').count() == 0)
    form_text = pg.locator('#bg-entry').locator('xpath=..').inner_text()
    check('rev11.3: story form help notes removed', "Ask the resident" not in form_text and 'archetypal' not in form_text and pg.locator('.privacy-note').count() == 0)
    check('rev11.4: "Aim for difference" line removed', 'Aim for difference' not in pg.content())
    check('older answers carry over', bg['gender'] == 'Other' and bg['language'] == 'Other' and bg['work'] == 'Hourly or gig work' and bg['education'] == 'Bachelor’s degree or more' and bg['connectedness'] == 'Lightly connected', bg)
    # rev11.1: story form and roster review
    check('no "What makes a good profile" section', pg.locator('.profile-help').count() == 0 and 'good profile' not in pg.inner_text('body').lower())
    summ = pg.inner_text('#bg-entry summary')
    check("background titled Storyteller's Background, not optional, open", summ.lower() == 'storyteller’s background' and pg.locator('#bg-entry[open]').count() == 1, summ)
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(300)
    wide = pg.evaluate("() => [...document.querySelectorAll('.roster-list, .roster-detail, .review-grid, .human-review-box')].filter(e => e.scrollWidth > e.clientWidth + 2).map(e => e.className)")
    check('roster review: all scores fit without sideways scrolling', not wide, wide)
    check('no page errors', not errs, errs)
    b.close()
# independent summary of the patterns the demo is built to show
print('\nPYTHON patterns (mean trust):')
for key, v in [('connectedness', 'deeply_connected'), ('connectedness', 'isolated'), ('work', 'looking'), ('work', 'salaried')]:
    sub = [p for p in P if p['background'][key] == v]
    print(f'  {key}={v} n={len(sub)}', {dd[:6]: round(mean([p['domainScores'][dd]['score'] for p in sub])) for dd in ['public_safety', 'health', 'education', 'economic_opportunity']})
print('ALL PASS' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
