import sys
src=open('gen3.py').read();exec(src[:src.index("\nPE=[(")]) # reaproveita U, GG, INK, HEAD, TAIL, LOCAL, D
RED='#7d2a22'
def H(t,x=''):return f'<h2 style="margin: 0; {GG}; font-size: 30px; line-height: 1; color: {RED}; {x}">{t}</h2>'
def pg(n,title,inner,bg='papel'):
    foot='' if n==1 else f'<div style="position: absolute; left: 48px; right: 48px; bottom: 26px; display: flex; justify-content: space-between; font-size: 14px"><span>O Cujo, livro de regras</span><span>{n}</span></div>'
    head='' if n==1 else f'<h1 style="margin: 0 0 18px; {GG}; font-size: 54px; line-height: 0.95">{title}</h1>\n'
    pad='0' if n==1 else '42px 48px 0'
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

# 1 capa
pg(1,'Capa',f'''<img src="{U('tabuleiro')}" alt="O Cujo, um bode preto diante da lua" style="position: absolute; left: 0; top: 120px; width: 794px; height: 375px">
<div style="position: absolute; left: 233px; top: 413px; width: 328px; text-align: center; {GG}; font-size: 34px; line-height: 40px">Livro de regras</div>
<h1 style="position: absolute; left: 0; top: 520px; width: 794px; margin: 0; text-align: center; {GG}; font-size: 176px; line-height: 0.95">O Cujo</h1>
<p style="position: absolute; left: 117px; top: 712px; width: 560px; margin: 0; text-align: center; font-size: 23px; line-height: 1.3; font-weight: 700; text-wrap: balance">Vocês querem trazer de volta uma criatura antiga, que promete salvar o mundo. O Cujo não vai deixar.</p>
<div style="position: absolute; left: 97px; top: 842px; width: 600px; display: flex; justify-content: space-between">{th('vampiro','Vampiro',140)}{th('bruxa','Bruxa',140)}{th('papao','Bicho-papão',140)}{th('dragao','Dragão',140)}</div>
<p style="position: absolute; left: 0; top: 1010px; width: 794px; margin: 0; text-align: center; font-size: 19px">De 3 a 6 jogadores. Blefe, alianças e traição.<br>Versão de teste, dezembro de 2026</p>''')

# 2 ideia
pg(2,'A ideia',P('Cada jogador quer completar um ritual para libertar uma criatura antiga. Para isso, o grupo precisa cumprir objetivos juntos. Só que <b>o ritual aceita no máximo duas pessoas</b>, e ninguém disse que os outros precisam sair vivos.','0')
+P('No meio da mesa está <b>o Cujo</b>, que guarda a prisão da criatura. Ele não é controlado por ninguém: age no fim de cada rodada e ataca quem o dado mandar.')
+f'<div style="margin-top: 24px">{grid(2,[box(H("Pacto de sangue")+P("<b>Seja o único vivo.</b> Você vence sozinho.")+P("Não importa quantos selos existem na mesa.")),box(H("Ritual")+P("<b>3 selos na mesa e no máximo 2 vivos.</b> Os dois vencem juntos.")+P("Cada objetivo cumprido pelo grupo vale 1 selo."))])}</div>'
+P('Se todos morrerem, quem vence é o Cujo.','14px 0 0')
+f'<div style="margin-top: 28px; display: grid; grid-template-columns: minmax(0, 1fr) 300px; gap: 28px"><div>{H("O que vem no jogo")}'
+UL(['<b>33 personagens:</b> 4 cópias de 8 personagens e 1 Dragão','<b>22 cartas especiais:</b> 2 cópias de 11 cartas','<b>6 objetivos</b>','<b>42 moedas</b>','<b>1 folha do Cujo</b>, com a tabela do dado e a vida dele','<b>5 cartas de resumo</b> do turno'])
+f'<div style="margin-top: 20px">{H("O que você precisa ter")}{UL(["1 dado comum, de 6 lados","Feijões, botões ou moedas para marcar as vidas"])}</div></div>'
+f'<div style="display: flex; gap: 14px; justify-content: flex-end; align-items: flex-start"><div style="text-align: center">{th("verso_baralho","",140).replace("height: 131px","height: 196px")}<b>Personagens</b></div><div style="text-align: center">{th("verso_cujo","",140).replace("height: 131px","height: 196px")}<b>Especiais</b></div></div></div>'
+f'<div style="margin-top: 26px">{box(H("Regra de ouro")+P("Promessa não vale nada. Você pode combinar, ameaçar, mentir sobre a sua mão e trair quem quiser. Só não pode mentir sobre o que está escrito numa carta que você usou."))}</div>')

# 3 preparação
slot=lambda t,s,w,h,c:f'<div style="width: {w}px; height: {h}px; box-sizing: border-box; border: 2px solid {INK}; background: {c}; display: flex; flex-direction: column; justify-content: center; text-align: center; line-height: 1.12; padding: 4px"><b style="{GG}; font-size: 21px">{t}</b><span style="font-size: 14px">{s}</span></div>'
pg(3,'Preparação',UL(['Coloque a <b>folha do Cujo</b> no meio da mesa. Ele começa com <b>2 vidas por jogador</b>.','Embaralhe os <b>personagens</b> e dê <b>3 para cada jogador</b>. Ninguém mostra a mão.','Vire <b>4 personagens</b> do baralho, um em cima do outro. É o começo do <b>cemitério</b>.','Embaralhe as <b>especiais</b> e abra <b>3 delas</b>. É a <b>loja</b>.','Embaralhe os <b>objetivos</b> num monte virado para baixo.','Cada jogador recebe <b>3 vidas</b> e <b>1 moeda</b>.','Todos jogam o dado. O maior número começa.'],'ol',6).replace('margin: 8px 0 0','margin: 0')
+f'''<div style="margin-top: 24px; border: 2px solid {INK}; background: #6d5f6b; padding: 18px; display: flex; flex-direction: column; gap: 14px; align-items: center">
<div style="display: flex; gap: 14px">{slot('Objetivos','monte','104','96','#a9b8c2')}{slot('Objetivo','da rodada','104','96','#e9e0cd')}{slot('O Cujo','folha e vida dele','190','96','#c2786c')}{slot('Selos','objetivos cumpridos','104','96','#a9b8c2')}</div>
<div style="display: flex; gap: 14px">{slot('Personagens','baralho','130','96','#a58ba0')}{slot('Cemitério','4 cartas abertas','104','96','#e9e0cd')}{slot('Especiais','monte','104','96','#c2786c')}{slot('Loja','3 especiais abertas','150','96','#e9e0cd')}</div>
<div style="color: #fff6e4; font-size: 15px">Na frente de cada jogador: 3 cartas na mão, 3 vidas e 1 moeda</div></div>'''
+f'<div style="margin-top: 26px">{H("A rodada")}</div>'
+UL(['<b>Objetivo:</b> vire um objetivo novo. Ele vale só nesta rodada.','<b>Turnos:</b> em sentido horário, cada jogador faz <b>uma ação</b>.','<b>O Cujo age</b>, se estiver vivo.','<b>Selo:</b> o objetivo foi cumprido? A carta fica na mesa e vale 1 selo. Falhou? Ela vai para o fundo do monte.'],'ol',6)
+P('Depois disso começa outra rodada, até alguém vencer. A Oferenda e o Sacrifício são resolvidos depois dos turnos, antes do Cujo.','12px 0 0'))

# 4 turno
act=lambda t,x:f'<div style="display: grid; grid-template-columns: 128px minmax(0, 1fr); gap: 14px; align-items: baseline; padding: 9px 0; border-bottom: 1px solid #9c8f7a"><b style="{GG}; font-size: 25px; line-height: 1; color: {RED}">{t}</b><span>{x}</span></div>'
pg(4,'Seu turno',P('No seu turno você faz <b>uma ação só</b>. Escolha entre estas cinco:','0 0 6px')
+act('Atacar','Cause <b>1 de dano</b> a um jogador ou ao Cujo. Não precisa de carta.')+act('Pegar','Puxe <b>1 personagem</b> do baralho.')+act('Usar','Use <b>uma carta da mão</b> e faça o que ela diz.')+act('Juntar','Pegue <b>2 moedas</b>.')+act('Comprar','Pague o preço de uma especial da loja. Ela vai para a <b>sua mão</b>, e você usa em outro turno. Abra outra no lugar.')
+f'<div style="margin-top: 26px">'+grid(2,[f'<div>{H("Depois de usar")}'+UL(['<b>Personagem:</b> vai para o topo do cemitério, e você puxa outro.','<b>Especial:</b> vai para o fundo do monte dela, e você não repõe.','<b>Dragão:</b> sai do jogo depois de usado.'])+'</div>',
f'<div>{H("Fora do seu turno")}'+P('Três cartas podem ser usadas na hora, sem gastar a sua ação:')+UL(['<b>Humano</b>, quando você sofreria dano','<b>Bruxa</b>, quando alguém usa uma carta','<b>Sacerdote</b>, só a Penitência'])+'</div>',
f'<div>{H("Vidas e morte")}'+UL(['Não há limite de vidas, moedas nem cartas.','Com 0 vidas, você morre. Sua mão vai embora: personagens para o cemitério, especiais para o monte delas.','Quem te matou fica com as suas moedas.','Você ainda pode voltar, se alguém usar a Volta do Além.'])+'</div>',
f'<div>{H("Cartas perdidas")}'+UL(['Só repõe o personagem que você <b>usou</b>. Carta roubada, perdida ou sacrificada não volta.','Ficou sem cartas? Use a ação Pegar.','Acabou o baralho? Embaralhe o cemitério.'])+'</div>'],'26px 32px')+'</div>'
+f'<div style="margin-top: 28px; display: flex; gap: 20px; align-items: center">{th("humano","Humano",130)}{th("sacerdote","Sacerdote",130)}<p style="margin: 0; font-size: 18px"><b>Dica:</b> ninguém sabe o que você tem na mão. Dizer “ataca que eu tenho o Humano” já salva muita gente, seja verdade ou não.</p></div>')

# 5 personagens
c5=lambda i,t,s,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center">{th(i,t,158)}<b style="{GG}; font-size: 21px; line-height: 1.1; color: {RED}; margin-top: 4px">{s}</b><p style="margin: 2px 0 0; font-size: 16px; line-height: 1.2">{x}</p></div>'
pg(5,'Personagens',P('São 4 cópias de cada, menos o Dragão, que é único.','-8px 0 14px')+grid(3,[
c5('humano','Humano','Vigarista','Passe para outra pessoa o dano que você sofreria. Vale para ataques e para o Cujo. Esse dano não pode ser passado de novo.'),
c5('vampiro','Vampiro','Sanguessuga','Ataque um jogador com 1 de dano e ganhe vida igual ao dano que causar.'),
c5('metamorfo','Metamorfo','Cópia','Veja a mão de um jogador e copie a habilidade de uma carta dele. A carta continua com o dono.'),
c5('papao','Bicho-papão','Pesadelo','Cause 2 de dano a um jogador ou ao Cujo, mas perca 1 vida.'),
c5('bruxa','Bruxa','Praga','Cancele a carta que um jogador acabou de usar. Ela é gasta sem fazer nada.'),
c5('mago','Mago','Visão','Olhe 3 personagens do baralho e fique com 1. Os outros vão para o fundo.'),
c5('necromante','Necromante','Exumar','Use a habilidade da carta que está no topo do cemitério.'),
c5('sacerdote','Sacerdote','Bênção ou Penitência','Cure 1 vida de alguém. Ou, quando alguém usar uma carta, faça a pessoa usar de novo: você escolhe o alvo.'),
c5('dragao','Dragão','Sopro de Fogo','Cause 1 de dano em todos os outros jogadores e no Cujo. Depois, sai do jogo.')],'20px 26px'))

# 6 especiais
c6=lambda i,t,p,x:f'<div style="display: flex; gap: 12px; align-items: center">{th(i,t,142,p)}<p style="margin: 0; font-size: 16px; line-height: 1.2">{x}</p></div>'
pg(6,'Cartas especiais',P('Ficam na loja, e o número na moeda é o preço. São 2 cópias de cada.','-8px 0 14px')+grid(2,[
c6('lamina','Lâmina Amaldiçoada',2,'Seu próximo ataque causa +1 de dano. Vale também com Vampiro e Bicho-papão.'),
c6('eclipse','Eclipse',2,'Escolha dois jogadores. Eles trocam de mão.'),
c6('coracao','Coração Roubado',3,'Ganhe 1 vida. Não há limite.'),
c6('ganancia','Ganância',3,'Puxe 2 personagens ou roube 1 carta da mão de alguém, sem olhar.'),
c6('duelo','Duelo',3,'Escolha dois jogadores, pode ser você. O maior dado decide se o outro perde 1 carta ou 1 vida.'),
c6('roleta','Roleta do Diabo',3,'O dado roda a mesa, começando por você. O primeiro a tirar 1 perde 1 vida.'),
c6('mascara','Máscara do Cujo',3,'Na próxima vez que o Cujo agir, você escolhe o alvo.'),
c6('chantagem','Chantagem',4,'Escolha um jogador. Você decide a próxima ação dele.'),
c6('julgamento','Julgamento',4,'No 3, todos apontam para alguém. O mais votado perde 1 vida. No empate, todos os empatados perdem.'),
c6('volta','Volta do Além',4,'Reviva um jogador morto. Ele volta com 1 vida e 1 personagem.'),
c6('troca','Troca de Corpos',5,'Troque sua quantidade de vidas com a de outro jogador.'),
box(f'<b style="{GG}; font-size: 22px; color: {RED}">Todo mundo vê</b><p style="margin: 3px 0 0; font-size: 16px; line-height: 1.2">A loja é aberta. Se alguém compra a Troca de Corpos, a mesa sabe. Só não sabe quando ela vem.</p>','align-self: center')],'13px 26px'))

# 7 cujo e objetivos
dn=lambda n:f'<div style="position: absolute; left: 0; bottom: 0; width: 36px; height: 36px; box-sizing: border-box; border: 2.5px solid {INK}; border-radius: 7px; background: #fbf6e8; {GG}; font-size: 26px; line-height: 29px; text-align: center">{n}</div>'
c7=lambda n,i,t,x:f'<div style="display: flex; gap: 10px; align-items: center"><div style="position: relative; width: 104px; height: 92px; overflow: hidden; flex: none"><img src="{U(i)}" alt="" style="position: absolute; left: -14px; top: -9px; width: 132px; height: 185px">{dn(n)}</div><p style="margin: 0; font-size: 16px; line-height: 1.16"><b style="{GG}; font-size: 20px; color: {RED}">{t}</b><br>{x}</p></div>'
c8=lambda i,t,x:f'<div style="display: flex; flex-direction: column; align-items: center; text-align: center">{th(i,t,146)}<p style="margin: 3px 0 0; font-size: 16px; line-height: 1.18">{x}</p></div>'
pg(7,'O Cujo e os objetivos',P('<b>Quem joga por ele:</b> um jogador lança o dado duas vezes. Na rodada seguinte, passa para o vizinho da esquerda.','-6px 0 0')
+UL(['<b>Primeiro dado, quem:</b> conte os vivos a partir do vizinho da esquerda de quem jogou, dando a volta na mesa. Onde a conta parar, é o alvo.','<b>Segundo dado, o quê:</b> veja a tabela.'],'ul',3)
+f'<div style="margin-top: 14px">'+grid(3,[c7(1,'misericordia','Misericórdia','Ganha 1 vida.'),c7(2,'arrastado','Arrastado','Perde o próximo turno.'),c7(3,'fome','Fome','Perde a mão e puxa 1 personagem.'),c7(4,'mordida','Mordida','Perde 1 vida.'),c7(5,'escolha','Escolha Cruel','Perde 2, ou aponta alguém e cada um perde 1.'),c7(6,'dilacerar','Dilacerar','Perde 2 vidas.')],'12px 16px')+'</div>'
+P('<b>Frenesi:</b> se o Cujo eliminar alguém, ele joga de novo.','12px 0 0')
+P('<b>Matou o Cujo?</b> Quem deu o último golpe ganha 2 vidas, 4 moedas e 1 personagem. Ele não age nessa rodada e volta na próxima com a vida cheia.','5px 0 0')
+f'<div style="margin: 20px 0 10px">{H("Objetivos")}</div>'+grid(3,[c8('oferenda','Oferenda','Todos os vivos sacrificam 1 carta. Se alguém se recusar, falha.'),c8('sacrificio','Sacrifício','O grupo entrega 3 vidas no total, divididas como quiser. Se não chegar a 3, ninguém perde.'),c8('cacada','Caçada','O Cujo precisa perder 3 vidas nesta rodada, ou morrer.'),c8('vontade','Vontade de Sangue','Um jogador precisa morrer nesta rodada. Se o Cujo matar, também vale.'),c8('jejum','Jejum','Ninguém usa nem compra cartas nesta rodada.'),c8('tregua','Trégua','Ninguém ataca outro jogador nesta rodada.')],'14px 22px'))

# 8 exemplo
ex=lambda n,x:f'<div style="display: grid; grid-template-columns: 74px minmax(0, 1fr); gap: 12px; padding: 7px 0; border-bottom: 1px solid #9c8f7a"><b style="{GG}; font-size: 22px; line-height: 1.05; color: {RED}">{n}</b><span>{x}</span></div>'
pg(8,'Uma rodada de exemplo',P('Ana, Beto, Caio e Duda estão na primeira rodada. Todos têm 3 vidas, e o Cujo tem 8. O objetivo é a <b>Caçada</b>: tirar 3 vidas dele.','-6px 0 6px')
+ex('Ana','Ataca o Cujo, que cai para 7.')+ex('Beto','Usa o Bicho-papão no Cujo. São 2 de dano, e o Cujo cai para 5. Beto perde 1 vida, fica com 2 e puxa outro personagem.')+ex('Caio','Junta 2 moedas e fica com 3. Ele está de olho no Duelo da loja.')+ex('Duda','Não gostou disso e ataca Caio. Ele usa o Humano e passa o dano para Ana, que fica com 2 vidas.')
+ex('O Cujo','Ana joga o dado e tira 3. Contando Beto, Caio e Duda, o alvo é Duda. O segundo dado dá 4, Mordida, e Duda fica com 2 vidas.')+ex('Selo','O Cujo perdeu 3 vidas nesta rodada, então a Caçada foi cumprida. O grupo tem 1 selo, e Ana quer se vingar de Caio.')
+f'<div style="margin: 26px 0 0">{H("Dúvidas que sempre aparecem")}</div>'
+UL(['<b>O Humano evita qualquer perda de vida?</b> Não. Ele passa dano de ataque e do Cujo. Vida perdida no Duelo, na Roleta, no Julgamento ou no Sacrifício não pode ser passada.','<b>O que acontece se a Bruxa cancelar uma carta?</b> A carta é gasta do mesmo jeito. Se era um personagem, o dono puxa outro.','<b>Quem sofre na Penitência?</b> A mesma pessoa usa a carta outra vez, e o Sacerdote escolhe o alvo. Repetir um Bicho-papão tira mais 1 vida de quem usou.','<b>Temos 3 selos e 3 vivos. E agora?</b> O ritual espera. Ele acontece na hora em que sobrarem 2.','<b>Quem morreu fica de fora?</b> Fica, a não ser que alguém compre a Volta do Além. Vale a pena tratar bem quem você matou.'],'ul',7)
+f'<div style="margin-top: 24px">{box(H("Este jogo ainda está em teste")+P("Se jogar, conte o que achou: quanto tempo durou, qual carta deu mais briga e o que ficou confuso."))}</div>')
