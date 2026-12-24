src=open('livromenu.py').read();exec(src[:src.index("Z=Image.new")])
def folha(W=520,H=420):
    art.rnd.seed(4);s=S(f'M8 9Q{W*.3} 5 {W*.5} 8T{W-8} 8Q{W-5} {H*.4} {W-8} {H-9}Q{W*.6} {H-5} {W*.4} {H-8}T9 {H-8}Q5 {H*.6} 8 9Z',BONE,4.2)
    return svg(f'0 0 {W} {H}',W,H,s+moldura(27,27,W-27,H-27,1.15)),W,H
def fita(cor,seed,W=420,H=96):
    art.rnd.seed(seed);cl={ROSE:'#a9645f',TAN:'#8f7a4f',SLATE:'#5c6f7c'}.get(cor,'#6b5540');s=''
    for d in(0,1):
        X=lambda x:W-x if d else x
        s+=S(f'M{X(6)} 26L{X(78)} 22V84L{X(6)} 88L{X(24)} 57Z',cor,3.6,((min(X(6),X(78)),22,max(X(6),X(78)),88),30,9))+S(f'M{X(50)} 74L{X(78)} 74V86Z',cl,3)
    s+=S(f'M50 9Q{W/2} 5 {W-50} 9V73Q{W/2} 77 50 73Z',cor,3.8)
    return svg(f'0 0 {W} {H}',W,H,s),W,H
def placa(W=300,H=110):
    art.rnd.seed(6);r=__import__('random').Random(2);s=S(f'M6 7Q{W/2} 4 {W-6} 7V{H-7}Q{W/2} {H-4} 6 {H-7}Z','#4a3022',4)
    for y in(22,38,55,72,89):s+=L(f'M14 {y}'+''.join(f'q22 {r.uniform(-3,3):.1f} 45 0' for _ in range((W-28)//45)),1.4,'#33201a')
    return svg(f'0 0 {W} {H}',W,H,s),W,H
Z=Image.new('RGB',(1000,760),'#4d3428');E={'ui_folha':(folha(),(10,10)),'ui_fita':(fita(ROSE,1),(540,10)),'ui_fita2':(fita(TAN,2),(540,120)),'ui_fita3':(fita(SLATE,3),(540,230)),'ui_placa':(placa(),(540,340))}
with sync_playwright() as p:
    br=p.chromium.launch()
    for k,((h,W,H),pos) in E.items():
        n=br.new_page(viewport={'width':W,'height':H});n.set_content(CSS+h);im=Image.open(io.BytesIO(n.screenshot(omit_background=True)));im.save(f'../web/img/{k}.webp',quality=86);Z.paste(im,pos,im)
Z.crop((0,0,980,470)).save('/tmp/A.png')
