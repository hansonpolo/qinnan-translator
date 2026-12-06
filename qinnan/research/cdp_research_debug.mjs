const list=await (await fetch('http://127.0.0.1:9222/json/list')).json();
const t=list.find(x=>x.type==='page'&&x.url.startsWith('http://127.0.0.1:8765'));
const ws=new WebSocket(t.webSocketDebuggerUrl); let id=0; const pend=new Map();
ws.onmessage=e=>{const m=JSON.parse(e.data); if(m.id&&pend.has(m.id)){pend.get(m.id)(m);pend.delete(m.id)}};
await new Promise(r=>ws.onopen=r);
function ev(expr){return new Promise(res=>{const i=++id;pend.set(i,res);ws.send(JSON.stringify({id:i,method:'Runtime.evaluate',params:{expression:expr,awaitPromise:true,returnByValue:true}}))})}
const r=await ev(`(async()=>{ const p=await api('GET','/api/packs/pack_9bce3bbacf434e39b5dfc0cfbebccec0'); const rd=await api('/api/research?writer_key='+encodeURIComponent(p.writer_key)+'&generation_mode=faithful_translation').catch(e=>({error:e.message})); await showPack(p.id); await new Promise(r=>setTimeout(r,800)); return {wk:p.writer_key, available:rd.available, err:rd.error, rules:rd.layer?.rules?.length, cards:document.querySelectorAll('.research-rule').length, researchText:document.querySelector('.pack-section:nth-of-type(3)')?.innerText?.slice(0,300), modalHas:document.querySelector('.pack-detail')?.innerText.includes('研究规范层')}; })()`);
console.log(JSON.stringify(r.result?.result?.value || r.result, null, 2));
ws.close();
