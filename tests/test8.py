"""Click-a-dot test: load Carmel Wave 1 via mock Supabase, click dots, drag, keyboard, step, roster jump."""
import json, sys
from playwright.sync_api import sync_playwright
page, coded, outdir = sys.argv[1], sys.argv[2], sys.argv[3]
W1 = json.load(open(coded))['profiles']
rows = [{"profile_key": p['id'], "panel_code": 'CAR-P%02d' % (i+1), "sort_order": i, "name": p['name'], "description": p['desc'],
  "focus_domain": p['focusDomain'], "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p['personaSummary'],
  "domain_scores": p['domainScores'], "mechanisms": p['mechanisms'], "pivotal_mechanism": p['pivotalMechanism'], "trust_basis": p['trustBasis'],
  "trust_story": p['trustStory'], "repair_condition": p['repairCondition'], "ai_coding": None, "human_review": p.get('humanReview'), "collected_on": None}
  for i, p in enumerate(W1)]
comm = {"id": "c1", "name": "Carmel", "description": "Demo", "ctp_waves": [{"id": "w1", "wave_number": 1, "label": "Wave 1", "fielded_start": None,
  "fielded_end": None, "notes": None, "schema_version": "x", "centroid": {"spatial": 43, "infoLevel": 58, "focusDomain": "economic_opportunity"},
  "synthesis": None, "field_validation": None, "ctp_profiles": [{"count": 25}]}]}
errors = []
def run(mobile):
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        ctx = b.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True, device_scale_factor=2) if mobile else b.new_context(viewport={'width': 1300, 'height': 950})
        pg = ctx.new_page()
        pg.on('pageerror', lambda e: errors.append(('mobile ' if mobile else '') + str(e)))
        pg.route('https://fonts.**', lambda r: r.abort())
        pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', lambda r: r.fulfill(status=200, content_type='application/json',
            body=json.dumps([comm] if 'ctp_communities' in r.request.url else rows)))
        pg.goto('file://' + page)
        pg.click('#demo-btn'); pg.wait_for_timeout(300); pg.click('#db-load-btn'); pg.wait_for_timeout(700)
        print(('MOBILE ' if mobile else 'DESKTOP ') + 'markers:', pg.locator('#marker-layer .marker').count())
        if not mobile:
            # rev11.14: the cube opens facing front, where dots at different depths can overlap; turn it first, as a user would
            sb = pg.locator('#stage-wrap').bounding_box(); sx, sy = sb['x'] + 20, sb['y'] + 20
            pg.mouse.move(sx, sy); pg.mouse.down(); pg.mouse.move(sx + 44, sy - 2, steps=4); pg.mouse.move(sx + 88, sy - 5, steps=4); pg.mouse.up(); pg.wait_for_timeout(200)
            # 1. click a dot (Rosa)
            mk = pg.locator('#marker-layer .marker[data-pid="r1"]'); mk.scroll_into_view_if_needed()
            box = mk.bounding_box(); pg.mouse.move(box['x']+box['width']/2, box['y']+box['height']/2); pg.mouse.down(); pg.mouse.up(); pg.wait_for_timeout(300)
            print('open after click:', pg.locator('#story-dialog').evaluate('d => d.open'), '|', pg.locator('#story-title').inner_text(), '|', pg.locator('.story-title .meta').inner_text())
            print('story text starts:', pg.locator('.story-text').inner_text()[:70].replace('\n', ' '))
            print('domains:', pg.locator('.story-dom').count(), '| mechs:', pg.locator('.story-mechs span').all_inner_texts())
            print('dot highlighted:', pg.locator('#marker-layer .marker.selected').get_attribute('data-pid'))
            pg.locator('#story-dialog').screenshot(path=outdir + '/story_card.png')
            # 2. step with arrow key
            pg.keyboard.press('ArrowRight'); pg.wait_for_timeout(200)
            print('after ArrowRight:', pg.locator('#story-title').inner_text(), '| selected:', pg.locator('#marker-layer .marker.selected').get_attribute('data-pid'))
            # 3. Escape closes, focus back on a marker
            pg.keyboard.press('Escape'); pg.wait_for_timeout(200)
            print('closed:', not pg.locator('#story-dialog').evaluate('d => d.open'), '| focus on marker:', pg.evaluate("document.activeElement && document.activeElement.dataset ? document.activeElement.dataset.pid : null"))
            # 4. drag across a dot rotates, does not open
            pg.locator('#marker-layer .marker[data-pid="r2"]').scroll_into_view_if_needed()
            st0 = pg.locator('#cube-stage').get_attribute('style')
            box = pg.locator('#marker-layer .marker[data-pid="r2"]').bounding_box()
            pg.mouse.move(box['x']+9, box['y']+9); pg.mouse.down(); pg.mouse.move(box['x']+80, box['y']+40, steps=6); pg.mouse.up(); pg.wait_for_timeout(200)
            print('drag rotated:', st0 != pg.locator('#cube-stage').get_attribute('style'), '| dialog opened by drag:', pg.locator('#story-dialog').evaluate('d => d.open'))
            # 5. keyboard: focus a marker and press Enter
            pg.locator('#marker-layer .marker[data-pid="r6"]').focus(); pg.keyboard.press('Enter'); pg.wait_for_timeout(200)
            print('Enter opens:', pg.locator('#story-title').inner_text())
            # 6. review in roster
            pg.click('[data-story-roster]'); pg.wait_for_timeout(500)
            print('roster expanded:', pg.locator('.roster-row.expanded').get_attribute('data-id'), '| dialog open:', pg.locator('#story-dialog').evaluate('d => d.open'))
            # 7. community center
            c = pg.locator('#marker-layer .marker.centroid')
            if c.count():
                c.scroll_into_view_if_needed(); bx = c.bounding_box(); pg.mouse.move(bx['x']+bx['width']/2, bx['y']+bx['height']/2); pg.mouse.down(); pg.mouse.up(); pg.wait_for_timeout(200)
                print('center card:', pg.locator('#story-title').inner_text(), '|', pg.locator('.story-center p').first.inner_text()[:90])
                pg.keyboard.press('Escape')
            # 8. hint present
            print('hint:', pg.locator('.cube-click-hint').inner_text())
        else:
            mk = pg.locator('#marker-layer .marker[data-pid="r3"]'); mk.scroll_into_view_if_needed()
            bx = mk.bounding_box(); pg.touchscreen.tap(bx['x']+bx['width']/2, bx['y']+bx['height']/2); pg.wait_for_timeout(400)
            print('tap opens:', pg.locator('#story-dialog').evaluate('d => d.open'), '|', pg.locator('#story-title').inner_text())
            dw = pg.locator('#story-dialog').bounding_box(); print('dialog fits width:', round(dw['width']), '<=', 390 - 32)
            pg.screenshot(path=outdir + '/story_mobile.png')
        b.close()
run(False); run(True)
print('ERRORS:', errors or 'none')
