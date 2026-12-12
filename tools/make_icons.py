import cairosvg, io, os, numpy as np
from PIL import Image, ImageDraw
D='node_modules/lucide-static/icons/'
C={'blue':'#084FA3','navy':'#02195C','sky':'#52C0E4','white':'#FFFFFF'}
INNER={'blue':'#FFFFFF','navy':'#FFFFFF','sky':'#02195C','white':'#02195C'}
def glyph(name,box,color):
    s=open(D+name+'.svg').read().replace('stroke="currentColor"',f'stroke="{color}"')
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=s.encode(),output_width=box,output_height=box))).convert('RGBA')
def shape(size,kind,rgba):
    ss=4; S=size*ss; m=Image.new('L',(S,S),0); d=ImageDraw.Draw(m)
    if kind=='circle': d.ellipse((0,0,S-1,S-1),fill=255)
    else: d.rounded_rectangle((0,0,S-1,S-1),radius=int(S*96/512),fill=255)
    m=m.resize((size,size),Image.LANCZOS)
    im=Image.new('RGBA',(size,size),rgba[:3]+(0,)); a=np.array(m).astype(float)*rgba[3]/255
    arr=np.array(im); arr[...,3]=a.astype(np.uint8); return Image.fromarray(arr)
def hexrgb(h): return tuple(int(h[i:i+2],16) for i in (1,3,5))
def make(name,style,color,size):
    if style=='line':
        box=round(size*430/512); c=Image.new('RGBA',(size,size),(0,0,0,0)); g=glyph(name,box,C[color]); o=(size-box)//2; c.alpha_composite(g,(o,o)); return c
    box=size//2; o=size//4
    if style=='tinted-square':
        c=shape(size,'square',hexrgb(C[color])+(38,)); g=glyph(name,box,C[color])
    else:
        c=shape(size,'circle' if style=='solid-circle' else 'square',hexrgb(C[color])+(255,)); g=glyph(name,box,INNER[color])
    c.alpha_composite(g,(o,o)); return c

# Run from the repo root:  python3 tools/make_icons.py [icon-name ...]
# With no names it rebuilds every icon. New icons go in tools/icon_list.py (NEW).
if __name__=='__main__':
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from icon_list import NEW, ORIG
    names={**ORIG, **NEW}; only=sys.argv[1:]
    for fn,lucide in names.items():
        if only and fn not in only: continue
        for style in ['line','solid-circle','solid-square','tinted-square']:
            for color in C:
                for size in (128,512,1024):
                    out=f'assets/icons/{style}/{color}/{size}/{fn}.png'
                    os.makedirs(os.path.dirname(out),exist_ok=True); make(lucide,style,color,size).save(out)
