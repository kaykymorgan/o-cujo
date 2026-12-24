import sys,time,random
from pathlib import Path;exec(Path(__file__).with_name('t.py').read_text(encoding='utf-8').split('with sync')[0]);random.seed(5);er=[]
# antes, na raiz: npx wrangler dev. Uso: python fontes/testes/on.py 90
LIM=int(sys.argv[1]);U='http://localhost:8787/'
def nova(b,n,w,h):
    c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("localStorage.setItem('ocujot-opt',JSON.stringify({n:5,fast:1,snd:0,tr:1,al:2}))");g=c.new_page();g.route(U,lambda r:r.fulfill(body=Path(OUT,'index_x.html').read_text(encoding='utf-8').replace(f'<base href="{SITE.as_uri()}/">',''),content_type='text/html'))
    g.on('pageerror',lambda e:er.append(n+'! '+str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.ev=lambda x:g.evaluate('x=>__e(x)',x);return g
# responde a pergunta que estiver na tela, como um bot
def age(g):g.ev("""(()=>{if(!q||!answer)return;let v;try{v=R.bot(S,0,q)}catch{}if(q.t==='action'){const j=JSON.stringify(v);v=q.legal.find(a=>JSON.stringify(a)===j)||q.legal[0]}else if(!q.opts.some(o=>o.v===v))v=q.opts[0].v;answer(v)})()""")
with sync_playwright() as p:
    b=abre(p);h=nova(b,'dono',1100,760);h.goto(U,wait_until='domcontentloaded');h.click('#on');h.fill('#nn','Kayky');h.click('#cr');h.wait_for_selector('.cdg',timeout=15000);cod=h.inner_text('.cdg').replace('\n','').strip()
    G=[h];EX={}
    for n,w,k in(('Ana',390,760),('Bia',1100,760)):
        g=nova(b,n,w,k);g.goto(U+'#sala-'+cod.lower(),wait_until='domcontentloaded');g.fill('#nn',n);g.click('#en');g.wait_for_selector('.cdg',timeout=15000);G.append(g)
    h.screenshot(path=f'{OUT}/sala.png');h.click('#go');t=time.time();vaz=set();caiu=0;shot=0
    while time.time()-t<LIM:
        for g in G:
            if g.query_selector('#ov.int #ok'):
                try:g.click('#ov.int #ok',timeout=300)
                except:pass
            try:age(g)
            except Exception as x:ex=str(x)[:160];EX[ex]=EX.get(ex,0)+1
        for g in G[1:]:
            v=g.ev("S&&!S.end&&NET&&NET.jog?S.p.map((p,i)=>i&&(p.av!=null||p.it)&&!p.pub&&!(S.p[0].sei||[]).includes(i)?i:0).filter(Boolean).join():''");v and vaz.add(v)
        r=h.ev('S?S.round:0')
        if r>=2 and not caiu:caiu=1;G[1].reload(wait_until='domcontentloaded');G[1].wait_for_timeout(500);G[1].fill('#nn','Ana');G[1].click('#en');G[1].wait_for_timeout(1500);print('voltou para a mesa:',G[1].ev('!!(NET&&NET.jog)'))
        if r>=3 and not shot:shot=1;G[1].screenshot(path=f'{OUT}/cel.png');h.screenshot(path=f'{OUT}/pc.png')
        if r>=2 and caiu and time.time()-t>45 and h.ev('S.end')is None:h.ev("S.end={w:'pacto',p:[0]}")
        if all(g.query_selector('#ho') for g in G):break
    print('mapas',[g.ev('S.mp') for g in G]);print('fim',[bool(g.query_selector('#ho')) for g in G],'rodada',r,'segredo vazou',vaz,EX,[g.ev('q&&JSON.stringify([q.t,q.key])') for g in G],'erros',er[:5]);h.wait_for_timeout(700);h.screenshot(path=f'{OUT}/fim.png');G[1].screenshot(path=f'{OUT}/fimcel.png')
    if h.query_selector('#ag'):h.click('#ag');h.wait_for_timeout(500);h.wait_for_timeout(1);h.wait_for_timeout(1500);print('segunda partida',h.ev('S.round+" "+S.p[0].hp'),G[2].ev('S.round+" "+S.p[0].hp'),er[:3])
