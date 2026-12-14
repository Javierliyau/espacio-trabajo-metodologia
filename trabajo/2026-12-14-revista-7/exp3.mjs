import {abrir,B} from './cdp.mjs';const c=await abrir();
await c.ir(B+'/article/south-american-meat-industry-during-the-first-global-economy-18601930/08950A0CBAEF67746');
let h=await c.js('location.href+" "+document.title');
if(!/meat/i.test(h)||/not found|404/i.test(h)){await c.ir('https://doi.org/10.1017/S0212610925100827');h=await c.js('location.href+" "+document.title')}
console.log(h);
console.log(await c.js(`[...document.querySelectorAll('p')].filter(p=>/Chile|Magell|Punta Arenas/.test(p.textContent)&&p.offsetParent).map(p=>Math.round(p.getBoundingClientRect().top+scrollY)+' '+Math.round(p.offsetHeight)+' '+p.textContent.replace(/\\s+/g,' ').slice(0,330)).join('\\n')`));
console.log(await c.js(`[...document.querySelectorAll('figure,table,.fig,.table-wrap,section.fig')].map(p=>p.tagName+'.'+p.className+' '+Math.round(p.getBoundingClientRect().top+scrollY)+' '+Math.round(p.offsetHeight)+' '+p.textContent.replace(/\\s+/g,' ').slice(0,110)).join('\\n')`));
console.log(await c.js(`(()=>{const h=[...document.querySelectorAll('h2,h3')].find(h=>/^7. Conclusions/.test(h.textContent.trim()));let s='',n=h;const ps=[...document.querySelectorAll('p')].filter(p=>h.compareDocumentPosition(p)&4).slice(0,7);return ps.map(p=>Math.round(p.getBoundingClientRect().top+scrollY)+' '+p.textContent.slice(0,600)).join('\\n')})()`));
await c.fin();process.exit(0);
