"""Render an SVG to PNG (given dpi at a given print width) and to vector PDF with Chromium.
Usage: python3 render.py in.svg out_basename width_inches dpi
"""
import sys, re, pathlib
from playwright.sync_api import sync_playwright
svg, base, width_in, dpi = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4])
src = pathlib.Path(svg).read_text(encoding='utf-8')
w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', src).groups())
height_in = width_in * h / w
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page {{ size: {width_in}in {height_in}in; margin: 0; }}
html,body {{ margin:0; padding:0; background:#fff; }}
svg {{ display:block; width:{width_in}in; height:{height_in}in; }}
</style></head><body>{src}</body></html>"""
with sync_playwright() as pw:
    b = pw.chromium.launch()
    css_w, css_h = width_in * 96, height_in * 96
    pg = b.new_page(viewport={'width': round(css_w), 'height': round(css_h)}, device_scale_factor=dpi / 96)
    pg.set_content(html); pg.wait_for_timeout(200)
    pg.screenshot(path=base + '.png', clip={'x': 0, 'y': 0, 'width': css_w, 'height': css_h})
    pg.pdf(path=base + '.pdf', width=f'{width_in}in', height=f'{height_in}in', print_background=True)
    b.close()
print('rendered', base + '.png', base + '.pdf', f'{width_in}x{height_in:.2f} in @ {dpi} dpi')
