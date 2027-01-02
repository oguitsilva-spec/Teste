/* copia o jogo para www/, sem o que só serve ao protótipo, e liga a ponte do celular */
const fs=require('fs'),p=require('path'),www=p.join(__dirname,'www'),nm=p.join(__dirname,'node_modules');
let t=fs.readFileSync(p.join(__dirname,'../prototipo/index.html'),'utf8');
const troca=(a,b)=>{if(!a.test(t))throw Error('não achei '+a);t=t.replace(a,()=>b)};
troca(/<title>.*?<\/title>/,'<title>O Sineiro</title>');troca(/<meta name="claude:search"[^>]*>\n?/,'');
fs.rmSync(www,{recursive:true,force:true});fs.mkdirSync(www);
const js=[['@capacitor/core/dist/capacitor.js','capacitor.js'],['@capacitor/app/dist/plugin.js','app.js']];
if(js.every(([a])=>fs.existsSync(p.join(nm,a)))){for(const [a,b] of js)fs.copyFileSync(p.join(nm,a),p.join(www,b));fs.copyFileSync(p.join(__dirname,'ponte/celular.js'),p.join(www,'celular.js'));
 const i=t.lastIndexOf('</body>');if(i<0)throw Error('sem </body>');t=t.slice(0,i)+'<script src="capacitor.js"></script><script src="app.js"></script><script src="celular.js"></script>\n'+t.slice(i)}
else throw Error('rode npm install antes');
if(/https?:\/\/(?!www\.w3\.org)[^"'\s]*\.(js|css|woff2?|png|webp|mp3)/.test(t))throw Error('o jogo busca arquivo na internet');
fs.writeFileSync(p.join(www,'index.html'),t);console.log('www pronto',(t.length/1e6).toFixed(1)+' MB');
