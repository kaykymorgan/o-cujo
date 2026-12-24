import art,render
from art import *
from playwright.sync_api import sync_playwright
src=open('render.py').read();E=render.extra()
s,w,h=E['verso_objetivo'];s=s.replace(TEAL,OLIVE)
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':w,'height':h});g.set_content(f'<style>body{{margin:0;background:{PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+s);render.finish(g.screenshot(),'img/verso_intencao.jpg')
