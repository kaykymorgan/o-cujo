import menu2,art,render,os
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
RB=dict(partida=ROSE,corvo=ROSE,livro=TAN,alaude=TAN,baralho=TAN,porta=SLATE)
D=Image.new('RGB',(1500,1000))
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':714,'height':999})
    for i,(k,c) in enumerate(RB.items()):
        g.set_content(f'<style>body{{margin:0;background:{PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg(k,c));render.finish(g.screenshot(),f'/tmp/{k}.jpg')
        im=Image.open(f'/tmp/{k}.jpg').convert('RGB');w,h=im.size;im=im.crop((0,int(w*.01),w,int(w*.985))).resize((400,390),Image.LANCZOS);im.save(f'../web/img/m_{k}.jpg',quality=86);D.paste(im.resize((495,483)),(i%3*500,i//3*490))
D.save('/tmp/A.png')
