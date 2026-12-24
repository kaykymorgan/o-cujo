import sys
import gente as GT
from conceitos import *
YY,XX=np.mgrid[0:H,0:W].astype(np.float32)
def rim(a,dx,dy,blur=1.1):
    sh=cv2.warpAffine(a,np.float32([[1,0,dx],[0,1,dy]]),(a.shape[1],a.shape[0]),borderMode=cv2.BORDER_REPLICATE);return np.clip(a-cv2.GaussianBlur(sh,(0,0),blur),0,1)*a
def brushy(seed,sx=3,sy=3,t=.0,k=2.2):
    n=cv2.GaussianBlur(np.random.default_rng(seed).normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy);n/=n.std();return np.clip((n-t)*k,0,1)
def sombra(b,al,x,y,sk,ln,k=.72,sx=1.,m=None):
    # a própria silhueta deitada na neve, mais mole quanto mais longe do pé
    s0=al*(YY<=y+2);M_=np.float32([[sx,-sk,x-sx*x+sk*y],[0,-ln,y+ln*y]]);s1=cv2.warpAffine(s0,M_,(W,H),flags=cv2.INTER_LINEAR);d=np.clip((YY-y)/(170*ln),0,2)
    A_,B_,C_=cv2.GaussianBlur(s1,(0,0),2),cv2.GaussianBlur(s1,(0,0),6),cv2.GaussianBlur(s1,(0,0),14);t=np.clip(d*1.4,0,1);u=np.clip(d*1.4-1,0,1);q=(A_*(1-t)+B_*t)*(1-u)+C_*u
    q=q*k*np.clip(1.1-d*.42,.25,1)*(YY>=y-3)
    if m is not None:q=q*m
    b[:]=b*(1-q[...,None])+hexa('#06060c')*q[...,None]
def tree(x,w,y,top,lean,seed,br=5):
    q=random.Random(seed);n=9;L_=[];R_=[]
    for i in range(n+1):
        t=i/n;cx=x+lean*t**1.15+q.uniform(-1,1)*w*.13;hw=w*(1-.42*t)*q.uniform(.93,1.07);yy=y+(top-y)*t;L_.append((cx-hw,yy));R_.append((cx+hw,yy))
    d=f'M{x-w*1.5:.0f} {y+w*.35:.0f}Q{x-w*1.05:.0f} {y-w*.2:.0f} {L_[1][0]:.0f} {L_[1][1]:.0f}'+''.join(f'L{a:.0f} {b:.0f}' for a,b in L_[2:])+''.join(f'L{a:.0f} {b:.0f}' for a,b in R_[:0:-1])+f'Q{x+w*1.05:.0f} {y-w*.2:.0f} {x+w*1.5:.0f} {y+w*.35:.0f}Z';s=F(d,'#0b0a10')
    for i in range(br):
        t=q.uniform(.3,.95);k=q.choice((-1,1));cx=x+lean*t**1.15;yb=y+(top-y)*t;ln=q.uniform(1.4,3)*w+50;th=max(3,w*.13)
        s+=L(f'M{cx:.0f} {yb:.0f}q{k*ln*.45:.0f} {-ln*.05:.0f} {k*ln:.0f} {-ln*.5:.0f}',th,'#0b0a10')+L(f'M{cx+k*ln*.55:.0f} {yb-ln*.17:.0f}q{k*ln*.2:.0f} {ln*.06:.0f} {k*ln*.42:.0f} {-ln*.02:.0f}M{cx+k*ln*.8:.0f} {yb-ln*.35:.0f}q{k*ln*.02:.0f} {-ln*.14:.0f} {-k*ln*.05:.0f} {-ln*.28:.0f}',th*.55,'#0b0a10')
    return s
def lit(b,s,c='#ff7d68',px=1290,dx=4,dy=2,k=.9,seed=1,base=None):
    """árvores pretas com um fio de luz do lado da lua"""
    l=R(s,W,H) if isinstance(s,str) else s;a=l[...,3];e=np.where(XX<px,rim(a,-dx,dy,.8),rim(a,dx,dy,.8))*(.25+.75*brushy(seed,2,26,-.3,1.3))*k
    tx=hexa('#0a0910')+.05*brushy(seed+9,2,40,.2)[...,None]*hexa('#8a7f9c');o=tx*(1-e[...,None])+hexa(c)*e[...,None];over(b,np.dstack([o,a]))
MX,MY,MR=1290,318,262
def cena4():
    rn=random.Random(3);b=base('#8c1a22')
    b=b*np.clip(1.05-np.hypot(XX-MX,(YY-MY)*1.15)/1500,.34,1.1)[...,None];b=np.clip(b*(1+.10*(brushy(2,60,7)-.4)[...,None]),0,1)
    glow(b,MX,MY,820,'#ff4a36',.62)
    flat(b,F(f'M{MX-MR} {MY}a{MR} {MR} 0 1 0 {2*MR} 0a{MR} {MR} 0 1 0 {-2*MR} 0Z','#e9523f')+''.join(F(f'M{MX+a*MR-r} {MY+q*MR}a{r} {r*.8} 0 1 0 {2*r} 0a{r} {r*.8} 0 1 0 {-2*r} 0Z','#d8412f') for a,q,r in((-.62,-.42,34),(.6,-.5,26),(-.78,.12,20),(.74,.06,30),(-.3,-.78,22),(.3,-.8,15))))
    m=((XX-MX)**2+(YY-MY)**2<MR*MR)[...,None];b[:]=np.where(m,np.clip(b*(1+.09*(brushy(5,34,9,-.2,.7)-.5)[...,None]+.05*(brushy(6,2,2)-.4)[...,None]),0,1),b)
    # árvores fantasmas na névoa vermelha
    for sd,c,n,wr,al in((21,'#74141c',15,(8,18),.8),(22,'#4a0f18',12,(12,26),.88)):
        q=random.Random(sd);s=''
        for i in range(n):
            x=W*(i+.5)/n+q.uniform(-50,50)
            if abs(x-MX)<150+30*(sd==22):continue
            s+=tree(x,q.uniform(*wr),640,-110,(960-x)*.16+q.uniform(-30,30),sd*50+i,4)
        l=R(s,W,H);l[...,:3]=hexa(c);l[...,3]*=al*np.clip(.55+YY/900,0,1)*(.86+.14*brushy(sd,3,30));over(b,l)
    for k in range(3):b[:]=b*(1-(.20*np.exp(-((YY-560)/90)**2))[...,None])+hexa('#c23a34')*(.20*np.exp(-((YY-560)/90)**2))[...,None]
    # o Cujo no alto
    art.rnd.seed(3);bd='M1290 286Q1236 288 1204 322Q1182 346 1178 392Q1176 450 1164 500Q1156 536 1128 640H1452Q1424 536 1416 500Q1404 450 1402 392Q1398 346 1376 322Q1344 288 1290 286Z'
    pelo=''.join(f'M{x} {y}l{-10 if x<1290 else 10} 15 {5 if x<1290 else -5} -1Z' for x,y in((1222,304),(1202,322),(1188,344),(1180,370),(1177,398),(1358,304),(1378,322),(1392,344),(1400,370),(1403,398)))
    l=R(F(bd+pelo,'#0b0a10')+G('translate(1290 240) scale(.94)',goat(0,0,1,f='#0f0d14',horn='#1a151c')),W,H);al=l[...,3];o=l[...,:3]*.30+hexa('#0a0910')*.7
    e=np.maximum(rim(al,0,4,.9),.5*np.maximum(rim(al,4,1,.9),rim(al,-4,1,.9)))[...,None]*.85;o=o*(1-e)+hexa('#ffb59c')*e;over(b,np.dstack([o,al]))
    for k in(-1,1):
        x=1290+k*29*.94;flat(b,G('translate(1290 240) scale(.94)',F(f'M{k*13} 6Q{k*24}-16 {k*45}-12Q{k*38} 9 {k*13} 6Z','#fff0d2')+f'<rect class="f" x="{k*29-8}" y="-6" width="16" height="5.500" rx="2" fill="#7a1512"/>'));glow(b,x,237,50,'#ffb27a',.75)
    hz=(al*np.clip((YY-400)/170,0,1)*.42)[...,None];b[:]=b*(1-hz)+hexa('#8a2a30')*hz;ALC=al.copy()
    # morro de neve no escuro
    hill='M-20 1100V700Q300 640 620 600T1080 548Q1290 516 1500 556T1960 660V1100Z';a=R(F(hill,'#fff'),W,H)[...,3]
    d=np.hypot((XX-MX)*.62,(YY-520)*1.25);g=np.clip(1-d/620,0,1)[...,None]**1.5
    sn=hexa('#3a3c50')*(1-g)+hexa('#a87a80')*g;sn=sn*np.clip(1.12-(YY-560)/900,.55,1.2)[...,None]
    st=brushy(31,46,4,.55,1.6);st2=brushy(33,26,3,.8,2)
    sn=sn+(.055+.16*g)*st[...,None]*hexa('#d9b7b4')-.05*brushy(35,50,5,.6,1.5)[...,None];sn=np.clip(sn+.05*st2[...,None]*hexa('#aab0d0'),0,1)
    for sd,y0,am_ in((81,610,.10),(82,665,.11),(83,735,.12),(84,820,.12),(85,925,.13)):
        q=random.Random(sd);x=-40;d=f'M-40 1140V{y0+60}'
        while x<W+60:w_=q.uniform(150,380)*(y0/760);d+=f'q{w_*.3:.0f} {-q.uniform(16,44)*(y0/760):.0f} {w_:.0f} {q.uniform(-10,10):.0f}';x+=w_
        m_=R(F(d+'V1140Z','#fff'),W,H)[...,3];ed=rim(m_,0,10*(y0/760),3)*(.35+.65*brushy(sd,22,3,-.2,1.4));sn=sn+ed[...,None]*hexa('#e8c3c0')*(am_+.22*g);sh_=np.clip(cv2.GaussianBlur(m_,(0,0),16)-m_,0,1);sn=sn*(1-.34*sh_[...,None])
    e=rim(a,0,5,1.2)*(.5+.5*brushy(36,30,2,-.2))*np.exp(-((XX-MX)/620)**2);sn=sn*(1-e[...,None])+hexa('#ff9a86')*e[...,None];over(b,np.dstack([sn,a]))
    sombra(b,ALC*(YY<540),1290,540,0,.86,.74,.98,a*np.clip((YY-556)/70,0,1))
    # neve acumulada na barra do manto e a sombra dele com os chifres
    mo=R(F('M1090 575Q1130 545 1170 541Q1200 526 1236 537Q1270 522 1306 534Q1346 522 1384 538Q1430 536 1492 575Z','#fff'),W,H)[...,3];ed=rim(mo,0,6,1.5);col=hexa('#7d5561')*(1-ed[...,None])+hexa('#ffa08c')*ed[...,None];mo=cv2.GaussianBlur(mo,(0,0),1)*np.clip((590-YY)/45,0,1);over(b,np.dstack([col*np.ones((H,W,3),np.float32),mo]))
    # pegadas subindo o morro
    pf='';t=0.
    while t<1:
        y=1075-515*t**.72;s_=1.5*(1-t)**1.25+.2;cx=1330-60*math.sin(t*3.1)-40*t
        for k in(-1,1):pf+=f'<g transform="translate({cx+k*17*s_+rn.uniform(-5,5)*s_:.0f} {y+k*9*s_:.0f}) scale({s_:.2f})"><ellipse class="f" rx="10" ry="7.500" cy="2.500" fill="#d9aaa8" opacity=".09"/><ellipse class="f" rx="9" ry="6.500" fill="#0a0a12" opacity=".5"/></g>'
        t+=.035*(1-.35*t)
    for ox,oy,n,s0,dx in((880,1060,8,1.3,16),(1590,1040,8,1.2,-13)):
        for i in range(n):q=s0*(1-.09*i);pf+=f'<g transform="translate({ox+dx*i+(i%2*2-1)*15*q:.0f} {oy-34*i:.0f}) scale({q:.2f})"><ellipse class="f" rx="10" ry="7.500" cy="2.500" fill="#d9aaa8" opacity=".08"/><ellipse class="f" rx="9" ry="6.500" fill="#0a0a12" opacity=".6"/></g>'
    over(b,R(pf,W,H,wrap=0))
    # árvores da frente se fechando
    lit(b,tree(560,20,650,-110,70,41)+tree(735,26,668,-110,60,42)+tree(905,18,606,-110,30,43)+tree(1690,24,640,-110,-60,44)+tree(1590,16,592,-110,-22,45)+tree(1845,30,690,-110,-90,46),k=.7,seed=51,dx=3)
    lit(b,tree(330,48,830,-110,150,47,5)+tree(1808,52,850,-110,-130,48,5),k=.85,seed=52)
    # névoa baixa
    f=(brushy(61,150,16,-.4,.7)*.16*np.exp(-((YY-690)/110)**2))[...,None];b[:]=b*(1-f)+hexa('#b0606a')*f
    LX,LY=1080,706
    # luz da lanterna na neve
    w=np.exp(-((XX-(LX+60))/360)**2-((YY-(LY+270))/170)**2)[...,None];b[:]=1-(1-b)*(1-hexa('#ff9440')*w*.55)
    def figura(l,x,topo,base_,am,rk,rw,seed,wk=.62,big=0):
        # pinta com luz: volume pelas bordas, pincelada, luar atrás e lanterna do lado
        al=l[...,3];c=l[...,:3];hg=max(1,base_-topo);v=cv2.GaussianBlur(al,(0,0),max(3,hg*.055));vol=np.clip(1.5-.72*v,.7,1.5)[...,None]
        gy=np.clip((YY-topo)/hg,0,1)[...,None];tx=(1+.26*(brushy(seed,3.5,max(5,hg*.045),-.3,.9)-.5)+.14*(brushy(seed+1,1.4,max(3,hg*.014),.2,1.2)-.3))[...,None]
        wm=np.exp(-((XX-LX)/(210 if big else 290))**2-((YY-LY)/(230 if big else 270))**2)[...,None]
        o=(c*.8+c.mean(2,keepdims=True)*.2)*am*(1.2-.6*gy)*vol*tx*np.array([.92,.86,1.04],np.float32)+c*wm*np.array([1.3,.74,.36],np.float32)*wk
        s1=rim(al,0,rw,.9);s2=rim(al,-rw,1,.9) if x<MX else rim(al,rw,1,.9);e=np.maximum(s1,.8*s2)*(.5+.5*brushy(seed+3,3+rw*.5,3+rw*.5,-.7,1.2))*rk*np.clip(1.3-gy[...,0]*.85,0,1)
        lx=rim(al,rw if x>LX else -rw,0,.9)*np.exp(-((XX-LX)/330)**2-((YY-LY)/300)**2)*.7
        o=o*(1-e[...,None])+hexa('#ff917a')*e[...,None];o=o+hexa('#ffb060')*lx[...,None];over(b,np.dstack([np.clip(o,0,1),al]))
    def pinta(f,x,y,q):
        # formas, depois sombras e luzes desfocadas por dentro, como guache
        t=lambda z:G(f'translate({x} {y}) scale({q})',z);a_,s_,h_=f();l=R(t(a_),W,H);o=l[...,:3];al=l[...,3:]
        for z,k,bl in((s_,.86,2.6*q),(h_,.42,2.4*q)):
            m=R(t(z),W,H);m=np.dstack([cv2.GaussianBlur(m[...,c]*(1 if c==3 else m[...,3]),(0,0),max(.6,bl)) for c in range(4)]);w_=m[...,3:]*k;cl=m[...,:3]/np.maximum(m[...,3:],1e-3);w_=w_*(.55+.45*brushy(int(x)%70+int(k*10),max(1,5*q),max(2,26*q),-.6,1.2)[...,None]);o=o*(1-w_)+cl*w_
        return np.dstack([o,al[...,0]])
    def ch(f,x,y,q,am,big=0):
        l=pinta(f,x,y,q);al=l[...,3];sombra(b,al,x,y,(x-MX)/520,.8,.7);o_=np.exp(-((XX-x)/(80*q))**2-((YY-y)/(13*q))**2)[...,None]*.6;b[:]=b*(1-o_)+hexa('#06060c')*o_
        figura(l,x,y-620*q,y,am,.95,2+4*q,int(x)%80,.42 if big else .55,big)
    for a_ in((GT.humano,1346,652,.185,.54),(GT.sacerdote,1450,742,.29,.54),(GT.mago,1236,812,.37,.54),(GT.carniceiro,1372,900,.46,.54)):ch(*a_)
    ox,oy=1236-128*.37,812-484*.37;flat(b,F(f'M{ox-15} {oy}a15 15 0 1 0 30 0a15 15 0 1 0-30 0Z','#6fc3f0'));glow(b,ox,oy,95,'#58b4ff',.6);glow(b,ox,oy,24,'#d8f2ff',.8)
    ch(GT.bruxa,1668,1096,1.02,.4,1);over(b,R(GT.lanterna(868+196*1.08,1112-448*1.08,1.16),W,H));ch(GT.coveiro,868,1112,1.08,.36,1)
    LYY=1112-448*1.08+76;glow(b,LX,LYY,250,'#ff9a3c',.55);glow(b,LX,LYY,72,'#ffe0a0',.95)
    # primeiro plano: troncos, mato e monte de neve
    lit(b,tree(96,104,1130,-120,190,49,6)+tree(2040,60,1130,-120,-150,50,4),k=.95,seed=53,dx=5)
    q=random.Random(8);tw=''
    for x0,x1,y0 in((-10,720,1090),(1500,1930,1095)):
        for _ in range(46):x=q.uniform(x0,x1);h_=q.uniform(40,150)*(1.2 if x<500 or x>1750 else .55);tw+=L(f'M{x:.0f} {y0}q{q.uniform(-20,20):.0f} {-h_*.6:.0f} {q.uniform(-46,46):.0f} {-h_:.0f}',q.uniform(2,5),'#08070c')
    over(b,R(F('M-20 1100V1010Q160 965 330 1010T660 1052T900 1100ZM1960 1100V1020Q1840 985 1740 1030T1560 1100Z','#0d0c13')+tw,W,H))
    # neve caindo e fagulhas
    q=random.Random(12);flat(b,''.join(f'<circle class="f" cx="{q.uniform(0,W):.0f}" cy="{q.uniform(0,1060):.0f}" r="{q.uniform(1,3):.1f}" fill="#f3d9cf" opacity="{q.uniform(.25,.8):.2f}"/>' for _ in range(210))+''.join(f'<circle class="f" cx="{LX+q.gauss(0,80):.0f}" cy="{LY-abs(q.gauss(0,120))+40:.0f}" r="{q.uniform(1,2.6):.1f}" fill="#ffc56a"/>' for _ in range(26)))
    v=np.clip(1.08-(np.hypot((XX-1180)/1500,(YY-520)/1000))**2.2,.35,1)[...,None];b=b*v
    n=brushy(71,1.1,1.1,1.0,1.2)[...,None];lum=b.mean(2,keepdims=True);b=b+n*.035*(lum<.25)
    b=cv2.resize(b[6:-6,10:-10],(W,H),interpolation=cv2.INTER_CUBIC);return grain(b,.03)
if __name__=='__main__':
    im=Image.fromarray((np.clip(cena4(),0,1)*255).astype(np.uint8));im.save('/tmp/proc.png');im.save('/home/claude/out/menu 4 sem texto.jpg',quality=93)
