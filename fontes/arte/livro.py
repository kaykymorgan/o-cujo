import art,io
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('ui.py').read();exec(src[src.index("D='<defs>"):src.index("E={}")])
def livro(W,H,k,grande):
    m=W/2;t=H*.13;b=H*.84;x0=W*.045;x1=W-x0;w=3.2*k
    # capa, miolo de folhas e as duas páginas
    s=S(f'M{x0-9*k} {t+6*k}Q{m*.55} {t-8*k} {m} {t+22*k}Q{W-m*.55} {t-8*k} {x1+9*k} {t+6*k}V{b+22*k}Q{W-m*.55} {b+4*k} {m+12*k} {b+30*k}H{m-12*k}Q{m*.55} {b+4*k} {x0-9*k} {b+22*k}Z',WINE,w,((x0-9*k,b,x1+9*k,b+30*k),4,7*k))
    for i in(2,1,0):
        o=i*4.5*k
        s+=S(f'M{x0-o*.5} {t+o}Q{m*.5} {t-30*k+o} {m} {t+14*k+o}V{b+14*k+o}Q{m*.5} {b-30*k+o} {x0-o*.5} {b+o}Z',BONE,w*.8)
        s+=S(f'M{x1+o*.5} {t+o}Q{W-m*.5} {t-30*k+o} {m} {t+14*k+o}V{b+14*k+o}Q{W-m*.5} {b-30*k+o} {x1+o*.5} {b+o}Z',BONE,w*.8)
    s+=''.join(L(f'M{m+d*q*k} {t+(16-q*.3)*k}Q{m+d*(q+3)*k} {(t+b)/2} {m+d*q*k} {b+(10-q*.5)*k}',1.3*k,'#8a7a62') for d in(-1,1) for q in(6,12,19))
    s+=S(f'M{m-5*k} {t+4*k}L{m+6*k} {t+6*k}V{H-4*k}L{m+k} {H-14*k} {m-6*k} {H-3*k}Z',WINE,w*.75)
    # cantoneiras da capa
    for x,d in((x0-11*k,1),(x1+11*k,-1)):
        s+=S(f'M{x} {b+24*k}V{b-4*k}L{x+d*26*k} {b+18*k}Z',OCHRE,w*.7)
    if grande:
        pl=(t+14*k)
        for i in range(3):# três velas = três selos
            x=W*.27+(i-1)*44*k;y=t+92*k+(abs(i-1)*5*k)
            s+=S(f'M{x-8*k} {y}V{y-34*k}Q{x} {y-40*k} {x+8*k} {y-34*k}V{y}Z',BONE,w*.7,((x-8*k,y-34*k,x+8*k,y),80,6*k))+flame(x,y-37*k,.27*k)
        s+=G(f'translate({W*.735} {t+70*k}) scale({.57*k}) translate(-238 -236)',goat(238,236,1))
        for x in(W*.27,W*.735):s+=L(f'M{x-86*k} {b-34*k}H{x-12*k}M{x+12*k} {b-34*k}H{x+86*k}',1.8*k)+S(f'M{x} {b-42*k}l{8*k} {8*k}-{8*k} {8*k}-{8*k}-{8*k}Z',WINE,1.8*k)
    else:
        for x in(W*.27,W*.735):s+=L(f'M{x-50*k} {b-24*k}H{x-9*k}M{x+9*k} {b-24*k}H{x+50*k}',1.6*k)+S(f'M{x} {b-30*k}l{6*k} {6*k}-{6*k} {6*k}-{6*k}-{6*k}Z',WINE,1.5*k)
    return svg(f'0 0 {W} {H}',W,H,s)
if __name__=='__main__':
    Z=Image.new('RGB',(1150,1010),'#4a1512')
    with sync_playwright() as p:
        b=p.chromium.launch();y=5
        for k,W,H,q,g in(('ui_livro1',480,290,1.15,0),('ui_livro2',1100,680,1.75,1)):
            n=b.new_page(viewport={'width':W,'height':H});n.set_content(CSS+livro(W,H,q,g));im=Image.open(io.BytesIO(n.screenshot(omit_background=True)));im.save(f'../web/img/{k}.webp',quality=86);Z.paste(im,(20,y),im);y+=H+20
    Z.save('/tmp/A.png')
