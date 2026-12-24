import art,random,math,io,os
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('ui.py').read();exec(src[src.index("D='<defs>"):src.index("E={}")])
R1,R2,LZ='#7c1a17','#5c100f','#b5453a'
def gota(r,x,y,w,h):return f'M{x-w} {y}Q{x-w*.7:.0f} {y+h*.5:.0f} {x-w*.55:.0f} {y+h*.8:.0f}Q{x-w*.9:.0f} {y+h:.0f} {x} {y+h+w*.6:.0f}Q{x+w*.9:.0f} {y+h:.0f} {x+w*.55:.0f} {y+h*.8:.0f}Q{x+w*.7:.0f} {y+h*.5:.0f} {x+w} {y}'
def escorre(seed,W,H,n,esc=1):
    r=random.Random(seed);art.rnd.seed(seed);s=''
    for cor,k,b in((R2,1,34),(R1,.72,20)):
        d=f'M-20 -20V{b*esc:.0f}';x=-20;br=''
        while x<W+20:
            g=r.uniform(24,74)*esc;w=r.uniform(8,17)*esc;h=(r.random()**2.1*(H-90*esc)+26*esc)*k
            y=b*esc+r.uniform(-6,8)*esc;cx=x+g+w
            d+=f'Q{x+g*.5:.0f} {y-r.uniform(4,20)*esc:.0f} {cx-w:.0f} {y:.0f}Q{cx-w*.62:.0f} {y+h*.4:.0f} {cx-w*.5:.0f} {y+h*.78:.0f}Q{cx-w*.95:.0f} {y+h:.0f} {cx:.0f} {y+h+w*.7:.0f}Q{cx+w*.95:.0f} {y+h:.0f} {cx+w*.5:.0f} {y+h*.78:.0f}Q{cx+w*.62:.0f} {y+h*.4:.0f} {cx+w:.0f} {y:.0f}'
            if h>60*esc:br+=L(f'M{cx-w*.18:.0f} {y+h*.45:.0f}Q{cx-w*.24:.0f} {y+h*.8:.0f} {cx-w*.3:.0f} {y+h*.96:.0f}',2.6*esc,LZ)
            x=cx+w
        d+=f'L{W+20} -20Z';s+=S(d,cor,3.6*esc,((0,0,W,int(60*esc)),14,12*esc,.5))+br
    return svg(f'0 0 {W} {H}',W,H,s)
def forma(r,cx,cy,rx,ry,pontas,k=1):
    f=[(m,r.uniform(.02,.10)/m**.4,r.uniform(0,6.28)) for m in(2,3,5,7)];P=[]
    for i in range(160):
        a=i/160*2*math.pi;q=1+sum(v*math.sin(m*a+z) for m,v,z in f)
        for (b,h,w) in pontas:
            e=abs((a-b+math.pi)%(2*math.pi)-math.pi);q+=h*math.exp(-(e/w)**2)
        P.append((cx+rx*q*k*math.cos(a),cy+ry*q*k*math.sin(a)))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'
def poca(r,cx,cy,rx,ry,cor,w=3.4,hat=True):
    pt=[(r.uniform(0,6.28),r.uniform(.22,.62),r.uniform(.05,.10)) for _ in range(r.randint(5,8))];st=r.getstate()
    s=S(forma(r,cx,cy,rx,ry,pt),cor,w)
    for b,h,z in pt:
        for q in(1.12,1.34):
            t=(1+h)*q;s+=C(cx+rx*t*math.cos(b),cy+ry*t*math.sin(b),r.uniform(4,9)*(1.4-q*.4),cor,2.4,ry=r.uniform(3,6))
    if cor==R2:
        r.setstate(st);s+=F(forma(r,cx,cy-ry*.05,rx,ry,[(b,h*.55,z*.7) for b,h,z in pt],.84),R1)
        s+=L(f'M{cx-rx*.62:.0f} {cy-ry*.12:.0f}Q{cx-rx*.5:.0f} {cy-ry*.52:.0f} {cx-rx*.05:.0f} {cy-ry*.58:.0f}',5,LZ)+L(f'M{cx+rx*.08:.0f} {cy-ry*.58:.0f}L{cx+rx*.16:.0f} {cy-ry*.56:.0f}',5,LZ)+L(f'M{cx+rx*.3:.0f} {cy+ry*.5:.0f}Q{cx+rx*.55:.0f} {cy+ry*.4:.0f} {cx+rx*.62:.0f} {cy+ry*.12:.0f}',2.6,R2)
    return s
def respingo(r,cx,cy,R,n):
    s=''
    for _ in range(n):
        a=r.uniform(0,2*math.pi);q=R*r.uniform(.9,2.1);x,y=cx+q*math.cos(a),cy+q*.62*math.sin(a);z=r.uniform(3,11)
        s+=G(f'translate({x:.0f} {y:.0f}) rotate({math.degrees(math.atan2(.62*math.sin(a),math.cos(a))):.0f})',S(f'M{-z*1.9:.1f} 0Q0 {-z:.1f} {z*1.3:.1f} 0Q0 {z:.1f} {-z*1.9:.1f} 0Z',R1,2.4))
    return s
def mesa1(seed):# selo 2: primeiras gotas e garras
    r=random.Random(seed);art.rnd.seed(seed);s=''
    for x0,y0 in((250,150),(1010,420)):
        for k in range(4):
            x=x0+k*34;y=y0+k*9;s+=S(f'M{x} {y}Q{x+34} {y+70} {x+30} {y+190}Q{x+20} {y+80} {x-6} {y+6}Z','#1a0d0b',2.2)
    for x,y,a,b in((180,470,58,30),(1130,170,64,32),(620,560,44,22)):s+=poca(r,x,y,a,b,R2)+respingo(r,x,y,a,5)
    return svg('0 0 1280 620',1280,620,s)
def mesa2(seed):# selo 3: a mesa toda
    r=random.Random(seed);art.rnd.seed(seed);s=''
    for x,y,a,b in((150,350,120,60),(1130,370,128,62),(640,500,190,62),(370,545,84,34),(930,555,92,36),(420,150,84,34),(900,135,92,36),(650,290,104,40)):
        s+=poca(r,x,y,a,b,R2)+respingo(r,x,y,a,7)
    for x,y,k,a in((250,235,1,-24),(1075,250,-1,20)):# marcas de mão
        h=''.join(S(f'M{-7+d*15} {-22-abs(d)*-5}q-9 -46 {d*4} -62q15 0 {12-d} 62Z',R1,2.4) for d in(-1.5,-.5,.5,1.5))+S('M-32-16Q-36 30-4 42Q34 36 32-14Q0-30-32-16Z',R1,2.6)+S('M30 8Q58-6 66-26Q54-36 28-10Z',R1,2.4)
        s+=G(f'translate({x} {y}) rotate({a}) scale({k*1.05} 1.05)',h)
    return svg('0 0 1280 620',1280,620,s)
E={'ui_sangue_topo':(escorre(7,1280,330,20),1280,330),'ui_sangue_topo2':(escorre(12,560,230,9,.8),560,230),'ui_sangue1':(mesa1(3),1280,620),'ui_sangue2':(mesa2(9),1280,620)}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(s,w,h) in E.items():
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(CSS+s);im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(f'../web/img/{k}.webp',quality=80);print(k,os.path.getsize(f'../web/img/{k}.webp')//1024,'KB')
o=Image.new('RGB',(1300,1640),'#4d3428');y=0
for k in('ui_sangue_topo','ui_sangue1','ui_sangue2'):im=Image.open(f'../web/img/{k}.webp').convert('RGBA');o.paste(im,(0,y),im);y+=im.height+20
o.save('/tmp/A.png')
