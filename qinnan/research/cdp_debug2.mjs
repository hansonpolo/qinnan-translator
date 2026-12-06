const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
const t=list.find(x=>x.type==='page'&&x.url.startsWith('http://127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}};
await new Promise(r=>ws.onopen=r);
function ev(expr){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method:'Runtime.evaluate',params:{expression:expr,awaitPromise:true,returnByValue:true}}))})}
const expr=`(() => { const tables=[...document.querySelectorAll('table')].map(t=>({cls:t.className, rows:t.querySelectorAll('tbody tr').length, text:t.innerText.slice(0,200)})); return {packs:state.packs.length, jobs:state.trainingJobs?.length, filter:packFilterState, tab:state.tab, tables, packHtmlLen:document.querySelector('#tab-packs').innerHTML.length, hasTable:!!document.querySelector('.pack-table'), bodyHtml:document.querySelector('.pack-table tbody')?.innerHTML.slice(0,500)}; })()`;
const r=await ev(expr); console.log(JSON.stringify(r.result?.result?.value||r.result,null,2));
ws.close();
