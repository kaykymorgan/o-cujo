import re
s=open('duas.py').read();exec(s[:s.index("def perfil(")])
CO='M0 24Q-34 0-28-20Q-16-36 0-16Q16-36 28-20Q34 0 0 24Z'
cor=lambda x,y,k:G(f'translate({x} {y}) scale({k})',S(CO,WINE,2.6/k,((4,-30,30,20),70,6)))
moe=lambda x,y,r:C(x,y,r,OCHRE,2.6)+C(x,y,r*.62,'#d3ad63',2)
cab1=S('M178 252Q158 150 200 118Q238 92 276 118Q318 150 298 252Q296 306 312 340L276 350Q292 300 290 232Q286 172 238 160Q190 172 186 232Q184 300 200 350L164 340Q180 306 178 252Z','#7a2f2a',2.8,((162,100,314,346),84,7,.8))
cab2=S('M180 216Q172 142 238 130Q304 142 296 216Q286 176 264 170H212Q190 176 180 216Z',DARK,2.8,((180,130,296,214),82,7))+S('M186 238Q190 262 212 262Q238 250 264 262Q286 262 290 238Q296 300 264 326Q238 342 212 326Q180 300 186 238Z',DARK,2.6,((186,240,290,330),80,6))+S('M222 272Q238 266 254 272Q238 280 222 272Z','#8d6248',1.8)
def A_():
    # um rosto, duas pessoas: rachado ao meio
    art.rnd.seed(31);rx='L228 112L248 150L230 196L250 240L230 284L248 326L234 390'
    e=clip(F(IN,'#8f6a5c')+swirls(18,84,330)+G('translate(238 226) scale(1.12) translate(-238 -226)',neck(SKIN)+face(SKIN,['open','open'],'smirk',OLIVE,brow=3)+cab1+robe(OLIVE,OCHRE)),'M40 40H238'+rx+'V400H40Z')
    d=clip(F(IN,'#5b7684')+swirls(18,84,330)+G('translate(238 226) scale(1.12) translate(-238 -226)',neck('#8d6248')+robe(PLUM,BONE)+face('#8d6248','open','frown',OCHRE,brow=5)+cab2),'M440 40H238'+rx+'V400H440Z')
    r=L('M238 60'+rx,7,BONE)+L('M234 60'+rx.replace('L228','L224'),2.4)+L('M242 60'+rx.replace('L228','L232'),2.4)
    return e+d+r,cor(112,120,.86)+moe(364,120,22)
def B_():
    # duas mãos disputando a mesma coroa
    art.rnd.seed(33);b=F('M40 40H238V400H40Z','#8f6a5c')+F('M238 40H440V400H238Z','#5b7684')+swirls(20,84,330)+rays(238,196,104,146,30)
    cr=G('translate(238 246) scale(2.15 1.9)',crown(0,0,1))
    mg=lambda c:S('M-27 60L-34 270H40L30 60Z',c,2.8,((-30,70,40,260),80,8))
    m=G('translate(122 226) rotate(62)',mg(OLIVE)+grip(0,0,-1,SKIN,OLIVE,1.08))+G('translate(354 226) rotate(-62)',mg(PLUM)+grip(0,0,1,'#8d6248',PLUM,1.08))
    return b,cr+m+cor(238,104,.72)+moe(206,332,18)+moe(270,332,18)+moe(238,322,18)
def C2():
    # quem vence na frente, coroado; o rival espia por trás do ombro
    art.rnd.seed(35);b=bg('#8a8a66',cloud(236,seed=3),ground(350))
    t=G('translate(196 24) scale(.66)',S('M178 252Q158 150 200 118Q238 92 276 118Q318 150 298 252Q300 320 318 392H158Q176 320 178 252Z',DARK,3,((162,100,314,392),84,7,.8))+neck('#8fa06c',300,False)+robe('#3f4a3c',OCHRE)+face('#9aa878','open','frown',OCHRE,brow=7)+S('M182 214Q184 140 238 130Q292 140 294 214Q276 168 238 160Q200 168 182 214Z',DARK,2.6))
    f=G('translate(-52 16)',neck(SKIN)+robe(WINE,OCHRE)+face(SKIN,'closed','smirk',OLIVE)+S('M182 200Q176 150 238 142Q300 150 294 200Q280 172 238 170Q196 172 182 200Z','#c39a4e',2.6,((182,142,294,200),80,6))+G('translate(238 160) scale(.92)',crown(0,0,1)))
    return b+inside(t),f+G('translate(98 330) rotate(8)',openhand(0,0,0,.74,SKIN,WINE,1))+cor(96,232,.74)+moe(140,262,15)
IT=[('A',A_),('B',B_)]
OUT='/home/claude/arte2/novas/'
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':714,'height':999});z=Image.new('RGB',(2*724-10,700),'#1b1418')
    for i,(n,f) in enumerate(IT):
        art.A['rivalidade']=f();g.set_content(f'<style>body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg('rivalidade','#a9a57c'))
        render.finish(g.screenshot(),OUT+'riv'+n+'g.jpg');m=Image.open(OUT+'riv'+n+'g.jpg');m.resize((476,666),Image.LANCZOS).save(OUT+'riv'+n+'.jpg',quality=88);z.paste(m.crop((0,0,714,700)),(i*724,0))
    z.save('/tmp/A.png')
