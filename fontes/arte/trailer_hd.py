import art,io,re
from trailer_assets import doc,O
from PIL import Image
from playwright.sync_api import sync_playwright
t=open('/home/claude/tr/tr.html').read()
K=sorted(set(re.findall(r"'(\w+)'",re.search(r"const CT=\[(.*?)\]",t)[1]+re.search(r"const IT=\[(.*?)\]",t)[1])))
with sync_playwright() as p:
    g=p.chromium.launch().new_page(viewport={'width':1920,'height':1683})
    for k in K:
        b,f=art.A[k];g.set_content(doc('70 76 336 294.5',1920,1683,b+f,4,4));Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(f'{O}h_{k}.jpg',quality=88)
print(len(K))
