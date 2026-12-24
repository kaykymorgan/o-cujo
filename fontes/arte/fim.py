from regrasbase import *
from regrasbase import fig as _f
fx,fy=1270,850
POS=[(735,1005,.58),(905,860,.49),(1085,765,.42),(1455,765,.42),(1635,860,.49),(1800,1005,.58)]
XX_=lambda z=40:sv(C(20,20,17,'#7c6f68',2.6)+L('M13 13L27 27M27 13L13 27',4.6,'#fff3d6'),'0 0 40 40',z,z,1)
def intc(x,y,a,n,alvo,ok,sd,venc):
    w,hh=164,176
    c=pap(w,hh,f'<div style="display:grid;justify-items:center;width:{w-30}px;height:{hh-28}px;align-content:start"><div style="width:{w-32}px;height:84px;background:url({im(a,240,ART)}) 50% 30%/cover;outline:2.6px solid #1d1916"></div><div class=a style="font-size:25px;color:{V};margin-top:{10 if alvo else 20}px;white-space:nowrap">{n}</div><div style="font:700 20px/1.1 AL;margin-top:4px">{alvo}</div></div>',cls='pl',seed=sd,rot=((sd*7)%5-2)*1.1)
    g='filter:drop-shadow(0 0 20px #ff9a4a)' if venc else 'filter:brightness(.66)'
    return f'<div class=w style="left:{x-w/2}px;top:{y-hh}px;{g}">{c}<div class=w style="right:-14px;top:-14px">{'' if ok is None else CK(42) if ok else XX_(42)}</div></div>'
def nome(x,y,n,venc,sub=''):
    fs=30;w=int(len(n)*fs*.56+46);return f'<div class=w style="left:{x}px;top:{y}px;transform:translateX(-50%);display:grid;justify-items:center">{pap(w,60,f"<span class=a>{n}</span>","#f0dfae" if venc else "#a89d88","pl",fs=fs,seed=len(n)+3)}</div>'
def tela(arq,fogo,js,titulo,frase,sub,cor,ve,ex='',amb=.74,botao='Jogar de novo'):
    b=np.asarray(Image.open(SF if fogo else SN).convert('RGB')).astype(np.float32)/255;b=b.copy();h=''
    if not fogo:b=b*np.array([.62,.5,.52],np.float32)
    if fogo:glow(b,fx,fy+40,620,(1,.52,.2),.62,300)
    fe=0
    for j in sorted(js,key=lambda j:POS[j['p']][1]):
        x,y,s=POS[j['p']]
        if fogo and not fe and y>fy:fogo_(b,fx,fy,.95);fe=1
        if j['m']:fantasma(b,j['f'],x,y,s)
        elif j['v']:
            glow(b,x,y-330*s,400*s,(1,.72,.35),.42);poe(b,j['f'],x,y,s,fx if fogo else None,amb=1.0)
        else:poe(b,j['f'],x,y,s,fx if fogo else None,amb=.42,q=.2)
        T_=y-(692-66)*s-(26*s if j['m'] else 0)
        h+=intc(x,T_-16-(44 if j['v'] else 0),j['a'],j['i'],j['t'],j['ok'],j['p']+3,j['v'])+nome(x,y+2,j['n'],j['v'])
        if j['v']:h+=f'<div class=w style="left:{x-36}px;top:{T_-52}px">{CO(72)}</div>'
    if fogo and not fe:fogo_(b,fx,fy,.95)
    if fogo:glow(b,fx,fy-57,310,(1,.55,.2),.42)
    else:
        for x in(1243,1297):glow(b,x-22,232,44,(1,.5,.25),.85)
        b[:]=b
    h+=f'<style>.pp .ic{{display:block}}</style><div class=w style="left:90px;top:200px;width:560px"><div class=a style="font-size:150px;color:{cor}">{titulo}</div><div style="font:700 42px/1.24 AL;margin-top:26px;color:#f3e3c9;width:500px;text-wrap:balance">{frase}</div><div style="font:700 30px/1.2 AL;margin-top:16px;color:#c9b496">{sub}</div><div style="margin-top:56px">{bot(430,116,botao,56)}</div></div><div class=w style="left:90px;top:986px">{pap(270,64,"<span class=a>Menu inicial</span>",cls="pl",fs=34,seed=9)}</div>{ex}'
    return pag(arq,1920,1080,b,h,ve)
J=lambda p,f,n,a,i,t,ok,v=0,m=0:dict(p=p,f=f,n=n,a=a,i=i,t=t,ok=ok,v=v,m=m)
VE='linear-gradient(90deg,#08060ae6 0,#08060ab0 24%,#08060a00 38%)'
A=tela('fim ritual',1,[J(0,'voce','Kayky','juramento','Juramento','Ana',1,1),J(1,'zefa','Ana','cobica','Cobiça','',1,1),J(2,'lurdes','Bia','contrato','Contrato','Rafa',0),J(3,'caetana','Duda','vinganca','Vingança','Kayky',0,0,1),J(4,'tiao','Leo','heresia','Heresia','',0),J(5,'bento','Rafa','ruina','Ruína','',0,0,1)],'Vitória',f'Kayky e Ana completaram o {Y("ritual")}','7 rodadas, 3 selos','#fff3d6',VE)
B=tela('fim pacto',1,[J(0,'voce','Kayky','sede','Sede','',None,1),J(1,'zefa','Zefa','cobica','Cobiça','',None,0,1),J(4,'tiao','Tião','heresia','Heresia','',None,0,1),J(5,'bento','Bento','vinganca','Vingança','Zefa',None,0,1)],'Vitória',f'Você é o {Y("único vivo")}','Pacto de Sangue, 5 rodadas','#fff3d6',VE)
C_=tela('fim derrota',0,[J(0,'voce','Kayky','rivalidade','Rivalidade','Bento',0,0,1),J(1,'zefa','Zefa','ruina','Ruína','',0),J(4,'tiao','Tião','contrato','Contrato','Zefa',0),J(5,'bento','Bento','heresia','Heresia','',0,0,1)],'Derrota',f'O ritual falhou, e o {Y("Cujo venceu")}','7 rodadas, 3 selos','#e2543f',VE)
Z=Image.new('RGB',(1280,2180))
for i,m in enumerate((A,B,C_)):Z.paste(m.resize((1280,720),Image.LANCZOS),(0,730*i))
Z.save('/tmp/A.png')
