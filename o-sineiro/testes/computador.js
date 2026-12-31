/* teclado, mouse e controle no computador: node testes/computador.js [pasta das capturas] */
const {chromium}=require('playwright'),path=require('path');const R=(process.argv[2]||require('os').tmpdir())+'/';
const URL='file://'+path.resolve(__dirname,'../prototipo/index.html');
(async()=>{const b=await chromium.launch();let falhas=0;const ok=(n,v,x)=>{if(!v)falhas++;console.log(v?'ok   ':'FALHA',n,x===undefined?'':JSON.stringify(x))};
const nova=async(w,h,o={})=>{const pg=await b.newPage({viewport:{width:w,height:h},...o});pg.on('pageerror',e=>ok('sem erros',false,e.message));await pg.route(/^https?:/,r=>r.abort());
 await pg.addInitScript(()=>{window.gp=null;navigator.getGamepads=()=>[window.gp]});await pg.goto(URL);await pg.waitForTimeout(600);return pg};
await Promise.all([(async()=>{/* teclado e mouse */
 const pg=await nova(1920,1080),ev=c=>pg.evaluate(c),k=async(t,ms=60)=>{await pg.keyboard.press(t);await pg.waitForTimeout(ms)};
 await pg.screenshot({path:R+'pc-titulo.png'});await k('Enter',300);ok('Enter começa',await ev('jogo.mode')=='hist');await pg.screenshot({path:R+'pc-abertura.png'});await k('Escape',1200);ok('Esc pula a abertura',await ev('jogo.mode')=='walk');
 const x=await ev('jogo.P.x');await pg.keyboard.down('d');await pg.waitForTimeout(400);await pg.keyboard.up('d');ok('D anda',await ev('jogo.P.x')>x+.5);
 await ev("Object.assign(jogo.P,{x:15,y:36.5,ac:0});0");await pg.waitForTimeout(400);
 for(const [n,dx,dy,f] of [['direita',300,0,0],['cima',0,-300,-Math.PI/2],['esquerda',-300,0,Math.PI]]){await ev('jogo.P.ac=0;jogo.P.ct=0');await pg.mouse.click(960+dx,540+dy);const r=await ev('[jogo.P.f,jogo.P.ac]');ok('clique bate para a '+n,Math.abs(Math.atan2(Math.sin(r[0]-f),Math.cos(r[0]-f)))<.35&&r[1]>0,r);await pg.waitForTimeout(500)}
 await pg.mouse.click(700,500,{button:'right'});ok('botão direito esquiva',await ev('jogo.P.dod')>0);await pg.waitForTimeout(900);
 await k('q',20);ok('Q toca o sino',await ev('jogo.P.bc')>0);
 await ev('jogo.P.hp=2;jogo.G.pocoes=1');await k('r');ok('R bebe poção',await ev('jogo.G.pocoes')==0);
 await ev("Object.assign(jogo.P,{x:13,y:35.8})");await pg.waitForTimeout(500);await pg.screenshot({path:R+'pc-vila.png'});await k(' ');ok('Espaço fala',await ev('!!jogo.talk'));await pg.screenshot({path:R+'pc-fala.png'});for(let i=0;i<20&&await ev('!!jogo.talk');i++)await k(' ',30);ok('Espaço termina a conversa',!(await ev('!!jogo.talk')));
 await k('b',150);ok('B abre a mochila',await pg.isVisible('#bolsa'));await k('ArrowRight');await k('ArrowRight');ok('setas andam na mochila',await ev("document.activeElement.id")=='bMus');await k('Enter');ok('Enter desliga a música',(await pg.textContent('#bMus')).includes('desligada'));await pg.screenshot({path:R+'pc-mochila.png'});await k('Escape');ok('Esc fecha',!(await pg.isVisible('#bolsa')));
 await ev('jogo.G.pend=1');await pg.waitForTimeout(700);ok('bônus aparece',await pg.isVisible('#sobe'));await pg.screenshot({path:R+'pc-bonus.png'});await k('2');ok('tecla 2 escolhe',!(await pg.isVisible('#sobe')));
 await k('f',200);ok('F põe em tela cheia',await ev('!!document.fullscreenElement'));await k('f',200);
})(),(async()=>{/* controle */
 const pg=await nova(1366,768),ev=c=>pg.evaluate(c),bt=async(i,ms=80)=>{await ev(`gp={axes:[0,0],buttons:Array.from({length:16},(_,j)=>({pressed:j==${i}}))}`);await pg.waitForTimeout(ms);await ev("gp.buttons.forEach(b=>b.pressed=false)");await pg.waitForTimeout(80)};
 await bt(0,120);ok('controle: A começa',await ev('jogo.mode')=='hist');await bt(9);await pg.waitForTimeout(1100);ok('controle: Start pula a abertura',await ev('jogo.mode')=='walk');
 const x=await ev('jogo.P.x');await ev('gp.axes=[1,0]');await pg.waitForTimeout(400);await ev('gp.axes=[0,0]');ok('controle: alavanca anda',await ev('jogo.P.x')>x+.5);ok('controle: rótulos',await pg.textContent('#bC kbd')=='RB');
 await bt(1,40);ok('controle: B esquiva',await ev('jogo.P.dc')>0);await bt(2,40);ok('controle: X toca o sino',await ev('jogo.P.bc')>0);
 await bt(9);ok('controle: Start abre a mochila',await pg.isVisible('#bolsa'));await bt(15);await bt(15);await bt(0);ok('controle: menu',(await pg.textContent('#bMus')).includes('desligada'));await bt(1);ok('controle: B fecha',!(await pg.isVisible('#bolsa')));await pg.screenshot({path:R+'pc-controle.png'});
 await ev("jogo.pausa(true);jogo.vai('gruta')");await pg.waitForTimeout(900);await ev("jogo.auto=true;jogo.G.feito.gruta=1;Object.assign(jogo.P,{x:13,y:17.5});for(let i=0;i<260;i++)jogo.step(1/60);jogo.draw()");await pg.screenshot({path:R+'pc-luta.png'});
})(),(async()=>{/* celular continua igual */
 const pg=await nova(844,390,{hasTouch:true,isMobile:true});await pg.tap('#go');await pg.waitForTimeout(300);await pg.tap('#pula');await pg.waitForTimeout(1200);ok('celular: direcional na tela',await pg.isVisible('#stick')&&!(await pg.isVisible('#bA kbd')),await pg.evaluate('jogo.modo'));await pg.screenshot({path:R+'pc-celular.png'});
})()]);await b.close();console.log(falhas?falhas+' falha(s)':'tudo certo');process.exitCode=falhas?1:0})()
