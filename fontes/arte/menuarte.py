import re,io,sys,random,math,numpy as np,cv2
from PIL import Image
from playwright.sync_api import sync_playwright
import art
from art import *
import exp1,exp3,render
CSS='<style>body{margin:0;background:transparent}svg{display:block}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}.wrap{filter:url(#col)}</style>'
DEF='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter></defs>'
pw=sync_playwright().start();br=pw.chromium.launch();pg=br.new_page()
def R(s,W,H,vb=None,wrap=1):
    pg.set_viewport_size({'width':W,'height':H});pg.set_content(CSS+f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {W} {H}"}" width="{W}" height="{H}">{DEF}<g {"class=wrap" if wrap else ""}>{s}</g></svg>')
    return np.asarray(Image.open(io.BytesIO(pg.screenshot(omit_background=True))).convert('RGBA')).astype(np.float32)/255
def over(b,l,x=0,y=0):
    h,w=l.shape[:2];H,W=b.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0:return
    s=l[y0-y:y1-y,x0-x:x1-x];a=s[...,3:];b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-a)+s[...,:3]*a
hexa=lambda c:np.array([int(c[i:i+2],16) for i in(1,3,5)],np.float32)/255
def grade(l,tint='#8fa3c8',k=.62,rim='#d9432f',dx=-7,dy=6,rs=1.,mist=0):
    a=l[...,3];c=l[...,:3];g=c.mean(2,keepdims=True)
    r=np.clip((c[...,:1]-c[...,1:].max(2,keepdims=True))*2.6,0,1) # guarda o vermelho
    o=(c*.45+g*.55)*hexa(tint)*k;o=o*(1-r*.75)+c*np.array([1.05,.62,.6],np.float32)*.78*r*.75
    H=l.shape[0];y=np.linspace(0,1,H)[:,None,None];o*=1.12-.62*y**2
    M=np.float32([[1,0,dx],[0,1,dy]]);sh=cv2.warpAffine(a,M,(a.shape[1],a.shape[0]));e=np.clip(a-cv2.GaussianBlur(sh,(0,0),1.6),0,1)*a
    e=(e*np.clip(1.25-y[...,0]*1.1,0,1)*rs)[...,None];o=o*(1-e)+hexa(rim)*e
    return np.dstack([np.clip(o,0,1),a])
def char(f,s,**k):
    art.rnd.seed(7);b,fg=f();fg=re.sub(r'<g transform="translate\((?:122 58|348 128|104 176)\).*?</g>','',fg);p=40;return grade(R(fg,int((476+2*p)*s),int((392+p)*s),f'{-p} {-p} {476+2*p} {392+p}'),**k)
def sky(W,H,cx,cy,r):
    art.rnd.seed(3);rn=random.Random(5)
    s=F(f'M-60 -60H{W+60}V{H+60}H-60Z','#6d1a1b')
    # faixas de céu rasgadas
    for i,(c,y) in enumerate((('#8c211f',.05),('#a82a24',.2),('#7d1c1d',.42),('#4a1217',.62))):
        d=f'M-20 {H}V{H*y+rn.uniform(0,60)}';x=-20
        while x<W+80:w=rn.uniform(120,330);d+=f'q{w*.4:.0f} {rn.uniform(-70,40):.0f} {w:.0f} {rn.uniform(-34,34):.0f}';x+=w
        s+=F(d+f'V{H}Z',c)
    s+=G('scale(2.2)',swirls(int(W/50),10,H*.3,'#3a0d12'))
    return s
def moonp(cx,cy,r):
    d=f'M{cx-r} {cy}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
    return F(d,'#d9cba9')+hatch(d,(cx+r*.1,cy-r,cx+r,cy+r),64,13,2.4,'#8d7a63',.55)+''.join(C(cx+a*r,cy+b*r,q*r,'#c3b08b',2.2,ry=q*r*.8) for a,b,q in((-.62,-.35,.1),(-.7,.1,.06),(.6,-.5,.12),(.72,-.05,.07),(-.35,-.72,.07)))+L(d,5)
def ridge(W,y,amp,f,seed,step=(60,150)):
    r=random.Random(seed);x=-20;d=f'M-20 {y+900}V{y}'
    while x<W+40:w=r.uniform(*step);h=r.uniform(.4,1)*amp;d+=f'L{x+w*.5:.0f} {y-h:.0f}L{x+w:.0f} {y+r.uniform(-12,12):.0f}';x+=w
    return S(d+f'V{y+900}Z',f,3)
def wood(W,y,seed,f='#141722',n=16,h=(150,330)):
    r=random.Random(seed);s=''
    for i in range(n):
        x=W*(i+.5)/n+r.uniform(-40,40);q=r.uniform(*h);s+=S(f'M{x-9:.0f} {y+80}L{x-4:.0f} {y-q:.0f}L{x+5:.0f} {y-q*.98:.0f}L{x+11:.0f} {y+80}Z',f,2.4)+L(''.join(f'M{x} {y-q*t:.0f}q{k*20} {-8} {k*r.uniform(34,74):.0f} {-r.uniform(26,60):.0f}' for t,k in((.35,-1),(.5,1),(.62,-1),(.76,1),(.88,-1))),5,f)
    return s
def cujo(s):
    body='M-330 420Q-300 150-150 60Q-70 30 0 40Q70 30 150 60Q300 150 330 420Z'
    fur=''.join(f'M{art.rnd.uniform(-280,280):.0f} {art.rnd.uniform(110,400):.0f}l{art.rnd.uniform(-10,10):.0f} {art.rnd.uniform(26,54):.0f}' for _ in range(170))
    t=S(body,'#17171f',4)+clip(L(fur,2.2,'#3c4152'),body)+goat(0,0,1.0,f='#1c1b24',horn='#8b7a60')
    W,H=int(700*s),int(640*s);return R(t,W,H,'-350 -215 700 640')
def altar(W,H,y,x0,x1,cx):
    # mesa de pedra, toalha manchada, velas, cartas, caveira
    s=S(f'M{x0} {y}L{x0+70} {y-54}H{x1-70}L{x1} {y}Z','#3b4152',4,((x0,y-54,x1,y),2,11,.6))+S(f'M{x0} {y}H{x1}V{H+60}H{x0}Z','#262a38',4,((x0,y,x1,H),88,14,.6))
    s+=S(f'M{cx-330} {y-54}H{cx+330}L{cx+350} {y+4}Q{cx+300} {y+60} {cx+262} {y+20}Q{cx+230} {y+96} {cx+180} {y+34}Q{cx+140} {y+70} {cx+104} {y+30}Q{cx+60} {y+120} {cx+14} {y+36}Q{cx-40} {y+84} {cx-84} {y+28}Q{cx-130} {y+100} {cx-180} {y+34}Q{cx-230} {y+70} {cx-268} {y+22}Q{cx-310} {y+60} {cx-350} {y+4}Z','#9e2a26',4,((cx-340,y-54,cx+340,y+110),86,12,.7))
    for x,h in((cx-150,120),(cx,176),(cx+150,120)):
        s+=S(f'M{x-44} {y-14}Q{x} {y+8} {x+44} {y-14}L{x+34} {y-30}H{x-34}Z','#b58b3f',3.4)+S(f'M{x-20} {y-26}V{y-h}Q{x} {y-h-14} {x+20} {y-h}V{y-26}Q{x} {y-16} {x-20} {y-26}Z','#e6d9bb',3.6,((x+2,y-h,x+20,y-26),86,6))+S(f'M{x-20} {y-h+4}q6 40 13 8q6 60 14 6q6 30 13-12Q{x} {y-h-12} {x-20} {y-h+4}Z','#f1e6cb',2.6)+L(f'M{x} {y-h-4}v-12',4)
    s+=G(f'translate({cx-262} {y-34}) rotate(-12) scale(1.05 .62)',pcard(0,0,0,1))+G(f'translate({cx-226} {y-26}) rotate(16) scale(1.05 .62)',pcard(0,0,0,1,f=ROSE))+G(f'translate({cx+250} {y-34})',skull(0,0,.62))
    return s
def glow(b,x,y,r,c,k):
    H,W=b.shape[:2];yy,xx=np.mgrid[0:H,0:W];d=np.sqrt((xx-x)**2+(yy-y)**2)/r;g=np.clip(1-d,0,1)[...,None]**2*k;b[:]=1-(1-b)*(1-hexa(c)*g)
def fire(b,x,y,s):over(b,R(flame(100,190,2.1*s),200,220,wrap=0),int(x-100),int(y-190))
def cena(W,H,cx,cy,r,gs,gy,ay,x0,x1,chars,lado,dyc=-26):
    b=np.zeros((H,W,3),np.float32);over(b,R(sky(W,H,cx,cy,r),W,H));glow(b,cx,cy,r*1.9,'#e0603f',.5);over(b,R(moonp(cx,cy,r),W,H))
    art.rnd.seed(9);over(b,R(ridge(W,ay-250,120,'#3b1119',4)+ridge(W,ay-170,90,'#23121c',8,(40,110)),W,H));over(b,R(wood(W,ay-60,6),W,H))
    m=np.linspace(0,1,H)[:,None,None];b*=1-.35*np.clip((m-.55)/.4,0,1)
    over(b,grade(cujo(gs),'#7c86a8',.6,dx=-10,dy=9,rs=.9),int(cx-350*gs),int(gy-215*gs))
    for e in(-1,1):glow(b,cx+e*29*gs,gy-3*gs,34*gs,'#ff2a12',.8)
    for f,x,s,k in chars:
        l=char(f,s,**k);over(b,l,int(x-(476+80)*s/2),int(ay+dyc-(432)*s))
    art.rnd.seed(2);a=R(altar(W,H,ay,x0,x1,cx),W,H);a[...,:3]*=np.array([.8,.72,.78],np.float32);over(b,a)
    for x,h in((cx-150,120),(cx,176),(cx+150,120)):glow(b,x,ay-h-30,250,'#ff9a3c',.42);fire(b,x,ay-h-8,.5);glow(b,x,ay-h-30,90,'#ffd27a',.35)
    # sombra para o texto
    y,x=np.mgrid[0:H,0:W].astype(np.float32);D=hexa('#0c0709')
    rg=np.random.default_rng(4);rag=cv2.GaussianBlur(rg.normal(0,1,(H,1)).astype(np.float32),(0,0),5)[:,0];rag/=rag.std();hz=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=60,sigmaY=3);hz/=hz.std()
    if lado=='e':k=np.clip((W*.52-x+90*np.sin(y/90)+60*np.sin(y/37+1)+rag[:,None]*W*.014+hz*W*.007)/(W*.17),0,1);k=k*k*(3-2*k)
    else:k=np.clip((H*.455-y+36*np.sin(x/70)+20*np.sin(x/31+1))/(H*.13),0,1);k=k*k*(3-2*k)
    k=np.maximum(k,.75*np.clip((y/H-.9)/.1,0,1))[...,None];b=b*(1-k)+D*k
    n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),.9);b*=(1+.022*n/n.std())[...,None]
    return Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8))
A_=art
def ch():return dict(v=art.vam,m=art.mag,b=art.bru,h=art.hum,s=art.sace,n=art.nec,z=exp1.zum,c=exp3.crn)
q=ch();back=dict(k=.5,rs=.8);fr=dict(k=.72)
if __name__=='__main__':
    cena(1920,1080,1400,390,345,2.25,490,1010,800,2010,[(q['b'],985,.88,back),(q['m'],1822,.9,back),(q['v'],1168,.94,fr),(q['c'],1624,.94,fr)],'e').save('/tmp/menu_pc.png')
    cena(1080,1920,540,1130,300,1.9,1210,1765,-60,1140,[(q['b'],130,.82,back),(q['m'],955,.84,back),(q['v'],300,.9,fr),(q['c'],775,.9,fr)],'c').save('/tmp/menu_cel.png')
