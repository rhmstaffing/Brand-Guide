import sys, math, numpy as np, cv2, cairocffi as cairo
from lib import *

OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
W, H, FPS = 1280, 720, 10   # presentation size, 16:9
K = W / 800                 # scale from the old 800px layouts
TAU = 2 * math.pi
grain = 0

def bg_signature(sec=14):
    N = sec * FPS
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, glows(W, H, t))
        ribbon(ctx, W, H, t, lines=18, alpha=.55, lw=1.6)
        yield arr[..., :3].copy()

def bg_gradient(sec=10):
    N = sec * FPS
    for i in range(N):
        yield glows(W, H, i / N)

LIGHT_GLOWS = [('b50', 1, .2, .2, .6, .1, .1, 0, 1), ('sky200', .55, .9, .1, .5, .1, .12, 2, -1),
               ('b100', .8, .5, 1, .6, .12, .1, 3.5, 1)]

def bg_light(sec=14):
    N = sec * FPS
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, glows(W, H, t, base='white', glows=LIGHT_GLOWS))
        ribbon(ctx, W, H, t, lines=18, color='blue', alpha=.38, fade='both', lw=1.5)
        yield arr[..., :3].copy()

def bg_fluted(sec=8):
    N = sec * FPS
    flute = 26 * K
    xx = np.arange(W, dtype=np.float32)
    ph = (xx % flute) / flute
    off = (np.sin(ph * math.pi) * -1 + .5) * flute * 1.4 + (ph - .5) * flute * -1.2
    mapx = np.tile(np.clip(xx + off, 0, W - 1), (H, 1)).astype(np.float32)
    mapy = np.tile(np.arange(H, dtype=np.float32)[:, None], (1, W))
    shade = (np.cos(ph * TAU) * .5 + .5)
    shade_img = (shade * 22 - 8).astype(np.float32)[None, :, None]
    for i in range(N):
        t = i / N
        g = glows(W, H, t, glows=[('ink', 1, .15, .3, .5, .15, .2, 0, 1), ('sky', .9, .7, .5, .38, .22, .25, 2, -1),
                                   ('blue', 1, .4, .9, .5, .15, .1, 4, 1)])
        r = cv2.remap(g, mapx, mapy, cv2.INTER_LINEAR).astype(np.float32) + shade_img
        yield np.clip(r, 0, 255).astype(np.uint8)

def bg_network(sec=8):
    N = sec * FPS
    rng = np.random.default_rng(7)
    n = 70
    P = rng.uniform([0, 0], [W, H], (n, 2)); R = rng.uniform(15, 45, n) * K; PH = rng.uniform(0, TAU, n)
    D = rng.choice([-1, 1], n); SZ = rng.uniform(1.5, 3.4, n) * 1.3; SKY = rng.random(n) < .25
    base = glows(W, H, 0, base='ink', glows=[('navy', 1, .3, .4, .7, 0, 0, 0, 1), ('blue', .6, .9, .9, .5, 0, 0, 0, 1)])
    L = 150 * K
    for i in range(N):
        t = i / N
        pos = P + np.stack([R * np.cos(TAU * t * D + PH), R * np.sin(TAU * t * D + PH)], 1)
        arr, s, ctx = surface(W, H, base)
        for a in range(n):
            for b in range(a + 1, n):
                d = np.hypot(*(pos[a] - pos[b]))
                if d < L:
                    ctx.set_source_rgba(*rgb(C['sky'], (1 - d / L) * .45)); ctx.set_line_width(1.2)
                    ctx.move_to(*pos[a]); ctx.line_to(*pos[b]); ctx.stroke()
        for a in range(n):
            pulse = .5 + .5 * math.sin(TAU * t * 2 + PH[a])
            if SKY[a]:
                ctx.set_source_rgba(*rgb(C['sky'], .25 * pulse)); ctx.arc(*pos[a], SZ[a] * 4, 0, TAU); ctx.fill()
            ctx.set_source_rgba(*rgb(C['sky'] if SKY[a] else C['white'], .9)); ctx.arc(*pos[a], SZ[a], 0, TAU); ctx.fill()
        yield arr[..., :3].copy()

def bg_ripple(sec=6):
    N = sec * FPS
    base = glows(W, H, 0, base='ink', glows=[('navy', 1, .2, .8, .8, 0, 0, 0, 1), ('blue', .7, .05, .95, .4, 0, 0, 0, 1)])
    cx, cy = W * .12, H * .88
    gap = 70 * K; maxr = 1000 * K
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, base)
        k = 0; r = (t * gap * 2) % (gap * 2)
        while r < maxr:
            fall = max(0, 1 - r / maxr)
            ctx.set_source_rgba(*rgb(C['sky'] if k % 2 == 0 else C['white'], .55 * fall ** 1.4))
            ctx.set_line_width(2 if k % 2 == 0 else 1.2); ctx.arc(cx, cy, r, 0, TAU); ctx.stroke()
            r += gap; k += 1
        ang = -TAU * t
        gr = cairo.RadialGradient(cx, cy, 0, cx, cy, 900 * K)
        gr.add_color_stop_rgba(0, *rgb(C['sky'])[:3], .28); gr.add_color_stop_rgba(1, *rgb(C['sky'])[:3], 0)
        ctx.move_to(cx, cy); ctx.arc(cx, cy, 900 * K, ang - .35, ang); ctx.close_path(); ctx.set_source(gr); ctx.fill()
        ctx.set_source_rgba(*rgb(C['sky'])); ctx.arc(cx, cy, 8, 0, TAU); ctx.fill()
        yield arr[..., :3].copy()

def bg_bars(sec=12):
    """Slanted glass bars with depth: cast shadow, curved shading, lit leading edge. Slow drift."""
    N = sec * FPS
    pitch = 120 * K; slant = 180 * K; bw = pitch * .62
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, glows(W, H, t))
        shift = t * pitch * 2           # two bar spacings per loop = slow
        xs = [(j * pitch + shift) % (pitch * 12) - pitch * 2 for j in range(12)]
        def poly(x, w=bw, dx=0):
            ctx.move_to(x + dx, H); ctx.line_to(x + slant + dx, 0); ctx.line_to(x + slant + w + dx, 0); ctx.line_to(x + w + dx, H); ctx.close_path()
        for x in xs:  # soft cast shadows first
            for o, a in ((26 * K, .10), (16 * K, .12), (8 * K, .14)):
                poly(x, dx=o); ctx.set_source_rgba(*rgb('#020A1E', a)); ctx.fill()
        for j, x in enumerate(xs):
            # curved body: dark core, bright left lip, softer right lip
            gr = cairo.LinearGradient(x, 0, x + bw, 0)
            gr.add_color_stop_rgba(0, 1, 1, 1, .30); gr.add_color_stop_rgba(.12, 1, 1, 1, .10)
            gr.add_color_stop_rgba(.55, *rgb(C['navy'])[:3], .18); gr.add_color_stop_rgba(.88, *rgb(C['sky'])[:3], .14)
            gr.add_color_stop_rgba(1, 1, 1, 1, .22)
            # follow the slant: shear the gradient with the bar
            m = cairo.Matrix(1, 0, slant / H, 1, -slant, 0); gr.set_matrix(m)
            poly(x); ctx.set_source(gr); ctx.fill()
            # vertical light falloff (lit from the top)
            vg = cairo.LinearGradient(0, 0, 0, H)
            vg.add_color_stop_rgba(0, 1, 1, 1, .10); vg.add_color_stop_rgba(.6, 1, 1, 1, 0); vg.add_color_stop_rgba(1, 0, 0, 0, .12)
            poly(x); ctx.set_source(vg); ctx.fill()
            # lit edges
            ctx.set_line_width(1.6); ctx.set_source_rgba(1, 1, 1, .55)
            ctx.move_to(x, H); ctx.line_to(x + slant, 0); ctx.stroke()
            ctx.set_line_width(1.2); ctx.set_source_rgba(*rgb(C['sky'], .45))
            ctx.move_to(x + bw, H); ctx.line_to(x + slant + bw, 0); ctx.stroke()
        yield arr[..., :3].copy()

# ---------------- new backgrounds ----------------
def bg_fluid(sec=10):
    """Fluid / liquid glass (family 7): warped glows like a slow liquid swirl, with sheen streaks."""
    N = sec * FPS
    q = 4; sw, sh = W // q, H // q
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    gl = [('ink', 1, .2, .2, .55, .1, .1, 0, 1), ('b400', .9, .6, .6, .4, .12, .12, 2, -1),
          ('sky', .75, .8, .3, .28, .12, .1, 4, 1), ('navy', 1, .3, .8, .5, .1, .1, 1, -1)]
    for i in range(N):
        t = i / N; a = TAU * t
        g = glows(sw, sh, t, base='ink', glows=gl, q=1)
        dx = 30 * np.sin(yy / 27 + a) + 12 * np.sin((xx + yy) / 19 - a + 1)
        dy = 26 * np.sin(xx / 33 - a + 2) + 10 * np.cos((xx - yy) / 17 + a)
        w = cv2.remap(g, xx + dx, yy + dy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        # soft sheen bands that follow the warp
        band = np.sin((xx * .6 + yy) / 26 + dx / 14 - a) ** 2
        band = np.clip((band - .82) / .18, 0, 1) ** 2
        w = w + cv2.GaussianBlur(band, (0, 0), 2)[..., None] * np.array([240, 225, 200], np.float32) * .28
        yield np.clip(cv2.resize(w, (W, H), interpolation=cv2.INTER_CUBIC), 0, 255).astype(np.uint8)

def bg_frosted_panels(sec=10):
    """Family 2: floating frosted squares, blue to sky-200 to white, copy space on the left."""
    N = sec * FPS
    rng = np.random.default_rng(4)
    cells = []
    for r in range(4):
        for c in range(5):
            if rng.random() < .18: continue
            cells.append((c, r, rng.uniform(0, TAU), rng.uniform(.8, 1.0)))
    S0 = 118 * K * .66; gap = 30 * K * .66
    ox, oy = W - (5 * S0 + 4 * gap) - 90 * K, (H - (4 * S0 + 3 * gap)) / 2
    for i in range(N):
        t = i / N
        base = glows(W, H, t, base='b50', glows=[('white', 1, .15, .5, .5, .05, .1, 0, 1), ('sky200', .5, .9, .2, .5, .08, .1, 2, -1), ('b100', .8, .7, .9, .5, .1, .1, 4, 1)])
        arr, s, ctx = surface(W, H, base)
        for c, r, ph, sc in cells:
            fx = ox + c * (S0 + gap); fy = oy + r * (S0 + gap) + 8 * math.sin(TAU * t + ph)
            depth = (c / 4)  # panels get bluer to the right
            sz = S0 * sc
            x, y = fx + (S0 - sz) / 2, fy + (S0 - sz) / 2
            for o, a in ((18, .05), (10, .06), (4, .07)):
                rr(ctx, x, y + o, sz, sz, 20); ctx.set_source_rgba(*rgb(C['navy'], a)); ctx.fill()
            g = cairo.LinearGradient(x, y + sz, x + sz, y)
            g.add_color_stop_rgba(0, *rgb(C['blue'])[:3], .55 + .35 * depth); g.add_color_stop_rgba(.55, *rgb(C['sky200'])[:3], .75)
            g.add_color_stop_rgba(1, 1, 1, 1, .9)
            rr(ctx, x, y, sz, sz, 20); ctx.set_source(g); ctx.fill_preserve()
            ctx.set_source_rgba(1, 1, 1, .85); ctx.set_line_width(1.4); ctx.stroke()
            hg = cairo.LinearGradient(0, y, 0, y + sz * .4); hg.add_color_stop_rgba(0, 1, 1, 1, .45); hg.add_color_stop_rgba(1, 1, 1, 1, 0)
            rr(ctx, x + 3, y + 3, sz - 6, sz * .4, 17); ctx.set_source(hg); ctx.fill()
        yield arr[..., :3].copy()

def rr(ctx, x, y, w, h, r):
    ctx.new_path(); ctx.arc(x + w - r, y + r, r, -math.pi / 2, 0); ctx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    ctx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); ctx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); ctx.close_path()

def bg_street_map(sec=10):
    """Family 1: quiet white street map on light gray, slow drift, sky pings where offices would sit."""
    N = sec * FPS
    rng = np.random.default_rng(11)
    M = 300  # margin for the drift
    tw, th = W + 2 * M, H + 2 * M
    arr, s, ctx = surface(tw, th); fill_bg(ctx, tw, th, '#E4E8EC')
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    # blocks: jittered grid
    for x in np.arange(0, tw, 46):
        ctx.set_line_width(rng.choice([1.2, 1.2, 2.4])); ctx.set_source_rgba(1, 1, 1, 1)
        x0 = x + rng.normal(0, 6); ctx.move_to(x0, 0); ctx.curve_to(x0 + rng.normal(0, 20), th * .3, x0 + rng.normal(0, 20), th * .6, x0 + rng.normal(0, 12), th); ctx.stroke()
    for y in np.arange(0, th, 40):
        ctx.set_line_width(rng.choice([1.2, 1.2, 2.4])); y0 = y + rng.normal(0, 6)
        ctx.move_to(0, y0); ctx.curve_to(tw * .3, y0 + rng.normal(0, 20), tw * .6, y0 + rng.normal(0, 20), tw, y0 + rng.normal(0, 12)); ctx.stroke()
    for _ in range(5):  # boulevards
        ctx.set_line_width(5); ctx.move_to(rng.uniform(0, tw), 0); ctx.line_to(rng.uniform(0, tw), th); ctx.stroke()
    ctx.set_line_width(26); ctx.set_source_rgba(*rgb(C['b100']))  # river
    ctx.move_to(0, th * .7); ctx.curve_to(tw * .3, th * .55, tw * .55, th * .95, tw, th * .62); ctx.stroke()
    mapimg = arr[..., :3].copy()
    pins = [(rng.uniform(M + 100, M + W - 100), rng.uniform(M + 80, M + H - 80), rng.uniform(0, 1)) for _ in range(7)]
    for i in range(N):
        t = i / N
        ox = M + 120 * math.cos(TAU * t); oy = M + 80 * math.sin(TAU * t)
        frame = np.ascontiguousarray(mapimg[int(oy):int(oy) + H, int(ox):int(ox) + W])
        a2, s2, c2 = surface(W, H, frame)
        for px, py, ph in pins:
            x, y = px - ox, py - oy
            u = (t * 2 + ph) % 1
            c2.set_source_rgba(*rgb(C['sky'], (1 - u) * .7)); c2.set_line_width(2); c2.arc(x, y, 8 + u * 60, 0, TAU); c2.stroke()
            c2.set_source_rgba(*rgb(C['blue'])); c2.arc(x, y, 7, 0, TAU); c2.fill()
            c2.set_source_rgba(1, 1, 1, 1); c2.arc(x, y, 2.6, 0, TAU); c2.fill()
        yield a2[..., :3].copy()

def bg_glass_rings(sec=10):
    """Family 6: clear glass rings turning slowly in 3D on ink, sky and white edge light only."""
    from elements import glass
    N = sec * FPS
    for i in range(N):
        t = i / N
        base = glows(W, H, t, base='ink', glows=[('navy', 1, .5, .5, .55, .05, .05, 0, 1), ('blue', .7, .65, .35, .3, .08, .08, 2, -1), ('sky', .45, .35, .7, .22, .1, .08, 4, 1)])
        out = base
        for k, (R, w, sp, ph) in enumerate([(250, 34, 1, 0), (190, 22, -1, 1.3), (300, 12, 1, 2.6)]):
            R *= K * .78; w *= K * .78
            ang = TAU * t * sp + ph
            sy = .35 + .65 * abs(math.cos(ang)); rot = .35 * math.sin(ang * .5 + k)
            cx, cy = W * .62, H * .5
            def p(ctx, R=R, w=w, sy=sy, rot=rot):
                ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(1, sy)
                ctx.new_path(); ctx.arc(0, 0, R, 0, TAU); ctx.arc_negative(0, 0, R - w, TAU, 0); ctx.restore()
            out = glass(out, p, tone='clear', edge='sky' if k != 1 else 'white', blur=10, drop=False)
        yield out

JOBS = dict(signature_ribbon=bg_signature, living_gradient=bg_gradient, light_ribbon=bg_light,
            fluted_glass=bg_fluted, talent_network=bg_network, sonar_rings=bg_ripple, glass_bars=bg_bars,
            liquid_glass_flow=bg_fluid, frosted_panels=bg_frosted_panels, street_map=bg_street_map, glass_rings=bg_glass_rings)

if __name__ == '__main__':
    names = sys.argv[1:] or list(JOBS)
    for n in names:
        p = OUT + f'background_{n}.gif'
        k = encode(JOBS[n](), W, H, FPS, p, lossy=80)
        print(n, k, flush=True)
