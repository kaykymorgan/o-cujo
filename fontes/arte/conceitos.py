import base64,sys
import costas as K
from menuarte import *
W,H=1920,1080
def grain(b,k=.022):
    n=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),.9);return b*(1+k*n/n.std())[...,None]
def dark(b,x0,x1,c='#0c0709'):
    x=np.linspace(0,W-1,W)[None,:,None];k=np.clip((x1-x)/(x1-x0),0,1);k=k*k*(3-2*k);b[:]=b*(1-k)+hexa(c)*k
def put(b,f,x,bot,s,**k):l=char(f,s,**k);over(b,l,int(x-(476+80)*s/2),int(bot-432*s))
def base(c):b=np.zeros((H,W,3),np.float32);b[:]=hexa(c);return b
def flat(b,s):over(b,R(s,W,H))
def grade2(l):
    a=l[...,3];c=l[...,:3]*np.array([.80,.70,.74],np.float32);sh=cv2.warpAffine(a,np.float32([[1,0,0],[0,1,5]]),(W,H));e=(np.clip(a-cv2.GaussianBlur(sh,(0,0),1.1),0,1)*a)[...,None]*.85
    return np.dstack([c*(1-e)+hexa('#ff6a48')*e,a])
def smoke(y,c,seed,x0=600,x1=2000,amp=70,ol=0):
    r=random.Random(seed);x=x0;d=f'M{x0} 1200V{y+160}'
    d+=f'Q{x0+10} {y+20} {x0+120} {y+10}';x=x0+120
    while x<x1:w=r.uniform(90,190);d+=f'q{w*.1:.0f} {-amp*r.uniform(.7,1.3):.0f} {w*.55:.0f} {-amp*.35:.0f}q{w*.4:.0f} {amp*.1:.0f} {w*.45:.0f} {amp*.35+r.uniform(-16,16):.0f}';x+=w
    return S(d+'V1200Z',c,3) if ol else F(d+'V1200Z',c)
# 1. o bando
def c1():
    b=base('#0c0709');art.rnd.seed(4)
    flat(b,F('M760 1140Q700 900 860 780Q800 620 960 560Q930 380 1100 330Q1130 170 1300 180Q1400 40 1560 90Q1700 20 1800 120Q1900 90 1980 160V1140Z','#6d1a1e')+F('M900 1140Q880 960 1000 860Q980 700 1110 640Q1120 460 1270 430Q1330 280 1480 300Q1600 180 1720 270Q1850 230 1980 330V1140Z','#a02a28')+F('M1130 1140Q1090 900 1250 800Q1260 640 1420 590Q1560 480 1700 570Q1860 540 1980 650V1140Z','#c8392f')+G('translate(640 0) scale(2.2)',swirls(14,60,320,'#4a1217')))
    ink=dict(tint='#7f93bd',k=.66,rim='#e2453a',dx=9,dy=7,rs=1.)
    put(b,art.bru,1090,800,1.36,**ink);put(b,art.mag,1745,790,1.4,**{**ink,'dx':-9});glow(b,1745-1.4*122,790-1.4*152,170,'#4fb7ff',.75)
    flat(b,smoke(752,'#1b1220',5,700,amp=60))
    put(b,exp1.zum,1700,1130,1.36,**{**ink,'dx':-9});put(b,exp3.crn,1035,1140,1.42,**ink)
    flat(b,smoke(1000,'#120b14',8,640,amp=50));put(b,art.vam,1392,1150,1.84,**{**ink,'k':.78})
    dark(b,560,1010);y=np.linspace(0,1,H)[:,None,None];b*=1-.6*np.clip((y-.86)/.14,0,1);return b
# 2. o altar
def c2():
    b=base('#4c5452');art.rnd.seed(6);yy=np.linspace(0,1,H)[:,None,None];b*=.42+.75*np.clip(yy*1.15,0,1)
    ar=''
    for x,h,c in((170,820,'#2c3231'),(1750,820,'#2c3231'),(520,680,'#363d3b'),(1400,680,'#363d3b')):ar+=F(f'M{x-170} 1100V{1000-h}Q{x-160} {840-h} {x} {760-h}Q{x+160} {840-h} {x+170} {1000-h}V1100H{x+120}V{1040-h}Q{x+110} {920-h} {x} {860-h}Q{x-110} {920-h} {x-120} {1040-h}V1100Z',c)
    flat(b,ar);glow(b,960,560,900,'#aab8ae',.34)
    gd=dict(tint='#c3cdc6',k=.6,rim='#dfe6da',dx=0,dy=9,rs=.55)
    over(b,grade(cujo(1.86),'#9aa7a6',.62,rim='#cfd8cf',dx=0,dy=8,rs=.5),int(960-350*1.86),int(640-215*1.86))
    for e in(-1,1):glow(b,960+e*29*1.86,634,60,'#ff3a20',.8)
    for f,x,bo,s in((art.nec,420,835,1.06),(exp1.zum,1505,835,1.0),(art.bru,630,875,1.0),(art.mag,1300,875,1.02),(exp1.cov,270,925,.98),(art.sace,1655,925,.98)):put(b,f,x,bo,s,**gd)
    flat(b,smoke(890,'#3a4341',12,-60,2000,30));
    for f,x,s in((art.vam,480,.9),(art.due_ if hasattr(art,'due_') else art.hum,1450,.9)):put(b,f,x,1085,s+.12,**{**gd,'k':.74})
    art.rnd.seed(2);a=S('M560 905L610 850H1310L1360 905Z','#7d8782',4,((560,850,1360,905),2,11,.6))+S('M560 905H1360V1140H560Z','#525b58',4,((560,905,1360,1140),88,15,.5))+S('M600 935H1320V1060H600Z','#3b4341',3.4)
    a+=S('M810 850H1110L1118 905Q1090 950 1062 912Q1030 966 1000 914Q960 984 925 914Q895 958 862 912Q832 948 802 905Z','#9e2a26',4,((810,850,1110,960),86,12,.6))
    for x,h in((800,70),(960,110),(1120,70)):a+=S(f'M{x-15} 880V{880-h}Q{x} {868-h} {x+15} {880-h}V880Z','#e6d9bb',3.4)+L(f'M{x} {874-h}v-9',3.4)
    a+=G('translate(1235 862)',skull(0,0,.62))+G('translate(690 868) rotate(-10) scale(.95 .5)',pcard(0,0,0,1))
    flat(b,a)
    for x,h in((800,70),(960,110),(1120,70)):glow(b,x,850-h,190,'#ffb45a',.4);fire(b,x,870-h,.4)
    over(b,R(F('M-20 1100V1010Q60 960 170 990T420 985T640 1010L640 1100Z M1300 1100V1005Q1420 965 1540 990T1780 980T1940 1000V1100Z','#2f3735'),W,H));y=yy;b*=1-.35*np.clip((.22-y)/.22,0,1);return b
# 3. a sombra do Cujo
def c3():
    b=base('#6d1a1b');art.rnd.seed(3);flat(b,sky(W,H,0,0,0));yy=np.linspace(0,1,H)[:,None,None]
    glow(b,1235,420,760,'#ff6a45',.5);flat(b,moonp(1235,405,372))
    T0,T1,T2='#1d3a42','#142a32','#0c181f'
    far=F('M-20 1100V600Q120 540 260 590Q420 500 560 575Q700 520 860 590Q1010 550 1180 610L1980 640V1100Z',T0)
    ch='M612 600V470H640V430L664 372 688 430V470H706V400L742 270 778 400V470H800V600Z'
    pn=lambda x,y,h:f'M{x} {y-h}l{h*.17:.0f} {h*.42:.0f}h{-h*.07:.0f}l{h*.15:.0f} {h*.58:.0f}h{-h*.5:.0f}l{h*.15:.0f} {-h*.58:.0f}h{-h*.07:.0f}Z'
    far+=G('translate(742 604) scale(.74) translate(-742 -600)',F(ch,T1)+F('M736 430h12v26h-12ZM654 486h10v20h-10ZM676 486h10v20h-10Z','#e0843f')+F('M742 270v-34M742 252h1',T1)+L('M742 272v-40M730 248h24',4,T1))+F(''.join(pn(x,625,h) for x,h in((470,120),(520,90),(860,110),(910,140),(970,90),(380,80))),T1)
    flat(b,far)
    flat(b,F('M-20 730Q300 690 640 712T1300 700H1980V900H-20Z','#2f7f83')+F('M-20 745Q300 716 640 734T1300 722H1980V900H-20Z','#256a70')+L('M860 742h150M930 790h120M820 822h110M250 752h110',5,'#8fc9bf')+L('M880 766h60M960 842h70',5,'#e0843f'))
    # o Cujo de perfil
    pf='M1424 330Q1370 372 1330 420Q1262 500 1170 560Q1106 590 1082 632Q1070 660 1092 676Q1080 694 1104 712Q1120 736 1160 734Q1168 800 1140 884Q1212 846 1240 738Q1330 716 1404 664Q1420 780 1330 900Q1250 1000 1180 1120H1980V560Q1880 440 1740 380Q1640 336 1560 322Z'
    h1='M1436 338Q1440 200 1560 120Q1700 40 1830 110Q1930 176 1900 300Q1880 372 1822 382Q1868 300 1838 226Q1790 150 1680 180Q1560 214 1540 332Z';h2='M1500 330Q1520 226 1620 168Q1740 116 1828 176L1838 226Q1790 150 1680 180Q1560 214 1540 332Z'
    ear='M1560 372Q1640 352 1740 410Q1700 470 1610 452Q1560 430 1560 372Z'
    k='#0e141c'
    l=R(S(h1,'#221c22',4)+L(''.join(f'M{x1} {y1}Q{(x1+x2)/2+8} {(y1+y2)/2+8} {x2} {y2}' for x1,y1,x2,y2 in((1446,282,1546,300),(1470,226,1562,262),(1512,164,1592,222),(1576,112,1636,192),(1660,76,1694,172),(1750,78,1752,170),(1826,106,1808,190),(1884,166,1842,230),(1908,240,1850,288),(1900,308,1846,338))),4,'#5b4a48')+S(pf,k,4)+hatch(pf,(1400,340,1980,1100),74,17,2.4,'#34415a',.4)+S(ear,k,4)+F('M1586 388Q1650 380 1704 414Q1670 446 1616 436Z','#5b2027')+L('M1100 676Q1150 690 1200 664M1104 640q14-12 26 2',4,'#34415a')+L('M1160 760q-4 60-10 90M1188 748q0 50-20 96M1214 742q4 40-14 70',3,'#34415a')+S('M1296 470Q1330 430 1392 444Q1362 492 1296 470Z','#ff3a20',3)+F('M1330 456h40v8h-40Z','#1a0a0a')+L('M1280 446Q1330 402 1404 420',7,'#34415a'),W,H)
    a=l[...,3];sh=cv2.warpAffine(a,np.float32([[1,0,11],[0,1,7]]),(W,H));e=(np.clip(a-cv2.GaussianBlur(sh,(0,0),1.3),0,1)*a)[...,None];l[...,:3]=l[...,:3]*(1-e)+hexa('#ff7a55')*e;over(b,l);glow(b,1342,458,150,'#ff2a12',.7)
    # frente: árvore torta e capim
    tr='M92 1100Q130 860 116 700Q108 560 176 470Q120 430 70 440Q130 396 196 440Q230 380 204 300Q250 350 238 430Q300 390 360 400Q300 420 262 474Q330 470 380 510Q300 500 250 520Q196 600 210 720Q214 900 270 1100Z'
    flat(b,F(tr,T2)+L('M196 440Q170 360 110 330M238 430Q290 340 350 330M204 300Q196 240 220 200M360 400Q410 380 440 400M250 520Q330 540 360 590',10,T2)+L('M350 330q30-30 60-26M110 330q-30-20-60-14M220 200q20-20 16-50M160 366q-4-40 10-60',5,T2)+F('M-20 1100V950Q200 890 420 960Q640 1000 900 990Q1100 960 1290 1010L1980 1100Z',T2)+L(''.join(f'M{x} {970+20*math.sin(x/120):.0f}l{art.rnd.uniform(-9,9):.0f} {-art.rnd.uniform(16,44):.0f}' for x in range(20,1290,13)),3,T2))
    bat=lambda x,y,s,c=k:G(f'translate({x} {y}) scale({s})',F('M0-8L-6-18-10-6Q-34-34-62-20Q-50-8-52 8Q-36-4-28 8Q-18-2 0 18Q18-2 28 8Q36-4 52 8Q50-8 62-20Q34-34 10-6L6-18Z',c))
    flat(b,''.join(bat(*t) for t in((1010,250,.6),(1090,330,.42),(960,380,.34),(1150,190,.5),(880,200,.3))));splt=''.join(F(f'M{x} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z',c) for x,y,r,c in[(art.rnd.uniform(300,1900),art.rnd.uniform(60,900),art.rnd.uniform(1.6,6),art.rnd.choice(['#c8392f','#0e141c','#e08a6a'])) for _ in range(110)]);flat(b,splt)
    b*=1-.3*np.clip((yy-.8)/.2,0,1);return b
# 4. trilha de sangue
def c4():
    b=base('#10100f');art.rnd.seed(5);r=random.Random(11);yy=np.linspace(0,1,H)[:,None,None]
    j='M560 -20H1960V250';x=1960
    while x>560:x-=r.uniform(16,34);j+=f'L{x:.0f} {r.uniform(120,330):.0f}'
    flat(b,F('M480 -20H1980V640H480Z','#3a1014')+F('M480 -20H1980V150Q1700 210 1500 150T1100 190T480 150Z','#541619')+F('M480 330Q800 250 1100 330T1600 300T1980 340V640H480Z','#6e1c1d'))
    glow(b,1330,262,620,'#ff3b22',.55);cr=lambda a,q,t:C(1330+a*172,262+q*172,t*172,'#9c231d',2,ry=t*140)
    flat(b,C(1330,262,172,'#c4352a',4,h=((1340,90,1502,434),64,11,.6))+cr(-.6,-.3,.13)+cr(.62,-.42,.1)+cr(-.72,.25,.08)+cr(.7,.2,.12)+cr(-.2,-.76,.08))
    pt=''
    for k,x in enumerate(range(480,1980,24)):q=min(1,abs(x-1330)/330);pt+=f'L{x} {440-190*q**1.4-(k%2)*(50+70*q)-r.uniform(0,30+40*q):.0f}'
    flat(b,F('M480 1100V300'+pt+'V1100Z','#120d10'))
    # chão de cinza
    flat(b,F('M480 1100V640Q700 590 900 620T1300 596T1700 620T1980 600V1100Z','#6b5a57')+F('M480 1100V730Q760 660 1040 700T1560 680T1980 720V1100Z','#a38e84')+F('M420 1100V900Q700 790 1000 830T1540 800T1980 850V1100Z','#d9c8b2')+L(''.join(f'M{r.uniform(620,1880):.0f} {r.uniform(700,1060):.0f}q{r.uniform(20,40):.0f} -7 {r.uniform(50,90):.0f} 0' for _ in range(60)),2.2,'#8c8876'))
    def tk(x,w,y,c,top=-30,lean=0,seed=1,br=5,sh='#241c20'):
        q=random.Random(seed);d=f'M{x-w} {y}Q{x-w*.7+lean*.5} {y*.5} {x-w*.62+lean} {top}H{x+w*.62+lean}Q{x+w*.7+lean*.5} {y*.5} {x+w} {y}Q{x} {y+w*.35} {x-w} {y}Z';s=S(d,c,3.4,((x,top,x+w+abs(lean),y),86,9,.75))
        for i in range(br):
            t=q.uniform(.12,.72);yb=top+(y-top)*t;k=q.choice((-1,1));ln=q.uniform(.9,2.2)*w+40;xb=x+lean*(1-t)+k*w*.6
            s+=L(f'M{xb:.0f} {yb:.0f}q{k*ln*.4:.0f} {-6} {k*ln:.0f} {-ln*.45:.0f}m{-k*ln*.45:.0f} {ln*.26:.0f}q{k*ln*.2:.0f} {-2} {k*ln*.36:.0f} {ln*.1:.0f}',max(5,w*.14),sh if c<'#5' else c)
        return s
    flat(b,''.join(tk(x,w,y,c,-30,l,i) for i,(x,w,y,c,l) in enumerate(((720,15,640,'#241c20',20),(850,18,650,'#241c20',-26),(980,14,632,'#241c20',12),(1130,17,640,'#241c20',30),(1520,17,640,'#241c20',-20),(1640,14,632,'#241c20',16),(1790,20,650,'#241c20',-10)))))
    # o Cujo de pé, entre as árvores
    bd='M1186 690Q1206 520 1240 440Q1270 392 1330 386Q1390 392 1420 440Q1454 520 1474 690Q1450 706 1424 692Q1396 716 1364 696Q1332 720 1302 698Q1272 714 1240 694Q1212 706 1186 690Z'
    l=R(S(bd,'#0c0d0e',3)+G('translate(1330 340) scale(.84)',goat(0,0,1,f='#0f1012',horn='#4a3a34')),W,H);over(b,grade(l,'#a9a2b8',.85,rim='#ff5a3c',dx=0,dy=6,rs=.9));
    for e in(-1,1):glow(b,1330+e*24,338,56,'#ff2a12',.95)
    # sangue
    bl='M1300 668Q1250 720 1330 760Q1450 800 1300 846Q1050 900 930 1000Q880 1050 860 1120H1500Q1470 1000 1560 920Q1640 850 1480 780Q1370 730 1366 668Z'
    flat(b,F(bl,'#8e211b')+F('M1316 690Q1290 724 1360 752Q1500 800 1370 860Q1130 930 1020 1040L990 1120H1180Q1200 1000 1400 900Q1540 830 1420 776Q1330 730 1346 690Z','#a92c23')+L('M1500 810q120 20 200-10t120 20M1010 940q-120 0-190-40t-150 0',6,'#8e211b')+drops([(1650,800),(760,880),(690,930),(1690,860)],'#8e211b'))
    flat(b,tk(960,34,820,'#6b6260',-30,-60,21,6)+tk(1560,32,790,'#6b6260',-30,50,22,6)+tk(1180,20,716,'#4a4144',-30,-30,29,4))
    # os personagens de costas, do mais longe ao mais perto
    P=((K.humano,1372,760,.44),(K.duende,1462,792,.54),(K.sacerdote,1282,832,.62),(K.vampiro,1650,848,.66),(K.carniceiro,1140,906,.78),(K.bruxa,1552,968,.9),(K.mago,962,1000,.98),(K.coveiro,1290,1044,1.08))
    flat(b,''.join(f'<path class="f" d="M{x-34*q} {y}Q{x} {y-8*q} {x+34*q} {y}L{x+(x-1330)*.16+46*q} {y+92*q}Q{x+(x-1330)*.16} {y+112*q} {x+(x-1330)*.16-46*q} {y+92*q}Z" fill="#3a0f12" opacity=".5"/>' for _,x,y,q in P))
    for f,x,y,q in P:
        art.rnd.seed(int(x));l=R(G(f'translate({x} {y}) scale({q})',f()),W,H);over(b,grade2(l))
    glow(b,1290-61*1.08,1044-57*1.08,150,'#ffae4a',.6);glow(b,962-70*.98,1000-154*.98,120,'#5fc4ff',.6)
    flat(b,tk(1790,62,1120,'#d8cfb8',-30,-70,31,7)+tk(700,56,1120,'#857a75',-30,-90,34,6))
    flat(b,''.join(dot(r.uniform(560,1910),r.uniform(20,1060),r.uniform(1.2,3.4),'#efe6d0') for _ in range(170)))
    dark(b,480,800,'#0e0e0c');return b
# 5. a mesa vazia
def c5():
    b=base('#100b10');art.rnd.seed(8);yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    g=R(G('translate(1330 330) scale(1.9)',goat(0,0,1,f='#1a141b',horn='#2a2128')),W,H);g[...,:3]=g[...,:3]*.30+hexa('#100b10')*.62;over(b,g)
    for e in(-1,1):
        x=1330+e*29*1.9;flat(b,G('translate(1330 330) scale(1.9)',S(f'M{e*13} 6Q{e*24}-16 {e*45}-12Q{e*38} 9 {e*13} 6Z','#d9402c',1.6)+f'<rect x="{e*29-8}" y="-5" width="16" height="5" rx="2" fill="#160708"/>'));glow(b,x,325,95,'#ff2a12',.5)
    tb='M560 930a800 200 0 1 0 1600 0a800 200 0 1 0-1600 0Z'
    t=S('M560 930V1200H2160V930Z','#1b1219',4)+S(tb,'#4b3440',5)+clip(L(''.join(f'M560 {y}Q1360 {y+14} 2160 {y-4}' for y in range(745,1130,34)),3,'#2c1d27')+hatch(tb,(560,730,2160,1130),2,17,2,'#2f202a',.5),tb)
    l=R(t,W,H);d=np.sqrt(((xx-1400)/620)**2+((yy-900)/210)**2);k=(.28+1.35*np.exp(-d**2*1.7))[...,None];l[...,:3]=np.clip(l[...,:3]*k*np.array([1.12,.95,.86]),0,1);over(b,l)
    sh=R(''.join(f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{c}" fill="#120a10" opacity=".55"/>' for x,y,a,c in((1080,960,150,26),(1770,992,150,26),(1400,985,130,24),(1240,1010,120,20))),W,H,wrap=0);over(b,sh)
    it=S('M1300 960Q1400 1012 1500 960L1484 930H1316Z','#b58b3f',4.4,((1300,930,1500,1000),6,9))+S('M1500 950q56-22 50 20t-66 10',  'none',10)+S('M1500 950q56-22 50 20t-66 10','none',4.4).replace('stroke="#1d1916"','stroke="#b58b3f"')
    it+=S('M1360 950V716Q1400 690 1440 716V950Q1400 972 1360 950Z','#e6d9bb',4.6,((1404,716,1440,950),86,8))+S('M1360 722q8 90 24 16q10 130 26 12q12 60 30-28Q1400 692 1360 722Z','#f3e8cf',3.4)+L('M1400 704v-24',5)
    it+=G('translate(1070 878)',skull(0,0,1.45))+G('translate(1830 985) rotate(14) scale(1.7 .8)',pcard(0,0,0,1,f=ROSE))+G('translate(1764 968) rotate(-18) scale(1.7 .8)',pcard(0,0,0,1))+''.join(C(x,y,30,OCHRE,3.4,15)+L(f'M{x-30} {y}v9q30 19 60 0v-9',3.4) for x,y in((1236,1018),(1284,1030),(1262,1004)))
    it+=G('translate(1640 900) rotate(9)',G('translate(0 0) rotate(180) scale(1.25)',S('M-11-60L0-20 11-60V0H-11Z','#b9bdbd',2.8)) if 0 else sword(0,-60,180,1.1).replace('#94372f','#94372f'))
    l=R(it,W,H);dd=np.sqrt((xx-1400)**2+(yy-760)**2);k=np.clip(1.16-dd/900,.25,1.1)[...,None];l[...,:3]=np.clip(l[...,:3]*k*np.array([1.05,.92,.8]),0,1);over(b,l)
    glow(b,1400,650,520,'#ff9a3c',.34);glow(b,1400,650,170,'#ffd27a',.5);fire(b,1400,688,.72)
    dark(b,380,900,'#100b10');return b
FT='/home/claude/cujo/node_modules/@fontsource/'
fb=lambda p:base64.b64encode(open(FT+p,'rb').read()).decode()
ZF="/home/claude/fontes/node_modules/@fontsource/";zf=lambda f,w:base64.b64encode(open(f"{ZF}{f}/files/{f}-latin-{w}-normal.woff2","rb").read()).decode()
LT={"amarante":400,"almendra":700,"uncial-antiqua":400,"cinzel-decorative":900,"texturina":900,"metamorphous":400}
FC="".join(f"@font-face{{font-family:'{k}';src:url(data:font/woff2;base64,{zf(k,v)})}}" for k,v in LT.items())+f"@font-face{{font-family:GG;font-weight:700;src:url(data:font/woff2;base64,{fb('grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff2')})}}@font-face{{font-family:AL;font-weight:500;src:url(data:font/woff2;base64,{fb('alegreya/files/alegreya-latin-500-normal.woff2')})}}"
IT=['Nova partida','Jogar online','Tutorial','Manual','Som']
def ui(b,n,css,horiz=0):
    im=Image.fromarray((np.clip(grain(b),0,1)*255).astype(np.uint8));o=io.BytesIO();im.save(o,'PNG');u=base64.b64encode(o.getvalue()).decode()
    pg.set_viewport_size({'width':W,'height':H})
    pg.set_content(f'''<style>{FC}*{{margin:0;box-sizing:border-box}}body{{width:{W}px;height:{H}px;background:url(data:image/png;base64,{u});position:relative;font-family:amarante;color:#ead9b5}}h1{{position:absolute;font-size:230px;line-height:.8;font-weight:400;-webkit-text-stroke:.022em currentColor;white-space:nowrap}}h1 b{{font-weight:400;position:relative;display:inline-block}}h1{{word-spacing:-.12em}}h1 i{{display:block;height:5px;background:currentColor;margin-top:34px;clip-path:polygon(0 50%,8% 0,92% 0,100% 50%,92% 100%,8% 100%)}}ul{{position:absolute;list-style:none;padding:0;font-size:52px;line-height:1.36}}li{{opacity:.62;position:relative}}li{{letter-spacing:.02em;-webkit-text-stroke:.012em currentColor}}li.s{{opacity:1;font-size:1.28em;color:#fff3d6}}li.s::before{{content:"";position:absolute;left:-.62em;top:.56em;width:.26em;height:.26em;background:#d9432f;transform:rotate(45deg)}}{css}</style><h1>O CUJ<b>O</b><i></i></h1><ul>{"".join(f'<li class="{"s" if k==0 else ""}">{t}</li>' for k,t in enumerate(IT))}</ul>''')
    pg.evaluate('document.fonts.ready');pg.wait_for_timeout(150);im=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');im.save(f'/tmp/con{n}.png');im.save(f'/home/claude/out/menu {n}.jpg',quality=90)
E={3:(c3,'h1{left:300px;top:96px;font-size:225px;color:#ffe2c6;text-shadow:0 7px 0 #7d1c1d}h1 i{height:7px;background:#d9432f}ul{left:470px;top:640px;font-size:50px;line-height:1.2}li{opacity:.92}'),
4:(c4,'h1{left:84px;top:260px;font-size:150px;color:#efe0c6}h1 i{background:#a92c23;margin-top:26px}ul{left:126px;top:470px;font-size:47px}'),
5:(c5,'h1{left:140px;top:140px;font-size:190px}h1 i{height:3px}ul{left:190px;top:420px;font-size:46px}')}
if __name__=='__main__':
    for a in(sys.argv[1:] or '345'):
        f,c=E[int(a)];ui(f(),int(a),c)

    if not sys.argv[1:] or 'L' in sys.argv:
        N=[('A','amarante',1),('B','almendra',1),('C','texturina',.86),('D','uncial-antiqua',.84),('E','metamorphous',.8),('F','cinzel-decorative',.78)]
        im=Image.open('/tmp/con4.png').crop((0,0,560,1080)).resize((280,540));pg.set_viewport_size({'width':1800,'height':960})
        pg.set_content(f"<style>{FC}*{{margin:0;box-sizing:border-box}}body{{background:#0e0e0c;color:#efe0c6;display:grid;grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr;height:960px}}div{{padding:44px 56px;border:1px solid #2a2320;position:relative}}s{{position:absolute;right:26px;top:20px;font:700 34px AL;color:#d9432f;text-decoration:none}}h1{{font-weight:400;line-height:1.05;-webkit-text-stroke:.012em currentColor;white-space:nowrap;word-spacing:-.1em}}hr{{border:0;height:5px;background:#a92c23;margin:16px 0 20px;width:440px;clip-path:polygon(0 50%,8% 0,92% 0,100% 50%,92% 100%,8% 100%)}}p{{line-height:1.3;opacity:.62}}p.s{{opacity:1;color:#fff3d6}}</style>"+''.join(f"<div style=\"font-family:'{f}'\"><s>{l}</s><h1 style='font-size:{132*k:.0f}px'>O CUJO</h1><hr><p class=s style='font-size:{50*k:.0f}px'>Nova partida</p><p style='font-size:{38*k:.0f}px'>Jogar online</p><p style='font-size:{38*k:.0f}px'>Manual, Mão, Coração</p></div>" for l,f,k in N));pg.wait_for_timeout(300);pg.screenshot(path='/home/claude/out/letras do menu.png')
