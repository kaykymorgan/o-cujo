import sys
from pathlib import Path;exec(Path(__file__).with_name('t.py').read_text(encoding='utf-8').split('with sync')[0])
from PIL import Image
css+=ff('Alegreya',800,'alegreya/files/alegreya-latin-800-normal.woff2')
SZ={'d':(1440,810),'m':(390,780)}
which=sys.argv[1] if len(sys.argv)>1 else 'dm'
FIM="S.round=7;['juramento','cobica','contrato','vinganca','heresia','ruina'].forEach((k,i)=>S.p[i]&&(S.p[i].it=k));S.p.forEach((p,i)=>p.av=(i+1)%S.n);S.p[3].dead=true;"
with sync_playwright() as p:
    b=abre(p);er=[]
    for nm in which:
        w,h=SZ[nm];g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1 if nm=='d' else 2);g.on('pageerror',lambda e:er.append(str(e)[:300]));g.route('**/fonts.googleapis.com/**',lambda r:r.abort())
        g.goto(URLX,wait_until='load');g.evaluate("localStorage.setItem('ocujot-opt',JSON.stringify({n:4,tr:1,snd:0,al:3}))");g.reload(wait_until='load');g.add_style_tag(content=css);g.wait_for_timeout(600);S=[]
        def E(x):
            try:g.evaluate("x=>{__e(x)}",x)
            except Exception as e:er.append(x[:60]+' '+str(e)[:200])
        def sh(x=None):
            if x:E(x)
            g.wait_for_timeout(550);g.screenshot(path=f'{OUT}/z.png');S.append(Image.open(f'{OUT}/z.png').convert('RGB').copy())
        sh();sh('nova()');sh('online()')
        N="NET={host:%s,code:'QWXZ',seats:[],al:3,prazo:()=>null,esp:()=>'',grava(){},sair(){}};"
        sh(N%'true'+"telaSala([{nome:'Kayky'},{nome:'Ana'},{nome:'Bia'},{nome:'Rafa'}],6,0,3,[])");sh(N%'false'+"telaSala([{nome:'Kayky'},{nome:'Ana'}],4,1,3,[])")
        sh("NET=null;som(title)")
        for k in range(6):sh(f"todas(title,{k})")
        if nm=='m':sh("todas(title,1,4,1)")
        sh("recado('Quem é você?','A partida já começou. Escolha o seu lugar para voltar.',[['Ana',1],['Rafa',1],['Sair',0]],()=>{})")
        E("opt.n=6;S=R.create(6);measure()")
        sh(FIM+"S.p[5].dead=true;S.end={w:'ritual',p:[0,1]};finish()");sh(FIM+"S.end={w:'ritual',p:[1,4]};finish()")
        E("opt.n=4;S=R.create(4);measure()")
        sh(FIM+"S.p.forEach((p,i)=>p.dead=i>0);S.end={w:'pacto',p:[0]};finish()");sh(FIM+"S.p[0].dead=true;S.p[1].dead=false;S.end={w:'cujo',rit:1,p:[]};finish()")
        sh("opt.n=4;begin()");E("$('ok').click()");g.wait_for_timeout(1500);sh("menu()");sh("modal('')")
        W=640 if nm=='d' else 300;H=int(W*h/w);c=3 if nm=='d' else 6
        for q in range(0,len(S),12):
            L=S[q:q+12];Z=Image.new('RGB',(c*W,-(-len(L)//c)*H))
            for i,m in enumerate(L):Z.paste(m.resize((W,H),Image.LANCZOS),(i%c*W,i//c*H))
            Z.save(f'{OUT}/N{nm}{q//12}.png')
        for i,m in enumerate(S):m.save(f'{OUT}/n_{nm}_{i}.png')
    print(er[:8])
