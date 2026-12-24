import sys
src=open('gen3.py').read();exec(src[:src.index("\nPE=[(")]) # reaproveita U, GG, INK, HEAD, TAIL, LOCAL, D
RED='#7d2a22'
def H(t,x=''):return f'<h2 style="margin: 0; {GG}; font-size: 30px; line-height: 1; color: {RED}; {x}">{t}</h2>'
def pg(n,title,inner,bg='papel'):
    foot='' if n==1 else f'<div style="position: absolute; left: 48px; right: 48px; bottom: 26px; display: flex; justify-content: space-between; font-size: 14px"><span>O Cujo, livro de regras</span><span>{n-1}</span></div>'
    head='' if n==1 else f'<h1 style="margin: 0 0 18px; {GG}; font-size: 54px; line-height: 0.95">{title}</h1>\n'
    pad='0' if n==1 else '40px 48px 0'
    open(D+f'Manual{n}.dc.html','w').write(f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Manual, página {n}: {title}</title>
{HEAD}<div style="position: relative; width: 794px; height: 1123px; box-sizing: border-box; overflow: hidden; background: #e9e0cd; color: {INK}; font-family: Alegreya, Georgia, serif; font-weight: 500; font-size: 17px; line-height: 1.26">
<img src="{U(bg)}" alt="" style="position: absolute; left: 0; top: 0; width: 794px; height: 1123px">
<div style="position: relative; height: 1123px; box-sizing: border-box; padding: {pad}">
{head}{inner}
</div>
{foot}
</div>
{TAIL}""")
def th(i,t,w=150,price=0): # miniatura com o nome na faixa
    k=w/238;h=round(223*k);fs=round((21 if len(t)>15 else 25)*k,1)
    pr=f'<img src="{U("preco")}" alt="" style="position: absolute; left: 0; top: 0; width: 34px; height: 34px; border-radius: 50%"><div style="position: absolute; left: 0; top: 0; width: 34px; text-align: center; {GG}; font-size: 22px; line-height: 32px">{price}</div>' if price else ''
    return f'<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; flex: none"><img src="{U(i)}" alt="" style="position: absolute; left: 0; top: 0; width: {w}px; height: {round(333*k)}px"><div style="position: absolute; left: 0; top: {round(187*k)}px; width: {w}px; text-align: center; white-space: nowrap; {GG}; font-size: {fs}px; line-height: {round(23*k)}px">{t}</div>{pr}</div>'
P=lambda x,m='8px 0 0':f'<p style="margin: {m}">{x}</p>'
def UL(items,tag='ul',g=5):return f'<{tag} style="margin: 8px 0 0; padding-left: 22px; display: flex; flex-direction: column; gap: {g}px">'+''.join(f'<li>{x}</li>' for x in items)+f'</{tag}>'
box=lambda x,s='':f'<div style="border: 2px solid {INK}; padding: 14px 18px 16px; background: rgba(255,250,235,0.55); {s}">{x}</div>'
grid=lambda c,x,g='18px 24px':f'<div style="display: grid; grid-template-columns: repeat({c}, minmax(0, 1fr)); gap: {g}">\n'+'\n'.join(x)+'\n</div>'


pg(1,'Capa',f"""<h1 style="position: absolute; left: 0; top: 84px; width: 794px; margin: 0; text-align: center; {GG}; font-size: 188px; line-height: 0.95; color: #efe4cb">O Cujo</h1>
<div style="position: absolute; left: 207px; top: 965px; width: 380px; text-align: center; {GG}; font-size: 44px; line-height: 56px">Livro de regras</div>""",'capa_manual')


def big(i,t,tag,x):
    w=338;k=w/238
    return f"""<div style="width: {w}px; display: flex; flex-direction: column; align-items: center; text-align: center">
<div style="position: relative; width: {w}px; height: {round(224*k)}px; overflow: hidden">
<img src="{U(i)}" alt="" style="position: absolute; left: 0; top: 0; width: {w}px; height: {round(333*k)}px">
<h2 style="position: absolute; left: 0; top: {round(187*k)}px; width: {w}px; margin: 0; {GG}; font-size: 33px; line-height: {round(23*k)}px">{t}</h2>
</div>
<p style="margin: 14px 0 0; {GG}; font-size: 29px; line-height: 1.05; color: {RED}">{tag}</p>
<p style="margin: 8px 0 0; width: 300px; font-size: 20px; line-height: 1.26; text-wrap: balance">{x}</p>
</div>"""
pg(2,'Objetivo',f"""<p style="margin: 2px 0 0; {GG}; font-size: 50px; line-height: 1.05; color: {RED}">O mundo está acabando.</p>
<p style="margin: 18px 0 0; font-size: 23px; line-height: 1.36">Criaturas, feras e humanos, que passaram a vida se odiando, agora se juntam por um motivo só: despertar uma <b>divindade antiga</b>, a única que ainda pode salvar tudo.</p>
<p style="margin: 15px 0 0; font-size: 23px; line-height: 1.36">Mas cada um chegou aqui com seus próprios interesses, e a sede de poder fala mais alto que qualquer promessa.</p>
<p style="margin: 15px 0 0; font-size: 23px; line-height: 1.36">E na floresta, algo vigia a prisão da divindade desde o começo dos tempos. Não tem lado, não faz acordo, e ninguém ousa dizer seu nome.</p>
<p style="margin: 16px 0 0; {GG}; font-size: 36px; line-height: 1.08; color: {RED}">Só o chamam de Cujo. E ele não vai deixar.</p>
<div style="margin: 30px 0 18px; display: flex; align-items: center; gap: 18px"><div style="flex: 1; height: 2px; background: {INK}"></div><p style="margin: 0; {GG}; font-size: 36px; line-height: 1">Dois jeitos de vencer</p><div style="flex: 1; height: 2px; background: {INK}"></div></div>
<div style="display: flex; justify-content: space-between">
{big('vontade','Pacto de Sangue','O sangue é a única resposta.','Seja o <b>único vivo</b> e vença sozinho.')}
{big('oferenda','Ritual','Três selos e uma morte.','Junte <b>3 selos</b> e <b>elimine um jogador</b>. Depois do 3º selo, joguem <b>mais 1 rodada</b>. No fim dela, vence quem estiver vivo e com a sua <b>intenção</b> cumprida.')}
</div>""")


def pic(i,w,h,dy=0): # só o desenho, sem moldura nem faixa
    k=w/166;return f'<div style="position: relative; width: {w}px; height: {h}px; box-sizing: border-box; overflow: hidden; border: 2.5px solid {INK}; flex: none"><img src="{U(i)}" alt="" style="position: absolute; left: {round(-36*k)}px; top: {round(-39*k)-dy}px; width: {round(238*k)}px; height: {round(333*k)}px"></div>'
def bk(w,rot=0,x=0,y=0,i='verso_baralho'):return f'<img src="{U(i)}" alt="" style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {round(w*1.4)}px; transform: rotate({rot}deg)">'
HEART=lambda w:f'<svg aria-hidden="true" viewBox="0 0 24 24" style="width: {w}px; height: {w}px"><path d="M12 21C3 15 1 9 4 5c3-3 7-1 8 2 1-3 5-5 8-2 3 4 1 10-8 16Z" fill="#a83a30" stroke="{INK}" stroke-width="1.6"/></svg>'
COIN=lambda w:f'<img src="{U("moeda")}" alt="" style="width: {w}px; height: {w}px; border-radius: 50%">'
mini=lambda i,w=62,p=0:f'<div style="position: relative">{th(i,"",w)}</div>'
col=lambda vis,t:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center"><div style="height: 118px; display: flex; align-items: center; justify-content: center">{vis}</div><p style="margin: 8px 0 0; font-size: 18px; line-height: 1.16">{t}</p></div>'
fan=f'<div style="position: relative; width: 150px; height: 112px">{bk(66,-14,14,14)}{bk(66,0,42,6)}{bk(66,14,70,14)}</div>'
pile=f'<div style="position: relative; width: 112px; height: 112px">{pic("papao",96,96).replace("position: relative; width: 96px","position: absolute; left: 0; top: 0; width: 96px")}{pic("mago",96,96).replace("position: relative; width: 96px","position: absolute; left: 8px; top: 8px; width: 96px")}{pic("bruxa",96,96).replace("position: relative; width: 96px","position: absolute; left: 16px; top: 16px; width: 96px")}</div>'
shop=f'<div style="display: flex; gap: 5px">{pic("lamina",66,84)}{pic("ganancia",66,84)}{pic("troca",66,84)}</div>'
ttl=lambda t,c=INK:f'<h2 style="margin: 0; {GG}; font-size: 38px; line-height: 1; color: {c}">{t}</h2>'
step=lambda n,i,t,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center; color: #f3e8d2"><div style="position: relative">{pic(i,146,126)}<div style="position: absolute; left: -12px; top: -14px; width: 44px; height: 44px; border-radius: 50%; border: 2.5px solid {INK}; box-sizing: border-box; background: #d3ad63; color: {INK}; {GG}; font-size: 30px; line-height: 37px">{n}</div></div><b style="{GG}; font-size: 28px; line-height: 1; margin-top: 11px; color: #e6c57e">{t}</b><p style="margin: 4px 0 0; font-size: 17px; line-height: 1.18">{x}</p></div>'
ac=lambda i,t,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center">{i}<b style="{GG}; font-size: 28px; line-height: 1; margin-top: 9px; color: {RED}">{t}</b><p style="margin: 4px 0 0; font-size: 17px; line-height: 1.16">{x}</p></div>'
art=lambda inner:f'<div style="width: 122px; height: 108px; box-sizing: border-box; border: 2.5px solid {INK}; background: #cdbf9f; display: flex; align-items: center; justify-content: center; gap: 4px; position: relative; overflow: hidden">{inner}</div>'

secret=f'<div style="position: relative; width: 100px; height: 112px">{bk(76,6,12,2,"verso_intencao")}</div>'
coins=f'<div style="position: relative; width: 116px; height: 112px"><div style="position: absolute; left: 14px; top: 12px">{COIN(88)}</div></div>'
ar=lambda v,t,x:f'<div style="display: grid; grid-template-columns: 122px minmax(0, 1fr); gap: 20px; align-items: center"><div>{v}</div><div><b style="{GG}; font-size: 30px; line-height: 1; color: {RED}">{t}</b><p style="margin: 3px 0 0; font-size: 19px; line-height: 1.24">{x}</p></div></div>'
v=lambda i,dy=0:pic(i,122,92,dy)
av=lambda inner:art(inner).replace('height: 108px','height: 92px')
pg(3,'Como jogar',f"""{ttl('Cada jogador começa com')}
<div style="margin-top: 8px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr))">
{col(fan,'<b>3 personagens</b>')}
{col(HEART(30)*5,'<b>5 vidas</b>')}
{col(coins,'<b>1 moeda</b>')}
{col(secret,'<b>1 intenção</b> secreta')}
</div>
<div style="margin: 24px 0 14px">{ttl('No seu turno, escolha uma ação')}</div>
<div style="display: flex; flex-direction: column; gap: 11px">
{ar(v('lamina',26),'Atacar','Cause <b>1 de dano</b> em outro jogador ou no Cujo. Cada dano no Cujo dá 1 moeda. Matou um jogador? Fique com as moedas dele.')}
{ar(av(bk(64,-8,28,6)),'Pegar uma carta','Pegue um novo personagem no baralho.')}
{ar(v('vampiro',6),'Usar habilidade','Use a habilidade de um personagem da sua mão. Dando certo ou não, a carta vai para o <b>cemitério</b>, e você pega outra no baralho.')}
{ar(av(COIN(52)+COIN(52)),'Pegar moedas','Pegue <b>2 moedas</b>.')}
{ar(v('ganancia',6),'Comprar','Compre <b>1 carta especial</b> por turno. <b>Não gasta a ação.</b>')}
</div>
<div style="margin: 26px -48px 0; padding: 20px 48px 22px; background: #43343f; color: #f3e8d2">
<b style="{GG}; font-size: 33px; line-height: 1; color: #e6c57e">Especial não gasta a sua ação</b>
<p style="margin: 6px 0 0; font-size: 20px; line-height: 1.28">Use quando quiser no seu turno e combine com a habilidade de um personagem. Lâmina Amaldiçoada e Bicho-papão, por exemplo, causam 3 de dano de uma vez.</p>
</div>""")


import math
def ring():
    o='';cx=cy=160;r=146
    for k in range(4):
        a0,a1=math.radians(-90+k*90+17),math.radians(-90+k*90+73) # topo, direita, base, esquerda
        p=lambda a,q=r:(cx+q*math.cos(a),cy+q*math.sin(a))
        x0,y0=p(a0);x1,y1=p(a1);o+=f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>'
        t=a1+.13;hx,hy=p(t);u,v=p(a1-.02,r-12),p(a1-.02,r+12)
        o+=f'<path d="M{hx:.1f} {hy:.1f}L{u[0]:.1f} {u[1]:.1f}L{v[0]:.1f} {v[1]:.1f}Z" fill="{INK}"/>'
    return f'<svg aria-hidden="true" viewBox="0 0 320 320" style="position: absolute; left: 0; top: 0; width: 320px; height: 320px">{o}</svg>'
def spot(n,x,y):return f'<div style="position: absolute; left: {x}px; top: {y}px; width: 50px; height: 50px; border-radius: 50%; border: 3px solid {INK}; box-sizing: border-box; background: #d3ad63; {GG}; font-size: 34px; line-height: 41px; text-align: center">{n}</div>'
def say(x,y,w,al,t,tx):return f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; text-align: {al}"><h2 style="margin: 0; {GG}; font-size: 34px; line-height: 1; color: {RED}">{t}</h2><p style="margin: 5px 0 0; font-size: 19px; line-height: 1.26">{tx}</p></div>'
def goal(i,t,x):return f'<div style="text-align: center; color: #f3e8d2">{pic(i,132,100,GD.get(i,0)).replace("flex: none","margin: 0 auto")}<h3 style="margin: 8px -6px 0; {GG}; font-size: 20px; line-height: 1; color: #e6c57e">{t}</h3><p style="margin: 4px 0 0; font-size: 16px; line-height: 1.16">{x}</p></div>'
GD=dict(oferenda=22,sacrificio=16,cacada=16,vontade=4,jejum=10,tregua=14,dizimo=14,confissao=8,banquete=10,discordia=12)
pg(4,'O jogo',f"""<div style="position: relative; height: 408px; margin-top: -6px">
<div style="position: absolute; left: 189px; top: 26px; width: 320px; height: 320px">{ring()}
<div style="position: absolute; left: 38px; top: 38px; width: 244px; height: 244px; box-sizing: border-box; border: 4px solid {INK}; border-radius: 50%; overflow: hidden"><img src="{U('capa_manual')}" alt="O Cujo" style="position: absolute; left: -57px; top: -145px; width: 350px; height: 495px"></div>
{spot(1,135,-11)}{spot(2,281,135)}{spot(3,135,281)}{spot(4,-11,135)}</div>
{say(462,-32,236,'left','Novo objetivo','Ele vale só nesta rodada.<br>Abra mais 1 carta na loja.<br>Com 3 selos, só a loja.')}
{say(528,166,170,'left','Turnos','Cada jogador faz uma ação.')}
{say(0,304,238,'right','O Cujo ataca','Role dois dados: quem é<br>o alvo e o que ele faz.')}
{say(0,166,170,'right','Selo','Hora dos sacrifícios. Cumpriu o objetivo? A mesa ganha um.')}
</div>
<div style="margin: 28px -48px 0; padding: 24px 48px 26px; background: #43343f">
<h2 style="margin: 0 0 16px; {GG}; font-size: 38px; line-height: 1; color: #f3e8d2">Objetivos</h2>
<div style="display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 22px 10px">
{goal('oferenda','Oferenda','Todos sacrificam 1 carta.')}
{goal('sacrificio','Sacrifício','O grupo entrega 3 vidas.')}
{goal('cacada','Caçada','O Cujo perde 3 vidas.')}
{goal('vontade','Vontade de Sangue','Alguém precisa morrer.')}
{goal('jejum','Jejum','Ninguém usa nem compra cartas.')}
{goal('tregua','Trégua','Ninguém ataca outro jogador.')}
{goal('dizimo','Dízimo','O grupo entrega 1 moeda por vivo.')}
{goal('confissao','Confissão','Alguém revela a intenção.')}
{goal('banquete','Banquete','Todos usam uma habilidade.')}
{goal('discordia','Discórdia','3 jogadores perdem vida. Com 3 na mesa, 2.')}
</div>
</div>""")

dn=lambda n:f'<div style="position: absolute; left: 0; bottom: 0; width: 44px; height: 44px; box-sizing: border-box; border: 3px solid {INK}; border-radius: 8px; background: #fbf6e8; {GG}; font-size: 32px; line-height: 35px; text-align: center">{n}</div>'
cj=lambda n,i,t,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center"><div style="position: relative; width: 190px; height: 168px; overflow: hidden"><img src="{U(i)}" alt="" style="position: absolute; left: -24px; top: -15px; width: 238px; height: 333px">{dn(n)}</div><b style="{GG}; font-size: 25px; line-height: 1.1; color: {RED}; margin-top: 4px">{t}</b><p style="margin: 1px 0 0; font-size: 17px; line-height: 1.16; text-wrap: balance">{x}</p></div>'
pg(5,'O Cujo',P('Ele guarda a prisão da divindade e <b>não é controlado por ninguém</b>. Começa com <b>2 vidas, mais 1 por jogador,</b> e age no fim de cada rodada. Na primeira, quem rola os dados é o <b>último a jogar</b>. Depois, passa para o jogador da esquerda dele.','-8px 0 14px')
+grid(2,[box(H("Primeiro dado: quem","font-size: 26px")+P("Quem rolou conta os jogadores a partir da sua esquerda. Onde parar, é o alvo.","5px 0 0"),'padding: 11px 16px 12px'),box(H("Segundo dado: o quê","font-size: 26px")+P("Veja embaixo o que acontece com ele. Quanto maior, pior.","5px 0 0"),'padding: 11px 16px 12px')],'0 22px')
+'<div style="margin-top: 14px">'+grid(3,[cj(1,'arrastado','Arrastado','O jogador perde o próximo turno.'),cj(2,'fome','Fome','O jogador perde a mão inteira e puxa 1 personagem.'),cj(3,'mordida','Mordida','O jogador perde 1 vida.'),cj(4,'sussurro','Sussurro','O jogador revela a intenção. Se já revelou, perde 1 vida.'),cj(5,'escolha','Escolha Cruel','O jogador perde 2 vidas. Ou aponta alguém, e cada um perde 1.'),cj(6,'dilacerar','Dilacerar','O jogador perde 2 vidas.')],'8px 14px')+'</div>'
+'<div style="margin-top: 8px">'+grid(2,[f'<div>{H("Frenesi")}'+P('Se eliminar alguém, ele <b>joga de novo</b>. Se não sobrar ninguém, ele vence.','6px 0 0')+'</div>',f'<div>{H("Matou o Cujo?")}'+P('<b>Cada dano nele dá 1 moeda.</b> O último golpe ganha mais <b>2 vidas, 4 moedas e 1 personagem</b>. Na rodada seguinte ele volta com a vida cheia, e quem matou escolhe o alvo dele.','6px 0 0')+'</div>'],'0 30px')+'</div>'
+f'<div style="position: absolute; left: 0; width: 794px; box-sizing: border-box; bottom: 54px; padding: 12px 48px 14px; background: #43303f; color: #f3e8d2"><h2 style="margin: 0; {GG}; font-size: 29px; line-height: 1; color: #e6c57e">Noite da Sorte</h2><p style="margin: 5px 0 0; font-size: 17px; line-height: 1.25"><b>A cada 3 rodadas</b>, antes dos turnos, todos os vivos e o Cujo rolam um dado. O maior ganha, e empate rola de novo. O jogador escolhe: 3 moedas, 1 vida ou 1 carta da loja, de graça. Se for o Cujo, ele <b>ataca duas vezes</b> no fim da rodada.</p></div>')

pe=lambda i,t,s,x:f'<div style="display: flex; gap: 12px; align-items: center">{th(i,t,158)}<div><b style="{GG}; font-size: 23px; line-height: 1; color: {RED}">{s}</b><p style="margin: 3px 0 0; font-size: 17px; line-height: 1.18">{x}</p></div></div>'
pg(6,'Personagens',P('4 cópias de cada, só 2 do Sacerdote e 1 do Dragão, que sai do jogo ao ser usado. O cemitério começa com 4 personagens abertos. <b>Fora do seu turno, só vale o Humano, quando você for sofrer dano.</b> Humano e Bruxa não funcionam contra especiais.','-8px 0 14px')+grid(2,[
pe('humano','Humano','Vigarista','Quando você for sofrer dano, passe para outro jogador.'),pe('vampiro','Vampiro','Sanguessuga','Cause 1 de dano a um jogador ou ao Cujo e ganhe a mesma quantidade de vida.'),pe('metamorfo','Metamorfo','Cópia','Copie a habilidade de uma carta de qualquer jogador.'),
pe('papao','Bicho-papão','Pesadelo','Cause 2 de dano, mas perca 1 vida.'),pe('bruxa','Bruxa','Praga','Amaldiçoe um jogador. A próxima habilidade que ele usar falha.'),pe('mago','Mago','Visão','Olhe 3 personagens do baralho, escolha 1 e use a habilidade agora.'),
pe('necromante','Necromante','Exumar','Use a carta do topo do cemitério.'),pe('duende','Duende','Travessura','Pegue 1 moeda de todos os jogadores.'),pe('sacerdote','Sacerdote','Bênção ou Penitência','Cure 1 vida de alguém. Ou repita uma carta que outro jogador usou nesta rodada.'),pe('dragao','Dragão','Sopro de Fogo','Cause 1 de dano em todos os outros e no Cujo, e ganhe 2 vidas.')],'14px 20px'))

es=lambda i,t,p,x:f'<div style="display: flex; gap: 12px; align-items: center">{th(i,t,152,p)}<p style="margin: 0; font-size: 17px; line-height: 1.18">{x}</p></div>'
pg(7,'Cartas especiais',P('A loja começa com 3 cartas abertas, e <b>a cada rodada entra uma nova</b>. O número na moeda é o preço.<br><b>Comprar (1 por turno) e usar não gasta a ação.</b> Ela fica <b>aberta na sua frente</b>.','-8px 0 12px')+grid(2,[
es('lamina','Lâmina Amaldiçoada',2,'Seu próximo ataque causa +1 de dano.'),es('eclipse','Eclipse',2,'Dois jogadores à sua escolha trocam de mão.'),
es('coracao','Coração Roubado',2,'Ganhe 1 vida. Não há limite.'),es('escudo','Escudo do Cavaleiro',3,'O próximo ataque ou habilidade de outro jogador contra você falha.'),es('ampulheta','Ampulheta',3,'Neste turno, faça 2 ações.'),
es('ganancia','Ganância',3,'Puxe 2 personagens ou roube 1 carta de alguém.'),
es('duelo','Duelo',3,'Dois jogam o dado. O maior decide: o outro perde 1 carta ou 1 vida.'),es('roleta','Roleta do Diabo',3,'O dado roda a mesa. O primeiro a tirar 1 perde 1 vida.'),
es('mascara','Máscara do Cujo',3,'Você escolhe o próximo alvo do Cujo.'),es('chantagem','Marionete',4,'Você decide a próxima ação de um jogador.'),
es('volta','Volta do Além',4,'Reviva um morto com 1 vida e 1 personagem. Vale para você mesmo, se comprou a carta antes de morrer.'),
es('troca','Troca de Corpos',5,'Troque suas vidas com as de outro jogador.')],'11px 22px'))

IT=[('vinganca','Vingança','O jogador à sua esquerda precisa estar morto.'),('juramento','Juramento','O jogador à sua direita precisa estar vivo.'),('sede','Sede de Sangue','Você precisa ter matado alguém.'),('cobica','Cobiça','Termine com 6 moedas ou mais.'),
('vaidade','Vaidade','Termine com 6 vidas ou mais.'),('segredos','Segredos','Termine com pelo menos 1 carta especial na mão.'),('massacre','Massacre','Pelo menos 2 jogadores precisam estar mortos.'),('heresia','Heresia','Pelo menos 2 objetivos da rodada precisam ter falhado.'),
('ruina','Ruína','O Cujo precisa ter perdido 5 vidas ou mais, ou já ter morrido.'),('martirio','Martírio','Termine com 2 vidas ou menos.'),('obsessao','Obsessão','Termine com 4 cartas ou mais na mão.'),('piedade','Piedade','Precisa haver mais vivos do que mortos.')]

ic=lambda i,t,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center">{th(i,t,172)}<p style="margin: 4px 0 0; font-size: 17px; line-height: 1.17; text-wrap: balance">{x}</p></div>'
pg(8,'Intenções',P('Cada um chegou aqui com seus próprios interesses. No começo, sorteie <b>1 intenção para cada jogador</b> e guarde segredo. Pode falar dela, e pode mentir.','-8px 0 0')
+P('<b>Quando o Ritual acontece, todos revelam.</b> Se ninguém morreu até lá, ele espera a primeira morte e acontece no fim daquela rodada. Só vence quem estiver vivo e com a intenção cumprida. Se ninguém cumpriu, o Cujo vence.','6px 0 16px')
+'<div style="margin: 0 -14px">'+grid(4,[ic(*x) for x in IT],'15px 8px')+'</div>'
+P('No Pacto de Sangue, a intenção não importa. Com 3 jogadores, tire Massacre e Piedade do sorteio.','18px 0 0'))
