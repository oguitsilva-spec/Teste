from pathlib import Path
RAIZ=Path(__file__).resolve().parent.parent
CAP=RAIZ/'testes'/'capturas'
JOGO=(RAIZ/'prototipo'/'index.html').as_uri()
from playwright.sync_api import sync_playwright
BOT='''(cfg)=>{const j=jogo,log=[];const go=(x,y,lim=900,r=.35)=>{let n=0;while(j.dirTo(x,y)>r&&n++<lim){j.step(1/60);if(j.mode!='walk')break}j.joy.x=j.joy.y=0;return n<lim};
const w=n=>{for(let i=0;i<n;i++)j.step(1/60)};window.go=go;window.w=w;
log.push(['old',go(13,35.6)]);j.act();for(let i=0;i<8;i++)j.advance();
log.push(['s1',go(17.5,35.3)&&go(18.6,35.6,900,.5)]);w(50);j.ringBell();
log.push(['s2',go(15,36)&&go(12.4,36.6)]);w(50);j.ringBell();
log.push(['s3',go(15.4,35.6)&&go(16,31.4)]);w(50);j.ringBell();w(120);log.push(['open',j.open]);
log.push(['corr',go(13.6,29)&&go(13,26.5)&&go(13,23.7)&&go(10.4,23.3)&&go(9.6,24)&&go(8,24.1)&&go(4.8,23.8)]);for(let i=0;i<4;i++)j.advance();
log.push(['back',go(8,24.1)&&go(9.6,24)&&go(10.4,23.3)&&go(13,23.5)]);return log}'''
CASAS='''()=>{const j=jogo,{P}=j,log=[];const go=(x,y,r=.3)=>{let n=0;while(j.dirTo(x,y)>r&&n++<900)j.step(1/60);j.joy.x=j.joy.y=0;return n<900};
const w=n=>{for(let i=0;i<n;i++)j.step(1/60)},fala=()=>{for(let i=0;i<6;i++)j.advance()};
const rota=[[2,[[10.2,36.2],[9.6,36.9],[7.75,37.5]]],[0,[[9.6,36.9],[10.2,36],[10.2,33],[9.5,31.2],[7.75,30.9]]],[1,[[9.5,31.2],[13,32],[16,34.2],[19.6,34.7]]]];
for(const [i,ps] of rota){const c=j.CASAS[i],a=ps.every(p=>go(...p));w(2);j.act();const e=!!j.casa;const b=go(c.rx+5,c.ry+3.4)&&go(c.rx+7.6,c.ry+2);j.act();fala();
 const q=c.potes[0],v=go(c.rx+5,c.ry+3.4)&&go(c.rx+5,c.ry+5.5)&&go(c.rx+q[0]+(q[0]<5?1.1:-1.1),c.ry+5.5);w(30);j.act();w(40);const o=go(c.rx+5,c.ry+5.6)&&(()=>{let n=0;while(j.casa&&n++<200){j.dirTo(c.rx+5,c.ry+7);j.step(1/60)}j.joy.x=j.joy.y=0;return !j.casa})();log.push([c.n,a,e,b,v,o])}
go(16,34.4);go(13,36.4);return{log,itens:Object.keys(j.G.eq),pocoes:j.G.pocoes,nivel:j.G.nivel}}'''
FIGHT='''(smart)=>{const j=jogo,{P,B,pools}=j;let n=0,c=0,wets=0,pw=0,usou=0;while(j.mode=='fight'&&n++<60*400){
 const d=Math.hypot(P.x-B.x,P.y-B.y);if(B.wet>0&&pw<=0)wets++;pw=B.wet;
 if(!smart){j.dirTo(B.x,B.y);if(n%20==0)j.act()}
 else if(B.wet>0){if(d>2.6)j.dirTo(B.x,B.y);else j.joy.x=j.joy.y=0;if(B.wet<4.8)j.ringBell();j.act()}
 else{const p=pools.filter(p=>p.t<=0).sort((a,b)=>Math.hypot(a.x-P.x,a.y-P.y)-Math.hypot(b.x-P.x,b.y-P.y))[0];
  if(B.st=='rush'&&d<4){j.dirTo(P.x-Math.sin(B.f)*3,P.y+Math.cos(B.f)*3);j.dodge()}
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
        shot('0'); pg.click('#go'); pg.evaluate('jogo.pausa(true);for(let i=0;i<30;i++)jogo.step(1/60)'); shot('1')
        print('casas',pg.evaluate(CASAS)); shot('1b')
        print(name,pg.evaluate(BOT));
        pg.evaluate('go(13,17.5);w(75)'); shot('2'); pg.evaluate('w(120)'); print(pg.evaluate('jogo.mode'))
        pg.evaluate("for(let i=0;i<900&&jogo.B.st!='aim'&&jogo.mode=='fight';i++)jogo.step(1/60);w(15)"); shot('3')
        print('dumb',pg.evaluate(FIGHT,False)); pg.wait_for_timeout(100); shot('4')
        for k in range(6):
            if pg.evaluate('jogo.mode')!='menu': break
            pg.click('#mB button'); print('smart',pg.evaluate(FIGHT,True))
        if pg.evaluate('jogo.mode')=='win':
            pg.evaluate('w(230)'); pg.wait_for_timeout(1700); shot('5'); pg.evaluate('go(13,35.6);jogo.act();jogo.advance();jogo.advance()'); shot('6')
        pg.close()
    pg=b.new_page(viewport={'width':844,'height':390}); pg.goto(JOGO); pg.click('#go'); pg.evaluate('jogo.pausa(true)'); pg.evaluate(BOT); pg.evaluate("go(13,17.5);w(200);Object.assign(jogo.B,{st:'wet',wet:4,x:13,y:10});jogo.P.x=13;jogo.P.y=12.6;jogo.P.bc=0;jogo.ringBell();w(8);jogo.act();w(4);jogo.draw()"); pg.screenshot(path=str(CAP/'ponto_fraco.png'))
    b.close()
