import re,json,sys,base64
src=open('gen.py').read();ns={}
exec("Y=RD=BL=PK=''\n"+src[src.index('DECK=['):src.index("box='width")],ns)
LOCAL=len(sys.argv)>1
order1='humano vampiro metamorfo papao bruxa mago necromante coracao lamina volta ganancia eclipse troca chantagem duelo julgamento mascara roleta mordida dilacerar fome arrastado escolha misericordia oferenda sacrificio cacada vontade jejum tregua verso_baralho verso_cujo verso_objetivo capa papel'.split()
ids='''2d2390ec5e3bcd6a56b46420b2503077 33cf013f9dfb5ade61c106a508a2b31b b4bdfacdcd7595ae7da162633ef91dc4 f9690f77a9378dabe1dbdbf0debc8c1b ec5759c90c354b1c5da7d71096751e4d 8b1ab84fe7fc912a12224debb270884f 80b7d70599d7c27e8fa5994d51314e69 d281e420f6ef1ebf8828379dbedade35 88f6bb69e0e981781192e258b62186f6 a7d0914cf8d6af570d4c7dc377f1c71a 120f802efd2399e302fb23fd7a23fcd1 1951cadcb649b571b9856add04f9c948 16861217297566f4bcac828538c91a88 198031506782c1a0c3e2cdb6c2850d93 dbb0efb70d64eb1824168b944bbb1156 b84b35f8bdc0e4be57e5ae503de40d2f 6b98d54c5dd30aa3d5e04ffefd87b279 bfa9b436802e909dc3d917abf9f06056
46839fa7dd275fa92557e1a4bf7c1f59 b1707cab7b4b24c5018d2dd83ace462b 7e540743e43c34892131df595e8b27cd abca0868193e8ae81f51ebe42b181975 a4fd34d4947e407abd295c3375d490b0 4e536ca0e249dd32b6a961a73e4047a6 0e16c64bb80ffa13d321cfff3d56ca86 11164a19b76d5797d8895e69465631e9 a93ff93b8d2d4662581a41fe3ab58b2b 89fc783e43a05ef7240b7516691aa7a7 b697d689ab06108a32a64f912b760383 74fa105e952e0aa7153ca3a694f873c1 39ef6f4dc68428147ec540850d794e02 90a566e51f0099774b06b1628f8b28e3 dff04c3574970eb107685434511e81d0 05975baf4e348d5c1c8e83b4ab9f2b50 cc692ba89a885a46755cd904ffbc29d2'''.split()
ID=dict(zip(order1,ids))
try:ID['capa']=open('capa.id').read().strip()
except:pass
def U(n):return 'data:image/jpeg;base64,'+base64.b64encode(open(f'img/{n}.jpg','rb').read()).decode() if LOCAL else '/_blob/'+ID[n]
INK='#1d1916'
GG="font-family: 'Grenze Gotisch', 'UnifrakturCook', serif; font-weight: 700"
box='position: relative; width: 238px; height: 333px; box-sizing: border-box; overflow: hidden'
CUT='<div style="position: absolute; left: 0; top: 0; width: 238px; height: 333px; box-sizing: border-box; border: 1px dashed #7d7264"></div>\n'
def bgimg(n,alt):return f'<img src="{U(n)}" alt="{alt}" style="position: absolute; left: 0; top: 0; width: 238px; height: 333px">'
def face(i,t,x,sub=''):
    s=f'<p style="margin: 0 0 2px; {GG}; font-size: 19px; line-height: 1; color: #7d2a22">{sub}</p>\n' if sub else ''
    return f'''<div style="{box}">
{bgimg(i,'')}
<h2 style="position: absolute; left: 30px; top: 187px; width: 178px; margin: 0; text-align: center; white-space: nowrap; {GG}; font-size: {21 if len(t)>15 else 24}px; line-height: 23px">{t}</h2>
<div style="position: absolute; left: 14px; top: 229px; width: 210px; height: 94px; display: flex; flex-direction: column; justify-content: center; text-align: center; font-size: 16px; line-height: 1.14">
{s}<p style="margin: 0; text-wrap: balance">{x}</p>
</div>
{CUT}</div>'''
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
turn=f'''<div style="{box}">
{bgimg('papel','')}
<div style="position: absolute; left: 12px; top: 12px; width: 214px; height: 309px; box-sizing: border-box; border: 2px solid {INK}; padding: 14px 14px 0; display: flex; flex-direction: column; gap: 8px; font-size: 16px; line-height: 1.16">
<h2 style="margin: 0; {GG}; font-size: 28px; line-height: 1; color: #7d2a22">Resumo</h2>
<p style="margin: 0"><b>Rodada:</b> objetivo, turnos, o Cujo age, selo.</p>
<p style="margin: 0"><b>Seu turno:</b> ataque (1 de dano) ou use 1 carta e puxe outra.</p>
<p style="margin: 0"><b>Frenesi:</b> o Cujo eliminou alguém? Joga de novo.</p>
<p style="margin: 0"><b>Vence:</b> o único vivo, ou até 2 vivos com 3 selos.</p>
</div>
{CUT}</div>'''
S=[]
def add(f,t,*a):sheet(f,*a);S.append((f,t))
cl=[face(i,t,x,s) for i,t,s,x in ns['CL']]
add('Classes.dc.html','Classes','Classes',cl+[turn]*2,'As 7 classes e 2 resumos para deixar na mesa. Corte nas linhas tracejadas.')
deck=[face(i,t,x) for i,t,x in ns['DECK'] for _ in range(4)]+[turn]
for n in range(5):add(f'Baralho{n+1}.dc.html',f'Baralho {n+1} de 5',f'Baralho, folha {n+1} de 5',deck[n*9:n*9+9],f'Baralho, folha {n+1} de 5. Corte nas linhas tracejadas.')
cj=[face(i,t,x) for i,t,x,c in ns['CUJO'] for _ in range(c)];ob=[face(i,t,x) for i,t,x in ns['OBJ']]
add('Cujo.dc.html','Cartas do Cujo','Cartas do Cujo',cj[:9],'Cartas do Cujo, 9 de 12. Corte nas linhas tracejadas.')
add('Objetivos.dc.html','Cujo e objetivos','Cartas do Cujo e objetivos',cj[9:]+ob,'Últimas 3 cartas do Cujo e os 6 objetivos.')
VB,VC,VO=back('verso_baralho','Verso do baralho'),back('verso_cujo','Verso das cartas do Cujo'),back('verso_objetivo','Verso dos objetivos')
add('VersoBaralho.dc.html','Verso do baralho','Verso do baralho',[VB]*9,'Verso do baralho. Imprima atrás das 5 folhas do baralho.')
add('VersoCujo.dc.html','Verso: Cujo','Verso das cartas do Cujo',[VC]*9,'Verso da folha com 9 cartas do Cujo.')
add('VersoObjetivos.dc.html','Verso: Cujo e objetivos','Verso do Cujo e dos objetivos',[VC]*3+[VO]*6,'Verso da folha com 3 cartas do Cujo e 6 objetivos.')
# regras: mesmo texto, com a edição da pessoa
m=open('main_v1.html').read();body=m[m.index('<div style="padding: 20px 44px 0'):m.index('</x-dc>')]
body=body.replace("font-family: Bevan, Rockwell, serif; font-weight: 400; font-size: 21px; color: #a32318",GG+"; font-size: 27px; line-height: 1; color: #7d2a22").replace('padding: 20px 44px 0','position: relative; padding: 10px 44px 0').replace('gap: 14px','gap: 13px').replace('gap: 4px','gap: 2px')
open(D+'Main.dc.html','w').write(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Regras do jogo O Cujo</title>
{HEAD}<div style="position: relative; width: 794px; height: 1123px; box-sizing: border-box; overflow: hidden; background: #e9e0cd; color: {INK}; font-family: Alegreya, Georgia, serif; font-weight: 500; font-size: 17px; line-height: 1.2; display: flex; flex-direction: column">
<img src="{U('papel')}" alt="" style="position: absolute; left: 0; top: 0; width: 794px; height: 1123px">
<div style="position: relative; height: 216px; flex: none">
<img src="{U('capa')}" alt="O Cujo, um bode preto de olhos vermelhos, numa floresta" style="position: absolute; left: 0; top: 0; width: 794px; height: 216px">
<h1 style="position: absolute; left: 44px; top: 56px; margin: 0; {GG}; font-size: 118px; line-height: 0.95">O Cujo</h1>
</div>
<p style="position: relative; margin: 6px 44px 6px; font-size: 19px; line-height: 1.2; font-weight: 700; text-align: center; text-wrap: balance">Vocês querem trazer de volta uma criatura antiga, que promete salvar o mundo. O Cujo não vai deixar. De 3 a 6 jogadores.</p>
{body}{TAIL}''')
if not LOCAL:
    b={'Main.dc.html':{'x':0,'y':0,'w':794,'h':1123,'title':'Regras'}}
    for k,(f,t) in enumerate(S,1):b[f]={'x':(k%6)*874,'y':(k//6)*1243,'w':794,'h':1123,'title':t}
    j=json.load(open('project/canvas.json'));j['boards']=b;j['order']=list(b);json.dump(j,open('project/canvas.json','w'),ensure_ascii=False)
