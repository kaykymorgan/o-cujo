from sala import *
fx,fy=545,1615
P=[('lurdes',385,1530,.35,0),('caetana',705,1530,.35,1),('zefa',232,1625,.42,0),('tiao',858,1625,.42,1),('voce',105,1752,.47,0),('bento',975,1752,.47,0)]
b=cena('/tmp/sala_cel_f.png',(fx,fy),P,.85)
top=lambda y,s,k=70:y-(692-k)*s
nm={'voce':('Kayky',0,1,1),'zefa':('Ana',0,0,0),'lurdes':('Bia',0,0,0),'bento':('Rafa',0,0,0)}
h=''.join((vaga(x,top(y,s)-4,30) if v else tag(x,top(y,s,64)-6,*nm[n][:3],eu=nm[n][3],fs=33)) for n,x,y,s,v in P)
h+=f'''<div class=w style="left:0;right:0;top:80px;display:grid;justify-items:center"><div class=a style="font-size:50px;margin-bottom:24px">Código da sala</div>{cod("QWXZ",190,236,164,18)}<div style="margin-top:40px">{pap(420,104,'<span class=a>Copiar convite</span>',cls="pl",fs=50,seed=7)}</div><div style="margin-top:56px;display:grid;gap:34px">{passo("Jogadores",6,640,54)}{passo("Vitórias",3,640,54)}</div></div>
<div class=w style="left:280px;top:1742px">{bot(530,140,"Começar",76,"Vagas viram bots")}</div><div class=w style="left:36px;top:36px">{pap(130,76,'<span class=a>Sair</span>',cls="pl",fs=38,seed=9)}</div>'''
pag('sala nova celular',1080,1920,b,h,'linear-gradient(#08060ae0 0,#08060aa0 34%,#08060a00 52%)')
def campo(w,h,fs):return pap(w,h,f'<div style="width:{w-60}px;text-align:left"><span class=a>Kayky</span><span style="display:inline-block;width:4px;height:{fs}px;background:#b8392c;margin-left:8px;vertical-align:-.12em"></span></div>',cls="pl",fs=fs,seed=11,c="#f0dfae")
b=cena('/tmp/sala_cel_f.png',(fx,fy),[(n,x,y,s,1) for n,x,y,s,v in P],.85)
h=f'''<div class=w style="left:0;right:0;top:64px;display:grid;justify-items:center"><div class=a style="font-size:108px">Jogar online</div><div style="width:640px"><div class=a style="font-size:46px;margin:48px 0 16px">Seu nome</div>{campo(640,112,64)}</div><div style="margin-top:44px;display:grid;gap:28px">{passo("Jogadores",6,640,54)}{passo("Vitórias",3,640,54)}</div><div style="margin-top:44px">{bot(640,136,"Criar sala",80)}</div></div>
<div class=w style="left:0;right:0;top:1560px;height:360px;background:linear-gradient(#08060a00,#08060ae8 45%)"></div><div class=w style="left:0;right:0;top:1650px;display:grid;justify-items:center"><div class=a style="font-size:46px;margin-bottom:20px">Já tem um código?</div><div style="display:flex;align-items:center;gap:36px">{cod(["Q","W","",""],126,156,106,12)}{pap(230,118,'<span class=a>Entrar</span>',cls="pl",fs=56,seed=8)}</div></div><div class=w style="left:36px;top:36px">{pap(150,76,'<span class=a>Voltar</span>',cls="pl",fs=36,seed=9)}</div>'''
pag('criar sala celular',1080,1920,b,h,'linear-gradient(#08060ae0 0,#08060aa0 38%,#08060a00 56%)')

bn={'voce':('Você',0,0,1),'zefa':('Zefa',0,0,0),'lurdes':('Lurdes',0,0,0),'bento':('Bento',0,0,0),'tiao':('Tião',0,0,0),'caetana':('Caetana',0,0,0)}
Q=[(n,x,y,s,1 if n in('caetana','tiao') else 0) for n,x,y,s,v in P]
b=cena('/tmp/sala_cel_f.png',(fx,fy),Q,.85)
h=''.join('' if v else tag(x,top(y,s,64)-6,*bn[n][:3],eu=bn[n][3],fs=33) for n,x,y,s,v in Q)+f'''<div class=w style="left:0;right:0;top:150px;display:grid;justify-items:center"><div class=a style="font-size:116px">Nova partida</div><div style="margin-top:110px">{passo("Jogadores",4,640,58)}</div></div><div class=w style="left:260px;top:1742px">{bot(570,140,"Começar",76,"Você contra 3 bots")}</div><div class=w style="left:36px;top:36px">{pap(150,76,'<span class=a>Voltar</span>',cls="pl",fs=36,seed=9)}</div>'''
pag('nova partida celular',1080,1920,b,h,'linear-gradient(#08060ae0 0,#08060aa0 34%,#08060a00 52%)')
Z=Image.new('RGB',(2220,1280),'#151014')
for k,n in enumerate(('nova partida','criar sala','sala nova')):Z.paste(Image.open(OUT+n+' celular.jpg').resize((720,1280),Image.LANCZOS),(k*750,0))
Z.save(OUT+'sala no celular.jpg',quality=93)
