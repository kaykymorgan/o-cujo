import io,sys,base64,numpy as np,cv2,random
import turma as T,art
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
OUT='/home/claude/out/'
DF='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{}"/></filter></defs>'
sv=lambda s,vb,w,h,d=4:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}" style="display:block">{DF.format(d)}<g filter="url(#col)">{s}</g></svg>'
I='<style>body{margin:0;background:transparent}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}</style>'
PW=sync_playwright().start();g=PW.chromium.launch().new_page()
def ras(s,vb,w,h):
    g.set_viewport_size({'width':w,'height':h});g.set_content(I+sv(s,vb,w,h));return np.asarray(Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')).astype(np.float32)/255
VB=(-60,10,596,700) # caixa do boneco; pés em y=692
def rim(a,dx,dy):return np.clip(a-cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),a.shape[::-1]),(0,0),1),0,1)*a
def fig(n,s,lado,vazio=0,amb=.74,q=.55):
    w,h=int(596*s),int(700*s);l=ras(T.boneco(n),'%d %d %d %d'%VB,w,h);a=l[...,3];c=l[...,:3]
    if vazio:
        e=rim(a,0,3)+rim(a,3,0)+rim(a,-3,0);e=np.clip(e,0,1)[...,None]*.5;return np.dstack([np.array([.035,.03,.05])*(1-e)+np.array([.75,.45,.4])*e,a*.72]).astype(np.float32)
    x=np.linspace(0,1,w)[None,:,None];y=np.linspace(0,1,h)[:,None,None];f=(x if lado<0 else 1-x) if lado else .5+0*x
    v=cv2.GaussianBlur(a,(0,0),max(3,h*.03));vol=np.clip(1.45-.6*v,.75,1.4)[...,None]
    o=c*np.array([.9,.84,1.02])*amb*vol*(1.08-.28*y)+c*np.array([1.25,.74,.38])*(q*np.clip(f*1.3-.2,0,1)*np.clip(.3+y,0,1))
    e=(rim(a,0,3+2*s)*.75)[...,None];o=o*(1-e)+np.array([1,.55,.46])*e
    if lado:
        e=(rim(a,(-1 if lado<0 else 1)*(2+3*s),0)*.6)[...,None];o=o*(1-e)+np.array([1,.72,.4])*e
    return np.dstack([np.clip(o,0,1),a]).astype(np.float32)
def over(b,l,x,y,k=1):
    x,y=int(x),int(y);h,w=l.shape[:2];x0,y0=max(0,x),max(0,y);x1,y1=min(b.shape[1],x+w),min(b.shape[0],y+h)
    if x1<=x0 or y1<=y0:return
    m=l[y0-y:y1-y,x0-x:x1-x];a=m[...,3:]*k;b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-a)+m[...,:3]*a
def glow(b,x,y,r,c,k,ry=None):
    H,W=b.shape[:2];Y,X=np.mgrid[0:H,0:W].astype(np.float32);d=np.sqrt(((X-x)/r)**2+((Y-y)/(ry or r))**2);q=np.clip(1-d,0,1)[...,None]**2*k;b[:]=1-(1-b)*(1-np.array(c,np.float32)*q)
def poe(b,n,x,y,s,fx=None,fy=0,vazio=0,**k):
    l=fig(n,s,0 if fx is None else (1 if x>fx else -1),vazio,**k);w,h=l.shape[1],l.shape[0];X0,Y0=x-(238+60)*s,y-682*s
    # sombra deitada, fugindo da fogueira
    H,W=b.shape[:2];m=np.zeros((H,W),np.float32);a=l[...,3];sk=0 if fx is None else (x-fx)/260;ln=.30 if fx is None else .24
    M=np.float32([[1,-sk*.5,X0+sk*.5*682*s],[0,-ln,y+ln*682*s]]);m=cv2.warpAffine(a,M,(W,H));m=cv2.GaussianBlur(m,(0,0),4)*(.35 if vazio else .6)
    cv2.ellipse(e:=np.zeros((H,W),np.float32),(int(x),int(y)),(int(110*s),int(18*s)),0,0,360,.6,-1);m=np.clip(m+cv2.GaussianBlur(e,(0,0),5),0,.8)[...,None]
    b[:]=b*(1-m)+np.array([.02,.02,.04],np.float32)*m;over(b,l,X0,Y0)
    if not vazio and n in('voce','zefa'):
        k_,hx,hy,_=T.IT[n];dy=165 if n=='voce' else 92;gx,gy=x+(hx-238)*s,y+(hy-dy-692)*s;glow(b,gx,gy,(150 if n=='voce' else 90)*s,(1,.62,.25),.75);glow(b,gx,gy,(46 if n=='voce' else 26)*s,(1,.9,.6),.7)
    return X0,Y0
def fogueira():
    art.rnd.seed(5);s=''
    for x,r in((-92,20),(-60,24),(-20,26),(24,26),(64,23),(94,19)):s+=C(x,26+(6 if abs(x)<50 else 0),r,'#5b5560',3,r*.72,((x,10,x+r,46),70,6))
    for a in(-24,24,-8,10):s+=G(f'translate(0 6) rotate({a})',S('M-88-11H86Q96 0 86 11H-88Q-98 0-88-11Z','#5a3b2a',3,((-88,0,88,11),2,6))+C(-88,0,9,'#a5764f',2.4,11))
    def f(x,k,h,c):return S(f'M{x} 6C{x-58*k} 2 {x-62*k} {-50*h} {x-26*k} {-92*h}C{x-26*k} {-66*h} {x-12*k} {-70*h} {x-14*k} {-94*h}C{x-10*k} {-132*h} {x+10*k} {-140*h} {x+8*k} {-176*h}C{x+44*k} {-132*h} {x+36*k} {-104*h} {x+36*k} {-84*h}C{x+48*k} {-90*h} {x+44*k} {-104*h} {x+46*k} {-112*h}C{x+72*k} {-60*h} {x+56*k} 0 {x} 6Z',c,0 or 2.6)
    return s+f(0,1.15,1,'#c9412c')+f(2,.82,.74,'#e88a38')+f(0,.46,.44,'#f8dc8c')
def cena(arq,fogo,pos,fs=1.1,amb=.74):
    b=np.asarray(Image.open(arq).convert('RGB')).astype(np.float32)/255;b=b.copy();tag=[]
    if fogo:
        fx,fy=fogo;glow(b,fx,fy+40,620,(1,.52,.2),.62,300)
    ord_=sorted(pos,key=lambda p:p[2]);fe=0
    for n,x,y,s,vz in ord_:
        if fogo and not fe and y>fy:fogo_(b,fx,fy,fs);fe=1
        poe(b,n,x,y,s,fogo and fx,vazio=vz,amb=amb)
    if fogo and not fe:fogo_(b,fx,fy,fs)
    if fogo:glow(b,fx,fy-60*fs,330*fs,(1,.55,.2),.42)
    return b
def fogo_(b,fx,fy,fs):
    l=ras(fogueira(),'-130 -200 260 260',int(260*fs),int(260*fs));over(b,l,fx-130*fs,fy-225*fs+20);glow(b,fx,fy-55*fs,120*fs,(1,.8,.45),.6)
def uri(b):
    o=io.BytesIO();Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8)).save(o,'JPEG',quality=94);return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
am=open('/home/claude/fontes/node_modules/@fontsource/amarante/files/amarante-latin-400-normal.woff2','rb').read()
al=lambda w:open(f'/home/claude/cujo/node_modules/@fontsource/alegreya/files/alegreya-latin-{w}-normal.woff2','rb').read()
FF=''.join(f"@font-face{{font-family:{n};font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(d).decode()})}}" for n,w,d in(('AM',400,am),('AL',700,al(700)),('AL',800,al(800))))
CSS=FF+'''*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden;font:700 28px/1.2 AL;color:#fff3d6}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}
.w{position:absolute}.a{font-family:AM;font-weight:400;-webkit-text-stroke:.014em currentColor;line-height:1}
.pp{position:relative;display:grid;place-items:center;color:#1d1916;text-align:center}.pp>svg{position:absolute;inset:0;overflow:visible}.pp>*:not(svg){position:relative}
.bt{color:#fff3d6;filter:drop-shadow(0 9px 0 #4a1512) drop-shadow(0 14px 14px #000a)}.pl{filter:drop-shadow(0 6px 0 #0009)}
.t{position:absolute;transform:translate(-50%,-100%)}'''
def pap(w,h,html,c=BONE,cls='',st='',rot=0,seed=1,fs=40,ht=.35):
    r=random.Random(seed*31+w);j=lambda:r.uniform(-4,4);art.rnd.seed(seed)
    d=f'M{5+j():.0f} {6+j():.0f}L{w*.3:.0f} {4+j():.0f} {w*.7:.0f} {6+j():.0f} {w-5+j():.0f} {5+j():.0f}L{w-4+j():.0f} {h*.5:.0f} {w-6+j():.0f} {h-6+j():.0f}L{w*.6:.0f} {h-4+j():.0f} {w*.25:.0f} {h-6+j():.0f} {6+j():.0f} {h-5+j():.0f}L{4+j():.0f} {h*.45:.0f}Z'
    s=S(d,c,3.4)+L(f'M13 13H{w-13}V{h-13}H13Z',1.6)
    return f'<div class="pp {cls}" style="width:{w}px;height:{h}px;font-size:{fs}px;transform:rotate({rot}deg);{st}">{sv(s,f"0 0 {w} {h}",w,h,3)}<div>{html}</div></div>'
def bot(w,h,t,fs=60,sub='',c='#b8392c',seed=2,**k):return pap(w,h,f'<div class=a style="font-size:{fs}px">{t}</div>'+(f'<div style="font-size:{int(fs*.42)}px;margin-top:6px">{sub}</div>' if sub else ''),c,'bt',seed=seed,**k)
def pag(nome,W,H,bg,html,ve='none'):
    g.set_viewport_size({'width':W,'height':H});g.set_content(f'<style>{CSS}</style><img class=w style="inset:0;width:{W}px;height:{H}px" src="{uri(bg)}"><div class=w style="inset:0;background:{ve}"></div>{html}');g.wait_for_timeout(400)
    m=Image.open(io.BytesIO(g.screenshot())).convert('RGB');m.save(OUT+nome+'.jpg',quality=93);return m
CK=lambda z=34:sv(C(20,20,17,'#7f9d5a',2.6)+L('M11 21L18 28 30 13',4.6,'#fff3d6'),'0 0 40 40',z,z,1)
CO=lambda z=44:sv(crown(60,64,1),'0 0 120 72',z,int(z*.6),1)
def tag(x,y,n,pronto,host=0,fs=32,eu=0):
    w=int(len(n)*fs*.56+(fs*1.35 if pronto else 0)+52);h=int(fs*1.75)
    s=f'<div style="display:flex;align-items:center;gap:10px"><span class=a>{n}</span>{CK(int(fs*1.02)) if pronto else ""}</div>'
    return f'<div class=t style="left:{x}px;top:{y}px;display:grid;justify-items:center">{CO(int(fs*1.6)) if host else ""}{pap(w,h,s,"#f0dfae" if eu else BONE,"pl",fs=fs,seed=len(n)+3,rot=-1.5+len(n)%4)}</div>'
def vaga(x,y,fs=30):return f'<div class="t a" style="left:{x}px;top:{y}px;text-align:center;font-size:{fs}px;color:#f4c9b4;text-shadow:0 2px 8px #000,0 0 3px #000"><div style="font-size:{int(fs*2)}px;line-height:.9">+</div>Convidar</div>'
def cod(cs,w,h,fs,gap=10):return f'<div style="display:flex;gap:{gap}px">'+''.join(pap(w,h,f'<b style="font:800 {int(fs*(.8 if c==chr(87) else 1))}px/1 AL">{c}</b>' if c else '',BONE if c else '#4a3a3d',"pl",seed=k+4,rot=(-4,2,-2,4)[k],st=f'margin-top:{(6,0,4,8)[k]}px') for k,c in enumerate(cs))+'</div>'
def passo(rot,v,w=390,fs=34):
    z=int(fs*1.7);b=lambda t,k:pap(z,z,f'<span class=a style="font-size:{int(fs*1.35)}px">{t}</span>',seed=k,cls='pl',ht=0)
    return f'<div style="display:flex;align-items:center;justify-content:space-between;width:{w}px"><span class=a style="font-size:{fs}px;text-shadow:0 2px 8px #000">{rot}</span><div style="display:flex;align-items:center;gap:16px">{b("−",3)}<span class=a style="font-size:{int(fs*1.6)}px;width:{fs}px;text-align:center">{v}</span>{b("+",5)}</div></div>'
