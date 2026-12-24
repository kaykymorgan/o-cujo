# personagens de corpo inteiro para a sala, a partir dos rostos dos jogadores
from art import *
import art
src=open('/home/claude/arte2/ui.py').read()
i=src.index("P={}\n");j=src.index("for k,v in P.items()")
P={};b=src[i:j].replace("def port(sky,inner):return F('M0 0H476V476H0Z',sky)+swirls(18,20,300)+inner","def port(sky,inner):return inner").replace("return G('translate(-119 -96) scale(1.5)',s)","return s")
exec(b)
COR=dict(voce=(TEAL,'#2f4d58',OCHRE,'#b98a72'),zefa=(BROWN,'#7f3a30',OCHRE,SKIN),bento=(TEAL,'#8b7a5e',BONE,'#a9785f'),lurdes=(PLUM,'#4b3a49',OCHRE,'#c9a58c'),tiao=(OLIVE,'#4a3b2c',WINE,'#8d6248'),caetana=(WINE,'#3b2c33',OCHRE,'#a87a5e'))
def bota(x,k):return S(f'M{x-24} 612V668Q{x-26} 688 {x-22+(-14 if k<0 else 0)} 692H{x+22+(14 if k>0 else 0)}Q{x+28} 676 {x+24} 662V612Z','#2c2529',3,((x,612,x+30,690),82,6))
def braco(k,hx,hy,c,trim,sk,item):
    sx=238+k*112
    a=S(f'M{sx-k*34} 372Q{sx+k*30} 392 {hx+k*38} {hy+6}L{hx+k*6} {hy+40}Q{sx-k*36} {hy-6} {sx-k*52} 420Z',c,3,((min(sx,hx)-30,390,max(sx,hx)+50,hy+44),70,7))
    a+=item+G(f'translate({hx+k*13} {hy+13}) rotate({k*38})',S('M-27-9H27V10H-27Z',trim,2.6))
    a+=S(f'M{hx-22} {hy-20}Q{hx} {hy-30} {hx+22} {hy-18}Q{hx+28} {hy+4} {hx+20} {hy+20}Q{hx} {hy+28} {hx-20} {hy+20}Q{hx-28} {hy} {hx-22} {hy-20}Z',sk,2.8)+L(f'M{hx-18} {hy-8}h26M{hx-20} {hy+3}h28M{hx-18} {hy+13}h26',2)
    return a
def corpo(n):
    c,tun,trim,sk=COR[n];art.rnd.seed(len(n)*7+3)
    a=bota(196,-1)+bota(280,1)
    d='M132 372Q122 500 104 632Q170 652 238 646Q306 652 372 632Q354 500 344 372Z';a+=S(d,c,3.2,[((104,380,176,650),84,8),((300,380,372,650),96,8),((104,590,372,650),4,9,.5)])
    a+=S('M196 372Q200 510 186 644Q238 652 290 644Q276 510 280 372Z',tun,2.6,((240,380,290,650),86,7,.7))
    a+=L('M150 420Q146 530 134 628M168 470Q166 560 160 640M326 420Q330 530 342 628M308 470Q310 560 316 640',2)
    a+=S('M106 616Q170 638 238 632Q306 638 370 616L373 634Q306 654 238 648Q170 654 103 634Z',trim,2.6)
    a+=S('M138 492Q238 512 338 492L341 518Q238 540 135 518Z','#4b3426',2.8,((138,494,341,530),6,6,.6))+S('M220 496H256V536H220Z',OCHRE,2.6)+L('M230 506H246V526H230Z',2)
    return a
def vela(x,y):return S(f'M{x-13} {y-66}Q{x} {y-72} {x+13} {y-66}V{y+10}H{x-13}Z','#e6d9bb',2.6)+L(f'M{x} {y-68}v-10',3)+flame(x,y-74,.42)
def tocha(x,y):return S(f'M{x-9} {y-96}L{x+9} {y-96} {x+7} {y+92}H{x-7}Z','#6b4a34',2.8)+S(f'M{x-18} {y-122}H{x+18}L{x+12} {y-88}H{x-12}Z','#4b3426',2.8)+flame(x,y-118,.95)
def forc(x,y):return S(f'M{x-6} {y-150}H{x+6}V{y+176}H{x-6}Z','#7b5a3e',2.8)+S(f'M{x-40} {y-262}V{y-190}Q{x-40} {y-150} {x} {y-150}Q{x+40} {y-150} {x+40} {y-190}V{y-262}L{x+30} {y-190}Q{x+26} {y-166} {x+6} {y-166}V{y-270}L{x-6} {y-270}V{y-166}Q{x-26} {y-166} {x-30} {y-190}Z','#9aa0a2',2.8)
def leque(x,y):return ''.join(pcard(x+dx,y-46+abs(dx)*.2,a,.86) for dx,a in((-34,-24),(0,0),(34,24)))
def macha(x,y):return S(f'M{x-8} {y-120}H{x+8}V{y+110}H{x-8}Z','#7b5a3e',2.8)+S(f'M{x+6} {y-108}Q{x+40} {y-132} {x+66} {y-128}Q{x+82} {y-88} {x+62} {y-48}Q{x+34} {y-54} {x+6} {y-66}Z','#a9aeae',2.8,((x+30,y-126,x+76,y-50),80,7))
def faca(x,y):return sword(x,y-24,0,.72)
IT=dict(voce=(1,374,470,tocha),zefa=(-1,120,466,vela),bento=(-1,96,452,forc),lurdes=(1,352,470,leque),tiao=(1,372,462,macha),caetana=(-1,112,470,faca))
def boneco(n):
    c,tun,trim,sk=COR[n];k,hx,hy,it=IT[n]
    o=braco(-k,476-hx+ -k*-26,520,c,trim,sk,'')
    hair=''
    return corpo(n)+o+P[n]+braco(k,hx,hy,c,trim,sk,it(hx,hy))
