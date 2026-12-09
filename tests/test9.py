"""Explore-by-Background test with Carmel Wave 1 + background behind a mock Supabase."""
import json, sys, re
sys.path.insert(0, __import__('os').path.join(__import__('os').path.dirname(__file__), '..', 'data')); import background as bgm
from playwright.sync_api import sync_playwright
page, coded, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
W1 = json.load(open(coded))['profiles']
rows = [{"profile_key": p['id'], "panel_code": 'CAR-P%02d' % (i+1), "sort_order": i, "name": p['name'], "description": p['desc'],
  "focus_domain": p['focusDomain'], "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'],
  "domain_scores": p['domainScores'], "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
  "trust_story": p['trustStory'], "repair_condition": p['repairCondition'], "ai_coding": None, "human_review": p.get('humanReview'),
  "collected_on": None, "background": bgm.background(p['id'], 1), "background_source": "inferred"} for i, p in enumerate(W1)]
comm = {"id": "c1", "name": "Carmel", "description": "Demo", "ctp_waves": [{"id": "w1", "wave_number": 1, "label": "Wave 1", "fielded_start": None,
  "fielded_end": None, "notes": None, "schema_version": "x", "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 25}]}]}
errors, prompts = [], []
def claude(route):
    b = json.loads(route.request.post_data); prompts.append(b['messages'][0]['content'])
    p = b['messages'][0]['content']
    if 'selected a subset of resident trust stories by background' in p:
        res = {"pattern": "These stories share pay and hours set by others.", "sets_apart": "x", "voices": ["Rosa: rent", "Shauna: hours"], "caution": "Small group."}
    else:
        res = {"domain_scores": {k: {"score": 40, "anchor": 40, "confidence": "medium", "evidence_status": "directional", "evidence": "x", "direct_evidence": True, "behavioral_evidence": False, "generalization_risk": "medium"} for k in ['public_safety','health','education','economic_opportunity']},
               "focus_domain": "health", "focus_rationale": "x", "info_level": 50, "spatial": 30, "persona_summary": "Test.",
               "mechanisms": {"candor": {"status": "violated", "evidence": "x"}}, "pivotal_mechanism": "candor", "trust_basis": None, "trust_story": "s", "repair_condition": "r"}
    route.fulfill(status=200, content_type='application/json', body=json.dumps({"content": [{"type": "text", "text": json.dumps(res)}]}))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 950})
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('dialog', lambda d: d.accept())
    pg.route('https://fonts.**', lambda r: r.abort())
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps([comm] if 'ctp_communities' in r.request.url else rows)))
    pg.route('**/functions/v1/anthropic-proxy', claude)
    pg.goto('file://' + page)
    print('entry fields:', pg.locator('#bg-entry-grid select').count())
    pg.click('#demo-btn'); pg.wait_for_timeout(300); pg.click('#db-load-btn'); pg.wait_for_timeout(700)
    print('groups:', pg.locator('.bgx-group').count(), '| bar:', pg.locator('.bgx-bar').inner_text().replace('\n', ' | '))
    print('work chips:', [t.replace('\n', '') for t in pg.locator('.bgx-group', has_text='Work').locator('.bgx-chip').all_inner_texts()])
    # filter: Work = hourly OR gig
    pg.locator('.bgx-group', has_text='Work').locator('.bgx-chip', has_text='Hourly').click(); pg.wait_for_timeout(150)
    pg.locator('.bgx-group', has_text='Work').locator('.bgx-chip', has_text='Gig').click(); pg.wait_for_timeout(150)
    print('hourly|gig bar:', pg.locator('.bgx-bar').inner_text().replace('\n', ' | '))
    print('pattern:', pg.locator('.bgx-summary').inner_text())
    print('cube faded:', pg.locator('#marker-layer .marker.filtered-out').count(), 'of', pg.locator('#marker-layer .marker:not(.centroid)').count())
    print('lang chips now (faceted):', [t.replace('\n', '') for t in pg.locator('.bgx-group', has_text='Main language').locator('.bgx-chip').all_inner_texts()])
    pg.locator('#bgx-panel').screenshot(path=outdir + '/bgx_panel.png')
    # AND with Language = Spanish
    pg.locator('.bgx-group', has_text='Main language').locator('.bgx-chip', has_text='Spanish').click(); pg.wait_for_timeout(150)
    print('hourly|gig AND spanish:', pg.locator('.bgx-bar').inner_text().replace('\n', ' | '), '| names:', [t.split('\n')[0] for t in pg.locator('.bgx-ex .nm').all_inner_texts()])
    pg.click('#bgx-ai-btn'); pg.wait_for_timeout(400)
    print('AI summary:', pg.locator('.bgx-ai p').first.inner_text() if pg.locator('.bgx-ai p').count() else pg.locator('#bgx-ai-status').inner_text())
    # small group guard: add Age 45-64 -> should leave 1 (Rosa)
    pg.locator('.bgx-group', has_text='Age').locator('.bgx-chip', has_text='45').click(); pg.wait_for_timeout(150)
    print('small:', pg.locator('.bgx-bar').inner_text().replace('\n', ' | '), '|', pg.locator('.bgx-warn').inner_text() if pg.locator('.bgx-warn').count() else '', '| AI disabled:', pg.locator('#bgx-ai-btn').is_disabled())
    # open a story from the list
    pg.locator('.bgx-ex').first.click(); pg.wait_for_timeout(200)
    print('opens card:', pg.locator('#story-title').inner_text()); pg.keyboard.press('Escape')
    pg.click('#bgx-clear'); pg.wait_for_timeout(150)
    print('cleared:', pg.locator('.bgx-bar').inner_text().split('\n')[0], '| faded:', pg.locator('#marker-layer .marker.filtered-out').count())
    # edit background in roster detail
    pg.locator('.roster-row[data-id="r3"]').click(); pg.wait_for_timeout(200)
    pg.locator('[data-bg-for="r3"] select[data-bg-edit="area"]').select_option('Coast'); pg.wait_for_timeout(150)
    print('edited Priya area -> Coast chip count:', [t.replace('\n','') for t in pg.locator('.bgx-group', has_text='Area').locator('.bgx-chip').all_inner_texts()], '| source tag:', pg.locator('[data-bg-for="r3"]').locator('xpath=..').locator('h4').inner_text())
    # add a new story with background
    pg.locator('#bg-entry summary').click()
    pg.locator('#bg-entry-grid select[data-bg-new="age_band"]').select_option('18_29'); pg.locator('#bg-entry-grid select[data-bg-new="housing"]').select_option('rent')
    pg.fill('#p-name', 'Test, renter'); pg.fill('#p-desc', 'A young renter talks about the clinic.'); pg.click('#analyze-btn'); pg.wait_for_timeout(600)
    last = pg.locator('.roster-row').last; lid = last.get_attribute('data-id'); last.click(); pg.wait_for_timeout(200)
    g = pg.locator(f'[data-bg-for="{lid}"]')
    print('new story background:', pg.locator('.roster-row').last.locator('.roster-name').inner_text(), '| age', g.locator('select[data-bg-edit="age_band"]').input_value(), '| housing', g.locator('select[data-bg-edit="housing"]').input_value(), '| area', g.locator('select[data-bg-edit="area"]').input_value(), '| tag', g.locator('xpath=..').locator('h4').inner_text())
    print('entry reset:', pg.locator('#bg-entry-grid select[data-bg-new="age_band"]').input_value())
    with pg.expect_download() as dl: pg.click('#export-btn')
    data = json.loads(open(dl.value.path()).read())
    lastp = data['profiles'][-1]
    print('export:', data['schema'], '| has background:', 'background' in lastp, lastp.get('background', {}).get('age_band'), lastp.get('backgroundSource'), '| first inferred:', data['profiles'][0].get('backgroundSource'))
    b.close()
# ---- independent check ----
def ev(p, d): e = p['domainScores'][d]; return None if e['evidence_status'] == 'insufficient' else e['score']
sub = [p for p in W1 if bgm.background(p['id'], 1)['work'] in ('hourly', 'gig')]
print('PYTHON hourly|gig n =', len(sub), [p['name'].split(',')[0] for p in sub])
for d in ['public_safety', 'health', 'education', 'economic_opportunity']:
    s = [ev(p, d) for p in sub if ev(p, d) is not None]; a = [ev(p, d) for p in W1 if ev(p, d) is not None]
    print(f'  {d}: group {round(sum(s)/len(s))} vs all {round(sum(a)/len(a))}')
b2 = [p for p in sub if p['mechanisms']['fairness']['status'] in ('violated','both')]
print('  fairness broken', len(b2), 'of', len(sub))
sp = [p['name'].split(',')[0] for p in sub if bgm.background(p['id'], 1)['language'] == 'spanish']
print('PYTHON hourly|gig AND spanish:', sp)
print('AI prompt guards:', bool(prompts) and 'do not attribute views to demographics' in prompts[0])
print('ERRORS:', errors or 'none')
