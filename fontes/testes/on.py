import sys,time,random
sys.path.insert(0,'/home/claude/web3');exec(open('/home/claude/web3/t.py').read().split('with sync')[0]);random.seed(5);er=[]
src=open('/home/claude/web3/site/teste/index.html').read();open('/home/claude/web3/site/teste/t.html','w').write(src.replace('const h=window.claude?.hot;','window.__e=x=>eval(x);const h=window.claude?.hot;'))
LIM=int(sys.argv[1]);U='http://127.0.0.1:8788/teste/t.html'
def nova(b,n,w,h):
    c=b.new_context(viewport={'width':w,'height':h});c.add_init_script("localStorage.setItem('ocujot-opt',JSON.stringify({n:5,fast:1,snd:0,tr:1,al:2}))");g=c.new_page()
    g.on('pageerror',lambda e:er.append(n+'! '+str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.ev=lambda x:g.evaluate('x=>__e(x)',x);return g
s=open('/home/claude/web/on1.py').read();exec(s[s.index('def age(g):'):])
with sync_playwright() as p:
    b=p.chromium.launch();h=nova(b,'dono',1100,760);h.goto(U,wait_until='domcontentloaded');h.click('#on');h.fill('#nn','Kayky');h.click('#cr');h.wait_for_selector('.cdg',timeout=15000);cod=h.inner_text('.cdg').replace('\n','').strip()
    G=[h];EX={}
    for n,w,k in(('Ana',390,760),('Bia',1100,760)):
        g=nova(b,n,w,k);g.goto(U+'#sala-'+cod.lower(),wait_until='domcontentloaded');g.fill('#nn',n);g.click('#en');g.wait_for_selector('.cdg',timeout=15000);G.append(g)
    h.screenshot(path='/tmp/sala.png');h.click('#go');t=time.time();vaz=set();caiu=0;shot=0
    while time.time()-t<LIM:
        for g in G:
            if g.query_selector('#ov.int #ok'):
                try:g.click('#ov.int #ok',timeout=300)
                except:pass
            try:age(g)
            except Exception as x:ex=str(x)[:160];EX[ex]=EX.get(ex,0)+1
        for g in G[1:]:
            v=g.ev("S&&!S.end&&NET?S.p.map((p,i)=>i&&(p.av!=null||p.it)&&!p.pub&&!(S.p[0].sei||[]).includes(i)?i:0).filter(Boolean).join():''");v and vaz.add(v)
        r=h.ev('S?S.round:0')
        if r>=2 and not caiu:caiu=1;G[1].reload(wait_until='domcontentloaded');G[1].wait_for_timeout(500);G[1].fill('#nn','Ana');G[1].click('#en');G[1].wait_for_timeout(1500);print('voltou para a mesa:',G[1].ev('!!(NET&&NET.jog)'))
        if r>=3 and not shot:shot=1;G[1].screenshot(path='/tmp/cel.png');h.screenshot(path='/tmp/pc.png')
        if r>=2 and caiu and time.time()-t>45 and h.ev('S.end')is None:h.ev("S.end={w:'pacto',p:[0]}")
        if all(g.query_selector('#ho') for g in G):break
    print('mapas',[g.ev('S.mp') for g in G]);print('fim',[bool(g.query_selector('#ho')) for g in G],'rodada',r,'segredo vazou',vaz,EX,[g.ev('q&&JSON.stringify([q.t,q.key])') for g in G],'erros',er[:5]);h.wait_for_timeout(700);h.screenshot(path='/tmp/fim.png');G[1].screenshot(path='/tmp/fimcel.png')
    if h.query_selector('#ag'):h.click('#ag');h.wait_for_timeout(500);h.wait_for_timeout(1);h.wait_for_timeout(1500);print('segunda partida',h.ev('S.round+" "+S.p[0].hp'),G[2].ev('S.round+" "+S.p[0].hp'),er[:3])
