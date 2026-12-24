import art,render
from art import *
from playwright.sync_api import sync_playwright
D='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="SC"/></filter></defs>'
def coin(face):
    s=C(150,150,146,OCHRE,4,h=[((150,4,296,296),70,11,.6)])+C(150,150,116,'#d3ad63',3)
    s+=L(''.join(f'M{150+122*math.cos(t):.1f} {150+122*math.sin(t):.1f}L{150+138*math.cos(t):.1f} {150+138*math.sin(t):.1f}' for t in[i*math.pi/18 for i in range(36)]),3)
    if face:s+=goat(150,178,.74,f=BROWN,horn=BONE)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 300" width="300" height="300">{D.replace("SC","4")}<g class="wrap">{s}</g></svg>',300,300
def board():
    art.rnd.seed(12)
    b='M36 36H1552V600H36Z'
    s=F(b,PLUM)+G('translate(-100 -110) scale(2.2)',swirls(14,y1=200))+G('translate(700 -110) scale(2.2)',swirls(14,y1=200))
    s+=C(794,270,226,BONE,3,h=((794,50,1020,496),65,10,.7))
    s+=G('translate(-340 -70) scale(5.2 1.9)',cloud(262,'#a79aa6',3))
    s+=''.join(pine(x,612,h) for x,h in((60,330),(150,240),(250,390),(350,280),(455,330),(1130,320),(1235,260),(1330,400),(1440,290),(1530,350)))
    s=clip(s,b)+L('M24 24H1564V612H24Z',3)+L(b,3)+clip(G('translate(425 -46) scale(1.55)',goat(238,268,1)),'M0 0H1588V600H0Z')
    s+=G('translate(-86 -196) scale(3.7 1.95)','')+S('M470 640L360 652 400 690 366 730 520 716V654ZM1118 640L1228 652 1188 690 1222 730 1068 716V654Z','#b9655a',3,[((360,640,520,730),75,10),((1068,640,1228,730),105,10)])+S('M470 640L520 654V716Q484 702 470 680ZM1118 640L1068 654V716Q1104 702 1118 680Z',BROWN,2.6)+S('M466 606Q794 562 1122 606V696Q794 652 466 696Z','#b9655a',3.4)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1588 750" width="1588" height="750">{D.replace("SC","5")}<g class="wrap">{s}</g></svg>',1588,750
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n,(s,w,h) in dict(moeda=coin(1),preco=coin(0),tabuleiro=board()).items():
        g.set_viewport_size({'width':w,'height':h});g.set_content(f'<style>body{{margin:0;background:{PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+s);render.finish(g.screenshot(),f'img/{n}.jpg')
