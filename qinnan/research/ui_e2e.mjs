import fs from 'node:fs';
const list = await (await fetch('http://127.0.0.1:9222/json/list')).json();
const target = list.find(x => x.type === 'page' && x.url.startsWith('http://127.0.0.1:8765'));
if (!target) throw new Error('target page not found');
const ws = new WebSocket(target.webSocketDebuggerUrl);
let seq = 0; const pending = new Map();
const events = [];
ws.onmessage = ev => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) { const {resolve,reject}=pending.get(msg.id); pending.delete(msg.id); msg.error ? reject(new Error(JSON.stringify(msg.error))) : resolve(msg.result); }
  else if (msg.method) events.push(msg);
};
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
function send(method, params={}) {
  const id = ++seq;
  return new Promise((resolve,reject)=>{ pending.set(id,{resolve,reject}); ws.send(JSON.stringify({id,method,params})); });
}
await send('Runtime.enable'); await send('Page.enable'); await send('Emulation.setDeviceMetricsOverride',{width:1440,height:900,deviceScaleFactor:1,mobile:false});
const shots = '/mnt/tos/workspace/qinnan/data/ui-shots';
async function evalJs(expression) {
  const r = await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true,userGesture:true});
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || JSON.stringify(r.exceptionDetails));
  return r.result.value;
}
async function shot(name) {
  const r = await send('Page.captureScreenshot',{format:'png',captureBeyondViewport:false});
  fs.writeFileSync(`${shots}/${name}.png`, Buffer.from(r.data,'base64'));
}
const result = {steps:[], errors:[]};
function log(k,v){ result.steps.push({k,...(typeof v==='object'?v:{v})}); console.log('STEP',k, JSON.stringify(v).slice(0,500)); }
try {
  await new Promise(r=>setTimeout(r,1200));
  await evalJs(`selectTab('packs'); true`);
  await new Promise(r=>setTimeout(r,1800));
  const listInfo = await evalJs(`(() => ({packs: state.packs.length, rows: document.querySelectorAll('.pack-table tbody tr').length, writers: [...new Set(state.packs.map(p=>p.writer_name))], filter: !!document.querySelector('#pack-filter-writer')}))()`);
  log('pack-list', listInfo);
  await shot('01-packs-1440');
  // scroll metrics at short viewport
  await send('Emulation.setDeviceMetricsOverride',{width:1280,height:600,deviceScaleFactor:1,mobile:false});
  await new Promise(r=>setTimeout(r,500));
  const scrollBefore = await evalJs(`(() => { const de=document.documentElement; const before=window.scrollY; window.scrollTo(0, document.body.scrollHeight); return {scrollH:de.scrollHeight, clientH:de.clientHeight, innerH:innerHeight, scrollYAfter:window.scrollY, barWidth: innerWidth-de.clientWidth, gutter:getComputedStyle(de).scrollbarGutter, htmlOverflow:getComputedStyle(de).overflowY, bodyOverflow:getComputedStyle(document.body).overflowY, bottomButton: (()=>{ const b=[...document.querySelectorAll('button')].find(x=>x.textContent.includes('详情/报告')); if(!b) return null; const r=b.getBoundingClientRect(); return {top:Math.round(r.top),bottom:Math.round(r.bottom),visible:r.bottom<=innerHeight && r.top>=0}; })()}; })()`);
  await new Promise(r=>setTimeout(r,500));
  log('short-viewport-scroll', scrollBefore);
  await shot('02-packs-1280x600-scrolled');
  await evalJs(`window.scrollTo(0,0); true`);
  await send('Emulation.setDeviceMetricsOverride',{width:1440,height:900,deviceScaleFactor:1,mobile:false});
  // Open 5 pack details
  const packIds = await evalJs(`state.packs.filter(p=>['lin_shu','lu_xun','zhu_shenghao_translation','zhu_shenghao_letters','hu_shi'].includes(p.writer_key)).sort((a,b)=> (b.created_at||'').localeCompare(a.created_at||'')).reduce((acc,p)=>{ if(!acc[p.writer_key]) acc[p.writer_key]=p.id; return acc;}, {})`);
  log('pack-ids', packIds);
  for (const [wk,pid] of Object.entries(packIds)) {
    const detail = await evalJs(`(async()=>{ await showPack('${pid}'); await new Promise(r=>setTimeout(r,900)); const modal=document.querySelector('.modal'); return {title: document.querySelector('.pack-title-row h3')?.innerText, rules: document.querySelectorAll('.research-rule').length, runs: document.querySelectorAll('.pack-section table tbody tr').length, files: document.querySelectorAll('.report-file-btn').length, actions: document.querySelectorAll('.modal-actions button, .modal-actions a').length, modalScrollH: modal?.scrollHeight, modalClientH: modal?.clientHeight, next: document.querySelector('.next-step-banner')?.innerText?.slice(0,160)}; })()`);
    log('detail-'+wk, detail);
    if (wk==='lin_shu') {
      await shot('03-lin-pack-detail');
      // open eval run
      const evalInfo = await evalJs(`(async()=>{ const btn=[...document.querySelectorAll('.pack-section button')].find(b=>b.textContent.includes('查看报告')); if(!btn) return {missing:true}; btn.click(); await new Promise(r=>setTimeout(r,1200)); return {cases:document.querySelectorAll('.eval-case-card').length, arms:document.querySelectorAll('.eval-arm').length, pre:document.querySelector('.report-pre')?.textContent.length, back:[...document.querySelectorAll('button')].some(b=>b.textContent.includes('返回包详情'))}; })()`);
      log('eval-modal', evalInfo);
      await shot('04-lin-eval-run');
      // back and file viewer
      await evalJs(`showPack('${pid}'); true`); await new Promise(r=>setTimeout(r,900));
      const fileInfo = await evalJs(`(async()=>{ const btn=document.querySelector('.report-file-btn'); if(!btn) return {missing:true}; btn.click(); await new Promise(r=>setTimeout(r,900)); return {preLen:document.querySelector('.file-pre')?.textContent.length, title:document.querySelector('.pack-detail h3')?.innerText}; })()`);
      log('file-viewer', fileInfo);
      await shot('05-report-file');
      await evalJs(`closeModal(); true`);
      await new Promise(r=>setTimeout(r,300));
    } else {
      await evalJs(`closeModal(); true`); await new Promise(r=>setTimeout(r,200));
    }
  }
  // Publish Lin via UI handler with confirm auto-accepted
  const linPid = packIds.lin_shu;
  const publish = await evalJs(`(async()=>{ window.confirm=()=>true; await publishPack('${linPid}'); await new Promise(r=>setTimeout(r,2200)); const p=state.packs.find(x=>x.id==='${linPid}'); return {status:p?.status, modalText:document.querySelector('.pack-title-row')?.innerText, hasDeprecate:[...document.querySelectorAll('.modal-actions button')].some(b=>b.textContent.includes('废弃当前版本'))}; })()`);
  log('publish-lin', publish);
  await shot('06-lin-published');
  await evalJs(`closeModal(); true`);
  // Modal open/close scroll stability x3 and tab switches
  const stability = await evalJs(`(async()=>{
    const out=[]; const before={htmlOv:getComputedStyle(document.documentElement).overflowY, bodyOv:document.body.style.overflow||getComputedStyle(document.body).overflowY, gutter:getComputedStyle(document.documentElement).scrollbarGutter, bar:innerWidth-document.documentElement.clientWidth};
    for(let i=0;i<3;i++){ showPack('${linPid}'); await new Promise(r=>setTimeout(r,500)); const open=!document.getElementById('modal-backdrop').classList.contains('hidden'); closeModal(); await new Promise(r=>setTimeout(r,250)); const closed=document.getElementById('modal-backdrop').classList.contains('hidden'); out.push({open,closed, y:window.scrollY}); }
    selectTab('evaluation'); await new Promise(r=>setTimeout(r,700)); selectTab('packs'); await new Promise(r=>setTimeout(r,900));
    const after={htmlOv:getComputedStyle(document.documentElement).overflowY, bodyOv:document.body.style.overflow||getComputedStyle(document.body).overflowY, gutter:getComputedStyle(document.documentElement).scrollbarGutter, bar:innerWidth-document.documentElement.clientWidth, modalHidden:document.getElementById('modal-backdrop').classList.contains('hidden'), rows:document.querySelectorAll('.pack-table tbody tr').length};
    return {before, runs:out, after};
  })()`);
  log('scroll-stability', stability);
  await shot('07-after-tab-switch');
  // keyboard focus check
  const keyboard = await evalJs(`(()=>{ const b=[...document.querySelectorAll('.pack-row-actions button')].find(x=>x.textContent.includes('详情')); b?.focus(); return {tag:document.activeElement?.tagName, text:document.activeElement?.textContent, tabIndex:document.activeElement?.tabIndex}; })()`);
  log('keyboard-focus', keyboard);
  result.ok = true;
} catch (e) {
  result.ok = false; result.error = e.stack || String(e);
  console.error('E2E_ERROR', e);
  try { await shot('99-error'); } catch {}
}
fs.writeFileSync('/mnt/tos/workspace/qinnan/data/ui-e2e-result.json', JSON.stringify(result,null,2));
ws.close();
process.exit(result.ok ? 0 : 1);
