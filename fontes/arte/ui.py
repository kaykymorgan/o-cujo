import art,render,io,random,math
from art import *
from PIL import Image
from playwright.sync_api import sync_playwright
import numpy as np
D='<defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="4"/></filter></defs>'
def svg(vb,w,h,s):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="{w}" height="{h}">{D}<g filter="url(#col)">{s}</g></svg>'
CSS='<style>body{margin:0;background:transparent}svg{display:block}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}</style>'
E={}
# o Cujo encapuzado, sobre a mesa
b='M-10 560Q10 420 120 372Q220 336 250 300H390Q420 336 520 372Q630 420 650 560Z'
s=S(b,'#1b1518',3.4)+hatch(b,(0,300,640,560),78,10,1.5,'#5d4a58',.55)+S('M250 300Q230 360 262 420Q300 460 320 540Q340 460 378 420Q410 360 390 300Z','#2b1f28',2.8,((250,300,390,540),85,10,.5))
s+=goat(320,268,1.28)
for k in(-1,1):
    x=320+k*214
    s+=S(f'M{x-k*70} 560Q{x-k*64} 470 {x-k*10} 456Q{x+k*48} 462 {x+k*60} 560Z','#221a1f',3,((x-70,456,x+70,560),80,9,.6))
    s+=''.join(S(f'M{x+d-13} 508Q{x+d-14} 540 {x+d} 556Q{x+d+14} 540 {x+d+13} 508Z',TAN,2.4,((x+d,508,x+d+13,556),80,5)) for d in(-34,0,34))
E['ui_cujo']=(svg('0 0 640 560',960,840,s),960,840)
# rostos
P={}
def port(sky,inner):return F('M0 0H476V476H0Z',sky)+swirls(18,20,300)+inner
def T(s):return G('translate(-119 -96) scale(1.5)',s)
g=S('M168 300Q150 170 180 136Q238 84 296 136Q326 170 308 300Q300 330 270 336H206Q176 330 168 300Z',WINE,3,((160,100,316,330),85,7))
P['zefa']=port('#6d7a68',T(g+neck(SKIN)+robe(BROWN,OCHRE)+face(SKIN,'open','calm',OLIVE)+S('M178 206Q184 134 238 126Q292 134 298 206Q276 156 238 150Q200 156 178 206Z',WINE,2.6,((178,126,298,206),20,6))+''.join(dot(x,y,3,OCHRE) for x,y in((200,160),(220,142),(256,142),(276,160)))+L('M206 252q8-4 14 1M256 253q8-5 14-1M196 236l-6 5M280 236l6 5',1.5)))
P['bento']=port('#8b7a5e',T(neck(SKIN)+robe(TEAL,BONE)+face('#a9785f','open','smirk',BROWN,brow=5)+S('M206 266Q238 252 270 266Q276 290 256 306Q238 316 220 306Q200 290 206 266Z',DARK,2.4)+S('M222 272Q238 266 254 272Q238 282 222 272Z','#a9785f',1.8)+S('M182 182Q178 112 238 108Q298 112 294 182Z',TAN,2.8,((182,108,294,182),80,7))+S('M182 166H294V184H182Z',DARK,2.2)+S('M112 190Q170 164 238 176Q306 164 364 190Q300 212 238 200Q176 212 112 190Z',TAN,2.8,((112,164,364,212),5,7))))
P['lurdes']=port('#5b6478',T(S('M110 400Q120 220 168 150Q200 92 238 84Q276 92 308 150Q356 220 366 400Z',PLUM,3,((110,84,366,400),82,8))+S('M176 330Q160 180 238 128Q316 180 300 330Q270 360 238 362Q206 360 176 330Z',INK,2.4)+neck('#c9a58c',300,False)+face('#c9a58c','open','calm',SLATE,ears=False)+S('M186 206Q196 150 238 142Q280 150 290 206Q262 168 238 166Q214 168 186 206Z',OCHRE,2.4)+S('M150 392Q160 336 214 326Q238 352 262 326Q316 336 326 392Z',PLUM,2.8)+C(238,346,10,OCHRE,2.2)))
P['tiao']=port('#7a5a4c',T(neck('#8d6248')+robe(OLIVE,WINE)+face('#8d6248','open','frown',OCHRE,brow=3)+S('M180 214Q176 142 238 134Q300 142 296 214Q286 176 262 168H214Q190 176 180 214Z',DARK,2.6)+S('M186 238Q190 262 212 262Q238 250 264 262Q286 262 290 238Q296 300 264 326Q238 342 212 326Q180 300 186 238Z','#b9b1a2',2.6,((186,240,290,330),80,6))+S('M222 272Q238 266 254 272Q238 280 222 272Z','#8d6248',1.8)))
P['caetana']=port('#94786f',T(S('M150 380Q136 190 176 142Q238 92 300 142Q340 190 326 380Z',DARK,2.8)+hatch('M150 380Q136 190 176 142Q238 92 300 142Q340 190 326 380Z',(140,110,336,380),88,7,1.3,WINE,.7)+neck('#a87a5e')+robe(WINE,OCHRE)+face('#a87a5e',['wink','open'],'smirk',SAGE)+S('M182 216Q178 142 230 134Q214 176 182 216ZM230 134Q296 136 294 216Q276 160 230 134Z',DARK,2.4)+C(180,262,8,OCHRE,2.2)+C(296,262,8,OCHRE,2.2)+S('M280 140Q300 110 322 124Q334 142 312 152Q290 160 280 140Z',ROSE,2.2)))
P['voce']=port('#8f8a6e',T(S('M96 400Q110 240 160 170Q196 104 238 92Q280 104 316 170Q366 240 380 400Z',TEAL,3,((96,92,380,400),82,8))+S('M176 270Q164 160 238 126Q312 160 300 270Q290 326 238 336Q186 326 176 270Z',INK,2.8)+''.join(S(f'M{238+k*10} 226Q{238+k*24} 208 {238+k*42} 220Q{238+k*28} 234 {238+k*10} 226Z',BONE,2.2)+dot(238+k*26,221,5) for k in(-1,1))+S('M150 392Q170 340 222 336Q238 350 254 336Q306 340 326 392Z',TEAL,2.8)+C(238,350,12,OCHRE,2.4)))
for k,v in P.items():E['ui_'+k]=(svg('0 0 476 476',320,320,v),320,320)
# madeira da mesa
random.seed(8);art.rnd.seed(8)
w=F('M0 0H1600V900H0Z','#4a3227');x=0;r=random.Random(3)
while x<1600:
    q=r.randint(120,190);c=r.choice(['#4d3428','#553a2b','#452e25','#503529']);d=f'M{x} 0H{x+q}V900H{x}Z'
    w+=F(d,c)+hatch(d,(x,0,x+q,900),89,11,1.5,'#2a1b17',.8,3)+hatch(d,(x,0,x+q,900),91,30,1.2,'#77543c',.4,3)+L(f'M{x} 0V900',4.5,'#1f1412')
    for _ in range(2):
        a,b=x+q*r.uniform(.3,.7),r.uniform(60,840);w+=''.join(L(f'M{a-z} {b}a{z} {z*1.9} 0 1 0 {2*z} 0a{z} {z*1.9} 0 1 0 {-2*z} 0',1.5,'#2a1b17') for z in(6,12,19))
    x+=q
E['ui_mesa']=(svg('0 0 1600 900',1600,900,w),1600,900)
# vela (sem chama), adaga, montinho de moedas
E['ui_vela']=(svg('0 0 100 190',150,285,S('M20 176Q50 190 80 176Q78 164 68 160H32Q22 164 20 176Z',OCHRE,3,((20,160,80,186),8,6))+S('M32 40Q30 30 40 32Q50 24 60 32Q70 30 68 42L70 96Q66 110 62 98L64 164H36L34 84Q28 78 32 64Z','#e6d9bb',3,((52,34,70,164),86,5))+L('M50 34V18',3.4)),150,285)
E['ui_adaga']=(svg('0 0 120 270',180,405,G('translate(60 172) scale(.94)',sword(0,0,0,1))),180,405)
co=''.join(C(x,y,24,OCHRE,2.6,13)+L(f'M{x-24} {y}v7q24 16 48 0v-7',2.6) for x,y in((46,84),(98,88),(150,84),(72,74),(124,74),(98,62),(70,58),(128,56),(98,46),(98,38)))
E['ui_moedas']=(svg('0 0 196 116',294,174,co+C(98,38,24,'#d3ad63',2.6,13)+L('M88 38h20',2)),294,174)
with sync_playwright() as p:
    g=p.chromium.launch().new_page()
    E={k:v for k,v in E.items() if k[3:] in P}
    for n,(s,w,h) in E.items():
        g.set_viewport_size({'width':w,'height':h});g.set_content(CSS+s);im=Image.open(io.BytesIO(g.screenshot(omit_background=True))).convert('RGBA')
        a=np.asarray(im).astype(np.float32);c=a[...,:3];c=c*.76+c.mean(2,keepdims=True)*.24;c*=render.tex(h,w)[...,None]
        o=np.dstack([np.clip(c,0,255),a[...,3]]).astype(np.uint8)
        if n in('ui_mesa',) or n in ['ui_'+k for k in P]:Image.fromarray(o[...,:3]).save(f'/home/claude/arte2/ui/{n}.jpg',quality=80)
        else:Image.fromarray(o).save(f'/home/claude/arte2/ui/{n}.webp',quality=86)
