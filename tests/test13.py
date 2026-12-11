"""rev11.20: spreadsheet (CSV) import. One row per resident, story + eight background answers; the AI codes each story.
Usage: python3 tests/test13.py index.html data/demo40_coded.json [outdir]"""
import json, sys, os, csv, io, tempfile
from playwright.sync_api import sync_playwright
page, coded = os.path.abspath(sys.argv[1]), sys.argv[2]
outdir = sys.argv[3] if len(sys.argv) > 3 else None
d = json.load(open(coded)); P = d['profiles']; n = len(P)
wave = {"id": "ab1", "wave_number": 1, "label": "Wave 1 (demo)", "notes": None, "schema_version": d['schema'], "centroid": d['centroid'], "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": n}]}
alder = {"id": "c2", "name": "Alder Bend", "description": "Invented demo", "is_demo": True, "ctp_waves": [wave]}
rows = [{"profile_key": p['id'], "sort_order": i, "panel_code": p['panelCode'], "name": p['name'], "description": p['desc'], "focus_domain": p['focusDomain'],
         "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'], "domain_scores": p['domainScores'],
         "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'], "trust_story": p['trustStory'],
         "repair_condition": p['repairCondition'], "human_review": p['humanReview'], "background": p['background'], "background_source": "reported"} for i, p in enumerate(P)]
fails, errs, prompts = [], [], []
def check(name, ok, got=''):
    print(('PASS ' if ok else 'FAIL ') + name, got if not ok or got else ''); ok or fails.append(name)

DOMS = ['public_safety', 'health', 'education', 'economic_opportunity']
def ai_result(score):
    return {"domain_scores": {k: {"score": score, "anchor": score, "confidence": "medium", "evidence_status": "directional", "evidence": "x", "direct_evidence": True,
                                  "behavioral_evidence": False, "generalization_risk": "medium"} for k in DOMS},
            "focus_domain": "health", "focus_rationale": "x", "info_level": 50, "spatial": 30, "persona_summary": "Test persona.",
            "mechanisms": {m: {"status": "absent", "evidence": ""} for m in ['competence', 'candor', 'fairness', 'accountability', 'voice', 'care']},
            "pivotal_mechanism": "care", "trust_basis": None, "trust_story": "s", "repair_condition": "r"}

long_story = ' '.join(['word'] * 520)
sheet = [['Name', 'Story', 'Age', 'Gender', 'Years in the community', 'Main income source', 'Language spoken at home', 'Children at home', 'Education', 'Community connectedness'],
         ['Rosa, baker', 'The clinic called me back, twice.\nThen they fixed it, "really".', '30-44', 'woman', '5-14', 'Hourly or gig work', 'Spanish', 'Yes', 'High school or less', 'Lightly connected'],
         ['Ben', 'Short story about the school board.', '65_plus', 'man', '15_plus', 'retired', 'english', 'n', 'ba_plus', 'deeply_connected'],
         ['No story', '', '18-29', '', '', '', '', '', '', ''],
         ['Too long', long_story, '', '', '', '', '', '', '', ''],
         ['Odd answers', 'A story with FAILME inside.', 'forty', 'Non-binary', '', 'Not stated', 'Tagalog', '', '', ''],
         ['Kim', 'Another fine story.', '', '', '', '', '', '', '', '']]
buf = io.StringIO(); csv.writer(buf).writerows(sheet)
tmp = tempfile.mkdtemp(); csv_path = os.path.join(tmp, 'residents.csv'); open(csv_path, 'w', encoding='utf-8').write(buf.getvalue())

with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 1000}, accept_downloads=True)
    pg.on('pageerror', lambda e: errs.append(str(e))); pg.on('dialog', lambda dl: dl.accept())
    pg.route('https://fonts.**', lambda r: r.abort())
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', lambda r: r.fulfill(status=200, content_type='application/json',
             body=json.dumps([alder] if 'ctp_communities' in r.request.url else rows)))
    def claude(route):
        body = json.loads(route.request.post_data); prompt = body['messages'][0]['content']; prompts.append(prompt)
        if 'FAILME' in prompt:
            route.fulfill(status=500, content_type='application/json', body=json.dumps({"error": "boom"})); return
        route.fulfill(status=200, content_type='application/json', body=json.dumps({"content": [{"type": "text", "text": json.dumps(ai_result(45))}]}))
    pg.route('**/functions/v1/anthropic-proxy', claude)
    pg.goto('file://' + page); pg.wait_for_timeout(900)
    check('demo loads first', pg.locator('.roster-row').count() == n)
    check('CSV button in roster header', pg.locator('.roster-panel .panel-head-actions #csv-import-btn').inner_text() == 'Import spreadsheet (CSV)')
    check('JSON import still offered', pg.locator('#import-btn').count() == 1)
    pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
    txt = pg.locator('#csv-panel').inner_text()
    check('panel explains one row per resident', 'one row per resident' in txt.lower() and 'Download template' in txt)
    # template download
    with pg.expect_download() as dl:
        pg.click('[data-csv="template"]')
    path = dl.value.path(); tpl = open(path, encoding='utf-8-sig').read()
    head = next(csv.reader(io.StringIO(tpl)))
    check('template file name', dl.value.suggested_filename == 'trust-cube-residents-template.csv', dl.value.suggested_filename)
    check('template columns: name, story, eight background questions in order', head == sheet[0], head)
    trows = list(csv.reader(io.StringIO(tpl)))
    check('template example row matches the columns', len(trows) == 2 and len(trows[1]) == 10)
    # pick the file
    with pg.expect_file_chooser() as fc:
        pg.click('[data-csv="choose"]')
    fc.value.set_files(csv_path); pg.wait_for_timeout(300)
    prev = pg.locator('#csv-panel').inner_text()
    check('preview: 4 ready', '4 residents ready' in prev, prev[:200])
    check('preview: 2 skipped with reasons', '2 rows will be skipped' in prev and 'no story' in prev and '520 words' in prev, prev)
    check('preview: says the demo will be cleared', 'demo stories will be cleared' in prev)
    check('preview: community name empty when replacing demo', pg.locator('#csv-community').input_value() == '')
    check('no AI call before confirming', not prompts)
    pg.click('[data-csv="go"]'); pg.wait_for_timeout(200)
    check('asks for a community name', 'community name' in pg.locator('#csv-status').inner_text().lower() and pg.locator('.roster-row').count() == n)
    pg.fill('#csv-community', 'Test Town')
    pg.click('[data-csv="go"]'); pg.wait_for_timeout(1500)
    done = pg.locator('#csv-panel').inner_text()
    check('finished: 3 added', 'Added 3 residents' in done, done[:300])
    check('finished: failed row listed', '1 story could not be coded' in done and 'Row 6 (Odd answers)' in done, done)
    check('demo cleared, 3 in roster', pg.locator('.roster-row').count() == 3, pg.locator('.roster-row').count())
    check('community name set', pg.locator('#community-name').input_value() == 'Test Town')
    check('demo note gone', pg.locator('#demo-note').is_hidden())
    check('one AI call per ready row (4)', len(prompts) == 4, len(prompts))
    check('AI prompt has the story but no background answers', all('Hourly or gig work' not in p and 'lightly_connected' not in p and 'Lightly connected' not in p for p in prompts)
          and any('they fixed it, "really"' in p for p in prompts))
    # read back through export, which is the app's own record
    with pg.expect_download() as dl2:
        pg.click('#export-btn')
    exp = json.load(open(dl2.value.path()))
    got = {p['name']: p for p in exp['profiles']}
    rosa, ben, kim = got.get('Rosa, baker'), got.get('Ben'), got.get('Kim')
    check('multi-line quoted story kept whole', rosa and rosa['desc'] == 'The clinic called me back, twice.\nThen they fixed it, "really".', rosa and rosa['desc'])
    check('labels read (Rosa)', rosa and rosa['background'] == {"age_band": "30_44", "gender": "woman", "years_here": "5_14", "work": "hourly_gig", "language": "spanish",
          "children_home": "yes", "education": "hs_or_less", "connectedness": "lightly_connected"}, rosa and rosa['background'])
    check('codes read, n = No (Ben)', ben and ben['background'] == {"age_band": "65_plus", "gender": "man", "years_here": "15_plus", "work": "retired", "language": "english",
          "children_home": "no", "education": "ba_plus", "connectedness": "deeply_connected"}, ben and ben['background'])
    check('blank answers are Not stated, source not reported (Kim)', kim and all(v == 'not_stated' for v in kim['background'].values()) and kim.get('backgroundSource') is None, kim and kim['background'])
    check('scores from the AI', rosa and all(rosa['domainScores'][k]['score'] == 45 for k in DOMS))
    check('new stories unreviewed', all(p['humanReview']['status'] == 'unreviewed' for p in exp['profiles']))
    # a second import appends to the user's own roster; odd answers are flagged
    pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
    if pg.locator('#csv-panel').is_hidden(): pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
    sheet2 = [sheet[0], ['Odd answers', 'A calm story now.', 'forty', 'Non-binary', '', 'Not stated', 'Tagalog', 'maybe', '', '']]
    p2 = os.path.join(tmp, 'again.csv'); open(p2, 'w', encoding='utf-8').write('\n'.join(';'.join(r) for r in sheet2))  # semicolons, as some Excel settings save
    with pg.expect_file_chooser() as fc:
        pg.click('[data-csv="choose"]')
    fc.value.set_files(p2); pg.wait_for_timeout(300)
    prev2 = pg.locator('#csv-panel').inner_text()
    check('semicolon file read; appends to existing 3', '1 resident ready' in prev2 and 'added to the 3 profiles' in prev2, prev2[:200])
    check('community name kept', pg.locator('#csv-community').input_value() == 'Test Town')
    pg.locator('#csv-panel details summary').first.click()
    notes = pg.locator('#csv-panel').inner_text()
    check('unrecognised answers flagged', '"forty" isn\'t one of the answers' in notes and '"maybe"' in notes and '"Tagalog" recorded as Other' in notes, notes)
    pg.click('[data-csv="go"]'); pg.wait_for_timeout(800)
    check('appended: 4 in roster', pg.locator('.roster-row').count() == 4)
    with pg.expect_download() as dl3:
        pg.click('#export-btn')
    odd = [p for p in json.load(open(dl3.value.path()))['profiles'] if p['name'] == 'Odd answers'][0]['background']
    check('odd answers stored safely', odd['age_band'] == 'not_stated' and odd['gender'] == 'other' and odd['language'] == 'other' and odd['work'] == 'not_stated' and odd['children_home'] == 'not_stated', odd)
    # bad file
    pg.click('[data-csv="close"]'); pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
    p3 = os.path.join(tmp, 'bad.csv'); open(p3, 'w').write('Name,Words\nA,b\n')
    with pg.expect_file_chooser() as fc:
        pg.click('[data-csv="choose"]')
    fc.value.set_files(p3); pg.wait_for_timeout(300)
    check('file without a Story column is refused', 'No "Story" column' in pg.locator('#error-box').inner_text())
    if outdir:
        pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
        if pg.locator('#csv-panel').is_hidden(): pg.click('#csv-import-btn'); pg.wait_for_timeout(100)
        pg.locator('#csv-panel').screenshot(path=os.path.join(outdir, 'rev11.20-csv-panel.png'))
    check('no page errors', not errs, errs)
    b.close()
print('ALL PASS' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
