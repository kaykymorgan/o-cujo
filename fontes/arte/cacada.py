# Noite da Caça: lua de sangue, árvores que fecham, fera uivando, garras
import re
src=open('cenario.py').read();exec(src.split('# ---- mata')[0])
import numpy as np
INK='#08090c'
def lua():
    art.rnd.seed(4);x=y=300;r=236
    d=lambda x,y,a,b:f'M{x-a} {y}a{a} {b} 0 1 0 {2*a} 0a{a} {b} 0 1 0 {-2*a} 0Z'
    s=S(d(x,y,r,r),'#b23a2c',6,((x-r,y-r,x+r,y+r),58,15,.7))
    for cx,cy,q in((205,215,40),(395,250,54),(300,150,24),(180,350,30),(330,400,44),(265,300,18),(430,370,20),(250,455,17)):s+=S(d(cx,cy,q,q*.84),'#8f2a22',3.6,((cx-q,cy-q,cx+q,cy+q),58,10,.65))
    return 600,600,s
def arvore(x,y,h,f,linha=None):
    o=[];galho(x,y,-math.pi/2+R.uniform(-.09,.09),h*.36,h*.042,4,f,o);return ''.join(o)
def arv(sd,hs,f,linha):
    def g():
        art.rnd.seed(sd);R.seed(sd);s=''.join(arvore(x,900,h,f,linha) for x,h in hs)
        return 760,900,s+F('M0 900V850'+''.join(f'q{a/2:.0f} {-b} {a} 0' for a,b in((90,20),(120,30),(80,14),(140,32),(110,18),(120,24),(100,12)))+'V900Z',f)
    return g
def fera():
    art.rnd.seed(3);o='#a8352a'
    corpo='M92 232Q62 244 46 292Q38 326 18 350Q50 348 68 318Q78 296 92 280Q86 306 102 326L86 352L92 381L128 381L124 370L111 364L114 350L140 320Q160 304 170 284Q205 298 236 290L242 330L237 366L230 381L266 381L264 369L257 360Q268 322 277 286Q298 262 296 230L308 216L299 200L311 186L306 172Q316 158 326 146Q340 134 349 112L357 90L349 92L336 110L341 88L355 60L345 54Q324 72 308 86Q296 90 288 100L258 92L267 120L254 126L252 140L238 146L236 162L222 168L216 184L202 186Q188 204 168 208Q128 212 92 232Z'
    tras='M118 290L146 330L136 354L144 381L176 381L172 370L160 364L162 350L176 322L172 282ZM214 280L206 330L200 364L192 381L226 381L226 368L220 360L240 300Z'
    w=F(tras,'#050608')+S(corpo,INK,3)
    w+=L('M172 212Q132 217 98 236',2.6,o)+L('M56 290Q50 318 38 336',2.2,o)+L('M341 62Q324 77 311 90',2.4,o)+L('M250 146L239 154M233 168L222 176M214 188L203 193',2.2,o)+''.join(L(f'M{a} {b}q-4 14 -12 24',1.8,'#5a2320') for a,b in((120,240),(140,236),(162,232),(184,230),(206,226),(228,212),(248,192),(262,170),(276,150)))
    pedra='M-900 620V560Q-400 540 -100 524Q80 512 170 486Q240 470 300 430Q330 398 380 392L640 384Q700 392 716 430Q742 462 800 480Q900 508 1150 524Q1500 545 2100 560V620Z'
    p=S(pedra,INK,3)+''.join(L(f'M{x} {y}q{k*8} 26 {k*4} 56',2,'#3a1c1c') for x,y,k in((330,420,-1),(392,408,1),(470,404,-1),(560,402,1),(640,404,1),(690,430,1),(250,474,-1)))+L('M388 393L636 386',2.4,o)
    return 2400,620,G('translate(640 0)',p+G('translate(365 12) scale(.98)',w))
def garra():
    s=''
    for x,y,l in((120,30,.86),(230,0,1),(345,14,.95),(455,70,.72)):
        h=620*l;s+=F(f'M{x+110} {y}Q{x+58} {y+h*.42:.0f} {x-60} {y+h:.0f}Q{x+92} {y+h*.56:.0f} {x+110} {y}Z',INK)+F(f'M{x+106} {y+22}Q{x+60} {y+h*.44:.0f} {x-40} {y+h-34:.0f}Q{x+80} {y+h*.54:.0f} {x+106} {y+22}Z','#b0261c')
    return 620,640,s
P={'ui_luac':lua,'ui_matal':arv(7,((40,880),(210,700),(360,520)),INK,'#2b1c1f'),'ui_matar':arv(19,((60,790),(250,640),(430,700),(600,480)),'#2a1216','#48201f'),'ui_fera':fera,'ui_garra':garra}
prev=Image.new('RGB',(1900,1250),'#6d2a26');pos=[(0,0),(620,0),(1200,0),(0,620),(1200,620)]
with sync_playwright() as p:
    b=p.chromium.launch()
    for (n,f),q in zip(P.items(),pos):
        w,h,s=f();g=b.new_page(viewport={'width':w,'height':h});g.set_content(CSS.replace('#101116','transparent')+svg(w,h,s));g.screenshot(path='/tmp/x.png',omit_background=True)
        a=Image.open('/tmp/x.png').convert('RGBA');A=np.asarray(a).astype(np.float32).copy();A[...,:3]*=render.tex(h,w)[...,None];a=Image.fromarray(np.clip(A,0,255).astype(np.uint8));a.save(f'../web/img/{n}.webp',quality=82,method=6)
        a.thumbnail((620,620));prev.paste(a,q,a)
prev.save('/tmp/A.png')
