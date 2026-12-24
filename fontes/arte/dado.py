import art,random,math,io
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
src=open('ui.py').read();exec(src[src.index("D='<defs>"):src.index("E={}")])
OSSO='#e4d8bf';FELT='#4a3044'
def bandeja(W=600,H=420):
    e=46;art.rnd.seed(5);s=S(f'M8 14Q8 8 14 8H{W-14}Q{W-8} 8 {W-8} 14V{H-14}Q{W-8} {H-8} {W-14} {H-8}H14Q8 {H-8} 8 {H-14}Z',BROWN,4.5)
    # veios da madeira
    r=random.Random(3)
    for y in(18,26,34):s+=L(f'M30 {y}'+''.join(f'q30 {r.uniform(-3,3):.1f} 60 0' for _ in range((W-60)//60)),1.4,'#4a2f20')+L(f'M30 {H-y}'+''.join(f'q30 {r.uniform(-3,3):.1f} 60 0' for _ in range((W-60)//60)),1.4,'#4a2f20')
    for x in(18,26,34):s+=L(f'M{x} 40V{H-40}',1.4,'#4a2f20')+L(f'M{W-x} 40V{H-40}',1.4,'#4a2f20')
    s+=L(f'M10 10L{e} {e}M{W-10} 10L{W-e} {e}M10 {H-10}L{e} {H-e}M{W-10} {H-10}L{W-e} {H-e}',3)
    s+=S(f'M{e} {e}H{W-e}V{H-e}H{e}Z',FELT,4)+F(f'M{e} {e}H{W-e}V{e+13}H{e+12}V{H-e}H{e}Z','#331f30')
    for x,y,a in((0,0,0),(W,0,90),(W,H,180),(0,H,270)):s+=G(f'translate({x} {y}) rotate({a})',S('M5 9Q5 5 9 5H54L40 24Q26 26 24 40L5 54Z',OCHRE,3,((5,5,54,54),45,8))+dot(17,17,3.4)+dot(38,14,2.2)+dot(14,38,2.2))
    return svg(f'0 0 {W} {H}',W,H,s),W,H
def copo(W=300,H=320):
    art.rnd.seed(8);s=S('M52 46Q150 14 248 46L226 282Q150 312 74 282Z',BROWN,5,((150,60,250,290),84,9))
    s+=S('M52 46Q150 12 248 46Q150 84 52 46Z','#2a1a14',4.5)
    s+=S('M50 50Q150 92 250 50L247 82Q150 124 53 82Z',WINE,4,((150,60,250,110),8,8))+S('M70 246Q150 278 230 246L227 280Q150 312 73 280Z',WINE,4,((150,250,230,300),8,8))
    s+=''.join(L(f'M{62+i*17.5:.0f} {70+22*math.sin((i+.5)/11*math.pi):.0f}l8 3',2.4,OCHRE) for i in range(11))+''.join(L(f'M{80+i*14:.0f} {262+17*math.sin((i+.5)/11*math.pi):.0f}l7 2',2.4,OCHRE) for i in range(11))
    s+=G('translate(150 182) scale(.42) translate(-238 -240)',goat(238,236,1))
    return svg(f'0 0 {W} {H}',W,H,s),W,H
PP={1:[(64,64)],2:[(38,38),(90,90)],3:[(35,35),(64,64),(93,93)],4:[(38,38),(90,38),(38,90),(90,90)],5:[(36,36),(92,36),(64,64),(36,92),(92,92)],6:[(38,31),(90,31),(38,64),(90,64),(38,97),(90,97)]}
def face(n):
    r=random.Random(n*7);art.rnd.seed(n)
    s=S('M7 12Q8 7 13 7L115 6Q121 7 121 13L122 115Q121 121 115 121L13 122Q7 121 7 115Z',OSSO,6,((60,84,121,121),45,9))
    s+=L(f'M{r.uniform(12,24):.0f} {r.uniform(98,112):.0f}q8 -7 5 -16M{r.uniform(98,108):.0f} 14q-4 8 3 13',1.8,'#8a7a62')
    if n==1:s+=S('M64 34Q88 62 84 77Q80 94 64 95Q48 94 44 77Q40 62 64 34Z',WINE,4)+L('M54 78Q56 86 63 87',3,'#d98a7a')
    else:
        for x,y in PP[n]:
            q=r.uniform(9.5,11.5);s+=S(f'M{x-q:.1f} {y}Q{x-q*.9:.1f} {y-q:.1f} {x} {y-q*r.uniform(.9,1.1):.1f}Q{x+q:.1f} {y-q*.9:.1f} {x+q*r.uniform(.9,1.1):.1f} {y}Q{x+q*.9:.1f} {y+q:.1f} {x} {y+q:.1f}Q{x-q:.1f} {y+q*.9:.1f} {x-q:.1f} {y}Z',DARK,2)
    return svg('0 0 128 128',128,128,s)
Z=Image.new('RGB',(1250,900),'#4d3428')
with sync_playwright() as p:
    br=p.chromium.launch()
    def tira(h,W,H):n=br.new_page(viewport={'width':W,'height':H});n.set_content(CSS+h);i=Image.open(io.BytesIO(n.screenshot(omit_background=True)));n.close();return i
    a=tira(*bandeja());a.save('../web/img/ui_bandeja.webp',quality=86);Z.paste(a,(10,10),a)
    c=tira(*copo());c.save('../web/img/ui_copo.webp',quality=86);Z.paste(c,(640,30),c)
    D6=Image.new('RGBA',(768,128))
    for n in range(1,7):D6.paste(tira(face(n),128,128),((n-1)*128,0))
    D6.save('../web/img/ui_dado.webp',quality=88);Z.paste(D6,(20,480),D6)
Z.crop((0,0,980,640)).save('/tmp/A.png')
