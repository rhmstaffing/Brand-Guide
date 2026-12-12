import sys, math, numpy as np, cv2, cairocffi as cairo
from lib import *

OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
W, H = 1280, 720
TAU = 2 * math.pi
Q = 4
sw, sh = W // Q, H // Q
YY, XX = np.mgrid[0:sh, 0:sw].astype(np.float32)

def grain_layer(amt=9, seed=1):
    g = np.random.default_rng(seed).normal(0, amt, (H, W)).astype(np.float32)
    g = cv2.GaussianBlur(g, (0, 0), .6) * 1.4   # slightly soft, filmic
    return g[..., None]

def mix(img, col, m):
    return img * (1 - m[..., None]) + bgr8(C.get(col, col)) * m[..., None]

def blob(img, col, a, cx, cy, r):
    d = np.sqrt((XX - cx * sw) ** 2 + (YY - cy * sh) ** 2) / (r * sw)
    m = np.clip(1 - d, 0, 1); m = m * m * (3 - 2 * m) * a
    return mix(img, col, m)

def streak(img, col, a, cx, cy, ang, width, length=3.0):
    """soft light streak through (cx,cy) at angle ang (radians); width in frac of w."""
    dx, dy = math.cos(ang), math.sin(ang)
    px, py = XX - cx * sw, YY - cy * sh
    across = (-px * dy + py * dx) / (width * sw)
    along = (px * dx + py * dy) / (length * sw)
    m = np.exp(-across ** 2) * np.exp(-along ** 2) * a
    return mix(img, col, m)

def finish(img, grain, blur=True):
    if blur: img = cv2.GaussianBlur(img, (0, 0), sw / 60)
    out = cv2.resize(img, (W, H), interpolation=cv2.INTER_CUBIC) + grain
    return np.clip(out, 0, 255).astype(np.uint8)

def base(col):
    b = np.empty((sh, sw, 3), np.float32); b[:] = bgr8(C[col]); return b

# ---------- gradient backgrounds with grain (slow drift) ----------
def g_navy_sky(t):
    a = TAU * t; im = base('navy')
    im = blob(im, 'ink', 1, .1 + .05 * math.cos(a), .15 + .05 * math.sin(a), .7)
    im = blob(im, 'blue', .95, .55 + .06 * math.sin(a), .75 + .05 * math.cos(a), .6)
    im = blob(im, 'sky', .85, .95 + .05 * math.cos(a + 2), .05 + .06 * math.sin(a + 2), .5)
    return im

def g_cobalt_glow(t):
    a = TAU * t; im = base('ink')
    s = 1 + .08 * math.sin(a)
    im = blob(im, 'navy', 1, .5, .55, .9 * s)
    im = blob(im, 'blue', .95, .5 + .04 * math.cos(a), .6 + .03 * math.sin(a), .5 * s)
    im = blob(im, 'b400', .6, .52 + .04 * math.cos(a + 1), .62, .22 * s)
    return im

def g_midnight_arc(t):
    a = TAU * t; im = base('ink')
    im = blob(im, 'navy', 1, .5, 1.2, 1.0)
    d = np.sqrt((XX - .5 * sw) ** 2 + ((YY - (1.55 + .03 * math.sin(a)) * sh) * 1.6) ** 2) / sw
    ring = np.exp(-((d - (.62 + .015 * math.cos(a))) / .03) ** 2)
    side = np.clip(1 - np.abs((XX / sw - .5 - .12 * math.sin(a)) / .6), 0, 1)
    im = mix(im, 'sky', ring * side * .9)
    im = mix(im, 'blue', np.exp(-((d - .66) / .09) ** 2) * side * .6)
    return im

def g_sky_streak(t):
    a = TAU * t; im = base('navy')
    im = blob(im, 'ink', 1, .0, .0, .8); im = blob(im, 'ink', .8, 1.0, 1.0, .6)
    im = streak(im, 'blue', .9, .5 + .08 * math.sin(a), .5, -.55, .16, 1.2)
    im = streak(im, 'sky', .85, .5 + .08 * math.sin(a), .5, -.55, .05, 1.0)
    im = streak(im, 'white', .35, .5 + .08 * math.sin(a), .5, -.55, .012, .7)
    return im

def g_midnight_beam(t):
    a = TAU * t; im = base('ink')
    im = blob(im, 'navy', 1, .5, .3, .8)
    ang = math.pi / 2 + .12 * math.sin(a)
    im = streak(im, 'blue', .8, .5, 0, ang, .14, .9)
    im = streak(im, 'sky', .7, .5, 0, ang, .045, .75)
    im = blob(im, 'sky', .5, .5, 0, .18)
    return im

def g_blue_wave(t):
    a = TAU * t; im = base('blue')
    wave = .55 + .12 * np.sin(XX / sw * TAU * .8 + a) + .05 * np.sin(XX / sw * TAU * 1.7 - a)
    m = np.clip((YY / sh - wave) / .18, 0, 1)
    im = mix(im, 'navy', m)
    im = mix(im, 'sky', np.exp(-((YY / sh - wave) / .03) ** 2) * .75)
    im = blob(im, 'ink', .8, 0, 1, .6)
    im = blob(im, 'b400', .6, .85, .1, .4)
    return im

def g_light(t):
    a = TAU * t; im = base('white')
    im = blob(im, 'b100', .9, .15 + .05 * math.cos(a), .85, .6)
    im = blob(im, 'sky200', .6, .9, .1 + .05 * math.sin(a), .55)
    im = blob(im, 'b50', 1, .55, .45, .5)
    return im

GRAD = dict(navy_sky=g_navy_sky, cobalt_glow=g_cobalt_glow, midnight_arc=g_midnight_arc, sky_streak=g_sky_streak,
            midnight_beam=g_midnight_beam, blue_wave=g_blue_wave, light_mist=g_light)

def grad_frames(fn, sec=10, fps=10, light=False):
    gr = grain_layer(6 if light else 10)
    N = sec * fps
    for i in range(N):
        yield finish(fn(i / N), gr)

# ---------- ribbon backgrounds: static grain gradient, ribbons move slow and smooth ----------
def static_bg(fn, light=False):
    return finish(fn(0), grain_layer(6 if light else 10, seed=4))

def glow_lines(w, h, draw):
    """draw lines into a separate layer and return blurred glow (float BGR)"""
    arr, s, ctx = surface(w, h); draw(ctx)
    a = arr.astype(np.float32)
    return cv2.GaussianBlur(a[..., :3], (0, 0), 10)

def r_double(t, ctx):
    ribbon(ctx, W, H, t, lines=18, alpha=.55, cy=.55, amp=.14, spread=.30, lw=1.5)
    ribbon(ctx, W, H, (t + .5) % 1, lines=14, color='sky', alpha=.5, cy=.45, amp=.12, spread=.24, lw=1.3, fade='both', waves=.9)

def r_diagonal(t, ctx):
    ctx.save(); ctx.translate(W / 2, H / 2); ctx.rotate(-.42); ctx.scale(1.35, 1.35); ctx.translate(-W / 2, -H / 2)
    ribbon(ctx, W, H, t, lines=22, alpha=.5, cy=.5, amp=.10, spread=.34, lw=1.2, fade='both')
    ctx.restore()

def r_fine(t, ctx):
    ribbon(ctx, W, H, t, lines=40, alpha=.28, cy=.6, amp=.16, spread=.42, lw=1.0, waves=.8)

def r_light(t, ctx):
    ribbon(ctx, W, H, t, lines=20, color='blue', alpha=.42, cy=.6, amp=.14, spread=.32, lw=1.3, fade='both')
    ribbon(ctx, W, H, (t + .35) % 1, lines=12, color='sky', alpha=.45, cy=.66, amp=.1, spread=.2, lw=1.2, fade='both', waves=.8)

def r_side(t, ctx):
    L, Wd = H * 1.4, W * .32
    ctx.save(); ctx.translate(W * .78 + Wd / 2, -H * .2); ctx.rotate(math.pi / 2)
    ribbon(ctx, L, Wd, t, lines=18, alpha=.5, cy=.5, amp=.2, spread=.45, lw=1.3, fade='both', waves=.9)
    ctx.restore()

def r_layers(t, ctx):
    for k, (cy, al, col) in enumerate([(.35, .25, 'b400'), (.55, .5, 'white'), (.75, .3, 'sky')]):
        ribbon(ctx, W, H, (t + k / 3) % 1, lines=12, color=col, alpha=al, cy=cy, amp=.08, spread=.16, lw=1.1, fade='both', waves=1.2)

RIB = dict(double=(r_double, g_navy_sky, False, False), diagonal=(r_diagonal, g_cobalt_glow, False, False),
           fine_silk=(r_fine, g_midnight_arc, False, False), light_layers=(r_light, g_light, True, False),
           side_ribbon=(r_side, g_sky_streak, False, False), glowing_layers=(r_layers, g_blue_wave, False, True))

def rib_frames(name, sec=16, fps=15):
    draw, bgfn, light, glow = RIB[name]
    bg = static_bg(bgfn, light)
    N = sec * fps
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, bg)
        draw(t, ctx)
        out = arr[..., :3]
        if glow:
            g = glow_lines(W, H, lambda c: draw(t, c))
            out = np.clip(out.astype(np.float32) + g * 1.2, 0, 255).astype(np.uint8)
        yield out.copy()

if __name__ == '__main__':
    args = sys.argv[1:] or (['grad:' + k for k in GRAD] + ['rib:' + k for k in RIB])
    for a in args:
        kind, n = a.split(':')
        if kind == 'grad':
            encode(grad_frames(GRAD[n], light=n == 'light_mist'), W, H, 10, OUT + f'background_grain_{n}.gif', lossy=80)
        else:
            encode(rib_frames(n), W, H, 15, OUT + f'background_ribbon_{n}.gif', lossy=60)
        print(a, flush=True)
