// ================= ONLINE =================
// Quem cria a sala roda as regras. Cada um recebe só o que pode ver, já girado para sentar embaixo.
const WEB=!window.claude,LET='ABCDEFGHJKLMNPQRSTUVWXYZ',SEG=60000,novoId=()=>Math.random().toString(36).slice(2,12);
const ses=(k,v)=>{try{if(v===undefined)return sessionStorage.getItem('ocujo-'+k);sessionStorage.setItem('ocujo-'+k,v)}catch{}return v};
const meuId=ses('id')||ses('id',novoId());
function peer(nome){const cfg=ld('peer')||{};return nome?new Peer(nome,cfg):new Peer(cfg)}
const lib=()=>window.Peer?Promise.resolve():new Promise((ok,no)=>{const e=document.createElement('script');e.src='peerjs.min.js';e.onload=ok;e.onerror=()=>no(Error('rede'));document.head.append(e)});

// --- o que cada cadeira vê
function giro(me,n){const g=j=>typeof j==='number'?(j-me+n)%n:j;
 const t=m=>m==null?m:String(m).replace(/⟦(\w+)\|(\d)\|(\d)⟧/g,(x,c,a,b)=>I[c]&&!C[c]?(+a===me||+b===me?I[c].n:'só ele viu'):+a===me||+b===me||C[c].c?C[c].n:'uma carta').replace(/([‹«])(\d)/g,(x,a,b)=>a+g(+b));return{g,t}}
function vista(S,me,as){const n=S.n,{g,t}=giro(me,n),o=JSON.parse(JSON.stringify({...S,deck:null,sdeck:null,odeck:null}));
 o.deck=[];o.sdeck=[];o.odeck=[];o.start=g(o.start);o.roller=g(o.roller);o.mask=null;o.dom=g(o.dom);o.log=S.log.slice(-40).map(t);if(o.end)o.end.p=o.end.p.map(g);if(o.li)o.li={by:g(o.li.by),a:g(o.li.a),b:g(o.li.b)};if(o.is)o.is={by:g(o.is.by),t:g(o.is.t)};if(o.vez!=null)o.vez=g(o.vez);if(o.fz)o.fz=o.fz.map(g);if(o.F&&o.F.presa!=null)o.F={...o.F,presa:g(o.F.presa)};if(o.an)o.an=o.an.map(x=>({a:g(x.a),b:g(x.b),n:x.n}));
 o.p=o.p.map((_,j)=>{const k=(j+me)%n,p=o.p[k];p.n=`‹${j}›`;p.hij=g(p.hij);p.hate=[];p.dn=null;p.pa=g(p.pa);if(p.hz)p.hz=p.hz.map(g);if(p.nb)p.nb=p.nb.map(g);if(p.fa)p.fa=p.fa.map(g);if(p.vi)p.vi={n:p.vi.n,by:null};const sb=(S.p[me].sei||[]).includes(k);if(p.sei)p.sei=k===me?p.sei.map(g):[];if(k!==me&&!S.end){if(!p.pub&&!sb)p.it=null;if(k!==as&&!R.cf(S))p.hand=p.hand.map(c=>({u:c.u,id:C[c.id].c?c.id:null}))}if(p.al)p.al=p.al.map(c=>k===me||S.end||C[c.id].c?c:{u:c.u,id:null});return p});return o}
function vEv(e,me,n){const {g,t}=giro(me,n),o={...e};for(const k of['a','b','hurt','heal','die','turn','by','ro','besta'])if(o[k]!=null)o[k]=g(o[k]);for(const k of['luck','win','count'])if(o[k])o[k]=o[k].map(g);for(const k of['m','lb','o'])if(o[k])o[k]=t(o[k]);return o}
function vQ(x,me,n){const {g,t}=giro(me,n),{ev,o,...r}=x;if(x.t==='action')return{...r,as:g(x.as),legal:x.legal.map(l=>l.t!=null?{...l,t:g(l.t)}:l)};return{...r,by:g(x.by),title:t(x.title),opts:x.opts.map(o=>({...o,l:t(o.l),p:g(o.p),v:o.p!=null?g(o.v):o.v}))}}
const chave=l=>[l.k,l.u,l.t,l.x].join('|');
const qual=(x,v)=>x.t==='action'?x.legal.findIndex(l=>l===v||chave(l)===chave(v)):x.opts.findIndex(o=>(o.v??null)===(v??null));
const poe=(l,me)=>{const n=l.length;NM=l.map((_,j)=>j?l[(j+me)%n].nome:'Você');FC=l.map((_,j)=>FACE[(j+me)%n]);$('pls').innerHTML=''};
const tira=()=>{NET=null;NM=R.NAMES;FC=FACE;$('pls').innerHTML='';q=answer=null};

// --- quem cria
async function anfitriao(meu){
 await lib();let p,code;
 for(let k=0;;k++){code=Array.from({length:4},()=>LET[Math.floor(Math.random()*LET.length)]).join('');
  try{p=await new Promise((ok,no)=>{const x=peer('ocujo-'+code.toLowerCase()),m=setTimeout(()=>{x.destroy();no(Error('rede'))},15000);x.on('open',()=>{clearTimeout(m);ok(x)});x.on('error',e=>{if(!x.open){clearTimeout(m);x.destroy();no(Error(e.type==='unavailable-id'?'ocupada':'rede'))}})});break}catch(e){if(e.message!=='ocupada'||k>4)throw e}}
 const N={host:true,code,seats:[{id:meuId,nome:meu}],vagas:opt.n,al:opt.al,pts:[],j:0,on:false,pend:new Map,qk:0,g:0},seat=s=>N.seats.indexOf(s);
 const env=(s,m)=>{if(s.c&&s.c.open)try{s.c.send(m)}catch{}},todos=f=>N.seats.forEach((s,i)=>{if(s.c)env(s,f(s,i))});
 const asDe=i=>{for(const x of N.pend.values())if(x.i===i&&x.x.t==='action')return x.x.as},lista=()=>N.seats.map(s=>({nome:s.nome}));
 const espera=()=>{const w=[...N.pend.values()];todos((s,i)=>{const {g}=giro(i,S.n);return{t:'w',w:w.filter(x=>x.i!==i).map(x=>[g(x.i),x.fim-Date.now()]),s:vista(S,i,asDe(i))}})};
 const pede=(s,i)=>{for(const [k,x] of N.pend)if(x.i===i)env(s,{t:'q',k,r:x.fim-Date.now(),x:vQ(x.x,i,S.n),s:vista(S,i,asDe(i))})};
 const sala=()=>todos((s,i)=>({t:'sala',l:lista(),n:N.vagas,me:i,al:N.al,ex:exs()}));
 N.tela=()=>{if(!N.on)telaSala(lista(),N.vagas,0,N.al,exs())};
 const some=s=>{if(!s||s.bot||s.off)return;if(N.on)s.off=1;else{N.seats=N.seats.filter(x=>x!==s);N.tela();sala()}};
 p.on('connection',c=>{let s=null;c.on('data',m=>{if(!m||typeof m!=='object')return;
   if(m.t==='oi'){s=N.seats.find(x=>x.id===m.id&&!x.bot);if(!s){if(N.on||N.seats.length>=6){try{c.send({t:'nao',m:N.on?'andamento':'cheia'})}catch{}setTimeout(()=>c.close(),800);return}
      let nm=String(m.nome||'').trim().slice(0,12)||'Alguém';const tem=x=>N.seats.some(y=>y.nome.toLowerCase()===x.toLowerCase());for(let k=2;tem(nm)||nm.toLowerCase()==='você';k++)nm=nm.slice(0,10).replace(/ \d$/,'')+' '+k;
      s={id:String(m.id),nome:nm};N.seats.push(s);N.vagas=Math.max(N.vagas,N.seats.length);sfx('seal')}
     if(s===N.seats[0])return c.close();s.c=c;s.t=Date.now();s.off=0;if(N.on){const i=seat(s);env(s,{t:'jogo',l:lista(),me:i,s:vista(S,i,asDe(i)),pl:N.pl(i)});pede(s,i)}else{N.tela();sala()}return}
   if(!s||s.c!==c)return;s.t=Date.now();if(m.t!=='sai')s.off=0;if(m.t==='sai')some(s);else if(m.t==='a'){const x=N.pend.get(m.k);if(x&&x.i===seat(s))x.ok(m.i)}});
  c.on('close',()=>setTimeout(()=>{if(s&&s.c===c)some(s)},N.on?2500:0))});
 p.on('disconnected',()=>{if(!p.destroyed)setTimeout(()=>{try{p.destroyed||p.reconnect()}catch{}},1500)});p.on('error',e=>console.warn(e.type));
 N.ev=e=>todos((s,i)=>({t:'ev',e:vEv(e,i,S.n),s:vista(S,i,asDe(i))}));
 N.evRo=(i,o)=>todos((s,j)=>({t:'ro',e:vEv({ro:i,o},j,S.n)}));
 N.gente=i=>!N.seats[i].bot;
 N.ask=(i,x,me)=>new Promise(r=>{const s=N.seats[i],k=++N.qk,t0=Date.now();let fim=false;
  // 60 s para o turno inteiro, sem contar as animações; fora do turno, 30 s, e 15 s para rolar o dado
  const cur=R.cf(S)&&S.vez!=null?S.vez:(S.start+S.i-1+S.n)%S.n,ch=`${S.round}|${x.t==='action'?x.as:cur}|${i}`;if(x.t==='action'&&N.tk!==ch){N.tk=ch;N.gasto=0}
  const turno=S.ph==='turn'&&N.tk===ch,lim=turno?SEG-N.gasto:x.key==='rolar'?15000:30000;if(turno&&lim<300)return setTimeout(()=>me.stop||r(R.bot(S,i,x)),300);
  const ok=v=>{if(fim||me.stop)return;fim=true;if(turno)N.gasto+=Date.now()-t0;clearTimeout(tm);clearInterval(iv);N.pend.delete(k);if(i)env(s,{t:'x',k});if(x.key==='rolar'&&x.o)clear();espera();draw();r(v)};
  const robo=()=>{if(i===0&&q)solta();ok(R.bot(S,i,x))},tm=setTimeout(robo,lim),iv=setInterval(()=>{if(me.stop)clearInterval(iv);else if(i&&s.off)robo()},1200);
  N.pend.set(k,{i,x,fim:t0+lim,ok:n=>{const L=x.t==='action'?x.legal:x.opts;if(Number.isInteger(n)&&L[n])ok(x.t==='action'?L[n]:L[n].v)}});
  if(x.key==='rolar'&&x.o){todos((t,j)=>j===i?{t:'b'}:{t:'ro',e:vEv({ro:i,o:x.o},j,S.n)});if(i)rolando(i,x.o)}
  if(i)pede(s,i);espera();if(i===0)local(x).then(ok);else draw()});
 N.esp=()=>junta([...N.pend.values()].filter(x=>x.i).map(x=>x.i));
 N.prazo=()=>{const l=[...N.pend.values()],m=l.find(x=>!x.i),p=m||l[0];return p?[p.fim,!!m]:null};
 N.bate=setInterval(()=>{for(const s of [...N.seats])if(s.c&&!s.off&&Date.now()-s.t>(N.on?14000:60000))some(s);todos(()=>({t:'b'}))},3000);
 N.sair=()=>{if(io)io.stop=true;clearInterval(N.bate);todos(()=>({t:'fim'}));setTimeout(()=>p.destroy(),500);tira()};
 // placar da série: cada vencedor marca 1; leva quem chegar primeiro, e empate no topo pede mais uma
 N.pl=i=>{const n=N.seats.length,top=Math.max(...N.pts),c=N.al>1&&top>=N.al&&N.pts.filter(x=>x===top).length===1?N.pts.indexOf(top):null;return{al:N.al,j:N.j,p:N.pts.map((_,k)=>N.pts[(k+i)%n]),c:c==null?null:(c-i+n)%n}};
 N.acaba=()=>{S.end.p.forEach(i=>N.pts[i]++);N.placar=N.pl(0);N.st=S.p.map((p,i)=>[0,1,2,3].map(k=>(N.st&&N.st[i]?N.st[i][k]:0)+(p.st?p.st[k]:0)));if(N.placar.c!=null){S.p.forEach((p,i)=>p.st=N.st[i]);S.end.sr=1}todos((s,i)=>({t:'w',w:[],s:vista(S,i),pl:N.pl(i)}))};
 N.lobby=()=>{if(io)io.stop=true;N.on=false;N.pend.clear();N.seats=N.seats.filter(s=>!s.bot&&!s.off);N.tela();sala()};
 N.vaga=v=>{N.vagas=v;N.tela();sala()};N.serie=v=>{N.al=opt.al=Math.max(1,Math.min(10,v));sv('opt',opt);N.tela();sala()};
 N.vai=()=>{const livres=R.NAMES.slice(1).filter(b=>!N.seats.some(s=>s.nome.toLowerCase()===b.toLowerCase()));while(N.seats.length<N.vagas)N.seats.push({nome:livres.shift(),bot:1});
  N.pts=N.seats.map(()=>0);N.st=null;N.j=0;N.parte()};
 N.escolha=()=>todos(()=>({t:'px',ex:exs()}));
 N.outra=()=>{if(N.al<2||N.placar&&N.placar.c!=null){N.pts=N.seats.map(()=>0);N.st=null;N.j=0}N.parte()};
 N.parte=()=>{if(io)io.stop=true;N.on=true;N.j++;N.placar=N.pl(0);N.pend.clear();const s=S=R.create(N.seats.length,0,exs()),g=++N.g;poe(lista(),0);mesa();todos((x,i)=>({t:'jogo',nova:1,l:lista(),me:i,s:vista(S,i),pl:N.pl(i)}));sorteio();setTimeout(()=>{if(NET===N&&N.g===g&&N.on)play(s)},7000)};
 NET=N;N.tela()}
const junta=a=>a.slice(0,3).map(nome).join(', ')+(a.length>3?'...':'');

// --- quem entra
async function convidado(meu,code){
 await lib();const N={host:false,code,fila:[],w:[],jog:false};let p,c,vi=0,rodando=false,fora=false,tent=0;
 const manda=m=>{if(c&&c.open)try{c.send(m)}catch{}};
 const liga=()=>new Promise((ok,no)=>{const x=peer(),m=setTimeout(()=>{x.destroy();no(Error('rede'))},15000),err=t=>{clearTimeout(m);x.destroy();no(Error(t))};let pronto=false;
  x.on('error',e=>{if(!pronto)err(e.type==='peer-unavailable'?'nada':'rede')});
  x.on('open',()=>{const d=x.connect('ocujo-'+code.toLowerCase(),{reliable:true});d.on('open',()=>{pronto=true;clearTimeout(m);if(p)p.destroy();p=x;c=d;vi=Date.now();manda({t:'oi',id:meuId,nome:meu});ok()});d.on('data',recebe);d.on('close',()=>{if(c===d)vi=0})})});
 const cai=(t,m)=>{if(NET!==N)return;N.sair();aviso(t,m)};
 function recebe(m){if(fora||!m)return;vi=Date.now();tent=0;
  if(m.t==='b')return;if(m.t==='nao')return cai('Não deu para entrar',m.m==='cheia'?'A sala está cheia.':'A partida já começou. Peça para avisarem quando acabar.');
  if(m.t==='fim')return cai('A sala fechou','Quem criou a sala saiu.');
  if(m.t==='sala'){N.jog=false;N.fila=[];N.w=[];if(q)solta();telaSala(m.l,m.n,m.me,m.al,m.ex||[]);return}
  if(m.t==='px'){N.px=m.ex||[];const e=$('px');if(e)e.innerHTML=txPx(N.px);return}
  if(m.t==='jogo'){N.px=null;N.fila=[];N.w=[];N.kq=null;N.g=(N.g||0)+1;S=m.s;N.placar=m.pl;poe(m.l,m.me);io={stop:true};N.jog=true;mesa();if(m.nova)sorteio();else{modal('');if(S.end)finish()}return}
  if(!N.jog)return;m.em=Date.now();N.fila.push(m);roda()}
 async function roda(){if(rodando)return;rodando=true;let g=N.g;const vivo=()=>NET===N&&N.jog&&N.g===g;
  while(NET===N&&N.jog&&N.fila.length){g=N.g;const m=N.fila.shift();if(m.s)S=m.s;
   if(m.t==='ev'){if(q)solta();if(document.querySelector('#ov.on #si'))modal('');clear();draw();feed(!!m.e.dice);const at=N.fila.filter(x=>x.t==='ev').length,t=show(m.e)*(at>2?.4:at?.75:.95);await new Promise(r=>setTimeout(r,t));if(!vivo())continue;feed();const k=$('sub').className;clear();if(!S.end)$('sub').className=k}
   else if(m.t==='ro'){draw();rolando(m.e.ro,tx(m.e.o))}
   else if(m.t==='w'){N.w=m.w.map(([j,r])=>[j,m.em+r]);if(m.pl)N.placar=m.pl;draw();if(S.end)finish()}
   else if(m.t==='x'){if(N.kq===m.k){N.kq=null;if(q)solta()}}
   else if(m.t==='q'){if(N.fila.some(x=>x.t==='x'&&x.k===m.k))continue;clear();N.kq=m.k;N.meu=m.em+m.r;const x=m.x;local(x).then(v=>{N.kq=null;manda({t:'a',k:m.k,i:qual(x,v)})})}}
  rodando=false}
 N.esp=()=>junta(N.w.map(x=>x[0]));
 N.prazo=()=>N.kq!=null&&q?[N.meu,true]:N.w.length?[N.w[0][1],false]:null;
 N.sair=()=>{fora=true;clearInterval(N.bate);manda({t:'sai'});setTimeout(()=>p&&p.destroy(),400);N.jog=false;io={stop:true};tira()};
 NET=N;try{await liga()}catch(e){fora=true;if(NET===N)NET=null;throw e}ses('sala',code);
 let ligando=false;N.bate=setInterval(async()=>{manda({t:'b'});if(ligando||Date.now()-vi<12000)return;if(++tent>6)return cai('A conexão caiu','Entre de novo com o mesmo código para voltar ao seu lugar.');ligando=true;$('hint').textContent='Reconectando...';try{await liga()}catch{}ligando=false},3000)}

// --- relógio
let ultT=null,alvoT=0,cheio=60;function tique(){const p=NET&&NET.prazo&&S&&!S.end&&(NET.on||NET.jog)?NET.prazo():null,b=$('tm');if(!p){b.className='';document.querySelectorAll('.tt').forEach(e=>e.textContent='');ultT=null;return}
 const s=Math.max(0,Math.ceil((p[0]-Date.now())/1000)),f=s<=10;if(Math.abs(p[0]-alvoT)>900){alvoT=p[0];cheio=s<=16?15:s<=31?30:60}b.className='on'+(p[1]?' eu':'')+(f?' fim':'');b.firstElementChild.style.transform=`scaleX(${Math.min(1,s/cheio)})`;document.querySelectorAll('.tt').forEach(e=>{e.textContent=s+' s';e.classList.toggle('fim',f)});if(p[1]&&f&&s&&s!==ultT)sfx('tic');ultT=s}setInterval(tique,250);

// --- telas da sala
const ERRO={nada:'Não achei essa sala. Confira o código. Ela só existe enquanto quem criou está com o jogo aberto.',rede:'Não consegui conectar. Confira a internet e tente de novo.',ocupada:'Tente de novo.'};
function aviso(t,m){title();modal(livro('gu',`<h2>${t}</h2><p class="cap">${m}</p><div class="fo"><button id="ok">Voltar</button></div>`,'<div class="be"><div class="gr" style="background-image:url(img/segredos.jpg)"></div></div>'));$('ok').onclick=()=>title()}
function sorteio(){const P=NET.placar;modal(itCarta(`Só você sabe. A partida já vai começar.${(S.ex||[]).length?`<br>${S.ex.includes(3)?'Modo':'Com'} <b>${nomeEx(S.ex)}</b>.`:''}${P.al>1?`<br><b>Partida ${P.j}.</b> Vence quem ganhar ${P.al} primeiro.`:''}`,'Entendi'),'int');setTimeout(()=>sfx('card'),calm?0:650);const el=$('ok');el.onclick=()=>guarda();setTimeout(()=>{if($('ok')===el)guarda()},6800)}
function online(cod){modal(livro('onl2',`<h2>Jogar online</h2><div class="ab"><label for="nn">Seu nome</label><input id="nn" type="text" maxlength="12" autocomplete="off" value="${esc(ld('nome')||'')}" placeholder="Escreva aqui"></div><div class="ab"><p>Crie uma sala e mande o código para os amigos.</p><button class="btn" id="cr">Criar sala</button></div><div class="fo"><button id="ok">Voltar</button></div>`,`<h2>Já tem um código?</h2><div class="ab"><label for="cc">Código da sala</label><input id="cc" type="text" maxlength="4" autocomplete="off" autocapitalize="characters" value="${esc(cod||ses('sala')||'')}" placeholder="ABCD"><button class="btn b" id="en">Entrar</button></div><p id="er" role="alert"></p>`));
 let indo=false;$('ok').onclick=()=>{if(!indo)title()};
 const vai=async(f,b,t)=>{if(indo)return;wake();const nm=$('nn').value.trim();if(!nm){$('er').textContent='Escreva seu nome primeiro.';$('nn').focus();return}sv('nome',nm);indo=true;const tt=b.textContent;b.textContent=t;$('er').textContent='';try{await f(nm)}catch(e){console.warn(e);if($('er')){$('er').textContent=ERRO[e.message]||ERRO.rede;b.textContent=tt}}indo=false};
 $('cr').onclick=()=>vai(anfitriao,$('cr'),'Criando...');$('en').onclick=()=>{const c=$('cc').value.trim().toUpperCase();if(c.length!==4){$('er').textContent='O código tem 4 letras.';return}vai(n=>convidado(n,c),$('en'),'Entrando...')};$('cc').onkeydown=e=>{if(e.key==='Enter')$('en').click()}}
const txPx=ex=>ex.length?`Na próxima: ${ex.includes(3)?'modo ':''}<b>${nomeEx(ex)}</b>.`:'Na próxima: <b>só o jogo base</b>.';
const proxima=()=>{const P=NET.placar,z=!P||P.al<2,novo=!z&&P.c!=null,top=z?0:Math.max(...P.p);return `<h2>${novo?'Nova série':z?'Jogar outra':'Próxima partida'}</h2>${z?'<div class="gr gv" style="background-image:url(img/discordia.jpg)"></div>':`<p>${novo?'O placar volta a zero.':`Vence quem ganhar <b>${P.al}</b> primeiro.`}</p><div class="plc">${S.p.map((_,j)=>[j,P.p[j]]).sort((a,b)=>b[1]-a[1]).map(([j,n])=>`<div class="${n&&n===top?'tp':''}">${rosto(j)}<span>${nome(j)}</span><i>${n}<u>/${P.al}</u></i></div>`).join('')}</div>`}`};
const placarHtml=()=>{const P=NET.placar;if(!P||P.al<2)return'';return`${P.c!=null?`<p class="camp">${P.c?`${nome(P.c)} venceu a série!`:'Você venceu a série!'}</p>`:`<p>Vence quem ganhar <b>${P.al}</b> primeiro.</p>`}`};
function fimOnline(){const P=NET.placar,fim=!P||P.al<2||P.c!=null,a=$('ag'),h=$('ho');if(NET.host){a.textContent=fim?(P&&P.al>1?'Nova série':'Jogar outra'):'Próxima partida';a.onclick=()=>{sfx('card');nova(0,1)};const b=document.createElement('button');b.textContent='Sala';b.onclick=()=>NET.lobby();a.after(b)}else{a.textContent='Esperando a próxima';a.disabled=true;const x=document.createElement('p');x.id='px';x.innerHTML=NET.px?txPx(NET.px):'Quem criou a sala escolhe as expansões da próxima.';h.closest('.fo').before(x)}h.textContent='Sair';h.onclick=()=>{NET.sair();title()}}
function telaSala(l,vagas,eu,al,ex=[]){const host=NET.host,link=location.protocol.startsWith('http')?location.href.split('#')[0]+'#sala-'+NET.code.toLowerCase():'';$('game').classList.add('menu');clear();$('pr').className='';
 modal(livro('sala',`<h2>Sala</h2><div class="cod">${esc(NET.code)}</div>${host?`<button class="btn b" id="cp">${link?'Copiar convite':'Copiar código'}</button><div class="ab"><div class="rg"><label>Lugares</label><span class="seg">${[3,4,5,6].map(x=>`<button data-vg="${x}" aria-pressed="${x===vagas}" ${x<l.length?'disabled':''}>${x}</button>`).join('')}</span></div><div class="rg"><label>${al>1?'Vitórias para vencer':'Partida única'}</label><span class="seg"><span class="stp"><button data-al="${al-1}" ${al<2?'disabled':''} aria-label="Menos">−</button><b>${al}</b><button data-al="${al+1}" ${al>9?'disabled':''} aria-label="Mais">+</button></span></span></div>${Object.keys(EXP).map(k=>`<div class="rg"><label>${EXP[k]}</label><span class="seg">${[1,0].map(x=>`<button data-xp="${x}" data-xk="${k}" ${ex.length>1&&!ex.includes(+k)?'disabled':''} aria-pressed="${ex.includes(+k)===!!x}">${x?'Sim':'Não'}</button>`).join('')}</span></div>`).join('')}</div>`:`<p class="cap">Esperando quem criou a sala começar.</p>${al>1?`<p>Vence quem ganhar <b>${al}</b> partidas primeiro.</p>`:''}${ex.length?`<p>${ex.includes(3)?'Modo':ex.length>1?'Com as expansões':'Com a expansão'} <b>${nomeEx(ex)}</b>.</p>`:''}`}<div class="fo"><button id="sx">Sair da sala</button></div>`,`<h2>Na mesa</h2><div class="vg">${Array.from({length:vagas},(_,i)=>{const s=l[i];return`<div class="${s?'':'vz'}"><span class="rs" style="background-image:url(img/ui_${FACE[i]}.jpg)"></span><b>${s?esc(s.nome):'Vaga'}</b><small>${s?(i===eu?'você':'na sala'):'ou um bot'}</small></div>`}).join('')}</div>${host?'<div class="fo"><span></span><button class="go" id="ok">Começar</button></div>':''}`));
 $('sx').onclick=()=>{NET&&NET.sair();title()};if(!host)return;$('ok').onclick=()=>NET.vai();document.querySelectorAll('[data-vg]').forEach(e=>e.onclick=()=>NET.vaga(+e.dataset.vg));document.querySelectorAll('[data-xp]').forEach(e=>e.onclick=()=>{const k=+e.dataset.xk;if(exs().includes(k)!==!!+e.dataset.xp)troca(k);NET.serie(NET.al)});document.querySelectorAll('[data-al]').forEach(e=>e.onclick=()=>NET.serie(+e.dataset.al));$('cp').onclick=async()=>{const t=link||NET.code;try{await navigator.clipboard.writeText(t);$('cp').textContent='Copiado!'}catch{$('cp').textContent=t}}}
addEventListener('pagehide',e=>{if(NET&&!e.persisted)NET.sair()});
addEventListener('beforeunload',e=>{if(NET&&NET.host)e.preventDefault()});

