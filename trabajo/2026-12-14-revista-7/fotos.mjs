import {abrir,B} from './cdp.mjs';const c=await abrir();
// marcas rojas: M(elementos) recuadro común; y(px) scroll
const pre=`window.M=(els,p=6)=>{els=[].concat(els).filter(Boolean);if(!els.length)return 'SIN';const r=els.map(e=>e.getBoundingClientRect());const x=Math.min(...r.map(a=>a.left)),X=Math.max(...r.map(a=>a.right)),y=Math.min(...r.map(a=>a.top)),Y=Math.max(...r.map(a=>a.bottom));const d=document.createElement('div');d.style.cssText='position:absolute;z-index:99999;pointer-events:none;border:4px solid #e0002a;border-radius:6px;left:'+(x+scrollX-p)+'px;top:'+(y+scrollY-p)+'px;width:'+(X-x+2*p)+'px;height:'+(Y-y+2*p)+'px;box-sizing:border-box';document.body.appendChild(d);return 'ok'};
window.T=(sel,re,last)=>{const a=[...document.querySelectorAll(sel)].filter(e=>e.offsetParent&&re.test(e.textContent.replace(/\\s+/g,' ').trim()));return last?a.at(-1):a[0]};
window.S=(el,m=120)=>{scrollTo({top:el.getBoundingClientRect().top+scrollY-m,behavior:'instant'})};
window.R=(el,re)=>{const w=document.createTreeWalker(el,4);let n;while(n=w.nextNode()){const m=re.exec(n.data);if(m){const r=document.createRange();r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);return r}}return null};
(()=>{const s=document.createElement('style');s.textContent='#ot-sdk-btn-floating{display:none!important}';document.head.appendChild(s)})();1`;
const F=async(n,url,...pasos)=>{if(url)await c.ir(url);await c.js(pre);const out=[];for(const p of pasos){out.push(await c.js(p));await c.sl(700)}await c.foto(n);console.log(n,out.join(' | '))};
const I=B+'/information';
const q=process.argv[2]||'todo';
if(q=='todo'||q=='rev'){
await F('s01_inicio',B,'scrollTo(0,0)',`M(R(T('a',/^Journal information$/),/Journal information/),8)`,`M(R(T('a',/^Latest issue$/),/Latest issue/),8)`,`M(T('img',/^$/)&&null)`);
await F('s02_about',I+'/about-this-journal','scrollTo(0,430)',`M(T('a',/^Journal information$/),2)`,`M(T('p,em,i,div',/^The Revista de Historia Econ.mica - Journal/,1))`);
await F('s03_board',I+'/about-this-journal/editorial-board','scrollTo(0,430)',`M(T('a',/^Editorial board$/),0)`,`M([R(document.body,/Aurora Gomez Galvarriato/),R(document.body,/M. Angeles Pons/),R(document.body,/El Colegio de M.xico, Mexico/),R(document.body,/Universidad de la Republica, Uruguay/),T('a',/^Editorial board$/)&&null],10)`);
await F('s04_review',I+'/peer-review-information/review-process','scrollTo(0,430)',`M(T('a',/^Review process$/),0)`,`M(T('p,div',/^This journal uses a double-anonymized/,1))`);
await F('s05_oa',I+'/journal-policies/open-access-options','scrollTo(0,430)',`M(T('a',/^Open access options$/),0)`,`M(T('p',/^This is a hybrid journal/,1))`);
await F('s06_metrics',I+'/about-this-journal/journal-metrics','scrollTo(0,560)',`M(T('a',/^Journal metrics$/),0)`,`M(T('tr',/^2-year Impact/),0)`,`M(T('tr',/^Scimago/),0)`);
await F('s07_index',I+'/about-this-journal/abstracting-and-indexing','scrollTo(0,430)',`M(T('a',/^Abstracting and indexing$/),0)`,`M(R(document.body,/EconLit - American Economic Association/))`,`M([R(document.body,/Scopus/),R(document.body,/Social Science Citation Index/)])`);
await F('s08_latest',B+'/latest-issue','scrollTo(0,430)',`M(T('a',/^Latest issue$/),2)`,`M(R(T('a',/^The South American meat industry/),/The South.*/))`);
}
if(q=='todo'||q=='art'){
const carga=`(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,90))}await new Promise(r=>setTimeout(r,2500));return document.body.scrollHeight})()`;
const toc=re=>`M(T('a',${re}),4)`;
await F('s09_art','https://doi.org/10.1017/S0212610925100827',carga,'scrollTo(0,150)',`M(T('h1',/^The South American meat/),4)`,`M(T('a',/^Figures$/),2)`);
await F('s09b_resumen',null,`S(T('h2,h3',/^Resumen/),60)`);
await F('s12_chile',null,`S(T('p',/^The US interests did not expand over the Chilean/),260)`,`M(T('p',/^The US interests did not expand over the Chilean/))`);
await F('s12b_chile',null,`S(T('p',/^In Patagonia, meanwhile, two different models/),200)`,`M(T('p',/^In Patagonia, meanwhile, two different models/))`);
await F('s11b_tabla5',null,`S(T('div',/^Table 5. ?Beef export quotas/,1),300)`);
await F('s13_concl',null,`S(T('h2,h3',/Conclusions/),60)`);
await F('s13b_concl',null,`S(T('p',/^The article has verified/),150)`,`M(T('p',/^The article has verified/))`,`M(T('p',/^By 1930, Vestey/))`);
console.log(await c.js(`[...document.querySelectorAll('a')].filter(a=>/^#/.test(a.getAttribute('href')||'')&&a.offsetParent&&a.getBoundingClientRect().left<200).map(a=>a.textContent.trim()).join(' / ')`));
await c.js(`T('a',/^Figures$/).click()`);await c.sl(3000);await c.js(carga);
await F('s10_figs',null,`scrollTo(0,300)`);
console.log(await c.js(`location.href+' '+[...document.querySelectorAll('img')].filter(i=>i.offsetHeight>100&&i.offsetParent).map(i=>Math.round(i.getBoundingClientRect().top+scrollY)+' '+i.offsetWidth+'x'+i.offsetHeight+' '+(i.alt||'').slice(0,60)).join('\\n')`));
}
if(q=='fig'){
const A='https://www.cambridge.org/core/journals/revista-de-historia-economica-journal-of-iberian-and-latin-american-economic-history/article/south-american-meat-industry-during-the-first-global-economy-18601930/08950A0CBAEF67746C079B19798424EB';
const carga=`(async()=>{for(let y=0;y<document.body.scrollHeight;y+=500){scrollTo(0,y);await new Promise(r=>setTimeout(r,90))}await new Promise(r=>setTimeout(r,2500));return document.body.scrollHeight})()`;
await c.ir(A);await c.js(pre);await c.js(carga);
console.log(await c.js(`['Figure 1.Meat','Table 5.Beef','Figure 5.Whole'].map(t=>{let e=T('div',new RegExp('^'+t.replace('.','. ?')),1),o=[];while(e&&o.length<9){if(e.id)o.push(e.tagName+'#'+e.id);e=e.parentElement}return t+' '+o.join(' < ')}).join('\\n')+'\\n'+[...document.querySelectorAll('a')].filter(a=>/^(Conclusions|Meat wars|British and US)/.test(a.textContent.trim())).map(a=>a.getAttribute('href')+' '+a.textContent.trim().slice(0,20)).join('\\n')`));
const cap=(re)=>`(()=>{const d=T('div',${re},1);let f=d;while(f&&!f.querySelector('img'))f=f.parentElement;return f.querySelector('img')})()`;
await F('s10_fig1',null,`S(T('div',/^Figure 1. ?Meat/,1),330)`);
await F('s11_fig5',null,`S(T('div',/^Figure 5. ?Whole/,1),130)`);
await F('s11b_tabla5',null,`S(T('div',/^Table 5. ?Beef export quotas/,1),260)`,`M([T('tr',/^Swift Co/),T('tr',/^Vestey/)],0)`);
await F('s13b_concl',null,`S(T('p',/^The article has verified/),110)`,`M(R(T('p',/^The article has verified/),/the industry was not entirely dominated by US companies/))`,`M(R(T('p',/^By 1930, Vestey/),/The industry had become increasingly concentrated/))`,`M(R(T('p',/^By 1930, Vestey/),/from the mid-1920s, the scale.*its nationality/))`);
}
await c.fin();process.exit(0);
