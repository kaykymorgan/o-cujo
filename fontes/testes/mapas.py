from pathlib import Path;exec(Path(__file__).with_name('t.py').read_text(encoding='utf-8').split('with sync')[0])
# monta a mesa no mapa MPX, com NN jogadores
js="(()=>{opt.n=NN;if(io)io.stop=true;modal('');S=R.create(NN);S.mp=MPX;S.ph='turn';S.obj='cacada';$('game').classList.remove('menu');measure();draw()})()"
with sync_playwright() as p:
    b=abre(p);er=[]
    for nm,w,h,n,sc in(('d',1440,810,5,1),('m',390,780,4,1.5)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sc);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto(URLX,wait_until='load');g.evaluate("localStorage.setItem('ocujot-opt',JSON.stringify({n:4,tr:1,snd:0,v2:1}))");g.reload(wait_until='load');g.add_style_tag(content=css)
        for k in range(8):
            g.evaluate("x=>{__e(x)}",js.replace('NN',str(n)).replace('MPX',str(k)));g.wait_for_timeout(1300);g.screenshot(path=f'{OUT}/mp_{nm}{k}.png')
    print(er)
Z=Image.new('RGB',(1920,4*540))
for k in range(8):Z.paste(Image.open(f'{OUT}/mp_d{k}.png').convert('RGB').resize((956,538),Image.LANCZOS),(k%2*960,k//2*540))
Z.save(f'{OUT}/A.png')
Z=Image.new('RGB',(8*240,480))
for k in range(8):Z.paste(Image.open(f'{OUT}/mp_m{k}.png').convert('RGB').resize((238,476),Image.LANCZOS),(k*240,0))
Z.save(f'{OUT}/B.png')
