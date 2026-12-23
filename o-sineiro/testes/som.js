/* Mede cada efeito e cada música sem precisar ouvir: nome, pico, volume, volume num alto-falante de celular (só acima de 350 Hz), duração.
   Uso: node testes/som.js sfx | mus */
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const parte=process.argv[2];const pg=await b.newPage({viewport:{width:844,height:390}});pg.on('pageerror',e=>console.log('ERR',e.message));await pg.route(/^https?:/,r=>r.abort());await pg.goto('file://'+require('path').resolve(__dirname,'../prototipo/index.html'));await pg.waitForTimeout(500);
const r=await pg.evaluate(async(parte)=>{const J=jogo;J.pausa(true);const db=x=>x>0?+(20*Math.log10(x)).toFixed(1):-99;const out=[];
const mede=(a,sr)=>{let pk=0,m=0,f=0;const w=sr*.3|0;let s=0;for(let i=0;i<a.length;i++){const v=Math.abs(a[i]);if(v>pk)pk=v;if(v>.003)f=i;s+=v*v;if(i>=w)s-=a[i-w]**2;if(s/w>m)m=s/w}return[db(pk),db(Math.sqrt(m)),+(f/sr).toFixed(2)]};
const filtra=async(buf,hp)=>{const c=new OfflineAudioContext(1,buf.length,buf.sampleRate),s=c.createBufferSource(),l=c.createBiquadFilter(),l2=c.createBiquadFilter();for(const q of [l,l2]){q.type='highpass';q.frequency.value=hp}s.buffer=buf;s.connect(l).connect(l2).connect(c.destination);s.start();return (await c.startRendering()).getChannelData(0)};
const sr=32000;
if(parte=='sfx')for(const n in J.SOM){const c=new OfflineAudioContext(1,sr*5,sr);J.ligaSom(c);J.som(n);const b=await c.startRendering();const [p,l,d]=mede(b.getChannelData(0),sr),[,cel]=mede(await filtra(b,350),sr);out.push([n,p,l,cel,d].join('\t'))}
else for(const n in J.TRILHA){const m=J.TRILHA[n],T=Math.min(m.n*m.d,30),c=new OfflineAudioContext(1,sr*(T+1)|0,sr);J.ligaSom(c);const g=J.canal(1,[J.cMus]);for(let i=0;i*m.d<T;i++)J.passoMus(m,i,.05+i*m.d,g);const b=await c.startRendering();const [p,l]=mede(b.getChannelData(0),sr),[,cel]=mede(await filtra(b,350),sr);
 let ch=[];for(const p in m.m){const [k,q]=m.m[p],a=m.ac[p>>4];if(q>=4)for(const x of a){const d=((k-x)%12+12)%12;if(d==1||d==11||d==6)ch.push(`c${(p>>4)+1}:${k}/${x}`)}}
 const soma=Object.values(m.mel).map(l=>l.split(' ').reduce((s,x)=>s+ +x.split(':')[1],0)).filter(x=>x!=16);out.push([n,p,l,cel,(m.n*m.d).toFixed(0)+'s','compassos '+m.ac.length+'/'+m.mel.length,soma.length?'RITMO '+soma:'','choques '+ch.join(' ')].join('\t'))}
return out},parte);console.log(r.join('\n'));await b.close()})()
