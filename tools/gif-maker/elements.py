import sys, math, numpy as np, cv2, cairocffi as cairo
from PIL import Image
from lib import *

OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
TAU = 2 * math.pi

# ---------- glass helper ----------
def rr_path(ctx, x, y, w, h, r):
    ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def shape_mask(w, h, pathfn):
    arr, s, ctx = surface(w, h)
    pathfn(ctx); ctx.set_source_rgba(1, 1, 1, 1); ctx.fill()
    return arr[..., 3].astype(np.float32) / 255

def glass(base, pathfn, tone='clear', edge='white', blur=24, refract=None, drop=True):
    """Composite one liquid-glass shape onto base (BGR uint8). Returns BGR uint8."""
    h, w = base.shape[:2]
    m = shape_mask(w, h, pathfn)
    out = base.astype(np.float32)
    if drop:  # glass-drop: 0 18 40 rgba(2,10,30,.28)
        sh = cv2.GaussianBlur(np.roll(m, 18, axis=0), (0, 0), 20) * .30
        out = out * (1 - sh[..., None]) + bgr8('#020A1E') * sh[..., None]
    src = out
    if refract is not None:
        src = cv2.remap(out, *refract, cv2.INTER_LINEAR)
    fr = cv2.GaussianBlur(src, (0, 0), blur * .5)
    # saturate 180%
    hsv = cv2.cvtColor(np.clip(fr, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[..., 1] = np.clip(hsv[..., 1] * 1.12, 0, 255)
    fr = cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    fills = dict(clear=('#FFFFFF', .07), dark=('#12161E', .42), light=('#FFFFFF', .38), brand=('#084FA3', .30))
    fc, fa = fills[tone]
    fr = fr * (1 - fa) + bgr8(fc) * fa
    out = out * (1 - m[..., None]) + fr * m[..., None]
    # edges: hairline ring + top highlight + bottom shade, drawn with cairo
    arr, s, ctx = surface(w, h, np.clip(out, 0, 255).astype(np.uint8))
    ctx.save(); pathfn(ctx); ctx.clip()
    # inner top light
    pathfn(ctx); ctx.set_line_width(14)
    g = cairo.LinearGradient(0, 0, 0, h); er, eg, eb, _ = rgb(C[edge] if edge in C else edge)
    g.add_color_stop_rgba(0, 1, 1, 1, .0)
    ctx.restore()
    ctx.save(); pathfn(ctx); ctx.clip()
    x0, y0, x1, y1 = ctx.clip_extents()
    gr = cairo.LinearGradient(0, y0, 0, y1)
    gr.add_color_stop_rgba(0, 1, 1, 1, .22); gr.add_color_stop_rgba(.12, 1, 1, 1, 0); gr.add_color_stop_rgba(.85, 0, 0, 0, 0); gr.add_color_stop_rgba(1, 0, 0, 0, .18)
    ctx.set_source(gr); ctx.paint(); ctx.restore()
    pathfn(ctx); ctx.set_line_width(1.2)
    gr = cairo.LinearGradient(0, y0, 0, y1)
    gr.add_color_stop_rgba(0, er, eg, eb, .85); gr.add_color_stop_rgba(.5, er, eg, eb, .25); gr.add_color_stop_rgba(1, er, eg, eb, .55)
    ctx.set_source(gr); ctx.stroke()
    return arr[..., :3].copy()

# ---------- design elements ----------
def loader(theme):
    S, FPS, N = 240, 25, 30
    bgc = C['white'] if theme == 'light' else C['navy']
    track = C['b100'] if theme == 'light' else 'rgba'
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(S, S); fill_bg(ctx, S, S, bgc)
        cx = cy = S / 2; r = 56
        ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.set_source_rgba(*(rgb(C['b100']) if theme == 'light' else (1, 1, 1, .12))); ctx.arc(cx, cy, r, 0, TAU); ctx.stroke()
        a0 = TAU * t - math.pi / 2
        steps = 60; span = TAU * .62
        ctx.set_line_cap(cairo.LINE_CAP_BUTT)
        for k in range(steps):
            u = k / steps
            col = C['blue'] if theme == 'light' else C['sky']
            ctx.set_source_rgba(*rgb(col, u ** 1.4)); ctx.arc(cx, cy, r, a0 + span * u, a0 + span * (u + 1 / steps) + .004); ctx.stroke()
        ha = a0 + span; ctx.arc(cx + r * math.cos(ha), cy + r * math.sin(ha), 5, 0, TAU); ctx.fill()
        yield arr[..., :3].copy()

def divider():
    W, H, FPS, N = 1200, 140, 15, 90
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['white'])
        ribbon(ctx, W, H, t, lines=14, color='blue', alpha=.45, cy=.5, amp=.16, spread=.34, fade='both', lw=1.1, waves=1.6)
        yield arr[..., :3].copy()

def live_pulse():
    S, FPS, N = 240, 20, 40
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(S, S); fill_bg(ctx, S, S, C['navy'])
        for k in range(3):
            u = (t + k / 3) % 1
            ctx.set_source_rgba(*rgb(C['sky'], (1 - u) ** 1.5 * .8)); ctx.set_line_width(2)
            ctx.arc(S / 2, S / 2, 18 + u * 80, 0, TAU); ctx.stroke()
        ctx.set_source_rgba(*rgb(C['sky'], .35)); ctx.arc(S / 2, S / 2, 26, 0, TAU); ctx.fill()
        ctx.set_source_rgba(*rgb(C['sky'])); ctx.arc(S / 2, S / 2, 16, 0, TAU); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, .9); ctx.arc(S / 2 - 5, S / 2 - 5, 4, 0, TAU); ctx.fill()
        yield arr[..., :3].copy()

def chevrons():
    W, H, FPS, N = 360, 120, 20, 30
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['navy'])
        ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.set_miter_limit(10)
        for k in range(-1, 6):
            x = 60 + (k + t) * 60
            a = math.sin(math.pi * min(max((x - 40) / 280, 0), 1)) ** 1.2
            ctx.set_source_rgba(*rgb(C['sky'], a)); ctx.move_to(x, 36); ctx.line_to(x + 24, 60); ctx.line_to(x, 84); ctx.stroke()
        yield arr[..., :3].copy()

def glass_orbs():
    S, FPS, N = 480, 15, 90
    gl = [('ink', 1, .2, .2, .55, .08, .1, 0, 1), ('blue', 1, .75, .8, .55, .1, .08, 2, -1),
          ('sky', .85, .85, .2, .35, .1, .12, 4, 1), ('navy', .9, .3, .85, .45, .1, .1, 1, -1)]
    # lens refraction map, built per orb position
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    for i in range(N):
        t = i / N
        base = glows(S, S, t, base='navy', glows=gl)
        # solid sky + blue spheres behind (family 4: glass lens over colour shapes)
        arr, s, ctx = surface(S, S, base)
        for (cx, cy, r, col, ph) in [(150, 300, 70, 'blue', 0), (330, 170, 46, 'sky', 2), (300, 340, 30, 'b400', 4)]:
            x = cx + 14 * math.cos(TAU * t + ph); y = cy + 14 * math.sin(TAU * t + ph)
            g = cairo.RadialGradient(x - r * .4, y - r * .4, r * .1, x, y, r)
            r1, g1, b1, _ = rgb(C[col]); g.add_color_stop_rgba(0, min(1, r1 + .25), min(1, g1 + .25), min(1, b1 + .25), 1); g.add_color_stop_rgba(1, r1 * .6, g1 * .6, b1 * .7, 1)
            ctx.set_source(g); ctx.arc(x, y, r, 0, TAU); ctx.fill()
        base = arr[..., :3].copy()
        ox, oy, R = 240 + 40 * math.cos(-TAU * t), 240 + 30 * math.sin(-TAU * t), 120
        d = np.sqrt((xx - ox) ** 2 + (yy - oy) ** 2) / R
        k = np.clip(1 - d, 0, 1)
        mapx = (ox + (xx - ox) * (1 - .35 * k)).astype(np.float32); mapy = (oy + (yy - oy) * (1 - .35 * k)).astype(np.float32)
        out = glass(base, lambda c: c.arc(ox, oy, R, 0, TAU), tone='clear', blur=6, refract=(mapx, mapy))
        yield out

def glass_slabs():
    """Family 5: three stacked rounded slabs, sky / blue-400 / blue edges on ink."""
    W, H, FPS, N = 600, 450, 15, 60
    edges = ['blue', 'b400', 'sky']
    for i in range(N):
        t = i / N
        base = glows(W, H, t, base='ink', glows=[('navy', 1, .5, .55, .6, .06, .06, 0, 1), ('blue', .55, .5, .75, .35, .08, .05, 2, -1)])
        out = base
        for k, e in enumerate(edges):
            y = 310 - k * 85 + 8 * math.sin(TAU * t + k * 1.1)
            def p(ctx, y=y): ctx.save(); ctx.translate(300, y); ctx.scale(1, .5); ctx.rotate(math.pi / 4); rr_path(ctx, -140, -140, 280, 280, 40); ctx.restore()
            # coloured glow under edge
            m = shape_mask(W, H, p)
            ring = cv2.GaussianBlur(m, (0, 0), 6) - cv2.GaussianBlur(m, (0, 0), 2) * .0
            ring = np.clip(cv2.dilate(m, np.ones((5, 5))) - cv2.erode(m, np.ones((5, 5))), 0, 1)
            gl = cv2.GaussianBlur(ring, (0, 0), 7) * .9
            o = out.astype(np.float32); o = o + bgr8(C[e]) * gl[..., None] * .8
            out = glass(np.clip(o, 0, 255).astype(np.uint8), p, tone='clear', edge=e, blur=14)
        yield out

def wipe():
    """Parallelogram transition: navy panels sweep across white, then clear."""
    W, H, FPS, N = 800, 450, 20, 50
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['g50'])
        for k, col in enumerate(['sky', 'blue', 'navy']):
            p = ease(cyc(t, .05 + k * .07, .45 + k * .07)); q = ease(cyc(t, .55 + (2 - k) * .07, .9 + (2 - k) * .07))
            x0 = -500 + p * 1500; x1 = -500 + q * 1500  # leading/trailing edges
            lead, trail = x0, x1 if q > 0 else -900
            ctx.set_source_rgba(*rgb(C[col]))
            ctx.move_to(trail, H); ctx.line_to(trail + 250, 0); ctx.line_to(lead + 250, 0); ctx.line_to(lead, H); ctx.close_path(); ctx.fill()
        yield arr[..., :3].copy()

def cyc(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a)))

JOBS = {
    'loader_ring_light': (lambda: loader('light'), 240, 240, 25, 'none'),
    'loader_ring_dark': (lambda: loader('dark'), 240, 240, 25, 'none'),
    'line_wave_divider': (divider, 1200, 140, 15, 'bayer:bayer_scale=5'),
    'live_pulse_dot': (live_pulse, 240, 240, 20, 'none'),
    'cta_chevrons': (chevrons, 360, 120, 20, 'none'),
    'glass_lens_orb': (glass_orbs, 480, 480, 15, 'bayer:bayer_scale=5'),
    'glass_stacked_slabs': (glass_slabs, 600, 450, 15, 'bayer:bayer_scale=5'),
    'parallelogram_wipe': (wipe, 800, 450, 20, 'none'),
}

if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        f, w, h, fps, d = JOBS[n]
        encode(f(), w, h, fps, OUT + f'element_{n}.gif', dither=d)
        print(n)
