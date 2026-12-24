import art,io
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('ui.py').read();exec(src[src.index("D='<defs>"):src.index("E={}")])
def moldura(x0,y0,x1,y1,k):
    s=L(f'M{x0} {y0}H{x1}V{y1}H{x0}Z',2.4*k)+L(f'M{x0+8*k} {y0+8*k}H{x1-8*k}V{y1-8*k}H{x0+8*k}Z',1.4*k)
    for x,y in((x0,y0),(x1,y0),(x0,y1),(x1,y1)):s+=S(f'M{x} {y-13*k}L{x+13*k} {y} {x} {y+13*k} {x-13*k} {y}Z',WINE,2*k)+dot(x,y,2.6*k,BONE)
    return s
def aberto(W,H,k):
    m=W/2;t=H*.05;b=H*.92;x0=W*.018;x1=W-x0;w=3*k
    s=S(f'M{x0-11*k} {t+4*k}Q{m*.55} {t-14*k} {m} {t+20*k}Q{W-m*.55} {t-14*k} {x1+11*k} {t+4*k}V{b+26*k}Q{W-m*.55} {b+8*k} {m+14*k} {b+36*k}H{m-14*k}Q{m*.55} {b+8*k} {x0-11*k} {b+26*k}Z',WINE,w,((x0-9*k,b,x1+9*k,b+34*k),4,7*k))
    for i in(4,3,2,1,0):
        o=i*4.4*k
        for d in(0,1):
            X=lambda x:W-x if d else x
            s+=S(f'M{X(x0-o*.35)} {t+o}Q{X(m*.5)} {t-30*k+o} {m} {t+14*k+o}V{b+14*k+o}Q{X(m*.5)} {b-30*k+o} {X(x0-o*.35)} {b+o}Z',BONE,w*.75)
    s+=''.join(L(f'M{m+d*q*k} {t+(17-q*.3)*k}V{b+(11-q*.4)*k}',1.2*k,'#8a7a62') for d in(-1,1) for q in(7,13,21,31))
    for x,d in((x0-13*k,1),(x1+13*k,-1)):s+=S(f'M{x} {b+28*k}V{b-8*k}L{x+d*34*k} {b+21*k}Z',OCHRE,w*.75)+dot(x+d*9*k,b+17*k,2.6*k)
    s+=moldura(x0+26*k,t+20*k,m-52*k,b-26*k,k)+moldura(m+52*k,t+20*k,x1-26*k,b-26*k,k)
    s+=S(f'M{m-6*k} {t+5*k}L{m+7*k} {t+6*k}V{H-5*k}L{m+k} {H-16*k} {m-7*k} {H-3*k}Z',WINE,w*.75)
    return svg(f'0 0 {W} {H}',W,H,s)
def pagina(W,H,k):# celular: uma página só, com a lombada à esquerda
    t=H*.012;b=H*.965;x0=W*.045;x1=W*.965;w=3*k
    s=S(f'M{x0-14*k} {t}H{x1+10*k}V{b+24*k}H{x0-14*k}Z',WINE,w,((x0,b,x1+9*k,b+24*k),4,7*k))
    for i in(4,3,2,1,0):o=i*3.6*k;s+=S(f'M{x0} {t+6*k+o}Q{W*.4} {t+1*k+o} {x1-8*k+o*.6} {t+8*k+o}V{b-6*k+o}Q{W*.4} {b-14*k+o} {x0} {b-2*k+o}Z',BONE,w*.75)
    s+=''.join(L(f'M{x0+q*k} {t+9*k}V{b-6*k}',1.2*k,'#8a7a62') for q in(6,12,20))
    s+=S(f'M{x0-16*k} {t-2*k}H{x0+2*k}V{b+25*k}H{x0-16*k}Z',BROWN,w*.8,((x0-16*k,t,x0+2*k,b+25*k),88,5*k))+''.join(S(f'M{x0-18*k} {H*q}H{x0+4*k}V{H*q+12*k}H{x0-18*k}Z',OCHRE,w*.6) for q in(.12,.48,.82))
    x=x1+12*k;s+=S(f'M{x} {b+26*k}V{b-8*k}L{x-34*k} {b+26*k}Z',OCHRE,w*.75)
    s+=moldura(x0+32*k,t+24*k,x1-24*k,b-28*k,k)
    return svg(f'0 0 {W} {H}',W,H,s)
Z=Image.new('RGB',(1500,900),'#2a1c17')
with sync_playwright() as p:
    br=p.chromium.launch()
    for nome,h,W,H,pos in(('ui_grimorio',aberto(1800,1012,1.9),1800,1012,(0,0,900,506)),('ui_grimorio2',pagina(800,1600,1.8),800,1600,(910,0,280,560)),('ui_grimorio3',pagina(1000,1400,1.6),1000,1400,(1200,0,300,420))):
        n=br.new_page(viewport={'width':W,'height':H});n.set_content(CSS+h);im=Image.open(io.BytesIO(n.screenshot(omit_background=True)));im.save(f'../web/img/{nome}.webp',quality=84);q=im.resize(pos[2:]);Z.paste(q,pos[:2],q)
Z.save('/tmp/A.png')
