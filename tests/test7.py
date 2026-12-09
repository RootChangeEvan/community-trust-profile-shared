"""Headless test of the Change Over Time panel with real Wave 1 + Wave 2 data behind a mock Supabase.
Usage: python3 test7.py page.html wave1.json wave2.json outdir"""
import json, sys, math, re
from playwright.sync_api import sync_playwright
page, f1, f2, outdir = sys.argv[1:5]
W1 = json.load(open(f1))['profiles']; W2 = json.load(open(f2))['profiles']
for i, p in enumerate(W1): p.setdefault('panelCode', 'CAR-P%02d' % (i + 1))
def rows(P): return [{"profile_key": p['id'], "panel_code": p['panelCode'], "sort_order": i, "name": p['name'], "description": p['desc'],
    "focus_domain": p['focusDomain'], "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'],
    "domain_scores": p['domainScores'], "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
    "trust_story": p['trustStory'], "repair_condition": p['repairCondition'], "ai_coding": None, "human_review": p.get('humanReview'), "collected_on": None} for i, p in enumerate(P)]
R1, R2 = rows(W1), rows(W2)
comm = {"id": "c1", "name": "Carmel", "description": "Demo", "ctp_waves": [
  {"id": "w1", "wave_number": 1, "label": "Wave 1", "fielded_start": None, "fielded_end": None, "notes": None, "schema_version": "x", "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": len(R1)}]},
  {"id": "w2", "wave_number": 2, "label": "Wave 2 (illustrative)", "fielded_start": None, "fielded_end": None, "notes": "Illustrative", "schema_version": "x", "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": len(R2)}]}]}
errors, ai_prompts = [], []
def rest(route):
    u = route.request.url
    body = [comm] if 'ctp_communities' in u else (R2 if 'wave_id=eq.w2' in u else R1)
    route.fulfill(status=200, content_type='application/json', body=json.dumps(body))
def claude(route):
    b = json.loads(route.request.post_data); ai_prompts.append(b['messages'][0]['content'])
    res = {"headline": "Health and schools gained trust; economic trust split.", "what_changed": "x", "why": ["a", "b"], "watch": ["c", "d"], "caution": "e"}
    route.fulfill(status=200, content_type='application/json', body=json.dumps({"content": [{"type": "text", "text": json.dumps(res)}]}))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 1000})
    pg.on('pageerror', lambda e: errors.append(str(e))); pg.on('dialog', lambda d: d.accept())
    pg.route('https://fonts.**', lambda r: r.abort())
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', rest)
    pg.route('**/functions/v1/anthropic-proxy', claude)
    pg.goto('file://' + page)
    # The panel is removed from the page (Dec 2026) but its code is kept; show it so its numbers stay checked.
    print('panel hidden on the page:', pg.locator('#change-panel').is_hidden())
    pg.evaluate("document.getElementById('change-panel').hidden = false")
    print('before load:', pg.locator('#change-content').inner_text())
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    pg.select_option('#db-community', label=[o for o in pg.locator('#db-community option').all_inner_texts() if 'Wave 2' in o][0])
    pg.click('#db-load-btn'); pg.wait_for_timeout(500)
    print('controls from/to:', pg.locator('#chg-from').input_value(), pg.locator('#chg-to').input_value())
    pg.click('#chg-go'); pg.wait_for_timeout(700)
    print('strip:', pg.locator('.change-strip').inner_text().replace('\n', ' | '))
    print('headlines:'); [print('  -', t) for t in pg.locator('.change-headlines li').all_inner_texts()]
    print('community meta:', [t.replace('\n', ' ') for t in pg.locator('.dumbbell-meta').all_inner_texts()])
    print('tabs:', pg.locator('.change-tabs button').all_inner_texts())
    print('slope lines:', pg.locator('.slope-svg g').count(), '| movers:', len(pg.locator('.mover-list .mv').all_inner_texts()))
    print('mech rows:', [t.replace('\t', ' | ') for t in pg.locator('.mech-change tbody tr').all_inner_texts()])
    pg.locator('#change-panel').screenshot(path=outdir + '/change_full.png')
    pg.locator('.change-tabs button', has_text='Economic').click(); pg.wait_for_timeout(200)
    print('econ movers:', [t.replace('\n', ' ') for t in pg.locator('.mover-list .mv').all_inner_texts()])
    pg.locator('.slope-wrap').screenshot(path=outdir + '/change_slope_econ.png')
    pg.click('#chg-ai-btn'); pg.wait_for_timeout(500)
    print('AI out:', pg.locator('.change-ai h4').inner_text() if pg.locator('.change-ai h4').count() else pg.locator('#chg-ai-status').inner_text())
    # same-wave guard
    pg.select_option('#chg-from', '1'); pg.click('#chg-go'); pg.wait_for_timeout(200)
    print('same-wave guard:', pg.locator('#change-content').inner_text())
    b.close()

# ---- independent check in Python ----
D = ['public_safety', 'health', 'education', 'economic_opportunity']
def ev(p, d): e = p['domainScores'][d]; return None if e['evidence_status'] == 'insufficient' else e['score']
def sd(x):
    if len(x) < 2: return 0
    m = sum(x) / len(x); return math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - 1))
m1 = {p['panelCode']: p for p in W1}
print('PYTHON CHECK')
for d in D:
    a = [ev(p, d) for p in W1 if ev(p, d) is not None]; c = [ev(p, d) for p in W2 if ev(p, d) is not None]
    pairs = [(ev(m1[p['panelCode']], d), ev(p, d)) for p in W2 if p['panelCode'] in m1 and ev(p, d) is not None and ev(m1[p['panelCode']], d) is not None]
    ds = [y - x for x, y in pairs]
    md = sum(ds) / len(ds); se = sd(ds) / math.sqrt(len(ds))
    ca, cb = sum(a)/len(a), sum(c)/len(c); cse = math.sqrt(sd(a)**2/len(a) + sd(c)**2/len(c))
    print(f"  {d}: community {round(ca)}->{round(cb)} d={cb-ca:+.1f} real={abs(cb-ca)>=5 and abs(cb-ca)>2*cse} sd {round(sd(a))}->{round(sd(c))} | panel n={len(ds)} mean {md:+.1f} real={abs(md)>=5 and abs(md)>2*se} up={sum(x>=10 for x in ds)} down={sum(x<=-10 for x in ds)}")
print('AI prompt has facts:', bool(ai_prompts) and 'RETURNING RESIDENTS' in ai_prompts[0] and 'MOVERS AND THEIR LATEST TRUST STORIES' in ai_prompts[0])
print('ERRORS:', errors or 'none')
