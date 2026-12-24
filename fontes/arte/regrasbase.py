from manualbase import *

V='#94372f'
def fantasma(b,n,x,y,s):
    l=fig(n,s,0,amb=1.);a=l[...,3];g_=l[...,:3].mean(2,keepdims=True);h=l.shape[0]
    f=np.clip((1.02-np.linspace(0,1,h))/.35,0,1)[:,None];o=g_*np.array([.72,1.0,1.08])*1.05+np.array([.10,.17,.2]);X,Y=x-298*s,y-682*s-26*s
    glow(b,x,y-340*s,430*s,(.45,.8,.9),.34);over(b,np.dstack([np.clip(o,0,1),a*f*.84]).astype(np.float32),X,Y)
def desenho(b,s,vb,x,y,w,h,k=1):over(b,ras(s,vb,int(w),int(h)),x-w/2,y-h/2,k)
def lapide(b,x,y,s,seed=1):
    art.rnd.seed(seed);d='M-70 0V-120Q-66-190 0-194Q66-190 70-120V0Z';q=S(d,'#6f6b78',3.4,((0,-190,72,0),80,8))+L('M0-150V-90M-20-130H20M40-40l-14 18 10 14',4)+S('M-96 6Q-60-22-20-8T60-12T98 6Q0 22-96 6Z','#a99db0',3)
    desenho(b,q,'-110 -210 220 240',x,y-90*s,220*s,240*s)
selo=lambda:C(0,0,50,'#b8392c',3.4,h=((0,-50,50,50),70,7))+C(0,0,34,'#94372f',2.6)+S('M0-24L18 0 0 24-18 0Z','#e0a44e',2.6)
moedas=lambda:''.join(C(x,y,30,OCHRE,2.8,16)+L(f'M{x-30} {y}v9q30 20 60 0v-9',2.8) for x,y in((-34,34),(34,34),(0,46),(0,14)))+C(0,14,30,'#d3ad63',2.8,16)
espada=lambda:G('rotate(38) translate(0 52) scale(.86)',sword(0,0))
usa=lambda:G('rotate(-6)',S('M-52-76H52V76H-52Z',BONE,3.2)+S('M-40-64H40V10H-40Z',PLUM,2.6)+G('translate(0 -14) scale(.42)',skull(0,0))+L('M-32 30H32M-32 44H32M-22 58H22',2.4))
pega=lambda:G('translate(-26 4) rotate(-12)',pcard(0,0,0,1.5))+G('translate(26 0) rotate(10)',pcard(0,0,0,1.5))
compra=lambda:G('translate(0 -26) scale(.95)',pcard(0,0,0,1.25,C(0,0,16,TEAL,2.4)))+G('translate(0 50) scale(.72)',moedas())
comb=lambda:G('translate(-46 0) rotate(-10)',pcard(0,0,0,1.15))+G('translate(46 0) rotate(10)',pcard(0,0,0,1.15))+C(0,4,24,'#b8392c',3)+L('M-11 4H11M0-7V15',5,'#fff3d6')
def ic(s,t,x,y,rot,sd,w=216):
    return f'<div class=w style="left:{x-w/2}px;top:{y}px">{pap(w,264,f"""<div style="display:grid;justify-items:center;gap:6px">{sv(s,"-100 -100 200 200",178,170,3).replace("<svg","<svg class=ic")}<span class=a style="font-size:32px;color:{V};white-space:nowrap">{t}</span></div>""",cls="pl",seed=sd,rot=rot)}</div>'
N=6
def pagina(k,tit,txt,b,ex=''):
    pt=''.join(f'<i style="width:{22 if i==k else 15}px;height:{22 if i==k else 15}px;background:{"#e2432f" if i==k else "#8d7a68"};transform:rotate(45deg)"></i>' for i in range(N))
    st=lambda q:pap(92,100,f'<span class=a style="font-size:92px;display:block;margin-top:-14px">{"‹" if q<0 else "›"}</span>',cls="pl",seed=12+q)
    h=f'''<style>.pp .ic{{display:block}}</style><div class=w style="left:90px;top:330px;width:560px"><div class=a style="font-size:92px;text-wrap:balance">{tit}</div><div style="font:700 40px/1.26 AL;margin-top:30px;color:#f0dfc4;text-shadow:0 2px 10px #000;text-wrap:balance">{txt}</div></div>
<div class=w style="left:90px;top:800px;display:flex;align-items:center;gap:26px">{st(-1)}<div style="display:flex;gap:20px;align-items:center">{pt}</div>{st(1)}</div>'''
    m=pag('regra %d'%(k+1),1920,1080,b,CS+TOP(0)+ex+h,'linear-gradient(90deg,#08060af0 0,#08060ac8 28%,#08060a00 48%),linear-gradient(#08060ab0,#08060a00 20%)');return m

Y=lambda t:f'<span style="color:#ff8a72">{t}</span>'
SF='/tmp/sala_pc_f.png';SN='/tmp/sala_pc.png';M=[]
