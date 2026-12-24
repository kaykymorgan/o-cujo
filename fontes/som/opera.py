from base import *
def opera():
    B=60/62;bar=4*B
    c1=[[((69,65,60,53),4)],[((67,64,60,52),2),((69,64,60,52),2)],[((69,65,62,50),2),((74,65,62,50),2)],[((74,65,62,46),3),((72,65,62,46),1)],[((72,65,60,45),4)],[((70,67,62,43),2),((69,65,62,43),2)],[((67,65,60,48),4)],[((67,64,60,48),4)]]
    H=[(38,(62,65,69)),(46,(62,65,70)),(41,(60,65,69)),(48,(60,64,67)),(43,(58,62,67)),(41,(62,65,69)),(45,(62,64,67)),(45,(61,64,67))]
    K=[(38,(57,62,65,69)),(46,(58,62,65,70)),(41,(57,60,65,72)),(40,(60,64,67,72)),(43,(58,62,67,74)),(46,(58,62,65,74)),(45,(57,62,64,69)),(45,(57,61,64,67))]
    F=[(46,(58,62,65,70)),(48,(55,60,64,67)),(38,(57,62,66,69)),(38,(57,62,66,74))]
    s2=[(69,2),(74,1.5),(76,.5),(77,3),(74,1),(72,1),(77,1),(81,2),(79,3),(76,1),(82,2),(81,1),(79,1),(81,2),(77,1),(74,1),(74,1),(76,1),(79,1.5),(77,.5),(76,3),(73,1)]
    s3=[(74,1),(77,1),(81,2),(82,3),(77,1),(81,1),(84,3),(79,2),(84,1),(82,1),(82,2),(86,2),(86,2),(84,1),(82,1),(81,2),(79,1),(76,1),(81,3),(79,1),(77,4),(76,4),(78,4),(74,4)]
    fim=28*bar;tail=fim+5;co=[];bx=[];st=[];hp=[];sop=[];hn=[];tm=[];org=[];sin=[];vd=[];oo=[]
    for i,l in enumerate(c1):# só o coro
        a=0
        for ns,d in l:
            for n in ns:co.append(((i*4+a)*B,n,d*B*1.0,104 if n>60 else 106))
            a+=d
        if i>=4:org.append((i*bar,l[0][0][3]-12,bar*1.02,60))
        if i in(0,4):sin.append((i*bar,77,6,58))
    t=8*4
    for p,d in s2:sop.append((t*B,p,d*B*1.0,102));t+=d
    for p,d in s3:sop.append((t*B,p,d*B*1.0,104));vd.append((t*B,p,d*B,84));t+=d
    for i,(r,c) in enumerate(H):
        T=(8+i)*bar;bx.append((T,r-(12 if r>45 else 0),bar*1.02,70));st+=[(T,n,bar*1.03,58) for n in c]
        for k,n in enumerate((c[0]-12,c[1]-12,c[2]-12,c[0],c[1],c[2],c[0]+12,c[2])*1):hp.append((T+k*B/2,n,B*2,64+(k==0)*14))
        if i>=4:oo+=[(T,n,bar*1.02,60) for n in c]
    for i,(r,c) in enumerate(K+F):
        T=(16+i)*bar;e=i>=8;lo=r-(12 if r>43 else 0)
        bx.append((T,lo,bar*1.02,64 if e else 92));org+=[] if e else [(T,lo,bar*1.02,84),(T,lo+12,bar*1.02,74)]+[(T,n,bar*1.02,62) for n in c]
        st+=[(T,n+(0 if e else 0),bar*1.03,60 if e else 96) for n in c];co+=[(T,n,bar*1.02,78 if e else 112) for n in c]+[(T,lo+12,bar*1.02,76 if e else 104)]
        if not e:
            hn+=[(T,c[0],bar*.98,84),(T,c[2],bar*.98,80)];tm+=[(T,lo+12 if lo<40 else lo,1.6,104),(T+3*B,lo+12 if lo<40 else lo,.6,64),(T+3.5*B,lo+12 if lo<40 else lo,.6,76)]
            for k in range(16):hp.append((T+k*B/4,(c+tuple(x+12 for x in c))[[0,1,2,3,4,5,6,7,6,5,4,3,2,3,2,1][k]],B*1.2,66+(k%4==0)*10))
        else:
            for k in range(8):hp.append((T+k*B/2,(c+tuple(x+12 for x in c))[k],B*3,60-k))
        if i in(0,2,4,8,10):sin.append((T,62 if i<8 else 74,6,96 if i<8 else 66))
    tm+=[(16*bar-2*B+k*B/8,45,.4,34+k*4.4) for k in range(16)]
    cv=[(0,112),(4*bar,124),(7*bar,108),(8*bar,110)]+[(16*bar-B,96),(16*bar,120),(24*bar,112),(25*bar,94),(27*bar,82)]
    al=[(8*bar,84),(12*bar,98),(15*bar,96),(16*bar,118),(23*bar,122),(24*bar,92),(27*bar,64)]
    vb=vibrato(sop)
    P=[(filt(stem(hz(co,.018,3),52,0,tail,cc=cv),95,6200),-18,0,.75),(filt(stem(sop,53,0,tail,cc=arco(sop,84,122),vib=vb),250,7800),-18.5,.06,.6),(filt(stem([(a+.012,n,d,v) for a,n,d,v in sop],85,0,tail,cc=arco(sop,70,112),vib=vb),400,7000),-30,.06,.7),
       (filt(stem(hz(vd,.015,3),40,0,tail,cc=arco(vd,60,110)),300,7000),-28,-.3,.7),(filt(stem(hz(st,.012,3),49,0,tail,cc=al),90,5600),-22.5,-.1,.6),(filt(stem(hz(bx,.008,2),43,0,tail,cc=arco(bx,88,116)),32,1500),-23.5,.1,.4),
       (filt(stem(hz(hp,.008,5),46,0,tail),110,7500),-27,.4,.6),(filt(stem(hz(hn,.012,3),60,0,tail,cc=arco(hn,80,112)),90,3200),-25,-.4,.65),(filt(stem(org,19,0,tail),35,3600),-28.5,0,.7),
       (filt(stem(hz(tm,.004,3),47,0,tail),30,2200),-23,.15,.55),(filt(stem(sin,14,0,tail),180,6500),-29,-.2,.95),(filt(stem(hz(oo,.02,3),53,0,tail,cc=[(0,92)]),160,4200),-28,0,.9)]
    return P,fim,sala(5.2,9,5200)
P,l,ir=opera();x=mix(P,l,ir,'D catedral',-18.5)
m=x.mean(1);print([round(float(20*np.log10(np.sqrt((c**2).mean()))),1) for c in np.array_split(m,14)])
# confere se a soprano canta a nota certa
for k in(8,12,18,21):
    a=int((k*4+.6)*60/62*SR);y=P[1][0][a:a+SR,:].mean(1);f=np.fft.rfft(y*np.hanning(len(y)),8*SR);h=np.fft.rfftfreq(8*SR,1/SR);print(k,round(float(69+12*np.log2(h[np.abs(f[:]).argmax()]/440)),2),end=' ')
