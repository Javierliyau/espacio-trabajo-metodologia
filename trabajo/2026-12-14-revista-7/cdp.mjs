import {spawn} from 'child_process';import fs from 'fs';
const W=process.cwd().replace(/\\/g,'/');
export async function abrir(){
 const p=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--disable-gpu','--user-data-dir='+W+'/ss/perfil','--remote-debugging-port=9377','--window-size=1440,900','--hide-scrollbars','--lang=en-US','about:blank'],{stdio:'ignore'});
 let t;for(let i=0;i<40;i++){try{t=(await (await fetch('http://127.0.0.1:9377/json')).json()).find(x=>x.type=='page');if(t)break}catch{}await new Promise(r=>setTimeout(r,300))}
 const ws=new WebSocket(t.webSocketDebuggerUrl);await new Promise(r=>ws.onopen=r);
 let id=0;const pend={};ws.onmessage=m=>{const d=JSON.parse(m.data);if(d.id&&pend[d.id]){pend[d.id](d.result);delete pend[d.id]}};
 const cmd=(method,params={})=>new Promise(r=>{pend[++id]=r;ws.send(JSON.stringify({id,method,params}))});
 const js=async e=>{const r=await cmd('Runtime.evaluate',{expression:e,awaitPromise:true,returnByValue:true});return r.exceptionDetails?('ERR '+JSON.stringify(r.exceptionDetails.exception?.description)):r.result.value};
 const sl=ms=>new Promise(r=>setTimeout(r,ms));
 await cmd('Page.enable');await cmd('Emulation.setDeviceMetricsOverride',{width:1280,height:800,deviceScaleFactor:1.5,mobile:false});
 const ir=async u=>{await cmd('Page.navigate',{url:u});await sl(1500);for(let i=0;i<40;i++){if(await js('document.readyState')=='complete')break;await sl(400)}await sl(2500);
  await js(`(()=>{const b=[...document.querySelectorAll('button')].find(b=>/^reject all$/i.test(b.textContent.trim())&&b.offsetParent);if(b)b.click()})()`);await sl(700)};
 const foto=async f=>{const r=await cmd('Page.captureScreenshot',{format:'png'});fs.writeFileSync('ss/'+f+'.png',Buffer.from(r.data,'base64'))};
 const fin=async()=>{await cmd('Browser.close').catch(()=>{});p.kill()};
 return {ir,foto,js,cmd,sl,fin};
}
export const B='https://www.cambridge.org/core/journals/revista-de-historia-economica-journal-of-iberian-and-latin-american-economic-history';
