# Arenas de Caçadores e Feras com as outras: ossada da fera (mortos) e mata de espinhos (rosas)
import re,sys
src=open('cen12.py').read();exec(src[:src.index("salva([(")])
msrc=open('cenario.py').read();exec(msrc[msrc.index('def olhos('):msrc.index('# ---- mata')])
exec(msrc[msrc.index('def garra('):msrc.index('def osso(')])
mx_=open('cenmix.py').read();exec(mx_[mx_.index("miolo=lambda"):mx_.index("# lua com coroa")].split('W,H,W2,H2=1600')[0])
W,H,W2,H2=1600,480,1600,900;PT='#0b0c0f';OF='#8f8570';OE='#6f6757'
def caveira(x,y,k,a=0,fl=0,ch=1,c=OF): # crânio de fera, de frente
    g=''
    if ch:g+=''.join(G(f'scale({s} 1)',S('M22-40Q66-50 60-104Q92-62 74-30Q58-10 32-22Z',OE,2.8,((22,-104,90,-10),40,8,.6))) for s in(-1,1))
    g+=S('M-32-40Q-50-20-42 6Q-36 22-21 27L-15 64Q0 78 15 64L21 27Q36 22 42 6Q50-20 32-40Q0-56-32-40Z',c,3,((2,-50,48,74),66,8,.7))
    g+=''.join(G(f'scale({s} 1)',S('M36-10L9 5Q10 20 24 17Q37 11 36-10Z',INK,2.4)+S('M4 66L9 92 15 62Z','#b8ab8c',2.2)) for s in(-1,1))+S('M-8 46Q0 37 8 46L3 58H-3Z',INK,2)+L('M0-50Q-4-30 1-14M-10 22Q0 28 10 22',2)
    if fl:g+=rose(-26,-42,.5,'#9a3441')+rose(4,-54,.62,'#c57d7c',20)+rose(32,-40,.46,'#7d2a36',40)+leaf(-46,-34,-60,.6,'#4b5638')+leaf(50,-32,60,.6,'#4b5638')+(rose(22,4,.3,'#9a3441') if fl>1 else '')
    return G(f'translate({x} {y}) rotate({a}) scale({k})',g)
def lua(sky):
    mx,my,mr=800,318,134;d=lambda x,y,r,q=1:f'M{x-r} {y}a{r} {r*q:.0f} 0 1 0 {2*r} 0a{r} {r*q:.0f} 0 1 0 {-2*r} 0Z'
    return dot(mx,my,mr+36,sky[0])+dot(mx,my,mr+17,sky[1])+S(d(mx,my,mr),'#a8352a',3.4,((mx-mr,my-mr,mx+mr,my+mr),58,12,.6))+''.join(S(d(x,y,r,.82),'#8a2822',2.2,((x-r,y-r,x+r,y+r),58,8,.6)) for x,y,r in((716,258,20),(884,276,26),(858,216,13),(700,340,16),(906,356,17),(770,206,9)))
def morro(y,f,sd,c):R.seed(sd);return F(f'M0 {y}'+''.join(f'q100 {R.uniform(-30,-8):.0f} 200 {R.uniform(-6,8):.0f}' for _ in range(9))+f'V{H}H0Z',f)+hatch(f'M0 {y-30}H{W}V{H}H0Z',(0,y,W,y+70),2,10,1.3,c,.45,4)
# ================= mortos + feras
art.rnd.seed(61);R.seed(7);s=F(f'M0 0H{W}V{H}H0Z','#1c2223')+hatch(f'M0 0H{W}V{H}H0Z',(0,0,W,H),3,15,1.5,'#2c3636',.6,5)+lua(('#2a1c1e','#451f20'))
s+=morro(398,'#242c2c',2,'#364342');R.seed(21);s+=''.join(arvore(x,424,h,'#273030') for x,h in((40,330),(1562,340),(470,240),(1128,240)))
# costelas gigantes: saem da terra e fecham em volta da lua
def costela(x,alt,inc,w,sd):
    b=450;tx,ty=x+inc,b-alt;ox=x-inc*.42
    d=f'M{x-w} {b}Q{ox-w*1.1:.0f} {b-alt*.62:.0f} {tx:.0f} {ty:.0f}Q{ox+w*1.2:.0f} {b-alt*.56:.0f} {x+w} {b}Z';return S(d,OF,3.4,((min(x-w,ox-w,tx),ty,max(x+w,ox+w,tx),b),78 if inc>0 else 102,10,.65))+L(f'M{x-w*.2:.0f} {b-alt*.2:.0f}q{-inc*.1:.0f} -18 {-inc*.12:.0f} -34M{x+w*.3:.0f} {b-alt*.3:.0f}q{-inc*.06:.0f} -10 {-inc*.08:.0f} -22',2,'#4e483b')
for i,(dx,al,inc,w) in enumerate(((520,150,70,13),(424,196,96,16),(322,232,120,18),(214,212,86,16))):
    s+=costela(800-dx,al,inc,w,i)+costela(800+dx,al,-inc,w,i)
s+=morro(430,'#1a2020',5,'#2a3333')
s+=''.join(lap(x,458,w,h,'#4a5653',a,t) for x,w,h,a,t in((60,70,116,-9,2),(168,66,140,7,1),(560,58,82,-12,0),(1042,58,84,10,2),(1436,66,138,-8,1),(1546,70,112,8,0)))
# lápide partida e cova arranhada
s+=G('translate(330 458) rotate(8)',S('M-34 0V-64L-18-52-6-72 8-54 22-70 34-50V0Z','#4a5653',2.8,((-34,-72,34,0),70,8,.6)))+G('translate(1270 458) rotate(-7)',S('M-34 0V-50L-20-68-8-52 6-74 20-56 34-66V0Z','#4a5653',2.8,((-34,-72,34,0),70,8,.6)))
def mao(x,y,k,a):return G(f'translate({x} {y}) rotate({a}) scale({k})',S('M-9 40L-10 4Q-26-6-30-24Q-24-28-20-22L-11-10-14-44Q-8-50-5-42L-2-14 2-50Q8-54 11-46L9-14 20-40Q27-42 27-34L16-2Q14 8 11 14L10 40Z','#7d7562',2.6,((0,-50,28,40),70,7,.6))+L('M-10-12h8M3-16h7M12-12l7 3',1.8))
s+=mao(238,430,.74,-12)+mao(1366,432,.74,14)
s+=''.join(F(f'M{x-3} 470L{x-2} {y+30}H{x+3}L{x+4} 470Z','#0a0c0c')+caveira(x,y,k,a) for x,y,k,a in((112,318,.62,-6),(1492,322,.62,7)))
s+=olhos(420,404,.8)+olhos(1184,408,.8)+olhos(28,398,.7)+olhos(1590,402,.7)
s+=F(f'M0 {H}V446'+''.join(f'q{a/2:.0f} {-b} {a} 0' for a,b in((90,14),(120,20),(80,12),(140,22),(110,16),(150,18),(120,18),(160,20),(100,14),(140,22),(110,16),(150,18),(130,16)))+f'V{H}Z',PT)
A1=svg(W,H,s)
osso=lambda x,y,a,k,c='#857c69':G(f'translate({x} {y}) rotate({a}) scale({k})',S('M-52 -7H52Q58 -22 70 -16Q80 -8 70 0Q80 8 70 16Q58 22 52 7H-52Q-58 22 -70 16Q-80 8 -70 0Q-80 -8 -70 -16Q-58 -22 -52 -7Z',c,2.6,((-60,2,60,16),10,6)))
def garras(l):return ''.join(garra(*g) for g in l)
art.rnd.seed(67);t=miolo(LAJE)+f'<path d="M0 0H{W2}V{H2}H0Z" fill="#1a1012" opacity=".34"/>'+garras(((340,300,22,1),(1262,640,-26,1.05),(700,800,84,.8)))
t+=osso(1120,190,28,.7)+osso(1158,226,-20,.52)+osso(470,690,-32,.66)+G('translate(436 742) scale(1)',osso(0,0,18,.5))+caveira(1216,300,.62,16,0,1,'#756d5b')+caveira(392,600,.56,-14,0,0,'#756d5b')
A1M=svg(W2,H2,t)
# ================= rosas + feras
VI='#435030';RS=['#8f2c3a','#b9656a','#6f2430']
art.rnd.seed(71);R.seed(9);s=F(f'M0 0H{W}V{H}H0Z','#241820')+hatch(f'M0 0H{W}V{H}H0Z',(0,0,W,H),3,15,1.5,'#382530',.6,5)+lua(('#331820','#4e1c22'))
s+=morro(396,'#2c1e27',2,'#432e3a');R.seed(21);s+=''.join(arvore(x,424,h,'#33232d') for x,h in((190,290),(330,350),(470,250),(1110,260),(1250,340),(1410,290)))
s+=morro(426,'#1f151c',5,'#35242d');R.seed(8);s+=''.join(arvore(x,458,h,PT,'#2e2229') for x,h in((40,520),(262,470),(420,390),(1185,400),(1340,480),(1560,520)))
def mato(pts,w=9):return vine(pts,w,VI,26,12)
def esp(l):return [(1600-x,y) for x,y in l]
g1=[(40,470),(24,400),(62,340),(34,280),(84,226),(170,212),(262,240),(350,206),(430,232),(520,196),(590,206)];g2=[(262,470),(280,410),(244,350),(276,300),(250,250)];g3=[(420,470),(404,420),(440,370),(414,320),(436,268)]
for g in(g1,g2,g3):s+=mato(g)+mato(esp(g))
for x,y,a in((58,372,60),(110,220,20),(210,224,160),(310,222,-20),(392,220,30),(470,212,10),(262,380,70),(262,322,-60),(424,396,70),(426,344,-60)):s+=leaf(x,y,a,.85,'#4f5d38')+leaf(1600-x,y,180-a,.85,'#4f5d38')
for i,(x,y,k) in enumerate(((36,284,.74),(84,226,.62),(262,240,.72),(430,232,.66),(590,206,.56),(248,352,.6),(438,370,.62),(60,342,.56),(350,206,.52))):s+=rose(x,y,k,RS[i%3],i*33)+rose(1600-x,y,k,RS[(i+1)%3],i*47)
s+=caveira(160,330,.8,-5,2)+caveira(1440,330,.8,5,1)+caveira(556,366,.56,6,1)+caveira(1044,366,.56,-6,2)
# moita de espinhos no chão, com olhos dentro
R.seed(31)
for x0,x1 in((-10,620),(980,1610)):
    P=[(x0+(x1-x0)*i/9,448+R.uniform(-34,10)) for i in range(10)];s+=vine(P,8,'#39442a',22,14)
s+=''.join(rose(x,y,k,RS[i%3],i*29) for i,(x,y,k) in enumerate(((22,442,.72),(116,452,.6),(214,440,.66),(330,450,.7),(488,444,.62),(598,454,.5),(1006,452,.52),(1110,446,.66),(1268,450,.7),(1390,440,.62),(1492,452,.66),(1584,440,.72))))
s+=olhos(350,392,.95)+olhos(1236,390,.95)+olhos(484,398,.75)+olhos(1108,396,.75)+olhos(92,404,.8)+olhos(1512,400,.8)
s+=F(f'M0 {H}V462H{W}V{H}Z',PT)
A2=svg(W,H,s)
MESA=miolo((lambda e:(exec(msrc[msrc.index('# ---- mesa queimada'):msrc.index('def garra(')],globals()),t)[1])(0)) if False else None
exec(msrc[msrc.index('# ---- mesa queimada'):msrc.index('def garra(')])
t+=f'<path d="M0 0H{W2}V{H2}H0Z" fill="#4a1c28" opacity=".3"/>'+garras(((356,560,24,1.05),(1262,420,-28,1)))
sh=lambda x,y:x+(205+y*.075)*(1 if x<800 else -1);VM='#3a4529';A=['#64222d','#7f454c','#5a1f2a']
t+=vine(E1([(-20,60),(120,130),(90,300),(190,430),(110,600),(220,760),(160,920)]),13,VM,34,15)+vine(E2([(1620,40),(1490,120),(1520,290),(1410,420),(1500,600),(1390,760),(1450,920)]),13,VM,34,15)
t+=vine([(330,470),(376,520),(344,590),(388,650)],7,VM,20,9)+vine([(1290,330),(1244,390),(1282,450),(1236,510)],7,VM,20,9)
t+=''.join(leaf(sh(x,y),y,a,1.15,'#485234') for x,y,a in((100,250,-60),(176,400,60),(120,560,-50),(214,720,70),(1510,240,60),(1420,400,-60),(1490,560,50),(1400,740,-70)))
t+=''.join(rose(sh(x,y),y,k,c,a) for x,y,k,c,a in((112,140,.76,A[0],0),(186,436,.84,A[1],20),(216,764,.8,A[0],40),(1492,130,.76,A[1],10),(1412,428,.84,A[0],30),(1396,764,.8,A[1],0)))+rose(388,646,.5,A[0],10)+rose(1236,512,.5,A[1],10)
t+=''.join(G(f'translate({x} {y}) rotate({a}) scale({k})',S('M0 0Q-16-10-12-26Q0-40 13-25Q15-9 0 0Z',c,2.2,((-14,-36,14,0),60,6,.6))) for x,y,a,k,c in((560,240,30,.9,'#7d3540'),(640,660,120,1,A[0]),(980,250,200,.9,'#7d3540'),(1050,580,70,.95,A[1]),(790,790,160,.9,A[1])))+osso(1104,700,30,.6)+osso(500,330,-24,.56)
A2M=svg(W2,H2,t)
salva([('ui_ossada',A1,W,H,82,.2),('ui_lajegarra',A1M,W2,H2,78,.14),('ui_matarosa',A2,W,H,82,.2),('ui_mesarosa',A2M,W2,H2,78,.14)])
D_=Image.new('RGB',(1600,970))
for i,(a,b) in enumerate((('ui_ossada','ui_lajegarra'),('ui_matarosa','ui_mesarosa'))):
    D_.paste(Image.open(f'/tmp/{a}.png').convert('RGB'),(0,i*485)) if 0 else None
    D_.paste(Image.open(f'/tmp/{a}.png').convert('RGB').resize((1060,318)),(0,i*485));D_.paste(Image.open(f'/tmp/{b}.png').convert('RGB').resize((535,301)),(1065,i*485))
D_.save('/tmp/A.png')
