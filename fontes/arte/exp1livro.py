import base64,io,art,sys
from PIL import Image
from playwright.sync_api import sync_playwright
exec(open('look2.py').read().split('with sync')[0].replace('sys.argv','["",""]').replace('import sys,re','import re'))
INK='#1d1916';RED='#7d2a22';W='#f3e8d2'
_c={}
def U(n,crop=0):
    k=(n,crop)
    if k not in _c:
        a=Image.open(f'img/{n}.jpg').convert('RGB')
        if crop:a=a.crop((102,111,612,558))   # só o desenho
        b=io.BytesIO();a.save(b,'JPEG',quality=88);_c[k]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
    return _c[k]
pic=lambda n,w,x='':f'<img class="pic" src="{U(n,1)}" style="width:{w}px;height:{round(w*447/510)}px;{x}">'
def dado(n,w=54):
    P={1:[(0,0)],2:[(-9,-9),(9,9)],3:[(-10,-10),(0,0),(10,10)],4:[(-9,-9),(9,-9),(-9,9),(9,9)],5:[(-10,-10),(10,-10),(0,0),(-10,10),(10,10)],6:[(-9,-11),(9,-11),(-9,0),(9,0),(-9,11),(9,11)]}[n]
    return f'<svg class="dd" viewBox="-24 -24 48 48" width="{w}" height="{w}"><g filter="url(#r)"><path d="M-18-19Q0-21 18-19Q21 0 19 18Q0 21-19 19Q-21 0-18-19Z" fill="#efe4cb" stroke="{INK}" stroke-width="2.6"/>'+''.join(f'<circle cx="{x}" cy="{y}" r="3.6" fill="{RED if n==1 else INK}"/>' for x,y in P)+'</g></svg>'
pages=[]
def pg(inner,cls='',num=True,bg='papel'):
    n=len(pages)+1
    ft=f'<div class="ft {"l" if n%2==0 else "o"}"><span>A morte não é nada</span><b>{n}</b></div>' if num else ''
    pages.append(f'<section class="{cls}"><img class="bg" src="{U(bg)}"><div class="in">{inner}</div>{ft}</section>')
pg('<div class="cp"><p>O Cujo, expansão 1</p><h1>A morte<br>não é nada</h1></div>','capa',False,'exp1_capa')
pg(f'''{pic('enterrado',330,'margin:6px auto 0')}
<h2 style="margin-top:26px">Ninguém foi embora.</h2>
<p class="g">Eles morreram na floresta, um depois do outro, e foram enterrados às pressas. O ritual não podia esperar.</p>
<p class="g">Só que a terra dali não segura ninguém. Os mortos voltaram a andar, a cobrar dívidas e a escolher lado.</p>
<p class="g r">Você ainda pode morrer. Mas agora vai continuar jogando.</p>''')
q=lambda n,t,x:f'<div class="ln"><i>{n}</i><div><b>{t}</b><br>{x}</div></div>'
pg(f'''<h1>O que vem aqui</h1><p>São <b>34 cartas</b>, para jogar junto com o jogo base.</p>
<div class="qt">{q(18,'Personagens','4 Zumbis, 4 Coveiros, 4 Poltergeists, 4 Múmias e mais 2 Sacerdotes')}{q(8,'Especiais','2 de cada: Tábua dos Espíritos, Sino Fúnebre, Enterrado Vivo e Velório')}{q(4,'Objetivos','Luto, Almas Gêmeas, Condenação e Emboscada')}{q(4,'Intenções','Oblação, Laço Eterno, Inveja e Sacrilégio')}</div>
<h2>Como juntar</h2><ol><li>Embaralhe cada tipo de carta com as do jogo base.</li><li>Prepare a mesa como sempre: 5 vidas, 3 personagens, 1 moeda e 1 intenção.</li><li>Separe um dado para cada fantasma e para cada infectado.</li></ol>
<p class="nt">As regras do jogo base continuam valendo. A única regra nova são os <b>fantasmas</b>.</p>''')
pg(f'''<h1>Fantasmas</h1>{pic('fantasma',424)}<p class="g">Quem morre <b>continua no jogo</b>, sem cartas e sem moedas, mas com a sua intenção secreta.</p><p class="g">Os fantasmas jogam <b>primeiro na rodada</b>, na ordem em que morreram.</p>''','nt1')
pg(f'''<h1>A vez do fantasma</h1><p class="g">Escolha um jogador vivo. <b>Depois</b>, role o dado.</p>
<div class="pi"><div>{dado(2)}{dado(4)}{dado(6)}</div><h2>Par: proteger</h2><p>O próximo dano que ele sofrer nesta rodada é <b>1 menor</b>.</p></div>
<div class="pi"><div>{dado(1)}{dado(3)}{dado(5)}</div><h2>Ímpar: assombrar</h2><p>Roube <b>1 carta ao acaso</b> da mão dele e deixe na sua frente. Não dá para usar.</p></div>
<h2>Voltar à vida</h2><p>Juntou <b>3 cartas</b>? Pode voltar com <b>2 vidas</b> e essas cartas na mão. Você também volta se alguém usar a Volta do Além.</p>
<h2>O fantasma pode vencer?</h2><p>No Ritual, só com as intenções <b>Oblação</b> ou <b>Laço Eterno</b>. As outras pedem que você esteja vivo.</p>
''','nt1')
def pers(i,n,h,t,extra,w=400):pg(f'<h1>{n}</h1><p class="hb">{h}</p>{pic(i,w,"margin:0 auto")}<p class="g c">{t}</p>{extra}')
pers('zumbi','Zumbi','Vírus','Cause <b>1 de dano</b> e infecte um jogador. Ele rola o dado para saber quanto dura.',f'''<div class="dz"><div>{dado(1,38)}{dado(2,38)}{dado(3,38)}<b>1 rodada</b></div><div>{dado(4,38)}{dado(5,38)}{dado(6,38)}<b>2 rodadas</b></div></div>
<p>O infectado perde <b>1 vida no começo de cada turno</b>. Deixe o dado na frente dele, marcando quantas faltam.</p><p><b>A cura:</b> a Bênção do Sacerdote tira o vírus e ainda dá 1 vida.</p>''',312)
pw=lambda i,n,t,x:f'<div>{pic(i,104)}<b>{n}. {t}</b><span>{x}</span></div>'
pg(f'''<h1>Coveiro</h1><p class="hb">Barganha</p><div class="cv">{pic('coveiro',196)}<div><p>Escolha uma das trocas:</p><p><b>Com um jogador:</b> dê 1 carta sua e pegue 1 da mão dele, sem olhar.</p><p><b>Com o Cujo:</b> entregue 1 carta, role o dado e use o poder que sair em quem você quiser.</p></div></div>
<div class="pw">{pw('arrastado',1,'Arrastado','Perde o próximo turno')}{pw('fome',2,'Fome','Perde a mão e puxa 1 personagem')}{pw('mordida',3,'Mordida','Perde 1 vida')}{pw('sussurro',4,'Sussurro','Revela a intenção')}{pw('escolha',5,'Escolha Cruel','Perde 2 vidas, ou aponta alguém e cada um perde 1')}{pw('dilacerar',6,'Dilacerar','Perde 2 vidas')}</div>''')
pers('poltergeist','Poltergeist','Assombro','Um jogador <b>mostra a mão</b> para a mesa toda. Depois, pegue <b>2 moedas</b> de qualquer jogador.','''<p>Pode ser a mesma pessoa ou duas diferentes. A intenção secreta continua escondida.</p><p>Mostrou, guardou: as cartas voltam para a mão. Quem não prestou atenção, perdeu.</p>''')
pers('mumia','Múmia','Faixas','Deixe esta carta na frente de um jogador, pode ser você. Até o <b>seu</b> próximo turno, ele <b>não sofre dano</b>.','''<p>Vale contra ataques, contra o Cujo e contra o vírus.</p><p>As faixas só seguram <b>dano</b>. Perder cartas, moedas ou o turno ainda acontece.</p>''')
esp=lambda i,n,c,x:f'<div class="es">{pic(i,228)}<div><h2>{n}</h2><p class="pr"><img src="{U("preco")}"><b>{c}</b></p><p>{x}</p></div></div>'
pg(f'''<h1>Especiais</h1>{esp('tabua','Tábua dos Espíritos',3,'Olhe em segredo a intenção de um jogador. Se alguém já morreu, olhe a de <b>dois</b>.')}{esp('sino','Sino Fúnebre',3,'<b>O Cujo ataca agora.</b> Role os dois dados, como no fim da rodada.')}<p class="nt">O que você viu na Tábua é seu. Pode contar a verdade, mentir ou vender.</p>''')
pg(f'''<h1 class="iv">Especiais</h1>{esp('enterrado','Enterrado Vivo',3,'Escolha um jogador. No próximo turno, ele <b>não pode usar cartas</b>.')}{esp('velorio','Velório',4,'Todos os outros jogadores <b>descartam 1 carta</b>, à escolha deles.')}<p class="nt">Enterrado Vivo ainda deixa atacar, comprar, pegar moedas e pegar carta.</p>''')
q4=lambda l:'<div class="q4">'+''.join(f'<div>{pic(i,214)}<h2>{n}</h2><p>{x}</p></div>' for i,n,x in l)+'</div>'
pg('<h1>Objetivos</h1>'+q4([('luto','Luto','Ninguém pode ganhar vida nem moedas nesta rodada.'),('almas','Almas Gêmeas','Cada um entrega 1 carta em segredo. Pelo menos duas precisam ser iguais.'),('condenacao','Condenação','No 3, todos apontam para um vivo. Os fantasmas também. Se a maioria apontar para a mesma pessoa, ela perde 1 vida.'),('emboscada','Emboscada','Dois jogadores precisam atacar a mesma pessoa nesta rodada.')]))
pg('<h1>Intenções</h1>'+q4([('oblacao','Oblação','Esteja <b>morto</b> quando o Ritual acontecer.'),('laco','Laço Eterno','Você e quem está à sua esquerda: os dois vivos ou os dois mortos.'),('inveja','Inveja','Nenhum outro vivo pode ter mais vidas que você.'),('sacrilegio','Sacrilégio','Termine com um Sacerdote na mão.')])+'<p class="nt">Oblação e Laço Eterno podem vencer mortos.</p>')
ps=lambda n,t,x:f'<div class="ln"><i>{n}</i><div><b>{t}</b><br>{x}</div></div>'
pg(f'''<h1>A rodada agora</h1><div class="qt">{ps(1,'Objetivo','Abra um novo. A cada 3 rodadas, tem Noite da Sorte.')}{ps(2,'Fantasmas','Cada um escolhe um vivo e rola o dado.')}{ps(3,'Turnos','Se estiver infectado, perca 1 vida. Depois, faça sua ação.')}{ps(4,'O Cujo ataca','Dois dados, como sempre.')}{ps(5,'Selo','Almas Gêmeas e Condenação são resolvidas aqui. Cumpriram? O grupo ganha 1 selo.')}</div>
<h2>Como se vence</h2><p>Igual ao jogo base: <b>Pacto de Sangue</b> ou <b>Ritual</b>. Um fantasma não conta como vivo, então ele não impede o Pacto.</p>''')
d=lambda a,b:f'<p class="qa"><b>{a}</b><br>{b}</p>'
pg('<h1>Dúvidas</h1>'+d('O Humano passa o dano do Zumbi?','Sim, e o vírus vai junto para quem recebeu.')+d('E a Múmia?','Quem está com as faixas não sofre o dano e não é infectado. Se já estava, pula aquela perda. A proteção de um fantasma também evita o vírus, se zerar o dano.')+d('Dá para infectar duas vezes?','Não. Espere o vírus acabar.')+d('O vírus matou. De quem é a morte?','De quem usou o Zumbi. Ele fica com as moedas.')+d('O poder do Cujo na mão do Coveiro é ataque de quem?','Do Coveiro. O Escudo bloqueia e o Humano desvia.')+d('Usei o Coveiro sem outra carta na mão.','Não pode. A Barganha precisa de uma carta para entregar.')+d('O Sino pode acertar quem tocou?','Pode.'))
pg('<div class="cp f"><h2>Morrer é só o começo.</h2><p>34 cartas. Precisa do jogo base O Cujo.<br>3 a 6 jogadores.</p></div>','capa',False,'exp1_fim')
ORF="""()=>{const c=t=>{t=t.replace(/(^|[\\s(])(\\d+) (?=[a-zà-ú])/g,'$1$2\\u00a0');for(let k=0;k<3;k++){const m=/^([\\s\\S]*\\S)[ \\n]+(\\S+)\\s*$/.exec(t);if(!m||(k&&m[2].length>=(k>1?8:11)))break;t=m[1]+'\\u00a0'+m[2]}return t};document.querySelectorAll('p,li,td:last-child,.ln div,.cb section>div>div:last-child,.pw span,.dt>div').forEach(e=>{const w=document.createTreeWalker(e,4),n=[];while(w.nextNode())if(w.currentNode.data.trim())n.push(w.currentNode);const u=n.pop();if(!u)return;const a=u.data;if(a.trim().includes(' ')&&a.trim().length>9)u.data=c(a);else{const p=n.pop();if(p&&/\\S\\s+$/.test(p.data))p.data=p.data.replace(/\\s+$/,'\\u00a0');else if(p&&/^\\s/.test(a))u.data=a.replace(/^\\s+/,'\\u00a0')}})}"""
CSS=css+f'''*{{box-sizing:border-box}}body{{margin:0}}section{{position:relative;width:560px;height:795px;overflow:hidden;font:500 18px/1.32 Alegreya,serif;color:{INK};break-after:page;background:#e9e0cd}}.bg{{position:absolute;inset:0;width:560px;height:795px}}.in{{position:absolute;inset:38px 44px 52px}}
h1,h2,.hb,.ln i,.cp p,.ex{{font-family:"Grenze Gotisch";font-weight:700}}h1{{font-size:49px;line-height:.95;margin:0 0 12px}}h2{{font-size:29px;line-height:1;margin:20px 0 6px;color:{RED}}}p{{margin:9px 0 0;text-wrap:pretty}}.g{{font-size:21px;line-height:1.32;margin-top:13px}}.r{{color:{RED};font-weight:700}}.c{{text-align:center;text-wrap:balance}}.hb{{font-size:29px;line-height:1;color:{RED};margin:-6px 0 14px}}
.pic{{display:block;border:2.5px solid {INK};object-fit:cover}}.nt{{margin-top:18px;padding-top:12px;border-top:2px solid {INK}}}ol{{margin:8px 0 0;padding-left:22px}}li{{margin-top:6px}}
.ft{{position:absolute;left:44px;right:44px;bottom:22px;display:flex;justify-content:space-between;font-size:13.5px}}.ft.l{{flex-direction:row-reverse}}
.ln{{display:grid;grid-template-columns:52px 1fr;gap:12px;align-items:start;margin-top:13px}}.ln i{{font-style:normal;font-size:44px;line-height:.95;color:{RED};text-align:center}}.ln b{{font-size:21px}}
.nt1{{color:{W};background:#43303f}}.nt1 .bg{{opacity:.13;mix-blend-mode:luminosity}}.nt1 h2{{color:#e6c57e}}.nt1 .pic{{margin:4px auto 22px;border-color:{INK};outline:2px solid #e6c57e}}.pi{{margin-top:22px}}.pi>div{{display:flex;gap:8px}}.pi h2{{margin-top:10px;font-size:33px}}.pi p{{font-size:21px;margin-top:4px}}
.dz{{display:flex;justify-content:space-between;margin:16px 0 14px;padding:10px 0;border:solid {INK};border-width:2px 0}}.dz>div{{display:flex;align-items:center;gap:3px}}.dz b{{margin-left:7px;font-size:18px}}
.cv{{display:grid;grid-template-columns:196px 1fr;gap:18px}}.cv p{{font-size:17px}}.cv p:first-child{{margin:0}}.pw{{display:grid;grid-template-columns:repeat(3,1fr);gap:14px 16px;margin-top:20px;padding-top:16px;border-top:2px solid {INK}}}.pw>div{{display:flex;flex-direction:column;align-items:center;text-align:center;font-size:15px;line-height:1.18}}.pw b{{font-size:17px;margin:6px 0 1px}}
.es{{display:grid;grid-template-columns:228px 1fr;gap:18px;align-items:center;margin-top:34px}}.es h2{{margin:0;font-size:32px}}.es p{{font-size:19px}}.pr{{position:relative;width:44px;height:44px;margin:9px 0 0!important}}.pr img{{width:44px;height:44px;border-radius:50%}}.pr b{{position:absolute;inset:0;text-align:center;font:700 28px/41px "Grenze Gotisch"}}.iv{{visibility:hidden}}
.q4{{display:grid;grid-template-columns:214px 214px;justify-content:space-between;gap:22px 0}}.q4 h2{{margin:10px 0 0;font-size:27px}}.q4 p{{margin-top:3px;font-size:16.5px;line-height:1.22}}.qa{{margin-top:13px;font-size:17.5px}}.qa b{{color:{RED}}}
.capa{{color:#efe4cb}}.cp{{position:absolute;left:-44px;right:-44px;top:-20px;text-align:center}}.cp p{{font-size:27px;line-height:1;margin:0;color:#e6c57e}}.cp h1{{font-size:66px;line-height:.84;margin:3px 0 0}}.ex{{position:absolute;left:0;right:0;bottom:-32px;text-align:center;font-size:27px;line-height:1;margin:0}}.capa .f{{top:330px}}.capa .f h2{{color:#efe4cb;font-size:46px;margin:0 0 16px}}.capa .f p{{font:500 18px/1.4 Alegreya,serif;color:#efe4cb}}'''
SV='<svg width="0" height="0" style="position:absolute"><filter id="r"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2"/></filter></svg>'
doc=lambda b,x='':f'<html lang="pt-BR"><title>O Cujo - A morte não é nada</title><style>{CSS}{x}</style>{SV}{b}</html>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':559,'height':794})
    g.set_content(doc(''.join(pages),'@page{size:559px 794px;margin:0}'));g.evaluate(ORF);g.evaluate('document.fonts.ready');g.wait_for_timeout(600)
    print(g.evaluate("""[...document.querySelectorAll('.in')].flatMap(e=>e.scrollWidth>e.clientWidth+90?[e.innerText.slice(0,20)]:[])"""),g.evaluate("""[...document.querySelectorAll('section:not(.capa)')].map((s,i)=>{const t=s.getBoundingClientRect(),f=s.querySelector('.ft').getBoundingClientRect().top;const m=Math.max(...[...s.querySelectorAll('.in *')].map(e=>e.getBoundingClientRect().bottom));return [i+2,Math.round(f-m)]}).filter(x=>x[1]<4).join(' | ')"""),len(pages))
    g.pdf(path='/home/claude/out/A morte nao e nada - livreto.pdf',width='559px',height='794px',print_background=True)
    # montagem para imprimir: A4 deitado, frente e verso, dobra no meio
    N=len(pages);o=[]
    for k in range(N//4):o+=[(N-2*k,1+2*k),(2+2*k,N-1-2*k)]
    g.set_content(doc(''.join(f'<div class="fl">{pages[a-1]}{pages[c-1]}</div>' for a,c in o),'@page{size:1123px 794px;margin:0}.fl{display:flex;width:1123px;height:794px;break-after:page;justify-content:center}.fl{overflow:hidden}.fl:last-child{break-after:auto}.fl section{break-after:auto;flex:none;width:561px;height:794px}.fl .bg{width:561px}'));g.evaluate(ORF);g.evaluate('document.fonts.ready');g.wait_for_timeout(600)
    g.pdf(path='/home/claude/out/A morte nao e nada - para imprimir.pdf',width='1123px',height='794px',print_background=True)
