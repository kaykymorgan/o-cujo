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
    sacerdote: { n: 'Sacerdote', s: '', q: 2, t: 'Bênção: cure 1 vida de alguém. Ou Penitência: repita uma carta que outro jogador usou nesta rodada.' },
    dragao: { n: 'Dragão', s: 'Sopro de Fogo', rare: 1, t: 'Cause 1 de dano em todos os outros jogadores e no Cujo, e ganhe 2 vidas. Depois, sai do jogo.' },
    // expansão 2: Espinhos e Rosas
    cupido: { x: 2, n: 'Cupido', s: 'Flecha', t: 'Ligue dois jogadores até seu próximo turno. O dano em um acerta o outro também.' },
    amante: { x: 2, n: 'Amante', s: 'Encontro', t: 'Você e alguém escolhem em segredo: rosa ou espinho.' },
    noiva: { x: 2, n: 'Noiva', s: 'Buquê', t: 'Cure 1 vida de outro jogador. Ele não pode te atacar até seu próximo turno.' },
    abandonada: { x: 2, n: 'Abandonada', s: 'Rancor', t: 'Cause 1 de dano. Se a pessoa te causou dano desde seu último turno, cause 2.' },
    lamina: { n: 'Lâmina Amaldiçoada', c: 2, t: 'Seu próximo ataque causa +1 de dano.' },
    eclipse: { n: 'Eclipse', c: 2, t: 'Escolha dois jogadores. Eles trocam de mão.' },
    coracao: { n: 'Coração Roubado', c: 2, t: 'Ganhe 1 vida. Não há limite.' },
    escudo: { n: 'Escudo do Cavaleiro', c: 3, t: 'O próximo ataque ou habilidade de outro jogador contra você falha.' },
    ampulheta: { n: 'Ampulheta', c: 3, t: 'Neste turno, faça 2 ações.' },
    ganancia: { n: 'Ganância', c: 3, t: 'Escolha: puxe 2 personagens ou roube 1 carta da mão de alguém.' },
    duelo: { n: 'Duelo', c: 3, t: 'Escolha dois jogadores, pode ser você. Os dois jogam o dado. O maior decide: o outro perde 1 carta ou 1 vida.' },
    roleta: { n: 'Roleta do Diabo', c: 3, t: 'O dado roda a mesa, começando por você. O primeiro a tirar 1 perde 1 vida.' },
    mascara: { n: 'Máscara do Cujo', c: 3, t: 'Na próxima vez que o Cujo agir, você escolhe o alvo.' },
    chantagem: { n: 'Marionete', c: 4, t: 'Escolha um jogador. Você decide a próxima ação dele.' },
    julgamento: { n: 'Julgamento', c: 4, off: 1, t: 'No 3, todos apontam para alguém. O mais votado perde 1 vida. No empate, todos os empatados perdem.' },
    volta: { n: 'Volta do Além', c: 4, t: 'Reviva um morto com 1 vida e 1 personagem. Pode ser você mesmo, se comprou a carta antes de morrer.' },
    troca: { n: 'Troca de Corpos', c: 5, t: 'Troque sua quantidade de vidas com a de outro jogador.' },
    cartaamor: { x: 2, n: 'Carta de Amor', c: 2, t: 'Escolha um jogador. Ele te mostra a intenção em segredo ou te dá 2 moedas.' },
    anel: { x: 2, n: 'Anel de Noivado', c: 3, t: 'Escolha um jogador e role o dado. Por esse número de rodadas, um não causa dano no outro.' },
    ciumes: { x: 2, n: 'Ciúmes', c: 3, t: 'Até seu próximo turno, sempre que alguém ganhar vida, você ganha 1 também.' },
    rosanegra: { x: 2, n: 'Rosa Negra', c: 4, re: 1, t: 'Guarde na mão. Se alguém te matar, essa pessoa perde 3 vidas.' }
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
    par: { x: 2, n: 'Par Perfeito', t: 'Todos apontam para alguém ao mesmo tempo. Dois precisam apontar um para o outro.' },
    toxico: { x: 2, n: 'Amor Tóxico', t: 'Dois jogadores precisam causar dano um no outro nesta rodada.' },
    partido: { x: 2, n: 'Coração Partido', t: 'No fim, alguém dá a mão inteira para outro, com pelo menos 2 cartas. Depois, puxa 1.' },
    adoracao: { x: 2, n: 'Adoração', t: 'No fim, todos precisam dar 1 vida ao Cujo. Ele fica com elas.' }
  };
  // do mais leve ao pior
  const J = [null,
    { id: 'arrastado', n: 'Arrastado', t: 'Perca o próximo turno.' }, { id: 'fome', n: 'Fome', t: 'Perca a mão inteira e puxe 1 personagem.' },
    { id: 'mordida', n: 'Mordida', t: 'Perca 1 vida.' }, { id: 'sussurro', n: 'Sussurro', t: 'O Cujo revela sua intenção secreta. Se todos já sabem, perca 1 vida.' },
    { id: 'escolha', n: 'Escolha Cruel', t: 'Perca 2 vidas. Ou aponte alguém, e cada um perde 1.' }, { id: 'dilacerar', n: 'Dilacerar', t: 'Perca 2 vidas.' }];
  // Intenções secretas: só contam no Ritual
  const left = (S, i) => (i + 1) % S.n, right = (S, i) => (i + S.n - 1) % S.n, deads = S => S.p.filter(p => p.dead).length;
  const I = {
    vinganca: { n: 'Vingança', t: 'O jogador à sua esquerda precisa estar morto.', f: (S, i) => S.p[left(S, i)].dead, who: left },
    juramento: { n: 'Juramento', t: 'O jogador à sua direita precisa estar vivo.', f: (S, i) => !S.p[right(S, i)].dead, who: right },
    sede: { n: 'Sede de Sangue', t: 'Você precisa ter matado alguém.', f: (S, i) => S.p[i].kills > 0 },
    cobica: { n: 'Cobiça', t: 'Termine com 6 moedas ou mais.', f: (S, i) => S.p[i].coins >= 6 },
    vaidade: { n: 'Vaidade', t: 'Termine com 6 vidas ou mais.', f: (S, i) => S.p[i].hp >= 6 },
    segredos: { n: 'Segredos', t: 'Termine com pelo menos 1 especial na mão.', f: (S, i) => S.p[i].hand.some(c => C[c.id].c) },
    massacre: { n: 'Massacre', t: 'Pelo menos 2 jogadores precisam estar mortos.', f: S => deads(S) >= 2 },
    heresia: { n: 'Heresia', t: 'Pelo menos 2 objetivos da rodada precisam ter falhado.', f: S => (S.fails || 0) >= 2 },
    ruina: { n: 'Ruína', t: 'O Cujo precisa ter perdido pelo menos 5 vidas, ou já ter morrido.', f: S => !!S.ck || S.cujo <= S.cujoMax - 5 },
    martirio: { n: 'Martírio', t: 'Termine com 2 vidas ou menos.', f: (S, i) => S.p[i].hp <= 2 },
    obsessao: { n: 'Obsessão', t: 'Termine com 4 cartas ou mais na mão.', f: (S, i) => S.p[i].hand.length >= 4 },
    piedade: { n: 'Piedade', t: 'Precisa haver mais vivos do que mortos.', f: S => deads(S) < S.n - deads(S) },
    infiel: { x: 2, n: 'Infiel', t: 'Cause dano em todos os outros jogadores. Com 6 na mesa, bastam 4.', f: (S, i) => (S.p[i].hz || []).length >= Math.min(S.n - 1, 4) },
    fidelidade: { x: 2, n: 'Fidelidade', t: 'O primeiro jogador que você atacou precisa terminar vivo.', f: (S, i) => S.p[i].pa != null && !S.p[S.p[i].pa].dead },
    interesseiro: { x: 2, n: 'Interesseiro', t: 'Termine com mais moedas que todos os outros.', f: (S, i) => S.p.every((q, j) => j === i || q.coins < S.p[i].coins) },
    desapego: { x: 2, n: 'Desapego', t: 'Termine sem nenhum especial na mão e sem moedas.', f: (S, i) => !S.p[i].coins && !S.p[i].hand.some(c => C[c.id].c) }
  };
  const done = (S, i) => !S.p[i].it || !!I[S.p[i].it].f(S, i);
  const tem = (T, ex) => Object.keys(T).filter(k => !T[k].off && (!T[k].x || ex.includes(T[k].x)));
  const NAMES = ['Você', 'Berta', 'Otto', 'Isolda', 'Gaspar', 'Morgana'];

  function create(n, hp = 5, ex = []) {
    const CHAR = tem(C, ex).filter(i => !C[i].c), SPEC = tem(C, ex).filter(i => C[i].c);
    const S = { v: 1, u: 0, n, round: 1, ph: 'obj', i: 0, start: 0, roller: 0, seals: [], cujo: n + 2, cujoMax: n + 2, log: [], end: null, mask: null, F: {}, ex: [...ex] };
    const mk = id => ({ u: ++S.u, id });
    S.deck = shuf(CHAR.flatMap(id => Array.from({ length: C[id].rare ? 1 : C[id].q || 4 }).map(() => mk(id)))); S.sdeck = shuf(SPEC.flatMap(id => [mk(id), mk(id)]));
    S.odeck = shuf(tem(O, ex)); S.grave = S.deck.splice(0, 4); S.shop = S.sdeck.splice(0, 3); S.obj = null;
    S.p = Array.from({ length: n }, (_, i) => ({ n: `‹${i}›`, hp, hand: S.deck.splice(0, 3), coins: 1, dead: false, blade: 0, skip: 0, hij: null, hate: Array(n).fill(0), ag: .6 + rnd() * .8, co: .3 + rnd() * .7, kills: 0, st: [0, 0, 0, 0] }));
    const its = shuf(tem(I, ex).filter(k => n > 3 || !['massacre', 'piedade'].includes(k))); S.p.forEach((p, i) => p.it = its[i]); S.fails = 0;
    S.start = ri(n); S.roller = (S.start + n - 1) % n; return S;
  }
  const alive = S => S.p.map((_, i) => i).filter(i => !S.p[i].dead);
  const others = (S, i) => alive(S).filter(j => j !== i);
  const N = (S, i) => i === 'cujo' ? 'o Cujo' : S.p[i].n, ob = (S, i) => i === 'cujo' ? 'o Cujo' : `«${i}»`;
  const order = (S, from) => { const a = []; for (let k = 0; k < S.n; k++) { const j = (from + k) % S.n; if (!S.p[j].dead) a.push(j); } return a; };
  const effGrave = S => { for (let k = S.grave.length - 1; k >= 0; k--) if (S.grave[k].id !== 'necromante') return S.grave[k].id; return null; };
  // Espinhos e Rosas: quem não pode causar dano em quem (Anel de Noivado, Buquê)
  const noivos = (S, i, t) => alive(S).length > 2 && (S.an || []).some(x => (x.a === i && x.b === t) || (x.a === t && x.b === i));
  const veda = (S, i, t) => t !== 'cujo' && (noivos(S, i, t) || (S.p[i].nb || []).includes(t));
  const alvos = (S, i) => [...others(S, i).filter(j => !veda(S, i, j)), ...(S.F.cdead ? [] : ['cujo'])];
  function usable(S, i, id) {
    if (C[id].re) return false; const o = others(S, i);
    if (id === 'necromante') { const e = effGrave(S); return !!e && !C[e].re && usable(S, i, e); }
    if (id === 'metamorfo') return o.some(j => S.p[j].hand.length);
    if (id === 'volta') return S.p.some(p => p.dead);
    if (['vampiro', 'papao', 'abandonada'].includes(id)) return alvos(S, i).length > 0;
    if (id === 'duende') return o.some(j => S.p[j].coins);
    return o.length > 0;
  }

  // Penitência: cartas que os outros usaram nesta rodada
  const usadas = (S, i) => [...new Set((S.F.cards || []).filter(c => c.by !== i && c.id !== 'sacerdote').map(c => c.id))].filter(id => usable(S, i, id));

  async function run(S, io) { while (!S.end) { io.save && io.save(S); await step(S, io); } io.save && io.save(S); return S; }

  async function step(S, io) {
    const fx = (m, o = {}) => { S.log.push(m); if (S.log.length > 120) S.log.shift(); return io.fx({ m, ...o }); };
    const ask = (i, q) => io.ask(i, q);
    const pick = async (i, key, title, opts, x = {}) => ask(i, { t: 'pick', key, title, opts, ...x });
    const popt = l => l.map(j => j === 'cujo' ? { v: 'cujo', l: 'O Cujo', p: 'cujo' } : { v: j, l: S.p[j].n, p: j });
    const roll = () => 1 + ri(6), P = i => S.p[i], over = () => !!S.end;

    function drawChar(i, n = 1) { while (n-- > 0) { if (!S.deck.length) S.deck = shuf(S.grave.splice(0)); const c = S.deck.pop(); if (!c) return; P(i).hand.push(c); } }
    const bury = c => C[c.id].c ? S.sdeck.unshift(c) : S.grave.push(c);
    function check(fim) { // fim: a rodada acabou, e só aí o Ritual acontece
      if (S.end || S.sus) return; const a = alive(S);
      if (!a.length) S.end = { w: 'cujo', p: [] }; else if (a.length === 1) S.end = { w: 'pacto', p: a };
      else if (fim && S.seals.length >= 3 && S.round > (S.rt || 0) && (S.fallen || S.p.some(p => p.dead))) { const w = a.filter(i => done(S, i)); S.end = w.length ? { w: 'ritual', p: w } : { w: 'cujo', rit: 1, p: [] }; }
    }
    const mark = (k, i) => { const l = S.F[k] = S.F[k] || []; if (!l.includes(i)) l.push(i); };
    const sc = (i, k, n) => { const p = P(i); (p.st = p.st || [0, 0, 0, 0])[k] += n; }; // placar da partida: dano causado, dano tomado, moedas gastas, moedas ganhas
    async function lose(i, n, by = null, sac) { // perde vida, sem reação
      const p = P(i); if (p.dead || n <= 0) return 0; const d = Math.min(n, p.hp); p.hp -= d; mark('lost', i); if (!sac) sc(i, 1, d); if (by != null && by !== 'cujo' && by !== i) sc(by, 0, d);
      if (by != null && by !== 'cujo' && by !== i) { p.hate[by] += d * 1.5; (p.dn = p.dn || {})[by] = S.tc || 0; const h = P(by).hz = P(by).hz || []; if (!h.includes(i)) h.push(i); (S.F.dm = S.F.dm || []).push(by + '>' + i); }
      await fx(`${p.n} perde ${d} ${d > 1 ? 'vidas' : 'vida'}.`, { hurt: i, d });
      if (p.hp <= 0) {
        const rn = by != null && by !== i ? take(i, c => c.id === 'rosanegra') : null, vt = take(i, c => c.id === 'volta'); p.dead = true; p.hand.splice(0).forEach(bury); p.blade = p.sh = p.ex = 0; p.hij = null; p.cu = 0; p.skip = 0; S.F.died = 1; if (S.fallen) S.F.sg = 1; S.fallen = 1; if (by != null && by !== 'cujo' && by !== i) P(by).kills = (P(by).kills || 0) + 1; S.F.victims = [...(S.F.victims || []), i];
        let m = `${p.n} morreu.`; if (by != null && by !== 'cujo' && by !== i && p.coins) { P(by).coins += p.coins; sc(by, 3, p.coins); m += ` ${N(S, by)} fica com ${p.coins} ${p.coins > 1 ? 'moedas' : 'moeda'}.`; } p.coins = 0;
        await fx(m, { die: i });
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
        if (S.seals.length >= 3 && !S.F.sg && P(i).dead && alive(S).length > 1) { S.F.sg = 1; await fx('O sangue foi derramado. O Ritual começou e acaba no fim desta rodada!', { big: 1, cj: 1, sang: 1 }); }
        if (!S._lk) await flecha(i, d, by, sac);
        check(); return d;
      }
      if (!S._lk) await flecha(i, d, by, sac);
      return d;
    }
    async function flecha(i, d, by, sac) { // Cupido: o dano em um acerta o outro, uma vez só
      const l = S.li; if (sac || !l || (l.a !== i && l.b !== i)) return; const j = l.a === i ? l.b : l.a; if (P(j).dead) return;
      S._lk = 1; await fx(`A flecha do Cupido leva o dano até ${ob(S, j)}.`, { card: 'cupido', b: j }); await lose(j, d, by === j ? null : by); S._lk = 0;
    }
    async function ciumes(i) { for (const j of alive(S)) if (j !== i && P(j).ci && !over()) { P(j).hp++; await fx(`${N(S, j)} morre de ciúmes e ganha 1 vida.`, { heal: j, d: 1 }); } }
    async function damage(i, n, by, passed) { // dano de ataque: o Humano pode passar
      const p = P(i); if (p.dead || over()) return 0; const pes = typeof by === 'number' && by !== i;
      if (pes && !passed && P(by).pa == null) P(by).pa = i;
      if (pes && veda(S, by, i)) { await fx(noivos(S, by, i) ? `O Anel de Noivado protege ${ob(S, i)} de ${ob(S, by)}.` : `Pelo Buquê, ${ob(S, by)} não pode atacar ${ob(S, i)}.`, { card: noivos(S, by, i) ? 'anel' : 'noiva', b: i }); return 0; }
      if (by !== 'cujo' && by !== i && await blocked(i, by)) return 0;
      if (!passed && p.hand.some(c => c.id === 'humano') && others(S, i).length) { // só quem vai sofrer o dano pode reagir
        const t = await pick(i, 'humano', `${by === 'cujo' ? 'O Cujo' : N(S, by)} vai causar ${n} de dano em você. Usar o Humano e passar para quem?`, [...popt(others(S, i)), { v: null, l: 'Aceitar o dano' }], { n, by });
        if (t != null) {
          S.F.used = 1; mark('ab', i); const c = take(i, c => c.id === 'humano'); await fx(`${p.n} usa o Humano e passa o dano para ${ob(S, t)}.`, { card: 'humano', a: i, b: t });
          const x = await cursed(i, 'Humano'); bury(c); drawChar(i);
          if (!x) { P(t).hate[i] += 1; return damage(t, n, by, true); }
        }
      }
      return lose(i, n, by);
    }
    async function hitCujo(i, n) {
      if (S.F.cdead) return; const d = Math.min(n, S.cujo); S.cujo -= d; S.F.cd = (S.F.cd || 0) + d; sc(i, 0, d); if (!P(i).dead) { P(i).coins += d; sc(i, 3, d); } await fx(`O Cujo perde ${d} ${d > 1 ? 'vidas' : 'vida'}, e ${ob(S, i)} ganha ${d} ${d > 1 ? 'moedas' : 'moeda'}.`, { hurt: 'cujo', d });
      if (S.cujo <= 0) { S.F.cdead = 1; const p = P(i); p.hp += 2; p.coins += 4; sc(i, 3, 4); drawChar(i); S.dom = i; S.ck = 1; await fx(`${p.n} matou o Cujo e ganha 2 vidas, 4 moedas e 1 personagem! Na próxima rodada, escolhe quem ele ataca.`, { heal: i, d: 2, big: 1 }); await ciumes(i); }
    }
    const take = (i, f) => { const h = P(i).hand, k = h.findIndex(f); return k < 0 ? null : h.splice(k, 1)[0]; };
    async function cursed(i, nome) { // maldição da Bruxa: vale para a próxima habilidade de personagem
      if (!P(i).cu) return false; P(i).cu = 0; await fx(`A maldição da Bruxa pega ${ob(S, i)}: ${nome} falha.`, { card: 'bruxa', b: i }); return true;
    }
    async function blocked(i, by) { // Escudo do Cavaleiro: gasta no primeiro ataque ou habilidade de outro jogador
      const p = P(i); if (!p.sh) return false; p.sh--; await fx(`O Escudo do Cavaleiro protege ${ob(S, i)} de ${ob(S, by)}.`, { card: 'escudo', b: i }); return true;
    }
    const pay = p => { const b = p.blade; p.blade = 0; return b; };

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
        case 'noiva': if (P(t).dead) break; P(t).hp++; if (t !== i) { (P(t).nb = P(t).nb || []).push(i); P(t).hate[i] = Math.max(0, P(t).hate[i] - 1); } await fx(`${N(S, t)} ganha 1 vida${t === i ? '' : ` e não pode atacar ${ob(S, i)}`}.`, { heal: t, d: 1 }); await ciumes(t); break;
        case 'amante': {
          if (P(t).dead || await blocked(t, i)) break; const op = [{ v: 'rosa', l: 'Rosa', card: 'rosa' }, { v: 'espinho', l: 'Espinho', card: 'espinho' }], ask2 = (q, eu, ele) => pick(q, 'encontro', `Encontro com ${ob(S, ele)}. Escolha em segredo: rosa ou espinho?`, op, { eu, ele });
          const [a, b] = await Promise.all([ask2(d, i, t), ask2(t, t, i)]); await fx(`Encontro: ${N(S, i)} escolheu ${a}, e ${ob(S, t)} escolheu ${b}.`, { slow: 1, big: 1 });
          if (a === 'rosa' && b === 'rosa') { for (const j of [i, t]) { P(j).hp += 2; await fx(`${N(S, j)} ganha 2 vidas.`, { heal: j, d: 2 }); await ciumes(j); } P(t).hate[i] = Math.max(0, P(t).hate[i] - 2); p.hate[t] = Math.max(0, p.hate[t] - 2); }
          else if (a !== b) { const e = a === 'espinho' ? i : t, v = e === i ? t : i; P(e).coins += 3; sc(e, 3, 3); await fx(`${N(S, e)} trai ${ob(S, v)} e ganha 3 moedas.`, { a: e }); P(v).hate[e] += 2; await lose(v, 1, e); }
          else { S.sus = 1; await lose(i, 2, t); if (!P(t).dead) await lose(t, 2, i); S.sus = 0; check(); }
          break; }
        case 'dragao': S.F.hit = 1; for (const j of order(S, i + 1)) if (j !== i && !over()) await damage(j, 1, i); if (!over()) await hitCujo(i, 1); if (!over() && !p.dead) { p.hp += 2; await fx(`${p.n} ganha 2 vidas.`, { heal: i, d: 2 }); await ciumes(i); } break;
        case 'mago': { const c = []; for (let k = 0; k < 3; k++) { if (!S.deck.length) S.deck = shuf(S.grave.splice(0)); if (S.deck.length) c.push(S.deck.pop()); } if (!c.length) break; const u = await pick(d, 'mago', `Usar qual agora?${c.some(x => !usable(S, i, x.id)) ? ' A que não der para usar vai para a mão.' : ''}`, c.map(x => ({ v: x.u, l: C[x.id].n, card: x.id })), { i });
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
        case 'sacerdote': if (P(t).dead) break; P(t).hp++; if (t !== i) P(t).hate[i] = Math.max(0, P(t).hate[i] - 2); await fx(`${N(S, t)} ganha 1 vida.`, { heal: t, d: 1 }); await ciumes(t); break;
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
        case 'volta': { const q = P(t); if (!q.dead) break; q.dead = false; q.hp = 1; q.hate.fill(0); drawChar(t); await fx(`${q.n} volta do além com 1 vida e 1 personagem!`, { heal: t, d: 1, big: 1 }); break; }
        case 'troca': if (!P(t).dead) { [p.hp, P(t).hp] = [P(t).hp, p.hp]; P(t).hate[i] += 2; await fx(`${p.n} troca de vida com ${ob(S, t)}. Agora ${ob(S, i)} tem ${p.hp}, e ${ob(S, t)}, ${P(t).hp}.`, { slow: 1 }); } break;
      }
    }
    const desc = ev => `${C[ev.id].n}${ev.t != null && ev.id !== 'ganancia' ? ` ${ev.t === 'cujo' ? 'no Cujo' : 'em ' + ob(S, ev.t)}${ev.t2 != null ? ` e ${ob(S, ev.t2)}` : ''}` : ''}`;
    async function use(i, u, d) {
      const c = take(i, c => c.u === u), id = c.id; S.F.used = 1; if (!C[id].c) mark('ab', i); const ev = await prep(id, i, d);
      if (!ev.id) { await fx(`${N(S, i)} usa o Metamorfo, mas não acha nada para copiar.`, { card: id, a: i }); bury(c); drawChar(i); return; }
      await fx(ev.via === 'sacerdote' ? `${N(S, i)} usa a Penitência e repete ${desc(ev)}.` : ev.via ? `${N(S, i)} usa ${C[id].n} como ${desc(ev)}.` : `${N(S, i)} usa ${desc(ev)}.`, { card: ev.id, a: i, b: ev.t });
      const x = !C[id].c && await cursed(i, C[ev.id].n); if (!x) { (S.F.cards = S.F.cards || []).push({ by: i, id: ev.id }); await apply(ev, i, d); }
      if (id === 'dragao') S.out = 1; else bury(c); // o Dragão usado sai do jogo
      if (ev.via === 'necromante' && ev.id === 'dragao') { const k = S.grave.findIndex(c => c.id === 'dragao'); if (k >= 0) { S.grave.splice(k, 1); S.out = 1; } }
      if (over()) return; if (!C[id].c && !P(i).dead) drawChar(i);
    }
    function legal(i) {
      const p = P(i), a = others(S, i).filter(t => !veda(S, i, t)).map(t => ({ k: 'atk', t })); if (!S.F.cdead) a.push({ k: 'atk', t: 'cujo' });
      a.push({ k: 'coin' }, { k: 'draw' }); p.hand.forEach(c => usable(S, i, c.id) && a.push({ k: 'use', u: c.u, id: c.id })); S.shop.forEach((c, x) => p.coins >= C[c.id].c && p.br !== S.round && a.push({ k: 'buy', x, id: c.id })); return a;
    }

    // quem está com o dado aperta para rolar; os outros veem quem é
    const rolar = (i, title, o) => pick(i, 'rolar', title, [{ v: 1, l: 'Rolar o dado' }], { o });

    // Noite da Sorte: a cada 3 rodadas, todos os vivos e o Cujo rolam; o maior ganha
    async function luck() {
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

    // ---- fases
    if (S.ph === 'obj') {
      S.F = {}; if (S.cujo <= 0) { S.cujo = S.cujoMax; await fx('O Cujo voltou com a vida cheia.'); }
      S.obj = S.seals.length < 3 && S.odeck.pop() || null; S.ph = 'turn'; S.i = 0; while (S.p[S.start].dead) S.start = (S.start + 1) % S.n;
      let nw = ''; if (S.round > 1 && S.sdeck.length) { const c = S.sdeck.pop(); S.shop.push(c); nw = ` Nova carta na loja: ${C[c.id].n}.`; } // a cada rodada entra uma especial
      // com 3 selos não abre objetivo: só falta o sangue
      if (S.obj) await fx(`Rodada ${S.round}. Objetivo: ${O[S.obj].n}.${nw}`, { obj: S.obj, slow: 1 }); else await fx(S.fallen || S.p.some(p => p.dead) ? `Rodada ${S.round}, a última! No fim dela, o Ritual decide quem vence.${nw}` : `Rodada ${S.round}. Os 3 selos estão prontos, falta uma morte.${nw}`, { slow: 1, big: 1 }); if (S.round % 3 === 0) { S.F.nt = 1; await fx('A Noite da Sorte chegou.', { noite: 1 }); await luck(); S.F.nt = 0; } return;
    }
    if (S.ph === 'turn') {
      if (S.i >= S.n) { S.ph = 'cujo'; return; }
      const i = (S.start + S.i) % S.n, p = P(i); S.i++;
      if (S.tn !== S.round * 10 + i) { S.tn = S.round * 10 + i; S.tc = (S.tc || 0) + 1; p.l0 = p.l1 || 0; p.l1 = S.tc; p.ci = 0; if (S.li && S.li.by === i) S.li = null; S.p.forEach(q => { if (q.nb) q.nb = q.nb.filter(j => j !== i); }); }
      if (p.dead) return;
      if (p.skip) { p.skip = 0; await fx(`${p.n} foi arrastado e perde o turno.`, { turn: i }); return; }
      let d = i; if (p.hij != null) { if (!P(p.hij).dead) d = p.hij; p.hij = null; }
      const a = await ask(d, { t: 'action', as: i, legal: legal(i).filter(x => d === i || x.k !== 'buy' && (x.k !== 'use' || !C[x.id].c)) });
      if (d !== i) await fx(`${N(S, d)} decide por ${ob(S, i)}.`, { turn: i });
      if (a.k === 'atk') { const n = 1 + pay(p); await fx(`${p.n} ataca ${ob(S, a.t)}.`, { a: i, b: a.t, atk: 1 }); if (a.t === 'cujo') await hitCujo(i, n); else { S.F.hit = 1; await damage(a.t, n, i); } }
      if (a.k === 'coin') { p.coins += 2; sc(i, 3, 2); await fx(`${p.n} junta 2 moedas.`, { a: i }); }
      if (a.k === 'draw') { drawChar(i); await fx(`${p.n} pega 1 personagem.`, { a: i }); }
      if (a.k === 'buy') { const c = S.shop[a.x]; p.coins -= C[c.id].c; sc(i, 2, C[c.id].c); p.hand.push(c); S.shop.splice(a.x, 1); S.F.used = 1; p.br = S.round; S.i--; await fx(`${p.n} compra ${C[c.id].n}.`, { card: c.id, a: i }); }
      if (a.k === 'use') { const sp = C[p.hand.find(c => c.u === a.u).id].c; await use(i, a.u, d); if (sp && !p.dead && !over()) { S.i--; check(); return; } } // especial não gasta a ação
      if (a.k !== 'buy' && p.ex && !p.dead && !over()) { p.ex--; S.i--; } // Ampulheta: mais uma ação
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
        const g = {}, k = a.length; await Promise.all(a.map(async i => { g[i] = P(i).coins ? await pick(i, 'dizimo', `Dízimo: entregar quantas moedas? O grupo precisa de ${k}. Se não chegar, ninguém perde.`, Array.from({ length: Math.min(k, P(i).coins) + 1 }, (_, v) => ({ v, l: v === 0 ? 'Nenhuma' : `${v} ${v > 1 ? 'moedas' : 'moeda'}` })), {}) : 0; }));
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
      if (S.obj === 'confissao') { // em ordem: o primeiro que aceitar basta
        const l = a.filter(i => !P(i).pub); S.F.ok = !l.length;
        for (const i of l) if (await pick(i, 'confissao', `Confissão: revelar sua intenção, ${I[P(i).it].n}, para a mesa? Se ninguém revelar, falha.`, [{ v: 1, l: 'Revelar' }, { v: 0, l: 'Ficar quieto' }], {})) { P(i).pub = 1; S.F.ok = 1; await fx(`${N(S, i)} confessa: a intenção é ${I[P(i).it].n}.`, { a: i, big: 1 }); break; }
      }
      check(); return;
    }
    if (S.ph === 'cujo') {
      S.ph = 'gift'; if (S.F.cdead) { await fx('O Cujo está morto e não age nesta rodada.'); return; }
      while (P(S.roller).dead) S.roller = (S.roller + 1) % S.n;
      let extra = S.F.two ? 1 : 0; for (let again = true, g = 0; again && !over() && g < 9; g++) {
        again = false; while (P(S.roller).dead) S.roller = (S.roller + 1) % S.n; let t; const a = alive(S);
        const mk = S.mask != null && !P(S.mask).dead, dm = !mk && S.dom != null && !P(S.dom).dead, qm = mk ? S.mask : S.dom;
        if (mk || dm) { t = await pick(qm, 'mascara', mk ? 'Máscara do Cujo: quem ele ataca?' : 'Você domou o Cujo. Quem ele ataca?', popt(a), mk ? {} : { dm: 1 }); await fx(`${N(S, qm)} aponta ${ob(S, t)} para o Cujo.`, mk ? { card: 'mascara' } : { big: 1, cj: 1 }); if (dm) S.dom = null; }
        else { await rolar(S.roller, 'Você rola pelo Cujo. Primeiro dado: quem ele ataca? O número conta os vivos a partir da sua esquerda.', 'rola o dado do Cujo: quem ele ataca?'); const r = roll(), l = [...order(S, S.roller + 1)]; t = l[(r - 1) % l.length]; await fx(`O Cujo age. ${N(S, S.roller)} tira ${r}: o alvo é ${ob(S, t)}.`, { dice: [r], cujo: 1, b: t, by: S.roller, lb: 'Quem o Cujo ataca?', count: Array.from({ length: r }, (_, k) => l[k % l.length]) }); }
        S.mask = null; await rolar(S.roller, `Você rola pelo Cujo. Segundo dado: o que acontece com ${ob(S, t)}? Quanto maior, pior.`, `rola o dado do Cujo: o que acontece com ${ob(S, t)}?`); const r = roll(), e = J[r], p = P(t), v0 = (S.F.victims || []).length; await fx(`${e.n} em ${ob(S, t)}: ${e.t[0].toLowerCase() + e.t.slice(1)}`, { dice: [r], j: e.id, b: t, slow: 1, by: S.roller, lb: `O que acontece com ${ob(S, t)}?` });
        if (e.id === 'arrastado') p.skip = 1;
        if (e.id === 'sussurro') { if (p.pub) await damage(t, 1, 'cujo'); else { p.pub = 1; await fx(`O Cujo sussurra um segredo para a mesa: ${ob(S, t)} tem a intenção ${I[p.it].n}.`, { big: 1, cj: 1 }); } }
        if (e.id === 'fome') { p.hand.splice(0).forEach(bury); drawChar(t); }
        if (e.id === 'mordida') await damage(t, 1, 'cujo'); if (e.id === 'dilacerar') await damage(t, 2, 'cujo');
        if (e.id === 'escolha') { const o = others(S, t), x = await pick(t, 'escolha', 'Escolha Cruel: aponte alguém e cada um perde 1, ou perca 2 sozinho.', [...popt(o), { v: null, l: 'Perder 2 sozinho' }], {}); if (x == null) await damage(t, 2, 'cujo'); else { P(x).hate[t] += 2; await fx(`${p.n} aponta ${ob(S, x)}.`); await damage(t, 1, 'cujo'); if (!over()) await damage(x, 1, 'cujo'); } }
        if ((S.F.victims || []).length > v0 && !over()) { again = true; await fx('Frenesi! O Cujo joga de novo.', { big: 1 }); }
        if (!again && extra && !over()) { extra--; again = true; await fx('O Cujo ganhou a Noite da Sorte e ataca de novo.', { big: 1, cj: 1 }); }
      }
      S.dom = null; check(); return;
    }
    if (S.ph === 'seal') {
      const F = S.F, k = S.obj; if (k) {
        const ok = { oferenda: F.ok, sacrificio: F.ok, cacada: F.cd >= 3 || F.cdead, vontade: F.died, jejum: !F.used, tregua: !F.hit, dizimo: F.ok, confissao: F.ok, par: F.ok, partido: F.ok, adoracao: F.ok, toxico: (F.dm || []).some(x => (F.dm || []).includes(x.split('>').reverse().join('>'))), banquete: alive(S).every(i => (F.ab || []).includes(i)), discordia: (F.lost || []).length >= (S.n > 3 ? 3 : 2) }[k];
        if (ok) { S.seals.push(k); if (S.seals.length === 3) S.rt = S.round; await fx(`${O[k].n} ${['sacrificio', 'jejum', 'dizimo', 'banquete', 'par', 'toxico', 'partido'].includes(k) ? 'cumprido' : 'cumprida'}! O grupo tem ${S.seals.length} ${S.seals.length > 1 ? 'selos' : 'selo'}.`, { seal: 1, slow: 1 }); if (S.seals.length === 3) await fx(S.fallen || S.p.some(p => p.dead) ? 'O Ritual começou! Vocês têm só MAIS UMA rodada.' : 'Os selos foram concluídos, mas o ritual pede por sangue. ELIMINE um jogador!', { big: 1, cj: 1, sang: 1 }); } else { S.odeck.unshift(k); S.fails = (S.fails || 0) + 1; await fx(`${O[k].n} falhou.`, { slow: 1 }); }
      }
      if (S.an) { const v = alive(S); S.an.forEach(x => x.n--); const f = S.an.filter(x => x.n <= 0 && !P(x.a).dead && !P(x.b).dead); S.an = S.an.filter(x => x.n > 0 && !P(x.a).dead && !P(x.b).dead && v.length > 2); for (const x of f) await fx(`O noivado de ${ob(S, x.a)} e ${ob(S, x.b)} acabou.`); }
      check(true); S.round++; S.ph = 'obj'; S.roller = (S.roller + 1) % S.n; S.p.forEach(p => p.hate = p.hate.map(x => x * .75));
    }
  }

  // ---- bots: só usam o que um jogador veria
  const nz = k => (rnd() - .5) * k;
  // vontade de cooperar: corre para o selo se já cumpriu, atrasa se não
  const coo = (S, i) => { const p = S.p[i]; if (p.it === 'heresia' && (S.fails || 0) < 2) return .05; if (S.seals.length < 2 || !p.it) return p.co; return done(S, i) ? Math.min(1, p.co + .4) : p.co * .35; };
  function want(S, i, t) { const p = S.p[i], q = S.p[t], a = others(S, i).map(j => S.p[j].hp), av = a.reduce((x, y) => x + y, 0) / a.length; return p.hate[t] + (q.hp - av) * .7 + q.coins * .15 + q.hand.length * .1 + nz(1.6) + (p.it === 'vinganca' && t === left(S, i) ? 2 : 0) - (p.it === 'juramento' && t === right(S, i) ? 4 : 0) + (q.pub && S.seals.length > 1 && done(S, t) ? 1.3 : 0) + (p.it === 'massacre' && deads(S) < 2 ? .6 : 0) + (p.it === 'sede' && !p.kills ? (q.hp <= 1 ? 2 : .4) : 0) - (p.it === 'piedade' && deads(S) >= 1 && q.hp <= 2 ? 2 : 0) + (p.it === 'infiel' && !(p.hz || []).includes(t) ? 1.6 : 0) - (p.it === 'fidelidade' && p.pa === t ? 5 : 0) + (p.it === 'interesseiro' && q.coins >= p.coins ? .8 : 0) - (veda(S, i, t) ? 6 : 0) + (S.obj === 'toxico' && (S.F.dm || []).includes(t + '>' + i) ? 2 * coo(S, i) : 0) - (q.hand.some(c => c.id === 'rosanegra') && q.hp <= 1 && p.hp <= 3 && rnd() < .3 ? 2 : 0); }
  function victim(S, i, l, d = 1) { return l.map(t => [t, want(S, i, t) + (S.p[t].hp <= d ? 2.5 + (S.obj === 'vontade' ? 3 : 0) : 0)]).sort((a, b) => b[1] - a[1])[0][0]; }
  function worth(S, i, id) {
    const p = S.p[i], o = others(S, i), mx = Math.max(...o.map(j => S.p[j].hp)), peace = S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0, kill = d => o.some(j => S.p[j].hp <= d) ? 2.5 : 0;
    switch (id) {
      case 'bruxa': return 3.1;
      case 'cupido': return 2.7 + (p.it === 'infiel' ? 1 : 0); case 'amante': return 3.6 + (p.hp < 3 ? .8 : 0) - (p.hp <= 2 ? .5 : 0); case 'noiva': return 3 + (p.hp < 4 ? .8 : 0);
      case 'abandonada': { const rv = o.filter(j => !veda(S, i, j) && ((p.dn || {})[j] ?? -1) >= (p.l0 || 0)); return 2.9 + (rv.length ? 1.9 : 0) + (rv.some(j => S.p[j].hp <= 2) ? 2.5 : kill(1 + p.blade)) + p.blade - peace; }
      case 'cartaamor': return 3.5; case 'anel': return (p.hp < 4 ? 3.9 : 3.2) - (o.length < 2 ? 9 : 0); case 'ciumes': return p.ci ? 0 : 3.1 + o.length * .25; case 'rosanegra': return p.hp <= 3 ? 5 : 4.2;
      case 'vampiro': return 3.7 + kill(1 + p.blade) + (p.hp < 3 ? 1.5 : 0) + p.blade - peace; case 'papao': return p.hp > 1 ? 2.2 + kill(2 + p.blade) + (S.cujo <= 2 && !S.F.cdead ? 4 : 0) + p.ag - peace : -5;
      case 'dragao': { const k = o.filter(j => S.p[j].hp <= 1).length; return 4.6 + k * 2.4 + o.length * .4 + (k === o.length ? 12 : 0) + (S.cujo <= 1 && !S.F.cdead ? 3 : 0) - peace; }
      case 'duende': { const k = o.filter(j => S.p[j].coins).length; return 1.5 + k * .85 - p.coins * .2 + (p.it === 'cobica' && p.coins < 6 || p.it === 'interesseiro' ? 1.6 : 0) - (p.it === 'desapego' ? 1.2 : 0); }
      case 'mago': return 4.4; case 'sacerdote': return Math.max(p.hp < (p.it === 'vaidade' ? 6 : 3) ? 4.6 : 2.6, ...usadas(S, i).map(x => worth(S, i, x))); case 'necromante': return worth(S, i, effGrave(S)) + .3; case 'metamorfo': return 4;
      case 'lamina': return 3.2; case 'eclipse': return 1.2 + (Math.max(...o.map(j => S.p[j].hand.length)) - p.hand.length) * 1.6; case 'coracao': return p.it === 'martirio' && p.hp > 1 ? 2 : p.hp < 4 ? 5.4 : 4.2; case 'escudo': return (p.sh ? 1.5 : 3.7) + (p.hp < 3 ? 1.4 : 0); case 'ampulheta': return 4 + (p.ex ? -2 : 0) + kill(2); case 'ganancia': return 3.8;
      case 'duelo': return 4.4; case 'roleta': return p.hp > 1 ? 3 + o.length * .3 : .5; case 'mascara': return 3.8; case 'chantagem': return 3.8; case 'julgamento': return 4.2 + (p.hp > 1 ? .5 : -1); case 'volta': return S.p.some(q => q.dead) ? (S.seals.length < 2 ? 1.5 : .3) : 0;
      case 'troca': return (mx - p.hp) * 2.6;
    } return 0;
  }
  function bot(S, i, q) {
    const p = S.p[i];
    if (q.t === 'action') {
      const a = q.as, me = S.p[a], hij = a !== i, fast = S.obj === 'jejum' && !S.F.used ? 2.6 * coo(S, i) : 0;
      if (hij) { const g = q.legal.filter(x => x.k === 'atk' && x.t !== i && x.t !== 'cujo'); return g.length ? { k: 'atk', t: victim(S, i, g.map(x => x.t)) } : { k: 'atk', t: 'cujo' }; }
      // especiais são de graça: usa antes da ação quando vale a pena
      const sp = q.legal.filter(x => x.k === 'use' && C[x.id].c).map(x => [x, worth(S, i, x.id) - fast + nz(1.2) + (x.id === 'lamina' && q.legal.some(y => ['vampiro', 'papao'].includes(y.id)) ? 1 : 0)]).sort((x, y) => y[1] - x[1])[0];
      if (sp && sp[1] > 3.1 + (p.it === 'segredos' && me.hand.filter(c => C[c.id].c).length <= 1 ? 2.4 : 0)) return sp[0];
      const by = q.legal.filter(x => x.k === 'buy').map(x => [x, (x.id === 'volta' ? 4.6 : worth(S, i, x.id)) - C[x.id].c * .25 - fast + nz(1) - (p.it === 'cobica' && me.coins - C[x.id].c < 6 ? 2 : 0) + (p.it === 'segredos' ? 1.5 : 0)]).sort((x, y) => y[1] - x[1])[0]; if (by && by[1] > 2.2) return by[0];
      let best = null, bv = -99; for (const x of q.legal) { if (x.k === 'buy') continue; if (x.k === 'use' && C[x.id].c) continue;
        let v = 0;
        if (x.k === 'atk') { const d = 1 + me.blade; v = x.t === 'cujo' ? (S.cujo <= d ? 8 : 1.9 + (p.it === 'ruina' && !done(S, i) ? 1.8 : 0) + (S.obj === 'cacada' ? 3.2 * coo(S, i) : 0) + (S.cujo <= 4 ? 1.4 : 0)) : 1 + p.ag + want(S, i, x.t) * .55 - (S.round === 1 ? .8 : 0) + (S.p[x.t].hp <= d ? 2.6 + (S.obj === 'vontade' ? 2 : 0) : 0) + me.blade * 1.2 - (S.obj === 'tregua' && !S.F.hit ? 3 * coo(S, i) : 0); }
        if (x.k === 'coin') v = 4.3 - (p.it === 'desapego' && S.seals.length > 1 ? 4 : 0) + (p.it === 'interesseiro' ? 1.1 + (S.seals.length > 1 ? me.coins * .4 : 0) : 0) - me.coins * .55 + (p.it === 'cobica' && me.coins < 6 ? 1.2 + me.coins * .4 : 0); if (x.k === 'draw') v = me.hand.length < 3 ? 3.2 - me.hand.length * .5 : (1 - (me.hand.length - 3) * .5 + (p.it === 'obsessao' && me.hand.length < 4 ? 3.4 : 0));
        if (x.k === 'use') v = worth(S, i, x.id) - fast; if (x.k === 'buy') v = (x.id === 'volta' ? 3.4 : worth(S, i, x.id)) - C[x.id].c * .15 + 2.6 - fast - me.hand.filter(c => C[c.id].c).length * (p.it === 'segredos' ? .1 : 1.2) + (p.it === 'segredos' && !done(S, i) ? 1.5 : 0) - (p.it === 'cobica' && me.coins - C[x.id].c < 6 ? 1.4 : 0);
        if (S.obj === 'banquete' && x.k === 'use' && !(S.F.ab || []).includes(a)) v += 2.8 * coo(S, i);
        if (S.obj === 'discordia' && x.k === 'atk' && x.t !== 'cujo' && !(S.F.lost || []).includes(x.t)) v += 1.8 * coo(S, i);
        v += nz(1.4); if (v > bv) bv = v, best = x;
      } return best;
    }
    const V = q.opts.map(o => o.v), pl = V.filter(v => typeof v === 'number');
    switch (q.key) {
      case 'alvo': { const x = q.id; if (x === 'sacerdote') return pl.includes(i) ? i : pl[0]; if (x === 'volta') return any(V); if (x === 'troca') return q.i === i ? pl.sort((a, b) => S.p[b].hp - S.p[a].hp)[0] : any(V); if (x === 'papao' && V.includes('cujo') && q.i === i && (S.cujo <= 2 || S.obj === 'cacada' && rnd() < coo(S, i))) return 'cujo'; if (x === 'vampiro' && V.includes('cujo') && q.i === i && (S.cujo <= 1 || S.obj === 'cacada' && rnd() < coo(S, i) || S.obj === 'tregua' && !S.F.hit && rnd() < coo(S, i))) return 'cujo'; if (x === 'eclipse') return i; if (x === 'noiva') return pl.filter(j => j !== i).sort((a, b) => S.p[b].hate[i] + p.hate[a] - S.p[a].hate[i] - p.hate[b])[0]; if (x === 'amante') return pl.filter(j => j !== i).sort((a, b) => p.hate[a] - p.hate[b] + nz(2))[0]; if (x === 'anel') return pl.sort((a, b) => S.p[b].hp + S.p[b].hate[i] - S.p[a].hp - S.p[a].hate[i])[0]; if (x === 'cartaamor') return pl.sort((a, b) => +(S.p[a].pub || (p.sei || []).includes(a)) - +(S.p[b].pub || (p.sei || []).includes(b)) || S.p[b].coins - S.p[a].coins)[0]; if (x === 'cupido') { const l = pl.filter(j => j !== i); return victim(S, i, l); } if (x === 'duelo') { const l = pl.filter(j => j !== i); return victim(S, i, l); } const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l, x === 'papao' ? 2 : 1) : any(V); }
      case 'alvo2': if (q.id === 'cupido') { const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l) : pl[0]; } if (q.id === 'eclipse') return pl.sort((a, b) => S.p[b].hand.length - S.p[a].hand.length)[0]; { const l = pl.filter(j => j !== i); return l.length ? victim(S, i, l) : pl[0]; }
      case 'rolar': case 'renascer': return 1;
      case 'encontro': { const e = S.p[q.ele], me = S.p[q.eu]; let r = .52 + (me.co - .6) * .5 - me.hate[q.ele] * .08 + (me.hp <= 2 ? .25 : 0) + (me.it === 'vaidade' ? .15 : 0) - (['cobica', 'interesseiro'].includes(me.it) ? .25 : 0) - (me.it === 'infiel' && !(me.hz || []).includes(q.ele) ? .3 : 0) - (e.hp <= 1 ? .3 : 0); return rnd() < r ? 'rosa' : 'espinho'; }
      case 'carta': return p.it === 'desapego' ? 'paga' : p.pub ? 'mostra' : ['cobica', 'interesseiro'].includes(p.it) ? 'mostra' : rnd() < .5 ? 'paga' : 'mostra';
      case 'par': { const l = pl.sort((a, b) => p.hate[a] - p.hate[b] + nz(.6)); return rnd() < .35 + coo(S, i) * .5 ? l.sort((a, b) => (a + i) % S.n - (b + i) % S.n)[0] : any(pl); }
      case 'partido': return rnd() < coo(S, i) * .4 && p.hand.length <= 3 && p.it !== 'obsessao' ? pl.sort((a, b) => p.hate[a] - p.hate[b])[0] : null;
      case 'adoracao': return p.hp <= 1 ? 0 : +(rnd() < .4 + coo(S, i) * .6);
      case 'sorte': { const b = S.shop.length ? Math.max(...S.shop.map(c => worth(S, i, c.id) + C[c.id].c * .3)) : 0; return p.hp <= 2 ? 'vida' : p.it === 'cobica' ? 'moedas' : p.it === 'vaidade' ? 'vida' : V.includes('loja') && (b > 4.6 || p.it === 'segredos') ? 'loja' : rnd() < .5 ? 'moedas' : 'vida'; }
      case 'premio': return V.sort((a, b) => { const f = u => { const c = S.shop.find(c => c.u === u); return worth(S, i, c.id) + C[c.id].c * .3; }; return f(b) - f(a); })[0];
      case 'espiar': return any(V); case 'copia': return V.sort((a, b) => worth(S, q.i, b) - worth(S, q.i, a))[0];
      case 'mago': return q.opts.map(o => [o.v, o.card === 'humano' ? 3.6 : usable(S, q.i, o.card) ? worth(S, q.i, o.card) : 0]).sort((a, b) => b[1] - a[1])[0][0];
      case 'ganancia': return rnd() < .5 || !pl.length ? null : any(pl);
      case 'humano': return p.hp <= q.n || rnd() < .55 ? victim(S, i, pl, q.n) : null;
      case 'bruxa': { const e = q.ev, w = q.id; if (q.i === i) return 0; const me = e.t === i || e.t2 === i; if (w === 'dragao') return p.hp <= 1 || rnd() < .5 ? 1 : 0; if (w === 'troca') return me || rnd() < .3 ? 1 : 0; if (w === 'julgamento' || w === 'humano') return me || rnd() < .25 ? 1 : 0; if (['vampiro', 'papao', 'chantagem', 'duelo', 'eclipse'].includes(w)) return me ? (rnd() < .8 ? 1 : 0) : 0; return 0; }
      case 'penitencia': return V.map(v => [v, v === 'bencao' ? (S.p[q.i].hp < (S.p[q.i].it === 'vaidade' ? 6 : 3) ? 4.6 : 2.6) : worth(S, q.i, v)]).sort((a, b) => b[1] - a[1])[0][0];
      case 'duelo': return S.p[q.l].hp <= 1 || rnd() < .75 ? 'vida' : 'carta';
      case 'voto': return victim(S, i, pl);
      case 'dizimo': return p.it === 'cobica' ? (rnd() < .2 ? 1 : 0) : Math.min(V[V.length - 1], rnd() < .3 + coo(S, i) * .7 ? (p.coins >= 4 ? 3 : p.coins >= 2 ? 2 : 1) : 0);
      case 'confissao': return +(rnd() < .1 + coo(S, i) * .45);
      case 'oferenda': return rnd() < .35 + coo(S, i) * .65 ? any(V.filter(v => v != null)) : null;
      case 'sacrificio': return p.hp >= 5 ? 2 : p.hp >= 3 ? (rnd() < .3 + coo(S, i) * .7 ? 1 : 0) : 0;
      case 'mascara': return victim(S, i, pl.filter(j => j !== i), 2);
      case 'escolha': return victim(S, i, pl);
    } return any(V);
  }
  return { C, O, J, I, done, tem, veda, create, run, bot, usable, alive, effGrave, ob, NAMES };
})();
