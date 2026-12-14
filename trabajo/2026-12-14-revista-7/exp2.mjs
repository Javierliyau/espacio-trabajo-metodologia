import {abrir,B} from './cdp.mjs';import fs from 'fs';const c=await abrir();let o='';
const I=B+'/information';
for(const [n,u] of [['about',I+'/about-this-journal'],['board',I+'/about-this-journal/editorial-board'],['review',I+'/peer-review-information/review-process'],['oa',I+'/journal-policies/open-access-options'],['transp',I+'/journal-policies/research-transparency'],['metrics',I+'/about-this-journal/journal-metrics'],['index',I+'/about-this-journal/abstracting-and-indexing'],['latest',B+'/latest-issue']]){
 await c.ir(u);o+='\n##### '+n+' '+await c.js('location.href.slice(-60)+" H="+document.documentElement.scrollHeight')+'\n';
 o+=await c.js(`(document.querySelector('#maincontent')||document.body).innerText.replace(/\\n\\s*\\n+/g,'\\n').slice(0,3800)`);
 await c.js(`(()=>{const h=[...document.querySelectorAll('h1,h2')].filter(h=>h.offsetParent).pop();scrollTo(0,430)})()`);await c.sl(900);await c.foto('c_'+n);
}
await c.ir(B+'/article/south-american-meat-industry-during-the-first-global-economy-18601930/08950A0CBAEF67746');
o+='\n#### '+await c.js('location.href');
fs.writeFileSync('ss/exp2.txt',o);await c.fin();process.exit(0);
