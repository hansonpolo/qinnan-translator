const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
const t=list.find(x=>x.type==='page'&&x.url.includes('127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}};
await new Promise(r=>ws.onopen=r);
function send(method,params={}){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))})}
async function ev(expr){const msg=await send('Runtime.evaluate',{expression:expr,awaitPromise:true,returnByValue:true}); const d=msg.result||{}; if(d.exceptionDetails) throw new Error(d.exceptionDetails.exception?.description); return d.result?.value;}
await send('Page.navigate',{url:'http://127.0.0.1:8765/?v=ui9'}); await new Promise(r=>setTimeout(r,2500));
const out=await ev(`(async()=>{ await showEvalRunModal('eval_linres_20261121021103','pack_f634c5540f234e7f9b3b6e38fb5ad9d7'); await new Promise(r=>setTimeout(r,1000)); const tb=document.querySelector('.eval-case-card .textbox'); const r=tb.getBoundingClientRect(); const cs=getComputedStyle(tb); const el=document.elementFromPoint(Math.min(r.x+20,r.right-20), r.y+20); return {textLen:tb.innerText.length, text:tb.innerText.slice(0,80), rect:{x:r.x,y:r.y,w:r.width,h:r.height,bottom:r.bottom}, color:cs.color, fontSize:cs.fontSize, overflow:cs.overflow, elementAtPoint:el?.className || el?.tagName, modalScroll:document.querySelector('.modal').scrollTop, actionRect:document.querySelector('.modal-actions')?.getBoundingClientRect().toJSON(), viewportH:innerHeight}; })()`);
console.log(JSON.stringify(out,null,2));
ws.close();
