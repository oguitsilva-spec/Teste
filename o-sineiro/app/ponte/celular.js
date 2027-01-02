/* botão voltar do Android: fecha o que estiver aberto, pausa na mochila ou manda o jogo para o fundo */
(()=>{const C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;const App=window.capacitorApp&&window.capacitorApp.App;if(!App)return;
 /* anota a troca de tela no registro do aparelho; o teste automático lê isso */
 let tela='';setInterval(()=>{const m=window.jogo&&window.jogo.mode;if(m&&m!=tela)console.log('sineiro-tela '+(tela=m))},500);
 App.addListener('backButton',()=>{const j=window.jogo;if(j&&(j.mode=='walk'||j.mode=='fight')&&!j.talk&&!j.escolha)j.abreBolsa();else if(j&&j.talk)j.advance();else if(!j||!j.escolha)App.minimizeApp()});
 App.addListener('pause',()=>{const j=window.jogo;if(j&&(j.mode=='walk'||j.mode=='fight')&&document.getElementById('bolsa').hidden&&!j.painel)j.abreBolsa()})})();
