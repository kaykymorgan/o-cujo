# cena da floresta sem os personagens, para a sala (fogueira) e para criar sala
import re,sys
src=open('/home/claude/arte2/proc.py').read();src=src[:src.index("if __name__=='__main__'")]
def cut(a,b):
    global src
    i=src.index(a);j=src.index(b,i);src=src[:i]+src[j:]
cut("    for a_ in((GT.humano","    # primeiro plano");cut("    for ox,oy,n,s0,dx in((880","    over(b,R(pf")
CX,CY,CW,CH=20,0,1920,1080
if len(sys.argv)>1 and sys.argv[1]=='cel':CX,CY,CW,CH=690,-928,1130,2008
c=open('/home/claude/arte2/cel.py').read();i=c.index("r(\"YY,XX");j=c.index("exec(src)")
def r(a,b,n=1):
    global src
    if src.count(a)!=n:print('!!',src.count(a),a[:50])
    src=src.replace(a,b)
c=c[i:j].replace("W,H,OX,OY=1130,2008,690,-928",f"W,H,OX,OY={CW},{CH},{CX},{CY}")
if CY==0:c=c.replace('src=src.replace(",-110,",",-1010,")','').replace('src=re.sub(','_=re.sub(')
exec(c)
FOGO=len(sys.argv)>2
r("LX,LY=1080,706","LX,LY=1290,800" if FOGO else "LX,LY=1290,470")
exec(src)
im=(np.clip(cena4(),0,1)*255).astype(np.uint8);Image.fromarray(im).resize((1080,1920) if CY else (1920,1080),Image.LANCZOS).save('/tmp/sala_%s%s.png'%(sys.argv[1],'_f' if FOGO else ''))
