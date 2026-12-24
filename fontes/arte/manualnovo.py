from sala import *
import json
D=json.load(open('dados.json'));IM='/home/claude/web3/img/';ch={}
def im(n,w,crop=None):
    if (n,w,crop) not in ch:
        m=Image.open(IM+n+'.jpg').convert('RGB')
        if crop:k=m.width/476;m=m.crop(tuple(int(v*k) for v in crop))
        m=m.resize((w,int(m.height*w/m.width)),Image.LANCZOS);o=io.BytesIO();m.save(o,'JPEG',quality=90);ch[n,w,crop]='data:image/jpeg;base64,'+base64.b64encode(o.getvalue()).decode()
    return ch[n,w,crop]
ART=(70,76,406,370)
CS='''<style>.cd{position:relative;width:var(--w);aspect-ratio:476/666;background-size:100% 100%;border-radius:calc(var(--w)*.03);container-type:inline-size;color:#1d1916;text-align:center;box-shadow:0 0 0 calc(var(--w)*.011) #0d0a0c,0 calc(var(--w)*.05) calc(var(--w)*.09) #000c}
.cd h3{position:absolute;left:12%;right:12%;top:55.4%;font:400 10.4cqw/1.15 AM;-webkit-text-stroke:.012em currentColor;white-space:nowrap}.cd p{position:absolute;left:7%;right:7%;top:68.5%;height:28%;display:flex;align-items:center;justify-content:center;font:700 6.9cqw/1.16 AL;text-wrap:balance}
.mi{position:relative;aspect-ratio:1/1.13;background:#e3d8bf;outline:3px solid #0d0a0c;box-shadow:0 6px 0 #0008}.mi i{position:absolute;left:5%;right:5%;top:4.5%;height:76%;background-size:cover;background-position:center;outline:2px solid #1d1916}.mi b{position:absolute;left:0;right:0;bottom:2.5%;font:400 var(--f)/1 AM;color:#1d1916;text-align:center;-webkit-text-stroke:.012em currentColor}.mi.s{outline:6px solid #e2432f;transform:scale(1.07) rotate(-1.5deg);z-index:2;box-shadow:0 0 34px #ff6a3a}</style>'''
def carta(x,w,st=''):return f'<div class=cd style="--w:{w}px;background-image:url({im(x["i"],min(476,int(w*1.3)))});{st}"><h3>{x["n"]}</h3><p>{x["t"]}</p></div>'
def mini(x,s,f):return f'<div class="mi {"s" if s else ""}" style="--f:{f}px"><i style="background-image:url({im(x["i"],260,ART)})"></i><b>{x["n"]}</b></div>'
AB=['Regras','Personagens','Especiais','Objetivos','Intenções','O Cujo']
def abas(sel,fs=36,gap=14):
    o=''
    for i,t in enumerate(AB):
        s=i==sel;w=int(len(t)*fs*.53+54);o+=pap(w,int(fs*1.9),f'<span class=a style="color:{"#fff3d6" if s else "#1d1916"}">{t}</span>',c='#b8392c' if s else BONE,cls='pl',fs=fs,seed=30+i,rot=(-1,1)[i%2],st='transform:scale(1.08)' if s else 'filter:brightness(.82)')
    return f'<div style="display:flex;gap:{gap}px;align-items:center">{o}</div>'
bg=np.asarray(Image.open('/tmp/sala_pc.png').convert('RGB')).astype(np.float32)/255
TOP=lambda s:f'<div class=w style="left:80px;top:52px" ><div class=a style="font-size:88px">Manual</div></div><div class=w style="right:80px;top:64px">{abas(s)}</div><div class=w style="left:80px;top:990px">{pap(150,64,"<span class=a>Voltar</span>",cls="pl",fs=34,seed=9)}</div>'
VE='linear-gradient(#08060ac0,#08060a8c 40%,#08060ac0)'
P=D['p'];k=4;x=P[k]
comb=lambda w,fs,x=x:pap(w,int(fs*5.9),f'<div style="width:{w-70}px;text-align:left;text-wrap:balance"><span class=a style="font-size:{int(fs*1.25)}px;color:#94372f">Combinada</span><div style="font:700 {fs}px/1.2 AL;margin-top:6px">{D["cb"][x["i"]]["t"]}</div></div>',cls='pl',seed=41)
A=pag('manual A album',1920,1080,bg,CS+TOP(1)+f'<div class=w style="left:80px;top:196px;width:1210px;display:grid;grid-template-columns:repeat(6,1fr);gap:24px 20px">{"".join(mini(p,i==k,25) for i,p in enumerate(P))}</div><div class=w style="left:1392px;top:180px">{carta(x,430)}<div style="margin:36px 0 0 -10px">{comb(450,27)}</div></div>',VE)
seq=[(-2,300,.0),(2,300,0),(-1,380,0),(1,380,0),(0,520,0)];h=''
for d,w,_ in seq:
    p=P[k+d];cx=960+(0 if d==0 else (1 if d>0 else -1)*(455 if abs(d)==1 else 775));hh=w*666/476;h+=f'<div class=w style="left:{cx-w/2}px;top:{535-hh/2}px;transform:rotate({d*3}deg);filter:brightness({(1,.6,.36)[abs(d)]})">{carta(p,w)}</div>'
seta=lambda q:pap(92,108,f'<span class=a style="font-size:96px;display:block;margin-top:-14px">{"‹" if q<0 else "›"}</span>',cls="pl",seed=12+q)
B=pag('manual B leque',1920,1080,bg,CS+TOP(1)+h+f'<div class=w style="left:620px;top:500px">{seta(-1)}</div><div class=w style="left:1208px;top:500px">{seta(1)}</div><div class=w style="left:600px;top:908px">{comb(720,27)}</div><div class="w a" style="right:80px;top:1000px;font-size:36px">{k+1} de {len(P)}</div>',VE)
R=[('oferenda','Ritual','Juntem 3 selos, com 1 morto. Uma rodada depois, vence quem está vivo e cumpriu a intenção.'),('vontade','Pacto de Sangue','Ou seja o único vivo e vença sozinho.'),('duelo','Seu turno','1 ação: atacar, pegar 2 moedas ou usar um personagem.'),('ganancia','De graça','Pegar 1 carta, comprar e usar especiais, combinar 2 iguais.'),('mascara','O Cujo','Ataca alguém no fim da rodada. Bater nele dá moeda, matar dá vida.'),('poltergeist','Morreu?','Vira fantasma. Com 2 cartas ou 4 moedas, você volta.')]
q=''.join(pap(560,370,f'<div style="width:510px;display:grid;justify-items:center"><div style="width:510px;height:172px;background:url({im(a,520,ART)}) center 38%/cover;outline:3px solid #1d1916"></div><div class=a style="font-size:42px;color:#94372f;margin:12px 0 4px">{t}</div><div style="font:700 26px/1.16 AL;height:92px;display:grid;align-content:center;text-wrap:balance">{b}</div></div>',cls='pl',seed=50+i,rot=(-.7,.5,-.4,.6,-.5,.7)[i]) for i,(a,t,b) in enumerate(R))
C_=pag('manual regras',1920,1080,bg,CS+TOP(0)+f'<div class=w style="left:80px;top:190px;display:grid;grid-template-columns:repeat(3,560px);gap:22px 40px">{q}</div><div class=w style="right:80px;top:984px">{bot(360,76,"Jogar o tutorial",38)}</div>',VE)
Z=Image.new('RGB',(1280,2180))
for i,m in enumerate((A,B,C_)):Z.paste(m.resize((1280,720),Image.LANCZOS),(0,730*i))
Z.save('/tmp/A.png')
