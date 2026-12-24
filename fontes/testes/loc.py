exec(open('t.py').read().split('with sync')[0]);import time
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    # partidas inteiras contra bots, com as telas de verdade
    for n,w,h in((3,390,780),(4,1280,720),(6,1280,720)):
        g=b.new_page(viewport={'width':w,'height':h});g.on('pageerror',lambda e:er.append(str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto('file:///home/claude/web3/index_x.html',wait_until='load');g.evaluate("n=>localStorage.setItem('ocujo-opt',JSON.stringify({n,tr:1,snd:0}))",n);g.reload(wait_until='load');g.click('#st');g.click('#go')
        g.evaluate("x=>{__e(x)}","(()=>{window.K={};const st=setTimeout;window.setTimeout=(f,t,...a)=>st(f,Math.min(t||0,40),...a);setInterval(()=>{const o=document.querySelector('#ov.int #ok');if(o)o.click();if(q&&answer){K[q.key||q.t]=1;answer(R.bot(S,0,q))}},8)})()");t=time.time()
        while time.time()-t<70 and not g.query_selector('#ag'):g.wait_for_timeout(300)
        print(n,'fim' if g.query_selector('#ag') else 'NÃO ACABOU',g.evaluate("()=>Object.keys(K).join(' ')"));g.wait_for_timeout(500);g.screenshot(path=f'/tmp/l{n}.png')
    # treino
    g=b.new_page(viewport={'width':1280,'height':720});g.on('pageerror',lambda e:er.append('treino '+str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto('file:///home/claude/web3/index_x.html',wait_until='load');g.click('#hw');t=time.time()
    while time.time()-t<80 and not g.query_selector('[data-rb]'):
        for s in('#tuc','#go','.dt','[data-s="0"]','.can','.ch','.hc.ok'):
            e=g.query_selector(s)
            if e and e.is_visible():
                try:e.click(timeout=300)
                except Exception:pass
        g.wait_for_timeout(120)
    print('treino',bool(g.query_selector('[data-rb]')),er[:5])
