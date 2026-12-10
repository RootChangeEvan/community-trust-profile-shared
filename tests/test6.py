"""End-to-end headless test of the four-domain tool with mocked Supabase REST and mocked Claude proxy.
Usage: python3 test5.py page.html coded.json outdir"""
import json, sys, re
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright
page, coded, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
d = json.load(open(coded))
CID = 'c6fb2981-f02b-4823-84b2-27a6dafba990'
W1, W2 = 'w1', 'w2'
community = {"id": CID, "name": "Carmel", "description": "Demo community of 25 illustrative resident stories (four domains)",
  "ctp_waves": [
    {"id": W1, "wave_number": 1, "label": "Wave 1", "fielded_start": None, "fielded_end": None, "notes": "Initial wave", "schema_version": d['schema'], "centroid": d['centroid'], "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 25}]},
    {"id": W2, "wave_number": 2, "label": "Wave 2", "fielded_start": "2027-03-01", "fielded_end": "2027-03-20", "notes": None, "schema_version": d['schema'], "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 3}]}]}
rows = [{"profile_key": p['id'], "sort_order": i, "name": p['name'], "description": p['desc'], "focus_domain": p['focusDomain'],
         "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'], "domain_scores": p['domainScores'],
         "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
         "trust_story": p['trustStory'], "repair_condition": p['repairCondition'], "ai_coding": None, "human_review": p.get('humanReview'),
         "panel_code": 'CAR-P%02d' % (i+1), "collected_on": None}
        for i, p in enumerate(d['profiles'])]
rows2 = [dict(r, spatial=min(100, r['spatial']+10)) for r in rows[:3]]
seen = []
errors, prompts = [], []
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 1000})
    pg.on('pageerror', lambda e: errors.append(str(e)))
    pg.route('https://fonts.**', lambda r: r.abort())
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**',
             lambda r: (seen.append(r.request.url), r.fulfill(status=200, content_type='application/json',
                                 body=json.dumps([community] if urlparse(r.request.url).path.endswith('ctp_communities') else (rows2 if 'wave_id=eq.w2' in r.request.url else rows)))))
    def claude(route):
        body = json.loads(route.request.post_data); prompts.append((body['system'], body['messages'][0]['content'], body['max_tokens']))
        prompt = body['messages'][0]['content']
        if 'Persona profile:' in prompt:
            res = {"domain_scores": {k: {"score": 40, "anchor": 40, "confidence": "medium", "evidence_status": "directional", "evidence": "x", "direct_evidence": True, "behavioral_evidence": False, "generalization_risk": "medium"} for k in ['public_safety','health','education','economic_opportunity']},
                   "focus_domain": "health", "focus_rationale": "x", "info_level": 50, "spatial": 30, "persona_summary": "Test persona.",
                   "mechanisms": {"competence": {"status": "affirmed", "evidence": "ok"}, "candor": {"status": "violated", "evidence": "spin"}, "fairness": {"status": "absent", "evidence": ""}, "accountability": {"status": "absent", "evidence": ""}, "voice": {"status": "absent", "evidence": ""}, "care": {"status": "absent", "evidence": ""}},
                   "pivotal_mechanism": "candor", "trust_basis": "competence", "trust_story": "A story.", "repair_condition": "A repair."}
        else:
            ids = re.findall(r'id "([^"]+)"', prompt)
            res = {"focus_domain": "economic_opportunity", "focus_rationale": "x", "community_summary": "Summary.", "cohort_recommendation": "c",
                   "trusted_messenger_strategy": "t", "risk_note": "r", "monitor_functions": [{"function": "Produce Community Trust Audits", "application": "a"}],
                   "audit_questions": ["q1", "q2", "q3"], "mechanism_summary": "Fairness and candor drive distrust.",
                   "fault_lines": [{"candidate_id": ids[0] if ids else "none", "name": "Who gets the straight story", "statement": "s", "mechanism": "candor", "side_a": "a", "side_b": "b", "bridge": "br"}]}
        route.fulfill(status=200, content_type='application/json', body=json.dumps({"content": [{"type": "text", "text": json.dumps(res)}]}))
    pg.route('**/functions/v1/anthropic-proxy', claude)

    pg.goto('file://' + page)
    print('axis key:', pg.locator('.axis-key-row').first.inner_text().replace('\n', ' '), '| x-hi tag:', pg.locator('#tag-x-hi').inner_text())
    print('slabs:', pg.locator('.domain-slab').count(), '| legend:', pg.locator('.legend-item').all_inner_texts())
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    print('picker:', pg.locator('#db-community option').all_inner_texts())
    pg.select_option('#db-community', label=[o for o in pg.locator('#db-community option').all_inner_texts() if 'Wave 1' in o][0])
    pg.click('#db-load-btn'); pg.wait_for_timeout(600)
    print('count tag:', pg.locator('#roster-count').inner_text(), '| first row:', pg.locator('.roster-name').first.inner_text())
    print('roster:', pg.locator('.roster-row').count(), '| matrix rows:', pg.locator('.mech-matrix tbody tr').count(), '| pivotal:', pg.locator('.mcell.pivotal').count())
    print('signals:', [t[:160] for t in pg.locator('.mech-signal p').all_inner_texts()])
    print('fault cards:', pg.locator('.fl-card h4').all_inner_texts())
    print('progress:', pg.locator('#progress-label').inner_text(), '|', pg.locator('#generate-hint').inner_text())
    # The Trust Mechanisms and Fault Lines panels are removed from the page (Dec 2026)
    print('mech/fault panels shown:', pg.locator('.mechanism-panel').is_visible(), pg.locator('.faultline-panel').is_visible())
    pg.click('#generate-btn'); pg.wait_for_timeout(800)
    print('named:', pg.locator('.fl-card.named .nm-title').all_inner_texts(), '| rec h3:', pg.locator('.rec-section h3').all_inner_texts())
    print('scope pill:', [t for t in pg.locator('.coord-pill').all_inner_texts() if 'SCOPE' in t], '| button:', pg.locator('#generate-btn').inner_text())
    print('axes note:', pg.locator('#rec-axes-note').inner_text() if pg.locator('#rec-axes-note').count() else 'MISSING'); pg.select_option('#axis-x-select', 'education'); pg.wait_for_timeout(100); print('axes note after X=education:', pg.locator('#rec-axes-note').inner_text()[:80])
    # add a new profile through the AI path
    pg.click('#profile-toggle')  # rev11.7: form opens from its button
    pg.evaluate("document.getElementById('analyze-btn').hidden = false")  # Add Profile button hidden Dec 2026; the code still works
    pg.fill('#p-name', 'Test, tester'); pg.fill('#p-desc', 'A resident with a story about a clinic.')
    pg.click('#analyze-btn'); pg.wait_for_timeout(600)
    last = pg.locator('.roster-row').last.inner_text().replace('\n', ' | ')
    print('new row:', last, '| roster:', pg.locator('.roster-row').count())
    # load wave 2 and confirm it replaces the roster
    pg.on('dialog', lambda dlg: dlg.accept())
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    pg.select_option('#db-community', label=[o for o in pg.locator('#db-community option').all_inner_texts() if 'Wave 2' in o][0])
    pg.click('#db-load-btn'); pg.wait_for_timeout(500)
    print('wave2 count tag:', pg.locator('#roster-count').inner_text(), '| rows:', pg.locator('.roster-row').count())
    print('profile requests:', [u.split('?')[1][:40] for u in seen if 'ctp_profiles?' in u])
    b.close()
sysp, ind, mt = [p for p in prompts if "Persona profile:" in p[1]][0]
print('INDIVIDUAL prompt: mechanisms field', '"mechanisms"' in ind, '| 4 domain keys', all(k in ind for k in ['public_safety','health','education','economic_opportunity']), '| max_tokens', mt)
print('SYSTEM: four domains', 'FOUR TRUST DOMAINS' in sysp, '| mechanism rubric', 'TRUST MECHANISMS' in sysp, '| transnational', 'transnational' in sysp.lower(), '| scale', re.search(r'~50 = regional;[^)]*\)', sysp).group(0))
syn = [p for p in prompts if 'Number of individual profiles' in p[1]][0][1]
import statistics
sds = []
for k in ['public_safety','health','education','economic_opportunity']:
    sc = [q['domainScores'][k]['score'] for q in d['profiles'] if q['domainScores'][k].get('evidence_status') != 'insufficient']
    if sc: sds.append(round(statistics.stdev(sc) * 10) / 10 if len(sc) > 1 else 0)
expect = round(sum(sds) / len(sds) * 10) / 10
mi = re.search(r'average stdev across all (\d+) domains with evidence\): ([\d.]+)', syn)
print('DISPERSION index (domains only):', mi.group(2), '| independent:', expect, '| match', float(mi.group(2)) == expect, '| old axes in synthesis prompt:', bool(re.search(r'discernment|spatial scope|info_level', syn, re.I)))
print('SYNTHESIS: measures', mi.group(1), '| mech block', 'MECHANISM CODING (25 of 25' in syn, '| candidates', len(re.findall(r'id "', syn)))
for w in ['political', 'interpersonal', 'authority', 'medical', 'civic', 'media']:
    if re.search(r'\b' + w + r'\b', sysp + syn + ind): print('LEFTOVER old domain word in prompts:', w)
print('ERRORS:', errors or 'none')
