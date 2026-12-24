from regrasbase import *
D_=D
# ---- cola de regras
def morto():return G('translate(0 4) scale(.8)',S('M-70 84V-40Q-66-104 0-108Q66-104 70-40V84Z','#6f6b78',3.6,((0,-100,72,84),80,8))+L('M0-66V6M-24-42H24',6))
def tres():return ''.join(G(f'translate({x} {y}) scale(.72)',selo()) for x,y in((-36,-26),(36,-26),(0,34)))
def so():return ras_boneco('voce')
def ras_boneco(n):return G('translate(-84 -118) scale(.355)',T.boneco(n))
def fan():return G('translate(0 6)',S('M-52 80Q-64 20-58-30Q-50-92 0-94Q50-92 58-30Q64 20 52 80Q36 62 20 80Q4 62-12 80Q-30 62-52 80Z','#9fd0d2',3.6,((10,-90,60,80),80,8,.5))+S('M-34-34Q-30-52-14-46Q-8-30-20-20Q-32-20-34-34ZM34-34Q30-52 14-46Q8-30 20-20Q32-20 34-34Z',DARK,2)+S('M-14 4Q0-6 14 4Q12 28 0 30Q-12 28-14 4Z',DARK,2))
def cartao(f,t,sd,w=190,h=226):
    return pap(w,h,f'<div style="display:grid;justify-items:center;gap:2px">{sv(f(),"-100 -100 200 200",int(w*.8),int(w*.8),3).replace("<svg","<svg class=ic")}<span class=a style="font-size:31px;color:{V};white-space:nowrap">{t}</span></div>',cls="pl",seed=sd,rot=((sd*7)%5-2)*.8)
sin=lambda t,k=54:f'<span class=a style="font-size:{k}px;color:#ff8a72;text-shadow:0 2px 8px #000">{t}</span>'
def grupo(x,y,t,sub,its):
    return f'<div class=w style="left:{x}px;top:{y}px"><div style="display:flex;align-items:baseline;gap:20px;margin-bottom:18px;text-shadow:0 2px 10px #000"><span class=a style="font-size:56px">{t}</span><span style="font-size:31px;color:#e6cfae">{sub}</span></div><div style="display:flex;align-items:center;gap:20px">{"".join(its)}</div></div>'
h='<style>.pp .ic{display:block}</style>'
h+=grupo(130,196,'Seu turno','escolha 1',[cartao(espada,'Atacar',3),cartao(usa,'Usar carta',4),cartao(moedas,'2 moedas',5)])
h+=grupo(1010,196,'De graça','pode tudo',[cartao(pega,'Pegar 1',6),cartao(comb,'Combinar',7),cartao(compra,'Comprar 1',8)])
h+=grupo(130,592,'Para vencer','um dos dois',[cartao(tres,'3 selos',9),sin('+',70),cartao(morto,'1 morto',11),sin('ou',46),cartao(lambda:ras_boneco('voce'),'Só você',12)])
h+=grupo(1010,592,'Morreu?','volte com 1 vida',[cartao(fan,'Assombre',13),sin('›',80),cartao(pega,'2 cartas',14),sin('ou',46),cartao(moedas,'4 moedas',15)])
h+=f'<div class=w style="left:130px;top:900px;font-size:30px;color:#e6cfae;text-shadow:0 2px 8px #000">No ritual, só ganha quem está vivo e cumpriu a intenção secreta.</div>'
# ---- o Cujo no meio
q=np.zeros((1080,1920,3),np.float32)+np.array([.10,.035,.045],np.float32);c=bg[:,310:];q[:,:c.shape[1]]=c;m=bg[:,:640][:,::-1]
k=np.clip((np.arange(640)/200),0,1)[None,:,None];q[:,1280:]=q[:,1280:]*(1-k)+m*k
AR={'arrastado':'Perca o próximo turno','fome':'Perca a mão toda e puxe 1','marcado':'Perca 1 vida. Ele volta na próxima rodada','sussurro':'Sua intenção é revelada','escolha':'Perca 2 vidas, ou divida com alguém','dilacerar':'Perca 2 vidas'}
PT={1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(2,0),(0,1),(2,1),(0,2),(2,2)]}
dado=lambda n,z:sv(S("M8 6L73 5 75 74 6 75Z","#b8392c",4)+"".join(dot(22+a*18.5,21+b*19,6.6,"#fff3d6") for a,b in PT[n]),"0 0 80 80",z,z,2)
def foto(a,w,h):return f'<div style="width:{w}px;height:{h}px;flex:none;background:url({im(a,300,ART)}) 50% 35%/cover;outline:3px solid #1d1916"></div>'

_=0;AR['marcado']='Perca 1 de vida. Na próxima rodada, ele vai te atacar de novo';AR['fome']='Perca toda a sua mão e puxe um novo personagem'

cor=lambda z:sv(S('M0 34Q-46 2-38-24Q-22-44 0-20Q22-44 38-24Q46 2 0 34Z','#c9412c',4),'-50 -50 100 90',z,int(z*.9),2)
moe=lambda z:sv(moedas(),'-72 -12 144 90',int(z*1.3),int(z*.82),2)
SH='text-shadow:0 2px 8px #000,0 0 22px #000'
O=lambda t:f'<span style="color:#ff9a84">{t}</span>'
def lin(a,b,top=0):return f'<div style="display:grid;grid-template-columns:172px 1fr;align-items:center;margin-top:{top}px"><span style="font:700 31px/1.1 AL;color:#e6cfae">{a}</span><span style="display:flex;align-items:center;gap:12px;font:400 36px/1.1 AM;-webkit-text-stroke:.014em currentColor;white-space:nowrap">{b}</span></div>'

AC=[('emboscada','Atacar','Tire 1 vida de alguém ou do Cujo'),('m_partida','Personagem','Use a habilidade de uma carta da mão'),('cobica','Moedas','Pegue 2 moedas'),('m_baralho','Pegar carta','Puxe 1 personagem por turno'),('almas','Combinar','Junte 2 iguais numa carta mais forte'),('ganancia','Especial','Compre 1 por turno e use quantos quiser')]
def cart(i,a):
    w,hh=272,306;return pap(w,hh,f"""<div style="display:grid;justify-items:center;align-content:start;height:{hh-40}px">{foto(a[0],w-44,122)}<div class=a style="font-size:36px;color:{V};margin:14px 0 6px;white-space:nowrap">{a[1]}</div><div style="font:700 25px/1.12 AL;text-wrap:balance;width:{w-40}px">{a[2]}</div></div>""",cls="pl",seed=140+i,rot=(-1,.7,-.6,.8,-.7,1)[i])
T1='font:700 38px/1.24 AL;color:#f3e3c9';T2='font:700 30px/1.24 AL;color:#f3e3c9'
fx=q.copy()
fila=lambda t,sub,a,b:f'<div><div style="display:flex;align-items:baseline;gap:16px;margin-bottom:12px;{SH}"><span class=a style="font-size:42px">{t}</span><span style="font:700 28px/1 AL;color:#ff9a84">{sub}</span></div><div style="display:flex;gap:20px">{"".join(cart(i,AC[i]) for i in range(a,b))}</div></div>'
h=f'''<div class=w style="left:90px;top:176px;width:560px;{SH}"><div style="{T1}">Dois jeitos de {O("vencer")}.</div>
<div class=a style="font-size:42px;margin-top:20px">Ritual</div><div style="{T2};margin-top:8px">Cada objetivo cumprido dá 1 selo. Depois do {O("3º selo")}, joguem mais uma rodada. Se {O("alguém já morreu")}, vence quem está vivo e cumpriu a {O("intenção")}.</div>
<div class=a style="font-size:42px;margin-top:20px">Pacto de Sangue</div><div style="{T2};margin-top:8px">Seja o {O("único vivo")}.</div></div>
<div class=w style="left:1270px;top:176px;width:570px;{SH}"><div style="{T1}">Quem morre vira {O("fantasma")}.</div>
<div style="{T2};margin-top:20px">Toda rodada, role um dado em um vivo:</div><div style="display:grid;gap:8px;margin-top:12px">{lin("Ímpar","Protege",0)}{lin("Par","Rouba 1 carta",0)}</div>
<div style="{T2};margin-top:22px">Para voltar com 1 vida:</div><div style="margin-top:8px">{lin("Roube","2 cartas")}{lin("Ou pague",moe(38)+"4 moedas",8)}</div></div>
<div class=w style="left:84px;top:612px;display:flex;gap:44px">{fila("No seu turno","escolha 1",0,3)}{fila("De graça","antes ou depois",3,6)}</div>'''
pag('manual regras',1920,1080,fx,CS+TOP(0)+h,'linear-gradient(#08060ab0,#08060a00 20%,#08060a00 50%,#08060ac0 70%),linear-gradient(90deg,#08060ae0 0,#08060ab8 30%,#08060a00 42%,#08060a00 58%,#08060ab8 68%,#08060ae0)')
