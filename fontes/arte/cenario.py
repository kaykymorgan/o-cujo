# Cenário de Caçadores e Feras: floresta morta, lua vermelha, mesa queimada
import art,render,random,math,sys
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
D='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="3" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs>'
CSS='<style>body{margin:0;background:#101116}svg{display:block}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}</style>'
def svg(w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{D}<g filter="url(#col)">{s}</g></svg>'
R=random.Random(11);PT='#0b0c0f'
def galho(x,y,a,l,w,n,f,out):
    # um galho afinando, com cotovelos, que se divide
    x2,y2=x+math.cos(a)*l,y+math.sin(a)*l;mx,my=(x+x2)/2+R.uniform(-.14,.14)*l,(y+y2)/2+R.uniform(-.1,.1)*l;px,py=-math.sin(a),math.cos(a);w2=w*.62
    out.append(F(f'M{x+px*w:.1f} {y+py*w:.1f}Q{mx+px*w*.8:.1f} {my+py*w*.8:.1f} {x2+px*w2:.1f} {y2+py*w2:.1f}L{x2-px*w2:.1f} {y2-py*w2:.1f}Q{mx-px*w*.8:.1f} {my-py*w*.8:.1f} {x-px*w:.1f} {y-py*w:.1f}Z',f)+C(x2,y2,w2,f,0) if False else F(f'M{x+px*w:.1f} {y+py*w:.1f}Q{mx+px*w*.8:.1f} {my+py*w*.8:.1f} {x2+px*w2:.1f} {y2+py*w2:.1f}L{x2-px*w2:.1f} {y2-py*w2:.1f}Q{mx-px*w*.8:.1f} {my-py*w*.8:.1f} {x-px*w:.1f} {y-py*w:.1f}Z',f)+dot(round(x2,1),round(y2,1),round(w2,1),f))
    if n:
        for k in([-1,1] if R.random()<.8 else [R.choice([-1,1])]):galho(x2,y2,a+k*R.uniform(.28,.75),l*R.uniform(.55,.8),w2,n-1,f,out)
        if R.random()<.5:galho(mx,my,a+R.choice([-1,1])*R.uniform(.7,1.15),l*.5,w2*.6,max(0,n-2),f,out)
def arvore(x,y,h,f,linha=None):
    o=[];w=h*.045;galho(x,y,-math.pi/2+R.uniform(-.1,.1),h*.42,w,4,f,o);b=F(f'M{x-w*2.6:.0f} {y+6}Q{x-w:.0f} {y-h*.05:.0f} {x-w:.0f} {y-h*.12:.0f}H{x+w:.0f}Q{x+w:.0f} {y-h*.05:.0f} {x+w*2.6:.0f} {y+6}Z',f)
    c='' if not linha else ''.join(L(f'M{x+d:.0f} {y-6}q{R.uniform(-3,3):.0f} {-h*.16:.0f} {R.uniform(-2,2):.0f} {-h*.3:.0f}',1.6,linha) for d in(-w*.5,w*.35))
    return ''.join(o)+b+c
def olhos(x,y,s=1,c='#d9482e'):return ''.join(F(f'M{x+k*11*s-7*s*1:.1f} {y}q{7*s:.1f} {-5*s:.1f} {14*s:.1f} {k*-2*s:.1f}q{-7*s:.1f} {7*s:.1f} {-14*s:.1f} {k*2*s:.1f}Z',c)+dot(x+k*11*s,y,1.7*s,PT) for k in(-1,1))
# ---- mata
W,H=1600,480;art.rnd.seed(4);sky='#1b1f28'
s=F(f'M0 0H{W}V{H}H0Z',sky)+hatch(f'M0 0H{W}V{H}H0Z',(0,0,W,H),3,15,1.5,'#2b313d',.6,5)
mx,my,mr=800,318,134
s+=dot(mx,my,mr+34,'#2c1a1f')+dot(mx,my,mr+16,'#451d20')+S(f'M{mx-mr} {my}a{mr} {mr} 0 1 0 {2*mr} 0a{mr} {mr} 0 1 0 {-2*mr} 0Z','#a8352a',3.4,((mx-mr,my-mr,mx+mr,my+mr),58,12,.6))
s+=''.join(S(f'M{x-r} {y}a{r} {r*.82:.0f} 0 1 0 {2*r} 0a{r} {r*.82:.0f} 0 1 0 {-2*r} 0Z','#8a2822',2.2,((x-r,y-r,x+r,y+r),58,8,.6)) for x,y,r in((716,258,20),(884,276,26),(858,216,13),(700,340,16),(906,356,17),(770,206,9)))
nv=lambda y,f,sd,c:(R.seed(sd),F(f'M0 {y}'+''.join(f'q{100} {R.uniform(-34,-10):.0f} 200 {R.uniform(-6,10):.0f}' for _ in range(9))+f'V{H}H0Z',f)+hatch(f'M0 {y-30}H{W}V{H}H0Z',(0,y,W,y+70),2,10,1.3,c,.45,4))[1]
s+=nv(392,'#232833',2,'#343b49')
R.seed(21);s+=''.join(arvore(x,420,h,'#262c37') for x,h in((60,330),(190,280),(330,350),(470,250),(1110,260),(1250,340),(1390,290),(1530,350)))
s+=nv(424,'#1a1e26',5,'#2a303b')
R.seed(8);s+=''.join(arvore(x,456,h,PT,'#2b303a') for x,h in((-10,520),(135,430),(275,500),(420,390),(1185,400),(1330,520),(1465,440),(1612,530)))
s+=olhos(205,330,1)+olhos(352,372,.8)+olhos(1262,352,.9)+olhos(1405,318,1.05)+olhos(78,392,.7)+olhos(1540,386,.75)
s+=F(f'M0 {H}V436'+''.join(f'q{a/2:.0f} {-b} {a} 0' for a,b in((90,16),(120,26),(80,12),(140,28),(110,18),(150,24),(120,20),(160,26),(100,14),(140,28),(110,16),(150,24),(130,20)))+f'V{H}Z',PT)
MATA=svg(W,H,s)
# ---- mesa queimada
W2,H2=1600,900;art.rnd.seed(9);R.seed(31);t=F(f'M0 0H{W2}V{H2}H0Z','#2a2629');x=0;k=0
while x<W2:
    w=R.choice([176,205,232,190]);f=['#2b272b','#252226','#302b2f','#28252a'][k%4];d=f'M{x} -10H{x+w}V910H{x}Z';t+=S(d,f,5,((x,0,x+w,900),90,13,.75))
    t+=''.join(L(f'M{x+R.uniform(.12,.88)*w:.0f} {y}q{R.uniform(-9,9):.0f} 60 0 {R.uniform(90,190):.0f}',1.5,'#3d373d') for y in range(-20,880,96))
    if R.random()<.75:
        y=R.uniform(120,760);c=x+w/2;t+=S(f'M{c-20:.0f} {y:.0f}q20 -34 40 0q-20 34 -40 0Z','#1a171a',2.4)+S(f'M{c-9:.0f} {y:.0f}q9 -15 18 0q-9 15 -18 0Z','#0f0d0f',1.8)
    for yy in(18,880):t+=dot(x+16,yy,4.5,'#0d0b0d')+dot(x+w-16,yy,4.5,'#0d0b0d')
    x+=w;k+=1
def garra(x,y,a,s):
    o=''
    for i,(dx,l) in enumerate(((-46,.86),(-15,1),(17,.96),(47,.78))):
        h=250*l;q=f'M{dx} {-h/2:.0f}Q{dx-15} 0 {dx+4} {h/2:.0f}Q{dx+15} 0 {dx} {-h/2:.0f}Z';o+=S(q,'#0c0a0b',2.6)+L(f'M{dx+9} {-h*.32:.0f}Q{dx+14} 0 {dx+8} {h*.34:.0f}',2.2,'#6b5a55')+F(f'M{dx} {-h*.3:.0f}Q{dx-5} 0 {dx+4} {h*.32:.0f}Q{dx+5} 0 {dx} {-h*.3:.0f}Z','#5a1b17')
    return G(f'translate({x} {y}) rotate({a}) scale({s})',o)
def osso(x,y,a,s):return G(f'translate({x} {y}) rotate({a}) scale({s})',S('M-52 -7H52Q58 -22 70 -16Q80 -8 70 0Q80 8 70 16Q58 22 52 7H-52Q-58 22 -70 16Q-80 8 -70 0Q-80 -8 -70 -16Q-58 -22 -52 -7Z','#8d8474',2.6,((-60,2,60,16),10,6)))
t+=garra(330,560,24,1.05)+garra(1290,420,-28,.95)+garra(890,790,82,.8)
t+=osso(150,300,-24,.62)+osso(1480,690,38,.66)+osso(1452,740,-12,.5)
MESA=svg(W2,H2,t)
import numpy as np,cv2,io
rng=np.random.default_rng(3)
def grao(png,out,k): # papel, com pouca falha de tinta para não chiar no escuro
    a=np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).astype(np.float32);h,w=a.shape[:2];n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),1.0);n/=n.std()
    m=(np.clip((95-a.mean(2))/60,0,1)*np.clip((n-1.25)*1.4,0,k))[...,None];a=a*(1-m)+np.array([120,112,104],np.float32)*m;a*=render.tex(h,w)[...,None];Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out)
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,v,w,h,q in(('ui_mata',MATA,W,H,82),('ui_mesa2',MESA,W2,H2,78)):
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(CSS+v);g.wait_for_timeout(300);grao(g.screenshot(),f'/tmp/{n}.png',.2 if n=='ui_mata' else .16);Image.open(f'/tmp/{n}.png').convert('RGB').save(f'/home/claude/web/img/{n}.jpg',quality=q)
a=Image.open('/tmp/ui_mata.png').convert('RGB');m=Image.open('/tmp/ui_mesa2.png').convert('RGB');D_=Image.new('RGB',(1600,1390));D_.paste(a,(0,0));D_.paste(m,(0,485));D_.save('/tmp/A.png')
