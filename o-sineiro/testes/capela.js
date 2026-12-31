/* capela, medalha e terço: node testes/capela.js [pasta das capturas] */
const {chromium}=require('playwright'),path=require('path');const R=(process.argv[2]||require('os').tmpdir())+'/';
(async()=>{const b=await chromium.launch();let falhas=0;const ok=(n,v,x)=>{if(!v)falhas++;console.log(v?'ok   ':'FALHA',n,x===undefined?'':JSON.stringify(x))};
const pg=await b.newPage({viewport:{width:1100,height:620}}),ev=c=>pg.evaluate(c);pg.on('pageerror',e=>ok('sem erros',false,e.message));await pg.route(/^https?:/,r=>r.abort());
await pg.goto('file://'+path.resolve(__dirname,'../prototipo/index.html'));await pg.waitForTimeout(600);await pg.click('#go');
await ev("jogo.pausa(true);J=jogo;w=n=>{for(let i=0;i<n;i++)J.step(1/60);J.draw()};fala=()=>{const r=[];let n=0;while(J.talk&&n++<30){r.push(J.talk.lines[J.talk.i]);J.advance()}return r};J.auto=true;J.fimHist()");await pg.waitForTimeout(1000);
/* dá para chegar a todo lugar da vila, a pé, e ninguém fica preso */
const r=await ev(`(()=>{const st=.2,k=(i,j)=>i+','+j,v=new Set(['65,179']),Q=[[65,179]];while(Q.length){const [i,j]=Q.pop();for(const [a,b] of [[1,0],[-1,0],[0,1],[0,-1]])if(!v.has(k(i+a,j+b))&&J.free((i+a)*st,(j+b)*st)){v.add(k(i+a,j+b));Q.push([i+a,j+b])}}
 const L=[...v].map(x=>x.split(',').map(y=>y*st)),p=(x,y,d)=>L.some(q=>Math.hypot(q[0]-x,q[1]-y)<d);return{gente:J.GENTE.every(g=>p(g.x,g.y+(g.loja?1.1:0),1.5)),casas:J.CASAS.every(c=>p(c.px,c.py,1))}})()`);ok('todos alcançáveis',r.gente&&r.casas,r);
await ev("Object.assign(J.P,{x:22.6,y:31.4});w(90)");await pg.screenshot({path:R+'cap-vila.png'});
await ev("C=J.CASAS[3];Object.assign(J.P,{x:C.px,y:C.py});w(2);J.act()");await pg.waitForTimeout(900);await ev('w(60)');ok('entra na capela',await ev("J.casa&&J.casa.n=='Capela'"));await pg.waitForTimeout(700);await pg.screenshot({path:R+'cap-dentro.png'});
await ev("Object.assign(J.P,{x:C.rx+5,y:C.ry+3});w(2);J.act()");ok('altar fala',(await ev('fala()')).length==3);
await ev("Object.assign(J.P,{x:C.rx+8,y:C.ry+2});w(2);J.act()");await pg.waitForTimeout(100);await pg.screenshot({path:R+'cap-medalha.png'});await ev('fala()');ok('medalha em uso',await ev("J.G.usa=='medalha'"));
await ev("J.got=true;J.auto=false;w(1);J.abreBolsa()");await pg.waitForTimeout(200);ok('terço na mochila',(await pg.textContent('#itens')).includes('Terço de Clara'));await pg.screenshot({path:R+'cap-mochila.png'});await ev('J.abreBolsa();J.auto=true');
await ev("J.won=true;w(1);Object.assign(J.P,{x:C.rx+5,y:C.ry+3});w(2);J.act()");const d=await ev('fala()');ok('altar depois de Brasa',d[0].startsWith('As velas'));await pg.screenshot({path:R+'cap-depois.png'});await ev('J.won=false');
await ev("Object.assign(J.P,{x:C.rx+5,y:C.ry+6.3});w(4)");await pg.waitForTimeout(900);await ev("w(5);J.vai('gruta')");await pg.waitForTimeout(900);await ev("J.G.feito.gruta=1;Object.assign(J.P,{x:13,y:17.5});w(260)");ok('luta começou',await ev("J.mode=='fight'"));
const g=await ev("(()=>{const h=J.P.hp,o=[];for(let i=0;i<1500&&o.length<2;i++){J.P.dod=0;const a=J.P.inv,x=J.P.hp;Object.assign(J.P,{x:J.B.x+.6,y:J.B.y+1});J.step(1/60);if(J.P.inv>a&&J.P.inv>1.2)o.push(J.P.hp-h)}return o})()");ok('protege só do primeiro golpe',g[0]==0&&g[1]==-1,g);
await b.close();console.log(falhas?falhas+' falha(s)':'tudo certo');process.exitCode=falhas?1:0})()
