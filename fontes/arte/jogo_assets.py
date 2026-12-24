from sala import *
import som as SO
IMG='/home/claude/web3/img/'
def bg(a):return np.asarray(Image.open(a).convert('RGB')).astype(np.float32)/255
def salva(b,n,q=82):Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8)).save(IMG+n+'.webp',quality=q,method=6)
salva(bg('/tmp/proc.png'),'n_menu_w',84);salva(bg('/tmp/cel.png'),'n_menu_c',84)
w=bg('/tmp/sala_pc.png');salva(w,'n_cena_w');salva(bg('/tmp/sala_cel.png'),'n_cena_c')
for a,n,fx,fy,fs in(('/tmp/sala_pc_f.png','n_fogo_w',1270,850,.95),('/tmp/sala_cel_f.png','n_fogo_c',545,1615,.85)):
    b=bg(a).copy();glow(b,fx,fy+40,620,(1,.52,.2),.62,300);fogo_(b,fx,fy,fs);glow(b,fx,fy-60*fs,330*fs,(1,.55,.2),.42);salva(b,n)
q=np.zeros((1080,1920,3),np.float32);c=w[:,310:];q[:,:c.shape[1]]=c;m=w[:,:640][:,::-1];k=np.clip(np.arange(640)/200,0,1)[None,:,None];q[:,1280:]=q[:,1280:]*(1-k)+m*k;salva(q,'n_cujo_w')
# bonecos: aceso, fantasma e sombra, já com a sombra deitada
def im_(a,n,q=88):
    a=np.clip(a,0,1);Image.fromarray((a*255).astype(np.uint8),'RGBA').save(IMG+n+'.webp',quality=q,method=6)
s=.9;PX=int(290*s)
POS=dict(voce=735,zefa=905,lurdes=1085,caetana=1455,tiao=1635,bento=1800)
for n,x in POS.items():
    l=fig(n,s,1 if x>1270 else -1,amb=.95);h,w_=l.shape[:2];H,W=h+int(24*s),w_+2*PX
    def monta(l,k=.55,sh=1):
        a=l[...,3];sk=float(np.clip((x-1270)/260,-.8,.8));ln=.24;fy=682*s;m=np.zeros((H,W),np.float32)
        if sh:
            m=cv2.warpAffine(a,np.float32([[1,-sk*.5,PX+sk*.5*fy],[0,-ln,fy+ln*fy]]),(W,H));m=cv2.GaussianBlur(m,(0,0),5)*k
            e=np.zeros((H,W),np.float32);cv2.ellipse(e,(int(PX+298*s),int(fy)),(int(110*s),int(17*s)),0,0,360,.6,-1);m=np.clip(m+cv2.GaussianBlur(e,(0,0),6),0,.8)
        o=np.zeros((H,W,4),np.float32);o[...,:3]=[.02,.02,.04];o[...,3]=m;al=l[...,3:];p=o[:h,PX:PX+w_];A=al+p[...,3:]*(1-al)
        rgb=(l[...,:3]*al+p[...,:3]*p[...,3:]*(1-al))/np.maximum(A,1e-4);o[:h,PX:PX+w_]=np.dstack([rgb,A]);return o
    im_(monta(l),'n_b_'+n);im_(monta(fig(n,s,0,1),.3),'n_s_'+n,80)
    g_=fig(n,s,0,amb=1.);a=g_[...,3];y=g_[...,:3].mean(2,keepdims=True);f=np.clip((1.02-np.linspace(0,1,h))/.35,0,1)[:,None]
    o=y*np.array([.72,1.0,1.08])*1.05+np.array([.10,.17,.2]);im_(monta(np.dstack([np.clip(o,0,1),a*f*.84]).astype(np.float32),sh=0),'n_f_'+n)
print(W,H,PX)
# papéis
def papel(w,h,c,n,ex=0,seed=3):
    r=random.Random(seed);j=lambda:r.uniform(-3.4,3.4);art.rnd.seed(seed)
    f=lambda dy=0:f'M{6+j():.1f} {7+j()+dy:.1f}L{w*.3:.0f} {5+j()+dy:.1f} {w*.7:.0f} {6+j()+dy:.1f} {w-6+j():.1f} {6+j()+dy:.1f}L{w-5+j():.1f} {h*.5+dy:.1f} {w-6+j():.1f} {h-7+j()+dy:.1f}L{w*.6:.0f} {h-5+j()+dy:.1f} {w*.25:.0f} {h-6+j()+dy:.1f} {7+j():.1f} {h-6+j()+dy:.1f}L{5+j():.1f} {h*.45+dy:.1f}Z'
    st=r.getstate();sh=''
    if ex:sh=F(f(ex),'#4a1512')+L(f(ex),3);r.setstate(st)
    s=sh+S(f(),c,3.4)+L(f'M14 14H{w-14}V{h-14}H14Z',1.6);H=h+ex+2
    g.set_viewport_size({'width':2*w,'height':2*H});g.set_content(I+sv(s,f'0 0 {w} {H}',2*w,2*H,3));Image.open(io.BytesIO(g.screenshot(omit_background=True))).save(IMG+n+'.webp',quality=92,method=6)
papel(240,68,BONE,'n_p_tag');papel(240,68,'#f0dfae','n_p_amar',seed=5);papel(240,68,'#b8392c','n_p_verm',seed=7);papel(240,68,'#a39a85','n_p_cinz',seed=9)
papel(270,300,BONE,'n_p_carta',seed=4);papel(110,140,BONE,'n_p_letra',seed=6);papel(110,140,'#4a3a3d','n_p_vazio',seed=8);papel(440,118,'#b8392c','n_p_bt',9,seed=2);papel(80,80,BONE,'n_p_quad',seed=11)
def ic(s,vb,w,h,n):
    g.set_viewport_size({'width':w,'height':h});g.set_content(I+sv(s,vb,w,h,2));Image.open(io.BytesIO(g.screenshot(omit_background=True))).save(IMG+n+'.webp',quality=92,method=6)
ic(crown(60,64,1),'-4 -4 128 80',256,160,'n_coroa')
ic(''.join(C(x,y,30,OCHRE,2.8,16)+L(f'M{x-30} {y}v9q30 20 60 0v-9',2.8) for x,y in((-34,34),(34,34),(0,46),(0,14)))+C(0,14,30,'#d3ad63',2.8,16),'-72 -12 144 90',216,135,'n_moeda')
ic(S('M30 3L56 32 30 61 4 32Z','#f0dfae',4)+S('M30 20L42 32 30 45 18 32Z','#b8392c',2.6),'-2 -2 64 68',128,136,'n_pino')
for n,f in(('vig',SO.d_vig),('ala',SO.d_ala),('req',SO.d_req)):
    g.set_viewport_size({'width':456,'height':360});g.set_content(I+sv(f(),'0 0 380 300',456,360,3));Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(IMG+'n_t_'+n+'.webp',quality=86)
