"""Hidden waves: Carmel Wave 2 stays in the database but the app ignores it.
Usage: python3 tests/test11.py index.html data/demo25_coded.json"""
import json, sys
from playwright.sync_api import sync_playwright
page, coded = sys.argv[1], sys.argv[2]
d = json.load(open(coded))
W2 = 'bd232da7-4b65-46d6-9791-bc7bc1f5a172'
comm = {"id": "c1", "name": "Carmel", "description": "Demo", "is_demo": True, "ctp_waves": [
  {"id": W2, "wave_number": 2, "label": "Wave 2 (illustrative)", "schema_version": d['schema'], "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 21}]},
  {"id": "w1", "wave_number": 1, "label": "Wave 1", "schema_version": d['schema'], "centroid": d['centroid'], "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 25}]}]}
rows = [{"profile_key": p['id'], "sort_order": i, "name": p['name'], "description": p['desc'], "focus_domain": p['focusDomain'], "info_level": p['infoLevel'], "spatial": p['spatial'],
         "persona_summary": p['personaSummary'], "domain_scores": p['domainScores'], "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
         "trust_story": p['trustStory'], "repair_condition": p['repairCondition']} for i, p in enumerate(d['profiles'])]
asked, errs, fails = [], [], []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page()
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.route('https://fonts.**', lambda r: r.abort()); pg.route('**/anthropic-proxy', lambda r: r.abort())
    def rest(r):
        asked.append(r.request.url)
        r.fulfill(status=200, content_type='application/json', body=json.dumps([comm] if 'ctp_communities' in r.request.url else rows))
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', rest)
    pg.goto('file://' + page); pg.wait_for_timeout(700)
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    opts = pg.locator('#db-community option').all_inner_texts()
    for name, ok in [('opens with Wave 1 (25)', pg.locator('.roster-row').count() == 25),
                     ('picker lists only Wave 1 (one option, 25 stories)', len(opts) == 1 and '25 stories' in opts[0] and 'Wave 2' not in opts[0]),
                     ('never asks for Wave 2 stories', not any(W2 in u for u in asked)),
                     ('no page errors', not errs)]:
        print(('PASS ' if ok else 'FAIL ') + name, opts if 'picker' in name else ''); ok or fails.append(name)
    b.close()
print('ALL PASS' if not fails else 'FAILED')
sys.exit(1 if fails else 0)
