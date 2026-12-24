from base import *
IR=sala(3.6);IRs=sala(1.7,2,5200)
# ============ A. NOITE NA FLORESTA: lenta, grave, violoncelo ============
def noite():
    B=60/64;bar=4*B
    H=[(38,[62,65,69]),(38,[62,65,70]),(43,[62,67,70]),(43,[62,67,70]),(45,[61,64,69]),(38,[62,65,69]),(39,[63,67,70]),(45,[61,64,67])]
    n=24;fim=n*bar;tail=fim+3
    harpa=[];baixo=[];cordas=[];coro=[];tam=[];sino=[]
    for b in range(n):
        r,c=H[b%8];t=b*bar;pt=[r+12,c[0]-12+0,c[1]-12,c[2]-12,c[0],c[2]-12,c[1]-12,c[0]-12]
        for k,p in enumerate(pt):
            if b<2 and k%2:continue
            harpa.append((t+k*B/2,p,B*1.4,58+(14 if k==0 else 0)-(k%2)*8))
        baixo.append((t,r,bar*1.02,74));
        if b>=4:cordas+=[(t,x-(12 if x>66 else 0),bar*1.03,50 if b<16 else 62) for x in c]
        if b>=16:coro+=[(t,x,bar*1.03,66) for x in c]+[(t,r+12,bar*1.03,60)]
        if b>=8:
            tam+=[(t,41,1.5,84 if b<16 else 100)]
            if b%2:tam+=[(t+2.5*B,41,1,52),(t+3*B,41,1,62)]+([(t+3.5*B,41,1,76)] if b>=16 else [])
    M=[(0,57,3),(3,58,1),(4,57,2),(6,53,2),(8,55,3),(11,57,1),(12,58,2),(14,62,2),(16,61,3),(19,62,.5),(19.5,64,.5),(20,62,4),(24,58,1.5),(25.5,57,.5),(26,55,2),(28,57,2),(30,49,2)]
    cel=[(8*bar+a*B,p,d*B*.99,88) for a,p,d in M]+[(16*bar+a*B,p,d*B*.99,96) for a,p,d in M]
    V=[(0,69,4),(4,70,2),(6,69,2),(8,67,4),(12,70,2),(14,74,2),(16,73,4),(20,74,3),(23,72,1),(24,70,4),(28,69,2),(30,67,2)]
    vio=[(16*bar+a*B,p,d*B*.99,78) for a,p,d in V]
    for b in(0,8,16):sino.append((b*bar,50,6,88))
    P=[(filt(stem(hz(harpa),46,0,tail),90,5200),-27,-.35,.55),(filt(stem(baixo,43,0,tail,cc=arco(baixo,80,112)),35,1500),-25,0,.35),(filt(stem(cordas,49,0,tail,cc=[(0,78)]),110,3600),-30,.1,.6),
       (filt(stem(coro,52,0,tail,cc=[(0,92)]),140,4200),-27,0,.9),(filt(stem(hz(cel,.02,3),42,0,tail,cc=arco(cel)),70,4600),-20,.18,.55),(filt(stem(hz(vio,.02,3),40,0,tail,cc=arco(vio,48,104)),180,5600),-26,-.25,.8),
       (filt(stem(hz(tam,.006),116,0,tail),30,1600),-22,0,.5),(filt(stem(sino,14,8,tail),60,3000),-26,.3,.9)]
    return P,fim,IR
# ============ B. TAVERNA MALDITA: medieval, viola de arco, alaúde e tambor ============
def taverna():
    E=60/88/3;bar=6*E
    A=[[(74,2),(76,1),(77,2),(76,1)],[(74,2),(72,1),(67,3)],[(69,2),(71,1),(72,2),(71,1)],[(69,6)],[(74,2),(76,1),(77,2),(76,1)],[(79,2),(77,1),(76,3)],[(77,1),(76,1),(74,1),(73,2),(69,1)],[(74,6)]]
    Bm=[[(81,3),(77,2),(79,1)],[(79,2),(76,1),(72,3)],[(79,2),(77,1),(74,2),(71,1)],[(74,6)],[(81,3),(77,2),(79,1)],[(79,1),(77,1),(76,1),(72,3)],[(73,2),(76,1),(73,2),(69,1)],[(74,6)]]
    ca=[(50,53,57),(48,52,55),(50,53,57),(45,52,57),(50,53,57),(48,52,55),(45,49,52),(50,53,57)];cb=[(53,57,60),(48,52,55),(43,50,55),(50,53,57),(53,57,60),(48,52,55),(45,49,52),(50,53,57)]
    F=[(None,ca),(A,ca),(A,ca),(Bm,cb),(A,ca),(Bm,cb)];n=len(F)*8;fim=n*bar;tail=fim+3
    al=[];dul=[];rab=[];fla=[];bx=[];tb=[];pd=[];dr=[]
    for s,(M,H) in enumerate(F):
        for i in range(8):
            t=(s*8+i)*bar;c=H[i];lo=c[0]
            for k,p in enumerate((lo,c[1]+0,c[2],lo+12,c[2],c[1])):al.append((t+k*E,p,E*1.8,[92,60,66,84,60,64][k]))
            if s:al+=[(t+3*E+j*.012,x+12,E*2,58) for j,x in enumerate(c)]
            bx+=[(t,lo-12 if lo>45 else lo,E*2.6,92),(t+3*E,(lo+7-12) if lo+7-12>=36 else lo,E*2.2,72)]
            if s>=1:
                tb+=[(t,41,1,104),(t+3*E,45,1,76),(t+5*E,45,.6,60)]+([(t+2*E,45,.6,50)] if i%2 else [])
            if s>=2:pd+=[(t+k*E,54,.2,[70,28,36,58,28,44][k]) for k in range(6)]
            if M:
                a=0
                for p,d in M[i]:
                    x=(t+a*E,p,d*E*.96,92)
                    if s in(1,2,4,5):rab.append(x)
                    if s in(3,5,2):fla.append((x[0],p,d*E*.9,80))
                    if s==3:rab.append((x[0],({76:73,73:69}.get(p) if i==6 else None) or {81:77,79:76,77:74,76:72,74:71,72:69,71:67,69:65,73:69}[p],d*E*.96,62))
                    if s in(2,4,5) :dul.append((x[0],p,d*E,66))
                    a+=d
    dr=[(b*2*bar,x,2*bar*1.01,70) for b in range(n//2) for x in(38,45)]
    P=[(filt(stem(hz(al,.007),24,0,tail),80,6500),-23,-.3,.35),(filt(stem(hz(dul,.008),15,0,tail),200,7000),-31,.4,.45),(filt(stem(hz(rab,.014,5),110,0,tail,cc=[(0,104)]),170,6000),-21,.2,.45),
       (filt(stem(hz(fla,.012,4),74,0,tail,cc=[(0,100)]),300,7500),-27,-.2,.6),(filt(stem(hz(bx,.006),32,0,tail),35,1800),-24,0,.18),(filt(stem(hz(tb,.006),117,0,tail),45,3000),-23,.05,.4),(filt(stem(hz(tb,.006,3),116,0,tail),30,900),-25,0,.3),
       (filt(stem(hz(pd,.006,5),0,0,tail,drum=True),2500,9000),-35,.45,.3),(filt(stem(dr,42,0,tail,cc=[(0,70)]),45,900),-32,0,.3)]
    return P,fim,IRs
# ============ C. VALSA MACABRA: caixinha de música, pizzicato, fagote e coro ============
def valsa():
    B=60/136;bar=3*B
    Ha=[(38,(62,65,69)),(45,(62,65,69)),(43,(62,67,70)),(38,(62,67,70)),(45,(61,64,67)),(40,(61,64,70)),(38,(62,65,69)),(45,(62,65,69)),(46,(62,65,70)),(43,(62,67,70)),(45,(62,65,69)),(41,(62,65,69)),(40,(64,67,70)),(45,(61,64,67)),(38,(62,65,69)),(38,(62,65,69))]
    Ma=[[(74,2),(73,1)],[(74,1),(77,1),(81,1)],[(82,2),(81,1)],[(79,3)],[(76,2),(75,1)],[(76,1),(79,1),(82,1)],[(81,2),(80,1)],[(77,3)],[(86,2),(82,1)],[(79,1),(82,1),(86,1)],[(81,2),(77,1)],[(74,3)],[(76,1),(79,1),(82,1)],[(85,2),(82,1)],[(86,3)],[(74,3)]]
    Hb=[(41,(60,65,69)),(48,(60,64,67)),(38,(62,65,69)),(45,(61,64,69)),(46,(62,65,70)),(41,(60,65,69)),(43,(62,67,70)),(45,(61,64,69))]*2
    Mb=[(81,3),(79,3),(77,3),(76,3),(74,3),(72,3),(70,3),(73,3),(81,3),(84,3),(81,3),(76,3),(77,3),(72,3),(70,3),(69,3)]
    S=[('i',Ha[:8]),('a',Ha),('a2',Ha),('b',Hb),('a3',Ha)];bars=sum(len(h) for _,h in S);fim=bars*bar;tail=fim+3
    cx=[];pz=[];fg=[];co=[];cel=[];cv=[];cd=[];tm=[];tr=[];cl=[];b0=0;sin=[]
    for nm,H in S:
        for i,(r,c) in enumerate(H):
            t=(b0+i)*bar
            pz+=[(t,r+(12 if r<41 else 0),B*.8,96)]+[(t+k*B+j*.004,x-(0 if x<67 else 12),B*.5,66-6*(k==2)) for k in(1,2) for j,x in enumerate(c)]
            if nm!='i':fg.append((t,r if r>=41 else r+12,B*.55,88));cv+=[(t+k*B,x,B*.6,46) for k in(1,2) for x in c] if nm!='b' else []
            if nm in('a','a2','a3'):
                a=0
                for p,d in Ma[i]:
                    cx.append((t+a*B,p+12 if nm!='a2' else p+12,d*B*1.6,84))
                    if nm!='a':cl.append((t+a*B,p-12,d*B*.93,84))
                    if nm=='a3':sin.append((t+a*B,p,d*B*.98,74))
                    a+=d
            if nm=='i' and i%2==0:cx.append((t,86 if i%4==0 else 81,bar*2,64));cx.append((t+B,82 if i%4==0 else 85,bar,44))
            if nm=='b':
                p,d=Mb[i];co+=[(t,p-12,d*B*1.02,80),(t,p-{84:17,69:17,76:15,77:15,72:15,70:15,79:15}.get(p,16),d*B*1.02,64)];cd+=[(t,x-12 if x>64 else x,bar*1.03,60) for x in c]
                cel+=[(t+k*B/2,x,B,56) for k,x in enumerate((c[0]+12,c[1]+12,c[2]+12,c[0]+24,c[2]+12,c[1]+12))]
            if nm in('a2','b','a3'):tm+=[(t,45 if i%2==0 else 41,1,72)]
            if nm=='a3':cd+=[(t,x-12 if x>64 else x,bar*1.02,54) for x in c]+[(t,r+12,bar*1.02,58)];co+=[(t,x,bar*1.02,54) for x in c]
        b0+=len(H)
    P=[(filt(stem(hz(cx,.01),10,0,tail),500,9000),-23,.25,.55),(filt(stem(hz(cx,.01),8,0,tail),300,7000),-29,.1,.5),(filt(stem(hz(pz,.007),45,0,tail),60,5500),-22,-.15,.45),(filt(stem(hz(fg,.008),70,0,tail,cc=[(0,100)]),60,3200),-28,-.35,.35),
       (filt(stem(hz(cv,.006),6,0,tail),200,5200),-34,.45,.35),(filt(stem(hz(cl,.014,4),71,0,tail,cc=[(0,100)]),120,5200),-24,.3,.45),(filt(stem(hz(sin,.012,4),40,0,tail,cc=[(0,92)]),180,6000),-26,-.3,.6),
       (filt(stem(co,52,0,tail,cc=[(0,98)]),130,4600),-24,0,.85),(filt(stem(cd,49,0,tail,cc=[(0,84)]),90,4000),-31,-.1,.6),(filt(stem(hz(cel,.006),46,0,tail),200,6500),-28,.35,.55),(filt(stem(hz(tm,.005),47,0,tail),30,1800),-26,0,.45)]
    return P,fim,sala(2.4,3,4600)
for nm,f in(('A noite na floresta',noite),('B taverna maldita',taverna),('C valsa macabra',valsa)):
    if len(sys.argv)>1 and nm[0] not in sys.argv[1]:continue
    P,l,ir=f()
    mix(P,l,ir,nm)
