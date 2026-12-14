import {abrir} from './cdp.mjs';const c=await abrir();
await c.ir('https://www.tandfonline.com/journals/fbsh20');await c.sl(5000);
console.log(await c.js('location.href+" | "+document.title+" | "+document.body.innerText.slice(0,1500)'));await c.foto('e1');await c.fin();process.exit(0);
