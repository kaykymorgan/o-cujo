import sys,io
import art,render
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
def contrato():
    art.rnd.seed(12)
    b=F(IN,'#5a4a5e')+swirls(18,84,350)+S('M60 300Q238 286 416 300V380H60Z',BROWN,2.8,((60,300,416,380),3,9,.7))
    # pergaminho
    d='M150 92Q238 84 326 92Q320 190 330 338Q238 348 146 338Q156 200 150 92Z'
    p=S(d,BONE,3,[((292,96,330,340),84,7,.7),((146,96,168,340),94,8,.5)])
    p+=S('M136 80Q238 70 340 80Q352 92 340 104Q238 94 136 104Q124 92 136 80Z',TAN,3,((136,78,342,104),3,6,.6))+S('M132 330Q238 342 344 330Q356 342 344 356Q238 366 132 356Q120 342 132 330Z',TAN,3,((132,330,346,358),3,6,.6))
    # retrato do alvo
    p+=S('M192 116H284V222H192Z',SAGE,2.8)+clip(G('translate(119 58) scale(.5)',neck(SKIN)+robe(TEAL,OCHRE)+face(SKIN,'open','calm',OLIVE)+S('M180 214Q174 140 238 130Q302 140 296 214Q284 172 238 166Q192 172 180 214Z',BROWN,2.6)),'M192 116H284V222H192Z')+L('M192 116H284V222H192Z',2.8)
    p+=L('M200 124L276 214M276 124L200 214',9,WINE)+L('M203 122L278 211M279 127L203 216',2,INK)
    p+=L('M180 240H296M180 254H290M180 268H262',2.4)
    # assinatura de sangue
    p+=L('M180 306Q190 284 200 300Q206 314 214 296Q222 284 228 302Q238 312 250 296',4.6,WINE)+drops([(251,300),(214,306)])
    # punhal cravado
    k=G('translate(300 262) rotate(28) scale(.8)',S('M-13 92L0 -4 13 92V-0Z',DARK,.1)+S('M-12-56H12V24L0 66-12 24Z','#b9bdbd',2.8,((0,-50,12,60),80,6))+L('M0-50V46',1.6)+S('M-40-64Q0-74 40-64Q46-56 38-50Q0-60-38-50Q-46-56-40-64Z',OCHRE,2.8)+S('M-9-122H9V-64H-9Z',WINE,2.8)+L('M-9-112L9-104M-9-98L9-90M-9-84L9-76',2)+C(0,-132,13,OCHRE,2.8))
    rasgo=S('M252 314Q262 298 284 306Q286 322 268 328Q254 326 252 314Z','#3a2c30',2.2)+L('M252 314l-12 4M284 306l10-6M268 328l2 10',2)
    return b,G('rotate(-3 238 220)',p)+G('translate(6 -2)',rasgo)+k
def perfil(x,sk,cab,roupa,trim,k,fem):
    d='M-46 116Q-40 62-56 18Q-72-34-44-66Q-12-98 26-78Q42-68 42-42L43-28Q46-22 43-16L62 8Q64 16 49 17L48 24Q58 28 52 34L53 39Q57 46 48 50Q50 68 34 74Q18 78 6 70Q2 88 10 116Z'
    r='M-120 176Q-116 116-60 100Q-20 122 22 98Q62 108 72 176Z'
    a=S(d,sk,3,[((-46,56,10,116),70,6,.7),((-50,-20,-14,60),76,8,.4)])
    a+=S('M12-20Q26-32 40-22Q30-10 12-20Z',BONE,2.4)+dot(31,-21,5.4,OLIVE if fem else TEAL)+dot(32,-21,2.6)+L('M8-38Q26-46 43-32',4.4)+L('M50 31Q38 30 32 36M50 14Q42 12 42 6M-2 58Q10 66 20 64M36-2q6 6 4 12',2)
    if fem:a+=S('M44-52Q20-66-4-46Q-22-22-24 6Q-28 60-18 112Q-60 126-84 96Q-96 30-84-30Q-68-104 0-108Q40-108 48-70Z',cab,3,((-90,-104,46,112),84,7,.8))+C(-14,22,7,OCHRE,2.2)
    else:a+=S('M44-50Q22-58 2-44Q-8-24-12-4L-24-6Q-34 10-28 34Q-58 40-66 0Q-78-60-36-90Q8-110 38-88Q50-74 44-50Z',cab,3,((-74,-100,44,34),80,7,.8))+S('M-12 2Q-30-4-30 14Q-28 32-12 28Z',sk,2.4)+S('M-8 40Q10 62 34 48L48 50Q50 78 30 84Q4 84-8 40Z',cab,2.6,((-8,42,48,84),85,6))+L('M34 38L46 37',2)
    a+=S(r,roupa,3,((-120,100,72,176),82,8))+S('M-62 100Q-20 124 24 97L30 108Q-20 138-68 112Z',trim,2.6)
    return G(f'translate({x} 216) scale({k} 1)',a)
def rivalidade():
    art.rnd.seed(21)
    b=F('M56 60H238V390H56Z','#8a6a5e')+F('M238 60H424V390H238Z','#66808c')+swirls(20,84,330)
    # os dois se encaram; no alto, a balança pesa vida contra moeda
    s=G('translate(0 62)',G('translate(238 216) scale(.8) translate(-238 -216)',perfil(128,SKIN,'#7a2f2a',OLIVE,OCHRE,.98,1)+perfil(348,'#8d6652',DARK,PLUM,BONE,-.98,0)))
    v=S('M146 116Q238 90 330 104L329 113Q238 101 149 125Z',OCHRE,2.8)+S('M232 60H244V104H232Z',OCHRE,2.6)+C(238,102,10,OCHRE,2.8)
    co='M0 24Q-34 0-28-20Q-16-36 0-16Q16-36 28-20Q34 0 0 24Z'
    for x,y in((156,118),(322,106)):
        v+=L(f'M{x} {y}L{x-30} {y+42}M{x} {y}L{x+30} {y+42}',2.2)+(G(f'translate({x} {y+30}) scale(.6)',S(co,WINE,4)) if x<200 else G(f'translate({x} {y+34}) scale(.6)',C(-15,8,16,OCHRE,3.6,9)+C(15,8,16,OCHRE,3.6,9)+C(0,-5,16,'#d3ad63',3.6,9)))
        v+=S(f'M{x-34} {y+42}Q{x} {y+49} {x+34} {y+42}Q{x+24} {y+62} {x} {y+62}Q{x-24} {y+62} {x-34} {y+42}Z',OCHRE,2.8,((x,y+42,x+34,y+62),4,5))
    return b+s,v
art.A['contrato']=contrato();art.A['rivalidade']=rivalidade()
OUT='/home/claude/arte2/novas/'
import os;os.makedirs(OUT,exist_ok=True)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':714,'height':999})
    for n in('contrato','rivalidade'):
        g.set_content(f'<style>body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg(n,'#a9a57c'))
        render.finish(g.screenshot(),OUT+n+'g.jpg');Image.open(OUT+n+'g.jpg').resize((476,666),Image.LANCZOS).save(OUT+n+'.jpg',quality=88)
z=Image.new('RGB',(1440,1000));[z.paste(Image.open(OUT+n+'g.jpg'),(i*724,0)) for i,n in enumerate(('contrato','rivalidade'))];z.crop((0,0,1440,700)).save('/tmp/A.png')
