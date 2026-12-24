import sys;sys.argv=['x']
from sala import *
IMG='/home/claude/web3/img/'
w=np.asarray(Image.open('/tmp/semcujo_pc.png').convert('RGB')).astype(np.float32)/255
q=np.zeros((1080,1920,3),np.float32);c=w[:,310:];q[:,:c.shape[1]]=c;m=w[:,:640][:,::-1];k=np.clip(np.arange(640)/200,0,1)[None,:,None];q[:,1280:]=q[:,1280:]*(1-k)+m*k
f=q[96:96+520];Image.fromarray((np.clip(f,0,1)*255).astype(np.uint8)).save(IMG+'n_mata.webp',quality=84,method=6)
# o Cujo da floresta, sentado à mesa
u=open('ui.py').read();i=u.index("b='M-10 560Q10");j=u.index("E['ui_cujo']");t=u[i:j].replace("'#1b1518'","'#0b0a10'").replace("'#5d4a58'","'#241c26'").replace("'#2b1f28'","'#121016'").replace("goat(320,268,1.28)","goat(320,268,1.28,f='#0f0d14',horn='#1c161d')").replace("'#221a1f'","'#0e0c12'").replace("TAN,2.4","'#8d7d66',2.4")
art.rnd.seed(8);exec(t);s=s.replace(ROSE,'#3a2830')
for c_ in ('stroke="'+BONE,'stroke="'+TAN):s=s.replace(c_,'stroke="#4a3b42')
for k_ in(-1,1):s+=G('translate(320 268) scale(1.28)',F(f'M{k_*13} 6Q{k_*24}-16 {k_*45}-12Q{k_*38} 9 {k_*13} 6Z','#fff0d2')+f'<rect class="f" x="{k_*29-8}" y="-6" width="16" height="5.500" rx="2" fill="#7a1512"/>')
l=ras(s,'0 0 640 560',960,840);a=l[...,3];o=l[...,:3];e=np.maximum(rim(a,0,5),.6*np.maximum(rim(a,5,1),rim(a,-5,1)))[...,None]*.8*np.clip(1.25-np.linspace(0,1,840),0,1)[:,None,None];o=o*(1-e)+np.array([1,.62,.52])*e
Image.fromarray((np.clip(np.dstack([o,a]),0,1)*255).astype(np.uint8),'RGBA').save(IMG+'n_cj.webp',quality=90,method=6)
# madeira fria
z=np.asarray(Image.open(IMG+'ui_mesa.jpg').convert('RGB')).astype(np.float32)/255;g_=z.mean(2,keepdims=True);z=(z*.42+g_*.58)*np.array([.98,.88,1.0]);Image.fromarray((np.clip(z,0,1)*255).astype(np.uint8)).save(IMG+'n_mesa.webp',quality=82,method=6)
# neve acumulada na borda da mesa
rn=random.Random(5)
def monte(W,H,seed,cor,cl):
    r=random.Random(seed);x=-20;d=f'M-20 {H}V{H*.5:.0f}'
    while x<W+20:w_=r.uniform(90,240);d+=f'q{w_*.35:.0f} {-r.uniform(10,30):.0f} {w_:.0f} {r.uniform(-7,7):.0f}';x+=w_
    return d
W,H=1920,110;r=random.Random(4);x=-30;P=[]
while x<W+60:P.append((x,r.uniform(26,48)));x+=r.uniform(90,210)
topo_='M-30 80'+''.join(f'L{x:.0f} {y:.0f}' if i==0 else f'Q{(P[i-1][0]+x)/2:.0f} {min(P[i-1][1],y)-r.uniform(4,14):.0f} {x:.0f} {y:.0f}' for i,(x,y) in enumerate(P))
B_=[(x,r.uniform(66,100)) for x,_ in P][::-1];bx=''.join(f'L{x:.0f} {y:.0f}' if i==0 else f'Q{(B_[i-1][0]+x)/2:.0f} {max(B_[i-1][1],y)+r.uniform(-14,8):.0f} {x:.0f} {y:.0f}' for i,(x,y) in enumerate(B_))
n=ras(F(topo_+bx+'Z','#fff'),f'0 0 {W} {H}',W,H);a=n[...,3];yy=np.linspace(0,1,H)[:,None];XX=np.linspace(-1,1,W)[None,:]
base_=np.array([.36,.34,.45])*(1-np.exp(-(XX/.45)**2))[...,None]+np.array([.72,.50,.54])*np.exp(-(XX/.45)**2)[...,None];base_=base_*(1.12-.35*yy)[...,None]
e=(rim(a,0,5)*np.clip(1.5-yy*2,0,1))[...,None];o=base_*(1-e)+np.array([1,.68,.6])*e;tx=cv2.GaussianBlur(np.random.default_rng(3).normal(0,1,(H,W)).astype(np.float32),(0,0),sigmaX=26,sigmaY=2);o=o*(1+.05*(tx/tx.std())[...,None])
sh=cv2.GaussianBlur(cv2.warpAffine(a,np.float32([[1,0,0],[0,1,8]]),(W,H)),(0,0),4)*.55;A=a+sh*(1-a);rgb=(o*a[...,None]+np.array([.02,.02,.04])*(sh*(1-a))[...,None])/np.maximum(A,1e-4)[...,None]
Image.fromarray((np.clip(np.dstack([rgb,A]),0,1)*255).astype(np.uint8),'RGBA').save(IMG+'n_neve.webp',quality=88,method=6)
Image.fromarray((np.clip(f,0,1)*255).astype(np.uint8)).save('/tmp/f.png')

def liso(w,h,c,n,seed=3):
    r=random.Random(seed);j=lambda:r.uniform(-2.6,2.6);art.rnd.seed(seed)
    d=f'M{5+j():.1f} {5+j():.1f}L{w*.3:.0f} {4+j():.1f} {w*.7:.0f} {5+j():.1f} {w-5+j():.1f} {5+j():.1f}L{w-4+j():.1f} {h*.5:.1f} {w-5+j():.1f} {h-5+j():.1f}L{w*.6:.0f} {h-4+j():.1f} {w*.25:.0f} {h-5+j():.1f} {5+j():.1f} {h-5+j():.1f}L{4+j():.1f} {h*.45:.1f}Z'
    g.set_viewport_size({'width':2*w,'height':2*h});g.set_content(I+sv(S(d,c,3.2),f'0 0 {w} {h}',2*w,2*h,2.4));Image.open(io.BytesIO(g.screenshot(omit_background=True))).save(IMG+n+'.webp',quality=92,method=6)
liso(150,64,BONE,'n_l_tag');liso(150,64,'#f0dfae','n_l_amar',5);liso(150,64,'#a39a85','n_l_cinz',9)

liso(150,64,'#b8392c','n_l_verm',7)

liso(150,64,'#191319','n_l_esc',5)
