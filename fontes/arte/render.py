import sys,io,os,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
import art
R={**dict.fromkeys('humano vampiro metamorfo papao bruxa mago necromante sacerdote duende'.split(),art.ROSE),**dict.fromkeys('mordida dilacerar fome arrastado escolha misericordia sussurro'.split(),'#b9655a'),**dict.fromkeys('oferenda sacrificio cacada vontade jejum tregua dizimo confissao banquete discordia'.split(),'#9fadb8')}
R['dragao']=art.OCHRE
for _k in 'vinganca juramento sede cobica vaidade segredos massacre heresia ruina martirio obsessao piedade oblacao laco inveja'.split():R[_k]='#a9a57c'
for _k in 'anjo mumia ceifador'.split():R[_k]=art.ROSE
R['fantasma']='#9fadb8'
import cv2
rng=np.random.default_rng(3);H,W_=999,714
def tex(h,w):
    y,x=np.mgrid[0:h,0:w]
    n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),1.1);n/=n.std()
    b=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),60);b/=b.std()
    weave=np.sin(x*.55+np.sin(y*.05))*np.sin(y*.55)
    return 1+.022*n+.018*b+.018*weave
def finish(png,out):
    a=np.asarray(Image.open(io.BytesIO(png)).convert('RGB')).astype(np.float32);h,w=a.shape[:2]
    n=cv2.GaussianBlur(rng.normal(0,1,(h,w)).astype(np.float32),(0,0),.9);n/=n.std()
    a=a*.74+a.mean(2,keepdims=True)*.26;a=a*np.array([1.0,.985,.945],np.float32)
    dark=np.clip((95-a.mean(2))/60,0,1);m=(dark*np.clip((n-1.05)*1.6,0,.62))[...,None]
    a=a*(1-m)+np.array([196,184,160],np.float32)*m
    a*=tex(h,w)[...,None]
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(out,quality=86)
def extra():
    from art import S,L,C,F,G,goat,swirls,hatch,rays,cloud,pine,ground,pcard,clip,PLUM,SLATE,OCHRE,WINE,BONE,TEAL,OLIVE,INK,moon
    D='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs>'
    E={}
    for n,c in (('verso_baralho',PLUM),('verso_cujo',WINE),('verso_objetivo',TEAL)):
        b='M44 44H432V622H44Z'
        s=F(b,c)+clip(''.join(L(f'M{x-300} 40L{x+300} 640M{x+300} 40L{x-300} 640',1.3) for x in range(-280,760,46)),b)
        s+=S('M238 130L420 333 238 536 56 333Z',OCHRE,3,((56,130,420,536),0,9,.5))+S('M238 160L394 333 238 506 82 333Z',BONE,2.6)+rays(238,333,60,126,30,1.4)+goat(238,356,.72)
        s+=''.join(C(x,y,20,OCHRE,2.6)+C(x,y,9,c,2) for x,y in((84,84),(392,84),(84,582),(392,582)))
        s+=L('M30 30H446V636H30Z',3)+L('M44 44H432V622H44Z',2.6)
        E[n]=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 476 666" width="714" height="999">{D}<g class="wrap">{s}</g></svg>',714,999)
    b='M36 36H1552V394H36Z';art.rnd.seed(5)
    s=clip(F(b,SLATE)+G('translate(340 -70) scale(2.3 1.6)',swirls(12,y1=170))+G('translate(-340 -118) scale(5.2 1.42)',cloud(230,seed=3))+''.join(pine(x,412,h) for x,h in((850,170),(930,240),(1010,190),(1420,300),(1500,220),(1560,270))),b)
    s+=L('M24 24H1564V406H24Z',3)+L(b,3)+clip(G('translate(940 -14) scale(1.18)',goat(238,248,1)),'M0 0H1588V394H0Z')
    E['capa']=(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1588 432" width="1588" height="432">{D}<g class="wrap">{s}</g></svg>',1588,432)
    h=''.join(['']);E['papel']=(f'<svg xmlns="http://www.w3.org/2000/svg" width="714" height="999"></svg>',714,999)
    return E
if __name__=='__main__':
    os.makedirs('img',exist_ok=True);names=sys.argv[1:] or list(art.A)
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':714,'height':999})
        for n in names:
            g.set_content(f'<style>body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg(n,R.get(n,art.TAN)))
            finish(g.screenshot(),f'img/{n}.jpg')
        if not sys.argv[1:]:
            for n,(s,w,h) in extra().items():
                g.set_viewport_size({'width':w,'height':h});g.set_content(f'<style>body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+s);finish(g.screenshot(),f'img/{n}.jpg')
    S=[Image.open(f'img/{n}.jpg').crop((0,0,714,690)).resize((357,345)) for n in names]
    c=min(8,len(S));o=Image.new('RGB',(c*357,-(-len(S)//c)*345))
    for i,m in enumerate(S):o.paste(m,(i%c*357,i//c*345))
    o.save('sheet.png');print(len(names),sum(os.path.getsize('img/'+f) for f in os.listdir('img'))//1024,'KB')
