/* versão de computador: uma janela com o jogo, sem acesso à internet */
const {app,BrowserWindow,ipcMain,shell,session}=require('electron'),path=require('path'),fs=require('fs');
const foto=process.env.SINEIRO_FOTO;/* usado só no teste automático: salva uma imagem e fecha */
app.whenReady().then(()=>{
 session.defaultSession.webRequest.onBeforeRequest((d,ok)=>ok({cancel:/^(https?|wss?|ftp):/.test(d.url)}));
 const j=new BrowserWindow({width:1280,height:720,minWidth:800,minHeight:480,backgroundColor:'#17151c',autoHideMenuBar:true,fullscreen:!foto,show:true,title:'O Sineiro',webPreferences:{preload:path.join(__dirname,'ponte/computador.js'),contextIsolation:true,sandbox:true,nodeIntegration:false,backgroundThrottling:!foto}});
 j.removeMenu();j.loadFile(path.join(__dirname,'www/index.html'));
 j.webContents.setWindowOpenHandler(({url})=>{if(/^https:\/\/store\.steampowered\.com\//.test(url))shell.openExternal(url);return{action:'deny'}});
 j.webContents.on('will-navigate',e=>e.preventDefault());
 ipcMain.on('sair',()=>app.quit());
 if(foto){const falha=m=>{console.error('FALHA',m);app.exit(1)};setTimeout(()=>falha('demorou demais'),60000);j.webContents.on('did-fail-load',(e,c,d)=>falha(d));
  j.webContents.on('did-finish-load',async()=>{try{const e=c=>j.webContents.executeJavaScript(c),t=ms=>new Promise(r=>setTimeout(r,ms));await t(1500);await e("document.getElementById('go').click();jogo.fimHist()");await t(2500);
   const r=await e("({modo:jogo.mode,area:jogo.area,sair:!!window.osineiro,letra:document.fonts.check('16px \"Pixelify Sans\"')})");console.log('estado',JSON.stringify(r));fs.writeFileSync(foto,(await j.webContents.capturePage()).toPNG());if(r.modo!='walk')return falha('o jogo não começou');app.exit(0)}catch(x){falha(x.message)}})}
});
app.on('window-all-closed',()=>app.quit());
