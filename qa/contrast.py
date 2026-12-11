"""Prove solid surface pairs and the darkest allowed endpoint of each satin wash."""
from pathlib import Path
import re

site = Path(__file__).resolve().parents[1]
root = re.search(r':root\s*\{([^}]+)', (site/'site.css').read_text())[1]
colors = dict(re.findall(r'--([\w-]+):\s*(#[\da-fA-F]{6})\s*;', root))

def luminance(hex_value):
    rgb = [int(hex_value[i:i+2], 16)/255 for i in (1, 3, 5)]
    linear = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
    return sum(v*w for v, w in zip(linear, (.2126, .7152, .0722)))

pairs = [
    ('Body, headings, header chip, dialogs, menu, footer', 'ink', 'ivory cream blush nude', 4.5),
    ('Secondary copy, menu subtitle, service descriptions', 'ink-soft', 'ivory cream blush nude dusty-rose champagne', 4.5),
    ('Links, step numerals, closing links', 'rose-gold-deep', 'ivory cream blush nude', 4.5),
    ('Primary button text', 'ivory', 'rose-gold-deep ink', 4.5),
    ('Floating WhatsApp icon', 'ivory', 'rose-gold-deep', 3),
    ('Floating champagne ring against button fill', 'champagne', 'rose-gold-deep', 3),
    ('Primary button silhouette', 'rose-gold-deep', 'blush champagne', 3),
    ('Menu icon, focus ring', 'ink', 'ivory cream blush nude', 3),
    ('Rating stars', 'rose-gold-deep', 'cream blush', 3),
    ('Satin wash lower bound, titles and focus', 'ink', 'champagne', 4.5),
    ('Satin wash lower bound, links and stars', 'rose-gold-deep', 'champagne', 4.5),
]
rows = ['# Blush & Champagne contrast', '', '| Element | FG | BG | Ratio | Needs | Pass |', '|---|---|---|---:|---:|---|']
failed = False
for role, fg, surfaces, needs in pairs:
    for bg in surfaces.split():
        low, high = sorted(map(luminance, (colors[fg], colors[bg])))
        ratio = (high+.05)/(low+.05)
        failed |= ratio < needs
        rows.append(f'| {role} | {fg} {colors[fg]} | {bg} {colors[bg]} | {ratio:.2f}:1 | {needs}:1 | {"Yes" if ratio >= needs else "No"} |')
rows += ['', 'Champagne is a conservative lower bound for the translucent champagne and ivory washes over blush. Rose-gold inset lines, frame edges and section dividers are decorative. Image-adjacent focus rings have a solid ivory surround.']
(site/'contrast.md').write_text('\n'.join(rows)+'\n')
print('\n'.join(rows))
raise SystemExit(int(failed))
