import qrcode, cairocffi as cairo, hashlib
def matrix(data):
    q=qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q,border=0); q.add_data(data); q.make(fit=True)
    return q.get_matrix()
def draw(data,color,out,px=1200,border=4,cut=0.38,bg=None):
    # Allowed: Navy, Blue or Ink on white, or White on Navy or Ink. Never Sky: it is too light for cameras.
    if color.upper()=='#52C0E4': raise ValueError('Never use Sky for QR codes. Use White on Navy or Ink instead.')
    if bg is None: bg='#02195C' if color.upper()=='#FFFFFF' else '#FFFFFF'
    M=matrix(data); n=len(M); N=n+2*border; s=px/N
    surf=cairo.ImageSurface(cairo.FORMAT_ARGB32,px,px); c=cairo.Context(surf)
    c.set_source_rgb(*[int(bg[i:i+2],16)/255 for i in (1,3,5)]); c.paint()
    r,g,b=[int(color[i:i+2],16)/255 for i in (1,3,5)]; c.set_source_rgb(r,g,b)
    def d(y,x): return 0<=y<n and 0<=x<n and M[y][x]
    def finder(y,x): return any(y0<=y<y0+7 and x0<=x<x0+7 for y0,x0 in [(0,0),(0,n-7),(n-7,0)])
    def h(y,x): return int(hashlib.md5(f'{y},{x}'.encode()).hexdigest(),16)%3!=0
    for y in range(n):
        for x in range(n):
            if not M[y][x]: continue
            X=(x+border)*s; Y=(y+border)*s; k=cut*s
            pts=[[X,Y],[X+s,Y],[X+s,Y+s],[X,Y+s]]  # tl,tr,br,bl
            if not finder(y,x):
                L,R,U,D=d(y,x-1),d(y,x+1),d(y-1,x),d(y+1,x)
                if R and not L and not U and not D and h(y,x): pts[3][0]+=k      # left end of horizontal run: cut bottom-left
                elif L and not R and not U and not D and h(y,x): pts[1][0]-=k    # right end: cut top-right
                elif D and not U and not L and not R and h(y,x): pts[0][1]+=k    # top end of vertical run: cut top-left
                elif U and not D and not L and not R and h(y,x): pts[2][1]-=k    # bottom end: cut bottom-right
            cx,cy=X+s/2,Y+s/2
            pts=[[p[0]+(0.6 if p[0]>cx else -0.6),p[1]+(0.6 if p[1]>cy else -0.6)] for p in pts]
            c.move_to(*pts[0])
            for p in pts[1:]: c.line_to(*p)
            c.close_path(); c.fill()
    surf.write_to_png(out)
