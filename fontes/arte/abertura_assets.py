import io,re,art,random
from art import *
from trailer_assets import doc
import menu2
from PIL import Image
import numpy as np,cv2
from playwright.sync_api import sync_playwright
O='/home/claude/tr/n/t/';import os;os.makedirs(O,exist_ok=True)
src=open('ui.py').read()
src_=src[src.index('E={}'):src.index('with sync_playwright')]
CSS2=src[src.index("D='<defs>"):src.index('E={}')]
ns=dict(globals());exec(CSS2,ns);exec(src_,ns);E1=ns['E']
ns2=dict(globals());exec(CSS2,ns2);exec(re.sub(r"goat\(([^()]*)\)",r"goat(\1,eyes='closed')",src_),ns2);E2=ns2['E']
def esc(t,k):h,w,H=t;return h.replace(f'width="{w}" height="{H}"',f'width="{int(w*k)}" height="{int(H*k)}"',1),int(w*k),int(H*k)
P='humano vampiro metamorfo papao bruxa mago necromante sacerdote duende dragao'.split()
J={'cujo':esc(E1['ui_cujo'],2),'cujof':esc(E2['ui_cujo'],2),'mesa':esc(E1['ui_mesa'],2),'vela':esc(E1['ui_vela'],2.4),'adaga':esc(E1['ui_adaga'],2.6)}
art.rnd.seed(3)
for i in range(5):
    r=random.Random(i);J[f'pin{i}']=(doc('-75 -212 150 220',900,1320,pine(0,0,200,('#4a4a34','#3c4334','#57543a','#33392f','#45432f')[i]),4+i,5),900,1320)
neve=F('M0 0H800V800H0Z','#e4dcca')+hatch('M0 0H800V800H0Z',(0,0,800,800),6,17,1.3,'#8b8478',.42)+hatch('M0 0H800V800H0Z',(0,0,800,800),-8,46,2.2,'#6d675e',.3)
J['neve']=(doc('0 0 800 800',1400,1400,neve,4,4),1400,1400)
J['corvo']=(doc('8 80 460 260',920,520,re.sub(r'','',art.A['corvo'][1]),5,4),920,520)
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch()
        def tira(h,w,H):
            g=b.new_page(viewport={'width':w,'height':H});g.set_content(ns['CSS']+h);i=Image.open(io.BytesIO(g.screenshot(omit_background=True)));g.close();return i
        for k,(h,w,H) in J.items():tira(h,w,H).save(O+k+'.png')
        for k in P:
            bb,ff=art.A[k]
            tira(doc('68 74 340 298',1920,1683,bb,4),1920,1683).convert('RGB').save(f'{O}B_{k}.jpg',quality=88)
            for v,sd in enumerate((4,9)):tira(doc('28 24 420 348',2372,1965,ff,sd),2372,1965).save(f'{O}F_{k}{v}.webp',quality=86,method=2)
    a,f=[np.array(Image.open(O+k+'.png').convert('RGBA')) for k in('cujo','cujof')]
    d=(np.abs(a[...,:3].astype(int)-f[...,:3]).sum(2)>60).astype(np.uint8)*255;r,g,bl=[a[...,i].astype(int) for i in range(3)]
    red=((r>130)&(g<120)&(bl<100)).astype(np.uint8)*255;m=cv2.bitwise_and(d,cv2.dilate(red,np.ones((25,25))));m=cv2.GaussianBlur(cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5))),(0,0),1.2)
    print('olhos',(m>0).sum(),np.argwhere(m>0).min(0),np.argwhere(m>0).max(0),a.shape)
    a[...,3]=np.minimum(a[...,3],m);Image.fromarray(a).save(O+'olho.png')
    for k in P:Image.open(f'img/{k}.jpg').convert('RGB').save(f'{O}c_{k}.jpg',quality=92)
    Image.open('img/verso_baralho.jpg').convert('RGB').save(O+'verso.jpg',quality=92)
    for i in range(3):Image.open(f'/home/claude/tr/a/chama{i}.webp').save(f'{O}chama{i}.png')
    Image.open('/home/claude/tr/a/lua0.webp').save(O+'lua.png')
    for k in('serra1n0','serra2n0'):Image.open(f'/home/claude/tr/a/{k}.webp').save(O+k+'.png')
    Z=Image.new('RGB',(1500,620),'#667');x=y=0
    for k in 'cujof.png olho.png pin0.png pin2.png neve.png corvo.png vela.png adaga.png F_dragao0.webp B_mago.jpg'.split():
        i=Image.open(O+k).convert('RGBA');i.thumbnail((290,300));Z.paste(i,(x,y),i);x+=300
        if x>=1500:x=0;y+=310
    Z.save('/tmp/A.png')
