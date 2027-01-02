/* botão voltar do Android: fecha o que estiver aberto, pausa na mochila ou manda o jogo para o fundo */
(()=>{const C=window.Capacitor;if(!C||!C.isNativePlatform||!C.isNativePlatform())return;const App=window.capacitorApp&&window.capacitorApp.App;if(!App)return;
 App.addListener('backButton',()=>{const j=window.jogo;if(j&&(j.mode=='walk'||j.mode=='fight')&&!j.talk&&!j.escolha)j.abreBolsa();else if(j&&j.talk)j.advance();else if(!j||!j.escolha)App.minimizeApp()});
 App.addListener('pause',()=>{const j=window.jogo;if(j&&(j.mode=='walk'||j.mode=='fight')&&document.getElementById('bolsa').hidden&&!j.painel)j.abreBolsa()})})();
