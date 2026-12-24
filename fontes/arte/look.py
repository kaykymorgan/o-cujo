import sys,re
from playwright.sync_api import sync_playwright
from PIL import Image
fs=sys.argv[1:]
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':794,'height':1123});im=[]
    for f in fs:
        s=open('project/'+f+'.dc.html').read();s=re.search(r'</helmet>(.*)</x-dc>',s,re.S)[1]
        g.set_content('<body style="margin:0">'+s,wait_until='domcontentloaded')
        print(f,g.evaluate("[...document.querySelectorAll('div,p')].filter(e=>e.scrollHeight>e.clientHeight+2&&getComputedStyle(e).display!='inline').map(e=>e.innerText.slice(0,30)+(e.scrollHeight-e.clientHeight))"))
        g.screenshot(path='x.png');im.append(Image.open('x.png').convert('RGB'))
    o=Image.new('RGB',(800*len(im),1123))
    for i,m in enumerate(im):o.paste(m,(i*800,0))
    o.save('look.png')
