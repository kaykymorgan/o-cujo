import json,re
K,R,W='#1b1512','#d23a26','#fffdf6'
def p(d,f=K,x=''):return f'<path d="{d}" fill="{f}" {x}/>'
def l(d,c=K,n=5):return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{n}" stroke-linecap="round" stroke-linejoin="round"/>'
def o(x,y,r,f=K,ry=None):return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}"/>'
def q(x,y,w,h,f=K,r=0,s='',):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {s}/>'
def g(t,s):return f'<g transform="{t}">{s}</g>'
SK=f'stroke="{K}" stroke-width="4" stroke-linejoin="round"'
ground=l('M10 122H198M24 112h14M160 113h18M92 116h10',K,3)
def card(x,y,a,f=W,s=1,m=''):return g(f'translate({x} {y}) rotate({a}) scale({s})',q(-17,-24,34,48,f,4,SK)+(m or o(0,0,6,R)))
def die(x,y,a,n,s=1):
    P={1:[(0,0)],2:[(-9,-9),(9,9)],5:[(-9,-9),(9,-9),(0,0),(-9,9),(9,9)],6:[(-9,-10),(9,-10),(-9,0),(9,0),(-9,10),(9,10)]}[n]
    return g(f'translate({x} {y}) rotate({a}) scale({s})',q(-19,-19,38,38,W,6,SK)+''.join(o(a,b,4,R if n==1 else K) for a,b in P))
def flame(x,y,s):return g(f'translate({x} {y}) scale({s})',p('M0 0C-20 0-22-20-10-32C-9-22-3-22-2-48C18-34 24 0 0 0Z',R,SK)+p('M0-2C-9-2-9-12-2-20C8-12 9-2 0-2Z','#f6cf5f'))
def horns(x,y,s,face=True):# cabeça do Cujo
    return g(f'translate({x} {y}) scale({s})',p('M-34 44Q-44 4-22-12Q-52-18-48-50Q-34-28-14-26Q0-31 14-26Q34-28 48-50Q52-18 22-12Q44 4 34 44Q0 60-34 44Z')+(p('M-24 0L-5 7Q-10 16-18 13ZM24 0L5 7Q10 16 18 13Z',R)+p('M-22 24Q0 35 22 24Q20 43 0 44Q-20 43-22 24Z',W)+l('M-17 27l6 10 6-7 5 9 5-9 6 7 6-10',K,3) if face else ''))
def man(x,y,s,c=K,arms='M-14-2L-24 22M14-2L24 22'):return g(f'translate({x} {y}) scale({s})',o(0,-26,13,c)+p('M-16-10H16L12 30H-12Z',c)+l(arms,c,8)+l('M-7 30V58M7 30V58',c,9))
def skull(x,y,s):return g(f'translate({x} {y}) scale({s})',p('M-24 0Q-26-30 0-30Q26-30 24 0Q24 10 14 12V26H-14V12Q-24 10-24 0Z',W,SK)+o(-10,-3,7)+o(10,-3,7)+p('M0 4L4 12H-4Z')+l('M-5 18V26M5 18V26',K,3))
def fist(x,y,a=0,s=1):return g(f'translate({x} {y}) rotate({a}) scale({s})',p('M-14 60V10Q-24 0-22-14L-14-12V-34Q-9-42-4-34V-40Q1-48 6-40V-35Q12-42 16-33V-24Q22-30 25-22V4Q24 14 16 20V60Z')+l('M-4-32V-10M6-36V-10M16-28V-8',W,2.5))
def point(x,y,a,flip=1):return g(f'translate({x} {y}) rotate({a}) scale(1 {flip})',p('M-60-14H-18Q-8-20 4-14H38Q46-9 38-4H14Q18 2 12 5Q15 11 8 13Q8 20-2 19Q-14 22-20 14H-60Z')+l('M2 5H12M-2 13H8',W,2.5)+q(-60,-17,16,34,R))

A={
'coracao':p('M104 110C40 76 50 24 82 24Q98 24 104 40Q110 24 126 24C158 24 168 76 104 110Z',R,SK)+l('M68 48Q68 38 78 36',W,5)+''.join(g(f'translate({x} {y}) rotate({a})',p('M-8 30V-14Q0-26 8-14V30Z',K)+p('M-5-10Q0-17 5-10V-4H-5Z',W)) for x,y,a in[(56,78,38),(82,94,14),(112,98,-6),(142,86,-30)])+p('M40 130Q48 100 72 106L148 108Q168 104 172 130Z'),
'lamina':g('translate(104 66) rotate(52)',p('M-11-62L0-80 11-62V24H-11Z',W,SK)+l('M0-60V14',K,3)+q(-32,24,64,10,K,4)+q(-6,34,12,28,K)+o(0,66,9,R)+l('M-6 41H6M-6 48H6M-6 55H6',W,2))+l('M150 98q-6 12 0 14q8-2 0-14M170 76q-5 10 0 12q6-2 0-12',R,4)+l('M30 28l12 8M22 52h14M54 14l5 13',K,4),
'volta':p('M112 118V52Q112 20 146 20T180 52V118Z',W,SK)+l('M146 40V82M130 54H162',K,7)+fist(66,64,-8,.95)+p('M6 122Q30 100 66 104T120 114L128 122Z')+l('M24 114h8M48 110h9M84 112h9',W,3)+o(30,30,13,R)+ground,
'ganancia':card(62,52,-28,W)+card(88,40,-10,W)+card(116,40,8,W)+card(142,52,26,W)+p('M54 130Q50 92 78 84L128 82Q160 90 152 130Z')+''.join(l(f'M{x} 100Q{x} 74 {x+8} 66',K,14) for x in(68,88,108,128))+''.join(l(f'M{x+7} 69l1-3',W,6) for x in(68,88,108,128))+o(28,106,13,R)+o(180,104,13,R)+l('M28 100v12M180 98v12',W,3),
'eclipse':''.join(g(f'translate(104 62) rotate({i*30})',p('M-7-42L0-66 7-42Z',R if i%2 else K)) for i in range(12))+o(104,62,40,'#f6cf5f')+o(108,60,34)+l('M84 50Q90 36 104 32',W,3)+card(26,72,-10,W,.9)+card(182,72,10,W,.9)+l('M36 112Q104 132 172 112M162 104l12 7-9 11M46 104l-12 7 9 11',K,5),
'troca':man(52,54,.9)+man(156,54,.9,R)+l('M78 34Q104 14 130 34M121 24l10 11-15 4M130 82Q104 102 78 82M87 92l-10-11 15-4',K,6)+p('M46 60l6 6 8-12',W)+ground,
'chantagem':g('rotate(-10 104 16)',q(56,12,96,9,K,3)+q(99,0,9,34,K,3))+l('M62 24L70 64M104 34V44M146 10L138 64M84 24L92 112M124 14L118 112',K,2)+g('translate(104 66) scale(.72)',o(0,-20,14,W)+f'<circle cx="0" cy="-20" r="14" fill="none" {SK}/>'+p('M-16-4H16L12 34H-12Z',R,SK)+l('M-14 2L-46-2M14 2L46-2M-7 36L-16 64M7 36L18 64',K,8)+l('M-7-22h4M4-22h4M-5-13h10',K,3))+ground,
'duelo':''.join(g(f'translate(104 60) rotate({a})',p('M-7-44L0-60 7-44V16H-7Z',W,SK)+q(-19,16,38,8,K,3)+q(-5,24,10,24,R,3,SK)) for a in(48,-48))+die(38,78,-14,6)+die(170,78,14,2)+ground,
'julgamento':man(104,58,.92,R)+point(58,36,14)+point(150,36,166,-1)+point(48,92,-10)+point(160,92,190,-1)+l('M97 28l5 4M111 28l-5 4M99 39h10',W,3),
'mascara':q(100,84,9,46,K)+horns(104,62,1.08)+l('M66 88Q50 100 58 120M142 88Q158 100 150 120',R,5)+l('M18 30h16M16 56h14M174 30h16M178 56h14',K,4),
'roleta':f'<ellipse cx="104" cy="98" rx="86" ry="22" fill="none" {SK} stroke-dasharray="16 12"/>'+die(104,60,-10,1,1.7)+flame(40,96,1)+flame(168,96,1)+p('M186 82l12 10-16 6Z'),
'mordida':p('M18 6H190Q196 48 176 62L164 34 150 66 134 36 119 70 104 38 89 70 74 36 58 66 44 34 32 62Q12 48 18 6Z')+p('M18 126H190Q196 96 178 80L166 104 150 78 135 106 119 80 104 108 89 80 73 106 58 78 42 104 30 80Q12 96 18 126Z')+l('M150 68q-5 10 0 12q6-2 0-12M58 68q-5 10 0 12q6-2 0-12',R,5)+l('M34 16H174',W,3),
'dilacerar':''.join(p(f'M{x} 8Q{x-14} 66 {x-44} 122Q{x-20} 70 {x-12} 6Z',R if i%2 else K) for i,x in enumerate((84,118,152,186)))+l('M22 28l14 8M16 60h14M178 96l14 6',K,4),
'fome':p('M34 66H174Q170 118 104 120Q38 118 34 66Z')+o(104,66,70,W,15)+f'<ellipse cx="104" cy="66" rx="70" ry="15" fill="none" {SK}/>'+g('translate(104 58) rotate(-18)',l('M-26 0H26',K,13)+l('M-26 0H26',W,7)+''.join(o(a,b,8)+o(a,b,5,W) for a,b in((-30,-6),(-30,6),(30,-6),(30,6))))+l('M54 88Q104 108 154 88',W,3)+l('M64 28q-8-8 0-16M104 24q-8-8 0-16M144 28q-8-8 0-16',R,5),
'arrastado':o(42,104,36,K,14)+l('M44 100Q54 66 86 72',K,17)+l('M80 64l16 2M82 74h16M80 84l14-3',K,7)+g('translate(136 78) rotate(84)',o(0,-34,12,R)+p('M-14-20H14L10 18H-10Z',R)+l('M-12-16L-30-40M12-16L26-42',R,8)+l('M-6 18L-8 42M6 18L10 42',R,9))+l('M176 100h20M150 112h40M104 114h26',K,3)+o(32,100,4,R)+o(48,100,4,R),
'escolha':l('M104 16V108M44 34H164',K,7)+o(104,16,8,R)+q(78,106,52,10,K,3)+''.join(l(f'M{x} 34L{x-24} 76M{x} 34L{x+24} 76',K,3)+p(f'M{x-32} 76H{x+32}Q{x+24} 100 {x} 100T{x-32} 76Z') for x in(44,164))+g('translate(44 66) scale(.55)',o(0,-26,13,R)+p('M-16-10H16L14 18H-14Z',R))+g('translate(156 66) scale(.5)',o(-8,-26,13,R)+p('M-24-10H8L6 20H-22Z',R)+o(26,-26,13,K)+p('M12-10H42L40 20H14Z',K)),
'misericordia':horns(76,72,1.02)+f'<ellipse cx="76" cy="14" rx="26" ry="7" fill="none" stroke="{R}" stroke-width="6"/>'+l('M158 122V62M158 100Q176 98 180 84M158 90Q142 88 138 74',K,5)+''.join(o(158+a,46+b,9,R) for a,b in((0,-13),(12,-4),(8,11),(-8,11),(-12,-4)))+o(158,46,7,'#f6cf5f'),
'oferenda':p('M34 84H174V98H34ZM50 98H158V124H50Z')+l('M66 111H142',W,3)+card(74,58,-8,W)+card(134,58,8,W)+flame(104,84,1.25)+l('M20 30l10 8M188 30l-10 8M14 60h12M194 60h-12',K,4),
'sacrificio':g('translate(104 40) rotate(180)',p('M-9-34L0-50 9-34V10H-9Z',W,SK)+q(-22,10,44,8,K,3)+q(-5,18,10,20,R,2,SK))+''.join(l(f'M{x} {y}q-6 11 0 13q7-2 0-13',R,5) for x,y in((104,86),(84,72),(124,72)))+p('M44 98H164Q156 126 104 126T44 98Z')+l('M62 108Q104 120 146 108',W,3)+q(38,92,132,9,K,4),
'cacada':horns(104,64,1.1)+''.join(g(f'translate({x} {y}) rotate({a})',q(-3,-4,6,84,K)+p('M-10 0L0-28 10 0 0 7Z',R,SK)) for x,y,a in((40,52,-62),(168,52,62),(60,96,-128+90),(148,96,38))),
'vontade':o(104,52,46,R)+skull(104,56,1.15)+l('M66 82V108M84 96V118M124 96V122M144 80V104',R,7)+l('M20 20l12 8M188 20l-12 8M14 58h14M194 58h-14',K,4),
'jejum':card(74,64,-14,W,1.35)+card(134,64,14,W,1.35)+card(104,58,0,W,1.45)+''.join(f'<ellipse cx="{x}" cy="{66+(i%2)*4}" rx="14" ry="{9 if i%2 else 7}" fill="none" stroke="{K}" stroke-width="6"/>' for i,x in enumerate(range(20,200,21)))+q(88,70,32,28,R,4,SK)+l('M95 70V60Q104 48 113 60V70',K,5)+o(104,82,4),
'tregua':p('M0 48H46L84 44 118 62Q128 72 118 80L96 78 70 96 46 90H0Z')+p('M208 48H166L132 40 92 58Q84 66 92 72L112 66 142 92Q152 100 160 90H208Z',R,SK)+l('M118 88l10 10M106 92l10 9M130 80l12 12',K,8)+q(0,42,20,54,W,0,SK)+q(188,42,20,54,W,0,SK)+l('M104 14v14M78 20l6 12M130 20l-6 12',K,4),
}
def bust(c,extra=''):return p('M34 130Q40 96 78 92H130Q168 96 174 130Z',c)+p('M88 78H120V100Q104 110 88 100Z',W,SK)+p('M74 46Q74 18 104 18T134 46Q134 74 118 86Q104 94 90 86Q74 74 74 46Z',W,SK)+extra
ey=lambda a,b,y,c=K:o(a,y,4.5,c)+o(b,y,4.5,c)
A|={
'humano':bust(R,p('M58 34H150Q152 26 130 24L126 2H82L78 24Q56 26 58 34Z')+q(80,16,48,7,R)+o(92,50,4.5)+l('M110 50Q116 45 122 50',K,4)+l('M90 72Q108 80 120 66',K,4)+l('M100 62h8M92 62Q104 56 116 62',K,4))+card(166,78,16,W,.95)+p('M150 130Q148 104 164 100Q180 98 182 130Z')+l('M104 104L92 118M104 104L116 118',W,4),
'mago':bust(K,p('M70 38H138L112-4Q98 2 94 8Z',R,SK)+l('M60 38H148',K,9)+ey(92,116,50)+l('M84 42l12 3M124 42l-12 3',K,4)+p('M80 62Q104 52 128 62Q126 104 104 126Q82 104 80 62Z',W,SK)+l('M96 76V96M104 80V112M112 76V96',K,3))+o(170,72,18,R)+l('M160 66Q164 58 172 58',W,4)+l('M170 92V130',K,7)+''.join(l(f'M{x-6} {y}h12M{x} {y-6}v12',K,4) for x,y in((34,34),(48,74),(176,30))),
'bruxa':bust(K,p('M54 40Q104 26 154 40L132 28 122-2 92 4 78 28Z')+q(80,22,50,8,R)+p('M74 44Q58 80 66 104L82 90ZM134 44Q150 80 142 104L126 90Z')+ey(92,116,50,R)+p('M102 50L118 68 102 66Z',W,SK)+l('M92 78Q104 72 116 78',K,4)+o(122,72,3))+p('M10 96H58Q60 130 34 130T10 96Z',K)+q(4,90,60,8,K,4)+l('M24 80q-6-8 0-14M42 78q-6-8 0-14',R,5)+l('M184 130L170 56',K,6)+l('M170 56l-10-22M170 56l0-24M170 56l10-20',R,5),
'vampiro':p('M10 130L52 62 92 98 104 108 116 98 156 62 198 130Z')+p('M52 62L92 98 80 130H60ZM156 62L116 98 128 130H148Z',R)+p('M74 46Q74 18 104 18T134 46Q134 74 118 86Q104 98 90 86Q74 74 74 46Z',W,SK)+p('M72 48Q70 12 104 12T136 48L122 30 104 44 86 30Z')+ey(92,116,54,R)+l('M84 46l14 4M124 46l-14 4',K,4)+l('M90 70H118',K,4)+p('M94 71l4 10 4-10ZM106 71l4 10 4-10Z',W,f'stroke="{K}" stroke-width="2.5"')+l('M98 86v8',R,4)+g('translate(34 30) scale(.8)',p('M0 0Q-8-14-30-10Q-20 0-22 10Q-10 4 0 14Q10 4 22 10Q20 0 30-10Q8-14 0 0Z')),
'necromante':p('M30 130Q34 40 104 6Q174 40 178 130Z')+p('M66 130Q60 60 104 32Q148 60 142 130Z',R)+skull(104,76,1.05)+l('M182 130V40',K,7)+p('M168 14H196V38Q182 52 168 38Z',W,SK)+l('M20 118Q12 100 24 88M34 122Q24 112 30 100',K,5),
'metamorfo':bust(K)+p('M104 18Q74 18 74 46Q74 74 90 86Q98 91 104 91Z',W,SK)+p('M104 18L122 22 142-2 144 40Q150 60 134 70L126 92 104 96Z',R,SK)+o(90,50,4.5)+l('M82 42Q90 38 96 42M88 74Q96 78 103 76',K,4)+p('M114 46L132 42Q130 54 118 54Z','#f6cf5f')+p('M104 72L128 66 122 74 118 82 113 74 109 84 104 76Z',W,f'stroke="{K}" stroke-width="2.5"')+l('M74 40Q76 14 103 14',K,9)+l('M104 6V24M104 98V126',K,4)+l('M26 50Q30 26 48 24M40 18l10 6-7 9M182 80Q178 104 160 106M168 112l-10-6 7-9',K,5),
'papao':q(16,16,176,14,K,4)+q(16,16,12,108,K)+q(180,16,12,108,K)+p('M28 30H180V48Q168 62 154 48T128 48 102 48 76 48 50 48 28 48Z',R,SK)+p('M36 126Q40 76 104 72T172 126Z')+o(82,96,12,'#f6cf5f')+o(126,96,12,'#f6cf5f')+o(85,98,5)+o(123,98,5)+l('M78 116l8 6 8-6 10 6 10-6 8 6 8-6',W,4)+l('M40 122l-10-10M52 118l-4-14M168 122l10-10M156 118l4-14',K,7),
}
Y,RD,BL,PK='#f6cf5f','#e8705a','#a9cfd3','#f3b3a6'
DECK=[('coracao','Coração Roubado','Ganhe 1 vida. Pode passar de 3.'),
('lamina','Lâmina Amaldiçoada','Seu próximo ataque causa +1 de dano.'),
('volta','Volta do Além','Reviva um jogador morto. Ele volta com 1 vida e 1 carta.'),
('ganancia','Ganância','Escolha: puxe 2 cartas do baralho ou roube 1 da mão de alguém.'),
('eclipse','Eclipse','Escolha dois jogadores. Eles trocam de mão.'),
('troca','Troca de Corpos','Troque sua quantidade de vidas com a de outro jogador.'),
('chantagem','Chantagem','Escolha um jogador. Você decide a próxima ação dele.'),
('duelo','Duelo','Escolha dois jogadores, pode ser você. Os dois jogam o dado. O maior decide: o outro perde 1 carta ou 1 vida.'),
('julgamento','Julgamento','No 3, todos apontam para alguém. O mais votado perde 1 vida. No empate, todos os empatados perdem.'),
('mascara','Máscara do Cujo','Na próxima vez que o Cujo agir, você escolhe o alvo.'),
('roleta','Roleta do Diabo','O dado roda a mesa, começando por você. O primeiro a tirar 1 perde 1 vida.')]
CUJO=[('mordida','Mordida','Perca 1 vida.',4),('dilacerar','Dilacerar','Perca 2 vidas.',2),('fome','Fome','Perca a mão inteira e puxe 1 carta.',2),('arrastado','Arrastado','Perca seu próximo turno.',2),('escolha','Escolha Cruel','Perca 2 vidas. Ou aponte alguém, e cada um perde 1.',1),('misericordia','Misericórdia','Ganhe 1 vida.',1)]
OBJ=[('oferenda','Oferenda','Todos os vivos precisam sacrificar 1 carta. Se alguém se recusar, falha.'),('sacrificio','Sacrifício','O grupo precisa entregar 3 vidas no total, divididas como quiser.'),('cacada','Caçada','O Cujo precisa perder 3 vidas nesta rodada, ou morrer.'),('vontade','Vontade de Sangue','Um jogador precisa morrer nesta rodada.'),('jejum','Jejum','Ninguém pode usar cartas nesta rodada, só atacar.'),('tregua','Trégua','Ninguém pode atacar outro jogador nesta rodada.')]
CL=[('humano','Humano','Vigarista','Pode passar o dano que sofreria para outra pessoa.'),('vampiro','Vampiro','Sanguessuga','Ganha vida igual ao dano que causar.'),('metamorfo','Metamorfo','Cópia','Copia a habilidade de qualquer jogador.'),('papao','Bicho-papão','Pesadelo','Causa 2 de dano, mas perde 1 vida.'),('bruxa','Bruxa','Praga','Cancela a habilidade de um jogador.'),('mago','Mago','Visão','Pega 3 cartas do baralho e escolhe 1.'),('necromante','Necromante','Exumar','Pode usar a carta do topo do cemitério em vez de uma da mão.')]
box='width: 238px; height: 333px; box-sizing: border-box; outline: 1px dashed #8a8078; outline-offset: -0.5px; '
def face(i,t,x,bg,kind,sub=''):
    fs=17 if len(t)>15 else 21
    s=f'<div style="font-weight: 800; font-size: 16px; line-height: 1.1; color: #8c1f14">{sub}</div>' if sub else ''
    return f'''<div style="{box}background: {bg}; padding: 12px; display: flex; flex-direction: column; gap: 7px">
<svg role="img" aria-label="{t}" viewBox="0 0 208 130" style="width: 214px; height: 136px; box-sizing: border-box; border: 3px solid {K}; background: {W}; flex: none; display: block">{A[i]}</svg>
<h2 style="margin: 0; font-family: Bevan, Rockwell, serif; font-weight: 400; font-size: {fs}px; line-height: 1.1">{t}</h2>
{s}<p style="margin: 0; font-size: 16px; line-height: 1.17">{x}</p>
<div style="margin-top: auto; font-size: 12px; line-height: 1; font-weight: 700">{kind}</div>
</div>'''
def back(bg,t,fg=K):
    rays=''.join(g(f'translate(104 150) rotate({i*20})',p('M-8-74L0-150 8-74Z',fg,'opacity=".9"')) for i in range(18))
    return f'''<div style="{box}background: {bg}; padding: 12px">
<svg role="img" aria-label="Verso: {t}" viewBox="0 0 208 303" style="width: 214px; height: 309px; box-sizing: border-box; border: 4px solid {K}; display: block">{rays}{o(104,150,66,W)}{horns(104,150,1)}<rect x="0" y="262" width="208" height="41" fill="{K}"/><text x="104" y="291" text-anchor="middle" font-family="Bevan, Rockwell, serif" font-size="22" fill="{W}">{t}</text></svg>
</div>'''
def sheet(fn,title,cells,note):
    open('project/'+fn,'w').write(f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@500;700;800&family=Bevan&display=swap">
<style>
body{{margin:0}}
</style>
</helmet>
<div style="width: 794px; height: 1123px; box-sizing: border-box; background: #ffffff; color: {K}; font-family: 'Alegreya Sans', 'Trebuchet MS', sans-serif; font-weight: 500; padding: 62px 40px 0; display: flex; flex-direction: column; gap: 12px">
<div style="display: grid; grid-template-columns: repeat(3, 238px); grid-auto-rows: 333px">
{chr(10).join(cells)}
</div>
<p style="margin: 0; font-size: 13px; text-align: center">{note}</p>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
''')
deck=[face(i,t,x,Y,'Baralho') for i,t,x in DECK for _ in range(4)]
turn=f'''<div style="{box}background: {W}; padding: 14px; display: flex; flex-direction: column; gap: 7px; font-size: 16px; line-height: 1.17">
<h2 style="margin: 0; font-family: Bevan, Rockwell, serif; font-weight: 400; font-size: 21px; color: #a32318">Resumo</h2>
<p style="margin: 0"><b>Rodada:</b> objetivo, turnos, o Cujo age, selo.</p>
<p style="margin: 0"><b>Seu turno:</b> ataque (1 de dano) ou use 1 carta e puxe outra.</p>
<p style="margin: 0"><b>Frenesi:</b> o Cujo eliminou alguém? Joga de novo.</p>
<p style="margin: 0"><b>Vence:</b> o único vivo, ou até 2 vivos com 3 selos.</p>
</div>'''
deck.append(turn)
S=[]
for n in range(5):
    f=f'Baralho{n+1}.dc.html';sheet(f,f'Baralho, folha {n+1} de 5',deck[n*9:n*9+9],f'Baralho, folha {n+1} de 5. Corte nas linhas tracejadas.');S.append((f,f'Baralho {n+1} de 5'))
cj=[face(i,t,x,RD,'Carta do Cujo') for i,t,x,c in CUJO for _ in range(c)]
ob=[face(i,t,x,BL,'Objetivo. Cumprido, vira selo') for i,t,x in OBJ]
sheet('Cujo.dc.html','Cartas do Cujo',cj[:9],'Cartas do Cujo, 9 de 12. Corte nas linhas tracejadas.');S.append(('Cujo.dc.html','Cartas do Cujo'))
sheet('Objetivos.dc.html','Cartas do Cujo e objetivos',cj[9:]+ob,'Últimas 3 cartas do Cujo e os 6 objetivos.');S.append(('Objetivos.dc.html','Cujo e objetivos'))
sheet('Classes.dc.html','Classes',[face(i,t,x,PK,'Classe',s) for i,t,s,x in CL]+[turn]*2,'As 7 classes e 2 resumos para deixar na mesa.');S.append(('Classes.dc.html','Classes'))
sheet('VersoBaralho.dc.html','Verso do baralho',[back(Y,'O Cujo',R)]*9,'Verso do baralho. Opcional: imprima 5 vezes, atrás das folhas do baralho.');S.append(('VersoBaralho.dc.html','Verso do baralho'))
sheet('VersoCujo.dc.html','Verso das cartas do Cujo',[back(RD,'Ele vem aí',Y)]*9,'Verso da folha com 9 cartas do Cujo.');S.append(('VersoCujo.dc.html','Verso: Cujo'))
sheet('VersoObjetivos.dc.html','Verso do Cujo e dos objetivos',[back(RD,'Ele vem aí',Y)]*3+[back(BL,'Objetivo',W)]*6,'Verso da folha com 3 cartas do Cujo e 6 objetivos.');S.append(('VersoObjetivos.dc.html','Verso: Cujo e objetivos'))
b={'Main.dc.html':{'x':0,'y':0,'w':794,'h':1123,'title':'Regras'}}
for k,(f,t) in enumerate(S,1):b[f]={'x':(k%6)*874,'y':(k//6)*1243,'w':794,'h':1123,'title':t}
j=json.load(open('project/canvas.json'));j['boards']=b;j['order']=list(b);json.dump(j,open('project/canvas.json','w'),ensure_ascii=False)
# prévia local
import subprocess,os
print(sum(os.path.getsize('project/'+f) for f in os.listdir('project')))
