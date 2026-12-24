import random,base64
from playwright.sync_api import sync_playwright
from PIL import Image
from pathlib import Path
import tempfile
RAIZ=Path(__file__).resolve().parents[2];SITE=RAIZ/'site';FONT=RAIZ/'node_modules/@fontsource'
OUT=(Path(tempfile.gettempdir())/'cujo-testes').as_posix();Path(OUT).mkdir(exist_ok=True) # as capturas saem aqui
URL=(SITE/'index.html').as_uri();URLX=Path(OUT,'index_x.html').as_uri()
# index_x: cópia do jogo com __e, para o teste mexer por dentro
Path(OUT,'index_x.html').write_text((SITE/'index.html').read_text(encoding='utf-8').replace('<head>',f'<head><base href="{SITE.as_uri()}/">',1).replace('const h=window.claude?.hot;','window.__e=x=>eval(x);const h=window.claude?.hot;'),encoding='utf-8')
def abre(p):return p.chromium.launch(channel='chrome',args=['--disable-features=LocalNetworkAccessChecks,LocalNetworkAccessChecksWebSockets'])
# fontes locais são opcionais: npm i @fontsource/alegreya @fontsource/grenze-gotisch
def ff(n,w,p):return f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode((FONT/p).read_bytes()).decode()})}}" if (FONT/p).exists() else ''
css='/**/'+ff('Grenze Gotisch',700,'grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff2')+ff('Alegreya',500,'alegreya/files/alegreya-latin-500-normal.woff2')+ff('Alegreya',700,'alegreya/files/alegreya-latin-700-normal.woff2')
with sync_playwright() as p:
    b=abre(p)
    for name,w,h in(('m',375,667),('d',760,820)):
        g=b.new_page(viewport={'width':w,'height':h});errs=[];g.on('pageerror',lambda e:errs.append(str(e)));shots=[];keys=set();ends=[]
        g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto(URL,wait_until='domcontentloaded');g.add_style_tag(content=css);g.wait_for_timeout(500)
        def sh(k):
            if k not in keys and len(keys)<7:keys.add(k);g.screenshot(path=f'{OUT}/{name}_{len(keys)}.png');shots.append(f'{OUT}/{name}_{len(keys)}.png')
        sh('t');g.evaluate("localStorage.setItem('ocujot-opt',JSON.stringify({n:6,hp:3,fast:1}))");g.reload(wait_until='domcontentloaded');g.add_style_tag(content=css);g.click('#st')
        for i in range(900):
            ov=g.query_selector('#ov.on')
            if ov:
                if g.query_selector('#ag'):
                    ends.append(g.inner_text('#ov h2'));sh('fim')
                    if len(ends)>=1:break
                    g.click('#ag');continue
                x=g.query_selector('#go') or g.query_selector('#ok');x and x.click();continue
            st=g.query_selector('#stage.on')
            if st:
                if g.query_selector('#stage .card'):g.wait_for_timeout(260);sh('carta')
                try:g.click('#stage',timeout=300)
                except:pass
                continue
            if g.query_selector('#a1'):
                sh('vez');r=random.random();ok=g.query_selector_all('#hand .card.ok, #shop .card.ok')
                try:
                    if ok and r<.6:random.choice(ok).click(timeout=500);g.wait_for_timeout(60);sh('detalhe')
                    elif r<.8:g.click('#a1',timeout=500);g.wait_for_timeout(40);sh('alvo');random.choice(g.query_selector_all('#ask [data-i]')).click(timeout=500)
                    else:g.click(random.choice(['#a2','#a3']),timeout=500)
                except Exception as e:pass
            elif g.query_selector('#ask [data-i]'):
                if g.query_selector('#ask .cc'):sh('cartas')
                try:random.choice(g.query_selector_all('#ask [data-i]')).click(timeout=500)
                except:pass
            elif g.query_selector('#w'):
                try:g.click('#w',timeout=300)
                except:pass
            g.wait_for_timeout(50)
        print(name,'passos',i,ends,'erros',errs[:3],'largura',g.evaluate('document.documentElement.scrollWidth'),'altura',g.evaluate('document.documentElement.scrollHeight'),keys)
        im=[Image.open(x).convert('RGB') for x in shots];o=Image.new('RGB',(sum(x.width+8 for x in im),h));x=0
        for a in im:o.paste(a,(x,0));x+=a.width+8
        o.save(f'{OUT}/{name}.png')
