import re,json,sys,base64
src=open('gen.py').read();ns={}
exec("Y=RD=BL=PK=''\n"+src[src.index('DECK=['):src.index("box='width")],ns)
LOCAL=len(sys.argv)>1
order1='humano vampiro metamorfo papao bruxa mago necromante coracao lamina volta ganancia eclipse troca chantagem duelo julgamento mascara roleta mordida dilacerar fome arrastado escolha misericordia oferenda sacrificio cacada vontade jejum tregua verso_baralho verso_cujo verso_objetivo capa papel'.split()
ids='''2d2390ec5e3bcd6a56b46420b2503077 33cf013f9dfb5ade61c106a508a2b31b b4bdfacdcd7595ae7da162633ef91dc4 f9690f77a9378dabe1dbdbf0debc8c1b ec5759c90c354b1c5da7d71096751e4d 8b1ab84fe7fc912a12224debb270884f 80b7d70599d7c27e8fa5994d51314e69 d281e420f6ef1ebf8828379dbedade35 88f6bb69e0e981781192e258b62186f6 a7d0914cf8d6af570d4c7dc377f1c71a 120f802efd2399e302fb23fd7a23fcd1 1951cadcb649b571b9856add04f9c948 16861217297566f4bcac828538c91a88 198031506782c1a0c3e2cdb6c2850d93 dbb0efb70d64eb1824168b944bbb1156 b84b35f8bdc0e4be57e5ae503de40d2f 6b98d54c5dd30aa3d5e04ffefd87b279 bfa9b436802e909dc3d917abf9f06056
46839fa7dd275fa92557e1a4bf7c1f59 b1707cab7b4b24c5018d2dd83ace462b 7e540743e43c34892131df595e8b27cd abca0868193e8ae81f51ebe42b181975 a4fd34d4947e407abd295c3375d490b0 4e536ca0e249dd32b6a961a73e4047a6 0e16c64bb80ffa13d321cfff3d56ca86 11164a19b76d5797d8895e69465631e9 a93ff93b8d2d4662581a41fe3ab58b2b 89fc783e43a05ef7240b7516691aa7a7 b697d689ab06108a32a64f912b760383 74fa105e952e0aa7153ca3a694f873c1 39ef6f4dc68428147ec540850d794e02 90a566e51f0099774b06b1628f8b28e3 dff04c3574970eb107685434511e81d0 05975baf4e348d5c1c8e83b4ab9f2b50 cc692ba89a885a46755cd904ffbc29d2'''.split()
ID=dict(zip(order1,ids))
for _l in (open('novos.id').read().split('\n') if __import__('os').path.exists('novos.id') else []):
    if _l:ID[_l.split()[0]]=_l.split()[1]
try:ID['capa']=open('capa.id').read().strip()
except:pass
def U(n):return 'data:image/jpeg;base64,'+base64.b64encode(open(f'img/{n}.jpg','rb').read()).decode() if LOCAL else '/_blob/'+ID[n]
INK='#1d1916'
GG="font-family: 'Grenze Gotisch', 'UnifrakturCook', serif; font-weight: 700"
box='position: relative; width: 238px; height: 333px; box-sizing: border-box; overflow: hidden'
CUT='<div style="position: absolute; left: 0; top: 0; width: 238px; height: 333px; box-sizing: border-box; border: 1px dashed #7d7264"></div>\n'
def bgimg(n,alt):return f'<img src="{U(n)}" alt="{alt}" style="position: absolute; left: 0; top: 0; width: 238px; height: 333px">'
def face(i,t,x,sub='',price=0):
    s=f'<p style="margin: 0 0 2px; {GG}; font-size: 19px; line-height: 1; color: #7d2a22">{sub}</p>\n' if sub else ''
    pr=f'''<div style="position: absolute; left: 7px; top: 7px; width: 46px; height: 46px">
<img src="{U('preco')}" alt="Preço" style="position: absolute; left: 0; top: 0; width: 46px; height: 46px; border-radius: 50%">
<div style="position: absolute; left: 0; top: 0; width: 46px; text-align: center; {GG}; font-size: 30px; line-height: 43px">{price}</div>
</div>
''' if price else ''
    return f'''<div style="{box}">
{bgimg(i,'')}
<h2 style="position: absolute; left: 30px; top: 187px; width: 178px; margin: 0; text-align: center; white-space: nowrap; {GG}; font-size: {21 if len(t)>15 else 24}px; line-height: 23px">{t}</h2>
<div style="position: absolute; left: 14px; top: 229px; width: 210px; height: 94px; display: flex; flex-direction: column; justify-content: center; text-align: center; font-size: 16px; line-height: 1.14">
{s}<p style="margin: 0; text-wrap: balance">{x}</p>
</div>
{pr}{CUT}</div>'''
def back(n,t):return f'<div style="{box}">\n{bgimg(n,t)}\n{CUT}</div>'
HEAD=f'''<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya:wght@500;700;800&family=Grenze+Gotisch:wght@700&display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
'''
TAIL='''</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":794,"height":1123}}'>
class Component extends DCLogic {
renderVals() { return {}; }
}
</script>
</body>
</html>
'''
D='prev/' if LOCAL else 'project/'
import os;os.makedirs(D,exist_ok=True)
def sheet(fn,title,cells,note):
    open(D+fn,'w').write(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
{HEAD}<div style="width: 794px; height: 1123px; box-sizing: border-box; background: #ffffff; color: {INK}; font-family: Alegreya, Georgia, serif; font-weight: 500; padding: 62px 40px 0; display: flex; flex-direction: column; gap: 12px">
<div style="display: grid; grid-template-columns: repeat(3, 238px); grid-auto-rows: 333px">
{chr(10).join(cells)}
</div>
<p style="margin: 0; font-size: 14px; text-align: center">{note}</p>
</div>
{TAIL}''')

PE=[('humano','Humano','Vigarista','Quando você for sofrer dano, passe para outro jogador.'),
('vampiro','Vampiro','Sanguessuga','Cause 1 de dano a um jogador ou ao Cujo e ganhe a mesma quantidade de vida.'),
('metamorfo','Metamorfo','Cópia','Copie a habilidade de uma carta de qualquer jogador.'),
('papao','Bicho-papão','Pesadelo','Cause 2 de dano, mas perca 1 vida.'),
('bruxa','Bruxa','Praga','Amaldiçoe um jogador. A próxima habilidade que ele usar falha.'),
('mago','Mago','Visão','Olhe 3 personagens do baralho, escolha 1 e use a habilidade agora.'),
('necromante','Necromante','Exumar','Use a carta do topo do cemitério em vez de uma da sua mão.'),
('duende','Duende','Travessura','Pegue 1 moeda de todos os jogadores.'),
('sacerdote','Sacerdote','','<b>Bênção:</b> cure 1 vida de alguém. Ou <b>Penitência:</b> repita uma carta que outro jogador usou nesta rodada.')]
ES=[('lamina','Lâmina Amaldiçoada','Seu próximo ataque causa +1 de dano.',2),
('eclipse','Eclipse','Escolha dois jogadores. Eles trocam de mão.',2),
('coracao','Coração Roubado','Ganhe 1 vida. Não há limite.',2),
('escudo','Escudo do Cavaleiro','O próximo ataque ou habilidade de outro jogador contra você falha.',3),
('ampulheta','Ampulheta','Neste turno, faça 2 ações.',3),
('ganancia','Ganância','Escolha: puxe 2 personagens ou roube 1 carta da mão de alguém.',3),
('duelo','Duelo','Escolha dois jogadores, pode ser você. Os dois jogam o dado. O maior decide: o outro perde 1 carta ou 1 vida.',3),
('roleta','Roleta do Diabo','O dado roda a mesa, começando por você. O primeiro a tirar 1 perde 1 vida.',3),
('mascara','Máscara do Cujo','Na próxima vez que o Cujo agir, você escolhe o alvo.',3),
('chantagem','Marionete','Escolha um jogador. Você decide a próxima ação dele.',4),
('volta','Volta do Além','Reviva um morto com 1 vida e 1 personagem. Pode ser você mesmo, se comprou a carta antes de morrer.',4),
('troca','Troca de Corpos','Troque sua quantidade de vidas com a de outro jogador.',5)]
OB=[(i,t,x) for i,t,x in ns['OBJ']]
OB=[(i,t,'Ninguém pode usar nem comprar cartas nesta rodada.') if i=='jejum' else (i,t,x) for i,t,x in OB]
turn=f"""<div style="{box}">
{bgimg('papel','')}
<div style="position: absolute; left: 11px; top: 11px; width: 216px; height: 311px; box-sizing: border-box; border: 2px solid {INK}; padding: 12px 13px 0; display: flex; flex-direction: column; gap: 6px; font-size: 16px; line-height: 1.14">
<h2 style="margin: 0; {GG}; font-size: 27px; line-height: 1; color: #7d2a22">Seu turno</h2>
<p style="margin: 0">Escolha <b>uma</b> ação:</p>
<p style="margin: 0"><b>Atacar:</b> 1 de dano</p>
<p style="margin: 0"><b>Pegar:</b> puxe 1 personagem</p>
<p style="margin: 0"><b>Habilidade:</b> use um personagem e puxe outro</p>
<p style="margin: 0"><b>Moedas:</b> pegue 2</p>
<p style="margin: 0"><b>Comprar:</b> 1 especial, sem gastar a ação</p>
<p style="margin: 0"><b>Especial</b> não gasta a ação.</p>
<p style="margin: 0"><b>Fora do turno:</b> só o Humano, se sofrer dano</p>
</div>
{CUT}</div>"""
S=[]
def add(f,t,*a):sheet(f,*a);S.append((f,t))
VB,VE,VO=back('verso_baralho','Verso dos personagens'),back('verso_cujo','Verso das especiais'),back('verso_objetivo','Verso dos objetivos')
HD=lambda t:f'<h2 style="margin: 0 0 4px; {GG}; font-size: 27px; line-height: 1; color: #7d2a22">{t}</h2>'
def ul(tag,items):return f'<{tag} style="margin: 0; padding-left: 21px; display: flex; flex-direction: column; gap: 2px">\n'+'\n'.join(f'<li>{x}</li>' for x in items)+f'\n</{tag}>'
P=lambda x:f'<p style="margin: 3px 0 0">{x}</p>'
sec=lambda t,*b:'<div>\n'+HD(t)+'\n'+'\n'.join(b)+'\n</div>'
L1=[sec('Como vencer',P('<b>Pacto de sangue:</b> seja o único vivo.'),P('<b>Ritual:</b> juntem 3 selos e eliminem um jogador. Depois do 3º selo, joguem mais 1 rodada. No fim dela, vence quem estiver vivo e com a intenção cumprida. Se ninguém cumpriu, o Cujo vence.')),
sec('Preparação',ul('ol',['Cada um recebe 5 vidas, 3 personagens e 1 moeda. Marque as vidas com feijões.','Cada um sorteia 1 intenção e guarda segredo.','O Cujo começa com 2 vidas, mais 1 por jogador.','Vire 4 personagens: é o começo do cemitério.','Abra 3 especiais: é a loja.','Todos jogam o dado. O maior número começa.'])),
sec('A rodada',ul('ol',['<b>Objetivo:</b> vire um novo, que vale só nesta rodada, e abra mais 1 especial na loja. Com 3 selos, só a loja.','<b>Turnos:</b> em sentido horário, cada um faz uma ação.','<b>O Cujo age.</b>','<b>Selo:</b> façam os sacrifícios. Objetivo cumprido fica na mesa e vale 1 selo. Se falhou, vai para o fundo do monte.']),P('<b>Noite da Sorte:</b> a cada 3 rodadas, antes dos turnos, os vivos e o Cujo rolam um dado. O maior escolhe 3 moedas, 1 vida ou 1 carta da loja grátis. Se for o Cujo, ele ataca duas vezes.')),
sec('Seu turno',P('Escolha <b>uma</b> ação:'),ul('ul',['<b>Atacar:</b> cause 1 de dano a um jogador ou ao Cujo.','<b>Pegar:</b> puxe 1 personagem.','<b>Usar habilidade</b> de um personagem da mão.','<b>Pegar moedas:</b> pegue 2.','<b>Comprar:</b> pague 1 especial da loja por turno. Não gasta a ação.']),P('<b>Especial não gasta a ação.</b> Use quantas quiser.'))]
L2=[sec('Depois de usar',ul('ul',['<b>Personagem:</b> vai para o cemitério, dando certo ou não, e você puxa outro.','<b>Especial:</b> vai para o fundo do monte dela, e você não repõe.','<b>Dragão:</b> só existe 1. Depois de usado, sai do jogo.'])),
sec('Fora do seu turno',P('Só o Humano, quando você for sofrer dano. Ele não gasta a sua ação. Humano e Bruxa não funcionam contra especiais. Dano passado não pode ser passado de novo.')),
sec('A vez do Cujo',ul('ol',['Quem rola o dado conta os vivos a partir da sua esquerda, dando a volta na mesa. Onde a conta parar, é o alvo.','Rola o segundo dado e vê na folha do Cujo o que acontece.']),P('<b>Quem rola:</b> na primeira rodada, o último a jogar. Depois, passa para a esquerda.'),P('<b>Frenesi:</b> se ele eliminar alguém, joga de novo.')),
sec('Matou o Cujo?',P('Cada 1 de dano nele dá <b>1 moeda</b>. Quem deu o último golpe ganha mais <b>2 vidas, 4 moedas e 1 personagem</b>. O Cujo não age nessa rodada, volta na próxima com a vida cheia, e quem matou escolhe quem ele ataca.')),
sec('Vida e morte',ul('ul',['Não há limite de vidas, moedas nem cartas.','Zerou as vidas, morreu, e suas cartas saem da sua mão. Se tiver a Volta do Além, você pode usar nessa hora para se reviver.','Quem matou fica com as moedas do morto.','Carta perdida, roubada ou sacrificada não é reposta.','Acabou o baralho? Embaralhe o cemitério.','Se todos morrerem, o Cujo vence.']))]
page=lambda title,inner:f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
{HEAD}<div style="position: relative; width: 794px; height: 1123px; box-sizing: border-box; overflow: hidden; background: #e9e0cd; color: {INK}; font-family: Alegreya, Georgia, serif; font-weight: 500; font-size: 16px; line-height: 1.18; display: flex; flex-direction: column">
<img src="{U('papel')}" alt="" style="position: absolute; left: 0; top: 0; width: 794px; height: 1123px">
{inner}
</div>
{TAIL}"""
col=lambda x:'<div style="display: flex; flex-direction: column; gap: 13px">\n'+'\n'.join(x)+'\n</div>'
open(D+'Main.dc.html','w').write(page('Regras do jogo O Cujo',f"""<div style="position: relative; height: 216px; flex: none">
<img src="{U('capa')}" alt="O Cujo, um bode preto de olhos vermelhos, numa floresta" style="position: absolute; left: 0; top: 0; width: 794px; height: 216px">
<h1 style="position: absolute; left: 44px; top: 56px; margin: 0; {GG}; font-size: 118px; line-height: 0.95">O Cujo</h1>
</div>
<p style="position: relative; margin: 6px 44px 8px; font-size: 19px; line-height: 1.2; font-weight: 700; text-align: center; text-wrap: balance">O mundo está acabando, e vocês se juntam para despertar uma divindade antiga, a única que pode salvar tudo. O Cujo não vai deixar. De 3 a 6 jogadores.</p>
<div style="position: relative; padding: 8px 44px 0; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px">
{col(L1)}
{col(L2)}
</div>"""))
CJ=[('arrastado','Arrastado','Perca o próximo turno.'),('fome','Fome','Perca a mão inteira e puxe 1 personagem.'),('mordida','Mordida','Perca 1 vida.'),('sussurro','Sussurro','Revele sua intenção. Se já revelou, perca 1 vida.'),('escolha','Escolha Cruel','Perca 2 vidas. Ou aponte alguém, e cada um perde 1.'),('dilacerar','Dilacerar','Perca 2 vidas.')]
def cell(n,i,t,x):return f"""<div style="display: flex; flex-direction: column; align-items: center; text-align: center">
<div style="position: relative; width: 190px; height: 170px; overflow: hidden">
<img src="{U(i)}" alt="" style="position: absolute; left: -24px; top: -14px; width: 238px; height: 333px">
<div style="position: absolute; left: 0; bottom: 0; width: 44px; height: 44px; box-sizing: border-box; border: 3px solid {INK}; border-radius: 8px; background: #fbf6e8; {GG}; font-size: 32px; line-height: 35px">{n}</div>
</div>
<h2 style="margin: 5px 0 1px; {GG}; font-size: 26px; line-height: 1; color: #7d2a22">{t}</h2>
<p style="margin: 0; width: 212px; font-size: 17px; line-height: 1.15; text-wrap: balance">{x}</p>
</div>"""
ring=f'<div style="width: 50px; height: 50px; box-sizing: border-box; border: 2px dashed {INK}; border-radius: 50%; text-align: center; font-size: 16px; line-height: 45px">'
open(D+'Cujo.dc.html','w').write(page('Folha do Cujo',f"""<div style="position: relative; height: 375px; flex: none">
<img src="{U('tabuleiro')}" alt="O Cujo diante da lua" style="position: absolute; left: 0; top: 0; width: 794px; height: 375px">
<h1 style="position: absolute; left: 233px; top: 293px; width: 328px; margin: 0; text-align: center; {GG}; font-size: 40px; line-height: 40px">O Cujo</h1>
</div>
<p style="position: relative; margin: 2px 44px 14px; font-size: 18px; text-align: center; text-wrap: balance"><b>Primeiro dado:</b> quem é o alvo. <b>Segundo dado:</b> o que acontece. Se ele eliminar alguém, <b>Frenesi:</b> joga de novo.</p>
<div style="position: relative; padding: 0 40px; display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px 0">
{chr(10).join(cell(n,*c) for n,c in enumerate(CJ,1))}
</div>
<div style="position: relative; margin: auto 40px 40px; text-align: center">
<p style="margin: 0 0 8px; font-size: 17px"><b>Vida do Cujo:</b> 2, mais 1 por jogador. Marque aqui com uma moeda.</p>
<div style="display: flex; justify-content: space-between">
{chr(10).join(ring+str(i)+'</div>' for i in range(1,9))}
</div>
</div>"""))
S.append(('Cujo.dc.html','Folha do Cujo'))
pe=[face(i,t,x,s) for i,t,s,x in PE for _ in range(2 if i=='sacerdote' else 4)]+[face('dragao','Dragão','Cause 1 de dano em todos os outros jogadores e no Cujo, e ganhe 2 vidas. Depois, sai do jogo.','Sopro de Fogo')]+[turn]
for n in range(4):add(f'Personagens{n+1}.dc.html',f'Personagens {n+1} de 4',f'Personagens, folha {n+1} de 4',pe[n*9:n*9+9],f'Personagens, folha {n+1} de 4. Corte nas linhas tracejadas.')
es=[face(i,t,x,'',c) for i,t,x,c in ES for _ in range(2)];ob=[face(*x) for x in OB]
for n in range(2):add(f'Especiais{n+1}.dc.html',f'Especiais {n+1} de 3',f'Especiais, folha {n+1} de 3',es[n*9:n*9+9],f'Especiais, folha {n+1} de 3. O número na moeda é o preço.')
add('Especiais3.dc.html','Especiais 3 de 3',"Especiais, folha 3 de 3, e objetivos",es[18:]+ob[:3],'Últimas 6 especiais e os 3 primeiros objetivos.')
co=f'<div style="grid-column: 1 / -1; grid-row: 2 / span 2; height: 666px; box-sizing: border-box; padding: 14px 0 0; display: grid; grid-template-columns: repeat(7, minmax(0, 1fr)); justify-items: center; align-content: start; row-gap: 13px">\n'+'\n'.join(f'<img src="{U("moeda")}" alt="Moeda" style="width: 92px; height: 92px; border-radius: 50%">' for _ in range(42))+'\n</div>'
sheet('Moedas.dc.html','Objetivos e moedas',ob[3:]+[co],'Últimos 3 objetivos e 42 moedas. Se preferir, use moedas de verdade.');S.append(('Moedas.dc.html','Objetivos e moedas'))
OB2=[('dizimo','Dízimo','O grupo precisa entregar 1 moeda por jogador vivo, divididas como quiser.'),('confissao','Confissão','Alguém precisa revelar sua intenção secreta para a mesa.'),('banquete','Banquete','Todos os vivos precisam usar uma habilidade nesta rodada.'),('discordia','Discórdia','Pelo menos 3 jogadores precisam perder vida nesta rodada. Com 3 na mesa, bastam 2.')]
sheet('Objetivos2.dc.html','Mais objetivos',[face(*x) for x in OB2],'Mais 4 objetivos. Corte nas linhas tracejadas.')
add('VersoPersonagens.dc.html','Verso: personagens','Verso dos personagens',[VB]*9,'Verso dos personagens. Imprima 4 vezes, atrás das 4 folhas.')
add('VersoEspeciais.dc.html','Verso: especiais 1 e 2','Verso das especiais',[VE]*9,'Verso das especiais. Imprima 2 vezes, atrás das folhas 1 e 2.')
add('VersoEspeciais3.dc.html','Verso: especiais 3','Verso das especiais, folha 3',[VE]*6+[VO]*3,'Verso da folha 3 das especiais.')
sheet('VersoObjetivos2.dc.html','Verso: mais objetivos',[VO]*3+['<div></div>']*2+[VO],'Verso da folha com mais 4 objetivos.')
add('VersoObjetivos.dc.html','Verso: objetivos','Verso dos objetivos',[VO]*3,'Verso da folha de objetivos e moedas.')
IT=[('vinganca','Vingança','O jogador à sua esquerda precisa estar morto.'),('juramento','Juramento','O jogador à sua direita precisa estar vivo.'),('sede','Sede de Sangue','Você precisa ter matado alguém.'),('cobica','Cobiça','Termine com 6 moedas ou mais.'),
('vaidade','Vaidade','Termine com 6 vidas ou mais.'),('segredos','Segredos','Termine com pelo menos 1 carta especial na mão.'),('massacre','Massacre','Pelo menos 2 jogadores precisam estar mortos.'),('heresia','Heresia','Pelo menos 2 objetivos da rodada precisam ter falhado.'),
('ruina','Ruína','O Cujo precisa ter perdido 5 vidas ou mais, ou já ter morrido.'),('martirio','Martírio','Termine com 2 vidas ou menos.'),('obsessao','Obsessão','Termine com 4 cartas ou mais na mão.'),('piedade','Piedade','Precisa haver mais vivos do que mortos.')]
it=[face(i,t,x) for i,t,x in IT];VI=back('verso_intencao','Verso das intenções')
add('Intencoes1.dc.html','Intenções 1 de 2','Intenções, folha 1 de 2',it[:9],'Intenções, folha 1 de 2. Corte nas linhas tracejadas.')
add('Intencoes2.dc.html','Intenções 2 de 2','Intenções, folha 2 de 2',it[9:]+[turn]*5,'Últimas 3 intenções e mais 5 resumos do turno.')
add('VersoIntencoes.dc.html','Verso: intenções','Verso das intenções',[VI]*9,'Verso das intenções. Imprima 2 vezes, atrás das 2 folhas.')
if not LOCAL:
    b={'Main.dc.html':{'x':0,'y':0,'w':794,'h':1123,'title':'Regras'}}
    for k,(f,t) in enumerate(S,1):b[f]={'x':(k%5)*874,'y':(k//5)*1243,'w':794,'h':1123,'title':t}
    j=json.load(open('project/canvas.json'));j['boards']=b;j['order']=list(b);json.dump(j,open('/tmp/ignorar.json','w'),ensure_ascii=False)
