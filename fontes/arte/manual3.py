from manualbase import *
V='#94372f'
def foto(a,w,h,pos='50% 30%'):return f'<div style="width:{w}px;height:{h}px;flex:none;background:url({im(a,max(w,int(h*1.15))+20,ART)}) {pos}/cover;outline:3px solid #1d1916"></div>'
def lado(w,h,a,t,b,iw,fs=28,ts=44,seed=1,rot=0,extra='',pos='50% 30%'):
    return pap(w,h,f'<div style="width:{w-52}px;height:{h-52}px;display:flex;gap:{20 if extra else 24}px;align-items:center;text-align:left">{extra}{foto(a,iw,h-56,pos)}<div style="flex:1"><div class=a style="font-size:{ts}px;color:{V}">{t}</div><div style="font:700 {fs}px/1.18 AL;margin-top:8px;text-wrap:balance">{b}</div></div></div>',cls='pl',seed=seed,rot=rot)
b_=lambda t:f'<span style="color:{V}">{t}</span>'
tit=lambda t,m='0 0 12px':f'<div class=a style="font-size:42px;margin:{m};text-shadow:0 2px 8px #000">{t}</div>'
# ---- regras
num=lambda n:f'<div style="width:58px;height:58px;border-radius:50%;background:#b8392c;color:#fff3d6;display:grid;place-items:center;font:400 40px/1 AM;outline:3px solid #1d1916;position:absolute;left:-14px;top:-14px;z-index:3">{n}</div>'
def passo_(n,a,t,b,sd,pos='50% 30%'):
    return f'<div style="position:relative">{num(n)}{pap(418,204,f"""<div style="width:372px;display:flex;gap:18px;align-items:center;text-align:left">{foto(a,132,152,pos)}<div><div class=a style="font-size:35px;color:{V}">{t}</div><div style="font:700 25px/1.16 AL;margin-top:6px">{b}</div></div></div>""",cls="pl",seed=sd)}</div>'
rg=f'''<div class=w style="left:80px;top:164px;width:1760px">{tit("Dois jeitos de vencer")}<div style="display:flex;justify-content:space-between">
{lado(868,226,'oferenda','Ritual',f"Juntem {b_('3 selos')}, com alguém morto. Uma rodada depois, vence quem está {b_('vivo')} e cumpriu a {b_('intenção secreta')}.",240,29,46,61)}{lado(868,226,'vontade','Pacto de Sangue',f"Seja o {b_('único vivo')} e vença sozinho.",240,29,46,62)}</div>
{tit("A rodada","22px 0 20px")}<div style="display:flex;justify-content:space-between">{passo_(1,'cacada','Objetivo',f"Abre um novo. Todos ganham {b_('1 moeda')}.",71)}{passo_(2,'humano','Turnos','Primeiro os fantasmas, depois os vivos.',72)}{passo_(3,'mascara','O Cujo','O dado escolhe quem ele ataca.',73)}{passo_(4,'adoracao','Selo',f"Objetivo cumprido? {b_('1\u00a0selo')} para o grupo.",74)}</div>
<div style="display:flex;justify-content:space-between;margin-top:26px">{lado(574,232,'duelo','Seu turno',f"{b_('1 ação:')} atacar, pegar 2 moedas ou usar um personagem.",168,26,40,81)}{lado(574,232,'ganancia','De graça',f"Pegar 1 carta, comprar 1 especial, usar especiais e {b_('combinar')} 2 iguais.",168,26,40,82)}{lado(574,232,'poltergeist','Morreu?',f"Vire fantasma. Com {b_('2 cartas')} roubadas ou {b_('4 moedas')}, você volta com 1 vida.",168,26,40,83)}</div></div>'''
# ---- o Cujo
q=np.zeros((1080,1920,3),np.float32)+np.array([.03,.025,.04],np.float32);sr=cv2.resize(bg,None,fx=1.06,fy=1.06);x0=int(1270*1.06)-415;c=sr[20:1100,x0:];k=np.clip((c.shape[1]-np.arange(c.shape[1])-40)/420,0,1)[None,:,None];q[:,:c.shape[1]]=q[:,:c.shape[1]]*(1-k)+c*k
PT={1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(2,0),(0,1),(2,1),(0,2),(2,2)]}
dado=lambda n,z=74:f'<div style="flex:none">{sv(S("M8 6L73 5 75 74 6 75Z","#b8392c",3.4)+"".join(dot(22+a*18.5,21+b*19,6.4,"#fff3d6") for a,b in PT[n]),"0 0 80 80",z,z,2)}</div>'
pw=''.join(lado(560,172,j['id'],j['n'],j['t'].replace(', além do alvo normal','').replace(' vida','\u00a0vida'),122,24,36,90+i,extra=dado(i+1)) for i,j in enumerate(D['j']))
pr=lambda t,b,sd,w=274:pap(w,176,f'<div style="width:{w-44}px"><div class=a style="font-size:33px;color:{V}">{t}</div><div style="font:700 25px/1.16 AL;margin-top:8px;text-wrap:balance">{b}</div></div>',cls='pl',seed=sd)
h=f'''<div class=w style="left:700px;top:158px;width:1140px">{tit("Todo fim de rodada, o dado decide o castigo","0 0 16px").replace("42px","36px")}<div style="display:grid;grid-template-columns:560px 560px;gap:16px 20px">{pw}</div>
<div style="display:grid;grid-template-columns:274px 1fr;gap:0 15px;margin-top:26px"><div>{tit("Bateu nele?","0 0 14px").replace("42px","36px")}</div><div>{tit("Quando ele morre","0 0 14px").replace("42px","36px")}</div>{pr("+1 moeda","a cada golpe",101)}<div style="display:flex;justify-content:space-between">{pr("+2 vidas","se causou 2 de dano",102)}{pr("+3 vidas","se causou 3 ou mais, e ainda leva moedas",103)}{pr("Último golpe","controla o próximo ataque dele",104)}</div></div></div>
<div class=w style="left:80px;top:820px">{pap(530,112,f'<div><div class=a style="font-size:38px;color:{V}">Vida: jogadores + 2</div><div style="font:700 25px/1.15 AL;margin-top:4px">Morto, ele volta na rodada seguinte</div></div>',cls="pl",seed=105)}</div>'''
B=pag('manual o Cujo',1920,1080,q,CS+TOP(5)+h,'linear-gradient(#08060aa0,#08060a00 24%)')
Z=Image.new('RGB',(1500,1700))
for i,m in enumerate((B,)):Z.paste(m.resize((1500,844),Image.LANCZOS),(0,850*i))
Z.save('/tmp/A.png')
