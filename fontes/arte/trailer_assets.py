import art,io,sys
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
O='/home/claude/tr/a/'
def doc(vb,w,h,s,seed,sc=4):
    return f'<style>body{{margin:0;background:transparent}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}</style><svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}"><defs><filter id="col" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="{seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="{sc}"/></filter></defs><g filter="url(#col)">{s}</g></svg>'
J=[]
def add(k,vb,w,h,s,var=2,sc=4,jpg=False):J.append((k,vb,w,h,s,var,sc,jpg))
P='humano vampiro metamorfo papao bruxa mago necromante sacerdote duende dragao'.split()
for k in P:
    b,f=art.A[k];add('b_'+k,'68 74 340 298',1232,1080,b,1,4,True);add('f_'+k,'28 24 420 348',1522,1261,f)
# paisagem: camadas largas (1920x1080, com sobra)
VB='0 0 1100 620';W_,H_=2112,1190
def pn(x,y,h,f):return pine(x,y,h,f)
art.rnd.seed(11)
def ceu(c,cc):return F('M0 0H1100V620H0Z',c)+G('scale(2.6 1.7)',swirls(26,y0=20,y1=200,c=cc))
add('ceu_dia',VB,W_,H_,ceu(SLATE,'#4a5a68'),1,4,True);add('ceu_noite',VB,W_,H_,ceu('#3b2e3f','#241c28'),1,4,True)
add('lua','-300 -300 600 600',1150,1150,C(0,0,262,BONE,4,h=[((0,-262,262,262),65,13,.8)]))
def ser(y,f,sd,kx,ky):return G(f'translate({-60*kx-40} {y}) scale({kx} {ky})',cloud(20,f,sd).replace('372','420'))
add('serra1',VB,W_,H_,ser(330,'#d9d2c4',3,3.4,1.5));add('serra2',VB,W_,H_,ser(410,'#e6e0d2',8,3.6,1.5))
add('serra1n',VB,W_,H_,ser(330,'#6d5f70',3,3.4,1.5));add('serra2n',VB,W_,H_,ser(410,'#8d7f90',8,3.6,1.5))
art.rnd.seed(5)
A1=''.join(pn(x,560,h,'#5b5738') for x,h in((40,190),(110,250),(190,170),(300,140),(800,150),(890,210),(970,270),(1060,200)))+F('M0 552H1100V640H0Z','#5b5738')
A2=''.join(pn(x,680,h,OLIVE) for x,h in((-10,360),(90,300),(180,220),(930,230),(1010,320),(1105,380)))
add('pin1',VB,W_,H_,A1);add('pin2',VB,W_,H_,A2)
add('cujo','0 0 476 420',1360,1200,goat(238,236,1));add('cujof','0 0 476 420',1360,1200,goat(238,236,1,eyes='closed'))
# velas grandes
def vela(k):
    r=random.Random(k);return S(f'M-26 0V-170Q-28 -182 -14 -180Q0 -172 12 -182Q28 -184 26 -168V0Q0 10 -26 0Z',BONE,3,((0,-170,26,0),85,8))+S('M12 -181Q22 -150 18 -120Q12 -112 9 -122Q8 -150 4 -178Z',BONE,2)+S('M-24 -176Q-30 -150 -28 -138Q-22 -134 -20 -142L-16 -178Z',BONE,2)+L('M0 -178V-192',3.4)+S('M-46 2Q0 -14 46 2Q50 12 40 18Q0 28 -40 18Q-50 12 -46 2Z',OCHRE,3,((0,0,46,20),4,6))
for i in range(3):add(f'vela{i}','-70 -230 140 270',560,1080,vela(i))
add('chama','-50 -110 100 120',500,600,flame(0,0),3,9)
add('intrig','0 0 10 10',10,10,'',1)
random.seed(2)
if __name__=='__main__':
    with sync_playwright() as p:
        br=p.chromium.launch()
        for k,vb,w,h,s,var,sc,jpg in J:
            g=br.new_page(viewport={'width':w,'height':h})
            for v in range(var):
                g.set_content(doc(vb,w,h,s,(4,9,15)[v],sc));im=Image.open(io.BytesIO(g.screenshot(omit_background=not jpg)))
                im.convert('RGB').save(f'{O}{k}{v}.jpg',quality=90) if jpg else im.save(f'{O}{k}{v}.webp',quality=88,method=2)
            g.close()
    Z=Image.new('RGB',(1500,1000),'#777');x=y=0
    for k in 'b_vampiro0.jpg f_vampiro0.webp f_dragao0.webp ceu_noite0.jpg serra1n0.webp serra2n0.webp pin10.webp pin20.webp lua0.webp cujo0.webp cujof0.webp vela00.webp chama0.webp'.split():
        im=Image.open(O+k).convert('RGBA');im.thumbnail((290,240));Z.paste(im,(x,y),im);x+=300
        if x>=1500:x=0;y+=250
    Z.save('/tmp/A.png')
