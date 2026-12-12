import sys, math, numpy as np, cv2, cairosvg, re
from PIL import Image
from lib import *
from elements import glass, rr_path, cyc

OUT = ROOT  # lib.encode saves each GIF in its GIFs folder
TAU = 2 * math.pi
LOGO = ROOT + 'assets/logo/'
ICDIR = 'node_modules/lucide-static/icons/'
MUTED = '#C9D6E6'

def logo(name, width):
    im = Image.open(LOGO + name).convert('RGBA'); im = im.crop(im.getbbox())
    return im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)

def icon_img(name, size, color, sw=2):
    s = open(ICDIR + name + '.svg').read().replace('currentColor', color).replace('stroke-width="2"', f'stroke-width="{sw}"')
    s = re.sub(r'width="24"', f'width="{size}"', s, 1); s = re.sub(r'height="24"', f'height="{size}"', s, 1)
    png = cairosvg.svg2png(bytestring=s.encode())
    return Image.open(__import__('io').BytesIO(png)).convert('RGBA')

def fade_all(t, a=.88, b=.98): return 1 - ease(cyc(t, a, b))

# ---------------- infographics ----------------
def stats():
    W, H, FPS, N = 800, 450, 15, 105  # 7s
    data = [(14, '', 'OFFICES'), (9, '', 'STATES'), (6, '+', 'INDUSTRIES')]
    fN, fL, fE = font('stat', 80), font('title', 24), font('body', 15, 600)
    for i in range(N):
        t = i / N; o = fade_all(t)
        base = glows(W, H, t)
        arr, s, ctx = surface(W, H, base)
        for k in (1, 2):
            a = ease(cyc(t, .05, .25)) * o * .25
            ctx.set_source_rgba(1, 1, 1, a); ctx.set_line_width(1); ctx.move_to(W * k / 3, 150); ctx.line_to(W * k / 3, 360); ctx.stroke()
        img = arr[..., :3].copy()
        img = text(img, 'RHM STAFFING BY THE NUMBERS', (W / 2, 80), fE, C['sky'], 'mm', o * ease(cyc(t, .02, .12)), spacing=3)
        for k, (v, suf, lab) in enumerate(data):
            cx = W * (k + .5) / 3
            p = ease_out(cyc(t, .08 + k * .06, .45 + k * .06))
            img = text(img, f'{round(v * p)}{suf if p > .95 else ""}', (cx, 250), fN, '#FFFFFF', 'mm', o * min(1, p * 4))
            img = text(img, lab, (cx, 335), fL, MUTED, 'mm', o * ease(cyc(t, .3 + k * .06, .45 + k * .06)), spacing=3)
        yield img

def process():
    W, H, FPS, N = 800, 450, 15, 105
    steps = [('file-text', 'Apply'), ('search', 'Get screened'), ('handshake', 'Get matched'), ('briefcase', 'Start work')]
    xs = [130, 310, 490, 670]; Y = 225
    icons = [icon_img(n, 44, C['white']) for n, _ in steps]
    fT, fL, fE = font('title', 44), font('display', 22, 600), font('body', 13, 600)
    for i in range(N):
        t = i / N; o = fade_all(t)
        base = glows(W, H, 0, base='white', glows=[('b50', 1, .2, .2, .6, 0, 0, 0, 1), ('sky200', .35, .95, .1, .45, 0, 0, 0, 1)])
        arr, s, ctx = surface(W, H, base)
        ribbon(ctx, W, H, t, lines=14, color='blue', alpha=.16 * o, cy=.78, amp=.08, spread=.18, fade='both', lw=1)
        p = ease(cyc(t, .1, .62))
        ctx.set_line_width(4); ctx.set_source_rgba(*rgb(C['b100'], o)); ctx.move_to(xs[0], Y); ctx.line_to(xs[-1], Y); ctx.stroke()
        ctx.set_source_rgba(*rgb(C['sky'], o)); ctx.move_to(xs[0], Y); ctx.line_to(xs[0] + (xs[-1] - xs[0]) * p, Y); ctx.stroke()
        pops = []
        for k, x in enumerate(xs):
            q = ease_back(cyc(t, .08 + k * .17, .2 + k * .17)); pops.append(q)
            if q <= 0: continue
            r = 44 * q
            ctx.set_source_rgba(*rgb(C['b100'], o * .7)); ctx.arc(x, Y, r + 10, 0, TAU); ctx.fill()
            ctx.set_source_rgba(*rgb(C['blue'] if k < 3 else C['navy'], o)); ctx.arc(x, Y, r, 0, TAU); ctx.fill()
        img = arr[..., :3].copy()
        img = text(img, 'HOW IT WORKS', (W / 2, 82), fT, C['navy'], 'mm', o, spacing=2)
        for k, x in enumerate(xs):
            q = pops[k]
            if q > .3: img = paste_rgba(img, icons[k], int(x - 22), int(Y - 22), o * min(1, (q - .3) * 3))
            a = o * ease(cyc(t, .14 + k * .17, .26 + k * .17))
            img = text(img, f'STEP {k + 1}', (x, Y + 78), fE, C['blue'], 'mm', a, spacing=2)
            img = text(img, steps[k][1], (x, Y + 106), fL, C['ink'], 'mm', a)
        yield img

def industries():
    W, H, FPS, N = 800, 450, 15, 105
    items = [('factory', 'Manufacturing'), ('hard-hat', 'Construction'), ('drafting-compass', 'Architecture'),
             ('cog', 'Engineering'), ('wrench', 'Skilled Trades'), ('flask-conical', 'Pharmaceuticals')]
    icons = [icon_img(n, 30, C['sky']) for n, _ in items]
    fT, fL, fE = font('title', 44), font('display', 24, 600), font('body', 14, 600)
    cw, ch = 320, 72
    pos = [(60 + (k % 2) * (cw + 40), 150 + (k // 2) * (ch + 22)) for k in range(6)]
    for i in range(N):
        t = i / N; o = fade_all(t)
        img = glows(W, H, t)
        for k, (x, y) in enumerate(pos):
            p = ease_out(cyc(t, .08 + k * .07, .3 + k * .07))
            if p <= 0: continue
            dx = (1 - p) * (-60 if k % 2 == 0 else 60)
            arr, s, ctx = surface(W, H, img)
            rr_path(ctx, x + dx, y, cw, ch, 18)
            ctx.set_source_rgba(1, 1, 1, .10 * p * o); ctx.fill_preserve(); ctx.set_source_rgba(1, 1, 1, .22 * p * o); ctx.set_line_width(1); ctx.stroke()
            ctx.set_source_rgba(*rgb(C['sky'], .16 * p * o)); ctx.arc(x + dx + 40, y + ch / 2, 24, 0, TAU); ctx.fill()
            img = arr[..., :3].copy()
            img = paste_rgba(img, icons[k], int(x + dx + 25), int(y + ch / 2 - 15), p * o)
            img = text(img, items[k][1], (x + dx + 82, y + ch / 2 + 2), fL, '#FFFFFF', 'lm', p * o)
        img = text(img, 'INDUSTRIES WE STAFF', (60, 85), fT, '#FFFFFF', 'lm', o * ease(cyc(t, 0, .1)), spacing=2)
        img = text(img, 'AND MORE', (W - 60, 88), fE, C['sky'], 'rm', o * ease(cyc(t, .5, .6)), spacing=3)
        yield img

def offices():
    W, H, FPS, N = 800, 450, 15, 105
    seg = [(5, 'Illinois', C['blue']), (2, 'Tennessee', C['sky']), (7, 'Other states, 1 each', C['navy'])]
    tot = 14; cx, cy, R = 250, 245, 120
    fN, fL, fT, fS = font('stat', 66), font('body', 20, 500), font('title', 44), font('title', 18)
    fC = font('stat', 26)
    for i in range(N):
        t = i / N; o = fade_all(t)
        arr, s, ctx = surface(W, H); fill_bg(ctx, W, H, C['g50'])
        ctx.set_line_width(34); ctx.set_source_rgba(*rgb(C['g200'], o)); ctx.arc(cx, cy, R, 0, TAU); ctx.stroke()
        p = ease(cyc(t, .08, .55)); a0 = -math.pi / 2; acc = 0
        for v, lab, col in seg:
            s0 = acc / tot; s1 = (acc + v) / tot; acc += v
            e = min(s1, p)
            if e > s0:
                ctx.set_source_rgba(*rgb(col, o)); ctx.arc(cx, cy, R, a0 + TAU * s0 + .02, a0 + TAU * e - .02 * (e == s1)); ctx.stroke()
        img = arr[..., :3].copy()
        img = text(img, 'WHERE WE ARE', (430, 95), fT, C['navy'], 'lm', o * ease(cyc(t, 0, .1)), spacing=2)
        img = text(img, str(round(14 * p)), (cx, cy - 8), fN, C['ink'], 'mm', o)
        img = text(img, 'OFFICES', (cx, cy + 42), fS, C['g500'], 'mm', o, spacing=3)
        for k, (v, lab, col) in enumerate(seg):
            a = o * ease(cyc(t, .15 + k * .14, .3 + k * .14)); y = 190 + k * 70
            arr2, s2, c2 = surface(W, H, img)
            c2.set_source_rgba(*rgb(col, a)); rr_path(c2, 430, y - 14, 28, 28, 7); c2.fill()
            img = arr2[..., :3].copy()
            img = text(img, str(v) if k < 2 else '7', (480, y), fC, C['ink'], 'lm', a)
            img = text(img, lab, (528, y + 2), fL, C['g700'], 'lm', a)
        yield img

# ---------------- graphics ----------------
def logo_reveal():
    W, H, FPS, N = 800, 450, 15, 105
    lg = logo('rhm-horizontal-white.png', 560); lw, lh = lg.size
    lx, ly = (W - lw) // 2, 180
    fTag = font('title', 30)
    for i in range(N):
        t = i / N; o = fade_all(t, .86, .97)
        base = glows(W, H, t)
        arr, s, ctx = surface(W, H, base)
        ribbon(ctx, W, H, t, lines=18, alpha=.40, cy=.62)
        img = arr[..., :3].copy()
        p = ease(cyc(t, .08, .32))
        cut = int(lw * p)
        if cut > 0:
            img = paste_rgba(img, lg.crop((0, 0, cut, lh)), lx, ly, o)
        if 0 < p < 1:  # sky leading bar
            arr2, s2, c2 = surface(W, H, img); c2.set_source_rgba(*rgb(C['sky'])); c2.rectangle(lx + cut, ly - 14, 4, lh + 28); c2.fill(); img = arr2[..., :3].copy()
        img = text(img, 'THE RIGHT TALENT. RIGHT NOW.', (W / 2, ly + lh + 52), fTag, C['sky'], 'mm', o * ease(cyc(t, .34, .46)), spacing=4)
        yield img

def now_hiring():
    S, FPS, N = 600, 15, 90
    lg = logo('rhm-horizontal-white.png', 280)
    fE, fT, fB = font('body', 16, 600), font('title', 96), font('body', 22, 400)
    for i in range(N):
        t = i / N
        base = glows(S, S, t)
        arr, s, ctx = surface(S, S, base)
        ribbon(ctx, S, S, t, lines=18, alpha=.5, cy=.5, amp=.2)
        base = arr[..., :3].copy()
        img = glass(base, lambda c: rr_path(c, 60, 150, 480, 270, 28), tone='dark', blur=24)
        img = text(img, "WE'RE GROWING", (S / 2, 205), fE, C['sky'], 'mm', spacing=4)
        img = text(img, 'NOW HIRING', (S / 2, 285), fT, '#FFFFFF', 'mm', spacing=3)
        img = text(img, 'The right talent. Right now.', (S / 2, 360), fB, MUTED, 'mm')
        img = paste_rgba(img, lg, (S - lg.width) // 2, 500)
        yield img

def icon_glow():
    S, FPS, N = 400, 15, 45
    ic = logo('icon/rhm-icon-white.png', 150)
    for i in range(N):
        t = i / N
        arr, s, ctx = surface(S, S); fill_bg(ctx, S, S, C['navy'])
        for k in range(3):
            u = (t + k / 3) % 1
            ctx.set_source_rgba(*rgb(C['sky'], (1 - u) ** 2 * .5)); ctx.set_line_width(2); ctx.arc(S / 2, S / 2, 120 + u * 90, 0, TAU); ctx.stroke()
        g = __import__('cairocffi').RadialGradient(S / 2, S / 2, 20, S / 2, S / 2, 150)
        pulse = .5 + .5 * math.cos(TAU * t)
        g.add_color_stop_rgba(0, *rgb(C['blue'])[:3], .9); g.add_color_stop_rgba(1, *rgb(C['blue'])[:3], 0)
        ctx.set_source(g); ctx.arc(S / 2, S / 2, 150, 0, TAU); ctx.fill()
        ctx.set_source_rgba(*rgb(C['sky'], .25 + .2 * pulse)); ctx.set_line_width(1.5); ctx.arc(S / 2, S / 2, 120, 0, TAU); ctx.stroke()
        img = arr[..., :3].copy()
        img = paste_rgba(img, ic, (S - ic.width) // 2, (S - ic.height) // 2)
        yield img

def banner():
    W, H, FPS, N = 600, 200, 15, 120
    lg = logo('rhm-horizontal-white.png', 330)
    fT = font('title', 17)
    prot = np.clip(1 - np.linspace(0, 1, W) * 1.6, 0, 1).astype(np.float32)[None, :, None] * .65
    for i in range(N):
        t = i / N
        base = glows(W, H, t)
        arr, s, ctx = surface(W, H, base)
        ribbon(ctx, W, H, t, lines=16, alpha=.5, cy=.5, amp=.22, spread=.45, fade='none', lw=1)
        img = arr[..., :3].astype(np.float32)
        img = (img * (1 - prot) + bgr8(C['ink']) * prot).astype(np.uint8)
        img = paste_rgba(img, lg, 36, 78)
        img = text(img, 'THE RIGHT TALENT. RIGHT NOW.', (37, 128), fT, C['sky'], 'lm', spacing=3)
        yield img

JOBS = {
    'infographic_by_the_numbers': (stats, 800, 450, 15),
    'infographic_how_it_works': (process, 800, 450, 15),
    'infographic_industries': (industries, 800, 450, 15),
    'infographic_offices_donut': (offices, 800, 450, 15),
    'graphic_logo_reveal': (logo_reveal, 800, 450, 15),
    'graphic_now_hiring_square': (now_hiring, 600, 600, 15),
    'graphic_icon_pulse': (icon_glow, 400, 400, 15),
    'graphic_email_banner': (banner, 600, 200, 15),
}

if __name__ == '__main__':
    for n in (sys.argv[1:] or JOBS):
        f, w, h, fps = JOBS[n]
        encode(f(), w, h, fps, OUT + f'{n}.gif')
        print(n)
