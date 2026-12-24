from pathlib import Path;exec(Path(__file__).with_name('t.py').read_text(encoding='utf-8').split('with sync')[0]);import time
with sync_playwright() as p:
    b=abre(p);er=[]
    # treino
    g=b.new_page(viewport={'width':1280,'height':720},reduced_motion='reduce');g.on('pageerror',lambda e:er.append('treino '+str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort());g.goto(URLX,wait_until='load');g.click('#hw');t=time.time();H=[]
    tx0=''
    while time.time()-t<60 and not g.query_selector('[data-rb]'):
        for s in('#tuc','#go','.dt','[data-s="0"]','.can','.ch','.hc.ok'):
            e=g.query_selector(s)
            if e and (s!='[data-s="0"]' or 'Lâmina' in tx0):
                try:e.evaluate('x=>x.click()')
                except Exception:pass
        tx=g.evaluate("()=>document.getElementById('tu')?.innerText||''").split('\n')[0];tx0=tx
        if tx and (not H or H[-1]!=tx):H.append(tx)
        g.wait_for_timeout(120)
    g.screenshot(path=f'{OUT}/tr.png');print(len(H));print('treino',bool(g.query_selector('[data-rb]')),er[:5])
