import {abrir} from './cdp.mjs';const c=await abrir();
const A='https://www.cambridge.org/core/journals/revista-de-historia-economica-journal-of-iberian-and-latin-american-economic-history/article/south-american-meat-industry-during-the-first-global-economy-18601930/08950A0CBAEF67746C079B19798424EB';
for(const [a,n] of [['fig1','x1'],['fig5','x2'],['S0212610925100827_tab5','x3'],['sec4','x4'],['sec7','x5']]){await c.ir('about:blank');await c.ir(A+'#'+a);await c.sl(3000);await c.foto(n);console.log(a,await c.js(`Math.round(document.getElementById('${a}').getBoundingClientRect().top)+' scroll '+Math.round(scrollY)`))}
await c.ir('about:blank');await c.ir(A+'#fig5');await c.sl(2500);
console.log(await c.js(`(()=>{const f=document.getElementById('fig5');const b=[...f.querySelectorAll('a,button')].map(e=>e.tagName+' '+(e.getAttribute('aria-label')||'')+' '+(e.href||'')+' '+e.target+' '+e.className);return b.join('\\n')})()`));
const r=await c.js(`(()=>{const f=document.getElementById('fig5').querySelector('img').getBoundingClientRect();return [f.right-18,f.top+18]})()`);
for(const t of ['mousePressed','mouseReleased'])await c.cmd('Input.dispatchMouseEvent',{type:t,x:r[0],y:r[1],button:'left',clickCount:1});
await c.sl(3000);await c.foto('x6');await c.fin();process.exit(0);
