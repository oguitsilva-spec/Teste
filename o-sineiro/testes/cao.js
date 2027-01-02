/* Fubá, o cão: node testes/cao.js [pasta das capturas] */
const {chromium}=require('playwright'),path=require('path');const R=(process.argv[2]||require('os').tmpdir())+'/';
(async()=>{const b=await chromium.launch();let falhas=0;const ok=(n,v,x)=>{if(!v)falhas++;console.log(v?'ok   ':'FALHA',n,x===undefined?'':JSON.stringify(x))};
const pg=await b.newPage({viewport:{width:1000,height:560}}),ev=c=>pg.evaluate(c),foto=async n=>{await ev('J.draw()');await pg.waitForTimeout(450);await pg.screenshot({path:R+'cao-'+n+'.png'})};pg.on('pageerror',e=>ok('sem erros',false,e.message));await pg.route(/^https?:/,r=>r.abort());
await pg.goto('file://'+path.resolve(__dirname,'../prototipo/index.html'));await pg.waitForTimeout(600);await pg.click('#go');
await ev("jogo.pausa(true);J=jogo;C=J.cao;em=(x,y)=>Object.assign(J.P,{x,y,vx:0,vy:0,inv:0});dC=()=>Math.hypot(J.P.x-C.x,J.P.y-C.y);w=n=>{for(let i=0;i<n;i++)J.step(1/60)};fala=()=>{let n=0;while(J.talk&&n++<30)J.advance()};J.auto=true;J.fimHist()");await pg.waitForTimeout(900);
await ev('em(11.6,32.7);w(20)');ok('botão Chamar',(await pg.textContent('#bA span'))=='Chamar');await foto('dorme');
await ev('J.act()');await foto('fala');await ev('fala();w(5)');ok('foi chamado',await ev('J.G.cao==1'));await foto('chamou');
ok('segue de perto',await ev("(()=>{J.keys.r=1;let m=0;for(let i=0;i<110;i++){J.step(1/60);m=Math.max(m,dC())}J.keys.r=0;w(90);return m<4.6&&dC()<3.2})()"),await ev('dC()'));
await ev('em(9.6,24.6);w(5);w(110)');ok('aponta a fita de Clara',await ev('C.alvo&&C.alvo[0]==4.3&&C.x<J.P.x-1'),await ev('[C.x,C.y,J.P.x]'));await foto('fareja');
await ev('J.got=true;J.CASAS.forEach(c=>{J.G.eq[c.item]=J.G.am[c.item]=1});em(14,37);w(30);em(14,37.4);w(160)');ok('botão Carinho',(await pg.textContent('#bA span'))=='Carinho',await pg.textContent('#bA span'));await ev('em(C.x+.9,C.y);w(6);J.act();w(8)');ok('carinho dado',await ev('J.G.feito.carinho==1'));await foto('carinho');
await ev('J.abreBolsa()');ok('na mochila',(await pg.textContent('#itens')).includes('Fubá'));await foto('mochila');await ev('J.abreBolsa()');
/* mata: baú no faro e fagulha que corre atrás dele */
await ev("J.vai('mata')");await pg.waitForTimeout(700);await ev("J.fags.length=0;em(10,33);w(150)");ok('fareja baú na mata',await ev('!!C.alvo'),await ev('C.alvo'));await foto('mata');
await ev("J.povoa();C.esp=0;em(15.5,35);w(30)");ok('distrai a fagulha',await ev('!!C.quem&&J.fags.includes(C.quem)'));await foto('fagulha');
await ev("em(21,18.5);J.P.hp=5;w(1);Object.assign(J.guarda,{x:22.6,y:16.4,luta:true,st:'segue',t:.5});w(1);C.quem=null;J.guarda.t=.5;C.esp=0;w(2)");ok('distrai a chama',await ev("C.quem==J.guarda&&J.guarda.t>2"),await ev("[C.esp,C.lat,!!C.quem,J.guarda.st,J.guarda.t,J.guarda.luta,J.mode,!!J.talk,J.P.hp]"));const r=await ev("(()=>{let n=0;for(let i=0;i<120;i++){J.step(1/60);if(J.guarda.st!='segue')n++}return n})()");ok('a chama não ataca enquanto isso',r==0,r);await foto('chama');
/* Brasa */
await ev("J.vai('gruta')");await pg.waitForTimeout(700);await ev("J.G.feito.gruta=1;em(13,17.5);w(260)");ok('luta começou',await ev("J.mode=='fight'"));
ok('distrai Brasa',await ev("(()=>{C.esp=0;for(let i=0;i<600;i++){J.P.inv=1;J.step(1/60);if(C.quem==J.B)return true}return false})()"));await ev('w(40)');await foto('brasa');
const q=await ev("(()=>{let n=0;for(let i=0;i<2400;i++){J.P.inv=1;const a=C.quem;J.step(1/60);if(C.quem&&!a)n++;if(!isFinite(C.x)||dC()>11)return-1}return n})()");ok('não distrai toda hora (40 s)',q>=1&&q<=3,q);
/* salvar e continuar; novo jogo começa sem ele */
await pg.reload();await pg.waitForTimeout(500);await pg.click('#go');await pg.waitForTimeout(300);ok('continua com ele depois de salvar',await ev('jogo.G.cao==1'));
await b.close();console.log(falhas?falhas+' falha(s)':'tudo certo');process.exitCode=falhas?1:0})().catch(e=>{console.log('FALHA',e.message);process.exit(1)})
