import art,random,math
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
import io
src=open('ui.py').read();exec(src[src.index("D='<defs>"):src.index("E={}")])
def nuvem(seed,f,luz):
    r=random.Random(seed);art.rnd.seed(seed)
    top=[];x=60
    while x<1130:
        w=r.uniform(90,190);k=math.sin((x-60)/1080*math.pi);top.append((x,w,r.uniform(.42,.7)*w,k));x+=w*.82
    s='';inner=''
    # bolhas de trás para a frente
    for fila,(dy,esc,cor) in enumerate(((0,1.0,f),(66,1.05,luz),(140,1.1,f))):
        d=f'M40 440';px=40;y0=lambda q:330-190*math.sin(min(1,max(0,(q-40)/1120))*math.pi)**.6+dy
        x=40;d+=f'L40 {y0(40):.0f}'
        while x<1160:
            w=r.uniform(95,175)*esc;w=min(w,1160-x+4);n=x+w;h=w*r.uniform(.5,.72);a,b=y0(x),y0(n)
            d+=f'C{x+w*.02:.0f} {min(a,b)-h:.0f} {n-w*.02:.0f} {min(a,b)-h:.0f} {n:.0f} {b:.0f}';x=n
        d+=f'L1160 440Q600 500 40 440Z'
        s+=S(d,cor,4.2,((40,120+dy,1160,470),-32,13,.42))
        for u in range(4):
            cx,cy=190+u*265+fila*70+r.uniform(-30,30),r.uniform(270+dy*.7,360+dy*.5);k=r.choice((-1,1));z=r.uniform(.8,1.5)
            s+=G(f'translate({cx:.0f} {cy:.0f}) scale({k*z:.2f} {z:.2f})',L('M-46 14Q-40-30 4-30Q40-26 34 6Q26 30 0 22Q-18 12-6-4Q6-12 12 0',3))
    return svg('0 0 1200 500',1200,500,s)
art.rnd.seed(4)
lua=rays(200,200,150,190,28,4)+C(200,200,132,'#e6d9a8',4.6,h=[((200,70,332,332),62,11),((90,250,310,332),8,12)])
lua+=L('M132 178Q156 196 180 176M220 176Q244 196 268 178',5)+L('M138 188l-6 9M156 192v10M174 188l5 9M226 188l-5 9M244 192v10M262 188l6 9',3)
lua+=L('M200 176Q190 214 184 226Q194 240 208 232',4)+L('M150 252Q200 296 252 246M252 246l9-8M150 252l-8-7',5)+S('M126 222a15 12 0 1 0 1 0ZM274 220a15 12 0 1 0 1 0Z','#cf8f72',1.5)+L('M118 150Q138 134 160 144M240 144Q262 134 282 150',4)
E={'ui_nuvem1':(nuvem(5,'#5c5674','#746c8b'),1200,500),'ui_nuvem2':(nuvem(11,'#3d3a54','#524d6c'),1200,500),'ui_lua':(svg('0 0 400 400',520,520,lua),520,520)}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(s,w,h) in E.items():
        g=b.new_page(viewport={'width':w,'height':h});g.set_content(CSS+s);im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(f'../web/img/{k}.webp',quality=82);print(k,im.size,__import__('os').path.getsize(f'../web/img/{k}.webp')//1024,'KB')
o=Image.new('RGB',(1300,1000),'#1a1730')
for i,k in enumerate(('ui_nuvem1','ui_nuvem2')):im=Image.open(f'../web/img/{k}.webp').convert('RGBA');o.paste(im,(0,i*500),im)
im=Image.open('../web/img/ui_lua.webp').convert('RGBA').resize((300,300));o.paste(im,(980,0),im);o.save('/tmp/A.png')
