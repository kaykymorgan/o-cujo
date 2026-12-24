import re
src=open('cen12.py').read();exec(src[:src.index("salva([(")])  # peças do cemitério e da capela
miolo=lambda s:re.search(r'<g filter="url\(#col\)">(.*)</g></svg>$',s,re.S)[1]
OS='#b3a888';OS2='#a3977a';RS=['#9a3441','#c57d7c','#7d2a36'];VI='#4b5638'
def cranio(x,y,k,a=0,ro=0,vira=1):
    # caveira de três quartos, com rosas no lugar do que faltar
    g=S('M-46 6Q-58-52 -8-66Q50-70 56-14Q58 10 42 22L40 44Q22 54 2 50L-6 38Q-30 38-36 26Q-44 20-46 6Z',OS,3,((8,-66,58,50),64,8,.7))
    g+=S('M-34-8Q-32-28-14-26Q0-22-2-4Q-6 12-22 10Q-34 6-34-8Z',INK,2.6)+S('M14-6Q14-26 32-24Q46-18 42-2Q36 12 24 10Q14 6 14-6Z',INK,2.6)+S('M2 12L-4 26 8 27Z',INK,2.2)
    g+=L('M-2 38V50M8 37V52M18 36V52M28 34V50M-6 38Q16 32 40 32',2.4)+L('M-30-46q10-8 20-4M40 10q8-2 10-8',2)
    if ro&1:g+=rose(-18,-8,.34,RS[0])
    if ro&2:g+=rose(-24,-54,.5,RS[0],20)+rose(12,-66,.58,RS[1])+rose(44,-46,.46,RS[2],40)+leaf(-44,-42,-60,.6,VI)+leaf(62,-34,60,.6,VI)
    if ro&4:g+=rose(28,-8,.32,RS[1])
    return G(f'translate({x} {y}) rotate({a}) scale({k*vira} {k})',g)
def costelas(x,y,k):
    g=S('M-7-60H7V74H-7Z',OS2,2.6)
    for i,(w,yy) in enumerate(((44,-44),(54,-22),(56,0),(50,22),(38,44))):
        for s in(-1,1):g+=S(f'M{s*6} {yy-5}Q{s*w} {yy-16} {s*w} {yy+12}Q{s*(w-4)} {yy+26} {s*(w-20)} {yy+25}Q{s*(w-9)} {yy+16} {s*(w-10)} {yy+8}Q{s*(w-12)} {yy-4} {s*6} {yy+6}Z',OS,2.5)
    g+=S('M-4-62Q-40-74-66-58Q-70-48-60-48Q-36-58-4-50ZM4-62Q40-74 66-58Q70-48 60-48Q36-58 4-50Z',OS,2.5)
    return G(f'translate({x} {y}) scale({k})',g)
def busto(x,y,k,v=1):return G(f'translate({x} {y}) scale({k*v} {k})',costelas(0,64,.92)+vine([(-70,130),(-40,84),(20,96),(44,50),(8,30)],6,VI,24,8)+rose(-30,76,.56,RS[1])+rose(30,98,.6,RS[0],30)+rose(40,40,.42,RS[2])+leaf(6,72,40,.6,VI)+cranio(4,-46,.92,-6,3))
def mariposa(x,y,k,a=0):return G(f'translate({x} {y}) rotate({a}) scale({k})',''.join(G(f'scale({s} 1)',S('M2-4Q20-34 44-26Q48-6 26 4Q10 8 2 2Z','#b59a72',2.4,((4,-30,46,4),40,7,.5))+S('M2 2Q24 4 30 22Q18 32 8 20Q2 12 2 2Z','#8f7452',2.2)+dot(30,-16,4,INK)+dot(18,16,2.6,INK)) for s in(-1,1))+S('M-3-10Q0-16 3-10L2 18Q0 22-2 18Z',DARK,2)+L('M-1-13Q-6-24-12-26M1-13Q6-24 12-26',1.8))
W,H,W2,H2=1600,480,1600,900
art.rnd.seed(41);R.seed(17);s=F(f'M0 0H{W}V{H}H0Z','#23222a')
for i,y in enumerate(range(0,440,46)):s+=L(f'M0 {y}H{W}',2.2,'#141318')+''.join(L(f'M{x} {y}v46',2.2,'#141318') for x in range(-40+(i%2)*58,W,116))
s+=hatch(f'M0 0H{W}V{H}H0Z',(0,0,W,H),14,18,1.3,'#34333d',.45,4)
def nicho(x,y,w,h):d=f'M{x-w/2} {y}V{y-h+w/2}Q{x-w/2} {y-h} {x} {y-h}T{x+w/2} {y-h+w/2}V{y}Z';d2=f'M{x-w/2-16} {y+4}V{y-h+w/2}Q{x-w/2-16} {y-h-18} {x} {y-h-18}T{x+w/2+16} {y-h+w/2}V{y+4}Z';return S(d2,'#4b4a50',3,((x-w/2-16,y-h-18,x+w/2+16,y),76,9,.6))+S(d,'#0e0d11',3)
for x in(96,268,548,1052,1268,1470):s+=nicho(x,440,150 if x not in(548,1052) else 112,232)
s+=busto(96,318,1.08)+busto(1268,318,1.08,-1)+busto(1470,318,1.08)
s+=''.join(cranio(x,y,k,a,r,v) for x,y,k,a,r,v in((268,400,.92,-4,2,1),(230,414,.6,14,0,-1),(312,416,.62,-10,1,1),(268,318,.74,0,1,-1),(548,402,.86,4,2,-1),(548,320,.7,-6,4,1),(1052,402,.86,-4,2,1),(1052,320,.7,6,4,-1)))
s+=''.join(L(f'M{x-w/2} 352H{x+w/2}',5,'#4b4a50') for x,w in((268,150),(548,112),(1052,112)))
# lua com coroa de rosas e crânios
mx,my,mr=800,318,122
s+=dot(mx,my,mr+56,'#17161b')+circ(mx,my,mr,'#c2bd96',3.4,((mx-mr,my-mr,mx+mr,my+mr),58,13,.45))
P=[(mx+math.cos(t)*(mr+14),my+math.sin(t)*(mr+14)) for t in[i*math.pi/12 for i in range(25)]];s+=vine(P,9,VI,24,11)
for i in range(24):
    t=i*math.pi/12+.06
    if i%2:s+=leaf(mx+math.cos(t)*(mr+16),my+math.sin(t)*(mr+16),math.degrees(t)+90+R.choice([-34,34]),.95,'#56613f')
for i in range(12):
    t=i*math.pi/6;x,y=mx+math.cos(t)*(mr+16),my+math.sin(t)*(mr+16);s+=cranio(x,y,.44,math.degrees(t)+90,0) if i%3==0 else rose(x,y,.76 if i%3==1 else .66,RS[i%3-1],i*31)
s+=F(f'M0 {H}V446H{W}V{H}Z','#0f0e12')+L(f'M0 446H{W}',3.4)
s+=vine([(-10,250),(70,214),(180,196),(290,208),(400,180),(500,196),(590,176)],8,VI,28,11)+vine([(1610,240),(1530,208),(1410,196),(1300,186),(1180,200),(1080,182),(1010,196)],8,VI,28,11)
s+=''.join(leaf(x,y,a,.8,'#56613f') for x,y,a in((120,204,30),(230,200,150),(350,192,20),(450,188,170),(1480,202,-30),(1350,190,200),(1240,194,-20),(1130,190,190)))
s+=''.join(rose(x,y,k,c,a) for x,y,k,c,a in((182,198,.62,RS[0],0),(398,182,.66,RS[1],30),(590,178,.54,RS[0],10),(1410,198,.66,RS[0],0),(1180,200,.62,RS[1],20),(1012,196,.52,RS[2],0),(20,440,.7,RS[1],0),(172,446,.6,RS[2],30),(366,446,.66,RS[0],10),(450,450,.52,RS[1],0),(1160,448,.62,RS[0],0),(1366,448,.66,RS[1],20),(1580,440,.7,RS[0],0)))
s+=mariposa(408,300,1,-16)+mariposa(1162,296,1.05,18)+mariposa(1372,268,.7,-24)
MIX=svg(W,H,s)
# mesa: laje com espinhos, pétalas e ossos
art.rnd.seed(47);R.seed(23);t=miolo(LAJE)+f'<path d="M0 0H{W2}V{H2}H0Z" fill="#5a1f3a" opacity=".4"/>'
VM='#414a2c';A=['#64222d','#7f454c','#5a1f2a'];sh=lambda x,y:x+(205+y*.075)*(1 if x<800 else -1)
t+=vine(E1([(-20,60),(120,130),(90,300),(190,430),(110,600),(220,760),(160,920)]),13,VM,34,15)+vine(E2([(1620,40),(1490,120),(1520,290),(1410,420),(1500,600),(1390,760),(1450,920)]),13,VM,34,15)
t+=''.join(leaf(sh(x,y),y,a,1.15,'#485234') for x,y,a in((100,250,-60),(176,400,60),(120,560,-50),(214,720,70),(1510,240,60),(1420,400,-60),(1490,560,50),(1400,740,-70)))
osso=lambda x,y,a,k:G(f'translate({x} {y}) rotate({a}) scale({k})',S('M-52 -7H52Q58 -22 70 -16Q80 -8 70 0Q80 8 70 16Q58 22 52 7H-52Q-58 22 -70 16Q-80 8 -70 0Q-80 -8 -70 -16Q-58 -22 -52 -7Z','#8d8474',2.6,((-60,2,60,16),10,6)))
t+=osso(520,330,-28,.6)+osso(1092,620,34,.62)+osso(1124,664,-14,.46)
t+=''.join(rose(sh(x,y),y,k,c,a) for x,y,k,c,a in((112,140,.76,A[0],0),(186,436,.84,A[1],20),(216,764,.8,A[0],40),(1492,130,.76,A[1],10),(1412,428,.84,A[0],30),(1396,764,.8,A[1],0)))
t+=''.join(G(f'translate({x} {y}) rotate({a}) scale({k})',S('M0 0Q-16-10-12-26Q0-40 13-25Q15-9 0 0Z',c,2.2,((-14,-36,14,0),60,6,.6))) for x,y,a,k,c in((560,240,30,.9,'#7d3540'),(640,640,120,1,A[0]),(980,250,200,.9,'#7d3540'),(1060,560,70,.95,A[1]),(780,780,160,.9,A[1])))
TAB=svg(W2,H2,t)
salva([('ui_cripta',MIX,W,H,82,.2),('ui_lajerosa',TAB,W2,H2,78,.14)])
D_=Image.new('RGB',(1600,1390));D_.paste(Image.open('/tmp/ui_cripta.png').convert('RGB'),(0,0));D_.paste(Image.open('/tmp/ui_lajerosa.png').convert('RGB'),(0,485));D_.save('/tmp/A.png')
