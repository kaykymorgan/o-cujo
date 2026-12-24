// ================= ONLINE =================
// Quem cria a sala roda as regras. Cada um recebe só o que pode ver, já girado para sentar embaixo.
const WEB=!window.claude,LET='ABCDEFGHJKLMNPQRSTUVWXYZ',SEG=60000,novoId=()=>Math.random().toString(36).slice(2,12);
const ses=(k,v)=>{try{if(v===undefined)return sessionStorage.getItem('ocujo-'+k);sessionStorage.setItem('ocujo-'+k,v)}catch{}return v};
const meuId=ses('id')||ses('id',novoId());
// fio com o servidor da sala: se cai, volta sozinho
function tubo(q,em){
 const T={ws:null,on:false,fim:false};let pend=0,esp=400,tm=0;
 const cai=c=>{const era=T.on;T.on=false;em.cai(c,era);if(!T.fim){clearTimeout(tm);tm=setTimeout(liga,esp);esp=Math.min(esp*1.7,5000)}};
 const liga=()=>{clearTimeout(tm);if(T.fim||T.ws)return;let w;try{w=new WebSocket((location.protocol==='https:'?'wss://':'ws://')+location.host+'/sala/'+q())}catch{return cai(0)}T.ws=w;pend=Date.now();
  w.onmessage=e=>{if(T.ws!==w)return;pend=0;if(e.data==='pong')return;T.on=true;esp=400;let m;try{m=JSON.parse(e.data)}catch{return}em.msg(m)};
  w.onclose=e=>{if(T.ws===w){T.ws=null;cai(e.code)}}};
 const larga=()=>{const w=T.ws;T.ws=null;if(w){try{w.close()}catch{}}cai(0)};
 // sem resposta por 9 s: o fio morreu, mesmo que o navegador não saiba
 const olha=()=>{if(T.fim||!T.ws)return;if(pend){if(Date.now()-pend>9000)larga();return}pend=Date.now();try{T.ws.send('ping')}catch{larga()}},iv=setInterval(olha,4000);
 const volta=()=>{if(T.fim||document.hidden)return;esp=400;if(!T.ws)liga();else olha()};addEventListener('online',volta);addEventListener('pageshow',volta);document.addEventListener('visibilitychange',volta);
 T.manda=m=>{if(T.ws&&T.ws.readyState===1)try{T.ws.send(JSON.stringify(m));return true}catch{}return false};
 T.mata=()=>{T.fim=true;clearInterval(iv);clearTimeout(tm);removeEventListener('online',volta);removeEventListener('pageshow',volta);document.removeEventListener('visibilitychange',volta);const w=T.ws;T.ws=null;T.on=false;if(w)try{w.close(1000)}catch{}};
 liga();return T}
const faixa=t=>{let e=$('cx');if(!t){e&&e.remove();return}if(!e){e=document.createElement('div');e.id='cx';e.setAttribute('role','status');$('game').append(e)}if(e.textContent!==t)e.textContent=t};
const guardada=()=>{const v=ld('sala');return v&&Date.now()-v.t<35*60000?v:null};

// --- o que cada cadeira vê
function giro(me,n){const g=j=>typeof j==='number'?(j-me+n)%n:j;
 const t=m=>m==null?m:String(m).replace(/⟦(\w+)\|(\d)\|(\d)⟧/g,(x,c,a,b)=>I[c]&&!C[c]?(+a===me||+b===me?I[c].n:'só ele viu'):+a===me||+b===me||C[c].c?C[c].n:'uma carta').replace(/([‹«])(\d)/g,(x,a,b)=>a+g(+b));return{g,t}}
function vista(S,me,as){const n=S.n,{g,t}=giro(me,n),o=JSON.parse(JSON.stringify({...S,deck:null,sdeck:null,odeck:null}));
 o.deck=[];o.sdeck=[];o.odeck=[];o.start=g(o.start);o.roller=g(o.roller);o.mask=null;if(o.bat)o.bat=Object.fromEntries(Object.entries(o.bat).map(([k,v])=>[g(+k),v]));o.ult=null;o.jm=(o.jm||[]).map(g);o.dom=g(o.dom);o.log=S.log.slice(-40).map(t);if(o.end)o.end.p=o.end.p.map(g);if(o.li)o.li={by:g(o.li.by),a:g(o.li.a),b:g(o.li.b)};if(o.is)o.is={by:g(o.is.by),t:g(o.is.t)};if(o.vez!=null)o.vez=g(o.vez);if(o.fz)o.fz=o.fz.map(g);if(o.F&&o.F.presa!=null)o.F={...o.F,presa:g(o.F.presa)};if(o.an)o.an=o.an.map(x=>({a:g(x.a),b:g(x.b),n:x.n}));
 o.p=o.p.map((_,j)=>{const k=(j+me)%n,p=o.p[k];p.n=`‹${j}›`;p.hij=g(p.hij);p.av=k===me||p.pub||S.end||(S.p[me].sei||[]).includes(k)?g(p.av):null;if(p.mt)p.mt=p.mt.map(g);p.hate=[];p.dn=null;p.pa=g(p.pa);p.nv=g(p.nv);if(p.hz)p.hz=p.hz.map(g);if(p.nb)p.nb=p.nb.map(g);if(p.fa)p.fa=p.fa.map(g);if(p.fd)p.fd=p.fd.map(x=>({by:null,n:x.n}));if(p.vi)p.vi={n:p.vi.n,by:null};const sb=(S.p[me].sei||[]).includes(k);if(p.sei)p.sei=k===me?p.sei.map(g):[];if(k!==me&&!S.end){if(!p.pub&&!sb)p.it=null;if(k!==as&&!R.cf(S))p.hand=p.hand.map(c=>({u:c.u,id:C[c.id].c?c.id:null}))}if(p.al)p.al=p.al.map(c=>k===me||S.end||C[c.id].c?c:{u:c.u,id:null});return p});return o}
function vEv(e,me,n){const {g,t}=giro(me,n),o={...e};for(const k of['a','b','hurt','heal','die','turn','by','ro','besta'])if(o[k]!=null)o[k]=g(o[k]);for(const k of['luck','win','count'])if(o[k])o[k]=o[k].map(g);for(const k of['m','lb','o'])if(o[k])o[k]=t(o[k]);return o}
function vQ(x,me,n){const {g,t}=giro(me,n),{ev,o,...r}=x;if(x.t==='action')return{...r,as:g(x.as),legal:x.legal.map(l=>l.t!=null?{...l,t:g(l.t)}:l)};return{...r,by:g(x.by),title:t(x.title),opts:x.opts.map(o=>({...o,l:t(o.l),p:g(o.p),v:o.p!=null?g(o.v):o.v}))}}
const chave=l=>[l.k,l.u,l.t,l.x].join('|');
const qual=(x,v)=>x.t==='action'?x.legal.findIndex(l=>l===v||chave(l)===chave(v)):x.opts.findIndex(o=>(o.v??null)===(v??null));
const poe=(l,me)=>{const n=l.length;NM=l.map((_,j)=>j?l[(j+me)%n].nome:'Você');FC=l.map((_,j)=>FACE[(j+me)%n]);$('pls').innerHTML=''};
const tira=()=>{NET=null;NM=R.NAMES;FC=FACE;$('pls').innerHTML='';q=answer=null};

// --- quem cria
async function anfitriao(meu,V){
 let p,code,abre=null;const chave=V?V.chave:novoId()+novoId(),cs=new Map;
 const canal=id=>{const c={id,open:true,send:m=>c.open&&p.manda({p:id,m})};cs.set(id,c);return c},solto=id=>{const c=cs.get(id);if(c){c.open=false;cs.delete(id);caiu(c)}};let caiu=()=>{},chega=()=>{},religou=()=>{};
 const em={msg:o=>{if(o._==='dono'){for(const id of [...cs.keys()])if(!o.l.includes(id))solto(id);o.l.forEach(id=>cs.has(id)||canal(id));faixa();if(abre)abre.ok();else religou();return}
   if(o._===1){solto(o.p);canal(o.p);return}if(o._===0){solto(o.p);return}if(o.p)chega(cs.get(o.p)||canal(o.p),o.m)},
  cai:c=>{if(abre){if([4009,4004,4000].includes(c))abre.no(c===4009?'ocupada':'nada');return}if(c===4001){p.mata();if(NET===N){if(io)io.stop=true;clearInterval(N.bate);faixa();tira();aviso('Sala aberta em outra aba','A partida continua por lá.')}return}if(c===4004){const n=N;n.sair();aviso('A sala fechou','Ela ficou vazia por tempo demais.');return}faixa('Sem conexão. Tentando voltar...')}};
 for(let k=0;;k++){code=V?V.code:Array.from({length:4},()=>LET[Math.floor(Math.random()*LET.length)]).join('');
  try{await new Promise((ok,no)=>{const m=setTimeout(()=>abre.no('rede'),15000);abre={ok:()=>{clearTimeout(m);abre=null;ok()},no:e=>{clearTimeout(m);abre=null;p.mata();no(Error(e))}};p=tubo(()=>`${code}?chave=${chave}${V?'&volta=1':''}`,em)});break}catch(e){if(V&&e.message!=='rede')sv('sala',null);if(V||e.message!=='ocupada'||k>4)throw e}}
 const N={host:true,code,seats:[{id:meuId,nome:meu}],vagas:opt.n,al:opt.al,pts:[],j:0,on:false,pend:new Map,qk:0,g:0},seat=s=>N.seats.indexOf(s);
 const env=(s,m)=>{if(s.c&&s.c.open)try{s.c.send(m)}catch{}},aberto=s=>s.c&&s.c.open&&!s.off,todos=f=>N.seats.forEach((s,i)=>{if(s.c)env(s,f(s,i))});
 const asDe=i=>{for(const x of N.pend.values())if(x.i===i&&x.x.t==='action')return x.x.as},lista=()=>N.seats.map(s=>({nome:s.nome}));
 const espera=()=>{const w=[...N.pend.values()];todos((s,i)=>{const {g}=giro(i,S.n);return{t:'w',w:w.filter(x=>x.i!==i).map(x=>[g(x.i),x.fim-Date.now()]),s:vista(S,i,asDe(i))}})};
 const pede=(s,i)=>{for(const [k,x] of N.pend)if(x.i===i)env(s,{t:'q',k,r:x.fim-Date.now(),x:vQ(x.x,i,S.n),s:vista(S,i,asDe(i))})};
 const sala=()=>todos((s,i)=>({t:'sala',l:lista(),n:N.vagas,me:i,al:N.al,ex:exs()}));
 N.tela=()=>{N.grava();if(!N.on)telaSala(lista(),N.vagas,0,N.al,exs())};
 const some=s=>{if(!s||s.bot||s.off)return;if(N.on)s.off=1;else{N.seats=N.seats.filter(x=>x!==s);N.tela();sala()}};
 // fechou a aba ou a internet caiu: o lugar fica guardado
 const senta=(s,c)=>{if(s.c&&s.c!==c)s.c.open=false;s.c=c;s.id=c.id;s.t=Date.now();s.off=0;if(N.on){const i=seat(s);env(s,{t:'jogo',l:lista(),me:i,s:vista(S,i,asDe(i)),pl:N.pl(i)});pede(s,i);N.grava()}else{N.tela();sala()}};
 chega=(c,m)=>{if(!m||typeof m!=='object')return;let s=N.seats.find((x,i)=>i&&!x.bot&&x.id===c.id);
  if(m.t==='oi'){const nm0=String(m.nome||'').trim().slice(0,12)||'Alguém';
   if(!s&&N.on){const livres=N.seats.map((x,i)=>[i,x]).filter(([i,x])=>i&&!x.bot&&!aberto(x)),x=livres.find(([i])=>i===m.sou)||m.sou==null&&livres.find(([,x])=>x.nome.toLowerCase()===nm0.toLowerCase());
    if(x)s=x[1];else return void c.send(livres.length?{t:'quem',l:livres.map(([i,x])=>[i,x.nome])}:{t:'nao',m:'andamento'})}
   if(!s){if(N.seats.length>=6)return void c.send({t:'nao',m:'cheia'});
      let nm=nm0;const tem=x=>N.seats.some(y=>y.nome.toLowerCase()===x.toLowerCase());for(let k=2;tem(nm)||nm.toLowerCase()==='você';k++)nm=nm.slice(0,10).replace(/ \d$/,'')+' '+k;
      s={id:c.id,nome:nm};N.seats.push(s);N.vagas=Math.max(N.vagas,N.seats.length);sfx('seal')}
   return senta(s,c)}
  if(!s||s.c!==c)return;s.t=Date.now();if(m.t==='sai')return some(s);s.off=0;if(m.t==='a'){const x=N.pend.get(m.k);if(x&&x.i===seat(s))x.ok(m.i)}};
 caiu=c=>setTimeout(()=>{const s=N.seats.find(x=>x.c===c);if(s)some(s)},6000);
 religou=()=>N.seats.forEach(s=>s.t=Date.now()); // os convidados se apresentam de novo e recebem tudo
 N.ev=e=>todos((s,i)=>({t:'ev',e:vEv(e,i,S.n),s:vista(S,i,asDe(i))}));
 N.evRo=(i,o)=>todos((s,j)=>({t:'ro',e:vEv({ro:i,o},j,S.n)}));
 N.gente=i=>!N.seats[i].bot;
 N.ask=(i,x,me)=>new Promise(r=>{const s=N.seats[i],k=++N.qk,t0=Date.now();let fim=false;
  // 60 s para o turno inteiro, sem contar as animações; fora do turno, 30 s, e 15 s para rolar o dado
  const cur=R.cf(S)&&S.vez!=null?S.vez:(S.start+S.i-1+S.n)%S.n,ch=`${S.round}|${x.t==='action'?x.as:cur}|${i}`;if(x.t==='action'&&N.tk!==ch){N.tk=ch;N.gasto=0}
  const turno=S.ph==='turn'&&N.tk===ch,lim=turno?SEG-N.gasto:x.key==='rolar'?15000:30000;if(turno&&lim<300)return setTimeout(()=>me.stop||r(R.bot(S,i,x)),300);
  const ok=v=>{if(fim||me.stop)return;fim=true;if(turno)N.gasto+=Date.now()-t0;clearTimeout(tm);clearInterval(iv);N.pend.delete(k);if(i)env(s,{t:'x',k});if(x.key==='rolar'&&x.o)clear();espera();draw();r(v)};
  let tm;const robo=()=>{if(!p.on&&i){tm=setTimeout(robo,5000);return}if(i===0&&q)solta();ok(R.bot(S,i,x))},iv=setInterval(()=>{if(me.stop)clearInterval(iv);else if(i&&s.off)robo()},1200);
  tm=setTimeout(robo,lim);N.pend.set(k,{i,x,fim:t0+lim,ok:n=>{const L=x.t==='action'?x.legal:x.opts;if(Number.isInteger(n)&&L[n])ok(x.t==='action'?L[n]:L[n].v)}});
  if(x.key==='rolar'&&x.o){todos((t,j)=>j===i?{t:'b'}:{t:'ro',e:vEv({ro:i,o:x.o},j,S.n)});if(i)rolando(i,x.o)}
  if(i)pede(s,i);espera();if(i===0)local(x).then(ok);else draw()});
 N.esp=()=>junta([...N.pend.values()].filter(x=>x.i).map(x=>x.i));
 N.prazo=()=>{const l=[...N.pend.values()],m=l.find(x=>!x.i),p=m||l[0];return p?[p.fim,!!m]:null};
 N.bate=setInterval(()=>{if(!p.on)return;for(const s of [...N.seats])if(s.c&&!s.off&&Date.now()-s.t>(N.on?20000:60000))some(s);p.manda({p:'*',m:{t:'b'}})},3000);
 N.sair=()=>{if(io)io.stop=true;clearInterval(N.bate);p.manda({_:'fim'});sv('sala',null);faixa();setTimeout(()=>p.mata(),500);tira()};
 // guarda a sala neste navegador: se a página recarregar, dá para voltar
 N.grava=()=>sv('sala',{t:Date.now(),code,chave,on:N.on,seats:N.seats.map(({id,nome,bot})=>({id,nome,bot})),vagas:N.vagas,al:N.al,pts:N.pts,j:N.j,st:N.st,ex:exs(),S:N.on?S:null});
 // placar da série: cada vencedor marca 1; leva quem chegar primeiro, e empate no topo pede mais uma
 N.pl=i=>{const n=N.seats.length,top=Math.max(...N.pts),c=N.al>1&&top>=N.al&&N.pts.filter(x=>x===top).length===1?N.pts.indexOf(top):null;return{al:N.al,j:N.j,p:N.pts.map((_,k)=>N.pts[(k+i)%n]),c:c==null?null:(c-i+n)%n}};
 N.acaba=()=>{S.end.p.forEach(i=>N.pts[i]++);N.placar=N.pl(0);N.st=S.p.map((p,i)=>[0,1,2,3].map(k=>(N.st&&N.st[i]?N.st[i][k]:0)+(p.st?p.st[k]:0)));if(N.placar.c!=null){S.p.forEach((p,i)=>p.st=N.st[i]);S.end.sr=1}todos((s,i)=>({t:'w',w:[],s:vista(S,i),pl:N.pl(i)}));N.grava()};
 N.lobby=()=>{if(io)io.stop=true;N.on=false;N.pend.clear();N.seats=N.seats.filter(s=>!s.bot&&!s.off);N.tela();sala()};
 N.vaga=v=>{N.vagas=v;N.tela();sala()};N.serie=v=>{N.al=opt.al=Math.max(1,Math.min(10,v));sv('opt',opt);N.tela();sala()};
 N.vai=()=>{const livres=R.NAMES.slice(1).filter(b=>!N.seats.some(s=>s.nome.toLowerCase()===b.toLowerCase()));while(N.seats.length<N.vagas)N.seats.push({nome:livres.shift(),bot:1});
  N.pts=N.seats.map(()=>0);N.st=null;N.j=0;N.parte()};
 N.escolha=()=>todos(()=>({t:'px',ex:exs()}));
 N.outra=()=>{if(N.al<2||N.placar&&N.placar.c!=null){N.pts=N.seats.map(()=>0);N.st=null;N.j=0}N.parte()};
 N.parte=()=>{if(io)io.stop=true;N.on=true;N.j++;N.placar=N.pl(0);N.pend.clear();const s=S=R.create(N.seats.length,0,exs()),g=++N.g;S.mp=mapa();poe(lista(),0);mesa();todos((x,i)=>({t:'jogo',nova:1,l:lista(),me:i,s:vista(S,i),pl:N.pl(i)}));sorteio();setTimeout(()=>{if(NET===N&&N.g===g&&N.on)play(s)},7000)};
 NET=N;if(V){Object.assign(N,{seats:V.seats,vagas:V.vagas,al:V.al,pts:V.pts,j:V.j,st:V.st,on:V.on&&!!V.S});N.seats[0].nome=meu;opt.ex=V.ex||[];if(N.on){S=V.S;N.placar=N.pl(0);poe(lista(),0);modal('');if(S.end){io={stop:true};mesa();finish()}else play(S);return}}
 N.tela()}
const junta=a=>a.slice(0,3).map(nome).join(', ')+(a.length>3?'...':'');

// --- quem entra
async function convidado(meu,code){
 const N={host:false,code,fila:[],w:[],jog:false};let p,vi=0,rodando=false,fora=false,abre=null,dono=true;
 const manda=m=>p&&p.manda(m),oi=sou=>manda({t:'oi',nome:meu,...(sou!=null?{sou}:{})});
 const em={msg:m=>{if(m._){dono=!!m.on;if(dono){vi=Date.now();oi()}return}recebe(m)},
  cai:c=>{if(c===4001){cai('Você entrou em outra aba','A partida continua por lá.');return}if(c===4004||c===4008||c===4000){if(abre)abre.no(c===4008?'cheia':'nada');else cai('A sala fechou','Quem criou a sala saiu.')}}};
 const cai=(t,m)=>{if(NET!==N)return;N.sair();aviso(t,m)};
 function recebe(m){if(fora||!m)return;vi=Date.now();if(abre&&m.t!=='b')abre.ok();
  if(m.t==='b')return;if(m.t==='nao')return cai('Não deu para entrar',m.m==='cheia'?'A sala está cheia.':'A partida já começou. Peça para avisarem quando acabar.');
  if(m.t==='quem')return quem(m.l,i=>{modal('');oi(i)},()=>{N.sair();title()});
  if(m.t==='fim')return cai('A sala fechou','Quem criou a sala saiu.');
  if(m.t==='sala'){N.jog=false;N.fila=[];N.w=[];if(q)solta();telaSala(m.l,m.n,m.me,m.al,m.ex||[]);return}
  if(m.t==='px'){return}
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
 N.sair=()=>{fora=true;clearInterval(N.bate);manda({t:'sai'});faixa();setTimeout(()=>p&&p.mata(),400);N.jog=false;io={stop:true};tira()};
 NET=N;try{await new Promise((ok,no)=>{const m=setTimeout(()=>abre.no(p.on&&!dono?'ausente':'rede'),15000);abre={ok:()=>{clearTimeout(m);abre=null;ok()},no:e=>{clearTimeout(m);abre=null;no(Error(e))}};p=tubo(()=>`${code}?id=${meuId}`,em)})}catch(e){fora=true;p&&p.mata();if(NET===N)NET=null;throw e}ses('sala',code);sv('ult',{code,t:Date.now()});
 // caiu? fica tentando, sem expulsar ninguém
 let n=0;N.bate=setInterval(()=>{if(++n%4===0)manda({t:'b'});faixa(!p.on?'Sem conexão. Tentando voltar...':!dono||Date.now()-vi>13000?'Quem criou a sala perdeu a conexão. Esperando voltar...':'')},1000)}
function quem(l,f,sai){recado('Quem é você?','A partida já começou. Escolha o seu lugar para voltar.',[...l.map(([i,n])=>[esc(n),1]),['Sair',0]],k=>k<l.length?f(l[k][0]):sai())}

// --- relógio
let ultT=null,alvoT=0,cheio=60;function tique(){const p=NET&&NET.prazo&&S&&!S.end&&(NET.on||NET.jog)?NET.prazo():null,b=$('tm');if(!p){b.className='';document.querySelectorAll('.tt').forEach(e=>e.textContent='');ultT=null;return}
 const s=Math.max(0,Math.ceil((p[0]-Date.now())/1000)),f=s<=10;if(Math.abs(p[0]-alvoT)>900){alvoT=p[0];cheio=s<=16?15:s<=31?30:60}b.className='on'+(p[1]?' eu':'')+(f?' fim':'');b.firstElementChild.style.transform=`scaleX(${Math.min(1,s/cheio)})`;document.querySelectorAll('.tt').forEach(e=>{e.textContent=s+' s';e.classList.toggle('fim',f)});if(p[1]&&f&&s&&s!==ultT)sfx('tic');ultT=s}setInterval(tique,250);

// --- telas da sala
const ERRO={nada:'Não achei essa sala. Confira o código. Ela só existe enquanto quem criou está com o jogo aberto.',rede:'Não consegui conectar. Confira a internet e tente de novo.',ocupada:'Tente de novo.',cheia:'A sala está cheia.',ausente:'A sala existe, mas quem criou está sem conexão. Tente de novo daqui a pouco.'};
function aviso(t,m){recado(t,m,[['Voltar',1]],()=>title())}
function sorteio(){const P=NET.placar;modal(itCarta(`Só você sabe. A partida já vai começar.${P.al>1?`<br><b>Partida ${P.j}.</b> Vence quem ganhar ${P.al} primeiro.`:''}`,'Entendi'),'int');setTimeout(()=>sfx('card'),calm?0:650);const el=$('ok');el.onclick=()=>guarda();setTimeout(()=>{if($('ok')===el)guarda()},6800)}
function online(cod){const W=lg2.matches,V=!cod&&guardada(),ul=ld('ult');let nm0=ld('nome')||'',cc0=(cod||ses('sala')||(ul&&Date.now()-ul.t<3*36e5?ul.code:'')||'').toUpperCase(),indo=false;
 const campo=`<input id="nn" type="text" maxlength="12" autocomplete="off" value="${esc(nm0)}" placeholder="Escreva aqui" aria-label="Seu nome">`,op=(w,f)=>`<div style="display:grid;gap:${W?20:26}px">${passo('Jogadores',opt.n,'n',3,6,w,f)}${passo('Vitórias',opt.al,'al',1,10,w,f)}</div>`,
  cria=(w,h,f)=>V?`<button class="bt" id="vs" style="width:${w}px;height:${h}px;font-size:${f*.76}px">Voltar para a sala<small>Código ${esc(V.code)}</small></button>`:`<button class="bt" id="cr" style="width:${w}px;height:${h}px;font-size:${f}px">Criar sala</button>`,
  lts=f=>`<label class="lts" style="font-size:${f}px;gap:${W?10:12}px">${[0,1,2,3].map(()=>'<b class="z"></b>').join('')}<input id="cc" type="text" maxlength="4" autocomplete="off" autocapitalize="characters" spellcheck="false" aria-label="Código da sala" value="${esc(cc0)}"></label>`;
 palco({bg:'fogo',re:()=>{if(indo)return;sv('nome',$('nn')?$('nn').value:nm0);online(cod)},ve:W?VEL:'linear-gradient(#08060ae6 0,#08060ab0 38%,#08060a00 56%,#08060a00 80%,#08060ae8 88%)',h:ordem(FACE.map((f,i)=>[f,i])).filter(x=>x[1]<opt.n).map(x=>boneco(x[0],'s')).join('')+(W?
  `<h1 class="w" style="left:90px;top:60px;font-size:96px;white-space:nowrap">Jogar online</h1><div class="w so" style="left:90px;top:196px;width:440px"><div class="a" style="font-size:38px;margin-bottom:12px">Seu nome</div>${campo}</div><div class="w" style="left:90px;top:370px">${op(440,38)}</div><div class="w" style="left:90px;top:552px">${cria(440,116,64)}</div>${V?`<button class="pt w" id="cr" style="left:556px;top:578px;font-size:32px">Criar outra</button>`:''}
   <div class="w so" style="left:90px;top:706px"><div class="a" style="font-size:38px;margin-bottom:18px">Já tem um código?</div><div style="display:flex;align-items:center;gap:28px">${lts(76)}<button class="pt" id="en" style="font-size:42px">Entrar</button></div></div><p id="er" role="alert" style="left:90px;top:908px;width:620px"></p>`:
  `<h1 class="w" style="left:0;right:0;top:64px;text-align:center;font-size:104px">Jogar online</h1><div class="w so" style="left:220px;top:196px;width:640px;font-size:62px"><div class="a" style="font-size:46px;margin-bottom:14px">Seu nome</div>${campo}</div><div class="w" style="left:220px;top:394px">${op(640,54)}</div><div class="w" style="left:220px;top:660px">${cria(640,136,80)}</div>${V?`<button class="pt w" id="cr" style="left:390px;top:822px;font-size:46px">Criar outra</button>`:''}
   <div class="w so" style="left:0;right:0;top:1640px;display:grid;justify-items:center"><div class="a" style="font-size:46px;margin-bottom:18px">Já tem um código?</div><div style="display:flex;align-items:center;gap:34px">${lts(102)}<button class="pt" id="en" style="font-size:56px">Entrar</button></div></div><p id="er" role="alert" style="left:60px;right:60px;top:1500px;font-size:38px;text-align:center"></p>`)+vtr()});
 const pinta=()=>{const e=$('cc'),v=e.value=e.value.toUpperCase().replace(/[^A-Z]/g,'').slice(0,4);document.querySelectorAll('.lts b').forEach((b,i)=>{b.textContent=v[i]||'';b.className=(v[i]?'':'z')+(i===Math.min(3,v.length)?' f':'')})};pinta();$('cc').oninput=pinta;
 steps((k,d)=>{if(indo)return;if(k==='n')opt.n+=d;else opt.al+=d;sv('opt',opt);sv('nome',$('nn').value.trim());ses('sala',$('cc').value);online(cod&&$('cc').value)});
 $('ok').onclick=()=>{if(!indo)title()};
 const vai=async(f,b,t)=>{if(indo)return;wake();const nm=$('nn').value.trim();if(!nm){$('er').textContent='Escreva seu nome primeiro.';$('nn').focus();return}sv('nome',nm);indo=true;const tt=b.innerHTML;b.textContent=t;$('er').textContent='';try{await f(nm)}catch(e){console.warn(e);if($('er')){$('er').textContent=ERRO[e.message]||ERRO.rede;b.innerHTML=tt}}indo=false};
 if($('vs'))$('vs').onclick=()=>vai(n=>anfitriao(n,V),$('vs'),'Voltando...');$('cr').onclick=()=>vai(n=>anfitriao(n),$('cr'),'Criando...');$('en').onclick=()=>{const c=$('cc').value.trim().toUpperCase();if(c.length!==4){$('er').textContent='O código tem 4 letras.';return}vai(n=>convidado(n,c),$('en'),'Entrando...')};$('cc').onkeydown=e=>{if(e.key==='Enter')$('en').click()}}
let slA=[];function telaSala(l,vagas,eu,al,ex=[]){const W=lg2.matches,host=NET.host,link=location.protocol.startsWith('http')?location.href.split('#')[0]+'#sala-'+NET.code.toLowerCase():'';$('game').classList.add('menu');clear();$('pr').className='';
 const L=ordem(FACE.map((f,i)=>[f,i]).filter(x=>x[1]<vagas)),nv=slA;slA=l.map(s=>s.nome);
 const h=L.map(([f,i])=>boneco(f,l[i]?'b':'s',l[i]&&nv.length&&!nv.includes(l[i].nome)?'en':'')).join('')+L.map(([f,i])=>{if(l[i])return nmT(f,esc(l[i].nome),i===eu?'ve':'',1,!i);const [x,y]=topo(f);return `<button class="cvd" data-cv="1" style="left:${x}px;top:${y-4}px;font-size:${W?28:30}px"><i>+</i>Convidar</button>`}).join(''),
  op=(w,f)=>host?`<div style="display:grid;gap:${W?26:32}px">${passo('Jogadores',vagas,'n',Math.max(3,l.length),6,w,f)}${passo('Vitórias',al,'al',1,10,w,f)}</div>`:`<div class="${W?'t1':'t2'}">Esperando <em>${esc(l[0].nome)}</em> começar.${al>1?`<br>Vence quem ganhar <em>${al}</em> partidas primeiro.`:''}</div>`,cd=f=>`<div class="cdg" style="font-size:${f}px;gap:${W?10:18}px" aria-label="Código ${esc(NET.code)}">${[...NET.code].map(c=>`<b>${esc(c)}</b>`).join('')}</div>`,cp=link?'Copiar convite':'Copiar código';
 palco({bg:'fogo',re:()=>NET&&telaSala(l,vagas,eu,al,ex),ve:W?'linear-gradient(90deg,#08060ad9 0,#08060a99 20%,#08060a00 36%)':VEC,h:h+(W?`<h2 class="w" style="left:76px;top:56px;font-size:36px">Código da sala</h2><div class="w" style="left:70px;top:108px">${cd(94)}</div><button class="pt w" id="cp" data-cv="1" style="left:74px;top:276px;font-size:32px">${cp}</button><div class="w so" style="left:74px;top:440px;width:470px">${op(390,34)}</div>${host?`<button class="bt w" id="go" style="left:1075px;top:930px;width:390px;height:120px;font-size:60px">Começar${l.length<vagas?'<small>Vagas viram bots</small>':''}</button>`:''}`:
 `<h2 class="w" style="left:0;right:0;top:78px;text-align:center;font-size:50px">Código da sala</h2><div class="w" style="left:0;right:0;top:152px;display:flex;justify-content:center">${cd(156)}</div><div class="w" style="left:0;right:0;top:424px;text-align:center"><button class="pt" id="cp" data-cv="1" style="font-size:52px">${cp}</button></div><div class="w so" style="${host?'left:220px;width:640px':'left:80px;right:80px;text-align:center'};top:${host?590:620}px">${op(640,54)}</div>${host?`<button class="bt w" id="go" style="left:275px;top:1746px;width:530px;height:142px;font-size:76px">Começar${l.length<vagas?'<small>Vagas viram bots</small>':''}</button>`:''}`)+vtr('Sair')});
 $('ok').onclick=()=>{slA=[];NET&&NET.sair();title()};document.querySelectorAll('[data-cv]').forEach(e=>e.onclick=async()=>{const t=link||NET.code,b=$('cp');try{await navigator.clipboard.writeText(t);b.textContent='Copiado!'}catch{b.textContent=link?NET.code:t}});if(!host)return;
 $('go').onclick=()=>{slA=[];NET.vai()};steps((k,d)=>k==='n'?NET.vaga(vagas+d):NET.serie(al+d))}
addEventListener('beforeunload',e=>{if(NET&&NET.host)e.preventDefault()});

