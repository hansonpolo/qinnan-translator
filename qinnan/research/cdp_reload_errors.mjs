const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
const t=list.find(x=>x.type==='page'&&x.url.startsWith('http://127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map(); const errs=[];
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)} else if(m.method==='Runtime.exceptionThrown'){errs.push(m.params.exceptionDetails.text+': '+(m.params.exceptionDetails.exception?.description||''))} else if(m.method==='Log.entryAdded' && m.params.entry.level==='error'){errs.push('LOG: '+m.params.entry.text)}};
await new Promise(r=>ws.onopen=r);
function send(method,params={}){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method,params}))})}
await send('Runtime.enable'); await send('Log.enable'); await send('Page.enable'); await send('Page.reload',{ignoreCache:true}); await new Promise(r=>setTimeout(r,2500));
const r=await send('Runtime.evaluate',{expression:`(()=>({packs:typeof state!=='undefined'?state.packs.length:'no state', rows:document.querySelectorAll('.pack-table tbody tr').length, hasFilter:!!document.querySelector('#pack-filter-writer'), filterType:typeof packFilterState, renderType:typeof renderPacks}))()`,returnByValue:true});
console.log('VALUE',JSON.stringify(r.result?.value)); console.log('ERRORS',JSON.stringify(errs,null,2));
ws.close();
