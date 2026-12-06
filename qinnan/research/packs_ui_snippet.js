let packFilterState = { writer: '', status: '' };

function packJobMap(jobs) {
  return Object.fromEntries((jobs || []).map(j => [j.id, j]));
}

function packHasFinal(p) {
  return Boolean(p?.manifest?.evaluation?.has_final_test) || Number(p?.test_locked || 0) === 1 ||
    ['frozen_tested_candidate', 'tested_awaiting_publish', 'published', 'deprecated'].includes(p?.status);
}

function packNextAction(p, job) {
  const status = p.status || '';
  if (status === 'published') return { key: 'published', label: '已发布', tone: 'ok', canPublish: false };
  if (job && ['running'].includes(job.status)) return { key: 'running', label: '后台任务运行中', tone: 'info', canTrain: true };
  if (job && ['draft', 'failed', 'waiting_config', 'cancelled'].includes(job.status)) {
    return { key: 'train', label: job.status === 'failed' ? '训练失败：可恢复/重试' : '训练未完成', tone: 'bad', canTrain: true };
  }
  if (job && job.status === 'awaiting_confirmation' && !Number(job.test_locked || 0)) {
    return { key: 'freeze', label: '待冻结并运行最终测试', tone: 'warn', canFreeze: true };
  }
  if (packHasFinal(p) || ['frozen_tested_candidate', 'tested_awaiting_publish'].includes(status)) {
    return { key: 'publish', label: '已完成终测，待发布', tone: 'warn', canPublish: true };
  }
  if (job && Number(job.test_locked || 0) && job.status === 'awaiting_confirmation') {
    return { key: 'publish', label: '终测已锁定，待发布', tone: 'warn', canPublish: true };
  }
  return { key: 'missing_eval', label: '缺少验证/终测报告', tone: 'bad', canTrain: Boolean(job) };
}

function packEvalBadge(p) {
  const ev = p.manifest?.evaluation || {};
  if (ev.has_final_test) {
    const score = ev.final_summary?.mean_automated_score;
    return `<span class="chip ok">终测 ✓${score ? ' · ' + Number(score).toFixed(1) : ''}</span>`;
  }
  if (ev.has_validation) {
    const score = ev.validation_summary?.mean_automated_score;
    return `<span class="chip warn">仅验证${score ? ' · ' + Number(score).toFixed(1) : ''}</span>`;
  }
  return '<span class="chip bad">未评估</span>';
}

function packActionButtons(p, job, opts = {}) {
  const next = packNextAction(p, job);
  const compact = opts.compact;
  const jobId = p.job_id && !String(p.job_id).startsWith('import') ? p.job_id : '';
  const buttons = [];
  if (next.canPublish && p.status !== 'published') {
    buttons.push(`<button class="primary" onclick="publishPack('${p.id}')">${compact ? '发布' : '发布此版本'}</button>`);
  }
  if (next.canFreeze && jobId) {
    buttons.push(`<button class="primary" onclick="openTrainingFromPack('${jobId}')">${compact ? '冻结/终测' : '前往冻结与终测'}</button>`);
  }
  if (next.canTrain && jobId && !next.canFreeze) {
    buttons.push(`<button onclick="openTrainingFromPack('${jobId}')">${job?.status === 'failed' ? '恢复训练' : '查看训练'}</button>`);
  }
  if (p.status === 'published') {
    buttons.push(`<button class="danger" onclick="deprecatePack('${p.id}')">${compact ? '废弃' : '废弃当前版本'}</button>`);
  }
  if (!compact) {
    buttons.push(`<a class="button-link" href="/api/packs/${p.id}/export">导出 zip</a>`);
  }
  if (!buttons.length) {
    buttons.push(`<span class="small muted">${esc(next.label)}；可查看详情/导出</span>`);
  }
  return buttons.join(' ');
}

async function renderPacks() {
  const [packsData, jobsData] = await Promise.all([
    api('GET', '/api/packs'),
    api('GET', '/api/training/jobs?limit=300').catch(() => ({ jobs: [] })),
  ]);
  state.packs = packsData.packs || [];
  state.trainingJobs = jobsData.jobs || state.trainingJobs || [];
  const jmap = packJobMap(state.trainingJobs);
  const writers = [...new Set(state.packs.map(p => p.writer_name).filter(Boolean))];
  const statuses = [...new Set(state.packs.map(p => p.status).filter(Boolean))];
  const filtered = state.packs.filter(p =>
    (!packFilterState.writer || p.writer_name === packFilterState.writer) &&
    (!packFilterState.status || p.status === packFilterState.status)
  );
  $('#tab-packs').innerHTML = `
    <div class="grid cols-2">
      <div class="card"><h3>导入风格包</h3><p class="muted">导入其他实例导出的 zip。系统校验 manifest、必要组件并扫描明显密钥字段；导入包保留独立作家证据，不会加载其他作家的规则。</p>
        <label class="upload-zone"><input id="pack-import" type="file" accept=".zip" /><strong>选择 .zip 风格包</strong></label></div>
      <div class="card"><h3>全部已有风格包</h3>
        <p class="muted">这里列出数据库中的全部版本：候选、校准中、已测试、已发布、已废弃、导入包和历史包均保留。发布、回滚、导出、报告和终测入口按状态显示；缺少步骤时会明确提示。</p>
        <div class="pack-filters">
          <select id="pack-filter-writer" onchange="updatePackFilter('writer', this.value)">
            <option value="">全部作家（${writers.length}）</option>
            ${writers.map(w => `<option value="${esc(w)}" ${packFilterState.writer === w ? 'selected' : ''}>${esc(w)}</option>`).join('')}
          </select>
          <select id="pack-filter-status" onchange="updatePackFilter('status', this.value)">
            <option value="">全部状态（${statuses.length}）</option>
            ${statuses.map(s => `<option value="${esc(s)}" ${packFilterState.status === s ? 'selected' : ''}>${esc(s)}</option>`).join('')}
          </select>
          <button onclick="refreshPacks()">刷新</button>
        </div>
      </div>
    </div>
    <div class="card" style="margin-top:16px">
      <h3>风格包列表（${filtered.length}/${state.packs.length}）</h3>
      <div class="scroll pack-table-wrap"><table class="table pack-table"><thead><tr>
        <th>作家 / 包键</th><th>版本 / ID</th><th>来源任务</th><th>状态与下一步</th><th>规则/样例</th><th>评估</th><th>更新时间</th><th>操作</th>
      </tr></thead><tbody>
      ${filtered.map(p => {
        const job = jmap[p.job_id] || null;
        const next = packNextAction(p, job);
        return `<tr>
          <td><b>${esc(p.writer_name)}</b><div class="small muted">${esc(p.pack_key)}</div></td>
          <td>${esc(p.version)}<div class="small muted mono">${esc(p.id.slice(0, 14))}</div>${p.is_test_artifact ? '<span class="chip warn">测试夹具</span>' : ''}</td>
          <td class="small">${p.job_id ? (String(p.job_id).startsWith('import') ? '导入包' : `<span class="mono">${esc(p.job_id.slice(0, 14))}</span>`) : '—'}</td>
          <td>${statusChip(p.status)}<div class="small ${next.tone === 'bad' ? 'danger-text' : next.tone === 'ok' ? 'ok-text' : 'muted'}">${esc(next.label)}</div></td>
          <td>${p.rule_count || 0} / ${p.exemplar_count || 0}</td>
          <td>${packEvalBadge(p)}</td>
          <td class="small">${esc((p.created_at || '').replace('T', ' ').slice(0, 16))}</td>
          <td class="pack-row-actions">
            <button class="muted-button" onclick="showPack('${p.id}')">详情/报告</button>
            ${packActionButtons(p, job, { compact: true })}
            <a class="muted-button" href="/api/packs/${p.id}/export">导出</a>
          </td>
        </tr>`;
      }).join('')}
      </tbody></table></div>
    </div>
    <div id="pack-detail"></div>`;
  const input = $('#pack-import');
  if (input) input.addEventListener('change', importPack);
}

function updatePackFilter(key, value) {
  packFilterState[key] = value;
  renderPacks();
}

async function refreshPacks() { return renderPacks(); }

async function importPack(event) {
  const file = event.target.files?.[0];
  if (!file) return;
  try {
    const buffer = await file.arrayBuffer();
    const response = await fetch('/api/packs/import?filename=' + encodeURIComponent(file.name), {
      method: 'POST', headers: { 'X-Filename': encodeURIComponent(file.name), 'Content-Type': 'application/zip' }, body: buffer,
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.detail || '导入失败');
    toast(`已导入 ${data.writer_name} ${data.version}`);
    packFilterState = { writer: '', status: '' };
    await renderPacks();
    showPack(data.id);
  } catch (error) { toast(error.message, true); }
  event.target.value = '';
}

function openTrainingFromPack(jobId) {
  closeModal();
  selectTab('training');
  setTimeout(() => { if (typeof openTraining === 'function') openTraining(jobId); }, 250);
}

async function publishPack(packId) {
  if (!window.confirm('确认发布此风格包版本？系统会校验最终测试报告；发布后同包键的旧发布版本将转为 deprecated/历史版本。')) return;
  try {
    await api('POST', `/api/packs/${packId}/status`, { status: 'published', confirm: true });
    toast('风格包已发布');
    await renderPacks();
    await showPack(packId);
    refreshHealth();
  } catch (error) { toast(error.message, true); }
}

async function deprecatePack(packId) {
  if (!window.confirm('确认废弃该已发布版本？历史文件和评估报告会保留；可在版本列表回滚到其他已测版本。')) return;
  try {
    await api('POST', `/api/packs/${packId}/status`, { status: 'deprecated', confirm: true });
    toast('版本已标记为废弃/历史');
    await renderPacks();
    await showPack(packId);
    refreshHealth();
  } catch (error) { toast(error.message, true); }
}

async function rollbackToPack(packId) {
  return publishPack(packId);
}

async function showPack(packId) {
  try {
    const [pack, research] = await Promise.all([
      api('GET', `/api/packs/${packId}`),
      api('GET', `/api/research?writer_key=${encodeURIComponent(packId ? '' : '')}`).catch(() => null),
    ]);
    // research needs writer_key from pack; second call after pack resolves
    const researchData = await api(`/api/research?writer_key=${encodeURIComponent(pack.writer_key || '')}&generation_mode=faithful_translation`).catch(() => null);
    const job = pack.job || (state.trainingJobs || []).find(j => j.id === pack.job_id) || null;
    const next = packNextAction(pack, job);
    const versions = (state.packs || []).filter(x => x.pack_key === pack.pack_key && x.id !== pack.id);
    const evalRuns = pack.evaluation_runs || [];
    const reportFiles = pack.report_files || [];
    const researchRules = researchData?.layer?.rules || [];
    const researchSources = researchData?.sources || [];
    const contract = researchData?.mode_contract || null;
    modal(`<div class="pack-detail">
      <div class="row pack-title-row">
        <h3 style="margin:0">${esc(pack.writer_name)} <span class="muted">${esc(pack.version)}</span></h3>
        ${statusChip(pack.status)}
        <span class="chip info">${esc(pack.flow_type || '—')}</span>
        <span class="chip">${pack.rule_count || 0} 规则 / ${pack.exemplar_count || 0} 样例</span>
        <span class="spacer"></span>
        <button onclick="closeModal()">关闭</button>
      </div>
      <p class="muted small mono">pack_id=${esc(pack.id)} · job_id=${esc(pack.job_id || '—')} · hash=${esc((pack.component_hash || '').slice(0, 24))}…</p>
      <div class="next-step-banner ${next.tone}"><b>下一步：</b>${esc(next.label)}。${pack.status === 'published' ? '该版本为当前发布状态；可导出、回滚或废弃。' : ''}${next.key === 'missing_eval' ? '该版本缺少最终测试报告，不能直接发布；可查看已有验证报告或回到训练任务补齐步骤。' : ''}</div>

      <details open class="pack-section"><summary><b>评估报告、终测与失败案例</b></summary>
        ${evalRuns.length ? `<div class="scroll"><table class="table"><thead><tr><th>类型</th><th>集别</th><th>状态</th><th>案例</th><th>失败</th><th>pack 均分</th><th>操作</th></tr></thead><tbody>
          ${evalRuns.map(r => `<tr><td>${esc(r.kind)}</td><td>${esc(r.split || '')}</td><td>${statusChip(r.status)}</td><td>${esc(r.case_count ?? '—')}</td><td>${esc(r.failure_case_count ?? '—')}</td><td>${r.mean_automated_score != null ? Number(r.mean_automated_score).toFixed(2) : '—'}</td>
          <td class="row"><button class="muted-button" onclick="showEvalRunModal('${r.id}','${pack.id}')">查看报告/案例</button></td></tr>`).join('')}
        </tbody></table></div>` : '<p class="muted">该包没有关联的评估 run；导入包可能只携带 manifest 摘要。</p>'}
        <h4>包内报告文件</h4>
        <div class="report-file-list">
          ${reportFiles.length ? reportFiles.map(f => `<button class="chip info report-file-btn" data-path="${esc(f.path)}" onclick="viewPackFile('${pack.id}', this.dataset.path, '${pack.id}')">${esc(f.path)} <span class="small">${Math.round(f.size/1024)}KB</span></button>`).join('') : '<span class="muted">无额外报告文件。</span>'}
        </div>
      </details>

      <details open class="pack-section"><summary><b>研究规范层与生成模式</b></summary>
        ${researchData?.available ? `<p class="ok-text">已加载 ${researchRules.length} 条研究指导规则（来源：${esc(researchData.layer.primary_research_article || '')}）。研究规则与原文统计规则分层保存；研究例句不冒充独立原文核验。</p>
          ${contract ? `<p class="small muted">当前模式：<code>${esc(contract.id)}</code>；启用研究规则 ${contract.enabled_research_rule_ids.length} 条，模式阻断 ${contract.blocked_research_rule_ids.length} 条。林译式增补仅在显式选择 <code>lin_adaptive_retelling</code> 时启用。</p>` : ''}
          <div class="research-grid">${researchRules.slice(0, 12).map(r => `<div class="rule-card research-rule">
            <div class="row"><b>${esc(r.rule_id)} ${esc(r.name)}</b><span class="chip info">${esc(r.layer)}</span><span class="chip">${esc(r.evidence_level || '')}</span></div>
            <div class="small muted">${esc(r.source?.researcher || '')}《${esc(r.source?.article || '')}》${esc(r.source?.article_section || '')} · 行 ${esc((r.evidence_quotes?.[0]?.line_start) ?? r.source?.source_line_range?.[0] ?? '?')}</div>
            <div><b>触发：</b>${esc(r.trigger)}</div>
            <div><b>动作：</b>${esc(r.action)}</div>
            <div><b>不适用：</b>${esc(r.do_not_apply)}</div>
            <details><summary>研究例句与出处</summary>${(r.evidence_quotes || []).map(q => `<blockquote>${esc(q.quote)}<div class="small muted">— ${esc(q.source_file)}:${q.line_start}（${esc(q.source_type)}）</div></blockquote>`).join('')}</details>
          </div>`).join('')}</div>`
        : `<p class="muted">本轮没有可深度加载的专题研究规则层。已登记来源：${researchSources.map(s => `${esc(s.writer_name)}:${esc(s.status)}`).join('；') || '无'}。研究文章为可选增强；没有研究文章时仅依据原文规则训练，不虚构观点。</p>`}
        <p class="small"><a href="/api/research/sources" target="_blank">查看全部研究来源登记 JSON</a> · <a href="/api/research/generation-modes?writer_key=${encodeURIComponent(pack.writer_key || '')}" target="_blank">生成模式契约 JSON</a></p>
      </details>

      <details class="pack-section"><summary><b>规则摘要（${pack.rules_summary?.length || 0}）</b></summary>
        <div class="scroll" style="max-height:360px"><table class="table"><thead><tr><th>编码</th><th>名称</th><th>状态</th><th>来源</th><th>支持</th></tr></thead><tbody>
        ${(pack.rules_summary || []).slice(0, 100).map(r => `<tr><td class="mono">${esc(r.rule_code)}</td><td>${esc(r.name)}</td><td>${statusChip(r.status)}</td><td class="small">${esc(r.source_work || '')} ${esc(r.source_chapter || '')}</td><td>${esc(r.support_count ?? '')}</td></tr>`).join('')}
        </tbody></table></div>
      </details>

      <details class="pack-section"><summary><b>版本、发布与回滚（同包键 ${versions.length + 1} 个版本）</b></summary>
        <div class="scroll"><table class="table"><thead><tr><th>版本</th><th>状态</th><th>评估</th><th>创建</th><th>操作</th></tr></thead><tbody>
          <tr><td>${esc(pack.version)}（当前打开）</td><td>${statusChip(pack.status)}</td><td>${packEvalBadge(pack)}</td><td class="small">${esc((pack.created_at || '').replace('T', ' ').slice(0, 16))}</td><td>${pack.status === 'published' ? `<button class="danger" onclick="deprecatePack('${pack.id}')">废弃</button>` : packActionButtons(pack, job, { compact: true })}</td></tr>
          ${versions.map(v => `<tr><td>${esc(v.version)}<div class="small mono">${esc(v.id.slice(0,14))}</div></td><td>${statusChip(v.status)}</td><td>${packEvalBadge(v)}</td><td class="small">${esc((v.created_at || '').replace('T', ' ').slice(0, 16))}</td>
            <td>${(packHasFinal(v) || v.status === 'published') ? `<button onclick="rollbackToPack('${v.id}')">回滚/发布此版</button>` : '<span class="small muted">缺终测，不可发布</span>'}</td></tr>`).join('')}
        </tbody></table></div>
        <p class="small muted">回滚会把目标旧版本设为 published，并把同包键其他 published 版本转为 deprecated；历史报告、包文件和数据库记录不删除。</p>
      </details>

      <div class="modal-actions">
        <a class="button-link" href="/api/packs/${pack.id}/export">导出当前包 zip</a>
        ${packActionButtons(pack, job, { compact: false })}
        <span class="spacer"></span>
        <button onclick="closeModal()">关闭</button>
      </div>
    </div>`);
  } catch (error) {
    modal(`<h3>风格包详情加载失败</h3><div class="chip bad">${esc(error.message)}</div><div class="modal-actions"><button onclick="closeModal()">关闭</button></div>`);
  }
}

async function showEvalRunModal(runId, packId) {
  try {
    const run = await api('GET', `/api/evaluations/${runId}`);
    const cases = run.cases || [];
    modal(`<div class="pack-detail">
      <div class="row"><h3 style="margin:0">评估 ${esc(run.kind)} / ${esc(run.split || '')}</h3>${statusChip(run.status)}<span class="spacer"></span>
        ${packId ? `<button onclick="showPack('${packId}')">返回包详情</button>` : ''}<button onclick="closeModal()">关闭</button></div>
      <p class="muted small">run_id=${esc(run.id)} · pack_id=${esc(run.pack_id || '')} · 案例 ${cases.length}</p>
      <details open><summary><b>汇总指标</b></summary><pre class="report-pre">${esc(pretty(run.summary || {}))}</pre></details>
      <h4>逐例输出与失败检查</h4>
      ${cases.map(c => {
        const outs = c.outputs || [];
        const packOut = outs.find(o => o.arm === 'pack');
        const inputNorm = (c.input_text || '').replace(/[\s\W_]+/g, '');
        const packNorm = (packOut?.text || '').replace(/[\s\W_]+/g, '');
        const noop = packOut && inputNorm && packNorm === inputNorm;
        return `<div class="eval-case-card">
          <div class="row"><b>案例 ${esc(c.case_index)}</b><span class="chip">${esc(c.split || '')}</span>${noop ? '<span class="chip bad">pack 输出与输入同形/空转风险</span>' : ''}<span class="small muted">${esc(c.source_locator || '')}</span></div>
          <div class="compare"><div><h5>普通中文输入</h5><div class="textbox">${esc(c.input_text)}</div></div><div><h5>真实目标/参考</h5><div class="textbox">${esc(c.reference_text)}</div></div></div>
          <div class="eval-arm-grid">${outs.map(o => `<div class="eval-arm"><h5>${esc(o.arm)} <span class="small muted">${esc(o.model_name || '')}</span></h5><div class="textbox">${esc(o.text || (o.error ? 'ERROR: ' + o.error : '（空输出）'))}</div><details><summary>指标/检索</summary><pre class="report-pre small">${esc(pretty({ metrics: o.metrics, rules: o.retrieved_rule_ids, exemplars: o.retrieved_exemplar_ids, error: o.error }))}</pre></details></div>`).join('')}</div>
        </div>`;
      }).join('')}
      <div class="modal-actions">${packId ? `<button onclick="showPack('${packId}')">返回包详情</button>` : ''}<span class="spacer"></span><button onclick="closeModal()">关闭</button></div>
    </div>`);
  } catch (error) {
    modal(`<h3>评估报告加载失败</h3><div class="chip bad">${esc(error.message)}</div><button onclick="closeModal()">关闭</button>`);
  }
}

async function viewPackFile(packId, path, returnPackId) {
  try {
    const data = await api('GET', `/api/packs/${packId}/file-content?path=${encodeURIComponent(path)}`);
    modal(`<div class="pack-detail">
      <div class="row"><h3 style="margin:0">${esc(path)}</h3><span class="spacer"></span>${returnPackId ? `<button onclick="showPack('${returnPackId}')">返回包详情</button>` : ''}<button onclick="closeModal()">关闭</button></div>
      <pre class="file-pre">${esc(data.content)}</pre>
      <div class="modal-actions">${returnPackId ? `<button onclick="showPack('${returnPackId}')">返回包详情</button>` : ''}<span class="spacer"></span><button onclick="closeModal()">关闭</button></div>
    </div>`);
  } catch (error) {
    modal(`<h3>报告读取失败</h3><div class="chip bad">${esc(error.message)}</div><button onclick="closeModal()">关闭</button>`);
  }
}

async function setPackStatus(packId, status) {
  if (status === 'published') return publishPack(packId);
  if (status === 'deprecated') return deprecatePack(packId);
  try {
    await api('POST', `/api/packs/${packId}/status`, { status, confirm: true });
    toast('状态已更新');
    await renderPacks();
  } catch (error) { toast(error.message, true); }
}
