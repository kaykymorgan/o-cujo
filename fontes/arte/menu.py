src=open('bilhete.py').read();exec(src[:src.index("d=borda(")])
def tira(seed,W,H,sang,pregos):
    r.seed(seed);art.rnd.seed(seed);d=borda(10,14,W-12,H-16,2.7)
    s='<defs><clipPath id="bb"><path d="'+d+'"/></clipPath><radialGradient id="bg" cx=".5" cy=".5" r=".75"><stop offset=".45" stop-color="#d9c194"/><stop offset=".85" stop-color="#bb965f"/><stop offset="1" stop-color="#6d4526"/></radialGradient></defs>'
    s+=f'<path class="f" d="{d}" fill="#0d0809" transform="translate(3 6)" opacity=".65"/>'+S(d,'url(#bg)',3.6)+'<g clip-path="url(#bb)">'
    s+=L(f'M{W*.33:.0f} 4Q{W*.32:.0f} {H*.5:.0f} {W*.335:.0f} {H}M{W*.68:.0f} 4Q{W*.69:.0f} {H*.5:.0f} {W*.675:.0f} {H}',1.3,'#a07c4c')
    s+=''.join(L(f'M{r.uniform(20,W-60):.0f} {r.choice([r.uniform(22,32),r.uniform(H-34,H-24)]):.0f}q14 -3 {r.uniform(20,34):.0f} 1',1.2,'#8d6a40') for _ in range(6))
    if sang:s+=poca(r,W-16,H-18,40,22,R2)+poca(r,14,16,22,13,R2)+respingo(r,W-40,H-28,26,5)
    s+='</g>'
    if sang:
        for x,h in((W-62,15),(W-44,26),(W-28,10)):s+=S(gota(r,x,H-19,5,h-6),R1,2.2)
    for x in pregos:s+=C(x,19,8,'#4b4648',2.8,ry=7)+L(f'M{x-5} 17Q{x-1} 13 {x+4} 15',2,'#a39a94')
    return svg(f'0 0 {W} {H+(18 if sang else 0)}',W,H+(18 if sang else 0),s),W,H+(18 if sang else 0)
def lacre():
    r.seed(8);art.rnd.seed(8);P=[]
    for i in range(90):
        a=i/90*6.283;q=54+3.4*math.sin(3*a+1)+2.6*math.sin(5*a)+1.6*math.sin(8*a+2);P.append((64+q*math.cos(a),64+q*math.sin(a)))
    s=S('M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z','#8a1c18',4,((14,60,114,116),24,8,.6))+C(64,63,39,'#741411',3)+L('M24 50Q30 28 50 19',4,LZ)+L('M33 78Q42 97 62 100',2.6,LZ)
    return svg('0 0 128 128',128,128,s),128,128
E={'ui_tira1':tira(21,420,126,1,(210,)),'ui_tira2':tira(33,420,126,0,(210,)),'ui_tira3':tira(45,290,106,0,(145,)),'ui_lacre':lacre()}
with sync_playwright() as p:
    b=p.chromium.launch()
    for k,(s,W,H) in E.items():
        g=b.new_page(viewport={'width':W,'height':H});g.set_content(CSS+s);im=Image.open(io.BytesIO(g.screenshot(omit_background=True)));im.save(f'../web/img/{k}.webp',quality=84);print(k,im.size)
