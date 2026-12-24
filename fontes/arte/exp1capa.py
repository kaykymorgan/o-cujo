import art,render,random
from art import *;from exp1 import stone
from playwright.sync_api import sync_playwright
def ghost(x,y,s,c='#d8dcd6',a=0):
    return G(f'translate({x} {y}) rotate({a}) scale({s})',S('M-44 70Q-54-10-40-40Q-26-66 0-68Q26-66 40-40Q54-10 44 70L28 52 14 74 0 54-14 74-28 52Z',c,3,((4,-60,46,64),80,8)),S('M-22-22Q-16-38-6-22Q-14 0-22-22ZM22-22Q16-38 6-22Q14 0 22-22Z',INK,1),S('M-7 8Q0 0 7 8Q0 28-7 8Z',INK,1))
def capa():
    art.rnd.seed(21);B='M0 0H559V794H0Z'
    s=F(B,'#3f4759')+G('translate(-150 -40) scale(1.8)',swirls(16,y1=240,c='#8f9aa8'))
    s+=C(280,372,176,'#c9c6a6',3.2,h=((280,196,456,548),65,9,.6))
    s+=G('translate(-96 214) scale(1.6 1.2)',cloud(268,'#7f8a99',9))
    s+=''.join(pine(x,640,h,'#3e4233') for x,h in((26,330),(88,230),(140,170),(420,180),(474,250),(534,340)))
    s+=G('translate(280 420)',goat(0,0,1.32))
    s+=S('M-10 600Q120 530 280 560T570 580V800H-10Z',OLIVE,3.2,((0,540,559,800),6,10,.7))
    s+=stone(48,652,70,122,cr=1)+stone(438,646,72,130,cr=1)+stone(150,612,44,70)+stone(362,610,46,74)
    s+=ghost(108,470,.74,a=-8)+ghost(462,452,.8,a=8)+ghost(196,540,.42)+ghost(376,536,.4)
    m=''
    m+=S('M140 800Q170 706 280 700T420 800Z',BROWN,3.4,((140,700,420,800),10,8))+S('M246 740Q242 664 250 640H312Q320 664 316 740Z',WINE,3,((246,640,316,740),82,7))+G('translate(281 606)',openhand(0,0,-3,1.02,'#b9ae98',WINE)).replace('','')
    m+=S('M196 800Q230 716 282 722T366 800Z','#5a4230',3,((196,716,366,800),12,8))+''.join(C(x,y,r,'#4a3526',2.2) for x,y,r in((232,768,9),(330,762,11),(280,752,8)))
    s+=G('translate(0 52)',m)
    return s
def tudo(s,w=559,h=794):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w*2}" height="{h*2}"><defs><filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs><g class="wrap">{s}</g></svg>'
def fim():
    art.rnd.seed(8);s=F('M0 0H559V794H0Z','#3f4759')+G('translate(-150 -40) scale(1.8)',swirls(18,y1=200,c='#8f9aa8'))+C(280,250,104,'#c9c6a6',3,h=((280,146,384,354),65,9,.6))+ghost(280,262,1.05)
    return s+S('M-10 700Q140 650 280 672T570 690V800H-10Z',OLIVE,3.2,((0,660,559,800),6,10,.7))+stone(60,728,52,84,cr=1)+stone(446,726,52,90)
if __name__=='__main__':
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':1118,'height':1588})
        for n,f in(('exp1_capa',capa),('exp1_fim',fim)):
            g.set_content('<style>body{margin:0;background:#3f4759}svg{display:block}.i{fill:none;stroke-linecap:round;stroke-linejoin:round}.wrap{filter:url(#col)}</style>'+tudo(f()));render.finish(g.screenshot(),f'img/{n}.jpg')
