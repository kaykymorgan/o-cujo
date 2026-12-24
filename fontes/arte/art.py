import random,math
INK='#1d1916'
PAPER='#e9e0cd'
ROSE,SLATE,OLIVE,SAGE,OCHRE,TAN,TEAL,SKIN,CLOUD,WINE,PLUM,BONE,DARK,BROWN='#cf8f92','#8b9bb0','#5d5836','#93b392','#c39a4e','#bda27a','#3f6473','#b98a72','#ddd5d3','#94372f','#6d5267','#e3d8bf','#2f2a2b','#6f5138'
rnd=random.Random(7)
_n=[0]
def nid():
    _n[0]+=1;return f'c{_n[0]}'
def G(t,*s):return f'<g transform="{t}">{"".join(s)}</g>'
def F(d,f):return f'<path class="f" d="{d}" fill="{f}"/>'
def L(d,w=2.6,c=INK):return f'<path class="i" d="{d}" stroke="{c}" stroke-width="{w}"/>'
def hatch(d,box,ang=20,gap=7,w=1.3,c=INK,dens=.8,curve=6):
    """linhas de gravura recortadas pela forma d; box=(x0,y0,x1,y1)"""
    i=nid();x0,y0,x1,y1=box;out=[];cx,cy=(x0+x1)/2,(y0+y1)/2;R=math.hypot(x1-x0,y1-y0)/2
    a=math.radians(ang);ux,uy=math.cos(a),math.sin(a);t=-R
    while t<R:
        s=-R
        while s<R:
            ln=rnd.uniform(18,46)
            if rnd.random()<dens:
                px,py=cx+ux*s-uy*t,cy+uy*s+ux*t
                if x0-4<=px<=x1+4 and y0-4<=py<=y1+4:
                    k=curve
                    out.append(f'M{px:.1f} {py:.1f}q{ux*ln/2-uy*-k:.1f} {uy*ln/2+ux*-k:.1f} {ux*ln:.1f} {uy*ln:.1f}')
            s+=ln+rnd.uniform(4,12)
        t+=gap*rnd.uniform(.8,1.2)
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g clip-path="url(#{i})"><path class="i" d="{"".join(out)}" stroke="{c}" stroke-width="{w}"/></g>'
def S(d,f,w=2.8,h=None):
    """forma: cor, hachura opcional h=(box,ang,gap[,dens]), contorno"""
    s=F(d,f)
    if h:
        for k in (h if isinstance(h,list) else [h]):s+=hatch(d,k[0],k[1],k[2],dens=k[3] if len(k)>3 else .8)
    return s+L(d,w)
def C(x,y,r,f,w=2.6,ry=None,h=None):
    ry=ry or r;return S(f'M{x-r} {y}a{r} {ry} 0 1 0 {2*r} 0a{r} {ry} 0 1 0 {-2*r} 0Z',f,w,h)
def dot(x,y,r,c=INK):return f'<circle class="f" cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'

# ---- fundos, dentro de 68..408 x 74..372
IN='M68 74H408V372H68Z'
def swirls(n=16,y0=84,y1=230,c=INK):
    s=''
    for _ in range(n):
        x,y=rnd.uniform(78,398),rnd.uniform(y0,y1);a=rnd.uniform(0,360)
        for k in range(5):
            r=7+k*5;b=math.radians(a+rnd.uniform(-10,10));e=b+rnd.uniform(.7,1.3)
            s+=f'M{x+r*math.cos(b):.1f} {y+r*math.sin(b):.1f}A{r} {r} 0 0 1 {x+r*math.cos(e):.1f} {y+r*math.sin(e):.1f}'
    return L(s,1.1,c)
def cloud(y,f=CLOUD,seed=1):
    r=random.Random(seed);x=60;d=f'M60 372V{y}'
    while x<416:
        w=r.uniform(26,52);h=r.uniform(14,30);d+=f'q{w/2:.0f} {-h*1.5:.0f} {w:.0f} {r.uniform(-8,8):.0f}';x+=w
    return S(d+'V372Z',f,2.4,((60,y-10,416,y+90),-35,8,.5))
def pine(x,y,h,f=OLIVE):
    w=h*.36;d=f'M{x} {y-h}'
    pts=[];n=6
    for k in range(1,n+1):pts.append((x+w*k/n*.62+rnd.uniform(-2,2),y-h+h*k/n-6));pts.append((x+w*k/n+rnd.uniform(-3,3),y-h+h*k/n))
    d+=''.join(f'L{a:.0f} {b:.0f}' for a,b in pts)
    pts=[(2*x-a,b) for a,b in pts][::-1];d+=''.join(f'L{a:.0f} {b:.0f}' for a,b in pts)+'Z'
    return S(d,f,2.2,((x-w,y-h,x+w,y),8,9,.75))
def pines(xs,y=356):return ''.join(pine(x,y,h) for x,h in xs)
def ground(y,f=OLIVE):return S(f'M60 {y}Q150 {y-12} 240 {y}T416 {y-4}V380H60Z',f,2.4,((60,y,416,376),4,8,.6))
def hills(y,f=SAGE):return S(f'M60 {y+20}Q120 {y-40} 190 {y+10}Q260 {y-50} 330 {y+4}Q380 {y-24} 416 {y+6}V380H60Z',f,2.4,((60,y-40,416,y+70),30,9,.6))
def town(y,f=PLUM):
    d=f'M60 {y}V{y-46}h22v-20l14-22 14 22v34h24v-52l11-26 11 26v52h30v-20h26v20h30v-66l13-30 13 30v50h26v-30h24v-22l12-18 12 18v80V380H60Z'
    return S(d,f,2.2,((60,y-120,416,y+20),0,8,.6))
def moon(x,y,r,f=BONE):return C(x,y,r,f,2.6,h=((x,y-r,x+r,y+r),60,6))
def bg(sky=SLATE,*s,sw=16,c=INK):return F(IN,sky)+swirls(sw,c=c)+''.join(s)
FOREST=lambda:cloud(236,seed=3)+pines([(92,150),(138,118),(338,122),(390,160)])+ground(348)

# ---- figura humana, frente
def neck(sk,y=300,largo=True):
    """pescoço que nasce dentro da roupa: desenhar ANTES da roupa. largo: ombros atrás da gola"""
    if largo:d=f'M207 {y-40}Q211 {y-14} 208 {y+2}Q204 {y+14} 182 {y+20}Q164 {y+26} 156 {y+46}V{y+92}H320V{y+46}Q312 {y+26} 294 {y+20}Q272 {y+14} 268 {y+2}Q265 {y-14} 269 {y-40}Z'
    else:d=f'M207 {y-40}Q211 {y-14} 208 {y+4}Q206 {y+18} 200 {y+28}V{y+92}H276V{y+28}Q270 {y+18} 268 {y+4}Q265 {y-14} 269 {y-40}Z'
    # sombra do queixo, tendões e clavículas
    return S(d,sk,2.6,[((206,y-16,270,y+14),14,5),((240,y+6,300,y+60),70,9,.5)])+L(f'M221 {y+8}Q226 {y+24} 234 {y+32}M255 {y+8}Q250 {y+24} 242 {y+32}M206 {y+36}Q220 {y+30} 231 {y+36}M270 {y+36}Q256 {y+30} 245 {y+36}',1.9)
def face(sk=SKIN,eyes='closed',mouth='calm',iris=TEAL,cx=238,cy=228,s=1,ears=True,brow=0):
    d='M-54-44C-58 6-44 44-14 68Q0 77 14 68C44 44 58 6 54-44C50-96-50-96-54-44Z'
    a=''
    if ears:a+=S('M-52-18Q-70-30-68-8Q-64 16-48 14ZM52-18Q70-30 68-8Q64 16 48 14Z',sk,2.4)
    a+=F(d,sk)+hatch(d,(30,-40,58,50),70,6,dens=.8)+hatch(d,(-18,54,30,76),0,5)+L(d,2.8)
    a+=L('M-5-20C-6-2-12 12-13 19Q-6 26 2 23M8 21Q13 20 12 14',2)
    for k in(-1,1):
        e=eyes if isinstance(eyes,str) else eyes[(k+1)//2]
        if e=='closed':a+=L(f'M{k*11}-10Q{k*24} 0 {k*38}-11M{k*18}-5l{-k*1} 5M{k*25}-4l{k*1} 6M{k*32}-6l{k*3} 5',2.4)
        elif e=='wink':a+=L(f'M{k*10}-6Q{k*24}-16 {k*38}-7M{k*38}-7l{k*6}-5M{k*38}-6l{k*7} 1',2.8)
        else:
            a+=S(f'M{k*9}-8Q{k*22}-22 {k*39}-12Q{k*26}-1 {k*9}-8Z',BONE,2.4)+dot(k*24,-11,6,iris)+dot(k*24,-11,2.8)+L(f'M{k*14} 3Q{k*24} 7 {k*34} 1',1.2)
        a+=L(f'M{k*9} {-25+brow}Q{k*24} {-36-brow*.4} {k*43} {-27-brow*.6}',3.2)
    M={'calm':'M-13 41Q-6 37 0 39Q6 37 13 41M-8 47Q0 51 8 47','smirk':'M-14 42Q2 47 20 35M20 35l4-4M-5 50Q3 53 10 48','frown':'M-15 46Q0 36 15 46M-7 51H7','fang':'M-18 38Q0 46 18 38'}[mouth]
    a+=L(M,2.4)
    if mouth=='fang':a+=S('M-12 41l4 13 5-11ZM12 41l-4 13-5-11Z',BONE,1.8)+L('M9 54q-4 10 0 14',3,WINE)
    return G(f'translate({cx} {cy}) scale({s})',a)
def robe(f,trim=OCHRE,v=True):
    d='M86 392Q88 344 136 330L190 316Q238 366 286 316L340 330Q388 344 390 392Z'
    a=S(d,f,3,[((86,330,150,392),75,8),((320,330,390,392),105,8)])
    if v:a+=S('M190 316Q238 366 286 316L298 322Q238 390 178 322Z',trim,2.4)+L('M196 330l6-7M214 344l6-8M238 350v-9M262 344l-6-8M280 330l-6-7',1.8)
    return a

# ---- o Cujo: bode preto de frente
def goat(cx=238,cy=236,s=1,eyes='open',f=DARK,horn=TAN):
    a=''
    for k in(-1,1):
        h=f'M{k*16}-58C{k*34}-116 {k*96}-122 {k*104}-196C{k*122}-128 {k*92}-66 {k*46}-44Z'
        a+=S(h,horn,2.8)+L(''.join(f'M{k*x1} {y1}Q{k*(x1+x2)/2} {y1-3} {k*x2} {y2}' for x1,y1,x2,y2 in((32,-78,52,-52),(46,-90,68,-64),(60,-100,82,-80),(74,-114,94,-98),(85,-130,103,-118),(94,-150,109,-142),(100,-168,109,-162))),1.8)
        a+=S(f'M{k*44}-36Q{k*88}-52 {k*108}-18Q{k*82}-2 {k*48}-12Z',f,2.6)+F(f'M{k*56}-28Q{k*82}-36 {k*94}-19Q{k*76}-12 {k*56}-18Z',ROSE)
    d='M-48-52Q0-82 48-52Q58-14 40 24L30 66Q22 92 0 96Q-22 92-30 66L-40 24Q-58-14-48-52Z'
    a+=S('M-20 84Q-16 124 0 146Q16 124 20 84Z',f,2.4)+L('M-8 96Q-8 120-1 136M8 96Q8 116 2 130',1.4,TAN)
    a+=F(d,f)+hatch(d,(-54,-60,-14,60),75,7,1.2,TAN,.55)+hatch(d,(14,-60,56,60),105,7,1.2,TAN,.55)+L(d,3)
    a+=S('M-22 60Q0 50 22 60Q20 82 0 86Q-20 82-22 60Z',PLUM,2)+F('M-15 63Q-8 60-5 67Q-10 72-15 68ZM15 63Q8 60 5 67Q10 72 15 68Z',INK)+L('M0 70V80M-14 90Q0 80 14 90',1.8,TAN)
    a+=L('M0-46V-20M-12-44Q-8-30-10-18M12-44Q8-30 10-18',1.6,TAN)
    for k in(-1,1):
        if eyes=='closed':a+=L(f'M{k*16} 2Q{k*28} 12 {k*42}-2M{k*22} 7v5M{k*31} 7l{k*2} 5',2.6,BONE)
        else:a+=S(f'M{k*13} 6Q{k*24}-16 {k*45}-12Q{k*38} 9 {k*13} 6Z','#c8452f',2.2)+f'<rect class="f" x="{k*29-8}" y="-5" width="16" height="5" rx="2" fill="{INK}"/>'
    return G(f'translate({cx} {cy}) scale({s})',a)

# ---- mãos e objetos
def grip(x,y,k=1,sk=SKIN,sl=WINE,s=1):# mão fechada em algo vertical, manga vindo de baixo
    a=S('M-20 24L-30 150H34L24 24Z',sl,2.8,((-30,40,34,150),80,8))+S('M-26 26H30V44H-28Z',OCHRE,2.4)
    a+=S('M-20 30Q-32 0-22-34Q0-46 24-32Q32 0 22 30Z',sk,2.6,((6,-30,30,30),80,6))
    for i in range(4):a+=S(f'M-26 {-34+i*15}h34q9 1 9 7.5t-9 7.5h-34q-8-1-8-7.5t8-7.5Z',sk,2.2)
    a+=S('M20-20Q34-30 30-44Q24-54 14-44L2-28Q8-18 20-20Z',sk,2.2)
    return G(f'translate({x} {y}) scale({k*s} {s})',a)
def openhand(x,y,a=0,s=1,sk=SKIN,sl=WINE,k=1):
    b=S('M-22 54L-30 170H30L24 54Z',sl,2.8,((-30,60,34,170),80,8))+S('M-27 52H28V68H-28Z',OCHRE,2.4)
    d='M-22 54Q-28 30-26 10L-46-10Q-52-20-43-24Q-36-24-24-12L-23-50Q-21-60-13-54L-9-18L-7-62Q-3-72 4-62L5-18L12-54Q18-62 23-52L19-10L29-34Q36-40 39-31Q38-6 28 20L24 54Z'
    b+=S(d,sk,2.6,((8,-10,40,54),80,6))+L('M-16 12Q0 2 18 10M-10 26Q2 18 12 26',1.6)
    return G(f'translate({x} {y}) rotate({a}) scale({k*s} {s})',b)
def pointh(x,y,a,s=1,k=1,sl=TEAL,sk=SKIN):
    b=S('M-130-22H-44V24H-130Z',sl,2.6,((-130,2,-44,24),0,6))+S('M-52-25H-38V27H-52Z',OCHRE,2.2)
    b+=S('M-40-20Q-18-30 0-20L46-17Q55-12 46-6L8-4Q16 2 10 8Q14 14 6 18Q4 26-8 25Q-28 28-40 20Z',sk,2.4)+L('M-6-4H8M-8 8H10M-8 18H6M-16-20Q-6-14 4-16',1.7)
    return G(f'translate({x} {y}) rotate({a}) scale({s} {k*s})',b)
def pcard(x,y,a,s=1,m=None,f=BONE):
    return G(f'translate({x} {y}) rotate({a}) scale({s})',S('M-30-44H30V44H-30Z',f,2.8)+L('M-24-38H24V38H-24Z',1.2)+(m or C(0,0,10,WINE,2)+L('M0-26V-16M0 16V26M-16 0H-13M13 0H16',2)))
def die(x,y,a,s=1,n=1):
    b=S('M-34-20L6-34 36-14-4 2Z',BONE,2.6)+S('M-34-20L-4 2-2 42-32 18Z',TAN,2.6,((-34,-20,0,42),60,6))+S('M-4 2L36-14 34 24-2 42Z',BONE,2.6)
    b+=(dot(16,14,7,WINE) if n==1 else ''.join(dot(px,py,3.6) for px,py in((6,8),(26,0),(16,14),(6,28),(26,18))))+dot(0,-16,3.6)+dot(-20,2,3.4)+dot(-16,20,3.4)
    return G(f'translate({x} {y}) rotate({a}) scale({s})',b)
def flame(x,y,s=1):return G(f'translate({x} {y}) scale({s})',S('M0 0C-34-2-36-34-18-56C-15-40-8-40-8-52C-8-70 0-82 8-94C8-74 30-58 28-28C27-10 16 0 0 0Z',WINE,2.6,((-34,-50,-8,0),80,6))+S('M0-2C-16-4-16-22-4-38C2-26 14-26 12-12C10-4 6-2 0-2Z',OCHRE,2))
def sword(x,y,a=0,s=1,grip_=WINE):
    b=S('M-11-150L0-176 11-150V0H-11Z','#b9bdbd',2.8,((0,-170,11,0),80,7))+L('M0-160V-8',1.6)+S('M-46 0Q0-10 46 0Q52 8 44 13Q0 6-44 13Q-52 8-46 0Z',OCHRE,2.6)+S('M-7 12H7V62H-7Z',grip_,2.4)+L('M-7 22L7 17M-7 33L7 28M-7 44L7 39M-7 55L7 50',1.6)+C(0,72,11,OCHRE,2.4)
    return G(f'translate({x} {y}) rotate({a}) scale({s})',b)
def skull(x,y,s=1):
    d='M-50-6Q-56-66 0-68Q56-66 50-6Q50 14 32 22L28 54Q0 64-28 54L-32 22Q-50 14-50-6Z'
    return G(f'translate({x} {y}) scale({s})',F(d,BONE)+hatch(d,(20,-60,54,40),70,6)+L(d,2.8)+S('M-36-6Q-34-24-18-20Q-6-16-10 2Q-24 14-36-6ZM36-6Q34-24 18-20Q6-16 10 2Q24 14 36-6Z',DARK,2)+S('M0 8L7 24Q0 20-7 24Z',DARK,1.8)+L('M-24 36H24M-16 28V46M-6 28V48M6 28V48M16 28V46M-30-46l10 8-4 10',1.8))
def drops(ps,c=WINE):return ''.join(S(f'M{x} {y}q-9 14 0 18q9-4 0-18Z',c,2) for x,y in ps)
def crown(x,y,s=1):return G(f'translate({x} {y}) scale({s})',S('M-50 0L-58-46-28-22 0-60 28-22 58-46 50 0Q0 12-50 0Z',OCHRE,2.8,((-50,-20,50,4),10,6))+C(0,-10,6,TEAL,2)+C(-28,-8,5,WINE,2)+C(28,-8,5,WINE,2))
def rays(x,y,r1,r2,n=24,w=2):return L(''.join(f'M{x+r1*math.cos(t):.1f} {y+r1*math.sin(t):.1f}L{x+(r2 if i%2 else r2*.86)*math.cos(t):.1f} {y+(r2 if i%2 else r2*.86)*math.sin(t):.1f}' for i in range(n) for t in[i*2*math.pi/n]),w)
def clip(s,box='M0 0H476V374H0Z'):
    i=nid();return f'<clipPath id="{i}"><path d="{box}"/></clipPath><g clip-path="url(#{i})">{s}</g>'
inside=lambda s:clip(s,IN)
exec(open('scenes.py').read())
def frame():return L('M56 62H420V384H56Z',3)+L('M68 74H408V372H68Z',2.6)
def ribbon(f):
    return S('M60 398L24 404 40 424 26 446 96 440V408ZM416 398L452 404 436 424 450 446 380 440V408Z',f,2.8,[((24,398,96,446),75,8),((380,398,452,446),105,8)])+S('M60 398L96 408V440Q74 432 60 418ZM416 398L380 408V440Q402 432 416 418Z',BROWN,2.4)+S('M58 382Q238 362 418 382V428Q238 408 58 428Z',f,3)
def svg(name,rib):
    b,fg=A[name]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 476 666" width="714" height="999">
<defs><filter id="ink" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".35" numOctaves="2" seed="9"/><feColorMatrix values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 -9 6.3"/><feComposite in="d" operator="in"/></filter>
<filter id="col" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/></filter></defs>
<g class="wrap">{inside(b)}{frame()}{clip(fg)}{ribbon(rib)}</g></svg>'''
