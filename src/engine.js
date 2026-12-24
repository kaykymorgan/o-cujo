// Regras do jogo, sem tela. S é JSON puro; decisões e avisos passam por io.ask e io.fx.
const R = (() => {
  const rnd = Math.random, ri = n => Math.floor(rnd() * n), any = a => a[ri(a.length)];
  const shuf = a => { for (let i = a.length - 1; i > 0; i--) { const j = ri(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const C = {
    humano: { n: 'Humano', s: 'Vigarista', t: 'Quando você for sofrer dano, passe para outro jogador.', re: 1 },
    vampiro: { n: 'Vampiro', s: 'Sanguessuga', t: 'Cause 1 de dano a um jogador ou ao Cujo e ganhe a mesma quantidade de vida.' },
    metamorfo: { n: 'Metamorfo', s: 'Cópia', t: 'Copie a habilidade de uma carta de qualquer jogador.' },
    papao: { n: 'Bicho-papão', s: 'Pesadelo', t: 'Cause 2 de dano, mas perca 1 vida.' },
    bruxa: { n: 'Bruxa', s: 'Praga', t: 'Amaldiçoe um jogador. A próxima habilidade que ele usar falha.' },
    mago: { n: 'Mago', s: 'Visão', t: 'Olhe 3 personagens do baralho, escolha 1 e use a habilidade agora.' },
    necromante: { n: 'Necromante', s: 'Exumar', t: 'Use a carta do topo do cemitério em vez de uma da sua mão.' },
    duende: { n: 'Duende', s: 'Travessura', t: 'Pegue 1 moeda de todos os jogadores.' },
    sacerdote: { n: 'Sacerdote', s: '', q: 2, t: 'Bênção: cure 1 vida de alguém, pode ser você. Ou Exorcismo: tire 1 efeito de um jogador. Nada bloqueia.' },
    dragao: { n: 'Dragão', s: 'Sopro de Fogo', rare: 1, t: 'Cause 1 de dano em todos os outros jogadores e no Cujo. Depois, embaralhe esta carta no baralho.' },
    // expansão 1: A morte não é nada
    zumbi: { x: 1, n: 'Zumbi', s: 'Vírus', t: 'Cause 1 de dano e infecte. No fim do turno, o infectado perde 1 vida e rola: par cura. Se ele causar dano em alguém, espalha.' },
    coveiro: { x: 1, n: 'Coveiro', s: 'Barganha', t: 'Dê 1 carta ao Cujo, role o dado e use em alguém o poder que sair.' },
    poltergeist: { x: 1, n: 'Poltergeist', s: 'Assombro', t: 'Um jogador mostra a mão para a mesa. Depois, pegue 2 moedas de qualquer jogador.' },
    mumia: { x: 1, n: 'Múmia', s: 'Faixas', t: 'Escolha um jogador, pode ser você, e role o dado. 1 a 3: anula o próximo dano nele. 4 a 6: anula os próximos 2. Vale até seu próximo turno.' },
    // expansão 3: Caçadores e Feras (modo separado)
    carniceiro: { x: 3, n: 'Carniceiro', s: 'Sede de Sangue', t: 'Cause 1 de dano. Esta carta não é descartada: a cada uso, ela causa +1.' },
    mercenario: { x: 3, n: 'Mercenário', s: 'Contrato', t: 'Pague até 3 moedas e cause esse tanto de dano. Você não ganha moedas por ele.' },
    quimera: { x: 3, n: 'Quimera', s: 'Três Cabeças', t: 'Cause 1 de dano em 2 jogadores. Ou role o dado e bloqueie esse tanto de dano, até quebrar.' },
    basilisco: { x: 3, n: 'Basilisco', s: 'Olhar', t: 'Um jogador perde o próximo turno. Não pode ser a mesma pessoa duas vezes seguidas.' },
    // expansão 2: Espinhos e Rosas
    cupido: { x: 2, n: 'Cupido', s: 'Flecha', t: 'Ligue dois jogadores até seu próximo turno. O dano em um acerta o outro também.' },
    amante: { x: 2, n: 'Amante', s: 'Encontro', t: 'Escolham em segredo. Duas rosas: +2 vidas para os dois. Dois espinhos: os dois perdem 2. Só um espinho: ele ganha 3 moedas, e a rosa perde 1 vida.' },
    noiva: { x: 2, n: 'Noiva', s: 'Buquê', t: 'Cure 1 vida de outro jogador. Ele não pode te atacar até seu próximo turno.' },
    abandonada: { x: 2, n: 'Abandonada', s: 'Rancor', t: 'Cause 1 de dano. Se a pessoa te causou dano desde seu último turno, cause 2.' },
    lamina: { n: 'Lâmina Amaldiçoada', c: 3, t: 'Seu próximo ataque causa +1 de dano.' },
    eclipse: { n: 'Eclipse', c: 3, t: 'Escolha dois jogadores. Eles trocam de mão.' },
    coracao: { n: 'Coração Roubado', c: 3, t: 'Ganhe 1 vida. Não há limite.' },
    escudo: { n: 'Escudo do Cavaleiro', c: 4, t: 'O próximo ataque ou habilidade de outro jogador contra você falha.' },
    ampulheta: { n: 'Ampulheta', c: 4, t: 'Neste turno, faça 2 ações.' },
    ganancia: { n: 'Ganância', c: 4, t: 'Escolha: puxe 2 personagens ou roube 1 carta da mão de alguém.' },
    duelo: { n: 'Duelo', c: 4, t: 'Escolha dois jogadores, pode ser você. Os dois jogam o dado. O maior decide: o outro perde 1 carta ou 1 vida.' },
    roleta: { n: 'Roleta do Diabo', c: 4, t: 'O dado roda a mesa, começando por você. O primeiro a tirar 1 perde 1 vida.' },
    mascara: { n: 'Máscara do Cujo', c: 4, t: 'Na próxima vez que o Cujo agir, você escolhe o alvo.' },
    chantagem: { n: 'Marionete', c: 5, t: 'Escolha um jogador. Você decide a próxima ação dele.' },
    julgamento: { n: 'Julgamento', c: 5, off: 1, t: 'No 3, todos apontam para alguém. O mais votado perde 1 vida. No empate, todos os empatados perdem.' },
    volta: { n: 'Volta do Além', c: 5, t: 'Reviva um morto com 1 vida e 1 personagem. Pode ser você mesmo, se comprou a carta antes de morrer.' },
    troca: { n: 'Troca de Corpos', c: 6, t: 'Troque sua quantidade de vidas com a de outro jogador.' },
    cabeca: { x: 3, n: 'Cabeça a Prêmio', c: 3, t: 'Escolha um jogador. Quem matar ele ganha 5 moedas.' },
    sanguebesta: { x: 3, n: 'Sangue de Besta', c: 4, t: 'Vire Besta até o seu próximo turno, com qualquer vida.' },
    torniquete: { x: 3, n: 'Torniquete', c: 4, t: 'Se você for morrer, fique com 1 vida. Sem prazo, mas só 1 ativo por vez.' },
    arena: { x: 3, n: 'Arena', c: 5, t: 'Dois jogadores com mais de 2 vidas rolam o dado. O menor perde 1 vida. Repita até um ficar com 2.' },
    banho: { x: 3, n: 'Banho de Sangue', c: 5, t: 'Todos perdem 1 vida, inclusive você.' },
    isca: { x: 3, n: 'Isca', c: 6, t: 'Até o seu próximo turno, todo ataque precisa ser em quem você escolher.' },
    tabua: { x: 1, n: 'Tábua dos Espíritos', c: 4, t: 'Olhe em segredo a intenção de um jogador. Se alguém já morreu, olhe a de dois.' },
    sino: { x: 1, n: 'Sino Fúnebre', c: 4, t: 'O Cujo ataca agora. Role os dois dados, como no fim da rodada.' },
    enterrado: { x: 1, n: 'Enterrado Vivo', c: 4, t: 'Escolha um jogador. No próximo turno, ele não pode usar cartas.' },
    velorio: { x: 1, n: 'Velório', c: 5, t: 'Todos os outros jogadores descartam 1 carta, à escolha deles.' },
    cartaamor: { x: 2, n: 'Carta de Amor', c: 3, t: 'Escolha um jogador. Ele te mostra a intenção em segredo ou te dá 2 moedas.' },
    anel: { x: 2, n: 'Anel de Noivado', c: 4, t: 'Escolha um jogador e role o dado. Por esse número de rodadas, um não causa dano no outro.' },
    ciumes: { x: 2, n: 'Ciúmes', c: 4, t: 'Até seu próximo turno, sempre que alguém ganhar vida, você ganha 1 também.' },
    rosanegra: { x: 2, n: 'Rosa Negra', c: 5, re: 1, t: 'Guarde na mão. Se alguém te matar, essa pessoa perde 3 vidas.' }
  };
  const O = {
    oferenda: { n: 'Oferenda', t: 'Todos os vivos precisam sacrificar 1 carta. Se alguém se recusar, falha.' },
    sacrificio: { n: 'Sacrifício', t: 'O grupo precisa entregar 3 vidas no total, divididas como quiser.' },
    cacada: { n: 'Caçada', t: 'O Cujo precisa perder 3 vidas nesta rodada, ou morrer.' },
    vontade: { n: 'Vontade de Sangue', t: 'Um jogador precisa morrer nesta rodada.' },
    jejum: { n: 'Jejum', t: 'Ninguém pode usar nem comprar cartas nesta rodada.' },
    tregua: { n: 'Trégua', t: 'Ninguém pode atacar outro jogador nesta rodada.' },
    dizimo: { n: 'Dízimo', t: 'O grupo precisa entregar 1 moeda por jogador vivo, divididas como quiser.' },
    confissao: { n: 'Confissão', t: 'Alguém precisa revelar sua intenção secreta para a mesa.' },
    banquete: { n: 'Banquete', t: 'Todos os vivos precisam usar uma habilidade nesta rodada.' },
    discordia: { n: 'Discórdia', t: 'Pelo menos 3 jogadores precisam perder vida nesta rodada. Com 3 na mesa, bastam 2.' },
    luto: { x: 1, n: 'Luto', t: 'Ninguém pode ganhar vida nem moedas nesta rodada.' },
    almas: { x: 1, n: 'Almas Gêmeas', t: 'No fim, cada um entrega 1 carta em segredo. Pelo menos duas precisam ser iguais.' },
    condenacao: { x: 1, n: 'Condenação', t: 'No fim, todos apontam para um vivo, até os fantasmas. Se a maioria apontar para a mesma pessoa, ela perde 1 vida.' },
    emboscada: { x: 1, n: 'Emboscada', t: 'Dois jogadores precisam atacar a mesma pessoa nesta rodada.' },
    presa: { x: 3, n: 'A Presa', t: 'Alguém é sorteado e precisa morrer nesta rodada. Se viver, ganha 3 moedas.' },
    sempiedade: { x: 3, n: 'Sem Piedade', t: 'Todos os vivos precisam causar dano nesta rodada.' },
    luasangue: { x: 3, n: 'Lua de Sangue', t: 'Alguém precisa terminar a rodada como Besta.' },
    carnificina: { x: 3, n: 'Carnificina', t: 'O grupo precisa perder 2 vidas por jogador vivo, no total.' },
    grandecacada: { x: 3, n: 'Grande Caçada', t: 'O Cujo precisa morrer nesta rodada.' },
    evolucao: { x: 3, n: 'Evolução', t: 'Alguém precisa combinar cartas nesta rodada.' },
    par: { x: 2, n: 'Par Perfeito', t: 'Todos apontam para alguém ao mesmo tempo. Dois precisam apontar um para o outro.' },
    toxico: { x: 2, n: 'Amor Tóxico', t: 'Dois jogadores precisam causar dano um no outro nesta rodada.' },
    partido: { x: 2, n: 'Coração Partido', t: 'No fim, alguém dá a mão inteira para outro, com pelo menos 2 cartas. Depois, puxa 1.' },
    adoracao: { x: 2, n: 'Adoração', t: 'No fim, todos precisam dar 1 vida ao Cujo. Ele fica com elas.' }
  };
  // Caçadores e Feras: o lado de cada personagem e o que ele faz combinado
  const CB = {
    humano: { l: 'c', t: 'Quando você for sofrer dano, passe para outro jogador, com +1 de dano.' }, bruxa: { l: 'c', t: 'Amaldiçoe um jogador. A próxima habilidade dele falha, e você ganha 1 vida.' }, mago: { l: 'c', t: 'Abra o baralho e pegue uma carta já combinada, menos Dragão e Mago. Ela só pode ser usada na próxima rodada.' },
    necromante: { l: 'c', t: 'Elimine 1 carta da mão de um jogador. Ela sai do jogo.' }, sacerdote: { l: 'c', t: 'Cure 2 vidas de alguém e tire todos os efeitos de um jogador. Nada bloqueia.' },
    carniceiro: { l: 'c', t: 'Viram um só, com +1 de dano. Fica na mão e causa +1 a cada uso.' }, mercenario: { l: 'c', t: 'Na mão, pegar moedas dá 4. Ao usar, pague até 3 moedas e cause esse dano.' },
    vampiro: { l: 'f', t: 'Cause 2 de dano e ganhe 1 vida.' }, metamorfo: { l: 'f', t: 'Copie uma carta de qualquer jogador como se ela fosse combinada.' }, papao: { l: 'f', t: 'Cause 2 de dano e não perca vida.' },
    duende: { l: 'f', t: 'Pegue 2 moedas de cada jogador.' }, dragao: { l: 'f', t: 'Cause 2 de dano em todos os outros jogadores e no Cujo. Depois, embaralhe as duas no baralho.' },
    quimera: { l: 'f', t: 'Cause 1 de dano em 2 jogadores. Ou role o bloqueio: quem atacar ele perde 1 vida.' }, basilisco: { l: 'f', t: 'Cause 1 de dano em um jogador e pegue 1 moeda dele. Ele perde o próximo turno.' },
    // das outras expansões, quando jogam junto
    coveiro: { l: 'c', t: 'Escolha um poder do Cujo e use em alguém. Se matar, ganhe mais 2 moedas.' }, cupido: { l: 'c', t: 'Ligue dois jogadores até seu próximo turno e já cause 1 de dano em um deles.' },
    noiva: { l: 'c', t: 'Cure 2 vidas de outro jogador. Até seu próximo turno, ele não pode te atacar, e o próximo dano que você sofrer vai para ele.' }, abandonada: { l: 'c', t: 'Cause 2 de dano. Se a pessoa te causou dano desde seu último turno, cause 4.' },
    zumbi: { l: 'f', t: 'Cause 1 de dano e infecte. Cada vida que o vírus tirar vai para você.' }, poltergeist: { l: 'f', t: 'Um jogador mostra a mão, e você pega 1 carta dela. Depois, pegue 2 moedas de qualquer jogador.' },
    mumia: { l: 'f', t: 'Escolha um jogador, pode ser você. Até seu próximo turno, ele não sofre dano.' }, amante: { l: 'f', t: 'No encontro, você vê a escolha da pessoa antes de fazer a sua.' }
  };
  const JF = [null,
    { id: 'marcado', n: 'Marcado', t: 'Perca 1 vida. Na próxima rodada, ele ataca você de novo, além do alvo normal.' }, { id: 'devorar', n: 'Devorar', t: 'Perca 2 cartas. Quem está à sua esquerda escolhe.' },
    { id: 'mordida', n: 'Mordida', t: 'Perca 2 vidas.' }, { id: 'uivo', n: 'Uivo', t: 'Todos perdem 1 vida.' },
    { id: 'escolha', n: 'Escolha Cruel', t: 'Perca 3 vidas. Ou aponte alguém, e cada um perde 2.' }, { id: 'dilacerar', n: 'Dilacerar', t: 'Perca 3 vidas.' }];
  const META = S => cfg.meta; // selos para o Ritual
  const cf = S => (S.ex || []).includes(3), besta = (S, i) => i === 'cujo' ? S.cujo > 0 && S.cujo <= 2 && !S.F.cdead : cf(S) && !S.p[i].dead && (S.p[i].hp <= 2 || !!S.p[i].sb);
  // pares que dá para combinar: dois iguais, ou o Dragão com qualquer Fera
  const pares = h => { const l = [], v = h.filter(c => !C[c.id].c && !c.k); v.forEach((a, x) => v.slice(x + 1).forEach(b => { if (a.id === b.id) l.push([a, b]); })); return l; };
  // do mais leve ao pior
  const J = [null,
    { id: 'arrastado', n: 'Arrastado', t: 'Perca o próximo turno.' }, { id: 'fome', n: 'Fome', t: 'Perca a mão inteira e puxe 1 personagem.' },
    { id: 'marcado', n: 'Marcado', t: 'Perca 1 vida. Na próxima rodada, ele ataca você de novo, além do alvo normal.' }, { id: 'sussurro', n: 'Sussurro', t: 'O Cujo revela sua intenção secreta. Se todos já sabem, perca 1 vida.' },
    { id: 'escolha', n: 'Escolha Cruel', t: 'Perca 2 vidas. Ou aponte alguém, e cada um perde 1.' }, { id: 'dilacerar', n: 'Dilacerar', t: 'Perca 2 vidas.' }];
  // Intenções secretas: só contam no Ritual
  const left = (S, i) => (i + 1) % S.n, right = (S, i) => (i + S.n - 1) % S.n, deads = S => S.p.filter(p => p.dead).length;
  const I = {
    vinganca: { n: 'Vingança', t: 'Seu alvo precisa terminar morto.', who: (S, i) => S.p[i].av, f: (S, i) => S.p[S.p[i].av].dead }, juramento: { n: 'Juramento', t: 'Seu alvo precisa terminar vivo.', who: (S, i) => S.p[i].av, f: (S, i) => !S.p[S.p[i].av].dead },
    contrato: { n: 'Contrato', t: 'Você mesmo precisa matar o seu alvo.', who: (S, i) => S.p[i].av, f: (S, i) => (S.p[i].mt || []).includes(S.p[i].av) }, rivalidade: { n: 'Rivalidade', t: 'Termine com mais vidas e mais moedas que o seu alvo, com ele vivo.', who: (S, i) => S.p[i].av, f: (S, i) => { const a = S.p[i], b = S.p[a.av]; return !b.dead && a.hp > b.hp && a.coins > b.coins; } },
    sede: { n: 'Sede de Sangue', t: 'Você precisa ter matado alguém.', f: (S, i) => S.p[i].kills > 0 },
    cobica: { n: 'Cobiça', t: 'Termine com 8 moedas ou mais.', f: (S, i) => S.p[i].coins >= 8 },
    vaidade: { n: 'Vaidade', t: 'Termine com 8 vidas ou mais.', f: (S, i) => S.p[i].hp > S.hp0 },
    segredos: { n: 'Segredos', t: 'Termine com pelo menos 1 especial na mão.', f: (S, i) => S.p[i].hand.some(c => C[c.id].c) },
    massacre: { n: 'Massacre', t: 'Pelo menos 2 jogadores precisam ter morrido, mesmo que voltem.', f: S => (S.jm || []).length >= 2 },
    heresia: { n: 'Heresia', t: 'Pelo menos 2 objetivos da rodada precisam ter falhado.', f: S => (S.fails || 0) >= 2 },
    ruina: { n: 'Ruína', t: 'O Cujo precisa ter perdido pelo menos 5 vidas, ou já ter morrido.', f: S => !!S.ck || S.cujo <= S.cujoMax - 5 },
    martirio: { n: 'Martírio', t: 'Termine com 2 vidas ou menos.', f: (S, i) => S.p[i].hp <= 2 },
    obsessao: { n: 'Obsessão', t: 'Termine com 7 cartas ou mais na mão.', f: (S, i) => S.p[i].hand.length >= 7 },
    piedade: { n: 'Piedade', t: 'Precisa haver mais vivos do que mortos.', f: S => deads(S) < S.n - deads(S) },
    alfa: { x: 3, n: 'Alfa', t: 'Termine com uma carta combinada na mão.', f: (S, i) => S.p[i].hand.some(c => c.k) },
    purosangue: { x: 3, n: 'Puro Sangue', t: 'Termine com 3 personagens ou mais na mão, todos do mesmo lado.', f: (S, i) => { const h = S.p[i].hand.filter(c => !C[c.id].c).flatMap(c => c.k ? [c, c.k] : [c]); return h.length >= 3 && new Set(h.map(c => CB[c.id].l)).size === 1; } },
    cicatriz: { x: 3, n: 'Cicatriz', t: 'Vire Besta e termine com 3 vidas ou mais.', f: (S, i) => !!S.p[i].fb && S.p[i].hp >= 3 },
    sanguefrio: { x: 3, n: 'Sangue Frio', t: 'Nunca tenha virado Besta.', f: (S, i) => !S.p[i].fb },
    deuses: { x: 3, n: 'Matador de Deuses', t: 'Dê o golpe que mata o Cujo.', f: (S, i) => !!S.p[i].mc },
    serial: { x: 3, n: 'Serial', t: 'Mate 2 jogadores.', f: (S, i) => S.p[i].kills >= 2 },
    // g: esta intenção pode vencer mesmo com o jogador morto
    oblacao: { x: 1, g: 1, n: 'Oblação', t: 'Esteja morto quando o Ritual acontecer.', f: (S, i) => S.p[i].dead },
    laco: { g: 1, n: 'Laço Eterno', t: 'Você e seu alvo precisam terminar os dois vivos ou os dois mortos.', who: (S, i) => S.p[i].av, f: (S, i) => !!S.p[i].dead === !!S.p[S.p[i].av].dead },
    inveja: { x: 1, n: 'Inveja', t: 'Nenhum outro jogador vivo pode ter mais vidas que você.', f: (S, i) => S.p.every((q, j) => j === i || q.dead || q.hp <= S.p[i].hp) },
    sacrilegio: { x: 1, n: 'Sacrilégio', t: 'Termine com um Sacerdote na mão.', f: (S, i) => S.p[i].hand.filter(c => c.id === 'sacerdote').length >= 1 },
    infiel: { x: 2, n: 'Infiel', t: 'Cause dano em todos os outros jogadores.', f: (S, i) => (S.p[i].hz || []).length >= S.n - 1 },
    fidelidade: { x: 2, n: 'Fidelidade', t: 'O primeiro jogador que você atacou precisa terminar vivo.', f: (S, i) => S.p[i].pa != null && !S.p[S.p[i].pa].dead },
    interesseiro: { x: 2, n: 'Interesseiro', t: 'Termine com mais moedas que todos os outros.', f: (S, i) => S.p.every((q, j) => j === i || q.dead || q.coins < S.p[i].coins) },
    desapego: { x: 2, n: 'Desapego', t: 'Nenhum outro jogador vivo pode ter menos moedas que você.', f: (S, i) => S.p.every((q, j) => j === i || q.dead || q.coins >= S.p[i].coins) }
  };
  const done = (S, i) => !S.p[i].it || !!I[S.p[i].it].f(S, i);
  const LC = 'vampiro papao zumbi dragao carniceiro humano mumia quimera sacerdote duende poltergeist bruxa basilisco cupido metamorfo mago coveiro'.split(' ');
  const PR = { lamina: 3, eclipse: 3, julgamento: 3, ciumes: 3, coracao: 4, escudo: 4, ampulheta: 4, ganancia: 4, duelo: 4, mascara: 4, chantagem: 4, enterrado: 4, tabua: 4, anel: 4, banho: 4, volta: 5, rosanegra: 5, arena: 5, torniquete: 5, troca: 6, isca: 7 };
  for (const k in PR) C[k].c = PR[k];
  const LI = 'vinganca contrato juramento laco rivalidade sede massacre infiel piedade heresia ruina vaidade oblacao cobica interesseiro obsessao'.split(' '), ALV = ['vinganca', 'contrato', 'juramento', 'laco', 'rivalidade'];
  const LO = 'vontade discordia emboscada toxico cacada oferenda sacrificio dizimo adoracao tregua banquete confissao almas par'.split(' ');
  for (const [T, l] of [[C, [...LC, ...Object.keys(PR)]], [I, LI], [O, LO]]) for (const k in T) { delete T[k].x; delete T[k].off; if (!l.includes(k)) T[k].off = 1; } for (const k in CB) if (!LC.includes(k)) delete CB[k];
  const cfg = { hp: 7, cop: 4, drag: 2, sac: 5, meta: 3, por: { vampiro: 3, papao: 3, zumbi: 3, carniceiro: 3, dragao: 2, humano: 5, mumia: 5, quimera: 4, sacerdote: 5, duende: 4, poltergeist: 4, bruxa: 5, basilisco: 4, cupido: 3, metamorfo: 3, mago: 3, coveiro: 4 }, diz: 1 };
  const tem = T => T === C ? [...LC, ...Object.keys(PR)] : T === I ? [...LI] : [...LO];
  const NAMES = ['Você', 'Berta', 'Otto', 'Isolda', 'Gaspar', 'Morgana'];

  function create(n, hp, ex = []) {
    ex = []; hp = hp || cfg.hp;
    const CHAR = tem(C, ex).filter(i => !C[i].c), SPEC = tem(C, ex).filter(i => C[i].c);
    const S = { v: 1, u: 0, n, round: 1, ph: 'obj', i: 0, start: 0, roller: 0, seals: [], cujo: n + 2, cujoMax: n + 2, log: [], end: null, mask: null, F: {}, ex: [...ex] };
    const mk = id => ({ u: ++S.u, id });
    S.deck = shuf(CHAR.flatMap(id => Array.from({ length: cfg.por[id] != null ? cfg.por[id] : id === 'dragao' ? cfg.drag : id === 'sacerdote' ? cfg.sac : cfg.cop }).map(() => mk(id)))); S.ba = S.deck.map(c => c.id); S.sdeck = shuf(SPEC.flatMap(id => [mk(id), mk(id)]));
    S.odeck = shuf(tem(O, ex)); S.grave = S.deck.splice(0, 4); S.shop = S.sdeck.splice(0, 3); S.obj = null;
    S.p = Array.from({ length: n }, (_, i) => ({ n: `‹${i}›`, hp, hand: S.deck.splice(0, ex.includes(3) ? 4 : 3), coins: 1, dead: false, blade: 0, skip: 0, hij: null, hate: Array(n).fill(0), ag: .6 + rnd() * .8, co: .3 + rnd() * .7, kills: 0, st: [0, 0, 0, 0] }));
    S.hp0 = hp; { const out = n > 3 ? [] : ['massacre', 'piedade'], res = shuf(LI.filter(k => !ALV.includes(k) && !out.includes(k))), mt = Math.ceil(n / 2); shuf(S.p.map((_, i) => i)).forEach((i, k) => { S.p[i].it = k < mt || rnd() < 5 / 16 ? any(ALV) : res.pop(); S.p[i].av = any(S.p.map((_, j) => j).filter(j => j !== i)); }); } S.fails = 0;
    S.start = ri(n); S.roller = (S.start + n - 1) % n; return S;
  }
  const ALMA = 2; // cartas que o fantasma precisa roubar para voltar à vida
  const alive = S => S.p.map((_, i) => i).filter(i => !S.p[i].dead);
  const others = (S, i) => alive(S).filter(j => j !== i);
  const N = (S, i) => i === 'cujo' ? 'o Cujo' : S.p[i].n, ob = (S, i) => i === 'cujo' ? 'o Cujo' : `«${i}»`;
  const order = (S, from) => { const a = []; for (let k = 0; k < S.n; k++) { const j = (from + k) % S.n; if (!S.p[j].dead) a.push(j); } return a; };
  const effGrave = S => { for (let k = S.grave.length - 1; k >= 0; k--) if (S.grave[k].id !== 'necromante') return S.grave[k].id; return null; };
  // Espinhos e Rosas: quem não pode causar dano em quem (Anel de Noivado, Buquê)
  const noivos = (S, i, t) => alive(S).length > 2 && (S.an || []).some(x => (x.a === i && x.b === t) || (x.a === t && x.b === i));
  const veda = (S, i, t) => t !== 'cujo' && (noivos(S, i, t) || (S.p[i].nb || []).includes(t));
  const preso = (S, i) => S.is && S.is.t !== i && !S.p[S.is.t].dead ? S.is.t : null; // Isca
  const alvos = (S, i) => preso(S, i) != null ? [S.is.t] : [...others(S, i).filter(j => !veda(S, i, j)), ...(S.F.cdead ? [] : ['cujo'])];
  // m: 1 quando a carta usada ainda está na mão
  function usable(S, i, id, m = 0) {
    if (C[id].re) return false; const o = others(S, i);
    {
      if (id === 'carniceiro') return alvos(S, i).length > 0; if (id === 'mercenario') return S.p[i].coins > 0 && alvos(S, i).length > 0;
      if (id === 'quimera' || id === 'sanguebesta' || id === 'banho') return true; if (id === 'torniquete') return !S.p[i].tq; if (id === 'basilisco') return o.some(j => j !== S.p[i].ol); if (id === 'arena') return alive(S).filter(j => S.p[j].hp > 2).length > 1;
    }
    if (id === 'coveiro') return S.p[i].hand.length > m && !S.F.cdead && o.length > 0;
    if (id === 'poltergeist' || id === 'velorio') return o.some(j => S.p[j].hand.length);
    if (id === 'sino') return !S.F.cdead;
    if (id === 'tabua') return ocultas(S, i).length > 0;
    if (id === 'necromante') { const e = effGrave(S); return !!e && !C[e].re && usable(S, i, e, m); }
    if (id === 'metamorfo') return o.some(j => S.p[j].hand.length);
    if (id === 'volta') return S.p.some(p => p.dead);
    if (['vampiro', 'papao', 'abandonada', 'zumbi'].includes(id)) return (id === 'zumbi' ? alvos(S, i).filter(j => j !== 'cujo') : alvos(S, i)).length > 0;
    if (id === 'duende') return o.some(j => S.p[j].coins);
    return o.length > 0;
  }

  // como usable, mas sabendo se a carta está combinada
  const usaC = (S, i, id, m, cb) => cb && id === 'coveiro' ? alvos(S, i).some(j => j !== 'cujo') : cb && id === 'necromante' ? others(S, i).some(j => S.p[j].hand.length) : usable(S, i, id, m);

  // intenções que este jogador ainda não conhece
  const ocultas = (S, i) => S.p.map((_, j) => j).filter(j => j !== i && S.p[j].it && !S.p[j].pub && !(S.p[i].sei || []).includes(j));
  // Penitência: cartas que os outros usaram nesta rodada
  const EF = { virus: 'Vírus', turno: 'Turno perdido', maldicao: 'Maldição da Bruxa', flecha: 'Flecha do Cupido', enterrado: 'Enterrado Vivo', isca: 'Isca', marionete: 'Marionete', anel: 'Noivado', mumia: 'Faixas da Múmia', quimera: 'Bloqueio da Quimera', escudo: 'Escudo', torniquete: 'Torniquete', lamina: 'Lâmina', ciumes: 'Ciúmes', mascara: 'Máscara do Cujo', marca: 'Marca do Cujo' };
  const RUIM = ['virus', 'turno', 'maldicao', 'flecha', 'enterrado', 'isca', 'marionete', 'anel', 'marca'];
  const efs = (S, j) => { const p = S.p[j], e = []; if (p.vi) e.push('virus'); if (p.skip) e.push('turno'); if (p.cu) e.push('maldicao'); if (S.li && (S.li.a === j || S.li.b === j)) e.push('flecha'); if (p.en) e.push('enterrado'); if (S.is && S.is.t === j) e.push('isca'); if (p.hij != null) e.push('marionete'); if (p.mk >= S.round) e.push('marca'); if ((S.an || []).some(x => x.a === j || x.b === j)) e.push('anel');
    if ((p.fa || []).length || (p.fd || []).length) e.push('mumia'); if (p.bq) e.push('quimera'); if (p.sh) e.push('escudo'); if (p.tq) e.push('torniquete'); if (p.blade) e.push('lamina'); if (p.ci) e.push('ciumes'); if (S.mask === j) e.push('mascara'); return e; };
  const tira = (S, j, e) => { const p = S.p[j]; ({ virus() { p.vi = null; }, turno() { p.skip = 0; }, maldicao() { p.cu = 0; }, flecha() { S.li = null; }, enterrado() { p.en = 0; }, isca() { S.is = null; }, marionete() { p.hij = null; }, marca() { p.mk = 0; }, anel() { S.an = S.an.filter(x => x.a !== j && x.b !== j); }, mumia() { p.fa = []; p.fd = []; }, quimera() { p.bq = null; }, escudo() { p.sh = 0; }, torniquete() { p.tq = 0; }, lamina() { p.blade = 0; }, ciumes() { p.ci = 0; }, mascara() { S.mask = null; } })[e](); };
  // valor de tirar o efeito e de j para o jogador i
  const vexo = (S, i, j, e) => { const p = S.p[i], q = S.p[j], g = j === i ? 1 : Math.max(-1, .35 - q.hate[i] * 0 - p.hate[j] * .3); const w = { virus: 3.2, turno: 3, maldicao: 2.6, flecha: 1.4, enterrado: 2.2, isca: 3, marionete: 2.4, marca: 2.4, anel: .2, mumia: 3, quimera: 2.8, escudo: 2.6, torniquete: 3, lamina: 1.6, ciumes: 1, mascara: 1.8 }[e]; return RUIM.includes(e) ? w * g + (q.hp <= 2 ? .6 * g : 0) : -w * (j === i ? 1 : g - .5); };
  const mexo = (S, i) => Math.max(0, ...alive(S).flatMap(j => efs(S, j).map(e => vexo(S, i, j, e))));
  const MAO = 8; // limite de cartas na mão, contando os especiais
  const usadas = (S, i) => [...new Set((S.F.cards || []).filter(c => c.by !== i && c.id !== 'sacerdote' && c.id !== 'ampulheta').map(c => c.id))].filter(id => usable(S, i, id));

  async function run(S, io) { while (!S.end) { io.save && io.save(S); await step(S, io); } io.save && io.save(S); return S; }

  async function step(S, io) {
    const fx = (m, o = {}) => { S.log.push(m); if (S.log.length > 120) S.log.shift(); if (o.heal != null) S.F.gan = 1; const x = io.fx({ m, ...o }); return CF && !virando ? Promise.resolve(x).then(viraBesta) : x; };
    const ask = (i, q) => io.ask(i, q);
    const pick = async (i, key, title, opts, x = {}) => ask(i, { t: 'pick', key, title, opts, ...x });
    const popt = l => l.map(j => j === 'cujo' ? { v: 'cujo', l: 'O Cujo', p: 'cujo' } : { v: j, l: S.p[j].n, p: j });
    const CF = cf(S); let virando = 0; // Caçadores e Feras
    async function viraBesta() { // 2 vidas ou menos: vira Besta. Curou e passou disso: volta e ganha 2 moedas
      virando = 1; for (let i = 0; i < S.n; i++) { const p = P(i); if (p.dead) { p.be = 0; continue; }
        if (p.hp <= 2 && !p.be) { p.be = p.fb = 1; await fx(`${p.n} vira Besta!`, { besta: i }); }
        else if (p.hp > 2 && p.be) { p.be = 0; p.coins += 2; sc(i, 3, 2); await fx(`${p.n} volta ao normal e ganha 2 moedas.`, { a: i }); } } virando = 0;
    }
    const roll = () => 1 + ri(6), P = i => S.p[i], over = () => !!S.end;

    // baralho e cemitério vazios: entra um baralho novo
    function repor() { if (S.deck.length) return; S.deck = shuf(S.grave.splice(0)); if (!S.deck.length && S.ba) S.deck = shuf(S.ba.map(id => ({ u: ++S.u, id }))); }
    function drawChar(i, n = 1) { while (n-- > 0) { repor(); const c = S.deck.pop(); if (!c) return; P(i).hand.push(c); } }
    const devolve = c => { const l = c.k ? [c, c.k] : [c]; delete c.k; delete c.f; l.forEach(x => S.deck.splice(ri(S.deck.length + 1), 0, x)); };
    const bury = c => { if (c.k) { const k = c.k; delete c.k; bury(k); } delete c.f; delete c.tr; return enterra(c); }, enterra = c => C[c.id].c ? S.sdeck.unshift(c) : S.grave.push(c);
    function check(fim) { // fim: a rodada acabou, e só aí o Ritual acontece
      if (S.end || S.sus) return; const a = alive(S);
      if (!a.length) S.end = { w: 'cujo', p: [] }; else if (a.length === 1) S.end = { w: 'pacto', p: a };
      else if (fim && S.seals.length >= META(S) && S.round > (S.rt || 0) && (S.fallen || S.p.some(p => p.dead))) { const w = S.p.map((_, i) => i).filter(i => done(S, i) && (!P(i).dead || I[P(i).it].g)); S.end = w.length ? { w: 'ritual', p: w } : { w: 'cujo', rit: 1, p: [] }; }
    }
    const mark = (k, i) => { const l = S.F[k] = S.F[k] || []; if (!l.includes(i)) l.push(i); };
    const sc = (i, k, n) => { const p = P(i); (p.st = p.st || [0, 0, 0, 0])[k] += n; if (k === 3 && n > 0) S.F.gan = 1; }; // placar da partida: dano causado, dano tomado, moedas gastas, moedas ganhas
    // Múmia: fa = proteção total (combinada), fd = danos que ainda anula (comum)
    const enfaixado = i => (P(i).fa || []).length || (P(i).fd || []).length;
    const faixas = async i => { const p = P(i), f = !(p.fa || []).length && p.fd[0]; if (f && --f.n <= 0) p.fd.shift(); const r = f ? p.fd.reduce((a, x) => a + x.n, 0) : 0;
      await fx(`As faixas da Múmia anulam o dano em ${ob(S, i)}${f ? r ? ` e ainda seguram mais ${r}` : ' e se desfazem' : ''}.`, { card: 'mumia', b: i }); };
    async function lose(i, n, by = null, sac) { // perde vida, sem reação
      const p = P(i); if (p.dead || n <= 0) return 0;
      if (!sac && by !== i && enfaixado(i)) { await faixas(i); return 0; }
      if (!sac && by !== i && p.gp) { const g = Math.min(n, p.gp); p.gp = 0; n -= g; await fx(`Um fantasma protege ${ob(S, i)}: ${g} de dano a menos.`, { b: i }); if (n <= 0) return 0; }
      let d = Math.min(n, p.hp); if (p.tq && d >= p.hp) { p.tq = 0; d = p.hp - 1; await fx(`O Torniquete segura ${ob(S, i)} com 1 vida.`, { card: 'torniquete', b: i }); if (!d) return 0; } p.hp -= d; S.F.pv = (S.F.pv || 0) + d; if (CF && by != null && by !== 'cujo' && by !== i) { mark('cz', by); if (dg && dg.i === by) dg.n += d; } mark('lost', i); if (!sac) sc(i, 1, d); if (by != null && by !== 'cujo' && by !== i) sc(by, 0, d);
      if (by != null && by !== 'cujo' && by !== i) { p.hate[by] += d * 1.5; (p.dn = p.dn || {})[by] = S.tc || 0; const h = P(by).hz = P(by).hz || []; if (!h.includes(i)) h.push(i); (S.F.dm = S.F.dm || []).push(by + '>' + i); }
      await fx(`${p.n} perde ${d} ${d > 1 ? 'vidas' : 'vida'}.`, { hurt: i, d });
      if (p.hp <= 0) {
        const rn = by != null && by !== i ? take(i, c => c.id === 'rosanegra') : null, vt = take(i, c => c.id === 'volta'); p.dead = true; p.hand.splice(0).forEach(bury); p.blade = p.sh = p.ex = 0; p.hij = null; p.cu = 0; p.skip = 0; p.vi = null; p.fa = []; p.fd = []; p.nv = null; p.gp = p.en = p.ent = 0; p.dt = S.dt = (S.dt || 0) + 1; if (!(S.jm = S.jm || []).includes(i)) S.jm.push(i); S.mortes = (S.mortes || 0) + 1; if (typeof by === 'number' && by !== i) (P(by).mt = P(by).mt || []).push(i); S.F.died = 1; if (S.fallen) S.F.sg = 1; S.fallen = 1; if (by != null && by !== 'cujo' && by !== i) { P(by).kills = (P(by).kills || 0) + 1; if (CF && !P(by).dead) { (S.fz = S.fz || []).push(by); if (p.cp) premio = 5 * p.cp; } } p.sb = p.tq = p.cp = p.mk = 0; p.bq = null; S.F.victims = [...(S.F.victims || []), i];
        let m = `${p.n} morreu.`; if (by != null && by !== 'cujo' && by !== i && p.coins) { P(by).coins += p.coins; sc(by, 3, p.coins); m += ` ${N(S, by)} fica com ${p.coins} ${p.coins > 1 ? 'moedas' : 'moeda'}.`; } p.coins = 0;
        await fx(m, { die: i }); if (premio) { P(by).coins += premio; sc(by, 3, premio); const k = premio; premio = 0; await fx(`${N(S, by)} cobra a Cabeça a Prêmio e ganha ${k} moedas.`, { a: by, card: 'cabeca' }); }
        if (vt) { // Volta do Além em si mesmo, só se já estava na mão
          const y = await pick(i, 'renascer', 'Você morreu com a Volta do Além na mão. Usar para voltar com 1 vida e 1 personagem?', [{ v: 1, l: 'Voltar do além' }, { v: 0, l: 'Aceitar a morte' }], {});
          if (y) { S.F.used = 1; await fx(`${p.n} usa a Volta do Além em si mesmo.`, { card: 'volta', a: i }); { p.dead = false; p.hp = 1; drawChar(i); await fx(`${p.n} volta do além com 1 vida e 1 personagem!`, { heal: i, d: 1, big: 1 }); } }
          bury(vt);
        }
        if (rn) {
          bury(rn); S.F.used = 1; await fx(by === 'cujo' ? `A Rosa Negra de ${ob(S, i)} fere o Cujo.` : `A Rosa Negra de ${ob(S, i)} fere ${ob(S, by)}.`, { card: 'rosanegra', a: i, b: by, slow: 1 });
          if (by === 'cujo') { const k = Math.min(3, S.cujo); S.cujo -= k; await fx(`O Cujo perde ${k} ${k > 1 ? 'vidas' : 'vida'}.`, { hurt: 'cujo', d: k }); if (S.cujo <= 0) { S.F.cdead = 1; S.ck = 1; await fx('A Rosa Negra matou o Cujo!', { big: 1 }); } }
          else await lose(by, 3, null);
        }
        if (S.seals.length >= META(S) && !S.F.sg && P(i).dead && alive(S).length > 1) { S.F.sg = 1; await fx('O sangue foi derramado. O Ritual começou e acaba no fim desta rodada!', { big: 1, cj: 1, sang: 1 }); }
        if (!S._lk) await flecha(i, d, by, sac);
        check(); return d;
      }
      if (!S._lk) await flecha(i, d, by, sac);
      return d;
    }
    let dg = null, premio = 0; // dano causado pela carta em uso, e a recompensa
    async function flecha(i, d, by, sac) { // Cupido: o dano em um acerta o outro, uma vez só
      const l = S.li; if (sac || !l || (l.a !== i && l.b !== i)) return; const j = l.a === i ? l.b : l.a; if (P(j).dead) return;
      S._lk = 1; await fx(`A flecha do Cupido leva o dano até ${ob(S, j)}.`, { card: 'cupido', b: j }); await lose(j, d, by === j ? null : by); S._lk = 0;
    }
    async function ciumes(i) { for (const j of alive(S)) if (j !== i && P(j).ci && !over()) { P(j).hp++; await fx(`${N(S, j)} morre de ciúmes e ganha 1 vida.`, { heal: j, d: 1 }); } }
    async function damage(i, n, by, passed, vir) { // dano de ataque: o Humano pode passar
      const p = P(i); if (p.dead || over()) return 0; const pes = typeof by === 'number' && by !== i;
      if (pes && !passed && P(by).pa == null) P(by).pa = i;
      if (pes && veda(S, by, i)) { await fx(noivos(S, by, i) ? `O Anel de Noivado protege ${ob(S, i)} de ${ob(S, by)}.` : `Pelo Buquê, ${ob(S, by)} não pode atacar ${ob(S, i)}.`, { card: noivos(S, by, i) ? 'anel' : 'noiva', b: i }); return 0; }
      if (pes && !passed && !(S.F.at = S.F.at || []).includes(by + '>' + i)) S.F.at.push(by + '>' + i);
      if (by !== 'cujo' && by !== i && await blocked(i, by)) return 0;
      if (by !== i && enfaixado(i)) { await faixas(i); return 0; }
      if (CF && !passed && by !== i && by != null && besta(S, by)) n++;
      if (p.bq && by !== i) { // Quimera de pé
        const b = p.bq, k = Math.min(n, b.n); b.n -= k; n -= k; if (b.n <= 0) p.bq = null; await fx(`A Quimera de ${ob(S, i)} bloqueia ${k} de dano${b.n > 0 ? ` e ainda segura ${b.n}` : ' e quebra'}.`, { card: 'quimera', b: i });
        if (b.m && by === 'cujo') await hitCujo(i, 1, { seco: 1 }); else if (b.m && pes && !P(by).dead) { await fx(`A Quimera morde ${ob(S, by)}.`); await lose(by, 1, i); }
        if (n <= 0 || over() || p.dead) return 0;
      }
      if (!passed && by !== i && p.nv != null) { // Noiva combinada: na saúde e na doença
        const t = p.nv; p.nv = null; if (!P(t).dead) { await fx(`Na saúde e na doença: o dano de ${ob(S, i)} vai para ${ob(S, t)}.`, { card: 'noiva', a: i, b: t }); return damage(t, n, by, true, vir); }
      }
      if (!passed && p.hand.some(c => c.id === 'humano' && c.tr !== S.round) && others(S, i).length) { // só quem vai sofrer o dano pode reagir
        const t = await pick(i, 'humano', `${by === 'cujo' ? 'O Cujo' : N(S, by)} vai causar ${n} de dano em você. Usar o Humano e passar para quem?`, [...popt(others(S, i)), { v: null, l: 'Aceitar o dano' }], { n, by });
        if (t != null) {
          S.F.used = 1; mark('ab', i); const c = take(i, c => c.id === 'humano' && c.k && c.tr !== S.round) || take(i, c => c.id === 'humano' && c.tr !== S.round); await fx(`${p.n} usa o Humano e passa o dano para ${ob(S, t)}.`, { card: 'humano', a: i, b: t });
          const dobro = !!c.k, x = await cursed(i, 'Humano'); bury(c);
          if (!x) { P(t).hate[i] += 1; if (dobro) n++; return damage(t, n, by, true, vir); }
        }
      }
      const d = await lose(i, n, by); if (d && !p.dead && !over()) { if (vir) await infecta(i, by, vir === 2); else if (pes && P(by).vi && !p.vi) { S.esp = (S.esp || 0) + 1; await infecta(i, P(by).vi.by, P(by).vi.cb); } } return d;
    }
    async function infecta(i, by, cb) { // Zumbi: sem dano, sem vírus. Não acumula
      const p = P(i); if (p.vi) return fx(`${p.n} já estava com o vírus.`);
      p.vi = { by, cb: cb ? 1 : 0 }; S.inf = (S.inf || 0) + 1; await fx(`${p.n} está com o vírus.`);
    }
    async function hitCujo(i, n, o = {}) { // seco: sem bônus de Besta. gratis: sem moeda (Mercenário)
      if (S.F.cdead) return; if (CF && besta(S, i) && !o.seco) n++; const d = Math.min(n, S.cujo); if (CF) { mark('cz', i); if (dg && dg.i === i) dg.n += d; } S.bat = S.bat || {}; S.bat[i] = (S.bat[i] || 0) + d; S.cujo -= d; S.F.cd = (S.F.cd || 0) + d; sc(i, 0, d); const sm = P(i).dead || o.gratis; const mo = Math.min(1, d); if (!sm) { P(i).coins += mo; sc(i, 3, mo); } await fx(sm ? `O Cujo perde ${d} ${d > 1 ? 'vidas' : 'vida'}.` : `O Cujo perde ${d} ${d > 1 ? 'vidas' : 'vida'}, e ${ob(S, i)} ganha 1 moeda.`, { hurt: 'cujo', d });
      if (CF && S.cujo > 0 && S.cujo <= 2 && !S.cbe) { S.cbe = 1; await fx('O Cujo vira Besta! Agora ele causa +1 de dano.', { big: 1, cj: 1 }); }
      if (S.cujo <= 0) { S.F.cdead = 1; S.cbe = 0; P(i).mc = 1; S.dom = i; S.ck = 1; await fx(`${N(S, i)} deu o último golpe e matou o Cujo! Na próxima rodada, escolhe quem ele ataca e com qual poder.`, { big: 1, a: i });
        for (const j of order(S, i)) { const n = S.bat[j] || 0, m = Math.max(0, n - 3); if (n < 2) continue; const p = P(j), h = Math.min(3, n); p.hp += h; p.coins += m; sc(j, 3, m); await fx(`${N(S, j)} causou ${n} de dano no Cujo e ganha ${h} vidas${m ? ` e ${m} ${m > 1 ? 'moedas' : 'moeda'}` : ''}.`, { heal: j, d: h }); await ciumes(j); } }
    }
    const take = (i, f) => { const h = P(i).hand, k = h.findIndex(f); return k < 0 ? null : h.splice(k, 1)[0]; };
    async function cursed(i, nome) { // maldição da Bruxa: vale para a próxima habilidade de personagem
      if (!P(i).cu) return false; P(i).cu = 0; await fx(`A maldição da Bruxa pega ${ob(S, i)}: ${nome} falha.`, { card: 'bruxa', b: i }); if (CF && P(i).cb != null) { const j = P(i).cb; P(i).cb = null; if (!P(j).dead) { P(j).hp++; await fx(`${N(S, j)} ganha 1 vida pela Bruxa combinada.`, { heal: j, d: 1 }); await ciumes(j); } } return true;
    }
    async function blocked(i, by) { // Escudo do Cavaleiro: gasta no primeiro ataque ou habilidade de outro jogador
      const p = P(i); if (!p.sh) return false; p.sh--; await fx(`O Escudo do Cavaleiro protege ${ob(S, i)} de ${ob(S, by)}.`, { card: 'escudo', b: i }); return true;
    }
    const pay = p => { const b = p.blade; p.blade = 0; return b; };

    const OPD = ['Perde o turno', 'Perde a mão toda', 'Perde 1 e fica marcado', 'Revela a intenção', 'Perde 2, ou divide', 'Perde 2 vidas'].map((l, k) => ({ v: k + 1, l }));
    const PD = [null, 'Perde o próximo turno.', 'Perde a mão inteira e puxa 1 personagem.', 'Perde 1 vida, e na próxima rodada o Cujo ataca de novo.', 'A intenção é revelada. Se todos já sabem, perde 1 vida.', 'Perde 2 vidas, ou aponta alguém e cada um perde 1.', 'Perde 2 vidas.'];
    const p0 = i => P(i).hand.map(c => ({ v: c.u, l: C[c.id].n, card: c.id, ...(c.k ? { cb: 1 } : {}) }));
    // prepara: escolhe alvos. i = quem usa, d = quem decide
    async function prep(id, i, d) {
      const o = others(S, i), T = (l, title) => pick(d, 'alvo', title, popt(l), { id, i });
      switch (id) {
        case 'necromante': { const e = effGrave(S); return { ...(await prep(e, i, d)), via: 'necromante' }; }
        case 'metamorfo': {
          const l = o.filter(j => P(j).hand.length); if (!l.length) return { id: null }; const t = await pick(d, 'espiar', 'Copiar uma carta de quem?', popt(l), { id, i });
          const h = P(t).hand.map(c => c.id).filter(x => x !== 'metamorfo' && !(x === 'necromante' && effGrave(S) === 'metamorfo') && usable(S, i, x)); if (!h.length) return { id: null, seen: t };
          const x = await pick(d, 'copia', `A mão de ${ob(S, t)}. Copiar qual?`, [...new Set(h)].map(x => ({ v: x, l: C[x].n, card: x })), { i }); return { ...(await prep(x, i, d)), via: 'metamorfo' };
        }
        case 'vampiro': return { id, t: await T(alvos(S, i), 'Atacar quem com o Vampiro?') };
        case 'papao': return { id, t: await T(alvos(S, i), 'Causar 2 de dano em quem?') };
        case 'sacerdote': {
          const l = usadas(S, i); if (l.length) { const x = await pick(d, 'penitencia', 'Curar 1 vida, ou repetir uma carta usada nesta rodada?', [{ v: 'bencao', l: 'Bênção', card: 'sacerdote' }, ...l.map(v => ({ v, l: C[v].n, card: v }))], { i }); if (x !== 'bencao') return { ...(await prep(x, i, d)), via: 'sacerdote' }; }
          return { id, t: await T(alive(S), 'Curar 1 vida de quem?') };
        }
        case 'zumbi': return { id, t: await T(alvos(S, i).filter(j => j !== 'cujo'), 'Infectar quem?') };
        case 'mumia': return { id, t: await T(alive(S), 'Enfaixar quem? Pode ser você.') };
        case 'poltergeist': return { id, t: await T(o.filter(j => P(j).hand.length), 'Quem vai mostrar a mão para a mesa?') };
        case 'enterrado': return { id, t: await T(o, 'Enterrar quem?') };
        case 'tabua': { const l = ocultas(S, i), t = await T(l, 'Ver a intenção de quem?'), l2 = l.filter(j => j !== t); return { id, t, t2: l2.length && S.p.some(q => q.dead) ? await pick(d, 'alvo2', 'Alguém já morreu, então a Tábua fala mais. Ver também a de quem?', popt(l2), { id, i, t }) : undefined }; }
        case 'coveiro': { const t = await T([...o.filter(j => P(j).hand.length), ...(S.F.cdead ? [] : ['cujo'])], 'Barganhar com quem? Com um jogador, vocês trocam 1 carta. Com o Cujo, você ganha um poder dele.'); return { id, t, u: await pick(d, 'entrega', `Entregar qual carta para ${ob(S, t)}?`, p0(i), { i }) }; }
        case 'abandonada': return { id, t: await T(alvos(S, i), 'Causar dano em quem?') };
        case 'amante': return { id, t: await T(o, 'Encontro com quem?') };
        case 'noiva': return { id, t: await T(o, 'Curar 1 vida de quem?') };
        case 'cartaamor': return { id, t: await T(o, 'Carta de Amor para quem?') };
        case 'anel': return { id, t: await T(o, 'Ficar noivo de quem?') };
        case 'bruxa': return { id, t: await T(o, 'Amaldiçoar quem?') };
        case 'chantagem': return { id, t: await T(o, 'Decidir a próxima ação de quem?') };
        case 'troca': return { id, t: await T(o, 'Trocar de vida com quem?') };
        case 'volta': return { id, t: await T(S.p.map((_, j) => j).filter(j => P(j).dead), 'Reviver quem?') };
        case 'cupido': case 'eclipse': case 'duelo': { const w = id === 'duelo' ? 'duela' : id === 'cupido' ? 'leva a flecha' : 'troca de mão', t = await T(alive(S), `Quem ${w}? Escolha o primeiro.`); return { id, t, t2: await pick(d, 'alvo2', `E com quem ${ob(S, t)} ${w}?`, popt(others(S, t)), { id, i, t }) }; }
        case 'ganancia': { const l = o.filter(j => P(j).hand.length), t = await pick(d, 'ganancia', 'Ganância: o que você quer?', [{ v: null, l: 'Puxar 2 personagens' }, ...popt(l).map(x => ({ ...x, l: 'Roubar de ' + x.l }))], { i }); return { id, t }; }
        default: return { id };
      }
    }
    async function apply(ev, i, d) {
      const p = P(i), { id, t, t2 } = ev; if (over()) return; if (p.dead) return;
      switch (id) {
        case 'vampiro': { const f = 1 + pay(p); let n; if (t === 'cujo') { n = S.F.cdead ? 0 : Math.min(f, S.cujo); await hitCujo(i, f); } else { S.F.hit = 1; n = await damage(t, f, i); } if (n && !p.dead && !over()) { p.hp += n; await fx(`${p.n} ganha ${n} ${n > 1 ? 'vidas' : 'vida'}.`, { heal: i, d: n }); await ciumes(i); } break; }
        case 'bruxa': if (P(t).dead || await blocked(t, i)) break; P(t).cu = 1; P(t).hate[i] += 1; await fx(`${N(S, t)} está sob maldição: a próxima habilidade falha.`); break;
        case 'papao': { const n = 2 + pay(p); if (t === 'cujo') await hitCujo(i, n); else { S.F.hit = 1; await damage(t, n, i); } if (!over()) await lose(i, 1, i); break; }
        case 'cupido': if (P(t).dead || P(t2).dead) break; S.li = { by: i, a: t, b: t2 }; await fx(`A flecha liga ${ob(S, t)} e ${ob(S, t2)}. O dano em um acerta o outro.`); break;
        case 'abandonada': { const raiva = t !== 'cujo' && ((p.dn || {})[t] ?? -1) >= (p.l0 || 0), n = (raiva ? 2 : 1) + pay(p); if (t === 'cujo') await hitCujo(i, n); else { S.F.hit = 1; if (raiva) await fx(`${p.n} não esqueceu o que ${ob(S, t)} fez.`); await damage(t, n, i); } break; }
        case 'noiva': if (P(t).dead) break; P(t).hp++; const nv = ev.cb ? 2 : 1; if (t !== i) { (P(t).nb = P(t).nb || []).push(i); P(t).hate[i] = Math.max(0, P(t).hate[i] - 1); } await fx(`${N(S, t)} ganha ${nv > 1 ? '2 vidas' : '1 vida'}${t === i ? '' : ` e não pode atacar ${ob(S, i)}`}.`, { heal: t, d: nv }); await ciumes(t); break;
        case 'amante': {
          if (P(t).dead || await blocked(t, i)) break; const op = [{ v: 'rosa', l: 'Rosa', card: 'rosa' }, { v: 'espinho', l: 'Espinho', card: 'espinho' }], ask2 = (q, eu, ele) => pick(q, 'encontro', `Encontro com ${ob(S, ele)}. Escolha em segredo: rosa ou espinho?`, op, { eu, ele });
          let a, b; if (ev.cb) { b = await ask2(t, t, i); a = await pick(d, 'encontro', `${N(S, t)} escolheu ${b}. E você?`, op, { eu: i, ele: t, ve: b }); } else [a, b] = await Promise.all([ask2(d, i, t), ask2(t, t, i)]); await fx(`Encontro: ${N(S, i)} escolheu ${a}, e ${ob(S, t)} escolheu ${b}.`, { slow: 1, big: 1 });
          if (a === 'rosa' && b === 'rosa') { for (const j of [i, t]) { P(j).hp += 2; await fx(`${N(S, j)} ganha 2 vidas.`, { heal: j, d: 2 }); await ciumes(j); } P(t).hate[i] = Math.max(0, P(t).hate[i] - 2); p.hate[t] = Math.max(0, p.hate[t] - 2); }
          else if (a !== b) { const e = a === 'espinho' ? i : t, v = e === i ? t : i; P(e).coins += 3; sc(e, 3, 3); await fx(`${N(S, e)} trai ${ob(S, v)} e ganha 3 moedas.`, { a: e }); P(v).hate[e] += 2; await lose(v, 1, e); }
          else { S.sus = 1; await lose(i, 2, t); if (!P(t).dead) await lose(t, 2, i); S.sus = 0; check(); }
          break; }
        case 'zumbi': S.F.hit = 1; await damage(t, 1 + pay(p), i, false, true); break;
        case 'mumia': { if (P(t).dead) break; if (t !== i) P(t).hate[i] = Math.max(0, P(t).hate[i] - 2);
          if (ev.cb) { if (!(P(t).fa = P(t).fa || []).includes(i)) P(t).fa.push(i); await fx(`${N(S, t)} está ${t === i ? 'com as faixas' : `com as faixas de ${ob(S, i)}`} e não sofre dano.`, { b: t }); break; }
          await rolar(d, `Role para as faixas de ${ob(S, t)}: de 1 a 3, anula o próximo dano. De 4 a 6, os próximos 2.`, 'rola o dado das faixas: quantos danos anula?'); const r = roll(), n = r > 3 ? 2 : 1; (P(t).fd = P(t).fd || []).push({ by: i, n });
          await fx(`As faixas vão anular ${n > 1 ? 'os próximos 2 danos' : 'o próximo dano'} em ${ob(S, t)}.`, { dice: [r], by: i, b: t, lb: 'Quantos danos as faixas anulam?' }); break; }
        case 'poltergeist': {
          if (P(t).dead) break; const bl = await blocked(t, i); if (!bl) { P(t).hate[i] += .6; await fx(`${N(S, t)} mostra a mão para a mesa.`, { mao: P(t).hand.map(c => c.id), b: t, slow: 1 }); }
          const l = others(S, i).filter(j => P(j).coins && !(bl && j === t)); if (!l.length) { await fx(`${p.n} não acha moedas para pegar.`); break; }
          const m = await pick(d, 'alvo', 'Pegar 2 moedas de quem?', popt(l), { id: 'assombro', i }); if (await blocked(m, i)) break; const k = Math.min(2, P(m).coins); P(m).coins -= k; p.coins += k; sc(i, 3, k); P(m).hate[i] += .8; await fx(`${p.n} pega ${k} ${k > 1 ? 'moedas' : 'moeda'} de ${ob(S, m)}.`, { a: i, take: [m] }); break; }
        case 'coveiro': {
          const c = ev.r ? null : take(i, x => x.u === ev.u); if (!c && !ev.r) break;
          if (t !== 'cujo') { if (P(t).dead || !P(t).hand.length || await blocked(t, i)) { p.hand.push(c); break; } const k = P(t).hand.splice(ri(P(t).hand.length), 1)[0]; P(t).hand.push(c); p.hand.push(k); await fx(`${p.n} troca com ${ob(S, t)}: dá ⟦${c.id}|${i}|${t}⟧ e recebe ⟦${k.id}|${i}|${t}⟧.`, { a: i, b: t }); break; }
          if (c) { bury(c); await rolar(i, 'Barganha com o Cujo. O dado decide qual poder ele te empresta.', 'rola o dado da Barganha: qual poder?'); } const r = ev.r || roll(), e = J[r], dn = [3, 5, 6].includes(r); await fx(`O Cujo empresta ${e.n} para ${ob(S, i)}.`, { ...(ev.r ? {} : { dice: [r] }), j: e.id, jb: 1, by: i, slow: 1, lb: 'Qual poder o Cujo empresta?' });
          const l = others(S, i).filter(j => !veda(S, i, j)); if (!l.length) break; const v = await pick(d, 'alvo', `${e.n} em quem? ${PD[r]}`, popt(l), { id: 'barganha', i, r }); S.F.hit = 1;
          if (dn) { if (r === 5) { const x = await pick(v, 'escolha', `Escolha Cruel de ${ob(S, i)}: aponte alguém e cada um perde 1, ou perca 2 sozinho.`, [...popt(others(S, v)), { v: null, l: 'Perder 2 sozinho' }], {}); if (x == null) await damage(v, 2, i); else { await fx(`${N(S, v)} aponta ${ob(S, x)}.`); P(x).hate[v] += 2; await damage(v, 1, i); if (!over()) { if (x === i) await lose(i, 1, i); else await damage(x, 1, i); } } } else await damage(v, r === 6 ? 2 : 1, i); if (r === 3 && !P(v).dead) P(v).mk = S.round + 1; break; }
          if (!(S.F.at = S.F.at || []).includes(i + '>' + v)) S.F.at.push(i + '>' + v); if (await blocked(v, i)) break; P(v).hate[i] += 1.2;
          if (r === 1) { P(v).skip = 1; await fx(`${N(S, v)} vai perder o próximo turno.`); }
          if (r === 2) { P(v).hand.splice(0).forEach(bury); drawChar(v); await fx(`${N(S, v)} perde a mão inteira e puxa 1 personagem.`); }
          if (r === 4) { if (P(v).pub) await damage(v, 1, i); else { P(v).pub = 1; await fx(`O Cujo sussurra um segredo para a mesa: ${ob(S, v)} tem a intenção ${I[P(v).it].n}.`, { big: 1, cj: 1 }); } }
          break; }
        case 'tabua': for (const j of [t, t2]) if (j != null) { if (!(p.sei = p.sei || []).includes(j)) p.sei.push(j); await fx(`A Tábua mostra a ${ob(S, i)} a intenção de ${ob(S, j)}: ⟦${P(j).it}|${i}|${j}⟧.`, { slow: 1 }); } break;
        case 'sino': { const r0 = S.roller; S.roller = i; await fx('O sino toca, e o Cujo atende.', { cj: 1, big: 1 }); await ataca(0); S.roller = r0; break; }
        case 'enterrado': if (P(t).dead || await blocked(t, i)) break; P(t).en = 1; P(t).hate[i] += 1; await fx(`${N(S, t)} foi enterrado vivo: no próximo turno, não pode usar cartas.`); break;
        case 'velorio': { const l = []; for (const j of order(S, i + 1)) if (j !== i && P(j).hand.length && !await blocked(j, i)) l.push(j); const g = {}; await Promise.all(l.map(async j => { g[j] = await pick(j, 'velorio', `Velório de ${ob(S, i)}. Descartar qual carta?`, p0(j), {}); })); l.forEach(j => { const c = take(j, c => c.u === g[j]); if (c) bury(c); P(j).hate[i] += .7; }); await fx(l.length ? `${l.map(j => N(S, j)).join(', ').replace(/, ([^,]*)$/, ' e $1')} ${l.length > 1 ? 'descartam' : 'descarta'} 1 carta.` : 'Ninguém descarta nada.', { slow: 1 }); break; }
        case 'dragao': S.F.hit = 1; for (const j of order(S, i + 1)) if (j !== i && !over()) await damage(j, 1, i); if (!over()) await hitCujo(i, 1); if (!over() && !p.dead) { p.hp += 2; await fx(`${p.n} ganha 2 vidas.`, { heal: i, d: 2 }); await ciumes(i); } break;
        case 'mago': { const c = []; for (let k = 0; k < 3; k++) { repor(); if (S.deck.length) c.push(S.deck.pop()); } if (!c.length) break; const u = await pick(d, 'mago', `Usar qual agora?${c.some(x => !usable(S, i, x.id)) ? ' A que não der para usar vai para a mão.' : ''}`, c.map(x => ({ v: x.u, l: C[x.id].n, card: x.id })), { i });
          const y = c.find(x => x.u === u); S.deck.unshift(...c.filter(x => x.u !== u));
          const e2 = usable(S, i, y.id) ? await prep(y.id, i, d) : { id: null };
          if (!e2.id) { p.hand.push(y); await fx(`${p.n} guarda a carta que o Mago mostrou.`, { a: i }); break; }
          await fx(`${p.n} usa ${desc(e2)} pelo Mago.`, { card: e2.id, a: i, b: e2.t }); await apply(e2, i, d);
          if (y.id === 'dragao') S.out = 1; else bury(y);
          if (e2.via === 'necromante' && e2.id === 'dragao') { const k = S.grave.findIndex(c => c.id === 'dragao'); if (k >= 0) { S.grave.splice(k, 1); S.out = 1; } }
          break; }
        case 'duende': {
          const l = []; for (const j of order(S, i + 1)) if (j !== i && P(j).coins && !await blocked(j, i)) { P(j).coins--; P(j).hate[i] += .6; l.push(j); } p.coins += l.length; sc(i, 3, l.length);
          await fx(l.length ? `${p.n} pega 1 moeda de ${l.map(j => ob(S, j)).join(', ').replace(/, ([^,]*)$/, ' e $1')}.` : `${p.n} não consegue pegar nenhuma moeda.`, { a: i, take: l }); break;
        }
        case 'sacerdote': if (P(t).dead) break; if (P(t).vi) { P(t).vi = null; await fx(`A Bênção cura o vírus de ${ob(S, t)}.`); } P(t).hp++; if (t !== i) P(t).hate[i] = Math.max(0, P(t).hate[i] - 2); await fx(`${N(S, t)} ganha 1 vida.`, { heal: t, d: 1 }); await ciumes(t); break;
        case 'lamina': p.blade++; await fx(`O próximo ataque de ${ob(S, i)} causa +${p.blade}.`); break;
        case 'eclipse': if (P(t).dead || P(t2).dead) break; [P(t).hand, P(t2).hand] = [P(t2).hand, P(t).hand]; await fx(`${N(S, t)} e ${ob(S, t2)} trocam de mão.`); break;
        case 'ciumes': p.ci = 1; await fx(`${p.n} está de olho na vida dos outros.`); break;
        case 'anel': { if (P(t).dead) break; const n = roll(); await fx(`Anel de Noivado: ${n} ${n > 1 ? 'rodadas' : 'rodada'} para ${ob(S, i)} e ${ob(S, t)}.`, { dice: [n], by: i, lb: 'Quanto dura o noivado?' }); S.an = (S.an || []).filter(x => !([x.a, x.b].includes(i) && [x.a, x.b].includes(t))); S.an.push({ a: i, b: t, n }); break; }
        case 'cartaamor': {
          if (P(t).dead) break; const v = P(t).coins >= 2 ? await pick(t, 'carta', `Carta de Amor de ${ob(S, i)}. O que você faz?`, [{ v: 'mostra', l: 'Mostrar a intenção' }, { v: 'paga', l: 'Dar 2 moedas' }], { de: i }) : 'mostra';
          if (v === 'paga') { P(t).coins -= 2; sc(t, 2, 2); p.coins += 2; sc(i, 3, 2); await fx(`${N(S, t)} dá 2 moedas para ${ob(S, i)}.`, { a: i, take: [t] }); }
          else { if (!(p.sei = p.sei || []).includes(t)) p.sei.push(t); await fx(`${N(S, t)} mostra a intenção para ${ob(S, i)}: ⟦${P(t).it}|${i}|${t}⟧.`, { slow: 1 }); }
          break; }
        case 'escudo': p.sh = (p.sh || 0) + 1; await fx(`${p.n} levanta o escudo.`); break;
        case 'ampulheta': p.ex = (p.ex || 0) + 1; await fx(`${p.n} vai fazer ${p.ex + 1} ações neste turno.`); break;
        case 'coracao': p.hp++; await fx(`${p.n} ganha 1 vida.`, { heal: i, d: 1 }); await ciumes(i); break;
        case 'ganancia': if (t == null || !P(t).hand.length) { drawChar(i, 2); await fx(`${p.n} puxa 2 personagens.`); } else { const c = P(t).hand.splice(ri(P(t).hand.length), 1)[0]; p.hand.push(c); P(t).hate[i] += 1; await fx(`${p.n} rouba ⟦${c.id}|${i}|${t}⟧ de ${ob(S, t)}.`); } break;
        case 'duelo': {
          if (P(t).dead || P(t2).dead) break; let a, b; do { for (const j of [t, t2]) await rolar(j, `Duelo contra ${ob(S, j === t ? t2 : t)}. Quem tirar o maior decide o que o outro perde.`, 'rola o dado do Duelo'); a = roll(); b = roll(); await fx(`Duelo: ${N(S, t)} tira ${a}, ${ob(S, t2)} tira ${b}${a === b ? '. Empate, de novo' : ''}.`, { dice: [a, b], luck: [t, t2], win: a === b ? [t, t2] : [a > b ? t : t2], lh: 'Duelo' }); } while (a === b);
          const w = a > b ? t : t2, l = a > b ? t2 : t, h = P(l).hand.length; const x = h ? await pick(w, 'duelo', `Você venceu. ${N(S, l)} perde o quê?`, [{ v: 'vida', l: '1 vida' }, { v: 'carta', l: '1 carta' }], { l }) : 'vida';
          if (x === 'carta') { bury(P(l).hand.splice(ri(h), 1)[0]); await fx(`${N(S, l)} perde 1 carta.`); } else await lose(l, 1, w); break;
        }
        case 'roleta': { let k = 0; const a = order(S, i); for (; ;) { const j = a[k++ % a.length]; await rolar(j, 'Roleta do Diabo. Sua vez de rolar. Se tirar 1, você perde 1 vida.', 'rola o dado da Roleta'); const r = roll(); await fx(`Roleta: ${N(S, j)} tira ${r}.`, { dice: [r], fast: r !== 1, by: j, lb: 'Roleta do Diabo: não tire 1' }); if (r === 1) { await lose(j, 1, null); break; } } break; }
        case 'mascara': S.mask = i; await fx(`${p.n} vai escolher o próximo alvo do Cujo.`); break;
        case 'chantagem': if (!P(t).dead) { P(t).hij = i; P(t).hate[i] += 1; await fx(`${p.n} decide a próxima ação de ${ob(S, t)}.`); } break;
        case 'julgamento': {
          const v = {}, a = alive(S), w = {}; for (const j of [...a].sort((x, y) => y - x)) { w[j] = await pick(j, 'voto', 'Julgamento: apontar para quem?', popt(others(S, j)), {}); v[w[j]] = (v[w[j]] || 0) + 1; }
          const mx = Math.max(...Object.values(v)), l = Object.keys(v).filter(k => v[k] === mx).map(Number); await fx('Julgamento: ' + a.map(j => `${N(S, j)} aponta ${ob(S, w[j])}`).join(', ') + '.', { slow: 1 });
          for (const j of l) if (!over()) await lose(j, 1, null); break;
        }
        case 'volta': { const q = P(t); if (!q.dead) break; q.dead = false; q.hp = 1; q.hate.fill(0); q.hand.push(...(q.al || []).splice(0)); drawChar(t); await fx(`${q.n} volta do além com 1 vida e 1 personagem!`, { heal: t, d: 1, big: 1 }); break; }
        case 'troca': if (!P(t).dead) { if (p.hp !== P(t).hp) S.F.gan = 1; [p.hp, P(t).hp] = [P(t).hp, p.hp]; P(t).hate[i] += 2; await fx(`${p.n} troca de vida com ${ob(S, t)}. Agora ${ob(S, i)} tem ${p.hp}, e ${ob(S, t)}, ${P(t).hp}.`, { slow: 1 }); } break;
      }
    }
    const desc = ev => ev.id === 'coveiro' && ev.us ? C.coveiro.n : ev.id === 'coveiro' ? `Coveiro com ${ob(S, ev.t)}` : ev.id === 'tabua' ? C.tabua.n : `${C[ev.id].n}${ev.t != null && ev.id !== 'ganancia' ? ` ${ev.t === 'cujo' ? 'no Cujo' : 'em ' + ob(S, ev.t)}${ev.t2 != null ? ` e ${ob(S, ev.t2)}` : ''}` : ''}`;
    async function use(i, u, d) {
      return useCF(i, u, d);
      const c = take(i, c => c.u === u), id = c.id; S.F.used = 1; if (!C[id].c) mark('ab', i); const ev = await prep(id, i, d);
      if (!ev.id) { await fx(`${N(S, i)} usa o Metamorfo, mas não acha nada para copiar.`, { card: id, a: i }); bury(c); drawChar(i); return; }
      await fx(ev.via === 'sacerdote' ? `${N(S, i)} usa a Penitência e repete ${desc(ev)}.` : ev.via ? `${N(S, i)} usa ${C[id].n} como ${desc(ev)}.` : `${N(S, i)} usa ${desc(ev)}.`, { card: ev.id, a: i, b: ev.t });
      const x = !C[id].c && await cursed(i, C[ev.id].n); if (!x) { (S.F.cards = S.F.cards || []).push({ by: i, id: ev.id }); await apply(ev, i, d); }
      if (id === 'dragao') S.out = 1; else bury(c); // o Dragão usado sai do jogo
      if (ev.via === 'necromante' && ev.id === 'dragao') { const k = S.grave.findIndex(c => c.id === 'dragao'); if (k >= 0) { S.grave.splice(k, 1); S.out = 1; } }
      if (over()) return; if (!C[id].c && !P(i).dead) drawChar(i);
    }
    const enterrou = i => P(i).ent && S.tn === S.round * 10 + i; // Enterrado Vivo vale só no próprio turno
    function legal(i) {
      const p = P(i), a = alvos(S, i).map(t => ({ k: 'atk', t }));
      a.push({ k: 'coin' }); if (p.dr !== S.round && p.hand.length < MAO) { a.push({ k: 'draw' }); if (p.coins > 0 && S.grave.length) a.push({ k: 'grav', id: S.grave[S.grave.length - 1].id }); } p.hand.forEach(c => !enterrou(i) && c.tr !== S.round && usaC(S, i, c.id, 1, c.k) && a.push({ k: 'use', u: c.u, id: c.id })); pares(p.hand).forEach(([x, y]) => a.push({ k: 'comb', u: x.u, u2: y.u, id: x.id, id2: y.id })); S.shop.forEach((c, x) => p.coins >= C[c.id].c && p.hand.length < MAO && p.br !== S.round && !besta(S, i) && a.push({ k: 'buy', x, id: c.id })); return a;
    }

    async function ataca(extra) { // o Cujo ataca: no fim da rodada ou com o Sino Fúnebre
      if (CF) return atacaCF();
      const marc = S.p.map((_, j) => j).filter(j => P(j).mk === S.round); let fix = null, dono = null;
      for (let again = true, g = 0; again && !over() && g < 9; g++) {
        again = false; while (P(S.roller).dead) S.roller = (S.roller + 1) % S.n; let t; const a = alive(S);
        const mk = S.mask != null && !P(S.mask).dead, dm = !mk && S.dom != null && !P(S.dom).dead, qm = mk ? S.mask : S.dom;
        if (fix != null) { t = fix; fix = null; await fx(`${N(S, t)} está com a marca, e o Cujo volta para buscar.`, { big: 1, cj: 1, b: t }); }
        else if (mk || dm) { t = await pick(qm, 'mascara', mk ? 'Máscara do Cujo: quem ele ataca?' : 'Você domou o Cujo. Quem ele ataca?', popt(a), mk ? {} : { dm: 1 }); await fx(`${N(S, qm)} aponta ${ob(S, t)} para o Cujo.`, mk ? { card: 'mascara' } : { big: 1, cj: 1 }); if (dm) { dono = S.dom; S.dom = null; } }
        else { await rolar(S.roller, 'Você rola pelo Cujo. Primeiro dado: quem ele ataca? O número conta os vivos a partir da sua esquerda.', 'rola o dado do Cujo: quem ele ataca?'); const r = roll(), l = [...order(S, S.roller + 1)]; t = l[(r - 1) % l.length]; await fx(`O Cujo age. ${N(S, S.roller)} tira ${r}: o alvo é ${ob(S, t)}.`, { dice: [r], cujo: 1, b: t, by: S.roller, lb: 'Quem o Cujo ataca?', count: Array.from({ length: r }, (_, k) => l[k % l.length]) }); }
        S.mask = null; const pd = dono; dono = null; if (pd == null) await rolar(S.roller, `Você rola pelo Cujo. Segundo dado: o que acontece com ${ob(S, t)}? Quanto maior, pior.`, `rola o dado do Cujo: o que acontece com ${ob(S, t)}?`); const r = pd != null ? await pick(pd, 'podercujo', `Você domou o Cujo. Qual poder ele usa em ${ob(S, t)}?`, OPD, { i: pd, dm: 1, t }) : roll(), e = J[r], p = P(t), v0 = (S.F.victims || []).length; await fx(`${e.n} em ${ob(S, t)}: ${e.t[0].toLowerCase() + e.t.slice(1)}`, { ...(pd != null ? {} : { dice: [r] }), j: e.id, b: t, slow: 1, by: pd ?? S.roller, lb: `O que acontece com ${ob(S, t)}?` });
        if (e.id === 'arrastado') p.skip = 1;
        if (e.id === 'sussurro') { if (p.pub) await damage(t, 1, 'cujo'); else { p.pub = 1; await fx(`O Cujo sussurra um segredo para a mesa: ${ob(S, t)} tem a intenção ${I[p.it].n}.`, { big: 1, cj: 1 }); } }
        if (e.id === 'fome') { p.hand.splice(0).forEach(bury); drawChar(t); }
        if (e.id === 'marcado') { await damage(t, 1, 'cujo'); if (!p.dead) p.mk = S.round + 1; } if (e.id === 'dilacerar') await damage(t, 2, 'cujo');
        if (e.id === 'escolha') { const o = others(S, t), x = await pick(t, 'escolha', 'Escolha Cruel: aponte alguém e cada um perde 1, ou perca 2 sozinho.', [...popt(o), { v: null, l: 'Perder 2 sozinho' }], {}); if (x == null) await damage(t, 2, 'cujo'); else { P(x).hate[t] += 2; await fx(`${p.n} aponta ${ob(S, x)}.`); await damage(t, 1, 'cujo'); if (!over()) await damage(x, 1, 'cujo'); } }
        if ((S.F.victims || []).length > v0 && !over()) { again = true; await fx('Frenesi! O Cujo joga de novo.', { big: 1 }); }
        if (!again && extra && !over()) { extra--; again = true; await fx('O Cujo ganhou a Noite da Sorte e ataca de novo.', { big: 1, cj: 1 }); }
        while (!again && marc.length && !over()) { const j = marc.shift(); if (!P(j).dead) { fix = j; again = true; } }
      }
    }

    // quem está com o dado aperta para rolar; os outros veem quem é
    const rolar = (i, title, o) => pick(i, 'rolar', title, [{ v: 1, l: 'Rolar o dado' }], { o });

    // Noite da Sorte: a cada 3 rodadas, todos os vivos e o Cujo rolam; o maior ganha
    async function luck() {
      if (CF) return noiteCaca();
      let l = [...order(S, S.start), 'cujo'];
      await Promise.all(order(S, S.start).map(j => pick(j, 'rolar', 'Noite da Sorte. Todos rolam um dado, até o Cujo. O maior ganha um prêmio. Se for o Cujo, ele ataca duas vezes.', [{ v: 1, l: 'Rolar o dado' }])));
      for (; ;) {
        const r = l.map(roll), mx = Math.max(...r), w = l.filter((_, k) => r[k] === mx), nm = w.map(j => j === 'cujo' ? 'o Cujo' : ob(S, j)).join(', ').replace(/, ([^,]*)$/, ' e $1');
        await fx(w.length > 1 ? `Noite da Sorte: empate com ${mx} entre ${nm}. Rolam de novo.` : `Noite da Sorte: ${nm} ganha com ${mx}!`, { dice: r, luck: l, win: w, slow: 1 });
        if (w.length > 1) { l = w; continue; }
        if (w[0] === 'cujo') { S.F.two = 1; await fx('O Cujo vai atacar duas vezes nesta rodada.', { big: 1, cj: 1 }); return; }
        const i = w[0], p = P(i), o = [{ v: 'moedas', l: '3 moedas' }, { v: 'vida', l: '1 vida' }]; if (S.shop.length) o.push({ v: 'loja', l: '1 carta da loja, de graça' });
        const x = await pick(i, 'sorte', 'Você ganhou a Noite da Sorte! Escolha o prêmio.', o);
        if (x === 'moedas') { p.coins += 3; sc(i, 3, 3); await fx(`${p.n} ganha 3 moedas.`, { a: i }); }
        if (x === 'vida') { p.hp++; await fx(`${p.n} ganha 1 vida.`, { heal: i, d: 1 }); await ciumes(i); }
        if (x === 'loja') { const u = await pick(i, 'premio', 'Levar qual carta?', S.shop.map(c => ({ v: c.u, l: C[c.id].n, card: c.id }))), k = S.shop.findIndex(c => c.u === u), c = S.shop.splice(k, 1)[0]; p.hand.push(c); await fx(`${p.n} leva ${C[c.id].n} de graça.`, { card: c.id, a: i }); }
        return;
      }
    }

    // ======== Caçadores e Feras ========
    async function lado(i, l, d) { // o pagamento de cada lado por causar dano
      const p = P(i); if (!d || p.dead || over()) return;
      if (l === 'c') { p.coins += d; sc(i, 3, d); await fx(`${p.n} ganha ${d} ${d > 1 ? 'moedas' : 'moeda'} de Caçador.`, { a: i, moeda: 1 }); }
      else if (!besta(S, i)) { p.hp++; await fx(`${p.n} ganha 1 vida de Fera.`, { heal: i, d: 1 }); await ciumes(i); }
    }
    async function junta(i, u, u2) {
      const a = take(i, c => c.u === u), b = take(i, c => c.u === u2), f = Math.max(a.f || 1, b.f || 1); a.k = b; delete b.f; if (a.id === 'carniceiro') a.f = f + 1; P(i).hand.push(a); mark('cb', i);
      await fx(a.id === b.id ? `${N(S, i)} combina dois: ${C[a.id].n}.` : `${N(S, i)} combina ${C[a.id].n} com ${C[b.id].n}.`, { card: a.id, cb: 1, a: i });
    }
    // escolhe alvos. cb: a carta está combinada
    let fundo = 0; // cópia de cópia de cópia: na terceira, para
    async function prepC(id, i, d, cb) { fundo++; try { return await prepD(id, i, d, cb); } finally { fundo--; } }
    async function prepD(id, i, d, cb) {
      const o = others(S, i), T = (l, title, x = {}) => pick(d, 'alvo', title, popt(l), { id, i, ...x }), tem = o.filter(j => P(j).hand.length);
      switch (id) {
        case 'necromante': {
          if (cb) { const t = await T(tem, 'Eliminar uma carta de quem?'); return { id, cb, t, u: await pick(d, 'elimina', `Qual carta de ${ob(S, t)} sai do jogo?`, p0(t), { i, t }) }; }
          return { ...(await prepC(effGrave(S), i, d)), via: 'necromante' }; }
        case 'metamorfo': {
          if (!tem.length) return { id: null }; const t = await pick(d, 'espiar', 'Copiar uma carta de quem?', popt(tem), { id, i });
          const l = P(t).hand.filter(c => c.id !== 'metamorfo' && !(fundo > 2 && ['necromante', 'sacerdote'].includes(c.id)) && !(c.id === 'necromante' && !cb && effGrave(S) === 'metamorfo') && usaC(S, i, c.id, 0, cb && c.id === 'coveiro')); if (!l.length) return { id: null };
          const u = await pick(d, 'copia', `A mão de ${ob(S, t)}. ${cb ? 'Escolha uma. Você copia o poder combinado dela.' : 'Copiar qual?'}`, l.map(c => ({ v: c.u, l: C[c.id].n, card: c.id, ...(c.id === 'carniceiro' ? { f: (c.f || 1) + (cb ? 1 : 0) } : {}), ...(cb && !C[c.id].c && c.id !== 'mercenario' ? { cb: 1 } : {}) })), { i }), c = l.find(c => c.u === u); return { ...(await prepC(c.id, i, d, cb && !C[c.id].c)), via: 'metamorfo', f: (c.f || 1) }; }
        case 'carniceiro': return { id, cb, t: await T(alvos(S, i), 'Cortar quem?') };
        case 'mercenario': { const t = await T(alvos(S, i), 'Contrato contra quem?'), m = Math.min(3, P(i).coins); return { id, cb, t, k: await pick(d, 'quanto', `Pagar quantas moedas para ferir ${ob(S, t)}? Cada uma causa 1 de dano.`, Array.from({ length: m }, (_, k) => ({ v: k + 1, l: `${k + 1} ${k ? 'moedas' : 'moeda'}` })), { i, t }) }; }
        case 'quimera': {
          const l = alvos(S, i).filter(j => j !== 'cujo'), m = l.length ? await pick(d, 'quimera', 'Quimera: atacar ou defender?', [{ v: 'atacar', l: 'Atacar 2 jogadores' }, { v: 'defender', l: 'Rolar o bloqueio' }], { i }) : 'defender'; if (m === 'defender') return { id, cb, m };
          const t = await T(l, 'Quem a Quimera ataca? Escolha o primeiro.'), l2 = l.filter(j => j !== t); return { id, cb, m, t, t2: l2.length ? await pick(d, 'alvo2', 'E quem mais ela ataca?', popt(l2), { id, i, t }) : undefined }; }
        case 'basilisco': return { id, cb, t: await T(o.filter(j => j !== P(i).ol), cb ? 'Quem perde o próximo turno e 2 vidas?' : 'Quem perde o próximo turno?') };
        case 'papao': return { id, cb, t: await T(alvos(S, i), `Causar ${cb ? 3 : 2} de dano em quem?`, { n: cb ? 3 : 2 }) };
        case 'sacerdote': {
          const a = alive(S), l = a.filter(j => efs(S, j).length), cura = () => T(a, 'Curar quem?'), exo = async () => { const x = await pick(d, 'exoalvo', 'Exorcismo: tirar efeito de quem?', popt(l), { i }); return { x, ef: cb ? efs(S, x) : [await pick(d, 'exo', `Tirar qual efeito de ${ob(S, x)}?`, efs(S, x).map(v => ({ v, l: EF[v] })), { i, x })] }; };
          if (cb) { const t = await cura(); return { id, cb, t, ...(l.length ? await exo() : {}) }; }
          if (l.length && await pick(d, 'sacer', 'Bênção ou Exorcismo?', [{ v: 'bencao', l: 'Bênção: curar 1 vida' }, { v: 'exo', l: 'Exorcismo: tirar 1 efeito' }], { i }) === 'exo') return { id, ...(await exo()) };
          return { id, t: await cura() };
        }
        case 'gananciaX': { const t = await pick(d, 'ganancia', 'Ganância: o que você quer?', [{ v: null, l: 'Puxar 2 personagens' }, ...popt(tem).map(x => ({ ...x, l: 'Roubar de ' + x.l }))], { i }); return { id, t, u: t == null ? null : await pick(d, 'rouba', `As mãos estão abertas. Roubar qual carta de ${ob(S, t)}?`, p0(t), { i, t }) }; }
        case 'coveiro': { if (!cb) return { id, t: 'cujo', u: await pick(d, 'entrega', 'Entregar qual carta para o Cujo?', p0(i), { i }) }; const r = await pick(d, 'podercujo', 'Qual poder do Cujo você quer usar?', OPD, { i }); return { id, cb, t: 'cujo', r }; }
        case 'cupido': { if (!cb) break; const e = await prep(id, i, d), l = [e.t, e.t2].filter(j => j !== i && alvos(S, i).includes(j)); return { ...e, cb, x: l.length ? await pick(d, 'alvo', 'Causar 1 de dano em qual dos dois?', popt(l), { id: 'flecha', i }) : null }; }
        case 'noiva': if (!cb) break; return { id, cb, t: await T(o, 'Curar 2 vidas de quem? O próximo dano em você vai para essa pessoa.') };
        case 'poltergeist': if (!cb) break; { const t = await T(tem, 'Quem vai mostrar a mão? Você pega 1 carta.'); return { id, cb, t }; }
        case 'cabeca': return { id, t: await T(o, 'Pôr a cabeça de quem a prêmio?') };
        case 'isca': return { id, t: await T(o, 'Todo ataque vai ter que ser em quem?') };
        case 'arena': { const t = await T(alive(S).filter(j => P(j).hp > 2), 'Quem entra na Arena? Escolha o primeiro.'); return { id, t, t2: await pick(d, 'alvo2', `E quem enfrenta ${ob(S, t)}?`, popt(others(S, t).filter(j => P(j).hp > 2)), { id, i, t }) }; }
      }
      return { ...(await prep(id, i, d)), cb };
    }
    // executa e paga o lado da carta que causou o dano
    async function applyC(ev, i, d) {
      if (!ev.id || over() || P(i).dead) return; const a = dg; dg = { i, n: 0 }; await fazC(ev, i, d); const k = dg.n; dg = a; const l = CB[ev.id];
      if (CF && k && l && !(ev.id === 'mercenario') && !['mago', 'necromante', 'sacerdote', 'metamorfo'].includes(ev.id)) await lado(i, l.l, k);
    }
    async function fazC(ev, i, d) {
      const p = P(i), { id, t, t2, cb } = ev, fere = async (t, n, o) => { if (t === 'cujo') { const a = S.cujo; await hitCujo(i, n, o); return a - Math.max(0, S.cujo); } S.F.hit = 1; return damage(t, n, i); };
      switch (id) {
        case 'carniceiro': await fere(t, (ev.f || 1) + pay(p)); break;
        case 'mercenario': { const k = Math.min(ev.k, p.coins); if (!k) break; p.coins -= k; sc(i, 2, k); await fx(`${p.n} paga ${k} ${k > 1 ? 'moedas' : 'moeda'}.`); await fere(t, k + pay(p), { gratis: 1 }); break; }
        case 'quimera': {
          if (ev.m === 'defender') { await rolar(i, 'Quimera. O dado diz quanto dano ela bloqueia, até quebrar.', 'rola o bloqueio da Quimera'); const n = roll(); p.bq = { n, m: cb ? 1 : 0 }; await fx(`A Quimera de ${ob(S, i)} bloqueia até ${n} de dano${cb ? ', e morde quem atacar' : ''}.`, { dice: [n], by: i, lb: 'Quanto a Quimera bloqueia?' }); break; }
          const n = 1 + pay(p); for (const j of [t, t2]) if (j != null && !P(j).dead && !over() && !p.dead) await fere(j, n); break; }
        case 'basilisco': if (P(t).dead) break; if (await blocked(t, i)) break; P(t).skip = 1; p.ol = t; P(t).hate[i] += 1; await fx(`${N(S, t)} virou pedra e perde o próximo turno.`); if (cb) { await fere(t, 1 + pay(p)); if (!P(t).dead && !p.dead && P(t).coins) { P(t).coins--; p.coins++; } } break;
        case 'vampiro': { let n = await fere(t, (cb ? 2 : 1) + pay(p)); if (cb && n) n = 1; if (n && !p.dead && !over() && !besta(S, i)) { p.hp += n; await fx(`${p.n} ganha ${n} ${n > 1 ? 'vidas' : 'vida'}.`, { heal: i, d: n }); await ciumes(i); } break; }
        case 'papao': await fere(t, 2 + pay(p)); if (!cb && !over()) await lose(i, 1, i); break;
        case 'dragao': S.F.hit = 1; for (const j of order(S, i + 1)) if (j !== i && !over()) await damage(j, cb ? 2 : 1, i); if (!over()) await hitCujo(i, cb ? 2 : 1); break;
        case 'duende': { const q = cb ? 2 : 1, l = []; let tot = 0; for (const j of order(S, i + 1)) if (j !== i && P(j).coins && !await blocked(j, i)) { const k = Math.min(q, P(j).coins); P(j).coins -= k; tot += k; P(j).hate[i] += .6 * k; l.push(j); } p.coins += tot; sc(i, 3, tot); await fx(tot ? `${p.n} pega ${tot} ${tot > 1 ? 'moedas' : 'moeda'} dos outros.` : `${p.n} não consegue pegar nenhuma moeda.`, { a: i, take: l }); break; }
        case 'bruxa': await apply(ev, i, d); if (cb && P(t).cu) P(t).cb = i; break;
        case 'necromante': { const h = P(t).hand, k = h.findIndex(c => c.u === ev.u); if (k < 0 || await blocked(t, i)) break; const c = h.splice(k, 1)[0]; S.out = (S.out || 0) + (c.k ? 2 : 1); P(t).hate[i] += 1.5; await fx(`${C[c.id].n} de ${ob(S, t)} sai do jogo${c.k ? ', com a combinada' : ''}.`, { card: c.id, b: t }); break; }
        case 'sacerdote': {
          if (t != null && !P(t).dead) { const n = cb ? 2 : 1; P(t).hp += n; if (t !== i) P(t).hate[i] = Math.max(0, P(t).hate[i] - 2); await fx(`${N(S, t)} ganha ${n} ${n > 1 ? 'vidas' : 'vida'}.`, { heal: t, d: n }); await ciumes(t); }
          if (ev.x != null) { S.exo = (S.exo || 0) + 1; for (const e of ev.ef) tira(S, ev.x, e); await fx(`Exorcismo em ${ob(S, ev.x)}: sai ${ev.ef.map(e => EF[e]).join(', ')}.`, { card: 'sacerdote', b: ev.x }); } break; }
        case 'mago': {
          if (cb) { const l = LC.filter(x => x !== 'dragao' && x !== 'mago' && S.deck.filter(c => c.id === x).length > 1); if (!l.length) { await fx(`${p.n} abre o baralho, mas não acha nenhum par.`); break; }
            const id2 = await pick(d, 'magoc', 'O baralho está aberto. Pegar qual já combinada? Só dá para usar na próxima rodada.', l.map(v => ({ v, l: C[v].n, card: v, cb: 1 })), { i }), tk = () => S.deck.splice(S.deck.findIndex(c => c.id === id2), 1)[0], a = tk(); a.k = tk(); if (id2 === 'carniceiro') a.f = 2; a.tr = S.round; p.hand.push(a); shuf(S.deck); await fx(`${p.n} abre o baralho e pega 1 carta combinada.`, { a: i }); break; }
          const c = []; for (let k = 0; k < 3; k++) { repor(); if (S.deck.length) c.push(S.deck.pop()); }
          for (let v = 0; v < (cb ? 2 : 1) && c.length && !over() && !p.dead; v++) {
            const u = await pick(d, 'mago', v ? 'Usar qual como segunda?' : `Usar qual agora?${c.some(x => !usable(S, i, x.id)) ? ' A que não der para usar vai para a mão.' : ''}`, c.map(x => ({ v: x.u, l: C[x.id].n, card: x.id })), { i }), y = c.splice(c.findIndex(x => x.u === u), 1)[0], e = usable(S, i, y.id) ? await prepC(y.id, i, d) : { id: null };
            if (!e.id) { p.hand.push(y); await fx(`${p.n} guarda a carta que o Mago mostrou.`, { a: i }); continue; }
            await fx(`${p.n} usa ${descC(e)} pelo Mago.`, { card: e.id, a: i, b: e.t }); await applyC(e, i, d); (y.id === 'dragao' ? devolve : bury)(y);
          } S.deck.unshift(...c); break; }
        case 'gananciaX': if (t == null) { drawChar(i, 2); await fx(`${p.n} puxa 2 personagens.`); } else { const k = P(t).hand.findIndex(c => c.u === ev.u); if (k < 0) break; const c = P(t).hand.splice(k, 1)[0]; if (!c.k) delete c.f; p.hand.push(c); P(t).hate[i] += 1.2; await fx(`${p.n} rouba ${C[c.id].n} de ${ob(S, t)}.`, { card: c.id, a: i, b: t }); } break;
        case 'cabeca': if (P(t).dead) break; P(t).cp = (P(t).cp || 0) + 1; await fx(`A cabeça de ${ob(S, t)} vale ${5 * P(t).cp} moedas para quem matar.`); break;
        case 'sanguebesta': p.sb = 1; await fx(`${p.n} vira Besta até o próximo turno.`, { besta: i }); break;
        case 'torniquete': p.tq = 1; await fx(`${p.n} aperta o Torniquete: nesta rodada, não morre fácil.`); break;
        case 'banho': for (const j of order(S, i + 1)) if (!over()) await lose(j, 1, j === i ? null : i); break;
        case 'isca': S.is = { by: i, t }; await fx(`Até o próximo turno de ${ob(S, i)}, todo ataque tem que ser em ${ob(S, t)}.`, { b: t }); break;
        case 'arena': {
          if (P(t).dead || P(t2).dead) break; for (const j of [t, t2]) await rolar(j, `Arena contra ${ob(S, j === t ? t2 : t)}. O menor perde 1 vida, até alguém virar Besta ou morrer.`, 'rola o dado da Arena');
          for (let g = 0; g < 40 && !over(); g++) { const a = roll(), b = roll(), e = a === b, w = a > b ? t : t2, l = a > b ? t2 : t; await fx(`Arena: ${N(S, t)} tira ${a}, ${ob(S, t2)} tira ${b}${e ? '. Empate, de novo' : ''}.`, { dice: [a, b], luck: [t, t2], win: e ? [t, t2] : [w], lh: 'Arena' }); if (e) continue; const antes = P(l).hp; await lose(l, 1, w); if (P(t).dead || P(t2).dead || P(l).hp === antes || P(t).hp <= 2 || P(t2).hp <= 2) break; }
          break; }
        case 'zumbi': S.F.hit = 1; await damage(t, 1 + pay(p), i, false, cb ? 2 : 1); break;
        case 'abandonada': { const raiva = t !== 'cujo' && ((p.dn || {})[t] ?? -1) >= (p.l0 || 0); if (raiva) await fx(`${p.n} não esqueceu o que ${ob(S, t)} fez.`); await fere(t, (raiva ? 2 : 1) * (cb ? 2 : 1) + pay(p)); break; }
        case 'cupido': await apply(ev, i, d); if (cb && ev.x != null && !P(ev.x).dead) await fere(ev.x, 1 + pay(p)); break;
        case 'noiva': if (cb && !P(t).dead) P(t).hp++; await apply(ev, i, d); if (cb && !P(t).dead) { p.nv = t; await fx(`O próximo dano em ${ob(S, i)} vai para ${ob(S, t)}.`, { b: t }); } break;
        case 'coveiro': { if (!cb) { await apply(ev, i, d); break; } const m0 = S.mortes || 0, k0 = p.kills; await apply(ev, i, d); if (p.kills > k0 && !p.dead) { p.coins += 2; S.cvk = (S.cvk || 0) + 1; sc(i, 3, 2); await fx(`${p.n} matou com o poder do Cujo e ganha mais 2 moedas.`, { a: i }); } break; }
        case 'poltergeist': {
          if (!cb) { await apply(ev, i, d); break; } if (P(t).dead) break; const bl = await blocked(t, i);
          if (!bl && P(t).hand.length) { P(t).hate[i] += 1.2; await fx(`${N(S, t)} mostra a mão para a mesa.`, { mao: P(t).hand.map(c => c.id), b: t, slow: 1 }); const u = await pick(d, 'rouba', `Pegar qual carta de ${ob(S, t)}?`, p0(t), { i, t }), c = take(t, c => c.u === u); if (c) { if (!c.k) delete c.f; p.hand.push(c); await fx(`${p.n} pega ${C[c.id].n} de ${ob(S, t)}.`, { card: c.id, a: i, b: t }); } }
          const l = others(S, i).filter(j => P(j).coins && !(bl && j === t)); if (!l.length) { await fx(`${p.n} não acha moedas para pegar.`); break; }
          const m = await pick(d, 'alvo', 'Pegar 3 moedas de quem?', popt(l), { id: 'assombro', i }); if (await blocked(m, i)) break; const k = Math.min(2, P(m).coins); P(m).coins -= k; p.coins += k; sc(i, 3, k); P(m).hate[i] += 1; await fx(`${p.n} pega ${k} ${k > 1 ? 'moedas' : 'moeda'} de ${ob(S, m)}.`, { a: i, take: [m] }); break; }
        default: await apply(ev, i, d);
      }
    }
    const fora = () => { const k = S.grave.findIndex(c => c.id === 'dragao'); if (k >= 0) { S.grave.splice(k, 1); S.out = (S.out || 0) + 1; } };
    const descC = ev => (ev.id === 'quimera' ? `Quimera${ev.t != null ? ` em ${ob(S, ev.t)}${ev.t2 != null ? ` e ${ob(S, ev.t2)}` : ''}` : ' para se defender'}` : desc(ev)) + (ev.cb && CB[ev.id] ? ', combinada' : '');
    async function useCF(i, u, d) {
      const p = P(i), c = take(i, c => c.u === u), id = c.id, sp = C[id].c, cb = !!c.k; S.F.used = 1; if (!sp) mark('ab', i); const ev = await prepC(id, i, d, cb); if (id === 'carniceiro') ev.f = c.f || 1; if (ev.via === 'metamorfo' && ev.cb && ev.id === 'carniceiro') ev.f++;
      if (!ev.id) { await fx(`${p.n} usa o Metamorfo, mas não acha nada para copiar.`, { card: id, a: i }); bury(c); return; }
      await fx(ev.via === 'sacerdote' ? `${p.n} usa a Penitência e repete ${descC(ev)}.` : ev.via ? `${p.n} usa ${C[id].n} como ${descC(ev)}.` : `${p.n} usa ${descC(ev)}.`, { card: ev.id, a: i, b: ev.t, cb: ev.cb && CB[ev.id] ? 1 : 0 });
      const x = !sp && await cursed(i, C[ev.id].n); if (!x) { (S.F.cards = S.F.cards || []).push({ by: i, id: ev.id }); await applyC(ev, i, d); }
      if (id === 'carniceiro' && !p.dead) { if (!x) { c.f = (c.f || 1) + 1; } p.hand.push(c); if (!over() && !x) await fx(`O Carniceiro de ${ob(S, i)} agora causa ${c.f}.`); return; } // não é descartado
      (id === 'dragao' ? devolve : bury)(c); if (0 && ev.via === 'necromante' && ev.id === 'dragao') fora();
      S.usos = S.usos || {}; S.usos[id + (cb ? '+' : '')] = (S.usos[id + (cb ? '+' : '')] || 0) + 1; return;
    }
    // o segundo dado do Cujo, em alguém já escolhido. devolve se matou
    async function golpe(t, quem) {
      await rolar(quem, `Você rola pelo Cujo. O que acontece com ${ob(S, t)}? Quanto maior, pior.`, `rola o dado do Cujo: o que acontece com ${ob(S, t)}?`); const r = roll(), e = JF[r], p = P(t), v0 = (S.F.victims || []).length;
      await fx(`${e.n} em ${ob(S, t)}: ${e.t[0].toLowerCase() + e.t.slice(1)}`, { dice: [r], j: e.id, b: t, slow: 1, by: quem, lb: `O que acontece com ${ob(S, t)}?` });
      if (r === 1) { await damage(t, 1, 'cujo'); if (!p.dead) p.mk = S.round + 1; }
      if (r === 2) { const q = order(S, t + 1).find(j => j !== t); for (let k = 0; k < 2 && p.hand.length && q != null; k++) { const u = await pick(q, 'devora', `Devorar: escolha a ${k ? 'segunda' : 'primeira'} carta que ${ob(S, t)} perde.`, p0(t), { t }), c = take(t, c => c.u === u); if (c) { bury(c); await fx(`${N(S, t)} perde ${C[c.id].n}.`); } } }
      if (r === 3) await damage(t, 2, 'cujo'); if (r === 6) await damage(t, 3, 'cujo');
      if (r === 4) for (const j of order(S, t)) if (!over()) await damage(j, 1, 'cujo');
      if (r === 5) { const x = await pick(t, 'escolha', 'Escolha Cruel: aponte alguém e cada um perde 2, ou perca 3 sozinho.', [...popt(others(S, t)), { v: null, l: 'Perder 3 sozinho' }], {}); if (x == null) await damage(t, 3, 'cujo'); else { P(x).hate[t] += 2; await fx(`${p.n} aponta ${ob(S, x)}.`); await damage(t, 2, 'cujo'); if (!over()) await damage(x, 2, 'cujo'); } }
      return (S.F.victims || []).length > v0;
    }
    const rolador = () => { while (P(S.roller).dead) S.roller = (S.roller + 1) % S.n; return S.roller; };
    async function atacaCF() {
      let marcas = S.p.map((_, j) => j).filter(j => P(j).mk === S.round);
      for (let again = true, g = 0; again && !over() && g < 9 && !S.F.cdead; g++) {
        const a = alive(S), mk = S.mask != null && !P(S.mask).dead, dm = !mk && S.dom != null && !P(S.dom).dead, qm = mk ? S.mask : S.dom; let t; rolador();
        if (mk || dm) { t = await pick(qm, 'mascara', mk ? 'Máscara do Cujo: quem ele ataca?' : 'Você domou o Cujo. Quem ele ataca?', popt(a), mk ? {} : { dm: 1 }); await fx(`${N(S, qm)} aponta ${ob(S, t)} para o Cujo.`, mk ? { card: 'mascara' } : { big: 1, cj: 1 }); if (dm) S.dom = null; }
        else { await rolar(S.roller, 'Você rola pelo Cujo. Primeiro dado: quem ele ataca? O número conta os vivos a partir da sua esquerda.', 'rola o dado do Cujo: quem ele ataca?'); const r = roll(), l = order(S, S.roller + 1); t = l[(r - 1) % l.length]; await fx(`O Cujo age. ${N(S, S.roller)} tira ${r}: o alvo é ${ob(S, t)}.`, { dice: [r], cujo: 1, b: t, by: S.roller, lb: 'Quem o Cujo ataca?', count: Array.from({ length: r }, (_, k) => l[k % l.length]) }); }
        S.mask = null; again = await golpe(t, S.roller); if (again && !over()) await fx('Frenesi! O Cujo joga de novo.', { big: 1, cj: 1 });
      }
      for (const j of marcas) if (!P(j).dead && !over() && !S.F.cdead) { P(j).mk = 0; await fx(`${N(S, j)} está marcado. O Cujo volta para terminar.`, { big: 1, cj: 1, b: j }); if (await golpe(j, rolador()) && !over()) { await fx('Frenesi! O Cujo joga de novo.', { big: 1, cj: 1 }); marcas = []; await atacaCF(); return; } }
    }
    async function noiteCaca() {
      const l0 = [...order(S, S.start), 'cujo'], nm = j => j === 'cujo' ? 'o Cujo' : ob(S, j); let l = l0, r0 = null, w;
      await Promise.all(order(S, S.start).map(j => pick(j, 'rolar', 'Noite da Caça. Todos rolam um dado, até o Cujo. O maior ganha um prêmio, e o menor perde 1 vida.', [{ v: 1, l: 'Rolar o dado' }])));
      for (; ;) { const r = l.map(roll), mx = Math.max(...r); r0 = r0 || r; w = l.filter((_, k) => r[k] === mx); await fx(w.length > 1 ? `Noite da Caça: empate com ${mx}. Rolam de novo.` : `Noite da Caça: ${nm(w[0])} ganha com ${mx}!`, { dice: r, luck: l, win: w, slow: 1, lh: 'Noite da Caça' }); if (w.length === 1) break; l = w; }
      w = w[0]; const mn = Math.min(...r0.filter((_, k) => l0[k] !== w)), m = any(l0.filter((j, k) => j !== w && r0[k] === mn));
      if (m === 'cujo') { if (!S.F.cdead) { S.cujo--; await fx('O menor dado foi do Cujo: ele perde 1 vida.', { hurt: 'cujo', d: 1 }); if (S.cujo <= 0) { S.F.cdead = 1; S.ck = 1; await fx('O Cujo caiu na própria caçada!', { big: 1 }); } } } else { await fx(`${N(S, m)} tirou o menor dado.`); await lose(m, 1, null); }
      if (over()) return;
      if (w === 'cujo') {
        if (S.F.cdead) return; await fx('A caçada é do Cujo. Ele passa de um em um.', { big: 1, cj: 1 }); let matou = false;
        for (const j of order(S, S.start)) { if (over() || S.F.cdead) return; if (P(j).dead) continue; if (!P(j).pub) { P(j).pub = 1; await fx(`${N(S, j)} revela a intenção: ${I[P(j).it].n}.`, { a: j, big: 1 }); } if (await golpe(j, j)) matou = true; }
        if (matou && !over()) { await fx('O Cujo sentiu o gosto de sangue e ataca mais uma vez.', { big: 1, cj: 1 }); await atacaCF(); } return;
      }
      if (P(w).dead) return; const p = P(w), pr = paresBaralho(w), o = [{ v: 'dano', l: 'Causar 2 de dano' }, { v: 'vida', l: '2 vidas' }, { v: 'moedas', l: '5 moedas' }]; if (pr.length) o.push({ v: 'par', l: 'Achar o par de uma carta' });
      const x = await pick(w, 'caca', 'Você ganhou a Noite da Caça! Escolha o prêmio.', o);
      if (x === 'moedas') { p.coins += 5; sc(w, 3, 5); await fx(`${p.n} ganha 5 moedas.`, { a: w }); }
      if (x === 'vida') { p.hp += 2; await fx(`${p.n} ganha 2 vidas.`, { heal: w, d: 2 }); await ciumes(w); }
      if (x === 'dano') { const t = await pick(w, 'alvo', 'Causar 2 de dano em quem?', popt(others(S, w)), { id: 'caca', i: w }); await fx(`${p.n} caça ${ob(S, t)}.`, { a: w, b: t, atk: 1 }); await damage(t, 2, w); }
      if (x === 'par') { const u = await pick(w, 'premio', 'Combinar qual carta com o par do baralho?', pr.map(c => ({ v: c.u, l: C[c.id].n, card: c.id })), { i: w }), c = p.hand.find(c => c.u === u), k = S.deck.findIndex(b => combina(c, b)), b = S.deck.splice(k, 1)[0]; p.hand.push(b); shuf(S.deck); const [a1, b1] = b.id === 'dragao' ? [b, c] : [c, b]; await junta(w, a1.u, b1.u); }
    }
    const combina = (a, b) => a.id === b.id || a.id === 'dragao' && CB[b.id].l === 'f' || b.id === 'dragao' && CB[a.id].l === 'f', paresBaralho = i => P(i).hand.filter(c => !C[c.id].c && !c.k && S.deck.some(b => combina(c, b)));

    // passou do limite por efeito de carta: escolhe o que descartar
    async function excesso() { for (const j of order(S, S.start)) while (!over() && !P(j).dead && P(j).hand.length > MAO) { const u = await pick(j, 'descarta', `Sua mão passou de ${MAO} cartas. Descarte 1.`, p0(j), { i: j }), c = take(j, c => c.u === u) || take(j, () => true); bury(c); await fx(`${N(S, j)} passou de ${MAO} cartas e descarta ${C[c.id].n}.`, { card: c.id, a: j }); } }
    // ---- fases
    await excesso(); if (S.end) return;
    if (S.ph === 'obj') {
      S.F = {}; if (S.cujo <= 0) { S.bat = {}; S.cujo = S.cujoMax; await fx('O Cujo voltou com a vida cheia.'); }
      S.p.forEach(p => { p.gp = 0; }); S.fz = []; if (CF) { S.F.a0 = alive(S).length; S.cbe = S.cujo <= 2 ? 1 : 0; } S.obj = S.seals.length < META(S) && S.odeck.pop() || null; S.ph = 'gho'; S.p.forEach(p => { if (p.dead) S.fr = (S.fr || 0) + 1; }); S.i = 0; while (S.p[S.start].dead) S.start = (S.start + 1) % S.n;
      let nw = ''; if (S.round > 1 && S.sdeck.length) { const c = S.sdeck.pop(); S.shop.push(c); nw = ` Nova carta na loja: ${C[c.id].n}.`; } // a cada rodada entra uma especial
      // com 3 selos não abre objetivo: só falta o sangue
      if (S.obj) await fx(`Rodada ${S.round}. Objetivo: ${O[S.obj].n}.${nw}`, { obj: S.obj, slow: 1 }); else await fx(S.fallen || S.p.some(p => p.dead) ? `Rodada ${S.round}, a última! No fim dela, o Ritual decide quem vence.${nw}` : `Rodada ${S.round}. Os ${META(S)} selos estão prontos, falta uma morte.${nw}`, { slow: 1, big: 1 }); if (S.obj === 'presa') { const l = alive(S), t = any(l); S.F.presa = t; await fx(`O sorteio aponta ${ob(S, t)}: é a presa desta rodada.`, { big: 1, b: t }); }
      for (let j = 0; j < S.n; j++) { P(j).coins++; if (!P(j).dead) sc(j, 3, 1); } await fx(S.p.some(p => p.dead) ? 'Todos ganham 1 moeda, até os fantasmas.' : 'Todos ganham 1 moeda.', { todos: 1 });
      if (S.round % 3 === 0) { S.F.nt = 1; await fx(CF ? 'A Noite da Caça chegou.' : 'A Noite da Sorte chegou.', { noite: 1 }); await luck(); S.F.nt = 0; } S.F.gan = 0; return;
    }
    if (S.ph === 'gho') { // fantasmas: na ordem em que morreram, um por vez
      const g = S.F.gh = S.F.gh || [], i = S.p.map((_, j) => j).filter(j => P(j).dead && !g.includes(j)).sort((a, b) => (P(a).dt || 0) - (P(b).dt || 0))[0]; if (i == null) { S.ph = 'turn'; return; } g.push(i);
      const t = await pick(i, 'fantasma', 'Você é um fantasma. Escolha um vivo para visitar e role o dado: ímpar protege, par rouba 1 carta. Com 2 cartas ou 4 moedas, você pode voltar à vida.', popt(alive(S)), {}); await rolar(i, `Visita a ${ob(S, t)}. Ímpar: o próximo dano nesta rodada é 1 menor. Par: você rouba 1 carta, no azar.`, `é um fantasma e visita ${ob(S, t)}`);
      const r = roll(), h = P(t).hand, x = { dice: [r], by: i, b: t, lb: `Fantasma visita ${ob(S, t)}` };
      if (r % 2 === 1) { P(t).gp = (P(t).gp || 0) + 1; await fx(`${N(S, i)} protege ${ob(S, t)}: o próximo dano desta rodada é 1 menor.`, x); }
      else if (h.length) { const c = h.splice(ri(h.length), 1)[0], l = P(i).al = P(i).al || []; l.push(c); P(t).hate[i] += .5; await fx(`${N(S, i)} assombra ${ob(S, t)} e rouba ⟦${c.id}|${i}|${t}⟧. ${l.length < ALMA ? `Tem ${l.length} de ${ALMA} para voltar à vida.` : 'Já pode voltar à vida!'}`, x); } else await fx(`${N(S, i)} assombra ${ob(S, t)}, que não tem cartas.`, x);
      const p = P(i), al = p.al || [], v2 = al.length >= 2, v4 = p.coins >= 4;
      if ((v2 || v4) && await pick(i, 'reviver', v2 ? 'Você tem 2 cartas. Voltar à vida com 1 vida e 1 delas?' : 'Pagar 4 moedas para voltar com 1 vida e 1 carta?', [{ v: 1, l: 'Voltar à vida' }, { v: 0, l: 'Ficar morto' }], {})) { S.rv = S.rv || [0, 0]; S.rv[v2 ? 0 : 1]++; p.dead = false; p.hp = 1; p.hate.fill(0); p.vi = null; if (!v2) p.coins -= 4; if (al.length) { const u = al.length > 1 ? await pick(i, 'desenterra', 'Ficar com qual carta? A outra vai para o cemitério.', al.map(c => ({ v: c.u, l: C[c.id].n, card: c.id, ...(c.k ? { cb: 1 } : {}) })), { i }) : al[0].u, m = al.splice(al.findIndex(c => c.u === u), 1)[0]; p.hand.push(m); al.splice(0).forEach(bury); } else drawChar(i); await fx(`${p.n} volta à vida com 1 vida e 1 carta!`, { heal: i, d: 1, big: 1 }); await ciumes(i); }
      return;
    }
    async function fimTurno(i) { // vírus: perde 1 e rola, par cura
      const p = P(i), v = p.vi; if (p.dead || !v) return; const q = P(v.by); await fx(`O vírus ataca ${ob(S, i)}.`, { card: 'zumbi', b: i }); const vd = await lose(i, 1, v.by === i || q.dead ? null : v.by); S.vt = (S.vt || 0) + vd; if (over()) return; if (v.cb && vd && v.by !== i && !q.dead) { q.hp += vd; await fx(`${N(S, v.by)} ganha a vida que o vírus tirou.`, { heal: v.by, d: vd }); await ciumes(v.by); }
      if (p.dead) { S.vm = (S.vm || 0) + 1; return; } await rolar(i, 'Vírus: role para tentar se curar. Par cura, ímpar continua.', 'rola contra o vírus: par cura'); const r = roll(); if (r % 2 === 0) p.vi = null; await fx(r % 2 ? `${N(S, i)} continua com o vírus.` : `${N(S, i)} se curou do vírus.`, { dice: [r], by: i, b: i, lb: 'Vírus: par cura' }); }
    if (S.ph === 'turn') {
      if (S.ult != null && (S.i >= S.n || (S.start + S.i) % S.n !== S.ult)) { const u = S.ult; S.ult = null; await fimTurno(u); if (over()) return; }
      let fz = null; while (CF && (S.fz || []).length) { const j = S.fz.shift(); if (!P(j).dead) { fz = j; break; } } // Frenesi: quem matou joga de novo, na hora
      if (S.i >= S.n && fz == null) { S.ph = 'cujo'; return; }
      const i = fz ?? (S.start + S.i) % S.n, p = P(i), denovo = () => { if (fz != null) S.fz.unshift(i); else S.i--; }; if (fz == null) S.i++; if (CF) { S.vez = i; S.fzn = fz != null ? 1 : 0; if (fz != null && S.fzu !== S.log.length) await fx(`Frenesi! ${N(S, i)} joga de novo.`, { turn: i, big: 1 }); S.fzu = null; }
      if (fz == null && S.tn !== S.round * 10 + i) { S.tn = S.round * 10 + i; S.tc = (S.tc || 0) + 1; p.l0 = p.l1 || 0; p.l1 = S.tc; p.ci = 0; if (S.li && S.li.by === i) S.li = null; S.p.forEach(q => { if (q.nb) q.nb = q.nb.filter(j => j !== i); if (q.fa) q.fa = q.fa.filter(j => j !== i); if (q.fd) q.fd = q.fd.filter(x => x.by !== i); }); p.nv = null; p.ent = p.en || 0; p.en = 0; p.sb = 0; if (S.is && S.is.by === i) S.is = null;
 }
      if (p.dead) return; S.ult = i;
      if (p.skip && fz == null) { p.skip = 0; await fx(`${p.n} foi arrastado e perde o turno.`, { turn: i }); return; }
      let d = i; if (p.hij != null && fz == null) { if (!P(p.hij).dead) d = p.hij; p.hij = null; }
      const a = await ask(d, { t: 'action', as: i, legal: legal(i).filter(x => d === i || x.k !== 'buy' && x.k !== 'grav' && x.k !== 'draw' && x.k !== 'comb' && (x.k !== 'use' || !C[x.id].c)) });
      if (d !== i) await fx(`${N(S, d)} decide por ${ob(S, i)}.`, { turn: i });
      if (a.k === 'comb') { await junta(i, a.u, a.u2); denovo(); if (fz != null) S.fzu = S.log.length; return; }
      if (a.k === 'atk' && CF) { // ataque comum: você escolhe receber como Caçador ou como Fera
        const n = 1 + pay(p); dg = { i, n: 0 }; await fx(`${p.n} ataca ${ob(S, a.t)}.`, { a: i, b: a.t, atk: 1 }); if (a.t === 'cujo') await hitCujo(i, n); else { S.F.hit = 1; await damage(a.t, n, i); } const k = dg.n; dg = null;
        if (k && !p.dead && !over()) { const v = besta(S, i) ? 'moeda' : await pick(i, 'paga', `Você causou ${k} de dano. Receber como Caçador ou como Fera?`, [{ v: 'moeda', l: `${k} ${k > 1 ? 'moedas' : 'moeda'}` }, { v: 'vida', l: '1 vida' }], { k }); await lado(i, v === 'vida' ? 'f' : 'c', k); }
      } else if (a.k === 'atk') { const n = 1 + pay(p); await fx(`${p.n} ataca ${ob(S, a.t)}.`, { a: i, b: a.t, atk: 1 }); if (a.t === 'cujo') await hitCujo(i, n); else { S.F.hit = 1; await damage(a.t, n, i); } }
      if (a.k === 'coin') { const k = CF && p.hand.some(c => c.id === 'mercenario' && c.k) ? 4 : 2; p.coins += k; sc(i, 3, k); await fx(`${p.n} junta ${k} moedas.`, { a: i }); }
      if (a.k === 'grav') { p.dr = S.round; p.coins--; sc(i, 2, 1); S.gv = (S.gv || 0) + 1; p.hand.push(S.grave.pop()); denovo(); await fx(`${p.n} paga 1 moeda e pega ${C[p.hand[p.hand.length - 1].id].n} do cemitério.`, { a: i }); check(); return; }
      if (a.k === 'draw') { p.dr = S.round; drawChar(i); denovo(); await fx(`${p.n} pega 1 personagem.`, { a: i }); if (fz != null) S.fzu = S.log.length; check(); return; } // livre, 1 vez por rodada
      if (a.k === 'buy') { const c = S.shop[a.x]; p.coins -= C[c.id].c; sc(i, 2, C[c.id].c); p.hand.push(c); S.shop.splice(a.x, 1); S.F.used = 1; p.br = S.round; denovo(); await fx(`${p.n} compra ${C[c.id].n}.`, { card: c.id, a: i }); }
      if (a.k === 'use') { const sp = C[p.hand.find(c => c.u === a.u).id].c; await use(i, a.u, d); if (sp && !p.dead && !over()) { denovo(); if (fz != null) S.fzu = S.log.length; check(); return; } } // especial não gasta a ação
      if (a.k === 'buy' && fz != null) S.fzu = S.log.length; if (a.k !== 'buy' && p.ex && !p.dead && !over()) { p.ex--; denovo(); } // Ampulheta: mais uma ação
      check(); return;
    }
    if (S.ph === 'gift') {
      S.ph = 'seal'; const a = order(S, S.start);
      if (S.obj === 'oferenda') {
        const g = {}; await Promise.all(a.map(async i => { g[i] = P(i).hand.length ? await pick(i, 'oferenda', 'Oferenda: sacrificar qual carta?', [...P(i).hand.map(c => ({ v: c.u, l: C[c.id].n, card: c.id })), { v: null, l: 'Recusar' }], {}) : null; }));
        const no = a.filter(i => g[i] == null); a.forEach(i => { if (g[i] != null) bury(take(i, c => c.u === g[i])); });
        S.F.ok = !no.length; await fx(no.length ? `Oferenda: ${no.map(i => N(S, i)).join(' e ')} não ${no.length > 1 ? 'entregaram' : 'entregou'} nada.` : 'Todos sacrificaram 1 carta.', { slow: 1 }); no.forEach(i => a.forEach(j => j !== i && (P(j).hate[i] += 1.5)));
      }
      if (S.obj === 'sacrificio') {
        const g = {}; await Promise.all(a.map(async i => { g[i] = await pick(i, 'sacrificio', 'Sacrifício: entregar quantas vidas? O grupo precisa de 3. Se não chegar, ninguém perde.', Array.from({ length: Math.min(4, P(i).hp + 1) }, (_, k) => ({ v: k, l: k === 0 ? 'Nenhuma' : `${k} ${k > 1 ? 'vidas' : 'vida'}${k === P(i).hp ? ' (você morre)' : ''}` })), {}); }));
        const s = a.reduce((x, i) => x + g[i], 0); await fx('Sacrifício: ' + a.map(i => `${N(S, i)} oferece ${g[i]}`).join(', ') + `. Total ${s}.`, { slow: 1 });
        a.forEach(i => g[i] === 0 && a.forEach(j => j !== i && (P(j).hate[i] += 1)));
        if (s >= 3) { S.F.ok = 1; for (const i of a) if (g[i] && !over()) await lose(i, g[i], null, 1); }
      }
      if (S.obj === 'dizimo') {
        const g = {}, k = a.length * cfg.diz; await Promise.all(a.map(async i => { g[i] = P(i).coins ? await pick(i, 'dizimo', `Dízimo: entregar quantas moedas? O grupo precisa de ${k}. Se não chegar, ninguém perde.`, Array.from({ length: Math.min(k, P(i).coins) + 1 }, (_, v) => ({ v, l: v === 0 ? 'Nenhuma' : `${v} ${v > 1 ? 'moedas' : 'moeda'}` })), {}) : 0; }));
        const s = a.reduce((x, i) => x + g[i], 0); S.F.ok = s >= k; if (s >= k) a.forEach(i => { P(i).coins -= g[i]; sc(i, 2, g[i]); });
        await fx('Dízimo: ' + a.map(i => `${N(S, i)} oferece ${g[i]}`).join(', ') + `. Total ${s} de ${k}.`, { slow: 1 }); a.forEach(i => !g[i] && P(i).coins && a.forEach(j => j !== i && (P(j).hate[i] += .8)));
      }
      if (S.obj === 'par' && a.length > 1) {
        const g = {}; await Promise.all(a.map(async i => { g[i] = await pick(i, 'par', 'Par Perfeito: apontar para quem? Dois precisam apontar um para o outro.', popt(others(S, i)), {}); }));
        S.F.ok = a.some(i => g[g[i]] === i); await fx('Par Perfeito: ' + a.map(i => `${N(S, i)} aponta ${ob(S, g[i])}`).join(', ') + '.', { slow: 1 });
      }
      if (S.obj === 'partido') for (const i of a) {
        if (P(i).hand.length < 2) continue; const t = await pick(i, 'partido', 'Coração Partido: dar a mão inteira para alguém? Depois, você puxa 1 personagem.', [...popt(others(S, i)), { v: null, l: 'Não dar' }], {}); if (t == null) continue;
        const h = P(i).hand.splice(0); P(t).hand.push(...h); drawChar(i); S.F.ok = 1; P(t).hate[i] = 0; await fx(`${N(S, i)} entrega ${h.length} cartas para ${ob(S, t)}.`, { a: i, b: t, big: 1 }); break;
      }
      if (S.obj === 'adoracao') {
        const g = {}; await Promise.all(a.map(async i => { g[i] = await pick(i, 'adoracao', `Adoração: dar 1 vida ao Cujo?${P(i).hp === 1 ? ' Você vai morrer.' : ''} Se alguém recusar, ninguém perde nada.`, [{ v: 1, l: P(i).hp === 1 ? 'Dar a vida e morrer' : 'Dar 1 vida' }, { v: 0, l: 'Recusar' }], {}); }));
        const no = a.filter(i => !g[i]); if (no.length) { await fx(`Adoração: ${no.map(i => N(S, i)).join(', ').replace(/, ([^,]*)$/, ' e $1')} ${no.length > 1 ? 'recusaram' : 'recusou'}.`, { slow: 1 }); no.forEach(i => a.forEach(j => j !== i && (P(j).hate[i] += .8))); }
        else { S.F.ok = 1; await fx('Todos se ajoelham.', { slow: 1 }); S.sus = 1; for (const i of a) await lose(i, 1, null, 1); S.sus = 0; if (!S.F.cdead) { S.cujo += a.length; await fx(`O Cujo ganha ${a.length} vidas.`, { cj: 1 }); } check(); }
      }
      if (S.obj === 'almas') {
        const l = a.filter(i => P(i).hand.length), g = {}; await Promise.all(l.map(async i => { g[i] = await pick(i, 'almas', 'Almas Gêmeas: entregar qual carta em segredo? Pelo menos duas precisam ser iguais.', p0(i), {}); }));
        const v = l.map(i => take(i, c => c.u === g[i])); S.F.ok = new Set(v.map(c => c.id)).size < v.length; await fx('Almas Gêmeas: ' + l.map((i, k) => `${N(S, i)} entrega ${C[v[k].id].n}`).join(', ') + '.', { slow: 1, mao: v.map(c => c.id) }); v.forEach(bury);
      }
      if (S.obj === 'condenacao') {
        const vt = S.p.map((_, i) => i), g = {}, c = {}; await Promise.all(vt.map(async i => { g[i] = await pick(i, 'condena', 'Condenação: apontar para quem? Se a maioria apontar para a mesma pessoa, ela perde 1 vida.', popt(others(S, i)), {}); }));
        vt.forEach(i => c[g[i]] = (c[g[i]] || 0) + 1); const t = a.find(i => c[i] > S.n / 2); await fx('Condenação: ' + vt.map(i => `${N(S, i)} aponta ${ob(S, g[i])}`).join(', ') + '.', { slow: 1 });
        if (t != null) { S.F.ok = 1; await fx(`A maioria condena ${ob(S, t)}.`, { big: 1, b: t }); await lose(t, 1, null); }
      }
      if (S.obj === 'confissao') { // em ordem: o primeiro que aceitar basta
        const l = a.filter(i => !P(i).pub); S.F.ok = !l.length;
        for (const i of l) if (await pick(i, 'confissao', `Confissão: revelar sua intenção, ${I[P(i).it].n}, para a mesa? Se ninguém revelar, falha.`, [{ v: 1, l: 'Revelar' }, { v: 0, l: 'Ficar quieto' }], {})) { P(i).pub = 1; S.F.ok = 1; await fx(`${N(S, i)} confessa: a intenção é ${I[P(i).it].n}.`, { a: i, big: 1 }); break; }
      }
      check(); return;
    }
    if (S.ph === 'cujo') {
      S.ph = 'gift'; if (S.F.cdead) { await fx('O Cujo está morto e não age nesta rodada.'); return; }
      while (P(S.roller).dead) S.roller = (S.roller + 1) % S.n;
      await ataca(S.F.two ? 1 : 0);
      S.dom = null; check(); return;
    }
    if (S.ph === 'seal') {
      const F = S.F, k = S.obj; if (k) {
        const ok = { oferenda: F.ok, sacrificio: F.ok, cacada: F.cd >= 3 || F.cdead, vontade: F.died, jejum: !F.used, presa: (F.victims || []).includes(F.presa), sempiedade: alive(S).every(i => (F.cz || []).includes(i)), luasangue: alive(S).filter(i => besta(S, i)).length >= 1, carnificina: (F.pv || 0) >= 2 * (F.a0 || S.n), grandecacada: F.cdead, evolucao: (F.cb || []).length >= 1, tregua: !F.hit, luto: !F.gan, almas: F.ok, condenacao: F.ok, emboscada: S.p.some((_, t) => (F.at || []).filter(x => x.endsWith('>' + t)).length > 1), dizimo: F.ok, confissao: F.ok, par: F.ok, partido: F.ok, adoracao: F.ok, toxico: (F.dm || []).some(x => (F.dm || []).includes(x.split('>').reverse().join('>'))), banquete: alive(S).every(i => (F.ab || []).includes(i)), discordia: (F.lost || []).length >= (S.n > 3 ? 3 : 2) }[k];
        if (ok) { S.seals.push(k); if (S.seals.length === META(S)) S.rt = S.round; await fx(`${O[k].n} ${k === 'almas' ? 'cumpridas' : ['sacrificio', 'jejum', 'dizimo', 'banquete', 'par', 'toxico', 'partido', 'luto'].includes(k) ? 'cumprido' : 'cumprida'}! O grupo tem ${S.seals.length} ${S.seals.length > 1 ? 'selos' : 'selo'}.`, { seal: 1, slow: 1 }); if (S.seals.length === META(S)) await fx(S.fallen || S.p.some(p => p.dead) ? 'O Ritual começou! Vocês têm só MAIS UMA rodada.' : 'Os selos foram concluídos, mas o ritual pede por sangue. ELIMINE um jogador!', { big: 1, cj: 1, sang: 1 }); } else { S.odeck.unshift(k); S.fails = (S.fails || 0) + 1; await fx(`${O[k].n} ${k === 'almas' ? 'falharam' : 'falhou'}.`, { slow: 1 }); if (k === 'presa' && !P(F.presa).dead) { P(F.presa).coins += 3; sc(F.presa, 3, 3); await fx(`${N(S, F.presa)} escapou e ganha 3 moedas.`, { a: F.presa }); } }
      }
      if (S.an) { const v = alive(S); S.an.forEach(x => x.n--); const f = S.an.filter(x => x.n <= 0 && !P(x.a).dead && !P(x.b).dead); S.an = S.an.filter(x => x.n > 0 && !P(x.a).dead && !P(x.b).dead && v.length > 2); for (const x of f) await fx(`O noivado de ${ob(S, x.a)} e ${ob(S, x.b)} acabou.`); }
      check(true); S.round++; S.ph = 'obj'; S.roller = (S.roller + 1) % S.n; S.p.forEach(p => p.hate = p.hate.map(x => x * .75));
    }
  }

  // ---- bots: só usam o que um jogador veria
  const nz = k => (rnd() - .5) * k;
  // vontade de cooperar: corre para o selo se já cumpriu, atrasa se não
  const coo = (S, i) => { const p = S.p[i]; if (p.it === 'heresia' && (S.fails || 0) < 2) return .05; if (S.seals.length < 2 || !p.it) return p.co; return done(S, i) ? Math.min(1, p.co + .4) : p.co * .35; };
  function want(S, i, t) { const p = S.p[i], q = S.p[t], a = others(S, i).map(j => S.p[j].hp), av = a.reduce((x, y) => x + y, 0) / a.length; return p.hate[t] + (q.hp - av) * .7 + q.coins * .15 + q.hand.length * .1 + nz(1.6) + (p.it === 'vinganca' && t === p.av ? 2 : 0) + (p.it === 'contrato' && t === p.av && !done(S, i) ? 2.2 : 0) + (p.it === 'rivalidade' && t === p.av ? (q.hp > 1 && q.hp >= p.hp ? 1.6 : -4) : 0) - (p.it === 'juramento' && t === p.av ? 4 : 0) + ((q.pub || (p.sei || []).includes(t)) && S.seals.length > 1 && done(S, t) ? 1.3 : 0) + (p.it === 'massacre' && !done(S, i) ? .6 : 0) + (p.it === 'sede' && !p.kills ? (q.hp <= 1 ? 2 : .4) : 0) - (p.it === 'piedade' && deads(S) >= 1 && q.hp <= 2 ? 2 : 0) + (p.it === 'infiel' && !(p.hz || []).includes(t) ? 1.6 : 0) - (p.it === 'fidelidade' && p.pa === t ? 5 : 0) + (p.it === 'interesseiro' && q.coins >= p.coins ? .8 : 0) - (veda(S, i, t) ? 6 : 0) - ((q.fa || []).length ? 5 : 0) - (q.gp ? .8 : 0) - (p.it === 'laco' && t === p.av ? 4 : 0) + (p.it === 'inveja' && q.hp > p.hp ? 1.4 : 0) + (S.obj === 'emboscada' && (S.F.at || []).some(x => x.endsWith('>' + t) && x !== i + '>' + t) ? 3 * coo(S, i) : 0) + (S.obj === 'toxico' && (S.F.dm || []).includes(t + '>' + i) ? 2 * coo(S, i) : 0) - (q.hand.some(c => c.id === 'rosanegra') && q.hp <= 1 && p.hp <= 3 ? 2.5 : 0); }
  // quem vence morto procura a morte quando o Ritual se aproxima
  const suic = (S, i) => { const p = S.p[i]; return !p.dead && S.seals.length > 0 && (p.it === 'oblacao' || p.it === 'laco' && S.p[p.av].dead) && alive(S).length > 2; };
  function victim(S, i, l, d = 1) { return l.map(t => [t, want(S, i, t) + (S.p[t].hp <= d ? 2.5 + (S.obj === 'vontade' ? 3 : 0) : 0)]).sort((a, b) => b[1] - a[1])[0][0]; }
  function worth(S, i, id) {
    const p = S.p[i], o = others(S, i), mx = Math.max(...o.map(j => S.p[j].hp)), peace = S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0, kill = d => o.some(j => S.p[j].hp <= d) ? 2.5 : 0;
    const luto = S.obj === 'luto' && !S.F.gan ? 3 * coo(S, i) : 0, sc = suic(S, i);
    switch (id) {
      case 'zumbi': return 3.8 + (o.some(j => S.p[j].hp <= 1 + p.blade) ? 2.5 : o.some(j => S.p[j].hp <= 3 && !S.p[j].vi) ? 1.1 : 0) - (o.every(j => S.p[j].vi) ? 1.3 : 0) + p.blade - peace;
      case 'coveiro': return 4 - (p.hand.length < 3 ? .6 : 0) - peace * .5; case 'poltergeist': return 2 + Math.min(2, Math.max(...o.map(j => S.p[j].coins))) * 1.1 - p.coins * .15 + (p.it === 'cobica' && p.coins < 8 || p.it === 'interesseiro' ? 1.4 : 0) - luto;
      case 'mumia': return sc ? .5 : 2.5 + (p.hp <= 2 ? 1.8 : 0) + (p.vi ? 1 : 0) + (S.i >= S.n - 1 ? -.3 : .2);
      case 'tabua': return 3.6; case 'sino': return sc ? 6 : 3.3 + o.length * .2 - (p.hp <= 2 ? 2.2 : 0) + (S.obj === 'vontade' ? 1 : 0); case 'enterrado': return 3.9; case 'velorio': return 3.2 + o.filter(j => S.p[j].hand.length).length * .4;
      case 'bruxa': return 3.1;
      case 'cupido': return 2.7 + (p.it === 'infiel' ? 1 : 0); case 'amante': return 3.6 + (p.hp < 3 ? .8 : 0) - (p.hp <= 2 ? .5 : 0); case 'noiva': return 3 + (p.hp < 4 ? .8 : 0);
      case 'abandonada': { const rv = o.filter(j => !veda(S, i, j) && ((p.dn || {})[j] ?? -1) >= (p.l0 || 0)); return 2.9 + (rv.length ? 1.9 : 0) + (rv.some(j => S.p[j].hp <= 2) ? 2.5 : kill(1 + p.blade)) + p.blade - peace; }
      case 'cartaamor': return 3.5; case 'anel': return (p.hp < 4 ? 3.9 : 3.2) - (o.length < 2 ? 9 : 0); case 'ciumes': return p.ci ? 0 : 3.1 + o.length * .25; case 'rosanegra': return p.hp <= 3 ? 5 : 4.2;
      case 'vampiro': return 3.7 + kill(1 + p.blade) + (p.hp < 3 ? 1.5 : 0) + p.blade - peace; case 'papao': return sc ? 6.5 - peace : p.hp > 1 ? 2.2 + kill(2 + p.blade) + (S.cujo <= 2 && !S.F.cdead ? 4 : 0) + p.ag - peace : -5;
      case 'dragao': { const k = o.filter(j => S.p[j].hp <= 1).length; return 4.6 + k * 2.4 + o.length * .4 + (k === o.length ? 12 : 0) + (S.cujo <= 1 && !S.F.cdead ? 3 : 0) - peace; }
      case 'duende': { const k = o.filter(j => S.p[j].coins).length; return 1.5 + k * .85 - p.coins * .2 + (p.it === 'cobica' && p.coins < 8 || p.it === 'interesseiro' ? 1.6 : 0) - (p.it === 'desapego' ? 1.2 : 0); }
      case 'mago': return 4.4; case 'sacerdote': return Math.max(p.hp < (p.it === 'vaidade' ? 6 : 3) ? 4.6 : 2.6, ...usadas(S, i).map(x => worth(S, i, x))); case 'necromante': return worth(S, i, effGrave(S)) + .3; case 'metamorfo': return 4;
      case 'lamina': return 3.2; case 'eclipse': return 1.2 + (Math.max(...o.map(j => S.p[j].hand.length)) - p.hand.length) * 1.6; case 'coracao': return sc ? 0 : p.it === 'martirio' && p.hp > 1 ? 2 : p.hp < 4 ? 5.4 : 4.2; case 'escudo': return (p.sh ? 1.5 : 3.7) + (p.hp < 3 ? 1.4 : 0); case 'ampulheta': return 4 + (p.ex ? -2 : 0) + kill(2); case 'ganancia': return 3.8;
      case 'duelo': return 4.4; case 'roleta': return p.hp > 1 ? 3 + o.length * .3 : .5; case 'mascara': return 3.8; case 'chantagem': return 3.8; case 'julgamento': return 4.2 + (p.hp > 1 ? .5 : -1); case 'volta': return S.p.some(q => q.dead) ? (S.seals.length < 2 ? 1.5 : .3) : 0;
      case 'troca': return (mx - p.hp) * 2.6;
    } return 0;
  }
  // Caçadores e Feras: quanto vale usar cada carta
  function worthC(S, i, c) {
    const id = c.id, cb = !!c.k, p = S.p[i], o = others(S, i), B = besta(S, i) ? 1 : 0, al = alvos(S, i).filter(j => j !== 'cujo'), peace = S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0, kill = d => al.some(j => S.p[j].hp <= d && !S.p[j].bq) ? 4 : 0, sv = B ? 0 : p.hp <= 3 ? 1 : .4;
    const dano = n => n + B + p.blade, bate = n => 1.7 + dano(n) * 1.15 + kill(dano(n)) - peace;
    switch (id) {
      case 'carniceiro': return bate(c.f || 1) + .8; case 'mercenario': return cb ? 1.2 + (kill(dano(Math.min(3, p.coins))) ? 4 : 0) : bate(Math.min(3, p.coins)) - .3 - Math.min(3, p.coins) * .35 - (p.it === 'cobica' ? 1.5 : 0);
      case 'vampiro': return bate(cb ? 2 : 1) + sv * (cb ? 3 : 2); case 'papao': return bate(cb ? 3 : 2) + sv - (cb ? 0 : p.hp <= 1 ? 9 : p.hp === 3 ? 1.2 : .7);
      case 'quimera': return Math.max(al.length > 1 ? 1.9 + 2 * dano(1) * .85 + kill(dano(1)) + sv - peace : 1, p.bq ? 0 : 3 + (p.hp <= 3 ? 1.6 : 0) + (cb ? .8 : 0)); case 'basilisco': return 3.5 + (cb ? 2.6 + kill(dano(2)) - peace : 0);
      case 'dragao': return 3.6 + o.length * dano(cb ? 2 : 1) * .8 + o.filter(j => S.p[j].hp <= dano(cb ? 2 : 1)).length * 2.4 + (cb ? 1 : 0) - peace; case 'duende': return 1.6 + o.reduce((x, j) => x + Math.min(cb ? 2 : 1, S.p[j].coins), 0) * .8 - p.coins * .12;
      case 'necromante': return cb ? 3.2 + (o.some(j => S.p[j].hand.some(x => x.k)) ? 1.6 : 0) : worthC(S, i, { id: effGrave(S) }) + .2; case 'metamorfo': return Math.max(3, ...o.flatMap(j => S.p[j].hand.filter(x => !C[x.id].c && !['metamorfo', 'humano', 'necromante'].includes(x.id) && usable(S, i, x.id)).map(x => worthC(S, i, { id: x.id, f: x.f, k: cb }) - .2)));
      case 'mago': return cb ? 6 : 4.3; case 'sacerdote': { const a = (p.hp <= 3 ? 4.4 : 2.8) + (p.hp === 2 ? 1.2 : 0), b = mexo(S, i) + 1; return cb ? a + 1.4 + b * .4 : Math.max(a, b); } case 'bruxa': return 3 + (cb ? .5 : 0);
      case 'zumbi': return bate(1) + sv + (al.some(j => !S.p[j].vi) ? 1.1 : -.4) + (cb ? 1.6 : 0); case 'abandonada': { const rv = al.filter(j => !veda(S, i, j) && ((p.dn || {})[j] ?? -1) >= (p.l0 || 0)), n = cb ? 2 : 1; return rv.length ? 1.7 + dano(2 * n) * 1.15 + (rv.some(j => S.p[j].hp <= dano(2 * n)) ? 4 : 0) - peace : bate(n); }
      case 'coveiro': return cb ? 4.8 : worth(S, i, id); case 'poltergeist': return worth(S, i, id) + (cb ? 2.6 : 0); case 'mumia': return worth(S, i, id) + (cb ? 1.4 : 0); case 'cupido': return worth(S, i, id) + (cb ? 1.9 + kill(dano(1)) : 0); case 'noiva': return worth(S, i, id) + (cb ? 1.5 : 0); case 'amante': return worth(S, i, id) + (cb ? 1.7 : 0) + sv * .5;
      case 'cabeca': return 3.3 + (o.some(j => S.p[j].hp <= 2) ? .8 : 0); case 'sanguebesta': return p.hp <= 2 || p.sb ? 0 : 3.1 + (kill(2) && !kill(1) ? 2.5 : 0) + (p.hand.some(x => ['dragao', 'quimera', 'papao', 'vampiro', 'carniceiro'].includes(x.id)) ? .6 : 0); case 'torniquete': return p.tq ? 0 : p.hp <= 3 ? 5.4 : 4;
      case 'arena': return 4.2 - (S.obj === 'tregua' ? 1 : 0); case 'banho': return p.hp <= 1 ? -5 : 2.9 + o.filter(j => S.p[j].hp <= 1).length * 2 + (p.hp > 3 ? .5 : -.8) + (S.obj === 'carnificina' || S.obj === 'luasangue' ? 1.5 * coo(S, i) : 0); case 'isca': return 3.4 + (p.hp <= 3 ? .8 : 0);
      default: return worth(S, i, id);
    }
  }
  function botC(S, i, q) { // devolve undefined quando a resposta é a mesma do jogo base
    const p = S.p[i];
    if (q.t === 'action') {
      const a = q.as; if (a !== i) return; const me = p, fast = S.obj === 'jejum' && !S.F.used ? 2.6 * coo(S, i) : 0, val = x => { const c = me.hand.find(c => c.u === x.u); return worthC(S, i, c); };
      const gv = q.legal.find(x => x.k === 'grav'); if (gv && (me.hand.some(c => c.id === gv.id && !c.k) || worthC(S, i, { id: gv.id }) > 5) && gv.id !== 'humano' && rnd() < .85) return gv; const dw = q.legal.find(x => x.k === 'draw'); if (dw) return dw;
      const cb = q.legal.filter(x => x.k === 'comb'); if (cb.length && p.it !== 'purosangue' && (p.it === 'alfa' || rnd() < (S.obj === 'evolucao' ? .95 : .75))) return any(cb);
      const sp = q.legal.filter(x => x.k === 'use' && C[x.id].c).map(x => [x, val(x) - fast + nz(1.2)]).sort((x, y) => y[1] - x[1])[0]; if (sp && sp[1] > 3.2 + (p.it === 'segredos' && me.hand.filter(c => C[c.id].c).length <= 1 ? 2.4 : 0)) return sp[0];
      const by = q.legal.filter(x => x.k === 'buy').map(x => [x, (x.id === 'volta' ? 4.4 : worthC(S, i, { id: x.id })) - C[x.id].c * .25 - fast + nz(1) - (p.it === 'cobica' && me.coins - C[x.id].c < 8 ? 2 : 0) + (p.it === 'segredos' ? 1.5 : 0)]).sort((x, y) => y[1] - x[1])[0]; if (by && by[1] > 2.2) return by[0];
      let best = null, bv = -99; const B = besta(S, i) ? 1 : 0, mc = me.hand.some(c => c.id === 'mercenario' && c.k);
      for (const x of q.legal) {
        if (['buy', 'comb', 'grav'].includes(x.k) || x.k === 'use' && C[x.id].c) continue; let v = 0;
        if (x.k === 'atk') { const d = 1 + me.blade + B; v = x.t === 'cujo' ? (S.cujo <= d ? 8 + (p.it === 'deuses' ? 5 : 0) : 2.7 + (['ruina', 'deuses'].includes(p.it) && !done(S, i) ? 1.6 : 0) + (S.bat && S.bat[i] ? .9 : .6) + (S.obj === 'cacada' || S.obj === 'grandecacada' ? 2.6 * coo(S, i) : 0)) : 1.9 + d * .5 + want(S, i, x.t) * .5 + (S.p[x.t].hp <= d ? 4 : 0) - (S.p[x.t].bq ? 1.5 : 0) + (S.obj === 'vontade' && S.p[x.t].hp <= d ? 2 : 0) + (S.F.presa === x.t && S.obj === 'presa' ? 2 * coo(S, i) : 0) - (S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0) + (S.p[x.t].cp ? .8 : 0); }
        if (x.k === 'coin') v = (mc ? 5.4 : 3.6) - me.coins * .5 + (p.it === 'cobica' && me.coins < 8 ? 1.4 + me.coins * .4 : 0); if (x.k === 'draw') v = me.hand.length < 3 ? 3 - me.hand.length * .5 : .8 - (me.hand.length - 3) * .4 + (['obsessao', 'purosangue'].includes(p.it) && me.hand.length < 6 ? 3 : 0) + (p.it === 'alfa' ? 1.4 : 0);
        if (x.k === 'use') { v = val(x) - fast; const c = me.hand.find(c => c.u === x.u); if (p.it === 'alfa' && c.k && S.seals.length) v -= 2.5; if (S.obj === 'banquete' && !(S.F.ab || []).includes(i)) v += 2.8 * coo(S, i); }
        if (S.obj === 'sempiedade' && !(S.F.cz || []).includes(i) && (x.k === 'atk' || x.k === 'use' && ['carniceiro', 'mercenario', 'vampiro', 'papao', 'quimera', 'dragao'].includes(x.id))) v += 2.4 * coo(S, i);
        if (p.it === 'sacrilegio' && (x.id === 'sacerdote')) v -= 5; if (p.it === 'sacrilegio' && x.k === 'draw' && !done(S, i)) v += 1.4; if (p.it === 'interesseiro' && x.k === 'coin') v += 1.1; if (p.it === 'desapego' && x.k === 'coin' && S.seals.length) v -= 4;
        v += nz(1.4); if (v > bv) bv = v, best = x;
      } return best;
    }
    const V = q.opts.map(o => o.v), pl = V.filter(v => typeof v === 'number'), Bq = q.i != null && besta(S, q.i) ? 1 : 0, valor = o => { const c = S.p[q.t].hand.find(c => c.u === o.v); return (C[c.id].c ? 3 + C[c.id].c * .3 : worthC(S, q.t, c) + (c.k ? 1.5 : 0)) + nz(.8); };
    switch (q.key) {
      case 'paga': return p.it === 'martirio' ? 'moeda' : p.hp <= 4 || ['vaidade', 'cicatriz', 'sanguefrio'].includes(p.it) && rnd() < .8 ? 'vida' : p.it === 'cobica' || q.k > 1 || rnd() < .5 ? 'moeda' : 'vida';
      case 'quanto': { const hp = q.t === 'cujo' ? S.cujo : S.p[q.t].hp, k = hp - Bq - S.p[q.i].blade; return V.includes(k) ? k : V[V.length - 1]; }
      case 'quimera': return S.p[q.i].bq || others(S, i).some(j => S.p[j].hp <= 1 + Bq) || p.hp > 3 && rnd() < .7 ? 'atacar' : rnd() < .7 ? 'defender' : 'atacar';
      case 'elimina': case 'rouba': case 'devora': return q.opts.map(o => [o.v, valor(o)]).sort((a, b) => b[1] - a[1])[0][0];
      case 'copia': return q.opts.map(o => [o.v, o.card === 'necromante' ? 3 : C[o.card].c ? 3 : worthC(S, q.i, { id: o.card })]).sort((a, b) => b[1] - a[1])[0][0];
      case 'mago': return q.opts.map(o => [o.v, o.card === 'humano' ? 3.4 : usable(S, q.i, o.card) ? worthC(S, q.i, { id: o.card }) : 0]).sort((a, b) => b[1] - a[1])[0][0];
      case 'caca': return others(S, i).some(j => S.p[j].hp <= 2 + Bq && !S.p[j].bq) ? 'dano' : p.hp <= 3 ? 'vida' : V.includes('par') && (p.it === 'alfa' || rnd() < .4) ? 'par' : rnd() < .4 ? 'dano' : p.it === 'cobica' ? 'moedas' : any(['vida', 'moedas']);
      case 'premio': return any(V);
      case 'desenterra': { const h = p.hand.filter(c => !c.k && !C[c.id].c); return q.opts.map(o => [o.v, worthC(S, q.i, { id: o.card === 'humano' ? 'bruxa' : o.card }) + (h.some(c => c.id === o.card) ? 3 : 0) + nz(.8)]).sort((a, b) => b[1] - a[1])[0][0]; }
      case 'descarta': case 'entrega': case 'velorio': return p.hand.filter(c => V.includes(c.u)).map(c => [c.u, (c.id === 'humano' ? 3.6 : c.id === 'volta' ? 4 : worthC(S, i, c)) + (c.k ? 3 : 0) + (p.it === 'sacrilegio' && c.id === 'sacerdote' ? 9 : 0) + nz(1)]).sort((a, b) => a[1] - b[1])[0]?.[0] ?? any(V);
      case 'encontro': if (!q.ve) return; { const e = S.p[q.ele], me = S.p[q.eu]; return q.ve === 'rosa' ? (me.hp <= 3 && e.hp > 1 || rnd() < .25 ? 'rosa' : 'espinho') : e.hp <= 2 && me.hp > 2 ? 'espinho' : 'rosa'; }
      case 'ganancia': return pl.length && rnd() < .65 ? pl.map(j => [j, Math.max(...S.p[j].hand.map(c => c.k ? 6 : 3)) + nz(2)]).sort((a, b) => b[1] - a[1])[0][0] : null;
      case 'sacer': return mexo(S, q.i) > (p.hp <= 2 ? 4.6 : p.hp <= 4 ? 2.9 : 2.2) ? 'exo' : 'bencao';
      case 'exoalvo': return V.map(j => [j, Math.max(...efs(S, j).map(e => vexo(S, q.i, j, e)))]).sort((a, b) => b[1] - a[1])[0][0];
      case 'exo': return V.map(e => [e, vexo(S, q.i, q.x, e)]).sort((a, b) => b[1] - a[1])[0][0];
      case 'podercujo': { const o = others(S, i).filter(j => !veda(S, i, j)); if (o.some(j => S.p[j].hp <= 2)) return 6; return rnd() < .55 ? 6 : rnd() < .4 ? 1 : rnd() < .5 ? 5 : 2; }
      case 'magoc': { const h = p.hp <= 2 ? { sacerdote: 3, mumia: 3, vampiro: 2 } : { papao: 1, carniceiro: 1.5, coveiro: 1.5, basilisco: 1 }; return V.map(v => [v, (v === 'humano' ? 4.5 : worthC(S, q.i, { id: v, k: { id: v } })) + (h[v] || 0) + nz(1.5)]).sort((a, b) => b[1] - a[1])[0][0]; }
      case 'penitencia': return V.map(v => [v, v == null ? 0 : v === 'bencao' ? (p.hp <= 3 ? 4.6 : 2.6) : worthC(S, q.i, { id: v })]).sort((a, b) => b[1] - a[1])[0][0];
      case 'alvo': case 'alvo2': { const x = q.id, l = pl.filter(j => j !== i); if (['sacerdote', 'volta', 'troca', 'eclipse', 'bruxa', 'chantagem', 'duelo', 'mumia', 'coveiro', 'assombro', 'barganha', 'tabua', 'zumbi', 'poltergeist', 'enterrado', 'noiva', 'amante', 'anel', 'cartaamor', 'cupido'].includes(x)) return;
        if (x === 'arena') { const m = l.length ? l : pl; return victim(S, i, m); } const n = { carniceiro: 1, vampiro: 1, papao: q.n || 2, mercenario: Math.min(3, p.coins), quimera: 1, caca: 2, basilisco: 1, abandonada: 1, flecha: 1 }[x] || 0; if (V.includes('cujo') && q.i === i && (S.cujo <= n + Bq || ['cacada', 'grandecacada'].includes(S.obj) && rnd() < coo(S, i) * .8 || S.obj === 'tregua' && !S.F.hit && rnd() < coo(S, i))) return 'cujo';
        if (x === 'cabeca') return l.sort((a, b) => S.p[a].hp - S.p[b].hp + nz(1.5))[0]; if (!l.length) return any(V); return l.map(t => [t, want(S, i, t) * .8 + (S.p[t].hp <= n + Bq && !S.p[t].bq ? 4.5 : 0) - (S.p[t].bq ? 1.5 : 0) + (S.p[t].cp ? 1 : 0) + (S.obj === 'presa' && S.F.presa === t ? 2 * coo(S, i) : 0)]).sort((a, b) => b[1] - a[1])[0][0]; }
      case 'sacrificio': if (suic(S, i)) return; return p.hp >= 5 ? 2 : p.hp >= 4 ? 1 : 0;
      case 'escolha': return suic(S, i) ? null : p.hp > 3 && rnd() < .15 ? null : victim(S, i, pl, 2);
    }
  }
  function bot(S, i, q) {
    const p = S.p[i]; { const v = botC(S, i, q); if (v !== undefined) return v; }
    if (q.t === 'action') {
      const a = q.as, me = S.p[a], hij = a !== i, fast = S.obj === 'jejum' && !S.F.used ? 2.6 * coo(S, i) : 0;
      if (hij) { const g = q.legal.filter(x => x.k === 'atk' && x.t !== i && x.t !== 'cujo'); return g.length ? { k: 'atk', t: victim(S, i, g.map(x => x.t)) } : { k: 'atk', t: 'cujo' }; }
      const dw = q.legal.find(x => x.k === 'draw'); if (dw) return dw;
      // especiais são de graça: usa antes da ação quando vale a pena
      const sp = q.legal.filter(x => x.k === 'use' && C[x.id].c).map(x => [x, worth(S, i, x.id) - fast + nz(1.2) + (x.id === 'lamina' && q.legal.some(y => ['vampiro', 'papao'].includes(y.id)) ? 1 : 0)]).sort((x, y) => y[1] - x[1])[0];
      if (sp && sp[1] > 3.1 + (p.it === 'segredos' && me.hand.filter(c => C[c.id].c).length <= 1 ? 2.4 : 0)) return sp[0];
      const by = q.legal.filter(x => x.k === 'buy').map(x => [x, (x.id === 'volta' ? 4.6 : worth(S, i, x.id)) - C[x.id].c * .25 - fast + nz(1) - (p.it === 'cobica' && me.coins - C[x.id].c < 8 ? 2 : 0) + (p.it === 'segredos' ? 1.5 : 0)]).sort((x, y) => y[1] - x[1])[0]; if (by && by[1] > 2.2) return by[0];
      let best = null, bv = -99; for (const x of q.legal) { if (x.k === 'buy') continue; if (x.k === 'use' && C[x.id].c) continue;
        let v = 0;
        if (x.k === 'atk') { const d = 1 + me.blade; v = x.t === 'cujo' ? (S.cujo <= d ? 8 : 1.9 + (p.it === 'ruina' && !done(S, i) ? 1.8 : 0) + (S.obj === 'cacada' ? 3.2 * coo(S, i) : 0) + (S.cujo <= 4 ? 1.4 : 0)) : 1 + p.ag + want(S, i, x.t) * .55 - (S.round === 1 ? .8 : 0) + (S.p[x.t].hp <= d ? 2.6 + (S.obj === 'vontade' ? 2 : 0) : 0) + me.blade * 1.2 - (S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0); }
        if (x.k === 'coin') v = 4.3 - (S.obj === 'luto' && !S.F.gan ? 3 * coo(S, i) : 0) - (p.it === 'desapego' && S.seals.length > 1 ? 4 : 0) + (p.it === 'interesseiro' ? 1.1 + (S.seals.length > 1 ? me.coins * .4 : 0) : 0) - me.coins * .55 + (p.it === 'cobica' && me.coins < 8 ? 1.2 + me.coins * .4 : 0); if (x.k === 'draw') v = me.hand.length < 3 ? 3.2 - me.hand.length * .5 : (1 - (me.hand.length - 3) * .5 + (p.it === 'obsessao' && me.hand.length < 4 ? 3.4 : 0));
        if (x.k === 'use') v = worth(S, i, x.id) - fast; if (x.k === 'buy') v = (x.id === 'volta' ? 3.4 : worth(S, i, x.id)) - C[x.id].c * .15 + 2.6 - fast - me.hand.filter(c => C[c.id].c).length * (p.it === 'segredos' ? .1 : 1.2) + (p.it === 'segredos' && !done(S, i) ? 1.5 : 0) - (p.it === 'cobica' && me.coins - C[x.id].c < 8 ? 1.4 : 0);
        if (S.obj === 'banquete' && x.k === 'use' && !(S.F.ab || []).includes(a)) v += 2.8 * coo(S, i);
        if (S.obj === 'discordia' && x.k === 'atk' && x.t !== 'cujo' && !(S.F.lost || []).includes(x.t)) v += 1.8 * coo(S, i);
        if (S.obj === 'luto' && !S.F.gan && x.k === 'use' && ['vampiro', 'sacerdote', 'duende', 'noiva', 'dragao'].includes(x.id)) v -= 2.5 * coo(S, i);
        if (me.it === 'sacrilegio') { if (x.id === 'sacerdote') v -= 5; if (x.k === 'draw' && !done(S, a)) v += 1.6; }
        v += nz(1.4); if (v > bv) bv = v, best = x;
      } return best;
    }
    const V = q.opts.map(o => o.v), pl = V.filter(v => typeof v === 'number');
    switch (q.key) {
      case 'alvo': { const x = q.id; if (x === 'sacerdote') return pl.includes(i) ? i : pl[0]; if (x === 'mumia') return pl.includes(i) && !suic(S, i) ? i : any(pl); if (x === 'coveiro') return V.includes('cujo') && (rnd() < .6 || !pl.length) ? 'cujo' : pl.sort((a, b) => S.p[b].hand.length - S.p[a].hand.length + nz(1))[0]; if (x === 'assombro') return pl.sort((a, b) => Math.min(2, S.p[b].coins) - Math.min(2, S.p[a].coins) + (p.hate[b] - p.hate[a]) * .1)[0]; if (x === 'barganha') return victim(S, i, pl, q.r === 6 ? 2 : [3, 5].includes(q.r) ? 1 : 0); if (x === 'tabua') return any(pl.filter(j => !S.p[j].dead).length ? pl.filter(j => !S.p[j].dead) : pl); if (x === 'zumbi') { const l = pl.filter(j => !S.p[j].vi); return victim(S, i, l.length ? l : pl); } if (x === 'poltergeist' || x === 'enterrado') return victim(S, i, pl, 0); if (x === 'volta') return any(V); if (x === 'troca') return q.i === i ? pl.sort((a, b) => S.p[b].hp - S.p[a].hp)[0] : any(V); if (x === 'papao' && V.includes('cujo') && q.i === i && (S.cujo <= 2 || S.obj === 'cacada' && rnd() < coo(S, i))) return 'cujo'; if (x === 'vampiro' && V.includes('cujo') && q.i === i && (S.cujo <= 1 || S.obj === 'cacada' && rnd() < coo(S, i) || S.obj === 'tregua' && !S.F.hit && rnd() < coo(S, i))) return 'cujo'; if (x === 'eclipse') return i; if (x === 'noiva') return pl.filter(j => j !== i).sort((a, b) => S.p[b].hate[i] + p.hate[a] - S.p[a].hate[i] - p.hate[b])[0]; if (x === 'amante') return pl.filter(j => j !== i).sort((a, b) => p.hate[a] - p.hate[b] + nz(2))[0]; if (x === 'anel') return pl.sort((a, b) => S.p[b].hp + S.p[b].hate[i] - S.p[a].hp - S.p[a].hate[i])[0]; if (x === 'cartaamor') return pl.sort((a, b) => +(S.p[a].pub || (p.sei || []).includes(a)) - +(S.p[b].pub || (p.sei || []).includes(b)) || S.p[b].coins - S.p[a].coins)[0]; if (x === 'cupido') { const l = pl.filter(j => j !== i); return victim(S, i, l); } if (x === 'duelo') { const l = pl.filter(j => j !== i); return victim(S, i, l); } const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l, x === 'papao' ? 2 : 1) : any(V); }
      case 'fantasma': { const l = pl.filter(j => S.p[j].hand.length); return any(l.length ? l : pl); }
      case 'reviver': return I[p.it].g && S.seals.length > 0 && done(S, i) ? 0 : 1;
      case 'descarta': case 'entrega': case 'velorio': return q.opts.map(o => [o.v, (o.card === 'humano' ? 3.6 : o.card === 'volta' ? 4 : worth(S, i, o.card)) + (p.it === 'sacrilegio' && o.card === 'sacerdote' ? 9 : 0) + nz(1)]).sort((a, b) => a[1] - b[1])[0][0];
      case 'almas': return rnd() < .3 + coo(S, i) * .6 ? q.opts.map(o => [o.v, Object.keys(C).indexOf(o.card)]).sort((a, b) => a[1] - b[1])[0][0] : any(V);
      case 'condena': { const f = [...pl].sort((a, b) => S.p[b].hp - S.p[a].hp || a - b)[0]; return rnd() < .25 + coo(S, i) * .65 ? f : victim(S, i, pl); }
      case 'alvo2': if (q.id === 'tabua') return any(pl); if (q.id === 'cupido') { const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l) : pl[0]; } if (q.id === 'eclipse') return pl.sort((a, b) => S.p[b].hand.length - S.p[a].hand.length)[0]; { const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l) : pl[0]; }
      case 'rolar': return 1; case 'renascer': return p.it === 'oblacao' && S.seals.length > 0 ? 0 : 1;
      case 'encontro': { const e = S.p[q.ele], me = S.p[q.eu]; let r = .52 + (me.co - .6) * .5 - me.hate[q.ele] * .08 + (me.hp <= 2 ? .25 : 0) + (me.it === 'vaidade' ? .15 : 0) - (['cobica', 'interesseiro'].includes(me.it) ? .25 : 0) - (me.it === 'infiel' && !(me.hz || []).includes(q.ele) ? .3 : 0) - (e.hp <= 1 ? .3 : 0); return rnd() < r ? 'rosa' : 'espinho'; }
      case 'carta': return p.it === 'desapego' ? 'paga' : p.pub ? 'mostra' : ['cobica', 'interesseiro'].includes(p.it) ? 'mostra' : rnd() < .5 ? 'paga' : 'mostra';
      case 'par': { const l = pl.sort((a, b) => p.hate[a] - p.hate[b] + nz(.6)); return rnd() < .35 + coo(S, i) * .5 ? l.sort((a, b) => (a + i) % S.n - (b + i) % S.n)[0] : any(pl); }
      case 'partido': return rnd() < coo(S, i) * .4 && p.hand.length <= 3 && p.it !== 'obsessao' ? pl.sort((a, b) => p.hate[a] - p.hate[b])[0] : null;
      case 'adoracao': if (suic(S, i)) return 1; return p.hp <= 1 ? 0 : +(rnd() < .4 + coo(S, i) * .6);
      case 'sorte': { const b = S.shop.length ? Math.max(...S.shop.map(c => worth(S, i, c.id) + C[c.id].c * .3)) : 0; return p.hp <= 2 ? 'vida' : p.it === 'cobica' ? 'moedas' : p.it === 'vaidade' ? 'vida' : V.includes('loja') && (b > 4.6 || p.it === 'segredos') ? 'loja' : rnd() < .5 ? 'moedas' : 'vida'; }
      case 'premio': return V.sort((a, b) => { const f = u => { const c = S.shop.find(c => c.u === u); return worth(S, i, c.id) + C[c.id].c * .3; }; return f(b) - f(a); })[0];
      case 'espiar': return any(V); case 'copia': return V.sort((a, b) => worth(S, q.i, b) - worth(S, q.i, a))[0];
      case 'mago': return q.opts.map(o => [o.v, o.card === 'humano' ? 3.6 : usable(S, q.i, o.card) ? worth(S, q.i, o.card) : 0]).sort((a, b) => b[1] - a[1])[0][0];
      case 'ganancia': return rnd() < .5 || !pl.length ? null : any(pl);
      case 'humano': if (suic(S, i)) return null; return p.hp <= q.n || rnd() < .55 ? victim(S, i, pl, q.n) : null;
      case 'bruxa': { const e = q.ev, w = q.id; if (q.i === i) return 0; const me = e.t === i || e.t2 === i; if (w === 'dragao') return p.hp <= 1 || rnd() < .5 ? 1 : 0; if (w === 'troca') return me || rnd() < .3 ? 1 : 0; if (w === 'julgamento' || w === 'humano') return me || rnd() < .25 ? 1 : 0; if (['vampiro', 'papao', 'chantagem', 'duelo', 'eclipse'].includes(w)) return me ? (rnd() < .8 ? 1 : 0) : 0; return 0; }
      case 'penitencia': return V.map(v => [v, v === 'bencao' ? (S.p[q.i].hp < (S.p[q.i].it === 'vaidade' ? 6 : 3) ? 4.6 : 2.6) : worth(S, q.i, v)]).sort((a, b) => b[1] - a[1])[0][0];
      case 'duelo': return S.p[q.l].hp <= 1 || rnd() < .75 ? 'vida' : 'carta';
      case 'voto': return victim(S, i, pl);
      case 'dizimo': return p.it === 'cobica' ? (rnd() < .2 ? 1 : 0) : Math.min(V[V.length - 1], rnd() < .3 + coo(S, i) * .7 ? (p.coins >= 4 ? 3 : p.coins >= 2 ? 2 : 1) : 0);
      case 'confissao': return +(rnd() < .1 + coo(S, i) * .45);
      case 'oferenda': return rnd() < .35 + coo(S, i) * .65 ? any((l => l.length ? l : V.filter(v => v != null))(q.opts.filter(o => o.v != null && !(p.it === 'sacrilegio' && o.card === 'sacerdote')).map(o => o.v))) : null;
      case 'sacrificio': if (suic(S, i)) return V[V.length - 1]; return p.hp >= 5 ? 2 : p.hp >= 3 ? (rnd() < .3 + coo(S, i) * .7 ? 1 : 0) : 0;
      case 'mascara': return victim(S, i, pl.filter(j => j !== i), 2);
      case 'escolha': return suic(S, i) ? null : victim(S, i, pl);
    } return any(V);
  }
  return { EF, efs, ALMA, cfg, LC, PR, LI, ALV, LO, CB, JF, META, MAO, cf, besta, pares, C, O, J, I, done, tem, veda, create, run, bot, usable, alive, effGrave, ob, NAMES };
})();
