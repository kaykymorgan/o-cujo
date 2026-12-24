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
import numpy as np,cv2,io
rng=np.random.default_rng(3)
def grao(png,out,k): # papel, com pouca falha de tinta para não chiar no escuro
    a=np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).astype(np.float32);h,w=a.shape[:2];n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),1.0);n/=n.std()
    m=(np.clip((95-a.mean(2))/60,0,1)*np.clip((n-1.25)*1.4,0,k))[...,None];a=a*(1-m)+np.array([120,112,104],np.float32)*m;a*=render.tex(h,w)[...,None];Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out)

def garra(*a):pass
def salva(L):
    with sync_playwright() as p:
        b=p.chromium.launch()
        for n,v,w,h,q,k in L:
            g=b.new_page(viewport={'width':w,'height':h});g.set_content(CSS+v);g.wait_for_timeout(300);grao(g.screenshot(),f'/tmp/{n}.png',k);Image.open(f'/tmp/{n}.png').convert('RGB').save(f'/home/claude/web/img/{n}.jpg',quality=q)
