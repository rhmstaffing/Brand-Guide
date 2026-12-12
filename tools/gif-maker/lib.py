import math, subprocess, numpy as np, cv2, cairocffi as cairo
from PIL import Image, ImageDraw, ImageFont

import os
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')) + '/'
BG = ROOT
C = dict(ink='#060F1A', navy='#02195C', blue='#084FA3', sky='#52C0E4', silver='#BEC3C8',
         white='#FFFFFF', b50='#EEF5FC', b100='#D8E8F7', b200='#AFCFEE', b300='#7FB2E1',
         b400='#3F84CB', sky200='#A8DFF1', g50='#F5F7F9', g200='#DCE0E4', g500='#737B85', g700='#363E49')

def rgb(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)

def bgr8(h):
    r, g, b, _ = rgb(h); return np.array([b * 255, g * 255, r * 255], np.float32)

FONTS = dict(title=BG + 'fonts/RHM_Title.ttf', body=BG + 'fonts/GoogleSans-VariableFont.ttf',
             display=BG + 'fonts/JosefinSans-VariableFont_wght.ttf', stat=BG + 'fonts/RHM-Subtitle-Regular.ttf')

def font(kind, size, weight=None):
    f = ImageFont.truetype(FONTS[kind], size)
    if weight:
        try: f.set_variation_by_axes([weight])
        except Exception: pass
    return f

def ease(t):  # ease in-out cubic
    t = min(max(t, 0), 1); return 4 * t * t * t if t < .5 else 1 - (-2 * t + 2) ** 3 / 2

def ease_out(t):
    t = min(max(t, 0), 1); return 1 - (1 - t) ** 3

def ease_back(t):
    t = min(max(t, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2

# ---------- cairo <-> numpy ----------
def surface(w, h, base=None):
    arr = np.zeros((h, w, 4), np.uint8)
    if base is not None:
        arr[..., :3] = base; arr[..., 3] = 255
    s = cairo.ImageSurface.create_for_data(memoryview(arr.reshape(-1)), cairo.FORMAT_ARGB32, w, h)
    return arr, s, cairo.Context(s)

def fill_bg(ctx, w, h, col):
    ctx.set_source_rgba(*rgb(col)); ctx.rectangle(0, 0, w, h); ctx.fill()

# ---------- living gradient (4 blurred glows on closed loops) ----------
GLOWS = [  # colour, alpha, cx, cy, radius(frac of w), orbit rx, ry, phase, direction
    ('ink', 1.0, .18, .10, .55, .10, .12, 0.0, 1),
    ('sky', .80, .88, .05, .55, .12, .10, 1.7, -1),
    ('blue', .95, .55, 1.0, .60, .14, .10, 3.1, 1),
    ('navy', .90, .70, .30, .42, .10, .14, 4.4, -1),
]

def glows(w, h, t, base='navy', glows=GLOWS, q=4, grain=None):
    """t in [0,1) loop phase. Returns uint8 BGR."""
    sw, sh = w // q, h // q
    img = np.empty((sh, sw, 3), np.float32); img[:] = bgr8(C[base])
    yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)
    for col, a, cx, cy, r, rx, ry, ph, d in glows:
        ang = 2 * math.pi * t * d + ph
        px = (cx + rx * math.cos(ang)) * sw; py = (cy + ry * math.sin(ang)) * sh
        rr = r * sw
        dist = np.sqrt((xx - px) ** 2 + (yy - py) ** 2) / rr
        m = np.clip(1 - dist, 0, 1); m = (m * m * (3 - 2 * m)) * a
        img = img * (1 - m[..., None]) + bgr8(C[col]) * m[..., None]
    img = cv2.GaussianBlur(img, (0, 0), sw / 30)
    out = cv2.resize(img, (w, h), interpolation=cv2.INTER_CUBIC)
    if grain is not None: out = out + grain
    return np.clip(out, 0, 255).astype(np.uint8)

def make_grain(w, h, amt=7, seed=3):
    rng = np.random.default_rng(seed)
    g = rng.normal(0, amt, (h, w)).astype(np.float32)
    return g[..., None]

# ---------- signature line ribbon ----------
def ribbon(ctx, w, h, t, lines=18, color='white', alpha=.55, cy=.55, amp=.16, spread=.30,
           fade='right', lw=1.3, waves=1.15, twist=1.0, yshift=0.0):
    """Lines fan wide and pinch where they cross; undulates in place. t in [0,1)."""
    TAU = 2 * math.pi
    for i in range(lines):
        u = (i / (lines - 1)) - .5  # -0.5..0.5
        ctx.new_path()
        steps = 90
        for s in range(steps + 1):
            x = s / steps
            base = math.sin(TAU * (waves * x) + TAU * t) * amp + math.sin(TAU * (.5 * x) - TAU * t + 1.3) * amp * .45
            width = math.cos(TAU * (0.8 * x) - TAU * t * twist + 0.6) * spread
            y = cy + yshift + base + u * width
            X, Y = x * (w + 40) - 20, y * h
            (ctx.move_to if s == 0 else ctx.line_to)(X, Y)
        r, g, b, _ = rgb(C[color])
        if fade == 'right':
            gr = cairo.LinearGradient(0, 0, w, 0)
            gr.add_color_stop_rgba(0, r, g, b, alpha); gr.add_color_stop_rgba(.55, r, g, b, alpha * .8)
            gr.add_color_stop_rgba(1, r, g, b, 0.0)
        elif fade == 'both':
            gr = cairo.LinearGradient(0, 0, w, 0)
            gr.add_color_stop_rgba(0, r, g, b, 0); gr.add_color_stop_rgba(.25, r, g, b, alpha)
            gr.add_color_stop_rgba(.75, r, g, b, alpha); gr.add_color_stop_rgba(1, r, g, b, 0)
        else:
            gr = cairo.SolidPattern(r, g, b, alpha)
        ctx.set_source(gr); ctx.set_line_width(lw); ctx.stroke()

# ---------- text via PIL onto BGR array ----------
def text(arr_bgr, s, xy, f, fill='#FFFFFF', anchor='la', alpha=1.0, spacing=0):
    if alpha <= 0: return arr_bgr
    h, w = arr_bgr.shape[:2]
    layer = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(layer)
    if spacing:
        x, y = xy
        tot = sum(d.textlength(ch, font=f) + spacing for ch in s) - spacing
        if anchor[0] == 'm': x -= tot / 2
        if anchor[0] == 'r': x -= tot
        anchor = 'l' + anchor[1]
        for ch in s:
            d.text((x, y), ch, font=f, fill=255, anchor=anchor); x += d.textlength(ch, font=f) + spacing
    else:
        d.text(xy, s, font=f, fill=255, anchor=anchor)
    m = np.asarray(layer, np.float32)[..., None] / 255 * alpha
    col = bgr8(fill)
    return (arr_bgr * (1 - m) + col * m).astype(np.uint8)

def paste_rgba(arr_bgr, img_rgba, x, y, alpha=1.0):
    a = np.asarray(img_rgba, np.float32)
    h, w = a.shape[:2]; H, W = arr_bgr.shape[:2]
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + w, W), min(y + h, H)
    if x1 <= x0 or y1 <= y0: return arr_bgr
    sub = a[y0 - y:y1 - y, x0 - x:x1 - x]
    m = sub[..., 3:4] / 255 * alpha
    out = arr_bgr.astype(np.float32)
    out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * (1 - m) + sub[..., 2::-1] * m
    return out.astype(np.uint8)

# ---------- encoder ----------
def gif_dest(name):
    """Each GIF goes in the GIFs folder next to static files of the same kind."""
    if name.startswith('background_'): return 'assets/backgrounds/GIFs/'
    if name.startswith('icon_'): return 'assets/icons/GIFs/'
    if name.startswith('element_'): return 'assets/motion/GIFs/'
    if name.startswith('infographic_'): return 'templates/infographics/GIFs/'
    if name in ('graphic_logo_reveal.gif', 'graphic_icon_pulse.gif'): return 'assets/logo/GIFs/'
    return 'templates/social/GIFs/'

def encode(frames, w, h, fps, path, dither='bayer:bayer_scale=5', colors=256, lossy=40):
    """frames: iterable of uint8 BGR arrays."""
    name = os.path.basename(path); path = ROOT + gif_dest(name) + name; os.makedirs(os.path.dirname(path), exist_ok=True)
    pal = f"[0:v]split[a][b];[a]palettegen=max_colors={colors}:stats_mode=full[p];[b][p]paletteuse=dither={dither}" + (":diff_mode=rectangle")
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{w}x{h}', '-r', str(fps),
           '-i', '-', '-filter_complex', pal, '-loop', '0', path]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    n = 0
    for f in frames:
        p.stdin.write(np.ascontiguousarray(f[..., :3]).tobytes()); n += 1
    p.stdin.close(); p.wait()
    subprocess.run(['gifsicle', '-O3', f'--lossy={lossy}', '-b', path], check=True)
    return n
