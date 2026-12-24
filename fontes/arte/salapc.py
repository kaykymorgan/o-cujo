from sala import *
fx,fy=1270,850
P=[('lurdes',1085,765,.42,0),('caetana',1455,765,.42,1),('zefa',905,860,.49,0),('tiao',1635,860,.49,1),('voce',760,1005,.58,0),('bento',1780,1005,.58,0)]
b=cena('/tmp/sala_pc_f.png',(fx,fy),P,.95)
top=lambda y,s,k=70:y-(692-k)*s
nm={'voce':('Kayky',0,1,1),'zefa':('Ana',0,0,0),'lurdes':('Bia',0,0,0),'bento':('Rafa',0,0,0)}
h=''.join((vaga(x,top(y,s)-6) if v else tag(x,top(y,s,64)-8,*nm[n][:3],eu=nm[n][3])) for n,x,y,s,v in P)
h+=f'''<div class=w style="left:70px;top:60px"><div class=a style="font-size:34px;margin:0 0 16px 6px;text-shadow:0 2px 8px #000">Código da sala</div>{cod("QWXZ",112,140,96)}<div style="margin:24px 0 0 4px">{pap(250,62,'<span class=a>Copiar convite</span>',cls="pl",fs=30,seed=7)}</div></div>
<div class=w style="left:74px;top:470px;display:grid;gap:26px">{passo("Jogadores",6)}{passo("Vitórias",3)}</div>
<div class=w style="left:1080px;top:938px">{bot(380,112,"Começar",60,"Vagas viram bots")}</div><div class=w style="left:70px;top:968px">{pap(150,64,'<span class=a>Sair</span>',cls="pl",fs=34,seed=9)}</div>'''
A=pag('sala nova PC',1920,1080,b,h,'linear-gradient(90deg,#08060ad9 0,#08060a99 20%,#08060a00 36%)')
def campo(w,h,fs):return pap(w,h,f'<div style="width:{w-60}px;text-align:left"><span class=a>Kayky</span><span style="display:inline-block;width:4px;height:{fs}px;background:#b8392c;margin-left:8px;vertical-align:-.12em"></span></div>',cls="pl",fs=fs,seed=11,c="#f0dfae")
b=cena('/tmp/sala_pc_f.png',(fx,fy),[(n,x,y,s,1) for n,x,y,s,v in P],.95)
h=f'''<div class=w style="left:90px;top:64px"><div class=a style="font-size:96px">Jogar online</div><div class=a style="font-size:38px;margin:44px 0 14px">Seu nome</div>{campo(440,84,50)}<div style="display:grid;gap:22px;margin:36px 0 36px">{passo("Jogadores",6,440,38)}{passo("Vitórias",3,440,38)}</div>{bot(440,116,"Criar sala",64)}
<div class=a style="font-size:38px;margin:58px 0 20px">Já tem um código?</div><div style="display:flex;align-items:center;gap:30px">{cod(["Q","W","",""],92,114,78)}{pap(180,84,'<span class=a>Entrar</span>',cls="pl",fs=42,seed=8)}</div></div><div class=w style="left:90px;top:986px">{pap(150,64,'<span class=a>Voltar</span>',cls="pl",fs=34,seed=9)}</div>'''
pag('criar sala PC',1920,1080,b,h,'linear-gradient(90deg,#08060ae6 0,#08060ab0 26%,#08060a00 46%)')

bn={'voce':('Você',0,0,1),'zefa':('Zefa',0,0,0),'lurdes':('Lurdes',0,0,0),'bento':('Bento',0,0,0),'tiao':('Tião',0,0,0),'caetana':('Caetana',0,0,0)}
Q=[(n,x,y,s,1 if n in('caetana','tiao') else 0) for n,x,y,s,v in P]
b=cena('/tmp/sala_pc_f.png',(fx,fy),Q,.95)
h=''.join('' if v else tag(x,top(y,s,64)-8,*bn[n][:3],eu=bn[n][3]) for n,x,y,s,v in Q)+f'''<div class=w style="left:90px;top:64px"><div class=a style="font-size:96px">Nova partida</div><div style="margin:64px 0 52px">{passo("Jogadores",4,440,38)}</div>{bot(440,124,"Começar",66,"Você contra 3 bots")}</div><div class=w style="left:90px;top:986px">{pap(150,64,'<span class=a>Voltar</span>',cls="pl",fs=34,seed=9)}</div>'''
pag('nova partida PC',1920,1080,b,h,'linear-gradient(90deg,#08060ae6 0,#08060ab0 26%,#08060a00 46%)')
