"""Publication figure of the Community Trust Cube (four domains).
Writes an SVG (vector master). Render to PDF/PNG with render.py.
Usage: python3 make_cube.py data.json out.svg [--no-data]
"""
import json, math, sys

data_path, out_path = sys.argv[1], sys.argv[2]
SHOW_DATA = '--no-data' not in sys.argv
D = json.load(open(data_path))

# Must match DOMAINS / DOMAIN_ORDER in the Community Trust Profile tool.
DOMAIN_ORDER = ['public_safety', 'health', 'education', 'economic_opportunity']
DOMAINS = {
    'public_safety':        ('Public Safety',        '#A6432F'),
    'health':               ('Health',               '#3F6E5B'),
    'education':            ('Education',            '#5C7FB8'),
    'economic_opportunity': ('Economic Opportunity', '#B8863F'),
}
NZ = len(DOMAIN_ORDER)
NUM_WORD = {4: 'four', 5: 'five', 6: 'six', 7: 'seven'}.get(NZ, str(NZ))
INK, MID, LIGHT, FAINT = '#1d1f24', '#5b606b', '#a9adb6', '#dfe1e6'
FONT = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"

# ---- projection: cabinet oblique (front face true-shape, depth receding at ANG) ----
ANG = math.radians(32)
SIZE = 390           # cube edge in px (front face)
K = 0.62             # foreshortening of the receding domain axis
OX, OY = 170, 590    # screen position of the world origin (x=0,y=0,z=0)

def P(x, y, z):
    """x,y in [0,1] (spatial, discernment); z in [0,1] (domain depth, 0 = front)."""
    d = z * SIZE * K
    return (OX + x * SIZE + d * math.cos(ANG), OY - y * SIZE - d * math.sin(ANG))

def fmt(p): return f"{p[0]:.2f},{p[1]:.2f}"
def line(a, b, stroke, w=1, dash=None, op=1, cap='round'):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{a[0]:.2f}" y1="{a[1]:.2f}" x2="{b[0]:.2f}" y2="{b[1]:.2f}" stroke="{stroke}" stroke-width="{w}" stroke-opacity="{op}" stroke-linecap="{cap}"{da}/>'
def poly(pts, fill, op=1, stroke='none', w=0):
    return f'<polygon points="{" ".join(fmt(p) for p in pts)}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>'
def text(p, s, size=12, anchor='middle', fill=INK, weight=400, rotate=None, italic=False, ls=0):
    rot = f' transform="rotate({rotate:.2f} {p[0]:.2f} {p[1]:.2f})"' if rotate is not None else ''
    st = ' font-style="italic"' if italic else ''
    lsp = f' letter-spacing="{ls}"' if ls else ''
    return (f'<text x="{p[0]:.2f}" y="{p[1]:.2f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}"{st}{lsp}{rot}>{s}</text>')
def offset(p, dx, dy): return (p[0]+dx, p[1]+dy)

out = []
W, H = 1040, 700
out.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
out.append(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

# ---- back faces: floor (y=0), back wall (z=1), left wall (x=0) ----
zs = [i / NZ for i in range(NZ + 1)]
for i, k in enumerate(DOMAIN_ORDER):
    z0, z1 = zs[i], zs[i+1]
    out.append(poly([P(0,0,z0), P(1,0,z0), P(1,0,z1), P(0,0,z1)], DOMAINS[k][1], op=0.10))
for i, k in enumerate(DOMAIN_ORDER):
    z0, z1 = zs[i], zs[i+1]
    out.append(poly([P(0,0,z0), P(0,1,z0), P(0,1,z1), P(0,0,z1)], DOMAINS[k][1], op=0.05))
out.append(poly([P(0,0,1), P(1,0,1), P(1,1,1), P(0,1,1)], '#f3f4f6', op=1))

for t in (0.25, 0.5, 0.75):
    out.append(line(P(t,0,0), P(t,0,1), FAINT, 0.8))
    out.append(line(P(t,0,1), P(t,1,1), FAINT, 0.8))
    out.append(line(P(0,t,1), P(1,t,1), FAINT, 0.8))
    out.append(line(P(0,t,0), P(0,t,1), FAINT, 0.8))
for z in zs[1:-1]:
    out.append(line(P(0,0,z), P(1,0,z), '#ffffff', 1.6))
    out.append(line(P(0,0,z), P(0,1,z), '#ffffff', 1.6))
    out.append(line(P(0,0,z), P(1,0,z), LIGHT, 0.6, op=0.9))
    out.append(line(P(0,0,z), P(0,1,z), LIGHT, 0.6, op=0.9))
for a, b in [((0,0,1),(1,0,1)), ((0,0,1),(0,1,1)), ((0,0,0),(0,0,1)), ((0,1,0),(0,1,1)), ((1,0,0),(1,0,1)), ((1,1,1),(0,1,1)), ((1,0,1),(1,1,1))]:
    out.append(line(P(*a), P(*b), MID, 0.9))

# ---- data ----
def zpos(i, k, members):
    # spread stories sharing a compartment across its depth so coincident points stay visible
    n = len(members); j = members.index(i)
    lo, hi = DOMAIN_ORDER.index(k) / NZ, (DOMAIN_ORDER.index(k) + 1) / NZ
    pad = (hi - lo) * 0.14
    return lo + pad + (hi - lo - 2*pad) * ((j + 0.5) / n)

if SHOW_DATA:
    pts = D['points']
    by = {k: [p['id'] for p in pts if p['d'] == k] for k in DOMAIN_ORDER}
    items = [(p, p['x']/100, p['y']/100, zpos(p['id'], p['d'], by[p['d']])) for p in pts]
    items.sort(key=lambda t: -t[3])
    for p, x, y, z in items:
        out.append(line(P(x,0,z), P(x,y,z), MID, 0.6, dash='1.5 2.5', op=0.75))
        f = P(x,0,z)
        out.append(f'<ellipse cx="{f[0]:.2f}" cy="{f[1]:.2f}" rx="3.2" ry="1.5" fill="{INK}" fill-opacity="0.22"/>')
    for p, x, y, z in items:
        c = P(x,y,z); col = DOMAINS[p['d']][1]
        out.append(f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="6.2" fill="{col}" stroke="#ffffff" stroke-width="1.4"/>')
    cen = D['centroid']
    zi = DOMAIN_ORDER.index(cen['focusDomain'])
    cx, cy, cz = cen['spatial']/100, cen['infoLevel']/100, (zi + 0.5)/NZ
    out.append(line(P(cx,0,cz), P(cx,cy,cz), INK, 0.9, dash='3 2.5'))
    out.append(line(P(cx,cy,cz), P(0,cy,cz), INK, 0.7, dash='3 2.5', op=0.55))
    out.append(line(P(cx,cy,cz), P(cx,cy,1), INK, 0.7, dash='3 2.5', op=0.55))
    c = P(cx,cy,cz); r = 9.5
    out.append(poly([(c[0], c[1]-r), (c[0]+r, c[1]), (c[0], c[1]+r), (c[0]-r, c[1])], '#ffffff', stroke=INK, w=2.2))
    out.append(f'<circle cx="{c[0]:.2f}" cy="{c[1]:.2f}" r="2.6" fill="{INK}"/>')
else:
    # conceptual variant: each compartment as a full slice
    for i, k in enumerate(DOMAIN_ORDER):
        z0, z1 = zs[i], zs[i+1]; col = DOMAINS[k][1]
        out.append(poly([P(0,1,z0), P(1,1,z0), P(1,1,z1), P(0,1,z1)], col, op=0.10))
        out.append(poly([P(1,0,z0), P(1,1,z0), P(1,1,z1), P(1,0,z1)], col, op=0.08))
    for z in zs[1:-1]:
        for a, b in [((0,1,z),(1,1,z)), ((1,0,z),(1,1,z))]:
            out.append(line(P(*a), P(*b), MID, 0.7, op=0.6))
    hk = 'education'; i = DOMAIN_ORDER.index(hk); z0, z1 = zs[i], zs[i+1]; col = DOMAINS[hk][1]
    out.append(poly([P(0,0,z0), P(1,0,z0), P(1,1,z0), P(0,1,z0)], col, op=0.10, stroke=col, w=0.9))
    out.append(poly([P(0,0,z1), P(1,0,z1), P(1,1,z1), P(0,1,z1)], col, op=0.10, stroke=col, w=0.9))

# ---- front edges ----
for a, b in [((0,0,0),(1,0,0)), ((0,0,0),(0,1,0)), ((1,0,0),(1,1,0)), ((0,1,0),(1,1,0)), ((1,1,0),(1,1,1))]:
    out.append(line(P(*a), P(*b), INK, 1.25))

# ---- X axis: spatial scope ----
for v in (0, 25, 50, 75, 100):
    t = P(v/100,0,0)
    out.append(line(t, offset(t, 0, 6), INK, 1))
    out.append(text(offset(t, 0, 19), str(v), 10.5, fill=MID))
for lo, hi, lab in [(0, 20, 'Hyper-local'), (20, 45, 'Local / county'), (45, 65, 'Regional'), (65, 100, 'National')]:
    a2, b2 = offset(P(lo/100,0,0), 0, 30), offset(P(hi/100,0,0), 0, 30)
    out.append(line(offset(a2, 2, 0), offset(b2, -2, 0), LIGHT, 1.1, cap='butt'))
    out.append(line(offset(a2, 1, -3), offset(a2, 1, 3), LIGHT, 1.1))
    out.append(line(offset(b2, -1, -3), offset(b2, -1, 3), LIGHT, 1.1))
    m = ((a2[0]+b2[0])/2, (a2[1]+b2[1])/2)
    out.append(text(offset(m, 0, 14), lab, 10.5, fill=MID, italic=True))
mx = P(0.5,0,0)
out.append(text(offset(mx, 0, 70), 'X  ·  SPATIAL SCOPE', 12.5, weight=600, ls=1.2))
out.append(text(offset(mx, 0, 86), 'geographic reach of trust relationships and information networks', 10.5, fill=MID))

# ---- Y axis: information discernment ----
for v in (0, 25, 50, 75, 100):
    t = P(0, v/100, 0)
    out.append(line(t, offset(t, -6, 0), INK, 1))
    out.append(text(offset(t, -10, 3.6), str(v), 10.5, anchor='end', fill=MID))
out.append(text(offset(P(0,0.94,0), -32, 3.6), 'High', 10.5, anchor='end', fill=MID, italic=True))
out.append(text(offset(P(0,0.06,0), -32, 3.6), 'Low', 10.5, anchor='end', fill=MID, italic=True))
my = P(0,0.5,0)
out.append(text(offset(my, -86, 0), 'Y  ·  INFORMATION DISCERNMENT', 12.5, weight=600, rotate=-90, ls=1.2))
out.append(text(offset(my, -70, 0), 'epistemic quality, not news volume', 10.5, fill=MID, rotate=-90))

# ---- Z axis: focus domain ----
for i, k in enumerate(DOMAIN_ORDER):
    base = P(1,0,(i + 0.5) / NZ)
    out.append(line(base, offset(base, 9, 4), LIGHT, 0.9))
    sw = offset(base, 18, 6.5)
    out.append(f'<rect x="{sw[0]-4.5:.2f}" y="{sw[1]-4.5:.2f}" width="9" height="9" fill="{DOMAINS[k][1]}"/>')
    out.append(text(offset(base, 28, 10), DOMAINS[k][0], 11.5, anchor='start'))
mz = P(1,0,1.0)
out.append(text(offset(mz, 18, -34), 'Z  ·  FOCUS DOMAIN', 12.5, anchor='start', weight=600, ls=1.2))
out.append(text(offset(mz, 18, -18), f'{NUM_WORD} categorical compartments, not ordered', 10.5, anchor='start', fill=MID))

# ---- key ----
lx, ly = 40, 40
out.append(text((lx, ly), 'KEY', 10.5, anchor='start', weight=600, fill=MID, ls=1.4))
if SHOW_DATA:
    out.append(f'<circle cx="{lx+7}" cy="{ly+21}" r="6.2" fill="#6b7280" stroke="#ffffff" stroke-width="1.4"/>')
    out.append(text((lx+22, ly+25), 'Resident story (color = focus domain)', 11, anchor='start'))
    c = (lx+7, ly+45); r = 8
    out.append(poly([(c[0], c[1]-r), (c[0]+r, c[1]), (c[0], c[1]+r), (c[0]-r, c[1])], '#ffffff', stroke=INK, w=2))
    out.append(f'<circle cx="{c[0]}" cy="{c[1]}" r="2.2" fill="{INK}"/>')
    out.append(text((lx+22, ly+49), 'Community center', 11, anchor='start'))
    out.append(line((lx+1, ly+68), (lx+13, ly+68), MID, 0.8, dash='1.5 2.5'))
    out.append(text((lx+22, ly+72), 'Drop line to floor (depth cue)', 11, anchor='start'))
    out.append(text((lx, ly+96), f"Illustrative data: {len(D['points'])} example stories", 10.5, anchor='start', fill=MID, italic=True))
else:
    out.append(f'<rect x="{lx+2}" y="{ly+14}" width="11" height="11" fill="{DOMAINS["education"][1]}" fill-opacity="0.35"/>')
    out.append(text((lx+22, ly+24), 'Domain compartment (one per focus domain); one shown as a full slice', 11, anchor='start'))

out.append('</svg>')
open(out_path, 'w', encoding='utf-8').write('\n'.join(out))
print('wrote', out_path)
