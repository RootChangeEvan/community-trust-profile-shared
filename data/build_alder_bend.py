"""Build the Alder Bend demo (40 invented stories) as an app export file and as SQL.
Usage: python3 data/build_alder_bend.py   (writes data/demo40_coded.json and supabase/2026-12-10_alder_bend_demo.sql)"""
import json, os, sys, hashlib, statistics
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from alder_bend_stories import STORIES
from alder_bend_long import TEXTS  # rev11.19: longer story texts replace the short ones
for _s in STORIES: _s['text'] = TEXTS[_s['key']].strip()

ROOT = os.path.join(os.path.dirname(__file__), '..')
DOMS = ['public_safety', 'health', 'education', 'economic_opportunity']
KEYS = ['age_band', 'gender', 'years_here', 'work', 'language', 'children_home', 'education', 'connectedness']
MECHS = ['competence', 'candor', 'fairness', 'accountability', 'voice', 'care']
STATUS = {'+': 'affirmed', '-': 'violated', '*': 'both'}
COUNT_CLASS = lambda n: 'deeply_connected' if n >= 6 else 'moderately_connected' if n >= 3 else 'lightly_connected' if n >= 1 else 'isolated'
def h(s, mod): return int(hashlib.md5(s.encode()).hexdigest(), 16) % mod

profiles = []
for s in STORIES:
    bg = dict(zip(KEYS, s['bg']))
    assert COUNT_CLASS(s['count']) == bg['connectedness'], (s['key'], s['count'], bg['connectedness'])
    ds = {}
    for d, sc, ev in zip(DOMS, s['scores'], s['evidence']):
        assert sc % 5 == 0 and 0 <= sc <= 100
        mixed = ev.startswith('~')
        ds[d] = {"score": sc, "anchor": sc, "evidence": ev.lstrip('~'), "confidence": 'high' if d == s['focus'] else ('low' if mixed else 'medium'),
                 "direct_evidence": True, "evidence_status": 'mixed' if mixed else 'directional', "behavioral_evidence": d == s['focus'],
                 "generalization_risk": 'low' if d == s['focus'] else 'medium'}
    mech = {k: {"status": "absent", "evidence": ""} for k in MECHS}
    for part in s['mechs'].split('|'):
        head, ev = part.split(':', 1)
        k, sign = head[:-1], head[-1]
        assert k in MECHS, k
        prev = mech[k]['status']
        st = STATUS[sign]
        if prev != 'absent' and prev != st: st = 'both'
        mech[k] = {"status": st, "evidence": (mech[k]['evidence'] + '; ' if mech[k]['evidence'] else '') + ev}
    assert s['pivotal'] in MECHS and (s['basis'] is None or s['basis'] in MECHS)
    info = {'hs_or_less': 40, 'some_college': 50, 'ba_plus': 65}[bg['education']] + h(s['key'] + 'i', 5) * 5 - 10
    spatial = 15 + h(s['key'] + 's', 7) * 5
    bg['help_count'] = s['count']
    profiles.append({"id": s['key'], "panelCode": 'ALB-%02d' % int(s['key'][1:]), "name": s['name'], "desc": s['text'],
                     "background": bg, "backgroundSource": "reported",
                     "domainScores": ds, "focusDomain": s['focus'], "infoLevel": info, "spatial": spatial,
                     "personaSummary": s['summary'], "humanReview": {"status": "unreviewed", "note": "", "reviewedAt": None},
                     "mechanisms": mech, "pivotalMechanism": s['pivotal'], "trustBasis": s['basis'],
                     "trustStory": s['trust_story'], "repairCondition": s['repair']})
assert len(profiles) == 40 and len({p['id'] for p in profiles}) == 40
focus = Counter(p['focusDomain'] for p in profiles).most_common(1)[0][0]
centroid = {"spatial": round(statistics.mean(p['spatial'] for p in profiles)), "infoLevel": round(statistics.mean(p['infoLevel'] for p in profiles)), "focusDomain": focus}
SCHEMA = 'community-trust-profile-v9-background8'
payload = {"schema": SCHEMA, "communityName": "Alder Bend", "centroid": centroid, "lastResult": None, "fieldValidation": None, "profiles": profiles}
json.dump(payload, open(os.path.join(ROOT, 'data', 'demo40_coded.json'), 'w'), indent=1, ensure_ascii=False)

# ---- pattern report ----
if '--report' in sys.argv:
    for k in KEYS:
        print('\n' + k)
        for v, n in sorted(Counter(p['background'][k] for p in profiles).items()):
            sub = [p for p in profiles if p['background'][k] == v]
            print('  %-22s n=%2d  ' % (v, n) + '  '.join('%s %3d' % (d[:4], round(statistics.mean(p['domainScores'][d]['score'] for p in sub))) for d in DOMS))
    print('\nall  ', '  '.join('%s %3d' % (d[:4], round(statistics.mean(p['domainScores'][d]['score'] for p in profiles))) for d in DOMS))
    print('focus', Counter(p['focusDomain'] for p in profiles))
    print('words', min(len(p['desc'].split()) for p in profiles), max(len(p['desc'].split()) for p in profiles))

# ---- SQL ----
def q(v): return 'null' if v is None else "'" + str(v).replace("'", "''") + "'"
def j(v): return q(json.dumps(v, ensure_ascii=False)) + '::jsonb'
COMM = 'a1de0b3e-0000-4000-8000-000000000001'
WAVE = 'a1de0b3e-0000-4000-8000-000000000002'
lines = ["-- Alder Bend demo: 40 invented stories (Dec 10 2026). Adds one community and one wave; changes nothing else.",
         "-- To undo: delete from ctp_profiles where wave_id = '%s'; delete from ctp_waves where id = '%s'; delete from ctp_communities where id = '%s';" % (WAVE, WAVE, COMM),
         "begin;",
         "insert into public.ctp_communities (id, name, description, is_demo, schema_version) values (%s, 'Alder Bend', %s, true, %s);" % (
             q(COMM), q('Invented demo community: 40 fictional resident stories written to show how the Trust Cube finds patterns. Not real people.'), q(SCHEMA)),
         "insert into public.ctp_waves (id, community_id, wave_number, label, notes, schema_version, centroid) values (%s, %s, 1, 'Wave 1 (demo)', %s, %s, %s);" % (
             q(WAVE), q(COMM), q('40 fictional stories, December 2026. Background answers include the new community connectedness question. Not field data.'), q(SCHEMA), j(centroid))]
cols = "community_id, wave_id, profile_key, sort_order, panel_code, name, description, focus_domain, info_level, spatial, persona_summary, domain_scores, mechanisms, pivotal_mechanism, trust_basis, trust_story, repair_condition, human_review, background, background_source"
for i, p in enumerate(profiles):
    lines.append("insert into public.ctp_profiles (%s) values (%s);" % (cols, ', '.join([q(COMM), q(WAVE), q(p['id']), str(i), q(p['panelCode']), q(p['name']), q(p['desc']), q(p['focusDomain']),
        str(p['infoLevel']), str(p['spatial']), q(p['personaSummary']), j(p['domainScores']), j(p['mechanisms']), q(p['pivotalMechanism']), q(p['trustBasis']),
        q(p['trustStory']), q(p['repairCondition']), j(p['humanReview']), j(p['background']), q('reported')])))
lines.append("commit;")
lines.append("-- Check: select count(*) from ctp_profiles where wave_id = '%s';  -- expect 40" % WAVE)
open(os.path.join(ROOT, 'supabase', '2026-12-10_alder_bend_demo.sql'), 'w').write('\n'.join(lines) + '\n')
print('wrote', len(profiles), 'profiles; centroid', centroid)
