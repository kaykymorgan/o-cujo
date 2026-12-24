from sala import *
import os
IM='/home/claude/web3/img/'
cam=lambda n:'data:image/jpeg;base64,'+base64.b64encode(open(IM+n+'.jpg','rb').read()).decode()
# desenhos das três trilhas, no quadro 380x300
def quad(ceu,s):return F('M0 0H380V300H0Z',ceu)+G('translate(-48 -40)',swirls(14,60,240))+s
def d_vig():
    art.rnd.seed(4);s=moon(270,86,46)
    for x,h in((60,170),(120,120),(330,180)):s+=S(f'M{x-13} 300L{x-8} {300-h-90}H{x+8}L{x+13} 300Z',DARK,2.8)+L(f'M{x} {300-h}l34-30M{x} {260-h*.5:.0f}l-32-28',5)
    s+=S('M-4 262Q110 236 200 254T384 246V304H-4Z',SLATE,2.8,((0,250,380,300),4,9,.5))
    s+=G('translate(208 262) scale(.62)',S('M-20 0V-84Q0-94 20-84V0Z','#e6d9bb',3)+L('M0-88v-14',3.4)+flame(0,-98,.9))
    return quad('#3c4660',s)
def d_ala():
    art.rnd.seed(6);b=S('M0 96Q-78 90-76 26Q-70-28-24-66Q0-82 24-66Q70-28 76 26Q78 90 0 96Z',TAN,3.4,((10,-60,76,96),80,8))+S('M-16-60L-11-196H11L16-60Z',BROWN,3)+S('M-13-190L-24-236 10-246 13-190Z',BROWN,3)+C(0,6,22,DARK,3)+S('M-34 58H34V70H-34Z',BROWN,2.6)
    b+=L('M-7 60L-5-190M0 60V-192M7 60L5-190',1.6)+L('M-12-90H12M-12-120H12M-11-150H11M-24-226l-16-3M-22-208l-16-2M12-230l16-4M13-212l16-2',3)
    n=''.join(G(f'translate({x} {y})',C(0,0,9,DARK,2,7)+L('M8-2V-38Q22-34 24-20',3.4)) for x,y in((72,120),(312,196),(330,96)))
    return quad('#6d8794',G('translate(182 186) rotate(28) scale(.98)',b)+n)
def d_req():
    art.rnd.seed(9);s=''
    for i,h in enumerate((130,168,204,226,204,168,130)):
        x=64+i*42;s+=S(f'M{x-17} 214V{226-h}Q{x} {214-h} {x+17} {226-h}V214Z','#b3a07a',3,((x,226-h,x+17,214),88,6))+S(f'M{x-10} 186Q{x} 166 {x+10} 186V194H{x-10}Z',DARK,2.4)
    s+=S('M24 210H356V302H24Z',BROWN,3.2,((24,240,356,300),3,9,.6))+S('M52 226H328V250H52Z',BONE,2.8)+L(''.join(f'M{x} 226V250' for x in range(75,328,23)),2)+''.join(S(f'M{x-6} 226H{x+6}V240H{x-6}Z',DARK,1.5) for x in(75,98,144,167,190,236,259,305))
    return quad('#6b3035',s)
TR=[('Vigília',d_vig),('Alaúde',d_ala),('Réquiem',d_req)]
def cartas(w,sel,gap):
    o=''
    for i,(n,f) in enumerate(TR):
        s=i==sel;h=int(w*1.22);iw=int(w*.86);ih=int(iw*300/380)
        inn=f'<div style="display:grid;justify-items:center;gap:{int(w*.07)}px">{sv(f(),"0 0 380 300",iw,ih,3).replace("<svg","<svg preserveAspectRatio=none",1)}<span class=a style="font-size:{int(w*.17)}px;color:{"#94372f" if s else "#1d1916"}">{n}</span></div>'
        o+=f'<div style="position:relative;transform:translateY({-int(w*.1) if s else 0}px) rotate({(-3,1,3)[i]}deg) scale({1.1 if s else .96});filter:{"drop-shadow(0 0 22px #ff8a4a)" if s else "brightness(.62)"}">{pap(w,h,inn,cls="pl",seed=20+i).replace("position:absolute;inset:0;overflow:visible","")}</div>'
    return f'<div style="display:flex;gap:{gap}px">{o}</div>'
CSSX='<style>.pp div svg{display:block;outline:3px solid #1d1916}</style>'
def vol(n,v,w,fs):
    return f'''<div style="width:{w}px"><div class=a style="font-size:{fs}px;display:flex;justify-content:space-between"><span>{n}</span><span>{v}</span></div><div style="position:relative;height:{int(fs*1.2)}px;margin-top:{int(fs*.35)}px">
<div class=w style="left:0;top:50%;width:100%;height:10px;margin-top:-5px;background:#0a080c;border:2px solid #7d6552;border-radius:6px"></div><div class=w style="left:0;top:50%;width:{v}%;height:10px;margin-top:-5px;background:#c9412c;border-radius:6px"></div><div class=w style="left:{v}%;top:50%;transform:translate(-50%,-50%)">{sv(S("M30 3L56 32 30 61 4 32Z","#f0dfae",4)+S("M30 20L42 32 30 45 18 32Z","#b8392c",2.6),"0 0 60 64",int(fs*1.25),int(fs*1.32),2)}</div></div></div>'''
b=np.asarray(Image.open('/tmp/sala_pc.png').convert('RGB')).astype(np.float32)/255
b=np.asarray(Image.open('/tmp/proc.png').convert('RGB')).astype(np.float32)/255
h=CSSX+f'''<div class=w style="left:100px;top:84px"><div class=a style="font-size:104px">Som</div><div style="display:grid;gap:34px;margin-top:52px">{vol("Música",50,560,42)}{vol("Efeitos",50,560,42)}</div><div class=a style="font-size:42px;margin:56px 0 52px">Trilha</div>{cartas(182,1,14)}</div>
<div class=w style="left:100px;top:986px;display:flex;gap:22px">{pap(150,64,'<span class=a>Voltar</span>',cls="pl",fs=34,seed=9)}{pap(260,64,'<span class=a>Silenciar tudo</span>',cls="pl",fs=34,seed=10)}</div>'''
A=pag('som PC',1920,1080,b,h,'linear-gradient(90deg,#08060af0 0,#08060ad0 30%,#08060a00 50%)')
b=np.asarray(Image.open('/tmp/cel.png').convert('RGB')).astype(np.float32)/255
h=CSSX+f'''<div class=w style="left:0;right:0;top:40px;display:grid;justify-items:center"><div class=a style="font-size:100px">Som</div><div style="display:grid;gap:20px;margin-top:22px">{vol("Música",50,860,58)}{vol("Efeitos",50,860,58)}</div><div class=a style="font-size:58px;margin:26px 0 34px;width:860px">Trilha</div>{cartas(244,1,40)}</div>
<div class=w style="left:0;right:0;bottom:60px;display:flex;justify-content:center">{pap(420,104,'<span class=a>Silenciar tudo</span>',cls="pl",fs=52,seed=10)}</div><div class=w style="left:36px;top:36px">{pap(150,76,'<span class=a>Voltar</span>',cls="pl",fs=36,seed=9)}</div>'''
pag('som celular',1080,1920,b,h,'linear-gradient(#08060af0 0,#08060ac8 42%,#08060a00 66%)')
Z=Image.new('RGB',(1920+20+608,1080),'#151014');Z.paste(A,(0,0));Z.paste(Image.open(OUT+'som celular.jpg').resize((608,1080),Image.LANCZOS),(1940,0));Z.save('/tmp/A.png')
