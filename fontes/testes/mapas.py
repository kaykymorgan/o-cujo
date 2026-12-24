import sys,re
src=open('mesa.py').read()
i=src.index('"""(()=>{');j=src.index('"""%(J,n,n)')
js=src[i+3:j].replace('%s;opt.n=%d','opt.n=NN').replace('R.create(%d)','R.create(NN)').replace("S.ph='turn'","S.mp=MPX;S.ph='turn'")
exec(src[:src.index("X=open")])
open('index_x.html','w').write(open('index.html').read().replace('const h=window.claude?.hot;','window.__e=x=>eval(x);const h=window.claude?.hot;'))
with sync_playwright() as p:
    b=p.chromium.launch();er=[]
    for nm,w,h,n,sc in(('d',1440,810,5,1),('m',390,780,4,1.5)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto('file:///home/claude/web3/index_x.html',wait_until='load');g.evaluate("localStorage.setItem('ocujo-opt',JSON.stringify({n:4,tr:1,snd:0,v2:1}))");g.reload(wait_until='load');g.add_style_tag(content=css)
        for k in range(8):
            g.evaluate("x=>{__e(x)}",js.replace('NN',str(n)).replace('MPX',str(k)));g.wait_for_timeout(1300);g.screenshot(path=f'/tmp/mp_{nm}{k}.png')
    print(er)
Z=Image.new('RGB',(1920,4*540))
for k in range(8):Z.paste(Image.open(f'/tmp/mp_d{k}.png').convert('RGB').resize((956,538),Image.LANCZOS),(k%2*960,k//2*540))
Z.save('/tmp/A.png')
Z=Image.new('RGB',(8*240,480))
for k in range(8):Z.paste(Image.open(f'/tmp/mp_m{k}.png').convert('RGB').resize((238,476),Image.LANCZOS),(k*240,0))
Z.save('/tmp/B.png')
