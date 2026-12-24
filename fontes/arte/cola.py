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
A=pag('manual regras',1920,1080,bg,CS+TOP(0)+h,'linear-gradient(#08060ac8,#08060a9c 40%,#08060ac8)')
# ---- o Cujo no meio
q=np.zeros((1080,1920,3),np.float32)+np.array([.10,.035,.045],np.float32);c=bg[:,310:];q[:,:c.shape[1]]=c;m=bg[:,:640][:,::-1]
k=np.clip((np.arange(640)/200),0,1)[None,:,None];q[:,1280:]=q[:,1280:]*(1-k)+m*k
AR={'arrastado':'Perca o próximo turno','fome':'Perca a mão toda e puxe 1','marcado':'Perca 1 vida. Ele volta na próxima rodada','sussurro':'Sua intenção é revelada','escolha':'Perca 2 vidas, ou divida com alguém','dilacerar':'Perca 2 vidas'}
PT={1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(2,0),(0,1),(2,1),(0,2),(2,2)]}
dado=lambda n,z:sv(S("M8 6L73 5 75 74 6 75Z","#b8392c",4)+"".join(dot(22+a*18.5,21+b*19,6.6,"#fff3d6") for a,b in PT[n]),"0 0 80 80",z,z,2)
def foto(a,w,h):return f'<div style="width:{w}px;height:{h}px;flex:none;background:url({im(a,300,ART)}) 50% 35%/cover;outline:3px solid #1d1916"></div>'
def pod(i,j,x,y):
    dir_=x>900;w,hh=540,176
    t=f'<div style="flex:1"><div class=a style="font-size:40px;color:{V}">{j["n"]}</div><div style="font:700 28px/1.14 AL;margin-top:6px;text-wrap:balance">{AR[j["id"]]}</div></div>'
    return f'<div class=w style="left:{x}px;top:{y}px">{pap(w,hh,f"""<div style="width:{w-50}px;display:flex;gap:26px;align-items:center;text-align:left">{foto(j["id"],150,128)}{t}</div>""",cls="pl",seed=120+i,rot=(-.8,.6,-.5,.7,-.6,.5)[i])}<div class=w style="left:-26px;top:-24px;transform:rotate({(-8,6,-5,7,-6,8)[i]}deg);filter:drop-shadow(0 5px 6px #000a)">{dado(i+1,80)}</div></div>'
h='<style>.pp .ic{display:block}</style>'+''.join(pod(i,j,80 if i<3 else 1300,184+(i%3)*192) for i,j in enumerate(D['j']))
cor=lambda z:sv(S('M0 34Q-46 2-38-24Q-22-44 0-20Q22-44 38-24Q46 2 0 34Z','#c9412c',4),'-50 -50 100 90',z,int(z*.9),2)
moe=lambda z:sv(moedas(),'-72 -12 144 90',int(z*1.3),int(z*.82),2)
pr=lambda a,b,ic_,sd,w:pap(w,118,f'<div style="display:flex;align-items:center;gap:14px;text-align:left;text-shadow:none">{ic_}<div><div style="font:700 25px/1 AL">{a}</div><div class=a style="font-size:34px;color:{V};margin-top:6px;white-space:nowrap">{b}</div></div></div>'.replace('<svg','<svg class=ic'),cls='pl',seed=sd)
pc=lambda a,b,ics,sd,w:pap(w,142,f'<div style="display:flex;align-items:center;gap:16px;text-align:left;text-shadow:none">{ics}<div><div style="font:700 27px/1 AL">{a}</div><div class=a style="font-size:35px;line-height:1.08;color:{V};margin-top:8px">{b}</div></div></div>'.replace('<svg','<svg class=ic'),cls='pl',seed=sd)
tt=lambda t:f'<div class=a style="font-size:35px;margin-bottom:14px;text-shadow:0 2px 8px #000;white-space:nowrap">{t}</div>'
h+=f'''<div class=w style="left:640px;width:640px;top:556px;display:grid;justify-items:center;text-align:center;text-shadow:0 2px 10px #000,0 0 26px #000"><div style="font:700 32px/1.24 AL;text-wrap:balance">Todo fim de rodada, um jogador rola dois dados para o Cujo. O primeiro decide o <span style="color:#ff9a84">alvo</span>, e o segundo, a <span style="color:#ff9a84">ação</span>.</div><div style="display:flex;align-items:center;gap:12px;margin-top:20px">{cor(44)}<span class=a style="font-size:34px">Vida: jogadores + 2</span></div></div>
<div class=w style="left:80px;top:772px">{tt("Atacar o Cujo dá")}{pc("Cada ataque","+1 moeda",moe(54),131,300)}</div>
<div class=w style="left:414px;top:772px">{tt("Se ele morrer, cada um ganha pelo dano que causou")}<div style="display:flex;gap:18px">{pc("2 de dano","+2 vidas",cor(54),132,262)}{pc("3 de dano","+3 vidas",cor(54),133,262)}{pc("Acima de 3","+3 vidas",cor(46),134,452).replace("</div></div></div></div>","</div></div><div style='font:700 25px/1.15 AL;border-left:3px solid #94372f66;padding-left:16px'>e +1 moeda<br>por dano a mais</div></div></div>")}</div></div>
<div class=w style="left:1456px;top:772px">{tt("Quem dá o ataque final")}{pc("","Controla a próxima<br>ação do Cujo",dado(5,54),135,384).replace('<div style="font:700 27px/1 AL"></div>','')}</div>'''
B=pag('manual o Cujo',1920,1080,q,CS+TOP(5)+h,'linear-gradient(#08060ab0,#08060a00 22%,#08060a00 60%,#08060ad0),radial-gradient(ellipse 34% 90% at 50% 42%,#08060a00 60%,#08060a9c)')
Z=Image.new('RGB',(1500,1700))
for i,m in enumerate((A,B)):Z.paste(m.resize((1500,844),Image.LANCZOS),(0,850*i))
Z.save('/tmp/A.png')
