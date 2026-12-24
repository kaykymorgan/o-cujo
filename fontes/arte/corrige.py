import re
def ed(fn,reps):
    s=open('/home/claude/cujo/'+fn).read()
    s,n=re.subn(r"(robe\((?:[^()]*)\))((?:\+S\('M196 322L166 392[^)]*\)[^)]*\)\))?)\+neck\(([^()]*)\)",lambda m:f"neck({m[3]})+{m[1]}{m[2]}",s) # pescoço antes da roupa
    for a,b in reps:
        assert s.count(a)==1,(fn,s.count(a),a[:90]); s=s.replace(a,b)
    open(fn,'w').write(s);print(fn,'trocas',n+len(reps))
NECK='''def neck(sk,y=300,largo=True):
    """pescoço que nasce dentro da roupa: desenhar ANTES da roupa. largo: ombros atrás da gola"""
    if largo:d=f'M207 {y-40}Q211 {y-14} 208 {y+2}Q204 {y+14} 182 {y+20}Q164 {y+26} 156 {y+46}V{y+92}H320V{y+46}Q312 {y+26} 294 {y+20}Q272 {y+14} 268 {y+2}Q265 {y-14} 269 {y-40}Z'
    else:d=f'M207 {y-40}Q211 {y-14} 208 {y+4}Q206 {y+18} 200 {y+28}V{y+92}H276V{y+28}Q270 {y+18} 268 {y+4}Q265 {y-14} 269 {y-40}Z'
    # sombra do queixo, tendões e clavículas
    return S(d,sk,2.6,[((206,y-16,270,y+14),14,5),((240,y+6,300,y+60),70,9,.5)])+L(f'M221 {y+8}Q226 {y+24} 234 {y+32}M255 {y+8}Q250 {y+24} 242 {y+32}M206 {y+36}Q220 {y+30} 231 {y+36}M270 {y+36}Q256 {y+30} 245 {y+36}',1.9)
'''
s=open('/home/claude/cujo/art.py').read();i=s.index('def neck(');j=s.index('def face(');open('art.py','w').write(s[:i]+NECK+s[j:])
ed('scenes.py',[
 # vampiro: gola da camisa em volta do pescoço
 ("fg+=neck(pale)+S('M200 336L238 372 276 336V392H200Z',BONE,2.4)+C(238,356,12,WINE,2.4)",
  "fg+=neck(pale,300,False)+S('M194 334L238 366 282 334L292 392H184Z',BONE,2.6)+S('M202 312Q196 324 192 340L216 374 238 360Q214 342 202 312ZM274 312Q280 324 284 340L260 374 238 360Q262 342 274 312Z',BONE,2.6)+C(238,364,11,WINE,2.4)"),
 # mago: barba nasce nas costeletas e segue o queixo
 ("beard='M182 246Q190 268 208 262Q238 246 268 262Q286 268 294 246Q308 320 268 372Q252 402 238 416Q224 402 208 372Q168 320 182 246Z'",
  "beard='M185 206Q188 244 200 256Q212 264 222 256Q238 248 254 256Q264 264 276 256Q288 244 291 206Q300 238 295 268Q296 318 270 358Q256 390 238 410Q220 390 206 358Q180 318 181 268Q176 238 185 206Z'"),
 ("(180,250,300,412),88,6)","(178,206,300,412),88,6)"),
 ("+L('M218 270Q238 262 258 270',2.4)+S('M204 256Q222 244 238 252Q254 244 272 256Q254 264 238 260Q222 264 204 256Z',BONE,2.2)","+S('M238 251Q220 240 202 252Q190 262 184 284Q206 286 222 274Q234 266 238 259Q242 266 254 274Q270 286 292 284Q286 262 274 252Q256 240 238 251Z','#f0e7d0',2.4)+L('M228 256Q212 262 198 276M248 256Q264 262 278 276',1.5)"),
 ("robe(SLATE,OCHRE,False)","robe(SLATE,OCHRE)"),
 # necromante: a roupa cobre a base
 ("BROWN,2.4)+S('M340 118H396V70","BROWN,2.4)+S('M340 118H396V70"),
 ("+neck('#b9ae98')+S('M170 392L200 330Q238 366 276 330L306 392Z',DARK,2.6)","+neck('#b9ae98',300,False)+S('M160 392L192 326Q238 368 284 326L316 392Z',DARK,2.6)"),
])
ed('exp1.py',[
 ("fg=S('M112 392Q118 338 168 322L190 314","fg=neck(sk)+S('M112 392Q118 338 168 322L190 314"),("238 352Z',BONE,2.4)+neck(sk)","238 352Z',BONE,2.4)"),
 ("fg=S('M98 392Q104 334 160 318L196 308Q238 344 280 308L316 318Q372 334 378 392Z',DARK,3)","fg=neck(sk)+S('M98 392Q104 334 160 318L196 308Q238 344 280 308L316 318Q372 334 378 392Z',DARK,3)"),("SLATE,.6)+neck(sk)+face(sk,('wink'","SLATE,.6)+face(sk,('wink'"),
 ("+neck('#cdb7a4')+S('M176 392L204 322","+neck('#cdb7a4',300,False)+S('M168 392L196 322"),("322Q238 356 272 322L300 392Z',DARK,2.8)","322Q238 362 280 322L308 392Z',DARK,2.8)"),
 ("fg=S('M150 392Q150 340 190 320","fg=neck(sk,292,False)+S('M150 392Q150 340 190 320"),("82,7))+neck(sk,290)","82,7))"),
])
ed('exp2.py',[
 # cupido: ombros nus num traço só
 ("fg+=S('M160 392Q162 338 196 322L238 312 280 322Q314 338 316 392Z',sk,3,((160,312,316,392),82,7))+neck(sk)",
  "fg+=S('M207 258Q211 286 208 302Q204 316 182 322Q154 332 150 392H326Q322 332 294 322Q272 316 268 302Q265 286 269 258Z',sk,3,[((206,284,270,314),14,5),((250,316,324,392),75,8,.6)])+L('M221 308Q226 324 234 332M255 308Q250 324 242 332M184 340Q212 330 231 337M292 340Q264 330 245 337',2)"),
 ("fg=S('M84 392Q90 336 150 320L198 306","fg=neck(sk)+S('M84 392Q90 336 150 320L198 306"),
 ("S('M198 306L212 392H264L278 306 238 352Z',BONE,2.6)","S('M206 330L212 392H264L270 330 238 362Z',BONE,2.6)"),
 ("+L('M226 352q12 10 24 0M224 368q14 10 28 0',2)",""),
 ("S('M184 312L206 296 238 344 208 372ZM292 312L270 296 238 344 268 372Z',DARK,2.6)+neck(sk)","S('M184 314L202 300 238 356 208 378ZM292 314L274 300 238 356 268 378Z',DARK,2.6)"),
 ("+hairf('#4a4038')+S('M166 392Q168 340 200 322L238 340 276 322","+hairf('#4a4038')+neck(sk,300,False)+S('M166 392Q168 340 196 322L238 348 280 322"),
 ("BONE,2.8,((166,322,310,392),80,7))+neck(sk)","BONE,2.8,((166,322,310,392),80,7))"),
])
ed('exp3.py',[
 ("fg=S('M76 392Q84 330 150 316L196 306","fg=neck(sk)+S('M76 392Q84 330 150 316L196 306"),
 ("BONE,2.8,((168,312,308,392),84,7,.5))+neck(sk)","BONE,2.8,((168,312,308,392),84,7,.5))"),
])

# retratos da mesa
s=open('/home/claude/cujo/ui.py').read()
import os
s,n=re.subn(r"(robe\([^()]*\))\+neck\(([^()]*)\)",r"neck(\2)+\1",s)
a="neck('#c9a58c')+S('M176 330Q160 180"
assert s.count(a)==1;s=s.replace(a,"S('M176 330Q160 180")
a="INK,2.4)+neck('#c9a58c')+face";assert s.count(a)==1;s=s.replace(a,"INK,2.4)+neck('#c9a58c',300,False)+face")
open('ui.py','w').write(s);print('ui',n)
s=open('ui.py').read();s=s.replace('/home/claude/web/img/','/home/claude/arte2/ui/')
i=s.index("    for n,(s,w,h) in E.items():");s=s[:i]+"    E={k:v for k,v in E.items() if k[3:] in P}\n"+s[i:];j=s.index("for n in('verso_baralho'");s=s[:j]
open('ui.py','w').write(s)
s=open('scenes.py').read()
def tr(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
# sacerdote: barba nasce na costeleta e acompanha o queixo
tr("S('M190 258Q196 300 220 312Q238 322 256 312Q280 300 286 258Q276 280 260 276Q238 264 216 276Q200 280 190 258Z','#b9b3a6',2.6,((190,260,286,318),85,5))+L('M226 284Q238 290 250 284',2.2)",
 "S('M184 208Q181 250 192 276Q206 310 238 322Q270 310 284 276Q295 250 292 208Q288 240 276 254Q264 262 254 256Q238 249 222 256Q212 262 200 254Q188 240 184 208Z','#b9b3a6',2.6,((184,208,292,322),86,6))+S('M238 254Q222 247 208 258Q200 266 196 276Q212 278 224 270Q234 264 238 262Q242 264 252 270Q264 278 280 276Q276 266 268 258Q254 247 238 254Z','#cdc7b9',2.2)+L('M227 277Q238 281 249 277',2.6)")
# duende: queixo largo e boca dentro dele
tr("    # sorriso e nariz\n","    jw='M187 226Q183 268 200 292Q216 316 238 318Q260 316 276 292Q293 268 289 226'\n    fg+=F(jw+'Z',sk)+hatch(jw+'Z',(256,232,292,306),70,6)+hatch(jw+'Z',(214,306,262,320),0,5)+L(jw,2.8)\n    # sorriso e nariz\n")
tr("S('M190 272Q238 292 288 268Q276 312 238 312Q202 310 190 272Z',DARK,2.6)+S('M198 276l8 13 8-9 9 12 10-11 9 12 10-11 9 10 10-13 7 8 8-12Q238 292 198 276Z',BONE,1.8)",
 "S('M199 270Q238 290 277 270Q273 302 238 305Q203 302 199 270Z',DARK,2.6)+S('M222 300Q238 288 254 300Q246 305 238 305Q230 305 222 300Z',WINE,1.8)+S('M203 272l6 12 8-7 7 11 9-8 5 10 5-10 9 8 7-11 8 7 6-12Q238 290 203 272Z',BONE,1.8)+L('M194 262Q196 270 202 272M282 262Q280 270 274 272',2.4)")
open('scenes.py','w').write(s)
# ---- especiais
s=open('scenes.py').read()
i=s.index("    fg+=S('M178 392L190 338H288L300 392Z',TEAL");j=s.index("    return bg('#c7a87a',hills(330)),fg",i)
s=s[:i]+"    fg=fg[len(rays_):];fg=rays_+G('translate(238 214) scale(1.12) translate(-238 -188)',fg)\n"+s[j:]
tr("    fg=rays(238,206,98,146,28)+S('M206 150Q196 110","    rays_=rays(238,214,112,156,30);fg=rays_+S('M206 150Q196 110")
tr("fg=robe(BONE,OCHRE)+S('M168 330Q156 190 190 160H286Q320 190 308 330Z',OCHRE,2.8,((160,160,316,330),85,6))+neck(SKIN)","fg=S('M168 330Q156 190 190 160H286Q320 190 308 330Z',OCHRE,2.8,((160,160,316,330),85,6))+neck(SKIN)+robe(BONE,OCHRE)")
i=s.index("    fg+=openhand(116,300,24,.86,SKIN,TEAL)+openhand(360,300,-24,.86,'#8d6652");j=s.index("\n",i);l=s[i:j];print(l)
l=l.replace("openhand(116,300,24,.86,SKIN,TEAL)","openhand(116,300,24,.86,SKIN,TEAL,-1)");l=re.sub(r"(openhand\(360,300,-24,\.86,'#8d6652',\w+),-1\)",r"\1)",l);s=s[:i]+l+s[j:]
open('scenes.py','w').write(s)
s=open('exp1.py').read()
tr("openhand(0,0,0,.72,SKIN,PLUM))+G('translate(306 340) rotate(-38)',openhand(0,0,0,.72,'#a97d66',TEAL,-1))","openhand(0,0,0,.72,SKIN,PLUM,-1))+G('translate(306 340) rotate(-38)',openhand(0,0,0,.72,'#a97d66',TEAL))")
tr("k*-1 if k>0 else 1)","k)")
open('exp1.py','w').write(s)
s=open('exp3.py').read()
tr("fg=openhand(238,208,0,1.5,SKIN,SKIN)","fg=openhand(238,208,0,1.5,SKIN,SKIN,-1)")
open('exp3.py','w').write(s)
