src=open('sangue.py').read();exec(src[:src.index("E={'ui_sangue_topo'")])
r=random.Random(4);art.rnd.seed(4)
def borda(x0,y0,x1,y1,j):
    P=[]
    for (ax,ay,bx,by) in((x0,y0,x1,y0+4),(x1,y0+4,x1-5,y1),(x1-5,y1,x0+6,y1-5),(x0+6,y1-5,x0,y0)):
        n=int(math.hypot(bx-ax,by-ay)/11)
        for i in range(n):
            t=i/n;k=r.uniform(-j,j)*(2.1 if r.random()<.16 else 1);dx,dy=by-ay,ax-bx;q=math.hypot(dx,dy);P.append((ax+(bx-ax)*t+dx/q*k,ay+(by-ay)*t+dy/q*k))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
d=borda(14,22,428,218,3.6)
s='<defs><clipPath id="bb"><path d="'+d+'"/></clipPath><radialGradient id="bg" cx=".5" cy=".5" r=".72"><stop offset=".5" stop-color="#d9c194"/><stop offset=".86" stop-color="#b8935d"/><stop offset="1" stop-color="#6d4526"/></radialGradient></defs>'
s+=f'<path class="f" d="{d}" fill="#0d0809" transform="translate(4 7)" opacity=".6"/>'+S(d,'url(#bg)',4)
s+='<g clip-path="url(#bb)">'+L('M22 122Q220 114 424 124',1.6,'#8d6a40')+L('M300 24Q296 120 303 216',1.4,'#8d6a40')
s+=''.join(L(f'M{x} {y}q{w} -3 {2*w} 1',1.3,'#8d6a40') for x,y,w in((34,60,16),(350,70,20),(60,196,22),(330,190,18),(384,150,10)))
s+=poca(r,424,214,50,34,R2)+poca(r,20,26,26,16,R2)+respingo(r,404,196,42,6)+'</g>'
for x,y,w,h in((352,212,7,38),(376,210,9,66),(400,210,6,26)):s+=S(gota(r,x,y,w,h),R1,2.6)
# prego
s+=C(221,22,13,'#4b4648',3.4,ry=11)+L('M213 18Q219 12 228 15',2.6,'#a39a94')
W,H=442,290
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':W,'height':H});g.set_content(CSS+svg(f'0 0 {W} {H}',W,H,s));im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save('../web/img/ui_bilhete.webp',quality=84)
