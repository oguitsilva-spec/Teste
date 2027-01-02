const {contextBridge,ipcRenderer}=require('electron');contextBridge.exposeInMainWorld('osineiro',{sair:()=>ipcRenderer.send('sair')});
