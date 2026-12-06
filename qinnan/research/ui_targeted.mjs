import fs from 'node:fs';
const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
let t=list.find(x=>x.type==='page'&&x.url.includes('127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}};
await new Promise(r=>ws.onopen=r);
function send(method,params={}){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))})}
async function ev(expr){const msg=await send('Runtime.evaluate',{expression:expr,awaitPromise:true,returnByValue:true,userGesture:true}); const cdpr=msg.result||{}; if(cdpr.exceptionDetails) throw new Error(cdpr.exceptionDetails.exception?.description||JSON.stringify(cdpr.exceptionDetails)); return cdpr.result?.value;}
async function shot(n){const msg=await send('Page.captureScreenshot',{format:'png'}); fs.writeFileSync('/mnt/tos/workspace/qinnan/data/ui-shots/'+n+'.png',Buffer.from(msg.result.data,'base64'));}
await send('Page.enable'); await send('Page.navigate',{url:'http://127.0.0.1:8765/?v=ui5'}); await new Promise(r=>setTimeout(r,3000));
const out={};
await ev(`selectTab('packs'); true`); await new Promise(r=>setTimeout(r,1500));
out.rows=await ev(`document.querySelectorAll('.pack-table tbody tr').length`);
const PID='pack_f634c5540f234e7f9b3b6e38fb5ad9d7';
out.linDetail=await ev(`(async()=>{ await showPack('${PID}'); await new Promise(r=>setTimeout(r,1400)); return {cards:document.querySelectorAll('.research-rule').length, researchText:document.querySelector('.research-grid')?.innerText.slice(0,200), runs:[...document.querySelectorAll('.pack-section table tbody tr')].length, files:[...document.querySelectorAll('.report-file-btn')].map(b=>b.dataset.path).slice(0,10), next:document.querySelector('.next-step-banner')?.innerText.slice(0,120), actions:[...document.querySelectorAll('.modal-actions button, .modal-actions a')].map(b=>b.textContent.trim()).slice(0,10)}; })()`);
console.log('detail',JSON.stringify(out.linDetail,null,2));
await shot('08-lin-research-layer');
out.file=await ev(`(async()=>{ await viewPackFile('${PID}','evaluation/final-test-report.md','${PID}'); await new Promise(r=>setTimeout(r,900)); return {len:document.querySelector('.file-pre')?.textContent.length, head:document.querySelector('.file-pre')?.textContent.slice(0,120), title:document.querySelector('.pack-detail h3')?.textContent}; })()`);
console.log('file',JSON.stringify(out.file));
await shot('09-final-report-md');
await ev(`closeModal(); true`); await new Promise(r=>setTimeout(r,300));
out.rollback=await ev(`(async()=>{ window.confirm=()=>true; await publishPack('${PID}'); await new Promise(r=>setTimeout(r,2800)); const all=await (await fetch('/api/packs')).json(); const get=id=>all.packs.find(p=>p.id===id)?.status; return {original:get('${PID}'), imported:get('pack_9bce3bbacf434e39b5dfc0cfbebccec0'), modal:document.querySelector('.pack-title-row')?.innerText, hasRollback:[...document.querySelectorAll('button')].some(b=>b.textContent.includes('回滚/发布此版'))}; })()`);
console.log('rollback',JSON.stringify(out.rollback,null,2));
await shot('10-rollback-published-original');
// open/close once after reload
out.stability=await ev(`(async()=>{ const before=innerWidth-document.documentElement.clientWidth; showPack('${PID}'); await new Promise(r=>setTimeout(r,500)); const open=!document.getElementById('modal-backdrop').classList.contains('hidden'); closeModal(); await new Promise(r=>setTimeout(r,300)); return {bar:before, open, closed:document.getElementById('modal-backdrop').classList.contains('hidden'), overflow:getComputedStyle(document.documentElement).overflowY, gutter:getComputedStyle(document.documentElement).scrollbarGutter}; })()`);
console.log('stability',JSON.stringify(out.stability));
fs.writeFileSync('/mnt/tos/workspace/qinnan/data/ui-targeted-result.json',JSON.stringify(out,null,2));
ws.close();
