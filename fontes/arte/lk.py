src=open('gen3.py').read();exec(src[:src.index('\nPE=[(')]);inv={v:k for k,v in ID.items()}
import sys,re,base64
from playwright.sync_api import sync_playwright
from PIL import Image
def ff(n,w,p):return f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{base64.b64encode(open('node_modules/@fontsource/'+p,'rb').read()).decode()})}}"
css=ff('Grenze Gotisch',700,'grenze-gotisch/files/grenze-gotisch-latin-700-normal.woff2')+ff('Alegreya',500,'alegreya/files/alegreya-latin-500-normal.woff2')+ff('Alegreya',700,'alegreya/files/alegreya-latin-700-normal.woff2')
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':794,'height':1123});im=[]
    for f in sys.argv[2:]:
        s=re.search(r'</helmet>(.*)</x-dc>',open('project/'+f+'.dc.html').read(),re.S)[1];s=re.sub(r'/_blob/([a-f0-9]+)',lambda m:'data:image/jpeg;base64,'+base64.b64encode(open('img/'+inv[m[1]]+'.jpg','rb').read()).decode() if m[1] in inv else m[0],s)
        g.set_content(f'<style>{css}body{{margin:0}}</style>'+s);g.evaluate('document.fonts.ready');g.wait_for_timeout(200)
        print(f,g.evaluate("[...document.querySelectorAll('div,p,h2')].filter(e=>e.scrollHeight>e.clientHeight+3||e.scrollWidth>e.clientWidth+1).map(e=>e.innerText.slice(0,40)+(e.scrollHeight-e.clientHeight))"),g.evaluate("Math.max(...[...document.querySelectorAll('li,p')].map(e=>e.getBoundingClientRect().bottom))"))
        g.screenshot(path='x.png');im.append(Image.open('x.png').convert('RGB'))
    o=Image.new('RGB',(800*len(im),1123))
    for i,m in enumerate(im):o.paste(m,(i*800,0))
    o.save(sys.argv[1])
