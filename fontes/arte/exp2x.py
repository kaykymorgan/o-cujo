import art,render,sys
from art import *
from exp2 import rose,leaf,vine
from playwright.sync_api import sync_playwright
def rs():return bg('#8d6d68',C(238,216,128,'#c98f94',2.8,h=((238,90,366,344),65,9,.5)),sw=14),vine([(238,410),(226,370),(246,330),(238,290)],10,OLIVE,30,11)+leaf(228,350,-60,1.7)+leaf(248,340,60,1.7)+rose(238,206,2.3)
def es():return bg('#8a7f8c',C(238,216,128,'#d5cbbf',2.8,h=((238,90,366,344),65,9,.5)),sw=14,c='#9d90a6'),vine([(90,370),(150,300),(210,262),(238,206),(290,160),(384,96)],20,'#7c8450',40,26)+vine([(110,110),(170,170),(240,220),(300,282),(372,356)],15,'#5d6440',40,22)+drops([(236,262),(262,290),(206,300)],WINE)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':714,'height':999})
    for n,f,r in(('rosa',rs,ROSE),('espinho',es,'#7d7a80')):
        art.rnd.seed(sum(map(ord,n)));art.A[n]=f();g.set_content(f'<style>body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg(n,r));render.finish(g.screenshot(),f'img/{n}.jpg')
