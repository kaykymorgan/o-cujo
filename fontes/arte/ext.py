import os
exec(open('manual2.py').read())
XP=[('anjo','Anjo Caído','Queda','Troque as intenções de dois outros jogadores, sem olhar.'),
('mumia','Múmia','Sarcófago','Até o seu próximo turno, você não perde vidas.'),
('ceifador','Ceifador','Foice','Escolha um jogador e role o dado. Mais que as vidas dele: ele perde 2. Se não, você perde 1.')]
XI=[('oblacao','Oblação','Você precisa estar morto quando o Ritual acontecer.'),
('laco','Laço Eterno','Você e o jogador à sua esquerda precisam estar os dois vivos ou os dois mortos.'),
('inveja','Inveja','Nenhum outro jogador vivo pode ter mais vidas que você.')]
W='#f3e8d2'
par=lambda n,t,x:f'<div style="flex: 1"><h3 style="margin: 0; {GG}; font-size: 27px; line-height: 1; color: #e6c57e">{t}</h3><p style="margin: 5px 0 0; font-size: 18px; line-height: 1.22">{x}</p></div>'
xc=lambda i,t,sub,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center">{th(i,t,168)}'+(f'<b style="{GG}; font-size: 25px; line-height: 1; margin-top: 4px; color: {RED}">{sub}</b>' if sub else '')+f'<p style="margin: 4px 0 0; font-size: 17px; line-height: 1.18; text-wrap: balance">{x}</p></div>'
pg(99,'A morte não é mais o fim',f'''<p style="margin: -10px 0 18px; font-size: 19px">Extensão. Misture as cartas novas com as do jogo. São 4 cópias de cada personagem e 1 de cada intenção.</p>
<div style="margin: 0 -48px; padding: 20px 48px 20px; background: #43303f; color: {W}; display: flex; gap: 28px; align-items: center">
{pic('fantasma',222,206)}
<div style="flex: 1">
<h2 style="margin: 0; {GG}; font-size: 38px; line-height: 1">Fantasmas</h2>
<p style="margin: 8px 0 14px; font-size: 18px; line-height: 1.24">Quem morre continua no jogo, sem cartas e sem moedas, mas com a sua intenção. Os fantasmas jogam <b>primeiro na rodada</b>. Escolha um jogador vivo e depois role o dado:</p>
<div style="display: flex; gap: 24px">
{par(0,'Par: proteger','O próximo dano dele nesta rodada é 1 menor.')}
{par(1,'Ímpar: assombrar','Ele perde 1 carta aleatória da mão.')}
</div></div></div>
<div style="margin: 20px 0 8px">{ttl('Personagens')}</div>
'''+grid(3,[xc(*x) for x in XP],'0 22px')+f'''
<div style="margin: 16px 0 8px">{ttl('Intenções')}</div>
'''+grid(3,[xc(i,t,'',x) for i,t,x in XI],'0 22px')+P('Oblação e Laço Eterno podem vencer mortos no Ritual.','10px 0 0; text-align: center; font-weight: 700'))
p=D+'Manual99.dc.html';s=open(p).read();os.remove(p)
s=s.replace('<span>O Cujo, livro de regras</span><span>98</span>','<span>O Cujo, extensão</span><span>1</span>').replace('Manual, página 99: ','Extensão: ')
open(D+'Extensao.dc.html','w').write(s)
_g=open('gen3.py').read();exec(_g[:_g.index(chr(10)+'PE=[(')])
xp=[face(i,t,x,sub) for i,t,sub,x in XP for _ in range(4)];xi=[face(i,t,x) for i,t,x in XI]
sheet('ExtCartas1.dc.html','Extensão, folha 1 de 2',xp[:9],'Extensão, folha 1 de 2. Personagens. Corte nas linhas tracejadas.')
sheet('ExtCartas2.dc.html','Extensão, folha 2 de 2',xp[9:]+xi,'Extensão, folha 2 de 2. Últimos 3 personagens e 3 intenções.')
sheet('ExtVerso1.dc.html','Extensão, verso da folha 1',[back('verso_baralho','Verso dos personagens')]*9,'Verso da folha 1 da extensão.')
sheet('ExtVerso2.dc.html','Extensão, verso da folha 2',[back('verso_baralho','Verso dos personagens')]*3+[back('verso_intencao','Verso das intenções')]*3,'Verso da folha 2 da extensão.')
