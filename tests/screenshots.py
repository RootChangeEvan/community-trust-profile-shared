import json, sys
import os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT,'data')); import background as bgm
from playwright.sync_api import sync_playwright
page=os.path.join(ROOT,'index.html'); out=os.path.join(ROOT,'screenshots'); os.makedirs(out, exist_ok=True)
def rows_for(profiles, wave):
    return [{"profile_key": p['id'], "panel_code": p.get('panelCode') or 'CAR-P%02d' % (i+1), "sort_order": i, "name": p['name'], "description": p['desc'],
      "focus_domain": p['focusDomain'], "info_level": p['infoLevel'], "spatial": p['spatial'], "persona_summary": p.get('personaSummary'),
      "domain_scores": p['domainScores'], "mechanisms": p['mechanisms'], "pivotal_mechanism": p.get('pivotalMechanism'), "trust_basis": p.get('trustBasis'),
      "trust_story": p.get('trustStory'), "repair_condition": p.get('repairCondition'), "ai_coding": None, "human_review": p.get('humanReview'),
      "collected_on": None, "background": bgm.background(p['id'], wave), "background_source": "inferred"} for i, p in enumerate(profiles)]
W1=json.load(open(os.path.join(ROOT,'data','demo25_coded.json')))['profiles']; w2=json.load(open(os.path.join(ROOT,'data','wave2.json'))); W2=w2['profiles'] if isinstance(w2,dict) else w2
R1=rows_for(W1,1); R2=rows_for(W2,2)
comm={"id":"c1","name":"Carmel","description":"Demo","ctp_waves":[
 {"id":"w1","wave_number":1,"label":"Wave 1","fielded_start":None,"fielded_end":None,"notes":None,"schema_version":"x","centroid":None,"synthesis":None,"field_validation":None,"ctp_profiles":[{"count":len(R1)}]},
 {"id":"w2","wave_number":2,"label":"Wave 2 (illustrative)","fielded_start":None,"fielded_end":None,"notes":"Illustrative","schema_version":"x","centroid":None,"synthesis":None,"field_validation":None,"ctp_profiles":[{"count":len(R2)}]}]}
def rest(r):
    u=r.request.url; body=[comm] if 'ctp_communities' in u else (R2 if 'wave_id=eq.w2' in u else R1)
    r.fulfill(status=200,content_type='application/json',body=json.dumps(body))
def setup(b, vp, mobile=False):
    pg=b.new_page(viewport=vp, is_mobile=mobile, device_scale_factor=2 if mobile else 1)
    pg.route('https://fonts.**', lambda r: r.abort()); pg.route('https://lqlxszrjmmnjpmvamete.supabase.co/rest/v1/**', rest)
    pg.route('**/functions/v1/anthropic-proxy', lambda r: r.abort())
    pg.goto('file://'+page); return pg
def load(pg, wave2=False):
    pg.click('#demo-btn'); pg.wait_for_timeout(300)
    if wave2:
        pg.select_option('#db-community', label=[o for o in pg.locator('#db-community option').all_inner_texts() if 'Wave 2' in o][0])
    pg.click('#db-load-btn'); pg.wait_for_timeout(800)
with sync_playwright() as pw:
    b=pw.chromium.launch()
    pg=setup(b,{'width':1300,'height':950}); pg.screenshot(path=out+'/01_desktop_empty.png',full_page=True)
    load(pg); pg.screenshot(path=out+'/02_desktop_loaded_full.png',full_page=True)
    for cls,name in [('cube-panel','03_cube'),('dispersion-panel','04_trust_by_domain'),('mechanism-panel','05_mechanisms'),('faultline-panel','06_faultlines'),('bgx-panel','07_background'),('rec-panel','08_hypothesis'),('field-validation-panel','09_validate'),('roster-panel','10_roster'),('profile-step','11_add_profile'),('community-step','12_community')]:
        pg.locator('section.'+cls).first.screenshot(path=f'{out}/{name}.png')
    pg.locator('.roster-row').nth(2).click(); pg.wait_for_timeout(200); pg.locator('section.roster-panel').screenshot(path=out+'/13_roster_detail.png')
    pg.locator('#marker-layer .marker:not(.centroid)').nth(0).click(force=True); pg.wait_for_timeout(300); pg.screenshot(path=out+'/14_story_card.png'); pg.keyboard.press('Escape')
    g=pg.locator('.bgx-group',has_text='Work'); g.locator('.bgx-chip',has_text='Hourly').click(); g.locator('.bgx-chip',has_text='Gig').click(); pg.wait_for_timeout(200)
    pg.locator('#bgx-panel').screenshot(path=out+'/15_background_filtered.png'); pg.locator('section.cube-panel').screenshot(path=out+'/16_cube_filtered.png')
    pg.locator('.bgx-group',has_text='Main language').locator('.bgx-chip',has_text='Spanish').click(); pg.wait_for_timeout(200)
    pg.locator('#bgx-panel').screenshot(path=out+'/17_background_narrowed.png')
    pg.close()
    pg=setup(b,{'width':1300,'height':950}); load(pg,True); pg.click('#chg-go'); pg.wait_for_timeout(800)
    pg.locator('#change-panel').screenshot(path=out+'/18_change_over_time.png')
    pg.locator('.change-tabs button',has_text='Economic').click(); pg.wait_for_timeout(200); pg.locator('#change-panel').screenshot(path=out+'/19_change_econ.png'); pg.close()
    pg=setup(b,{'width':1280,'height':720}); load(pg); pg.screenshot(path=out+'/20_projector_1280x720_top.png')
    pg.locator('section.cube-panel').scroll_into_view_if_needed(); pg.screenshot(path=out+'/21_projector_cube.png'); pg.close()
    pg=setup(b,{'width':390,'height':844},True); load(pg); pg.screenshot(path=out+'/22_phone_full.png',full_page=True)
    pg.screenshot(path=out+'/23_phone_viewport.png'); pg.locator('section.cube-panel').scroll_into_view_if_needed(); pg.screenshot(path=out+'/24_phone_cube.png')
    pg.locator('section.profile-step').scroll_into_view_if_needed(); pg.screenshot(path=out+'/25_phone_add_profile.png')
    print('phone scrollWidth', pg.evaluate('document.documentElement.scrollWidth')); b.close()
