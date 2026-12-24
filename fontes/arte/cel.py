import re
src=open('/home/claude/arte2/proc.py').read();src=src[:src.index("if __name__=='__main__'")]
def r(a,b,n=1):
    global src
    assert src.count(a)==n,(src.count(a),a[:70]);src=src.replace(a,b)
r("YY,XX=np.mgrid[0:H,0:W].astype(np.float32)\n","""import conceitos as CN,menuarte as MA
W,H,OX,OY=1130,2008,690,-928
YY,XX=np.mgrid[0:H,0:W].astype(np.float32);XX+=OX;YY+=OY
_R=MA.R
def R(s,w,h,vb=None,wrap=1):return _R(s,w,h,vb or f'{OX} {OY} {w} {h}',wrap)
def glow(b,x,y,r,c,k):d=np.sqrt((XX-x)**2+(YY-y)**2)/r;g=np.clip(1-d,0,1)[...,None]**2*k;b[:]=1-(1-b)*(1-hexa(c)*g)
def flat(b,s):over(b,R(s,W,H))
def base(c):b=np.zeros((H,W,3),np.float32);b[:]=hexa(c);return b
CN.W,CN.H=W,H
""")
src=src.replace(",-110,",",-1010,")
r("s0=al*(YY<=y+2);","s0=al*(YY<=y+2);x,y=x-OX,y-OY;");r("d=np.clip((YY-y)/(170*ln),0,2)","d=np.clip((YY-OY-y)/(170*ln),0,2)");r("*(YY>=y-3)","*(YY-OY>=y-3)")
r("x=W*(i+.5)/n+q.uniform(-50,50)","x=1920*(i+.5)/n+q.uniform(-50,50)")
r('cx="{q.uniform(0,W):.0f}" cy="{q.uniform(0,1060):.0f}"','cx="{q.uniform(OX,OX+W):.0f}" cy="{q.uniform(OY,1060):.0f}"');r("range(210)","range(260)")
# troncos longos entortam para dentro
src=re.sub(r"tree\((\d+),(\d+),(\d+),-1010,(-?\d+),",lambda m:f"tree({m[1]},{int(int(m[2])*1.05)},{m[3]},-1010,{int(int(m[4])*1.6)},",src)
exec(src)
im=Image.fromarray((np.clip(cena4(),0,1)*255).astype(np.uint8)).resize((1080,1920),Image.LANCZOS);im.save('/tmp/cel.png')
