import re, math, io, sys, numpy as np, cairosvg, cv2
from svgpathtools import parse_path
from lib import ROOT, C, encode, ease, ease_out, ease_back

ICDIR = 'node_modules/lucide-static/icons/'
OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
S, FPS, SEC = 240, 20, 3
N = FPS * SEC
SC = 3.4  # icon scale (24 -> ~82px)
TAU = 2 * math.pi

def load(name):
    s = open(ICDIR + name + '.svg').read()
    return re.findall(r'<(?:path|circle|rect|line|polyline|ellipse)[^>]*/>', s)

def plen(el):
    if el.startswith('<path'):
        return parse_path(re.search(r'd="([^"]+)"', el).group(1)).length()
    if el.startswith('<circle'):
        return TAU * float(re.search(r'r="([^"]+)"', el).group(1))
    if el.startswith('<polyline'):
        p = list(map(float, re.search(r'points="([^"]+)"', el).group(1).split()))
        pts = list(zip(p[::2], p[1::2]))
        return sum(math.dist(a, b) for a, b in zip(pts, pts[1:]))
    return 100

def A(el, **kw):
    attrs = ' '.join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return el[:-2].rstrip() + ' ' + attrs + ' />'

def draw(el, frac, L=None):
    """stroke-draw an element; frac 0..1"""
    L = L or plen(el) + .5
    return A(el, stroke_dasharray=f'{L:.2f} {L:.2f}', stroke_dashoffset=f'{L * (1 - max(0, min(1, frac))):.2f}')

THEMES = {
    'light': dict(bg=C['white'], tile=C['b50'], tile_stroke='none', ink=C['blue'], accent=C['sky'], shadow=C['b200']),
    'dark': dict(bg=C['navy'], tile='rgba(255,255,255,0.10)', tile_stroke='rgba(255,255,255,0.18)', ink=C['white'], accent=C['sky'], shadow='rgba(6,15,26,0.5)'),
}

def frame_svg(th, inner, gt='', under='', over=''):
    T = THEMES[th]
    off = S / 2 - 12 * SC
    tile = 168; to = (S - tile) / 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{S}" height="{S}" viewBox="0 0 {S} {S}">
<rect width="{S}" height="{S}" fill="{T['bg']}"/>
<rect x="{to}" y="{to}" width="{tile}" height="{tile}" rx="36" fill="{T['tile']}" stroke="{T['tile_stroke']}" stroke-width="1"/>
<g transform="translate({off} {off}) scale({SC})">{under}
<g transform="{gt}" fill="none" stroke="{T['ink']}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{''.join(inner)}</g>{over}</g></svg>'''.replace('ACCENT', T['accent']).replace('SHADOW', T['shadow'])

def raster(svg):
    png = cairosvg.svg2png(bytestring=svg.encode())
    return cv2.imdecode(np.frombuffer(png, np.uint8), cv2.IMREAD_COLOR)

def cyc(t, a, b):  # progress of t between a and b
    return max(0.0, min(1.0, (t - a) / (b - a)))

def fade_cycle(t):  # visible opacity for draw-on/hold/fade loops
    return 1 - ease(cyc(t, .86, .98))

# ---------------- animations: return (inner, gt, under, over) ----------------
def a_briefcase(t, el):
    y = -abs(math.sin(TAU * t)) * 4.2
    sq = 1 - .06 * max(0, 1 - abs(math.sin(TAU * t)) * 6)  # squash on landing
    sh = 1 - abs(math.sin(TAU * t)) * .45
    under = f'<ellipse cx="12" cy="23" rx="{8 * sh:.2f}" ry="1.1" fill="SHADOW" opacity="{.8 * sh:.2f}"/>'
    gt = f'translate(12 22) scale({2 - sq:.3f} {sq:.3f}) translate(-12 -22) translate(0 {y:.2f})'
    return el, gt, under, ''

def a_mappin(t, el):
    y = -math.sin(math.pi * t) ** 2 * 4.5
    r = ease_out(cyc(t, 0, .7)) * 9; o = (1 - cyc(t, 0, .7)) * .9
    under = f'<ellipse cx="12" cy="22" rx="{r:.2f}" ry="{r * .28:.2f}" fill="none" stroke="ACCENT" stroke-width="1.2" opacity="{o:.2f}"/>'
    return [el[0], A(el[1], fill='ACCENT', stroke='none') if False else el[1]], f'translate(0 {y:.2f})', under, ''

def a_search(t, el):
    x, y = 2.2 * math.cos(TAU * t), 2.2 * math.sin(TAU * t)
    glint = f'<path d="M7.5 9 a4 4 0 0 1 3 -2.6" stroke="ACCENT" stroke-width="1.4" fill="none" stroke-linecap="round" transform="translate({x:.2f} {y:.2f})"/>'
    return el, f'translate({x:.2f} {y:.2f})', '', glint

def a_check(t, el):
    o = fade_cycle(t)
    inner = [draw(el[0], ease(cyc(t, .05, .45))), A(draw(el[1], ease_out(cyc(t, .42, .62))), stroke='ACCENT', stroke_width='2.4')]
    return inner, '', '', ''  # opacity applied below

def a_users(t, el):
    p = ease_back(cyc(t, .1, .38)); o = min(1, cyc(t, .1, .3)) * fade_cycle(t)
    back = [A(el[2], stroke='ACCENT'), A(el[3], stroke='ACCENT')]
    over = f'<g transform="translate({(1 - p) * 5:.2f} 0)" opacity="{o:.2f}" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{"".join(back)}</g>'
    return [el[0], el[1]], '', '', over

def a_bell(t, el):
    k = cyc(t, 0, .6)
    ang = 16 * math.sin(TAU * 3 * k) * (1 - k) ** 1.5
    cl = -1.4 * math.sin(TAU * 3 * k - .6) * (1 - k) ** 1.5
    pulse = .5 + .5 * math.cos(TAU * t)
    over = f'<circle cx="18.5" cy="4.5" r="2.6" fill="ACCENT"/><circle cx="18.5" cy="4.5" r="{2.6 + 2.5 * (1 - pulse):.2f}" fill="none" stroke="ACCENT" stroke-width=".8" opacity="{pulse * .8:.2f}"/>'
    return [el[0], A(el[1], transform=f'translate({cl:.2f} 0)')], f'rotate({ang:.2f} 12 3)', '', over

def a_calendar(t, el):
    inner = el[:4] + [A(draw(el[4], ease_out(cyc(t, .15, .4))), stroke='ACCENT', stroke_width='2.4', opacity=f'{fade_cycle(t):.2f}')]
    return inner, '', '', ''

def a_trend(t, el):
    o = fade_cycle(t)
    p = ease(cyc(t, .05, .5)); q = ease_back(cyc(t, .45, .6))
    inner = [A(draw('<polyline points="2 17 8.5 10.5 13.5 15.5 22 7" />', p), stroke='ACCENT', opacity=f'{o:.2f}'),
             A(el[1], transform=f'translate(22 7) scale({q:.3f}) translate(-22 -7)', opacity=f'{o * min(1, q * 3):.2f}')]
    axis = '<path d="M2 21h20" stroke="currentColor" opacity=".25" stroke-width="1.5" stroke-linecap="round" fill="none"/>'
    return inner, '', '', ''

def a_mail(t, el):
    y = -math.sin(TAU * t) * .8
    p = ease_back(cyc(t, .1, .3)); o = fade_cycle(t) * min(1, cyc(t, .1, .2) * 3)
    ring = cyc(t, .3, .8)
    over = (f'<circle cx="20" cy="5" r="{3 * p:.2f}" fill="ACCENT" opacity="{o:.2f}"/>'
            f'<circle cx="20" cy="5" r="{3 + 3 * ring:.2f}" fill="none" stroke="ACCENT" stroke-width=".8" opacity="{(1 - ring) * o * (ring > 0):.2f}"/>')
    return el, f'translate(0 {y:.2f})', '', over

def a_settings(t, el):
    return [A(el[0], transform=f'rotate({360 * t / 2:.2f} 12 12)'), A(el[1], stroke='ACCENT')], '', '', ''

def a_hardhat(t, el):
    return el, f'rotate({6 * math.sin(TAU * t):.2f} 12 19) translate(0 {-.6 * abs(math.sin(TAU * t)):.2f})', '', ''

def a_handshake(t, el):
    beat = max(0, math.sin(TAU * 2 * t)) ** 3
    s = 1 + .09 * beat
    rays = ''.join(f'<path d="M12 {1.2 - beat * .6:.2f} v-1.2" transform="rotate({a} 12 12)" stroke="ACCENT" stroke-width="1.3" stroke-linecap="round" opacity="{beat:.2f}"/>' for a in (-40, 0, 40))
    return el, f'translate(12 12) scale({s:.3f}) translate(-12 -12)', '', rays

def a_award(t, el):
    L = TAU * 6
    seg = L * .22
    over = (f'<circle cx="12" cy="8" r="6" fill="none" stroke="ACCENT" stroke-width="2.2" stroke-linecap="round" '
            f'stroke-dasharray="{seg:.2f} {L - seg:.2f}" stroke-dashoffset="{-L * t:.2f}"/>')
    return el, f'rotate({4 * math.sin(TAU * t):.2f} 12 2)', '', over

def a_file(t, el):
    o = fade_cycle(t)
    lines = [A(draw(el[2 + i], ease_out(cyc(t, .1 + i * .15, .28 + i * .15))), stroke='ACCENT' if i == 0 else 'currentColor', opacity=f'{o:.2f}') for i in range(3)]
    return el[:2] + lines, '', '', ''

def a_rocket(t, el):
    jx, jy = .35 * math.sin(TAU * 6 * t), .35 * math.cos(TAU * 5 * t)
    trail = ''
    for i in range(3):
        k = (t * 2 + i / 3) % 1
        x0, y0 = 5 - k * 3, 19 + k * 3
        trail += f'<path d="M{x0:.2f} {y0:.2f} l{-2 * (1 - k):.2f} {2 * (1 - k):.2f}" stroke="ACCENT" stroke-width="1.6" stroke-linecap="round" opacity="{(1 - k):.2f}" transform="translate({(i - 1) * 1.6:.2f} {(i - 1) * 1.6:.2f})"/>'
    return el, f'translate({jx:.2f} {jy:.2f})', trail, ''

def a_clock(t, el):
    mh = f'<path d="M12 12 V6" transform="rotate({360 * t:.2f} 12 12)" stroke="ACCENT"/>'
    hh = '<path d="M12 12 L15.5 14"/>'
    return [el[0], hh, mh, '<circle cx="12" cy="12" r=".6" fill="currentColor"/>'], '', '', ''

def a_building(t, el):
    inner = el[:3]
    for i in range(4):
        on = 1 if cyc(t, .1 + i * .15, .2 + i * .15) > 0 and t < .85 else 0
        k = cyc(t, .1 + i * .15, .2 + i * .15) * (1 - cyc(t, .85, .95))
        inner.append(A(el[6 - i], stroke='ACCENT' if k > .5 else 'currentColor', opacity=f'{.35 + .65 * k:.2f}'))
    return inner, '', '', ''

ICONS = dict(briefcase=a_briefcase, **{'map-pin': a_mappin}, search=a_search, **{'circle-check': a_check}, users=a_users,
             bell=a_bell, **{'calendar-check': a_calendar}, **{'trending-up': a_trend}, mail=a_mail, settings=a_settings,
             **{'hard-hat': a_hardhat}, handshake=a_handshake, award=a_award, **{'file-text': a_file}, rocket=a_rocket,
             clock=a_clock, **{'building-2': a_building})

def frames(name, th):
    el = load(name); fn = ICONS[name]
    T = THEMES[th]
    for i in range(N):
        t = i / N
        inner, gt, under, over = fn(t, el)
        if name == 'circle-check':
            gt = ''; inner = [A(x, opacity=f'{fade_cycle(t):.2f}') for x in inner]
        svg = frame_svg(th, inner, gt, under, over).replace('currentColor', T['ink'])
        yield raster(svg)

if __name__ == '__main__':
    names = sys.argv[1:] or list(ICONS)
    for n in names:
        for th in THEMES:
            encode(frames(n, th), S, S, FPS, OUT + f'icon_{th}_{n}.gif', dither='none', lossy=20)
        print(n)
