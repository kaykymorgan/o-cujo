// confere, uma por uma, as regras de Caçadores e Feras
const fs=require('fs');const src=fs.readFileSync(__dirname+'/../src/engine.js','utf8').replace('const roll = () => 1 + ri(6)','const roll = () => globalThis.DD.length ? globalThis.DD.shift() : 1 + ri(6)').replace('return { CB,','return { step, CB,');globalThis.DD=[];
const R=new Function(src+';return R')();let EX=[1,3];let ok=0,ruim=0;const T=(n,c)=>{c?ok++:(ruim++,console.log('FALHOU',n))};let u=5000;
const cd=(id,k)=>({u:u++,id,...(k?{k:{u:u++,id:k===1?id:k}}:{})}),mk=(f,n=4)=>{const S=R.create(n,8,EX);S.start=0;S.ph='turn';S.i=0;S.round=2;S.obj=null;S.F={};S.fz=[];S.p.forEach(p=>{p.hand=[];p.coins=0});S.da=(i,...l)=>S.p[i].hand.push(...l.map(x=>typeof x==='string'?cd(x):x));f&&f(S);return S};
const roda=async(S,acao,resp={},n=1)=>{const L=[];for(let k=0;k<n&&!S.end;k++)await R.step(S,{ask:async(i,q)=>{L.push(q);if(q.t==='action')return acao(q,S);if(q.key==='rolar')return 1;let r=resp[q.key]!==undefined?resp[q.key]:q.id&&resp[q.id];if(typeof r==='function')r=r(q,i);if(r!==undefined){if(!q.opts.some(o=>o.v===r))throw Error('teste: '+q.key+' '+r+JSON.stringify(q.opts));return r}return R.bot(S,i,q)},fx:async e=>{L.push(e.m)},save(){}});return L};
const usa=id=>q=>q.legal.find(a=>a.k==='use'&&a.id===id),atk=t=>q=>q.legal.find(a=>a.k==='atk'&&a.t===t),moeda=q=>q.legal.find(a=>a.k==='coin'),comb=q=>q.legal.find(a=>a.k==='comb');const dado=(...x)=>{DD.length=0;DD.push(...x)};
(async()=>{let S,L,p,a;const lad=(id)=>R.CB[id].l;
 for(const id of Object.keys(R.C).filter(k=>!R.C[k].c))T('lado de '+id,!!R.CB[id]&&'cf'.includes(R.CB[id].l)&&R.CB[id].t.length>10);
 const lados=Object.values(R.CB).map(x=>x.l);T('11 a 11',lados.filter(x=>x==='c').length===11&&lados.filter(x=>x==='f').length===11);
 S=mk(S=>{S.da(0,cd('coveiro',1));S.grave=[cd('duende'),cd('papao'),cd('papao'),cd('bruxa')]});L=await roda(S,usa('coveiro'),{desenterra:q=>q.opts.find(o=>o.card==='papao').v});T('Coveiro: 2 do cemitério',S.p[0].hand.filter(c=>c.id==='papao').length>=2&&L.find(x=>x.key==='desenterra').opts.length===3&&!S.grave.some(c=>c.id==='papao'));
 S=mk(S=>{S.da(0,cd('coveiro',1));S.grave=[]});a=null;await roda(S,q=>{a=q.legal;return moeda(q)});T('Coveiro combinado: cemitério vazio não usa',!a.some(x=>x.id==='coveiro'));
 S=mk(S=>{S.da(0,'coveiro','duende');S.da(1,'papao');});await roda(S,usa('coveiro'),{coveiro:1});T('Coveiro comum: troca',S.p[1].hand[0].id==='duende'&&S.p[0].hand.some(c=>c.id==='papao'));
 S=mk(S=>S.da(0,cd('zumbi',1)));dado(5);await roda(S,usa('zumbi'),{zumbi:1});T('Zumbi: dano, Fera ganha vida, vírus 2',S.p[1].hp===7&&S.p[0].hp===9&&S.p[1].vi.n===2&&S.p[1].vi.cb===1);dado();await roda(S,moeda);T('vírus leva a vida',S.p[1].hp===6&&S.p[0].hp===10);
 S=mk(S=>S.da(0,'zumbi'));dado(5);await roda(S,usa('zumbi'),{zumbi:1});dado();await roda(S,moeda);T('Zumbi comum: vírus não dá vida',S.p[1].hp===6&&S.p[0].hp===9);
 S=mk(S=>{S.da(0,cd('zumbi',1));S.p[0].hp=2;S.p[0].be=1});dado(5);await roda(S,usa('zumbi'),{zumbi:1});T('Besta infecta com 2',S.p[1].hp===6&&S.p[0].hp===2);dado();await roda(S,moeda);T('Besta não ganha vida do vírus',S.p[1].hp===5&&S.p[0].hp===2);
 S=mk(S=>{S.is={by:3,t:2};S.da(0,'zumbi')});L=await roda(S,usa('zumbi'),{zumbi:2});T('Isca vale para o Zumbi',L.find(x=>x.id==='zumbi').opts.length===1&&S.p[2].hp===7);
 S=mk(S=>S.da(0,cd('mumia',1)));await roda(S,usa('mumia'),{mumia:2});await roda(S,atk(2));T('Múmia: bloqueia e dá vida',S.p[2].hp===8&&S.p[0].hp===9);S.i=3;await roda(S,atk(2));T('a cada ataque',S.p[2].hp===8&&S.p[0].hp===10);await roda(S,q=>q.legal.find(a=>a.k==='coin')).catch(()=>{});
 S=mk(S=>{S.da(0,cd('mumia',1));S.p[0].ex=1});await roda(S,(q,S)=>S.p[0].hand.some(c=>c.id==='mumia')?usa('mumia')(q):atk(1)(q),{mumia:1},2);T('atacar quem você enfaixou não dá vida',S.p[1].hp===8&&S.p[0].hp===8);
 S=mk(S=>S.da(0,'mumia'));await roda(S,usa('mumia'),{mumia:2});await roda(S,atk(2));T('Múmia comum não dá vida',S.p[2].hp===8&&S.p[0].hp===8);
 S=mk(S=>{S.da(0,cd('poltergeist',1));S.da(1,'dragao','duende');S.p[2].coins=5});await roda(S,usa('poltergeist'),{poltergeist:1,rouba:q=>q.opts.find(o=>o.card==='dragao').v,assombro:2});T('Poltergeist: carta e 3 moedas',S.p[0].hand.some(c=>c.id==='dragao')&&S.p[0].coins===3&&S.p[2].coins===2&&S.p[1].hand.length===1);
 S=mk(S=>{S.da(0,cd('poltergeist',1));S.da(1,'dragao');S.p[1].sh=1;S.p[2].coins=5});await roda(S,usa('poltergeist'),{poltergeist:1,assombro:2});T('Poltergeist: Escudo segura a carta',S.p[1].hand.length===1&&S.p[0].coins===3);
 // fantasma no modo
 S=mk();S.ph='gho';S.p[3].dead=true;S.p[3].al=[cd('papao',1),cd('duende')];S.da(1,'bruxa');dado(1);await roda(S,null,{fantasma:1,reviver:1});T('fantasma volta com a combinada',!S.p[3].dead&&S.p[3].hp===2&&S.p[3].hand.length===3&&!!S.p[3].hand[0].k&&S.p[3].be===1);
 S=mk(S=>{S.da(0,'sino');S.shop=[]});L=await roda(S,usa('sino'));T('Sino usa os ataques da caçada',!S.F.cdead&&L.some(x=>/ em «\d»: /.test(x)&&/Marcado|Devorar|Mordida|Uivo|Escolha|Dilacerar/.test(x)));
 S=mk(S=>{S.da(0,'necromante');S.grave=[cd('zumbi')]});dado(1);await roda(S,usa('necromante'),{zumbi:1});T('Necromante com Zumbi paga como Fera',S.p[1].hp===7&&S.p[0].hp===9);
 S=mk(S=>{S.da(0,cd('metamorfo',1));S.da(1,'mumia')});await roda(S,usa('metamorfo'),{espiar:1,mumia:0});T('Metamorfo combinado copia combinada',(S.p[0].fk||[]).join()==='0');
 S=mk(S=>{S.da(0,cd('metamorfo',1));S.da(1,'coveiro');S.grave=[cd('duende'),cd('bruxa')]});await roda(S,usa('metamorfo'),{espiar:1});T('Metamorfo combinado como Coveiro',S.p[0].hand.filter(c=>['duende','bruxa'].includes(c.id)).length>=2&&!S.grave.some(c=>['duende','bruxa'].includes(c.id)));
 S=mk(S=>S.da(0,'dragao','zumbi','coveiro'));a=null;await roda(S,q=>{a=q.legal.filter(x=>x.k==='comb');return moeda(q)});T('Dragão combina com Zumbi e não com Coveiro',a.length===1&&a[0].id2==='zumbi');
 EX=[2,3];
 S=mk(S=>S.da(0,cd('cupido',1)));await roda(S,usa('cupido'),{cupido:1,alvo2:2,flecha:1});T('Cupido: acerta os dois, moeda de Caçador',S.p[1].hp===7&&S.p[2].hp===7&&S.p[0].coins===2);
 S=mk(S=>S.da(0,cd('cupido',1)));L=await roda(S,usa('cupido'),{cupido:0,alvo2:2});T('Cupido em si: só o outro é opção',L.find(x=>x.id==='flecha').opts.map(o=>o.v).join()==='2'&&S.p[0].hp===7&&S.p[2].hp===7);
 S=mk(S=>S.da(0,cd('noiva',1)));await roda(S,usa('noiva'),{noiva:1});T('Noiva: cura 2',S.p[1].hp===10&&S.p[0].nv===1);a=null;await roda(S,q=>{a=q.legal;return moeda(q)});T('noivo não ataca',!a.some(x=>x.k==='atk'&&x.t===0));await roda(S,atk(0),{humano:null});T('dano vai para o noivo',S.p[0].hp===8&&S.p[1].hp===9&&S.p[0].nv==null);await roda(S,atk(0),{humano:null});T('só o próximo dano',S.p[0].hp===7);
 S=mk(S=>S.da(0,cd('noiva',1)));await roda(S,usa('noiva'),{noiva:2});S.i=4;S.start=0;S.i=0;S.round=3;await roda(S,moeda);T('Noiva acaba no próximo turno',S.p[0].nv==null);
 S=mk(S=>S.da(0,cd('abandonada',1)));await roda(S,usa('abandonada'),{abandonada:1});T('Abandonada: 2',S.p[1].hp===6&&S.p[0].coins===2);
 S=mk(S=>{S.da(0,cd('abandonada',1));S.p[0].dn={1:5};S.p[0].l1=3;S.tc=6});await roda(S,usa('abandonada'),{abandonada:1});T('Abandonada: 4 em quem feriu',S.p[1].hp===4&&S.p[0].coins===4);
 for(const [b,m,e] of [['rosa','rosa',[10,10,0,0]],['rosa','espinho',[9,7,3,0]],['espinho','rosa',[7,8,0,3]],['espinho','espinho',[7,6,0,0]]]){S=mk(S=>S.da(0,cd('amante',1)));const od=[];L=await roda(S,usa('amante'),{amante:1,encontro:(q,i)=>{od.push([i,q.ve]);return i===0?m:b}});const v=[S.p[0].hp,S.p[1].hp,S.p[0].coins,S.p[1].coins];T('Amante '+m+' x '+b+' '+v,od[0][0]===1&&od[1][1]===b&&v.join()===e.join())}
 S=mk(S=>{S.p[1].ci=1});await roda(S,atk(2),{paga:'vida'});T('Ciúmes vale na vida de Fera',S.p[0].hp===9&&S.p[1].hp===9);
 S=mk(S=>{S.an=[{a:0,b:1,n:3}]});a=null;await roda(S,q=>{a=q.legal;return moeda(q)});T('Anel vale no modo',!a.some(x=>x.k==='atk'&&x.t===1));
 // ações novas
 for(const ex of [[],[2],[1,3]]){EX=ex;const sem=S=>{S.F={};S.obj=null};
  S=mk(S=>{sem(S);S.da(0,'bruxa')});let v=[];await roda(S,q=>{v.push(q.legal.some(a=>a.k==='draw'));return q.legal.find(a=>a.k==='draw')||moeda(q)},{},2);T('carta livre, 1 vez, ex '+ex,v.join()==='true,false'&&S.p[0].hand.length===2&&S.i===1);
  S=mk(S=>{sem(S);S.deck=[];S.grave=[];S.ba=['duende','bruxa']});await roda(S,q=>q.legal.find(a=>a.k==='draw')||moeda(q));T('baralho novo',S.p[0].hand.length===1&&S.deck.length===1);
  S=mk(S=>{S.ph='obj';S.round=2;S.p[2].dead=true;S.p.forEach(p=>p.coins=1)});await roda(S,moeda);T('1 moeda por rodada para os vivos',S.p[0].coins===2&&S.p[1].coins===2&&S.p[2].coins===1)}
 S=mk(S=>{S.da(0,'sacerdote');S.p.forEach(p=>p.coins=2);S.F.cards=[{by:1,id:'ampulheta'},{by:1,id:'duende'}]});L=await roda(S,usa('sacerdote'),{penitencia:'duende'});T('Sacerdote sem Ampulheta',!L.find(x=>x.key==='penitencia').opts.some(o=>o.v==='ampulheta'));
 S=mk(S=>{S.da(0,...Array(8).fill('bruxa'));S.p[0].coins=9;S.shop=[cd('lamina')]});a=null;await roda(S,q=>{a=q.legal;return moeda(q)});T('mão cheia não pega nem compra',!a.some(x=>['draw','buy'].includes(x.k)));
 S=mk(S=>{S.da(0,...Array(7).fill('bruxa'));S.p[0].coins=9;S.shop=[cd('lamina')]});a=null;await roda(S,q=>{a=q.legal;return moeda(q)});T('com 7 ainda pega e compra',a.some(x=>x.k==='draw')&&a.some(x=>x.k==='buy'));
 S=mk(S=>{S.da(1,...Array(9).fill('bruxa'),'duende')});L=await roda(S,moeda);T('passou de 8: descarta até 8',S.p[1].hand.length===8&&L.filter(x=>x.key==='descarta').length===2);
 console.log(ok,'certos,',ruim,'errados')})();
