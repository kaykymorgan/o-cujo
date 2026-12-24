import base64,io,sys,json,os
sys.argv=['x']
from conceitos import FC,pg
from PIL import Image
D=json.load(open('dados.json'));IM='/home/claude/web3/img/';OUT='/home/claude/out/'
def u(p,w=None,q=88):
    m=Image.open(p).convert('RGB')
    if w:m=m.resize((w,int(m.height*w/m.width)),Image.LANCZOS)
    o=io.BytesIO();m.save(o,'JPEG',quality=q);return 'data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
PC,CEL=u('/tmp/proc.png',q=92),u('/tmp/cel.png',q=92);ca={}
def img(n,w=476):
    if (n,w) not in ca:ca[n,w]=u(IM+n+'.jpg',w)
    return ca[n,w]
FA=base64.b64encode(open('/home/claude/cujo/node_modules/@fontsource/alegreya/files/alegreya-latin-700-normal.woff2','rb').read()).decode()
CSS=FC+f"@font-face{{font-family:AL;font-weight:700;src:url(data:font/woff2;base64,{FA})}}"+"""
*{margin:0;box-sizing:border-box}body{position:relative;overflow:hidden;color:#efe2ca;font:500 30px/1.35 AL;background:#0a080c}
.bg{position:absolute;inset:0;background-size:cover}.v{position:absolute;inset:0}
h1,h2,h3,.a{font-family:amarante;font-weight:400;-webkit-text-stroke:.014em currentColor;line-height:1}
h1{font-size:104px}h1::after,.ln{content:"";display:block;height:5px;background:#c8372c;margin-top:.2em;clip-path:polygon(0 50%,8% 0,92% 0,100% 50%,92% 100%,8% 100%)}
.w{position:absolute}.l{color:#b9a68b;font-size:27px;letter-spacing:.02em}
.op{font-family:amarante;font-size:50px;line-height:1.36;color:#d3c1a6;position:relative;-webkit-text-stroke:.012em currentColor}.op.s{color:#fff3d6;font-size:62px}
.op.s::before,.dm::before{content:"";position:absolute;left:-.62em;top:.54em;width:.25em;height:.25em;background:#e2432f;transform:rotate(45deg)}
.po{display:inline-block;width:92px;height:92px;border-radius:50%;background-size:cover;border:3px solid #efe2ca;box-shadow:0 6px 18px #000a}.po.n{filter:grayscale(1) brightness(.45);border-color:#6d6055}
.nu{display:flex;gap:44px;font:400 62px/1 amarante;color:#8d7f6c}.nu b{font-weight:400;position:relative}.nu .s{color:#fff3d6}.nu .s::after{content:"";position:absolute;left:50%;bottom:-26px;width:14px;height:14px;margin-left:-7px;background:#e2432f;transform:rotate(45deg)}
.cx{display:flex;gap:16px}.cx b{width:96px;height:112px;display:grid;place-items:center;font:700 74px/1 AL;color:#fff3d6;background:#0a080ccc;border:2px solid #8a6f55;border-bottom:4px solid #c8372c}
.ca{border-bottom:3px solid #c8372c;padding:4px 0 8px;font:500 44px/1.1 AL;color:#fff3d6}
.sl{position:relative;height:4px;background:#5a4c42;margin:26px 0 14px}.sl i{position:absolute;left:0;top:0;height:4px;background:#c8372c}.sl u{position:absolute;top:-11px;width:26px;height:26px;background:#fff3d6;transform:rotate(45deg);margin-left:-13px;box-shadow:0 0 0 4px #c8372c}
.cd{position:relative;width:var(--w);aspect-ratio:476/666;background-size:100% 100%;border-radius:calc(var(--w)*.035);box-shadow:0 0 0 calc(var(--w)*.008) #0a080c,0 14px 34px #000c;container-type:inline-size;color:#1d1916;text-align:center}
.cd h3{position:absolute;left:12%;right:12%;top:55.6%;font-size:10.6cqw;line-height:1.15;white-space:nowrap}.cd p{position:absolute;left:6%;right:6%;top:68.5%;height:28.5%;display:flex;flex-direction:column;justify-content:center;font:500 6.7cqw/1.16 AL;text-wrap:balance}
.th{position:relative;width:100%;aspect-ratio:380/310;background-size:138% auto;background-position:50% 13%;box-shadow:0 0 0 2px #5d4d41}.th.s{box-shadow:0 0 0 4px #e2432f,0 0 34px #e2432f77}.th span{position:absolute;left:0;right:0;bottom:0;padding:22px 4px 5px;font:400 24px/1 amarante;text-align:center;background:linear-gradient(#0a080c00,#0a080cee 60%);color:#fff3d6}
"""
def shot(n,W,H,body,css='',bg=None,ve='linear-gradient(90deg,#08060af2 0,#08060ac8 26%,#08060a00 52%)',blur=0):
    pg.set_viewport_size({'width':W,'height':H});b=bg or(PC if W>H else CEL)
    pg.set_content(f'<style>{CSS}{css}</style><div class=bg style="background-image:url({b});{f"filter:blur({blur}px);inset:-20px" if blur else ""}"></div><div class=v style="background:{ve}"></div>{body}');pg.wait_for_timeout(350)
    m=Image.open(io.BytesIO(pg.screenshot())).convert('RGB');m.save(OUT+n+'.jpg',quality=92);return m
po=lambda n,c='':f'<span class="po {c}" style="background-image:url({img("ui_"+n,200)})"></span>'
def card(x,w,t=None,s=None):return f'<div class=cd style="--w:{w}px;background-image:url({img(x["i"])})"><h3>{x["n"]}</h3><p>{f"<b style=\'color:#94372f\'>{s}</b>" if s else ""}<span>{t or x["t"]}</span></p></div>'
FACES=['voce','zefa','bento','lurdes','tiao','caetana'];MUR='linear-gradient(#08060ad9,#08060ad9)'
S={}
lug=lambda n,nm,s,c='':f'<div style="display:flex;align-items:center;gap:30px">{po(n,c).replace("po ","po g ")}<div><div class=a style="font-size:52px;{"color:#7d7062" if c else ""}">{nm}</div><span class=l {"style=color:#6d6055" if c else ""}>{s}</span></div></div>'
FUN=['Batedor']*5+['Tanque']*3+['Suporte']*3+['Controle']*3+['Coringa']*3
def nav(s):return ''.join(f'<div class="op {"s" if t==s else ""}" style="font-size:{46 if t==s else 38}px;line-height:1.5">{t}</div>' for t in('Regras','Personagens','Especiais','Objetivos','Intenções','Combinar','O Cujo'))
x=D['p'][4]

OUT='/tmp/m_'
C='h1{font-size:120px}.op{font-size:64px}.op.s{font-size:78px}.l{font-size:36px}.cx b{width:150px;height:172px;font-size:112px}.nu{font-size:84px;gap:80px}.ca{font-size:58px}.po{width:140px;height:140px}.po.g{width:150px;height:150px}'
VT='linear-gradient(180deg,#08060af0 0,#08060ad0 46%,#08060a30 66%,#08060a00 100%)'
A=[]
A.append(shot('1',1080,1920,f'''<div class=w style="left:90px;top:120px;right:90px"><h1 style="width:max-content">Nova partida</h1><p class=l style="margin-top:56px">Jogadores</p><div class=nu style="margin-top:18px"><b>3</b><b class=s>4</b><b>5</b><b>6</b></div><div style="display:flex;gap:14px;margin-top:80px">{po("voce")}{po("zefa")}{po("bento")}{po("lurdes")}{po("tiao","n")}{po("caetana","n")}</div><div style="margin:70px 0 0 56px"><div class="op s">Começar</div><div class=op>Ver cartas</div><div class=op>Voltar</div></div></div>''',C,ve=VT))
lg=lug
A.append(shot('2',1080,1920,f'''<div class=w style="left:90px;top:110px;right:90px"><h1 style="width:max-content">Sala</h1><div style="display:flex;align-items:center;gap:46px;margin-top:50px"><div class=cx><b>Q</b><b>W</b><b>X</b><b>Z</b></div></div><div class=a style="font-size:50px;color:#ee7a66;margin-top:34px">Copiar convite</div><div style="display:grid;grid-template-columns:1fr 1fr;gap:44px 20px;margin-top:64px">{lg("voce","Kayky","Você")}{lg("zefa","Ana","Na sala")}{lg("bento","Vaga","Ou um bot","n")}{lg("lurdes","Vaga","Ou um bot","n")}</div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:74px"><span class=l>Lugares</span><div class=nu style="font-size:64px;gap:56px"><b>3</b><b class=s>4</b><b>5</b><b>6</b></div></div><div style="display:flex;justify-content:space-between;align-items:center;margin-top:54px"><span class=l>Vitórias para vencer</span><div class=nu style="font-size:64px;gap:50px"><b>−</b><b style="color:#fff3d6">3</b><b>+</b></div></div><div style="margin:78px 0 0 56px"><div class="op s">Começar</div><div class=op>Sair da sala</div></div></div>''',C,ve=MUR,blur=5))
gr=''.join(f'<div class="th {"s" if k==4 else ""}" style="background-image:url({img(p["i"],340)})"><span style="font-size:34px">{p["n"]}</span></div>' for k,p in enumerate(D['p']))
A.append(shot('3',1080,1920,f'''<div class=w style="left:70px;top:100px;right:0"><h1 style="font-size:100px;width:max-content">Manual</h1><div style="display:flex;gap:52px;margin:46px 0 0 40px;white-space:nowrap;overflow:hidden"><div class=op style="font-size:46px">Regras</div><div class="op s" style="font-size:54px">Personagens</div><div class=op style="font-size:46px">Especiais</div><div class=op style="font-size:46px">Objetivos</div><div class=op style="font-size:46px">Intenções</div></div><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:26px 24px;margin:46px 70px 0 0">{gr}</div></div><div class="w op" style="left:110px;bottom:70px">Voltar</div>''',C,ve=MUR,blur=7))
A.append(shot('4',1080,1920,f'''<div class=w style="left:200px;top:150px">{card(x,680)}</div><div class=w style="left:120px;right:120px;top:1170px;text-align:center"><p style="font-size:38px;color:#ee7a66">Batedor, 3 no baralho</p><h3 style="font-size:56px;margin-top:34px">Combinada</h3><p style="font-size:40px;margin-top:16px;color:#d8c8ae">{D["cb"][x["i"]]["t"]}</p></div><div class=w style="left:90px;right:90px;bottom:110px;display:flex;justify-content:space-between"><span class=op>Anterior</span><span class=op>Voltar</span><span class=op>Próxima</span></div>''',C,ve=MUR,blur=7))
Z=Image.new('RGB',(4*560+30,960),'#1a1518')
for k,m in enumerate(A):Z.paste(m.resize((540,960),Image.LANCZOS),(k*565,0))
Z.save('/home/claude/out/submenus no celular.jpg',quality=92)
