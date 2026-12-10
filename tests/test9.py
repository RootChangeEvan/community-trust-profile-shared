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
    card = lambda name: pg.locator('.bgx-card', has=pg.locator('h4', has_text=re.compile('^' + name + '$')))
    print('cards:', pg.locator('.bgx-card h4').all_inner_texts())
    print('bar:', pg.locator('.bgx-bar').inner_text().replace('\n', ' | '), '| hint shown:', pg.locator('.bgx-hint').count())
    print('income chips:', [t.replace('\n', '') for t in card('Main income source').locator('.bgx-chip').all_inner_texts()])
    print('education chips:', [t.replace('\n', '') for t in card('Education').locator('.bgx-chip').all_inner_texts()])
    print('language chips:', [t.replace('\n', '') for t in card('Language spoken at home').locator('.bgx-chip').all_inner_texts()])
    print('mode default AND:', pg.locator('[data-bgx-mode="and"]').get_attribute('aria-pressed'))
    # Main income source = hourly or gig work (one answer since Dec 10)
    card('Main income source').locator('.bgx-chip', has_text='Hourly or gig work').click(); pg.wait_for_timeout(150)
    print('hourly|gig bar:', pg.locator('.bgx-bar .cnt').inner_text(), '| story cards:', pg.locator('.bgx-story').count(), [n for n in pg.locator('.bgx-story .nm').all_inner_texts()])
    print('cube faded:', pg.locator('#marker-layer .marker.filtered-out').count(), 'of', pg.locator('#marker-layer .marker:not(.centroid)').count())
    # AND with Language = Spanish
    card('Language spoken at home').locator('.bgx-chip', has_text='Spanish').click(); pg.wait_for_timeout(150)
    print('AND spanish:', pg.locator('.bgx-bar .cnt').inner_text(), [n for n in pg.locator('.bgx-story .nm').all_inner_texts()], '| faded:', pg.locator('#marker-layer .marker.filtered-out').count(), '| small-group note:', pg.locator('.bgx-warn').count())
    print('summary:', pg.locator('.bgx-picks').inner_text().replace('\n', ' '))
    pg.locator('#bgx-panel').screenshot(path=outdir + '/bgx_panel_and.png')
    pg.click('[data-bgx-mode="or"]'); pg.wait_for_timeout(150)
    print('OR spanish:', pg.locator('.bgx-bar .cnt').inner_text(), '| faded:', pg.locator('#marker-layer .marker.filtered-out').count(), '| summary:', pg.locator('.bgx-picks').inner_text().replace('\n', ' '))
    pg.locator('#bgx-panel').screenshot(path=outdir + '/bgx_panel_or.png')
    # open a story from a card
    pg.locator('.bgx-story').first.click(); pg.wait_for_timeout(300)
    print('story opened from card:', pg.locator('#story-dialog').is_visible(), pg.locator('#story-title').inner_text())
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    # remove a pick from the summary
    pg.locator('.bgx-pick').first.click(); pg.wait_for_timeout(150)
    print('after removing first pick:', pg.locator('.bgx-bar .cnt').inner_text())
    pg.click('#bgx-clear'); pg.wait_for_timeout(150)
    print('cleared:', pg.locator('.bgx-bar .cnt').inner_text(), '| faded:', pg.locator('#marker-layer .marker.filtered-out').count())
    print('clear button always shown, off when nothing picked:', pg.locator('#bgx-clear').is_visible(), pg.locator('#bgx-clear').is_disabled(), pg.locator('#bgx-clear').inner_text(), '| in the Any/All row:', pg.locator('.bgx-mode #bgx-clear').count() == 1)
    # Bachelor's degree or more (old college and graduate degrees)
    card('Education').locator('.bgx-chip', has_text='Bachelor’s degree or more').click(); pg.wait_for_timeout(150)
    print('bachelor+:', pg.locator('.bgx-bar .cnt').inner_text(), pg.locator('.bgx-story .nm').all_inner_texts(), '| inferred tag:', pg.locator('.bgx-story .bgx-tag.inf').count())
    pg.click('#bgx-clear'); pg.wait_for_timeout(150)
    # edit background in roster detail
    pg.locator('.roster-row[data-id="r3"]').click(); pg.wait_for_timeout(200)
    # rev11.2: background of an existing story is locked (shown as text, no selects)
    print('r3 background locked:', pg.locator('[data-bg-for="r3"] select').count() == 0, pg.locator('[data-bg-for="r3"] [data-bg-value="connectedness"]').inner_text(), '| notes:', pg.locator('[data-bg-for="r3"]').locator('xpath=..').locator('.bg-note').count())
    # add a new story with background
    pg.click('#profile-toggle')  # rev11.7: form opens from its button
    pg.evaluate("document.getElementById('analyze-btn').hidden = false")  # Add Profile button hidden Dec 2026; the code still works
    # Storyteller's Background is open by default since rev11.1
    pg.locator('#bg-entry-grid select[data-bg-new="age_band"]').select_option('18_29'); pg.locator('#bg-entry-grid select[data-bg-new="children_home"]').select_option('yes')
    pg.fill('#p-name', 'Test, renter'); pg.fill('#p-desc', 'A young renter talks about the clinic.'); pg.click('#analyze-btn'); pg.wait_for_timeout(600)
    last = pg.locator('.roster-row').last; lid = last.get_attribute('data-id'); last.click(); pg.wait_for_timeout(200)
    g = pg.locator(f'[data-bg-for="{lid}"]')
    print('new story background:', pg.locator('.roster-row').last.locator('.roster-name').inner_text(), '| age', g.locator('[data-bg-value="age_band"]').inner_text(), '| children', g.locator('[data-bg-value="children_home"]').inner_text(), '| connectedness', g.locator('[data-bg-value="connectedness"]').inner_text(), '| tag', g.locator('xpath=..').locator('h4').inner_text())
    print('entry reset:', pg.locator('#bg-entry-grid select[data-bg-new="age_band"]').input_value())
    with pg.expect_download() as dl: pg.click('#export-btn')
    data = json.loads(open(dl.value.path()).read())
    lastp = data['profiles'][-1]
    print('export:', data['schema'], '| has background:', 'background' in lastp, lastp.get('background', {}).get('age_band'), lastp.get('backgroundSource'), '| first inferred:', data['profiles'][0].get('backgroundSource'))
    b.close()
# ---- independent check ----
GRAD = ['r2','r8','r12','r21','r24']
def bgx(p):
    d = bgm.background(p['id'], 1)
    if d['education'] == 'ba_plus': d['education'] = 'graduate_degree' if p['id'] in GRAD else 'college_degree'
    return d
work = lambda p: bgx(p)['work'] in ('hourly', 'gig')  # both now 'Hourly or gig work'
spa = lambda p: bgx(p)['language'] == 'spanish'
print('PYTHON hourly|gig n =', len([p for p in W1 if work(p)]), [p['name'].split(',')[0] for p in W1 if work(p)])
print('PYTHON AND spanish n =', len([p for p in W1 if work(p) and spa(p)]), [p['name'].split(',')[0] for p in W1 if work(p) and spa(p)])
print('PYTHON OR spanish n =', len([p for p in W1 if work(p) or spa(p)]))
print('PYTHON bachelor+ n =', len([p for p in W1 if bgx(p)['education'] in ('graduate_degree', 'college_degree')]))
from collections import Counter
print('PYTHON work counts:', dict(Counter(bgx(p)['work'] for p in W1)))
print('PYTHON education counts:', dict(Counter(bgx(p)['education'] for p in W1)))
print('PYTHON language counts:', dict(Counter(bgx(p)['language'] for p in W1)))
print('ERRORS:', errors or 'none')
