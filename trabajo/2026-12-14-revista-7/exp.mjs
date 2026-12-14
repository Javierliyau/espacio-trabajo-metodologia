import {abrir,B} from './cdp.mjs';const c=await abrir();
await c.ir(B+'/information');
console.log(await c.js(`document.title+'\\n'+[...document.querySelectorAll('a')].filter(a=>a.href.includes('/information')).map(a=>a.href.split('/information')[1]+' => '+a.textContent.trim().replace(/\\s+/g,' ')).join('\\n')`));
console.log(await c.js(`[...document.querySelectorAll('h1,h2,h3')].filter(h=>h.offsetParent).map(h=>Math.round(h.getBoundingClientRect().top)+' '+h.textContent.trim().slice(0,80)).join('\\n')`));
await c.ir(B+'/latest-issue');console.log(await c.js(`location.href+'\\n'+[...document.querySelectorAll('a')].filter(a=>/meat industry/i.test(a.textContent)).map(a=>a.href).join('\\n')`));
await c.ir('https://doi.org/10.1017/S0212610925100827');console.log(await c.js(`location.href+'\\n'+[...document.querySelectorAll('h1,h2,h3,h4,a[role=tab]')].filter(h=>h.offsetParent).map(h=>Math.round(h.getBoundingClientRect().top)+' '+h.textContent.trim().replace(/\\s+/g,' ').slice(0,80)).join('\\n')`));
await c.foto('t_art');await c.fin();process.exit(0);
