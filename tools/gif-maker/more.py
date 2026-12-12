import sys, math, numpy as np, cv2, cairocffi as cairo
from lib import *
from elements import glass, rr_path, cyc
from graphics import logo, icon_img, fade_all, MUTED

OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
TAU = 2 * math.pi
TAG = 'THE RIGHT TALENT. RIGHT NOW.'

def chev(ctx, x, y, s, lw):
    ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_BUTT); ctx.set_line_join(cairo.LINE_JOIN_MITER); ctx.set_miter_limit(10)
    ctx.move_to(x - s, y - s * .55); ctx.line_to(x, y + s * .45); ctx.line_to(x + s, y - s * .55); ctx.stroke()

# ---------------- design elements ----------------
def notification():
    """Liquid Glass clear notification sliding in over the living gradient."""
    W, H, FPS, N = 600, 300, 15, 75
    ic = logo('icon/rhm-icon-white.png', 26)
    fT, fB, fS = font('body', 19, 600), font('body', 17, 400), font('body', 14, 400)
    for i in range(N):
        t = i / N
        base = glows(W, H, t)
        y = -120 + 175 * ease_back(cyc(t, .05, .25)) - 200 * ease(cyc(t, .8, .95))
        x0, y0, w, h = 107, y, 386, 76
        img = glass(base, lambda c: rr_path(c, x0, y0, w, h, 24), tone='dark', blur=12)
        arr, s, ctx = surface(W, H, img)
        ctx.set_source_rgba(*rgb(C['blue'])); rr_path(ctx, x0 + 14, y0 + 19, 38, 38, 10); ctx.fill()
        img = arr[..., :3].copy()
        img = paste_rgba(img, ic, int(x0 + 33 - ic.width / 2), int(y0 + 38 - ic.height / 2))
        img = text(img, 'RHM Staffing', (x0 + 64, y0 + 27), fT, '#FFFFFF', 'lm')
        img = text(img, 'New job match near you', (x0 + 64, y0 + 52), fB, MUTED, 'lm')
        img = text(img, 'now', (x0 + w - 16, y0 + 27), fS, MUTED, 'rm')
        yield img

def progress():
    W, H, FPS, N = 600, 120, 20, 60
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['white'])
        x, y, w, h = 60, 52, 480, 16
        ctx.set_source_rgba(*rgb(C['b100'])); rr_path(ctx, x, y, w, h, 8); ctx.fill()
        p = ease(cyc(t, .05, .75)); o = 1 - ease(cyc(t, .88, .98))
        if p > 0:
            ww = max(h, w * p)
            g = cairo.LinearGradient(x, 0, x + w, 0); g.add_color_stop_rgba(0, *rgb(C['blue'])[:3], o); g.add_color_stop_rgba(1, *rgb(C['sky'])[:3], o)
            ctx.save(); rr_path(ctx, x, y, ww, h, 8); ctx.clip(); ctx.set_source(g); ctx.paint()
            sx = x + ((t * 3) % 1) * (w + 120) - 60  # shimmer
            sg = cairo.LinearGradient(sx - 50, 0, sx + 50, 0); sg.add_color_stop_rgba(0, 1, 1, 1, 0); sg.add_color_stop_rgba(.5, 1, 1, 1, .45 * o); sg.add_color_stop_rgba(1, 1, 1, 1, 0)
            ctx.set_source(sg); ctx.paint(); ctx.restore()
        yield arr[..., :3].copy()

def typing():
    S, FPS, N = 240, 20, 24
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(S, S); fill_bg(ctx, S, S, C['white'])
        ctx.set_source_rgba(*rgb(C['b50'])); rr_path(ctx, 50, 85, 140, 70, 35); ctx.fill()
        ctx.move_to(62, 145); ctx.line_to(48, 165); ctx.line_to(82, 152); ctx.close_path(); ctx.fill()
        for k in range(3):
            u = (t - k * .15) % 1
            y = -10 * max(0, math.sin(TAU * u)) if u < .5 else 0
            ctx.set_source_rgba(*rgb(C['blue'] if y < -3 else C['b300'])); ctx.arc(90 + k * 30, 120 + y, 9, 0, TAU); ctx.fill()
        yield arr[..., :3].copy()

def scroll_down():
    W, H, FPS, N = 160, 240, 20, 30
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['navy'])
        ctx.set_source_rgba(1, 1, 1, .45); ctx.set_line_width(2); rr_path(ctx, 56, 30, 48, 80, 24); ctx.stroke()
        yy = 46 + 26 * ease(t if t < .7 else 0); a = 1 - cyc(t, .45, .7)
        ctx.set_source_rgba(*rgb(C['sky'], a)); rr_path(ctx, 77, yy, 6, 14, 3); ctx.fill()
        for k in range(2):
            u = (t + k * .5) % 1
            ctx.set_source_rgba(*rgb(C['sky'], math.sin(math.pi * u)))
            chev(ctx, 80, 140 + u * 50 + k * 0, 16, 5)
        yield arr[..., :3].copy()

def success():
    S, FPS, N = 240, 20, 50
    for i in range(N):
        t = i / N; o = 1 - ease(cyc(t, .86, .98))
        arr, s, ctx = surface(S, S); fill_bg(ctx, S, S, C['white'])
        p = ease_back(cyc(t, .02, .22))
        if p > 0:
            for k in range(8):  # burst
                u = ease_out(cyc(t, .15, .45)); a = (1 - u) * o
                ang = TAU * k / 8
                r0, r1 = 62 + 22 * u, 70 + 30 * u
                ctx.set_source_rgba(*rgb(C['sky'], a)); ctx.set_line_width(4); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
                ctx.move_to(120 + r0 * math.cos(ang), 120 + r0 * math.sin(ang)); ctx.line_to(120 + r1 * math.cos(ang), 120 + r1 * math.sin(ang)); ctx.stroke()
            ctx.set_source_rgba(*rgb(C['b100'], o)); ctx.arc(120, 120, 58 * p, 0, TAU); ctx.fill()
            ctx.set_source_rgba(*rgb(C['blue'], o)); ctx.arc(120, 120, 46 * p, 0, TAU); ctx.fill()
            q = ease_out(cyc(t, .2, .38))
            if q > 0:
                pts = [(100, 121), (114, 135), (142, 106)]
                L1 = math.dist(pts[0], pts[1]); L2 = math.dist(pts[1], pts[2]); d = q * (L1 + L2)
                ctx.set_source_rgba(1, 1, 1, o); ctx.set_line_width(8); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
                ctx.move_to(*pts[0])
                if d <= L1: f = d / L1; ctx.line_to(pts[0][0] + (pts[1][0] - pts[0][0]) * f, pts[0][1] + (pts[1][1] - pts[0][1]) * f)
                else:
                    f = (d - L1) / L2; ctx.line_to(*pts[1]); ctx.line_to(pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f)
                ctx.stroke()
        yield arr[..., :3].copy()

def apply_button():
    W, H, FPS, N = 480, 160, 20, 40
    f = font('title', 34)
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['navy'])
        x, y, w, h = 70, 44, 340, 72
        ctx.set_source_rgba(*rgb(C['sky'])); rr_path(ctx, x, y, w, h, 36); ctx.fill()
        sx = x - 80 + cyc(t, 0, .45) * (w + 160)  # shine sweep
        ctx.save(); rr_path(ctx, x, y, w, h, 36); ctx.clip()
        g = cairo.LinearGradient(sx - 40, 0, sx + 40, 0); g.add_color_stop_rgba(0, 1, 1, 1, 0); g.add_color_stop_rgba(.5, 1, 1, 1, .55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        ctx.set_source(g); ctx.paint(); ctx.restore()
        dx = 6 * math.sin(TAU * t * 2) if t > .5 else 0
        ctx.set_source_rgba(*rgb(C['ink']))
        ctx.save(); ctx.translate(x + w - 52 + dx, y + h / 2); ctx.rotate(-math.pi / 2); chev(ctx, 0, 0, 11, 5); ctx.restore()
        img = arr[..., :3].copy()
        img = text(img, 'APPLY TODAY', (x + 40, y + h / 2 + 2), f, C['ink'], 'lm', spacing=2)
        yield img

# ---------------- infographics ----------------
STATES = [('IL', 5), ('TN', 2), ('NC', 1), ('WI', 1), ('GA', 1), ('MI', 1), ('AL', 1), ('IN', 1), ('MN', 1)]

def state_tiles():
    W, H, FPS, N = 800, 450, 15, 105
    fS, fC, fT, fE = font('title', 54), font('body', 15, 500), font('title', 40), font('body', 15, 600)
    tw, th, g = 150, 92, 16
    ox = W - 3 * tw - 2 * g - 50; oy = 70
    for i in range(N):
        t = i / N; o = fade_all(t)
        arr, s, ctx = surface(W, H, glows(W, H, t))
        pops = []
        for k, (st, n) in enumerate(STATES):
            p = ease_back(cyc(t, .1 + k * .045, .25 + k * .045)); pops.append(p)
            if p <= 0: continue
            x = ox + (k % 3) * (tw + g); y = oy + (k // 3) * (th + g)
            ctx.save(); ctx.translate(x + tw / 2, y + th / 2); ctx.scale(p, p); ctx.translate(-tw / 2, -th / 2)
            if k == 0: ctx.set_source_rgba(*rgb(C['sky'], .9 * o))
            else: ctx.set_source_rgba(1, 1, 1, .10 * o)
            rr_path(ctx, 0, 0, tw, th, 14); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .22 * o); ctx.set_line_width(1); ctx.stroke(); ctx.restore()
        img = arr[..., :3].copy()
        for k, (st, n) in enumerate(STATES):
            if pops[k] < .6: continue
            a = o * cyc(pops[k], .6, 1)
            x = ox + (k % 3) * (tw + g); y = oy + (k // 3) * (th + g)
            ink = C['ink'] if k == 0 else '#FFFFFF'; sub = C['navy'] if k == 0 else MUTED
            img = text(img, st, (x + 20, y + th / 2 - 2), fS, ink, 'lm', a)
            img = text(img, f'{n} office' + ('s' if n > 1 else ''), (x + tw - 16, y + th / 2 + 2), fC, sub, 'rm', a)
        img = text(img, 'FIND US IN', (50, 150), fE, C['sky'], 'lm', o * ease(cyc(t, 0, .1)), spacing=3)
        img = text(img, '9 STATES.', (50, 205), fT, '#FFFFFF', 'lm', o * ease(cyc(t, .03, .13)), spacing=1)
        img = text(img, '14 OFFICES.', (50, 255), fT, '#FFFFFF', 'lm', o * ease(cyc(t, .06, .16)), spacing=1)
        img = text(img, 'FIND US', (50, 150), fE, C['sky'], 'lm', 0)
        yield img

CITIES = ['Oak Brook, IL', 'Schaumburg, IL', 'Woodfield, IL', 'Northbrook, IL', 'Tinley Park, IL', 'Charlotte, NC', 'Franklin, TN',
          'Nashville, TN', 'Milwaukee, WI', 'Atlanta, GA', 'Grand Rapids, MI', 'Huntsville, AL', 'Indianapolis, IN', 'Minneapolis, MN']

def city_ticker():
    W, H, FPS = 800, 450, 15
    per = 12  # frames per city
    N = per * len(CITIES)
    fC, fE = font('title', 64), font('body', 16, 600)
    pin = icon_img('map-pin', 64, C['sky'], sw=2)
    lg = logo('rhm-horizontal-white.png', 240)
    for i in range(N):
        t = i / N; k, f = divmod(i, per); u = f / per
        arr, s, ctx = surface(W, H, glows(W, H, t))
        ribbon(ctx, W, H, t, lines=14, alpha=.22, cy=.8, amp=.07, spread=.16, fade='both', lw=1.2)
        img = arr[..., :3].copy()
        bounce = -14 * max(0, math.sin(math.pi * cyc(u, 0, .35)))
        img = paste_rgba(img, pin, W // 2 - 32, int(100 + bounce))
        img = text(img, 'FIND US IN', (W / 2, 205), fE, C['sky'], 'mm', spacing=4)
        # slide: current in, next takes over at the end
        a_in = ease_out(cyc(u, 0, .3)); a_out = ease(cyc(u, .82, 1))
        cur = CITIES[k].upper()
        img = text(img, cur, (W / 2, 270 + 30 * (1 - a_in) - 30 * a_out), fC, '#FFFFFF', 'mm', a_in * (1 - a_out), spacing=2)
        img = text(img, f'{k + 1} of 14 offices', (W / 2, 330), font('body', 15, 400), MUTED, 'mm')
        img = paste_rgba(img, lg, (W - lg.width) // 2, 395)
        yield img

# ---------------- graphics ----------------
def tagline_kinetic():
    W, H, FPS, N = 800, 450, 15, 90
    f1 = font('title', 92)
    lg = logo('rhm-horizontal-white.png', 300)
    for i in range(N):
        t = i / N; o = fade_all(t, .86, .97)
        arr, s, ctx = surface(W, H, glows(W, H, t))
        p1 = ease_out(cyc(t, .05, .22)); p2 = ease_out(cyc(t, .2, .37)); p3 = ease(cyc(t, .36, .5))
        # sky underline grows under line 2
        ctx.set_source_rgba(*rgb(C['sky'], o)); ctx.rectangle(W / 2 - 170 * p3, 290, 340 * p3, 4); ctx.fill()
        img = arr[..., :3].copy()
        img = text(img, 'THE RIGHT TALENT.', (W / 2, 150 + 40 * (1 - p1)), f1, '#FFFFFF', 'mm', p1 * o, spacing=2)
        img = text(img, 'RIGHT NOW.', (W / 2, 240 + 40 * (1 - p2)), f1, C['sky'], 'mm', p2 * o, spacing=2)
        img = paste_rgba(img, lg, (W - lg.width) // 2, 360, o * ease(cyc(t, .45, .58)))
        yield img

def holidays():
    S, FPS, N = 600, 15, 90
    rng = np.random.default_rng(5)
    flakes = [(rng.uniform(0, S), rng.uniform(0, 1), rng.uniform(1, 3.2), rng.integers(1, 3), rng.uniform(0, TAU)) for _ in range(90)]
    fT, fB = font('title', 84), font('body', 20, 400)
    lg = logo('rhm-horizontal-white.png', 300)
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(S, S, glows(S, S, t))
        for x, y0, r, sp, ph in flakes:
            y = ((y0 + t * sp) % 1) * (S + 20) - 10      # integer speeds keep the loop seamless
            xx = x + 8 * math.sin(TAU * (t * sp) + ph)
            ctx.set_source_rgba(*rgb(C['sky'] if r > 2.6 else C['white'], .55 + .3 * (r / 3.2))); ctx.arc(xx, y, r, 0, TAU); ctx.fill()
        img = arr[..., :3].copy()
        img = text(img, 'HAPPY', (S / 2, 215), fT, '#FFFFFF', 'mm', spacing=3)
        img = text(img, 'HOLIDAYS', (S / 2, 300), fT, C['sky'], 'mm', spacing=3)
        img = text(img, 'From all of us at', (S / 2, 400), fB, MUTED, 'mm')
        img = paste_rgba(img, lg, (S - lg.width) // 2, 432)
        yield img

def story_hiring():
    W, H, FPS, N = 540, 960, 12, 96
    lg = logo('rhm-horizontal-white.png', 300)
    fE, fT, fB, fBtn = font('body', 18, 600), font('title', 104), font('body', 24, 400), font('title', 32)
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(W, H, glows(W, H, t))
        ribbon(ctx, W, H, t, lines=18, alpha=.5, cy=.3, amp=.12, spread=.3, lw=1.3)
        ribbon(ctx, W, H, (t + .5) % 1, lines=14, alpha=.3, cy=.82, amp=.08, spread=.2, lw=1.1, fade='both')
        img = glass(arr[..., :3].copy(), lambda c: rr_path(c, 40, 330, 460, 340, 28), tone='dark', blur=24)
        arr, s, ctx = surface(W, H, img)
        ctx.set_source_rgba(*rgb(C['sky'])); rr_path(ctx, 110, 575, 320, 64, 32); ctx.fill()
        img = arr[..., :3].copy()
        img = text(img, "WE'RE GROWING", (W / 2, 385), fE, C['sky'], 'mm', spacing=4)
        img = text(img, 'NOW', (W / 2, 445), fT, '#FFFFFF', 'mm', spacing=3)
        img = text(img, 'HIRING', (W / 2, 528), fT, '#FFFFFF', 'mm', spacing=3)
        img = text(img, 'APPLY TODAY', (W / 2, 609), fBtn, C['ink'], 'mm', spacing=2)
        img = text(img, 'The right talent. Right now.', (W / 2, 760), fB, MUTED, 'mm')
        img = paste_rgba(img, lg, (W - lg.width) // 2, 860)
        yield img

JOBS = {
    'element_glass_notification': (notification, 600, 300, 15, 'bayer:bayer_scale=5'),
    'element_progress_bar': (progress, 600, 120, 20, 'none'),
    'element_typing_dots': (typing, 240, 240, 20, 'none'),
    'element_scroll_down': (scroll_down, 160, 240, 20, 'none'),
    'element_success_check': (success, 240, 240, 20, 'none'),
    'element_apply_button': (apply_button, 480, 160, 20, 'none'),
    'infographic_state_tiles': (state_tiles, 800, 450, 15, 'bayer:bayer_scale=5'),
    'infographic_office_cities': (city_ticker, 800, 450, 15, 'bayer:bayer_scale=5'),
    'graphic_tagline_kinetic': (tagline_kinetic, 800, 450, 15, 'bayer:bayer_scale=5'),
    'graphic_happy_holidays_square': (holidays, 600, 600, 15, 'bayer:bayer_scale=5'),
    'graphic_now_hiring_story': (story_hiring, 540, 960, 12, 'bayer:bayer_scale=5'),
}

if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        f, w, h, fps, d = JOBS[n]
        encode(f(), w, h, fps, OUT + f'{n}.gif', dither=d, lossy=40 if d != 'none' else 20)
        print(n, flush=True)
