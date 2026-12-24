import art,render
from art import *
from playwright.sync_api import sync_playwright
art.rnd.seed(21)
D='<defs><filter id="col" x="-3%" y="-3%" width="106%" height="106%"><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="9"/></filter></defs>'
b='M92 92H1496V2154H92Z'
s=F(b,'#4a3a49')+G('translate(-60 -120) scale(3.6)',swirls(20,y0=80,y1=300,c='#2a2029'))
s+=C(794,1090,520,BONE,6,h=[((794,570,1314,1610),65,16,.75),((500,1300,1200,1610),20,18,.5)])
s+=G('translate(-430 560) scale(6 3.2)',cloud(262,'#8d7d8c',3))+G('translate(-300 860) scale(5.6 3.2)',cloud(262,'#a79aa6',8))
def pn(x,y,h,f):return G(f'translate({x} {y}) scale(2.1)',pine(0,0,h/2.1,f))
s+=''.join(pn(x,1990,h,'#4b4733') for x,h in((170,760),(330,620),(470,500),(1130,520),(1270,640),(1430,800)))
gt=G('translate(794 1290) scale(3.15)',goat(0,0,1))
s2=''.join(pn(x,2200,h,OLIVE) for x,h in((110,820),(260,560),(400,700),(560,420),(1030,430),(1190,690),(1340,540),(1490,860)))
s=clip(s,b)+clip(gt,b)+clip(s2,b)
s+=L('M64 64H1524V2182H64Z',7)+L(b,6)
s+=S('M420 1990L250 2012 316 2076 262 2146 500 2122V2016ZM1168 1990L1338 2012 1272 2076 1326 2146 1088 2122V2016Z','#b9655a',6,[((250,1990,500,2146),75,14),((1088,1990,1338,2146),105,14)])+S('M420 1990L500 2016V2122Q440 2100 420 2060ZM1168 1990L1088 2016V2122Q1148 2100 1168 2060Z',BROWN,5)+S('M414 1932Q794 1862 1174 1932V2084Q794 2014 414 2084Z','#b9655a',7)
svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1588 2246" width="1588" height="2246">{D}<g class="wrap">{s}</g></svg>'
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1588,'height':2246})
    g.set_content(f'<style>body{{margin:0;background:{PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+svg);render.finish(g.screenshot(),'img/capa_manual.jpg')
