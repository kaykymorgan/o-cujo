exec(open('som.py').read().split('TR=[')[0])
IMG='/home/claude/web3/img/'
def nota_(x,y,k=1):return G(f'translate({x} {y}) scale({k})',C(0,0,9,DARK,2,7)+L('M8-2V-38Q22-34 24-20',3.4))
def d_val():
    art.rnd.seed(3);s=S('M80 170L300 170 318 262H62Z',WINE,3.2,((62,176,318,260),4,9,.6))+S('M80 170L104 74H276L300 170Z',PLUM,3.2,((104,78,276,168),3,9,.6))+S('M112 164L126 90H254L268 164Z',BONE,2.6)
    s+=G('translate(190 160) scale(.72)',S('M-34 0Q-30-40 0-46Q30-40 34 0Q0 12-34 0Z',ROSE,2.8)+S('M-9-44L-6-82H6L9-44Z',SKIN,2.6)+C(0,-94,14,SKIN,2.8)+S('M-14-98Q0-120 14-98Q8-112 0-110Q-8-112-14-98Z',DARK,2.4)+L('M-8-78Q-40-104-14-128M8-78Q40-104 14-128',4.4))
    s+=S('M318 214H344V200H352V230H344V222H318Z',OCHRE,2.6)+C(190,216,12,OCHRE,2.6)+L('M104 190H276',2)
    return quad('#7f6a78',s+nota_(52,110,1.1)+nota_(322,84,1.1))
def d_aut():
    art.rnd.seed(5);s=G('translate(190 162) rotate(-10) scale(2.05)',die(0,0,0,1,1));return quad('#5f7a6e',s+nota_(70,96,1.4)+nota_(306,232,1.4)+nota_(312,84,1.1))
for n,f in(('val',d_val),('aut',d_aut)):
    g.set_viewport_size({'width':456,'height':360});g.set_content(I+sv(f(),'0 0 380 300',456,360,3));Image.open(io.BytesIO(g.screenshot())).convert('RGB').save(IMG+'n_t_'+n+'.webp',quality=86)
z=Image.new('RGB',(920,360));z.paste(Image.open(IMG+'n_t_val.webp'),(0,0));z.paste(Image.open(IMG+'n_t_aut.webp'),(464,0));z.save('/tmp/A.png')
