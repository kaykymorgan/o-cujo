import art,sys
from art import *
heart=art.heart
GZ='#9aa878'
def stone(x,y,w,h,f='#8f9490',cr=0):
    d=f'M{x} {y}V{y-h+w/2}Q{x} {y-h} {x+w/2} {y-h}T{x+w} {y-h+w/2}V{y}Z'
    return S(d,f,2.6,((x,y-h,x+w,y),70,7))+(L(f'M{x+w/2} {y-h+w*.35}v{w*.5}M{x+w*.3} {y-h+w*.52}h{w*.4}',3) if cr else '')
def zum():
    sk=GZ
    fg=neck(sk)+S('M112 392Q118 338 168 322L190 314Q238 350 286 314L308 322Q358 338 364 392Z',BROWN,3,((112,316,364,392),80,7))+S('M206 330L238 392 262 336 238 352Z',BONE,2.4)
    fg+=face(sk,'open','frown',WINE,s=1.12,cy=218,brow=4)
    fg+=S('M178 168Q182 104 238 100Q296 104 300 168L282 158 268 170 250 156 234 170 214 156 200 170Z',ROSE,2.8,((180,104,300,168),30,6))+L('M196 150Q190 124 214 124Q218 108 238 114Q262 102 268 124Q290 124 284 148M214 124Q222 134 214 146M238 114V148M268 124Q256 134 264 148',2.2)
    fg+=L('M262 236l22 26M264 248l10-8M271 256l10-8M190 250q10 8 20 4',2.4,WINE)+S('M218 262h40v10q-4 8-10 0q-4 14-10 2q-6 8-10 0q-6 6-10-2Z',DARK,2)+S('M224 262l3 8 4-8ZM240 262l3 8 4-8Z',BONE,1.4)
    fg+=openhand(108,250,-10,.98,sk,BROWN)+openhand(368,250,10,.98,sk,BROWN,-1)
    fg+=drops([(100,150),(376,160),(262,290)],'#7c9a4a')
    return bg('#5f6b66',moon(330,122,34,'#c9c89a'),cloud(262,'#8d968c',9),stone(74,350,46,96,cr=1),stone(356,352,46,84),ground(346),c='#97a39a'),fg
def cov():
    sk='#b98a72'
    fg=neck(sk)+S('M98 392Q104 334 160 318L196 308Q238 344 280 308L316 318Q372 334 378 392Z',DARK,3)+hatch('M98 392Q104 334 160 318L196 308Q238 344 280 308L316 318Q372 334 378 392Z',(98,308,378,392),80,8,1.3,SLATE,.6)+face(sk,('wink','open'),'smirk',OLIVE,brow=4)
    fg+=S('M188 238Q190 290 214 308Q238 330 262 308Q286 290 288 238Q280 262 260 258Q238 250 216 258Q196 262 188 238Z','#8b6b4d',2.8,((188,240,288,320),85,5))+L('M222 270Q240 278 258 266',3)
    fg+=S('M176 156L184 78Q238 60 292 78L300 156Z',DARK,3)+hatch('M176 156L184 78Q238 60 292 78L300 156Z',(176,64,300,156),85,7,1.3,SLATE,.6)+S('M174 132Q238 150 302 132L304 156Q238 174 172 156Z',WINE,2.4)+S('M108 166Q170 142 238 156Q306 142 368 166Q306 194 238 182Q170 194 108 166Z',DARK,3)
    # lanterna
    fg+=L('M100 214Q100 176 116 176T132 214',4)+S('M84 214H148L142 226H90Z',OCHRE,2.6)+S('M90 226H142V292H90Z','#e2c878',2.8)+flame(116,288,.5)+L('M90 226V292M142 226V292M116 226V236',3)+S('M84 292H148V304H84Z',OCHRE,2.6)+rays(116,258,46,66,14,1.6)+grip(116,196,1,sk,DARK,.0001)
    # carta oferecida e pata do Cujo
    fg+=pcard(350,262,14,.98,m=goat(0,8,.2),f=WINE)+S('M424 214Q392 214 372 236L356 232Q350 240 360 246L352 252Q352 262 364 260L362 268Q368 276 378 268Q396 276 424 270Z',DARK,2.8)+S('M360 236l-16-6 10 12ZM356 250l-18 2 14 8ZM364 264l-14 10 18-2Z',BONE,2)
    fg+=grip(336,340,-1,sk,DARK,.66)
    return bg('#7d8794',cloud(240,'#b8bcc0',5),stone(70,346,44,74,cr=1),pines([(396,170)]),ground(342)),fg
def pol():
    g='M160 330Q128 250 158 170Q178 104 238 100Q298 104 318 170Q348 250 316 330Q300 372 262 356Q226 340 220 372Q196 392 172 376Q200 366 160 330Z'
    fg=S(g,'#a9c3c4',3,[((160,110,250,360),100,9,.5),((250,110,340,350),78,7)])
    for k in(-1,1):fg+=S(f'M{238+k*12} 196Q{238+k*22} 160 {238+k*48} 176Q{238+k*56} 204 {238+k*34} 216Q{238+k*16} 214 {238+k*12} 196Z',INK,2.4)+dot(238+k*32,196,6,'#d8553a')+L(f'M{238+k*12} 160L{238+k*52} 150',4)
    fg+=S('M206 246Q238 222 270 246Q282 306 238 314Q194 306 206 246Z',INK,2.8)+S('M212 246l8 16 9-20 9 18 9-18 9 20 8-16Q238 226 212 246Z',BONE,2)+S('M218 296Q238 280 258 296Q252 310 238 311Q224 310 218 296Z',ROSE,2)
    fg+=L('M176 118Q160 92 176 72M214 98Q206 74 222 54M264 98Q272 72 258 52M302 118Q320 94 304 70',4,INK)
    for k in(-1,1):fg+=S(f'M{238+k*78} 236Q{238+k*122} 214 {238+k*126} 176Q{238+k*136} 168 {238+k*138} 184Q{238+k*150} 176 {238+k*148} 192Q{238+k*158} 192 {238+k*150} 206Q{238+k*132} 262 {238+k*80} 276Z','#a9c3c4',2.8)
    # cadeira
    fg+=G('translate(108 306) rotate(-28)',S('M-22-52H-14V34H-22ZM14 0H22V34H14Z',BROWN,2.4),S('M-22-46H-14V-6H-22ZM-24-6H24V6H-24Z',BROWN,2.6),S('M-34-54H-24V6H-34Z',BROWN,2.4),L('M-24-40h4M-24-24h4',2))
    # castiçal, moedas, cartas
    fg+=G('translate(374 300) rotate(24)',S('M-6-20H6V20H-6Z',OCHRE,2.4),S('M-20 20H20V30H-20Z',OCHRE,2.6),S('M-14-26H14V-18H-14Z',OCHRE,2.4),S('M-7-60H7V-26H-7Z',BONE,2.4),flame(0,-60,.36))
    fg+=pcard(98,120,-24,.6,f=WINE)+pcard(378,110,20,.6)
    for x,y in((150,82),(330,76),(396,220),(82,214),(342,358),(140,370)):fg+=C(x,y,13,OCHRE,2.4)+C(x,y,7,'#d9b562',1.4)
    fg+=L('M70 160q14-12 28-4M378 160q14-8 26 2M330 330q16-4 24 8M70 250q10-8 20-4',2)
    return bg('#54485c',S('M60 60H416V84H60Z',BROWN,2.4),S('M60 332H416V380H60Z',BROWN,2.6,((60,332,416,380),0,9)),sw=14,c='#9d90a6'),fg
def tab():
    fg=S('M92 156Q238 128 384 156L400 350Q238 372 76 350Z',TAN,3.2,((92,140,400,366),4,9,.55))+L('M104 168Q238 142 372 168L386 338Q238 358 90 338Z',2)
    fg+=C(134,196,17,OCHRE,2.4)+rays(134,196,20,30,12,1.8)+S('M336 180Q360 186 354 206Q346 222 326 214Q346 206 336 180Z',BONE,2.4)
    f='<g font-family="Grenze Gotisch" font-weight="700" fill="#1d1916" text-anchor="middle">'
    for r,(w,y0) in enumerate((('ABCDEFGHIJKLM',236),('NOPQRSTUVWXYZ',274))):
        for i,c in enumerate(w):
            t=(i-6)/6;f+=f'<text x="{238+t*124:.0f}" y="{y0+t*t*16-6:.0f}" font-size="25" transform="rotate({t*12:.0f} {238+t*124:.0f} {y0+t*t*16:.0f})">{c}</text>'
    fg+=f+'<text x="196" y="192" font-size="26">SIM</text><text x="282" y="192" font-size="26">NAO</text></g>'
    fg+=S('M238 204Q286 232 278 288Q238 316 198 288Q190 232 238 204Z','#8a5a3c',3,((198,206,280,306),80,7))+C(238,254,20,BONE,2.8)+S('M220 254Q238 236 256 254Q238 270 220 254Z',BONE,1.8)+dot(238,254,7,WINE)+dot(238,254,3)
    fg+=G('translate(170 340) rotate(38)',openhand(0,0,0,.72,SKIN,PLUM,-1))+G('translate(306 340) rotate(-38)',openhand(0,0,0,.72,'#a97d66',TEAL))
    fg+=S('M80 142V104H98V142Z',BONE,2.4)+flame(89,106,.42)+S('M378 142V104H396V142Z',BONE,2.4)+flame(387,106,.42)
    return bg('#4b4257',sw=20,c='#9d90a6'),fg
def sin():
    fg=S('M84 74H392V98H84Z',BROWN,3,((84,74,392,98),0,8))+S('M104 98H122V376H104ZM354 98H372V376H354Z',BROWN,2.8,((104,98,372,376),88,7))
    b='M-16-92Q-60-84-64-30Q-68 30-96 58H96Q68 30 64-30Q60-84 16-92Z'
    fg+=G('translate(238 206) rotate(13)',S('M-10-116H10V-88H-10Z',DARK,2.6),L('M-14-112h28',4),C(4,82,16,DARK,2.8),L('M2 40V70',5),S(b,OCHRE,3.2,[((-96,-90,-30,58),80,7),((30,-90,96,58),100,6)]),S('M-98 58H98V72H-98Z',OCHRE,2.8),L('M-62-30Q0-18 62-30M-66 6Q0 20 66 6',2.2),goat(0,0,.3),L('M40-60l-10 20 12 10-8 22',2.6))
    fg+=L('M108 200q-22 22-14 54M88 190q-30 34-18 76M372 190q22 22 14 54M394 180q28 34 16 76',3.2)
    fg+=''.join(S(f'M{x} {y}q10-14 18 0q10-14 18 0q-12-4-18 6q-8-10-18-6Z',INK,1.6) for x,y in((140,132),(300,116),(322,140)))
    return bg('#7f6f78',moon(150,140,34,'#d9c7a0'),cloud(268,'#a99aa2',12),stone(150,352,40,66,cr=1),stone(290,354,44,58),ground(346)),fg
def ent():
    fg=S('M196 354Q190 260 204 206L272 206Q286 260 280 354Z',WINE,3,((196,206,280,354),82,7))+S('M198 214Q238 204 278 214V234Q238 224 198 234Z',OCHRE,2.6)
    fg+=G('translate(238 168)',openhand(0,0,-4,1.24,'#b9ae98',WINE)).replace('','')
    fg+=S('M88 392Q104 344 160 346Q190 318 226 338Q262 318 292 340Q344 330 390 392Z',BROWN,3.2,((88,326,390,392),20,7))+''.join(C(x,y,r,'#5a4230',2.2) for x,y,r in((140,356,9),(186,350,7),(300,352,10),(346,366,8),(238,362,8),(112,378,7)))
    fg+=S('M324 384V284L352 262 380 284V384Z','#a3a7a5',3,((324,262,380,384),76,7))+L('M352 282V326M336 298H368',4)
    fg+=G('translate(110 330) rotate(-24)',S('M-5-150H5V0H-5Z',BROWN,2.6),S('M-22 0H22V44Q22 74 0 80Q-22 74-22 44Z','#a3a7a5',2.8,((0,0,22,80),80,6)),S('M-18-160H18V-148H-18Z',BROWN,2.4))
    return bg('#4f5a6b',moon(324,128,38),cloud(250,'#7f8a99',6),pines([(84,150),(392,130)]),ground(340),c='#8f9aa8'),fg
def velo():
    fg=S('M150 176L196 128H280L326 176 296 392H180Z',BROWN,3.2,((150,128,326,392),86,7))+S('M164 180L202 142H274L312 180 286 392H190Z',PLUM,2.8,((164,142,312,392),70,8,.5))
    fg+=skull(238,206,.76)+S('M184 392Q180 292 206 276L238 266 270 276Q296 292 292 392Z',DARK,2.8,((184,266,292,392),84,7))+S('M222 270L238 262 254 270 246 300H230Z',BONE,2.2)+S('M238 272l-12-6v12ZM238 272l12-6v12Z',WINE,2)+pcard(220,322,-16,.62)+pcard(256,322,16,.62,f=ROSE)+S('M206 344Q222 326 240 340Q258 326 272 346Q256 360 240 352Q222 360 206 344Z','#ddd2b8',2.4)+L('M218 340v12M228 336v14M250 336v14M262 342v10',1.6)
    for x,h in((92,120),(128,84),(350,84),(386,120)):fg+=S(f'M{x-11} 376V{376-h}Q{x} {370-h} {x+11} {376-h}V376Z',BONE,2.6,((x,376-h,x+11,376),84,6))+S(f'M{x-11} {382-h}q4 16 8 4q3 12 7 0Z',BONE,1.6)+flame(x,376-h,.5)
    for x,y,c in((160,126,ROSE),(316,126,ROSE),(238,112,WINE),(200,112,WINE),(276,112,ROSE)):fg+=G(f'translate({x} {y})',''.join(G(f'rotate({i*72})',S('M0 0Q-12-10 0-22Q12-10 0 0Z',c,2)) for i in range(5)),C(0,0,5,OCHRE,1.6))
    return bg('#5e5061',S('M60 60H128Q108 210 92 250Q80 240 60 252ZM416 60H348Q368 210 384 250Q396 240 416 252Z','#3b2f3e',2.8,((60,60,416,252),86,8)),S('M60 350H416V380H60Z',BROWN,2.6,((60,350,416,380),0,8)),sw=8,c='#9d90a6'),fg
def lut():
    v='M96 392Q104 290 150 220Q160 100 238 88Q316 100 326 220Q372 290 380 392Z'
    fg=S(v,DARK,3)+hatch(v,(96,88,380,392),80,8,1.3,SLATE,.6)+neck('#cdb7a4',300,False)+S('M168 392L196 322Q238 362 280 322L308 392Z',DARK,2.8)+face('#cdb7a4','closed','frown')
    vl='M172 214Q176 126 238 120Q300 126 304 214L300 300Q238 324 176 300Z'
    i=nid();fg+=f'<clipPath id="{i}"><path d="{vl}"/></clipPath><g clip-path="url(#{i})" opacity=".75">'+L(''.join(f'M{x} 110l120 220M{x+120} 110l-120 220' for x in range(60,320,15)),1)+'</g>'+L(vl,2.6)
    fg+=S('M204 224q-7 12 0 16q7-4 0-16ZM214 246q-6 10 0 14q6-4 0-14Z','#8fb3bd',1.8)+S('M170 150Q178 104 238 98Q298 104 306 150Q238 126 170 150Z',INK,2.8)
    fg+=L('M238 384V322M238 356l-18-10M238 346l16-10',4,OLIVE)+G('translate(238 312)',''.join(G(f'rotate({a})',S('M0 4Q-15-12 0-30Q15-12 0 4Z',WINE,2.4)) for a in(-70,70,-35,35,0)))
    fg+=S('M178 392Q186 350 226 352L244 366 236 382 200 392ZM298 392Q290 350 250 352L232 366 240 382 276 392Z','#2a2426',2.8)
    return bg('#8d98a3',''.join(L(f'M{rnd.uniform(74,402):.0f} {rnd.uniform(80,300):.0f}l-7 24',1.6) for _ in range(70)),cloud(262,'#b3bac0',15),stone(72,350,44,82,cr=1),stone(360,350,44,70,cr=1),ground(344),sw=6),fg
def alm():
    def card(k):
        m=S('M-38-56H38V56H-38Z',PLUM,2.4)+skull(0,2,.62)+S('M-24-50Q-20-72 0-54Q20-72 24-50Q0-38-24-50Z',ROSE,2)
        return G(f'translate({238+k*66} 226) rotate({k*11})',S('M-54-84H54V84H-54Z',BONE,3.2),L('M-46-76H46V76H-46Z',1.6),m,L('M-30 66H30',3))
    fg=rays(238,196,130,176,34,1.8)+card(-1)+card(1)+heart(238,110,1.1)
    fg+=L('M184 144Q210 120 238 124Q266 120 292 144',3,WINE)
    for k in(-1,1):fg+=G(f'translate({238+k*104} 356) rotate({k*-16})',openhand(0,0,0,.9,SKIN if k<0 else '#ddd2b8',TEAL if k<0 else DARK,k))
    return bg('#8a6f7a',cloud(284,'#b59fa8',4),sw=14),fg
def con():
    sk='#b98a72'
    fg=neck(sk,292,False)+S('M150 392Q150 340 190 320L212 312Q238 332 264 312L286 320Q326 340 326 392Z',BONE,3,((150,312,326,392),82,7))+face(sk,'open','frown',TEAL,brow=-10,cy=214,s=.98)+S('M182 190Q180 128 238 122Q296 128 294 190Q284 160 262 166Q250 148 232 164Q212 150 204 170Q190 166 182 190Z',BROWN,2.8,((182,122,294,190),70,6))
    fg+=S('M176 170q-9 14 0 19q9-5 0-19ZM304 176q-8 13 0 17q8-4 0-17Z','#8fb3bd',2)
    G2='#dfe0d6'
    fg+=pointh(96,130,20,.8,1,WINE)+pointh(380,130,160,.8,-1,TEAL,'#a97d66')+pointh(86,238,0,.8,1,OLIVE,'#a97d66')+pointh(390,238,180,.8,-1,G2,G2)+pointh(98,338,-22,.8,1,DARK,GZ)+pointh(378,338,202,.8,-1,PLUM)
    return bg('#a88f74',sw=20),fg
def emb():
    fg=S('M146 392Q150 326 196 312L238 304 280 312Q326 326 330 392Z',TEAL,3,((146,304,330,392),84,7))+S('M212 316V270H264V316Q238 330 212 316Z',SKIN,2.6)+S('M184 226Q176 136 238 130Q300 136 292 226Q290 292 238 298Q186 292 184 226Z',OCHRE,3,((186,132,292,296),86,6))+S('M174 176Q238 150 302 176Q318 188 300 196Q238 178 176 196Q158 188 174 176Z',WINE,2.8)+S('M190 172Q194 118 238 112Q282 118 286 172Q238 152 190 172Z',WINE,2.8,((190,112,286,172),82,6))+S('M282 150Q312 100 352 84Q344 128 294 166Z',ROSE,2.4)
    d=lambda:S('M-9-96L0-122 9-96V0H-9Z','#c3c8c6',2.8,((0,-116,9,0),80,6))+S('M-28 0Q0-8 28 0V10Q0 4-28 10Z',OCHRE,2.6)+S('M-7 10H7V46H-7Z',WINE,2.4)
    fg+=G('translate(120 300) rotate(48)',d(),grip(0,30,1,SKIN,DARK,.62))+G('translate(356 300) rotate(-48)',d(),grip(0,30,-1,'#a97d66',PLUM,.62))
    for x,y in((104,150),(372,146),(92,206),(388,210)):fg+=S(f'M{x-17} {y}Q{x-9} {y-10} {x-3} {y}Q{x-9} {y+6} {x-17} {y}ZM{x+3} {y}Q{x+9} {y-10} {x+17} {y}Q{x+9} {y+6} {x+3} {y}Z','#e3b845',2)+dot(x-9,y-1,2.6)+dot(x+9,y-1,2.6)
    return bg('#39443f',moon(238,116,60,'#a9ae92'),pines([(84,250),(130,210),(346,210),(394,256),(110,150),(372,150)]),ground(344,'#3f3f2a'),sw=8,c='#7f8c84'),fg
def sacri():
    mit=lambda:S('M-20 14Q-26-16 0-40Q26-16 20 14Q0 22-20 14Z',BONE,2.2)+S('M-4-34L0-40 4-34V16H-4Z',OCHRE,1.6)+S('M-20 8Q0 16 20 8V18Q0 26-20 18Z',OCHRE,2)+C(0,-8,5,WINE,1.6)
    h='M84 392Q96 250 154 172Q186 80 238 54Q290 80 322 172Q380 250 392 392Z'
    fg=S(h,WINE,3,((84,54,392,392),82,8))+S('M176 262Q166 150 238 112Q310 150 300 262Q286 318 238 326Q190 318 176 262Z',INK,2.8)+face('#b98a72','open','smirk',OCHRE,brow=7,s=.86,cy=224)
    fg+=L('M238 326V392',3)+pcard(184,322,-14,1,m=mit())+pcard(292,322,14,1,m=mit())
    for k in(-1,1):fg+=S(f'M{238+k*150} 392Q{238+k*138} 338 {238+k*96} 338L{238+k*76} 352V392Z',WINE,2.8)+''.join(S(f'M{238+k*98} {332+i*13}h{-k*30}q{-k*9} 6 0 12h{k*30}q{k*8}-6 0-12Z','#b98a72',2.2) for i in range(4))
    for x in(104,372):fg+=S(f'M{x-13} 214V124H{x+13}V214Z',BONE,2.6,((x,124,x+13,214),84,6))+S(f'M{x-13} 136q5 22 10 4q4 14 8 0Z',BONE,1.6)+flame(x,124,.55)+S(f'M{x-24} 214H{x+24}V226H{x-24}ZM{x-5} 226H{x+5}V392H{x-5}Z',OCHRE,2.6)
    return bg('#4a3c4a',sw=14,c='#9d90a6'),fg
NEW=dict(zumbi=(zum,ROSE),coveiro=(cov,ROSE),poltergeist=(pol,ROSE),tabua=(tab,TAN),sino=(sin,TAN),enterrado=(ent,TAN),velorio=(velo,TAN),luto=(lut,'#9fadb8'),almas=(alm,'#9fadb8'),condenacao=(con,'#9fadb8'),emboscada=(emb,'#9fadb8'),sacrilegio=(sacri,'#a9a57c'))
if __name__=='__main__':
    import render;from playwright.sync_api import sync_playwright;from PIL import Image;import base64
    ft=base64.b64encode(open('node_modules/@fontsource/grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff2','rb').read()).decode()
    nm=sys.argv[1:] or list(NEW)
    with sync_playwright() as p:
        g=p.chromium.launch().new_page(viewport={'width':714,'height':999})
        for n in nm:
            f,r=NEW[n];art.rnd.seed(hash(n)%1 or sum(map(ord,n)));art.A[n]=f()
            g.set_content(f'<style>@font-face{{font-family:"Grenze Gotisch";font-weight:700;src:url(data:font/woff2;base64,{ft})}}body{{margin:0;background:{art.PAPER}}}svg{{display:block}}.i{{fill:none;stroke-linecap:round;stroke-linejoin:round}}.wrap{{filter:url(#col)}}</style>'+art.svg(n,r));g.evaluate('document.fonts.ready')
            render.finish(g.screenshot(),f'img/{n}.jpg')
    c=min(4,len(nm));D=Image.new('RGB',(c*470,-(-len(nm)//c)*430))
    for i,n in enumerate(nm):D.paste(Image.open(f'img/{n}.jpg').crop((20,0,694,660)).resize((466,456)).crop((0,0,466,426)),(i%c*470,i//c*430))
    D.save('/tmp/A.png')
