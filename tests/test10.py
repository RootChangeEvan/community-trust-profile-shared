import re
"""The app opens with the Carmel demo (Wave 1) already loaded and labelled as demo data.
Usage: python3 tests/test10.py index.html data/demo25_coded.json"""
import json, sys
from playwright.sync_api import sync_playwright
page, coded = sys.argv[1], sys.argv[2]
d = json.load(open(coded))
comm = {"id": "c1", "name": "Carmel", "description": "Demo", "is_demo": True, "ctp_waves": [
  {"id": "w2", "wave_number": 2, "label": "Wave 2", "notes": None, "schema_version": d['schema'], "centroid": None, "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 3}]},
  {"id": "w1", "wave_number": 1, "label": "Wave 1", "notes": None, "schema_version": d['schema'], "centroid": d['centroid'], "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": len(d['profiles'])}]}]}
rows = [{"profile_key": p['id'], "sort_order": i, "name": p['name'], "description": p['desc'], "focus_domain": p['focusDomain'],
         "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'], "domain_scores": p['domainScores'],
         "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
         "trust_story": p['trustStory'], "repair_condition": p['repairCondition']} for i, p in enumerate(d['profiles'])]
fails = []
def check(name, ok, got=''):
    print(('PASS ' if ok else 'FAIL ') + name, got); ok or fails.append(name)
def open_page(pw, offline=False):
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1300, 'height': 1000})
    errs, dialogs, urls = [], [], []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('dialog', lambda dl: (dialogs.append(dl.message), dl.accept()))
    pg.route('https://fonts.**', lambda r: r.abort())
    pg.route('**/functions/v1/anthropic-proxy', lambda r: r.abort())
    def rest(r):
        urls.append(r.request.url)
        if offline: return r.abort()
        body = [comm] if 'ctp_communities' in r.request.url else (rows[:3] if 'wave_id=eq.w2' in r.request.url else rows)
        r.fulfill(status=200, content_type='application/json', body=json.dumps(body))
    pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', rest)
    pg.goto('file://' + page); pg.wait_for_timeout(700)
    return b, pg, errs, dialogs, urls
with sync_playwright() as pw:
    b, pg, errs, dialogs, urls = open_page(pw)
    n = len(d['profiles'])
    check('opens with every Wave 1 story', pg.locator('.roster-row').count() == n, pg.locator('#roster-count').inner_text())
    check('asks Supabase for the demo community (Alder Bend since Dec 10) by name', any('name=eq.Alder%20Bend' in u for u in urls))
    check('loads Wave 1, not the newest wave', any('wave_id=eq.w1' in u for u in urls) and not any('wave_id=eq.w2' in u for u in urls))
    check('community name filled in', pg.input_value('#community-name') == 'Carmel')
    note = pg.locator('#demo-note')
    check('demo label shown', note.is_visible() and 'Demo data' in note.inner_text() and 'not real residents' in note.inner_text(), note.inner_text())
    check('cube has a dot per story', pg.locator('#marker-layer .marker:not(.centroid)').count() == n)
    check('new axis labels', pg.inner_text('#tag-x-lo') == 'YOUTH' and pg.inner_text('#tag-x-hi') == 'SENIOR' and pg.inner_text('#tag-y-hi') == 'DEEPLY CONNECTED' and pg.inner_text('#tag-y-lo') == 'ISOLATED')
    check('mechanism and fault line panels removed', not pg.locator('.mechanism-panel').is_visible() and not pg.locator('.faultline-panel').is_visible())
    pg.locator('#marker-layer .marker[data-pid="r22"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(300)  # rev11.14: front view can stack dots, so open this one directly
    place = pg.locator('.story-place').inner_text()
    check('story card: old demo connection value (few ties/isolated carried over), age not stated in this mock', 'Isolated' in place and 'Not stated' in place, place.replace('\n', ' | '))
    check('dot with an unstated answer is hollow', 'unplaced' in pg.locator('#marker-layer .marker[data-pid="r22"]').get_attribute('class'))
    check('story card: no trust mechanisms', 'echanism' not in pg.locator('#story-dialog').inner_text().lower() and pg.locator('#story-dialog .story-mechs').count() == 0)
    pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
    # Dec 2026: trust mechanisms hidden everywhere, Add Profile panel hidden, wider gender list
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    vis = pg.evaluate("document.body.innerText")
    check('no trust mechanisms anywhere on screen', 'mechanism' not in vis.lower(), [l for l in vis.split('\n') if 'mechanism' in l.lower()][:3])
    check('rev11.7: section 2 shows only its button at first', pg.locator('section.profile-step').is_visible() and pg.locator('#profile-toggle').is_visible() and pg.locator('#profile-form').is_hidden() and pg.locator('#p-name').is_hidden() and pg.locator('#bg-entry').is_hidden())
    pg.click('#profile-toggle'); pg.wait_for_timeout(100)
    check('rev11.7: button opens the whole form', pg.locator('#p-name').is_visible() and pg.locator('#p-desc').is_visible() and pg.locator('#bg-entry').is_visible() and pg.get_attribute('#profile-toggle', 'aria-expanded') == 'true')
    check('rev11.7: Add Profile to Community button shows with the form', pg.locator('#analyze-btn').is_visible())
    pg.click('#profile-toggle'); pg.wait_for_timeout(100)
    check('rev11.7: button closes the form again', pg.locator('#profile-form').is_hidden() and pg.locator('#analyze-btn').is_hidden() and pg.inner_text('#profile-toggle') == 'Add an Individual Profile')
    pg.click('#profile-toggle'); pg.wait_for_timeout(100)
    pg.locator('.roster-row').first.click(); pg.wait_for_timeout(200)
    gopts = pg.locator('#bg-entry-grid select[data-bg-new="gender"] option').all_text_contents()
    check('gender options', gopts == ['Not stated', 'Man', 'Woman', 'Other'], gopts)
    gchips = [re.sub(r'\s*\d+$', '', t) for t in pg.locator('.bgx-card', has=pg.locator('h4', has_text='Gender')).locator('.bgx-chip').all_inner_texts()]
    check('gender chips in Explore', gchips == ['Man', 'Woman', 'Other', 'Not stated'], gchips)
    check('change over time panel removed', pg.locator('#change-panel').is_hidden())
    # switching wave from the untouched demo needs no confirmation
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    pg.select_option('#db-community', label=[o for o in pg.locator('#db-community option').all_inner_texts() if 'Wave 2' in o][0])
    pg.click('#db-load-btn'); pg.wait_for_timeout(500)
    check('switch wave without a confirm', pg.locator('.roster-row').count() == 3 and not dialogs, str(dialogs))
    check('label stays on for demo wave', note.is_visible())
    # clearing hides the label
    pg.click('#clear-btn'); pg.wait_for_timeout(200)
    check('clear hides label', not note.is_visible() and pg.locator('.roster-row').count() == 0)
    check('no page errors', not errs, str(errs)); b.close()

    # after the person changes the demo, replacing it still asks first
    b, pg, errs, dialogs, urls = open_page(pw)
    pg.locator('.roster-remove').first.click(); pg.wait_for_timeout(200)
    pg.click('#demo-btn'); pg.wait_for_timeout(300); pg.click('#db-load-btn'); pg.wait_for_timeout(500)
    check('edited roster: confirm before replacing', len(dialogs) == 1 and 'replace the %d profiles' % (n - 1) in dialogs[0], str(dialogs))
    b.close()

    # Supabase unreachable: app opens empty as before, no errors
    b, pg, errs, dialogs, urls = open_page(pw, offline=True)
    check('offline: roster empty', pg.locator('.roster-row').count() == 0 and not pg.locator('#demo-note').is_visible())
    check('offline: no page errors', not errs, str(errs)); b.close()
print('ALL PASS' if not fails else 'FAILED: ' + ', '.join(fails))
sys.exit(1 if fails else 0)
