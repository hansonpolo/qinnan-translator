import fs from 'node:fs';
const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
let t=list.find(x=>x.type==='page'&&x.url.includes('127.0.0.1:8765'));
if(!t){ await fetch('http://127.0.0.1:9222/json/new?http://127.0.0.1:8765/?v=ui6',{method:'PUT'}); await new Promise(r=>setTimeout(r,2000)); }
const list2=await (await fetch('http://127.0.0.1:9222/json/list')).json();
t=list2.find(x=>x.type==='page'&&x.url.includes('127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map(); const errors=[];
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)} else if(m.method==='Runtime.exceptionThrown') errors.push(m.params.exceptionDetails.exception?.description||m.params.exceptionDetails.text)};
await new Promise(r=>ws.onopen=r);
function send(method,params={}){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))})}
async function ev(expr){const msg=await send('Runtime.evaluate',{expression:expr,awaitPromise:true,returnByValue:true,userGesture:true}); const d=msg.result||{}; if(d.exceptionDetails) throw new Error(d.exceptionDetails.exception?.description||JSON.stringify(d.exceptionDetails)); return d.result?.value;}
async function shot(n){const msg=await send('Page.captureScreenshot',{format:'png'}); fs.writeFileSync('/mnt/tos/workspace/qinnan/data/ui-shots/'+n+'.png',Buffer.from(msg.result.data,'base64'));}
await send('Runtime.enable'); await send('Page.enable'); await send('Page.navigate',{url:'http://127.0.0.1:8765/?v=ui6'}); await new Promise(r=>setTimeout(r,3000));
const out={errors};
out.rows=await ev(`(async()=>{ selectTab('packs'); await new Promise(r=>setTimeout(r,1400)); return document.querySelectorAll('.pack-table tbody tr').length; })()`);
out.fiveArm=await ev(`(async()=>{ await showEvalRunModal('eval_linres_20261121021103','pack_f634c5540f234e7f9b3b6e38fb5ad9d7'); await new Promise(r=>setTimeout(r,1200)); return {cases:document.querySelectorAll('.eval-case-card').length, arms:document.querySelectorAll('.eval-arm').length, research:[...document.querySelectorAll('.eval-arm h5')].filter(x=>x.textContent.includes('research')).length, audit:document.body.innerText.includes('research_audit') || document.body.innerText.includes('RR-LIN')}; })()`);
await shot('11-five-arm-research-run');
out.scrollLock=await ev(`(async()=>{ closeModal(); await new Promise(r=>setTimeout(r,300)); const before={ov:getComputedStyle(document.documentElement).overflowY, y:scrollY}; showPack('pack_f634c5540f234e7f9b3b6e38fb5ad9d7'); await new Promise(r=>setTimeout(r,700)); const open={ov:getComputedStyle(document.documentElement).overflowY, hidden:document.getElementById('modal-backdrop').classList.contains('hidden'), scrollbars: innerWidth-document.documentElement.clientWidth}; closeModal(); await new Promise(r=>setTimeout(r,400)); const after={ov:getComputedStyle(document.documentElement).overflowY, hidden:document.getElementById('modal-backdrop').classList.contains('hidden'), y:scrollY}; return {before,open,after}; })()`);
await shot('12-after-final-smoke');
out.duplicateExports=await ev(`(async()=>{ showPack('pack_f634c5540f234e7f9b3b6e38fb5ad9d7'); await new Promise(r=>setTimeout(r,900)); return [...document.querySelectorAll('.modal-actions a, .modal-actions button')].map(b=>b.textContent.trim()).filter(Boolean); })()`);
await ev(`closeModal(); true`);
fs.writeFileSync('/mnt/tos/workspace/qinnan/data/ui-final-smoke.json',JSON.stringify(out,null,2));
console.log(JSON.stringify(out,null,2));
ws.close();
