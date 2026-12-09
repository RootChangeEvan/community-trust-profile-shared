"""Background variables for the Carmel demo residents.

Coded ONLY from what each story says or clearly implies; anything else is 'not_stated'.
These are inferred for the demo. In the field, background is asked of the resident directly.
Returning residents keep the same background in Wave 2 unless their follow-up story changes it.
"""
NS = 'not_stated'
#        age_band, gender, area, years_here, work, children_home, housing, language, education
BG = {
 'r1':  ('45_64', 'woman', 'Town',   '15_plus', 'hourly',        'no',  'rent', 'spanish',    NS),
 'r2':  ('65_plus','man',  'Town',   '15_plus', 'retired',       'no',  NS,     'english',    'ba_plus'),
 'r3':  ('30_44', 'woman', NS,       NS,        'salaried',      'yes', NS,     'english',    NS),
 'r4':  ('65_plus','man',  'Valley', '15_plus', 'self_employed', 'no',  'own',  'english',    NS),
 'r5':  ('18_29', 'woman', 'Town',   NS,        'student',       'no',  'rent', 'english',    'some_college'),
 'r6':  ('30_44', 'woman', 'Valley', NS,        'hourly',        'yes', NS,     'spanish',    NS),
 'r7':  ('45_64', 'man',   'Town',   '15_plus', 'self_employed', 'no',  NS,     'english',    NS),
 'r8':  (NS,      'woman', NS,       '15_plus', 'self_employed', 'yes', NS,     'english',    'ba_plus'),
 'r9':  (NS,      'man',   NS,       NS,        'hourly',        'yes', NS,     'english',    NS),
 'r10': ('30_44', 'woman', NS,       NS,        'not_paid',      'yes', NS,     'english',    NS),
 'r11': ('30_44', 'man',   NS,       'under_5', 'salaried',      'yes', NS,     'english',    'ba_plus'),
 'r12': ('65_plus','woman','Town',   '15_plus', 'retired',       'no',  'own',  'english',    'ba_plus'),
 'r13': (NS,      'man',   NS,       NS,        'hourly',        'yes', NS,     'spanish',    NS),
 'r14': ('30_44', 'woman', NS,       NS,        'hourly',        'yes', 'rent', 'english',    NS),
 'r15': (NS,      'woman', NS,       '5_14',    'salaried',      NS,    NS,     'english',    NS),
 'r16': ('18_29', 'man',   'Coast',  NS,        'gig',           'no',  NS,     'english',    NS),
 'r17': (NS,      'woman', NS,       NS,        NS,              NS,    NS,     'english',    NS),
 'r18': ('30_44', 'man',   NS,       NS,        'hourly',        'no',  NS,     'english',    NS),
 'r19': ('65_plus','woman',NS,       NS,        'retired',       'no',  NS,     'english',    'ba_plus'),
 'r20': (NS,      'woman', 'Commutes in', NS,   'salaried',      NS,    'rent', 'english',    'ba_plus'),
 'r21': (NS,      'man',   NS,       '5_14',    'self_employed', 'yes', NS,     NS,           'ba_plus'),
 'r22': ('65_plus','woman',NS,       NS,        'retired',       'no',  NS,     'english',    NS),
 'r23': (NS,      'woman', 'Coast',  '5_14',    'hourly',        'yes', NS,     'spanish',    NS),
 'r24': (NS,      'woman', NS,       '5_14',    'salaried',      NS,    NS,     'english',    'ba_plus'),
 'r25': ('45_64', 'woman', 'Town',   NS,        'self_employed', 'yes', NS,     'vietnamese', NS),
 'r26': ('30_44', 'man',   'Valley', NS,        'hourly',        'yes', NS,     'spanish',    NS),
 'r27': ('65_plus','woman',NS,       NS,        'retired',       'no',  NS,     'english',    NS),
 'r28': (NS,      'man',   NS,       NS,        'gig',           NS,    NS,     'english',    'some_college'),
 'r29': ('18_29', 'woman', 'Commutes in', 'under_5', 'salaried',  'no',  NS,     'english',    'ba_plus'),
 'r30': (NS,      'woman', 'Town',   NS,        'salaried',      NS,    NS,     'vietnamese', NS),
}
KEYS = ['age_band', 'gender', 'area', 'years_here', 'work', 'children_home', 'housing', 'language', 'education']
# Wave 2 changes from the follow-up stories
W2_OVERRIDE = {
 'r20': {'area': 'Commutes in'},   # still renting in Seaside, considering leaving
}

def background(pid, wave):
    d = dict(zip(KEYS, BG[pid]))
    if wave == 2: d.update(W2_OVERRIDE.get(pid, {}))
    return d
