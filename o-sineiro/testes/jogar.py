from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent
CAP=RAIZ/'testes'/'capturas'
JOGO=(RAIZ/'prototipo'/'index.html').as_uri()
from playwright.sync_api import sync_playwright
BOT='''(cfg)=>{const j=jogo,log=[];const go=(x,y,lim=900,r=.35)=>{let n=0;while(j.dirTo(x,y)>r&&n++<lim){j.step(1/60);if(j.mode!='walk')break}j.joy.x=j.joy.y=0;return n<lim};
const w=n=>{for(let i=0;i<n;i++)j.step(1/60)};window.go=go;window.w=w;
log.push(['old',go(13,35.6)]);j.act();for(let i=0;i<8;i++)j.advance();
log.push(['s1',go(16.8,35.6)&&go(17.6,35.9,900,.5)]);w(50);j.ringBell();
log.push(['s2',go(15,36)&&go(12.4,36.6)]);w(50);j.ringBell();
log.push(['s3',go(15.4,35.6)&&go(16,31.4)]);w(50);j.ringBell();w(120);log.push(['open',j.open]);
log.push(['corr',go(13.6,29)&&go(13,26.5)&&go(13,23.7)&&go(10.4,23.3)&&go(9.6,24)&&go(8,24.1)&&go(4.8,23.8)]);for(let i=0;i<4;i++)j.advance();
log.push(['back',go(8,24.1)&&go(9.6,24)&&go(10.4,23.3)&&go(13,23.5)]);return log}'''
CASAS='''()=>{const j=jogo,{P}=j,log=[];const go=(x,y,r=.3)=>{let n=0;while(j.dirTo(x,y)>r&&n++<900)j.step(1/60);j.joy.x=j.joy.y=0;return n<900};
const w=n=>{for(let i=0;i<n;i++)j.step(1/60)},fala=()=>{for(let i=0;i<6;i++)j.advance()};
const rota=[[2,[[10.2,36.2],[9.6,36.9],[7.75,37.5]]],[0,[[9.6,36.9],[10.2,36],[10.2,33],[9.5,31.2],[7.75,30.9]]],[1,[[9.5,31.2],[13,32],[16,34.4],[20.6,35.8],[23.35,35.5]]]];
for(const [i,ps] of rota){const c=j.CASAS[i],a=ps.every(p=>go(...p));w(2);j.act();const e=!!j.casa;const b=go(c.rx+5,c.ry+3.4)&&go(c.rx+7.6,c.ry+2);j.act();fala();
 const q=c.potes[0],v=go(c.rx+5,c.ry+3.4)&&go(c.rx+5,c.ry+5.5)&&go(c.rx+q[0]+(q[0]<5?1.1:-1.1),c.ry+5.5);w(30);j.act();w(40);const o=go(c.rx+5,c.ry+5.6)&&(()=>{let n=0;while(j.casa&&n++<200){j.dirTo(c.rx+5,c.ry+7);j.step(1/60)}j.joy.x=j.joy.y=0;return !j.casa})();log.push([c.n,a,e,b,v,o])}
go(20.6,35.9);go(16,34.6);go(13,36.4);return{log,itens:Object.keys(j.G.eq).concat(Object.keys(j.G.am)),pocoes:j.G.pocoes,nivel:j.G.nivel}}'''
# atravessa a mata e a masmorra. tudo=True visita os baús; False vai direto ao gigante
TRILHA='''(tudo)=>{const j=jogo,{P}=j,log=[];let quedas=0,passos=0;const fala=()=>{for(let i=0;i<8&&j.talk;i++)j.advance()};
const w=n=>{for(let i=0;i<n;i++){j.step(1/60);passos++}},luta=()=>{const f=j.fags.find(f=>Math.hypot(f.x-P.x,f.y-P.y)<2.3);if(f)j.act()};
const go=(...ps)=>{for(const [x,y,r=.4] of ps){const a=j.area;let n=0;while(j.dirTo(x,y)>r&&n++<900&&j.mode=='walk'&&j.area==a){luta();const h=P.hp;j.step(1/60);passos++;if(P.hp>h&&h==1)quedas++;if(j.talk)fala()}if(n>=900)return'preso em '+P.x.toFixed(1)+','+P.y.toFixed(1)+' indo a '+x+','+y}j.joy.x=j.joy.y=0;return true};
const abre=()=>{w(3);j.act();const t=!!j.talk;fala();return t};
log.push(['sai da vila',go([13,23.5],[13,19]),j.area]);
if(tudo){log.push(['gota',go([22,37],[20,35.8],[11,32],[10,31.2]),abre()]);log.push(['botas',go([10,32],[8,25],[12,20],[9,14],[9,13]),abre()]);log.push(['clareira',go([9,14],[12,20],[20,20])])}
else log.push(['direto',go([22,37.5],[23.6,37],[31,31],[31,22],[24,20.2])]);
log.push(['estela',go([20.3,22.3]),abre()]);go([21.7,21.6]);let k=0,g0=passos;while(!j.G.feito.guarda&&k++<60*150){const c=j.guarda,d=c?Math.hypot(P.x-c.x,P.y-c.y):9;if(j.talk){fala();continue}if(!c||!c.luta){j.dirTo(22.4,18.6);luta()}else if(tudo!=='burro'&&(c.st=='tremor'&&c.t<.12||c.st=='corre')&&d<4.5){j.dirTo(P.x-Math.sin(c.a)*3,P.y+Math.cos(c.a)*3);j.dodge()}else if(tudo!=='burro'&&c.st=='pulso'&&d<3.2)j.dirTo(P.x*2-c.x,P.y*2-c.y);else{if(d>2.4)j.dirTo(c.x,c.y);else j.joy.x=j.joy.y=0;if(d<2.9)j.act()}const hp=P.hp;j.step(1/60);passos++;if(c&&c.luta&&P.hp>hp+1&&Math.hypot(P.x-18.6,P.y-20)<.5)quedas++;if(P.hp<=2&&j.G.pocoes)j.pocao()}for(let i=0;i<260;i++){if(j.talk)fala();j.joy.x=j.joy.y=0;j.step(1/60)}k=((passos-g0)/60)|0;
log.push(['guardia',!!j.G.feito.guarda,k]);log.push(['fogueira',go([23.6,12],[23.6,8.4],[22.6,7.6]),(w(2),j.act(),P.hp)]);log.push(['porta',go([24,6.4],[24,5.6]),(w(2),j.act(),j.area)]);
log.push(['pedra',go([13,42],[10.6,37.6]),abre()]);
if(tudo){log.push(['badalo',go([7,40],[-.6,39.9],[-.6,38.4]),abre()]);go([-.6,39.9],[7,40])}
go([13,40],[13,30]);const toca=(x,y)=>{const a=go([x,y]);w(50);j.ringBell();return a};
log.push(['sinos',toca(10,30),toca(10,26.6),go([13,26.8]),toca(16.4,26.8),j.G.feito.gruta]);
if(tudo){log.push(['pocoes',go([22,27.3],[26.8,27],[26.8,25.6]),abre()]);go([26.8,27],[22,27.3],[16,27])}w(90);
log.push(['arena',go([13,25],[13,21],[13,16]),j.mode]);j.joy.x=j.joy.y=0;w(200);return{log,quedas,seg:passos/60|0,hp:P.hp,nivel:j.G.nivel,moedas:j.G.moedas,brasa:j.G.brasa,itens:Object.keys(j.G.eq).concat(Object.keys(j.G.am)),mode:j.mode}}'''
FIGHT='''(smart)=>{const j=jogo,{P,B,pools}=j;let n=0,c=0,wets=0,pw=0,usou=0;while(j.mode=='fight'&&n++<60*400){
 const d=Math.hypot(P.x-B.x,P.y-B.y);if(B.wet>0&&pw<=0)wets++;pw=B.wet;
 if(!smart){j.dirTo(B.x,B.y);if(n%20==0)j.act()}
 else if(B.wet>0){if(d>2.6)j.dirTo(B.x,B.y);else j.joy.x=j.joy.y=0;if(B.wet<4.8)j.ringBell();j.act()}
 else{const p=pools.filter(p=>p.t<=0).sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y))[0];
  const fg=j.fogos.find(f=>Math.hypot(f.x-P.x,f.y-P.y)<f.r+.5);if((B.st=='pulo'||B.st=='mira'&&B.t<.3)&&Math.hypot(B.tx-P.x,B.ty-P.y)<2.8||fg){const o=fg||{x:B.tx,y:B.ty},a=Math.atan2(P.y-o.y,P.x-o.x)+.4;j.dirTo(P.x+Math.cos(a)*3,P.y+Math.sin(a)*3)}
  else if(B.st=='rush'&&d<4){j.dirTo(P.x-Math.sin(B.f)*3,P.y+Math.cos(B.f)*3);j.dodge()}
  else if(p){const a=Math.atan2(p.y-B.y,p.x-B.x);let tx=p.x+Math.cos(a)*1.9,ty=p.y+Math.sin(a)*1.9;const l=j.dirTo(tx,ty);if(l<.8){j.joy.x=j.joy.y=0;if(B.st=='idle'||B.st=='rest')j.ringBell()}}
  else j.dirTo(13+(13-B.x),11+(11-B.y))}
 if(smart&&j.carga>=100){j.poder();usou++}if(smart&&P.hp<=2&&j.G.pocoes)j.pocao();
 j.step(1/60)}j.joy.x=j.joy.y=0;return{poder:usou,nivel:j.G.nivel,mode:j.mode,s:n/60,hp:P.hp,b:B.hp,wets}}'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,w,h in [('land',844,390),('port',390,844)]:
        pg=b.new_page(viewport={'width':w,'height':h},has_touch=True)
        pg.on('pageerror',lambda e:print('ERR',e)); pg.on('console',lambda m:m.type=='error' and print('C',m.text[:120]))
        pg.goto(JOGO); pg.wait_for_timeout(800)
        shot=lambda n:(pg.evaluate('jogo.draw()'),pg.screenshot(path=str(CAP/f'{name}_{n}.png')))
        shot('0'); pg.click('#go'); pg.evaluate('jogo.pausa(true);jogo.fimHist();jogo.auto=true;for(let i=0;i<30;i++)jogo.step(1/60)'); shot('1')
        print('casas',pg.evaluate(CASAS)); shot('1b')
        print(name,pg.evaluate(BOT));
        print('trilha',pg.evaluate(TRILHA,name=='land')); shot('2')
        pg.evaluate("for(let i=0;i<900&&jogo.B.st!='aim'&&jogo.mode=='fight';i++)jogo.step(1/60);w(15)"); shot('3')
        print('dumb',pg.evaluate(FIGHT,False)); pg.wait_for_timeout(100); shot('4')
        for k in range(6):
            if pg.evaluate('jogo.mode')!='menu': break
            pg.click('#mB button'); print('smart',pg.evaluate(FIGHT,True))
        if pg.evaluate('jogo.mode')=='win':
            pg.evaluate('w(230)'); pg.wait_for_timeout(1700); shot('5'); pg.evaluate('go(13,35.6);jogo.act();jogo.advance();jogo.advance()'); shot('6')
        pg.close()
    pg=b.new_page(viewport={'width':844,'height':390}); pg.goto(JOGO); pg.click('#go'); pg.evaluate('jogo.pausa(true);jogo.fimHist();jogo.auto=true'); pg.evaluate(BOT); pg.evaluate(TRILHA,False); pg.evaluate("Object.assign(jogo.B,{st:'wet',wet:4,x:13,y:10});jogo.P.x=13;jogo.P.y=12.6;jogo.P.bc=0;jogo.ringBell();w(8);jogo.act();w(4);jogo.draw()"); pg.screenshot(path=str(CAP/'ponto_fraco.png'))
    b.close()
