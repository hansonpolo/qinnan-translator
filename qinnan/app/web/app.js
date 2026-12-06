const state = {
  tab: 'overview',
  health: null,
  roles: [],
  sourceFiles: [],
  corpusFiles: [],
  selectedCorpus: new Set(),
  corpusScopes: {},
  packs: [],
  trainingJobs: [],
  currentTrainingId: null,
  trainingSubtab: 'overview',
  translationJobs: [],
  currentTranslationId: null,
  evalRuns: [],
  currentRunId: null,
  blindSessionId: null,
  history: null,
};

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => Array.from(root.querySelectorAll(selector));

function esc(value) {
  if (value === null || value === undefined) return '';
  return String(value)
    .replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;')
    .replaceAll('"', '&quot;').replaceAll("'", '&#39;');
}

function pretty(value) {
  if (value === null || value === undefined || value === '') return '—';
  if (typeof value === 'string') {
    try { return JSON.stringify(JSON.parse(value), null, 2); } catch { return value; }
  }
  return JSON.stringify(value, null, 2);
}

function toast(message, isError = false) {
  const el = $('#toast');
  el.textContent = message;
  el.className = `toast ${isError ? 'is-error' : ''}`;
  clearTimeout(toast._timer);
  toast._timer = setTimeout(() => el.classList.add('hidden'), 5200);
  el.classList.remove('hidden');
}

async function api(method, path, body, raw = false) {
  const options = { method, headers: {} };
  if (body !== undefined) {
    if (raw) {
      options.body = body;
      options.headers['Content-Type'] = 'application/octet-stream';
    } else {
      options.body = JSON.stringify(body);
      options.headers['Content-Type'] = 'application/json';
    }
  }
  const response = await fetch(path, options);
  if (response.status === 204) return null;
  const contentType = response.headers.get('content-type') || '';
  if (!response.ok) {
    let detail = `${response.status} ${response.statusText}`;
    if (contentType.includes('application/json')) {
      const data = await response.json();
      detail = data.detail || JSON.stringify(data);
    } else {
      detail = await response.text();
    }
    throw new Error(detail);
  }
  if (contentType.includes('application/json')) return response.json();
  return response;
}

function downloadUrl(url) {
  const a = document.createElement('a');
  a.href = url;
  a.download = '';
  document.body.appendChild(a);
  a.click();
  a.remove();
}

const prefersReducedMotion = () => window.matchMedia?.('(prefers-reduced-motion: reduce)').matches;

function animateReveal(el, yOffset = 8, xOffset = 0, duration = 250) {
  if (!el || typeof el.animate !== 'function' || prefersReducedMotion()) return;
  el._revealAnim?.cancel();
  el._revealAnim = el.animate([
    { opacity: 0, transform: `translate3d(${xOffset}px, ${yOffset}px, 0)` },
    { opacity: 1, transform: 'translate3d(0, 0, 0)' },
  ], { duration, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });
}

function animateStageEntrance(panel, dir = 1) {
  if (!panel || typeof panel.animate !== 'function' || prefersReducedMotion()) return;
  panel._stageAnim?.cancel();
  const xShift = dir * 16;
  panel._stageAnim = panel.animate([
    { opacity: 0.01, transform: `translate3d(${xShift}px, 6px, 0)` },
    { opacity: 1, transform: 'translate3d(0, 0, 0)' },
  ], { duration: 260, easing: 'cubic-bezier(0.22, 1, 0.36, 1)' });

  const targets = Array.from(panel.querySelectorAll(':scope > .hero-banner, :scope > .blueprint-card, :scope > .stat-strip > .stat-card, :scope > .grid > .card, :scope > .card')).slice(0, 14);
  targets.forEach((card, idx) => {
    card._staggerAnim?.cancel();
    const delay = Math.min(idx * 28, 196);
    card._staggerAnim = card.animate([
      { opacity: 0, transform: `translate3d(${dir * 8}px, 10px, 0)` },
      { opacity: 1, transform: 'translate3d(0, 0, 0)' },
    ], { duration: 300, delay, easing: 'cubic-bezier(0.22, 1, 0.36, 1)', fill: 'backwards' });
  });
}

function modal(html) {
  const backdrop = $('#modal-backdrop');
  clearTimeout(closeModal._timer);
  backdrop.classList.remove('is-closing');
  const wasHidden = backdrop.classList.contains('hidden');
  $('#modal').innerHTML = `<div class="modal-header"><span class="modal-header-title">详情视窗</span><div class="spacer"></div><button onclick="closeModal()">关闭 (Esc)</button></div>
    <div class="modal-body">${html}</div>
    <div class="modal-footer hidden"></div>`;
  const firstHeading = $('#modal .modal-body > h3');
  if (firstHeading) {
    $('#modal .modal-header-title').textContent = firstHeading.textContent;
    firstHeading.remove();
  }
  const footer = $('#modal .modal-footer');
  $$('#modal .modal-actions').forEach(actions => {
    actions.classList.add('in-footer');
    footer.appendChild(actions);
  });
  if (footer.children.length) footer.classList.remove('hidden');
  backdrop.classList.remove('hidden');
  if (wasHidden) {
    lockBackgroundScroll();
  } else {
    animateReveal($('#modal .modal-body'), 6, 0, 210);
  }
  const closeBtn = $('#modal .modal-header button');
  if (closeBtn) setTimeout(() => closeBtn.focus({ preventScroll: true }), 0);
}
let savedScrollY = 0;
let scrollLocked = false;
function lockBackgroundScroll() {
  if (scrollLocked) return;
  savedScrollY = window.scrollY || document.documentElement.scrollTop || 0;
  document.documentElement.style.overflowY = 'hidden';
  scrollLocked = true;
}
function unlockBackgroundScroll() {
  if (!scrollLocked) return;
  document.documentElement.style.overflowY = '';
  scrollLocked = false;
  window.scrollTo(0, savedScrollY);
}
function closeModal(immediate = false) {
  const backdrop = $('#modal-backdrop');
  if (!backdrop || backdrop.classList.contains('hidden')) return;
  clearTimeout(closeModal._timer);
  if (immediate || prefersReducedMotion()) {
    backdrop.classList.remove('is-closing');
    backdrop.classList.add('hidden');
    unlockBackgroundScroll();
    return;
  }
  backdrop.classList.add('is-closing');
  closeModal._timer = setTimeout(() => {
    backdrop.classList.remove('is-closing');
    backdrop.classList.add('hidden');
    unlockBackgroundScroll();
  }, 165);
}
$('#modal-backdrop').addEventListener('click', (event) => { if (event.target.id === 'modal-backdrop') closeModal(); });
document.addEventListener('keydown', (event) => { if (event.key === 'Escape' && !$('#modal-backdrop').classList.contains('hidden')) closeModal(); });

const STATUS_LABELS = {
  completed: '已完成', published: '已发布', ready: '已就绪', passed: '通过', verified: '已核验', ok: '正常',
  running: '运行中', stage1_running: '一阶段直译中', stage2_running: '二阶段译写中', ocr_running: 'OCR 识别中',
  awaiting_confirmation: '待复核确认', waiting_config: '待配置模型', waiting: '等待中', needs_ocr: '待本地 OCR',
  draft: '草稿', calibrating: '校准构建中', pending: '待执行',
  failed: '失败', partially_failed: '部分失败', error: '异常', rejected: '已驳回', disabled: '已停用',
  unverified: '未核验', low_confidence: '低置信度', candidate: '候选', hypothesis: '研究假设',
  deprecated: '历史归档', imported: '外部导入', frozen_for_test: '已冻结终测',
  tested_awaiting_publish: '终测完成·待发布', frozen_tested_candidate: '终测候选',
  superseded_by_report: '已更新报告版', superseded_by_calibration: '已被校准替代',
  cancelled: '已取消', cancelling: '取消中',
  train: '训练集', val: '验证集', test: '最终测试集', excluded: '已排除',
  open: '匿名评审中', revealed: '已揭盲',
};

const FLOW_LABELS = {
  direct_translation: '原文直接风格翻译',
  two_stage: '两阶段译写',
  two_stage_required: '强制两阶段',
  direct: '中文直接迁移',
  direct_zh: '中文直接迁移',
  translator: '翻译家风格',
  original: '原创写作风格',
  mixed: '综合人物风格',
  pdf_text: '文本型 PDF',
  pdf_scanned: '扫描型 PDF',
  pdf_mixed: '混合型 PDF',
  docx: 'DOCX 文档',
  txt: '纯文本 TXT',
  markdown: 'Markdown',
  image: '图像文件',
};

function humanLabel(code) {
  if (!code) return '—';
  return FLOW_LABELS[code] || STATUS_LABELS[code] || code;
}

const RUNNING_STATUSES = new Set(['running', 'stage1_running', 'stage2_running', 'ocr_running', 'calibrating', 'cancelling']);

function statusChip(status) {
  const map = {
    completed: 'ok', published: 'ok', ready: 'ok', passed: 'ok', verified: 'ok', ok: 'ok', revealed: 'ok', train: 'ok',
    running: 'info', stage1_running: 'info', stage2_running: 'info', ocr_running: 'info', open: 'info', val: 'info',
    awaiting_confirmation: 'warn', waiting_config: 'warn', waiting: 'warn', needs_ocr: 'warn', draft: 'warn',
    calibrating: 'warn', candidate: 'warn', hypothesis: 'warn', test: 'warn',
    failed: 'bad', partially_failed: 'bad', error: 'bad', rejected: 'bad', excluded: 'bad',
    unverified: 'warn', low_confidence: 'warn',
    deprecated: 'muted', cancelled: 'muted', pending: 'muted',
    superseded_by_report: 'muted', superseded_by_calibration: 'muted', disabled: 'muted',
    imported: 'info', frozen_for_test: 'warn', tested_awaiting_publish: 'warn', frozen_tested_candidate: 'warn',
  };
  const label = STATUS_LABELS[status] || status || '—';
  if (RUNNING_STATUSES.has(status)) {
    return `<span class="chip no-dot ${map[status] || 'info'}" title="${esc(status || '')}"><svg class="svg-spin" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6"><path d="M12 2a10 10 0 0 1 10 10" stroke-linecap="round"/><circle cx="12" cy="12" r="10" stroke-opacity="0.2"/></svg>${esc(label)}</span>`;
  }
  return `<span class="chip ${map[status] || ''}" title="${esc(status || '')}">${esc(label)}</span>`;
}

function emptyState(title, desc = '') {
  return `<div class="empty-state">
    <div class="empty-illust svg-float" aria-hidden="true">
      <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M5 4.5A1.5 1.5 0 0 1 6.5 3H19v18H6.5A1.5 1.5 0 0 1 5 19.5v-15Z"/><path d="M9 3v18M13 8h3M13 12h3"/><circle cx="14.5" cy="16.5" r="1" fill="currentColor"/></svg>
    </div>
    <b>${esc(title)}</b>
    ${desc ? `<div>${esc(desc)}</div>` : ''}
  </div>`;
}

function pageLabel(pageStart, pageEnd) {
  const start = Number(pageStart || 0) + 1;
  const end = Number(pageEnd ?? pageStart ?? 0) + 1;
  return start === end ? `第 ${start} 页` : `第 ${start}–${end} 页`;
}

const TAB_ORDER = ['overview', 'translate', 'training', 'packs', 'evaluation', 'config', 'history'];
const VALID_TABS = new Set(TAB_ORDER);
let tabSwitchSeq = 0;

const WORKSPACE_META = {
  overview: ['概览书阁', '信达之间求神似 · 可回溯语料证据与灵活文学译写'],
  translate: ['文献精译台', '非林纾可直接风格翻译或选用两阶段 · 林纾强制两阶段'],
  training: ['语料治学坊', '整作隔离防泄漏 · 伪平行对齐 · 规则回查与单次封存终测'],
  packs: ['风格包藏书楼', '不可变版本谱系 · 独立作家证据 · 零密钥可移植归档'],
  evaluation: ['盲评与考据', '四臂基线对照 · 随机匿名标签 · 杜绝同模型自评放行'],
  config: ['API 与模型枢机', '六类角色解耦托管 · 本机 Fernet 加密 · 按阶段独立留痕'],
  history: ['任务与调用志', '全链路任务追踪 · 脱敏请求体与 Token 消耗审计'],
};

function updateTabIndicator() {
  const indicator = $('#tabs-indicator');
  const activeBtn = $('.sidebar-nav .tab.active') || $('.tab.active');
  if (indicator && activeBtn) {
    const top = activeBtn.offsetTop + Math.round((activeBtn.offsetHeight - 24) / 2);
    indicator.style.height = '24px';
    indicator.style.transform = `translate3d(0, ${Math.max(0, top)}px, 0)`;
  }
  const [title, motto] = WORKSPACE_META[state.tab] || WORKSPACE_META.overview;
  const titleEl = $('#workspace-title');
  const mottoEl = $('#workspace-motto');
  if (titleEl) titleEl.textContent = title;
  if (mottoEl) mottoEl.textContent = motto;
}

function setRouteLoading(loading) {
  const bar = $('#route-progress');
  if (!bar) return;
  clearTimeout(setRouteLoading._timer);
  if (loading) {
    setRouteLoading._timer = setTimeout(() => bar.classList.add('is-loading'), 65);
  } else {
    bar.classList.remove('is-loading');
  }
}

function stageSkeletonHtml() {
  return `<div class="stage-skeleton" aria-hidden="true">
    <div class="grid cols-2">
      <div class="skeleton-card"><div class="skeleton-bar title"></div><div class="skeleton-bar"></div><div class="skeleton-bar short"></div><div class="skeleton-bar tall"></div></div>
      <div class="skeleton-card"><div class="skeleton-bar title"></div><div class="skeleton-bar"></div><div class="skeleton-bar short"></div><div class="skeleton-bar tall"></div></div>
    </div>
    <div class="skeleton-card"><div class="skeleton-bar title"></div><div class="skeleton-bar"></div><div class="skeleton-bar tall"></div></div>
  </div>`;
}

async function selectTab(tab, updateHash = true) {
  if (!VALID_TABS.has(tab)) tab = 'overview';
  const prevIdx = TAB_ORDER.indexOf(state.tab);
  const nextIdx = TAB_ORDER.indexOf(tab);
  const dir = prevIdx === nextIdx ? 0 : (nextIdx > prevIdx ? 1 : -1);
  const seq = ++tabSwitchSeq;
  state.tab = tab;

  if (updateHash && window.location.hash !== `#${tab}`) {
    history.replaceState(null, '', `#${tab}`);
  }
  $$('.tab').forEach(button => button.classList.toggle('active', button.dataset.tab === tab));
  updateTabIndicator();

  const targetPanel = $(`#tab-${tab}`);
  $$('.tab-panel').forEach(panel => panel.classList.toggle('active', panel === targetPanel));

  if (targetPanel && !targetPanel.children.length) {
    targetPanel.innerHTML = stageSkeletonHtml();
    animateReveal(targetPanel, 4, dir * 12, 190);
  }

  setRouteLoading(true);
  try {
    await renderActiveTab();
  } catch (error) {
    toast(error.message || '页面加载失败', true);
  } finally {
    if (seq === tabSwitchSeq) setRouteLoading(false);
  }
  if (seq !== tabSwitchSeq) return;
  animateStageEntrance(targetPanel, dir);
}
$$('.tab').forEach(button => button.addEventListener('click', () => selectTab(button.dataset.tab)));
window.addEventListener('resize', updateTabIndicator);
window.addEventListener('hashchange', () => {
  const hashTab = window.location.hash.replace(/^#/, '');
  if (VALID_TABS.has(hashTab) && hashTab !== state.tab) selectTab(hashTab, false);
});

async function refreshHealth(skipRender = false) {
  try {
    state.health = await api('GET', '/api/health');
    const h = state.health;
    const configured = Object.keys(h.configured_roles || {}).length;
    const missing = 6 - configured;
    $('#health').innerHTML = `<span class="${missing ? 'warn' : 'ok'}">● ${missing ? `待配角色 ${missing}/6` : '六角色就绪'}</span> · OCR ${esc(h.ocr.available ? '可用' : '人工校订')} · 已发布包 <b>${h.counts.published_packs}</b>`;

    const arc = $('#role-gauge-arc');
    if (arc) {
      const circumference = 94.25;
      arc.setAttribute('stroke-dasharray', `${((configured / 6) * circumference).toFixed(1)} 96`);
      arc.style.stroke = missing ? '#e5c27e' : '#5fd098';
    }
    const gText = $('#role-gauge-text');
    if (gText) gText.textContent = `${configured}/6`;
    const pTitle = $('#sidebar-pulse-title');
    if (pTitle) pTitle.textContent = missing ? `尚缺 ${missing} 个模型角色` : '模型枢机全部就绪';
    const pSub = $('#sidebar-pulse-sub');
    if (pSub) pSub.textContent = `已发布 ${h.counts.published_packs} 包 · OCR ${h.ocr.available ? h.ocr.backend : '未装引擎'}`;

    const setBadge = (id, val) => { const el = $(id); if (el) el.textContent = val ? String(val) : ''; };
    setBadge('#badge-translate', h.counts.translation_jobs || '');
    setBadge('#badge-training', h.counts.training_jobs || '');
    setBadge('#badge-packs', `${h.counts.published_packs}/${h.counts.total_packs}`);
    setBadge('#badge-roles', `${configured}/6`);

    if (!skipRender && state.tab === 'overview') renderOverview();
  } catch (error) {
    $('#health').innerHTML = `<span class="warn">● 服务连接异常：${esc(error.message)}</span>`;
  }
}

const HERO_LANDSCAPE_SVG = `<svg viewBox="0 0 520 246" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">
  <defs>
    <!-- 青黛主峰水墨渐变（底部自然融于云海） -->
    <linearGradient id="inkPeakMain" x1="230" y1="8" x2="230" y2="175" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#22384a" stop-opacity="0.95"/>
      <stop offset="52%" stop-color="#486980" stop-opacity="0.72"/>
      <stop offset="86%" stop-color="#88a8bd" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#d6e5ef" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="inkPeakSide" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2d475b" stop-opacity="0.88"/>
      <stop offset="62%" stop-color="#608299" stop-opacity="0.46"/>
      <stop offset="100%" stop-color="#d6e5ef" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="inkIslet" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#2a4356" stop-opacity="0.90"/>
      <stop offset="65%" stop-color="#5d7f96" stop-opacity="0.52"/>
      <stop offset="100%" stop-color="#d6e5ef" stop-opacity="0"/>
    </linearGradient>
    <!-- 半隐朱砂红日 -->
    <linearGradient id="redSunGrad" x1="296" y1="28" x2="296" y2="66" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#e95236" stop-opacity="0.95"/>
      <stop offset="72%" stop-color="#f27a56" stop-opacity="0.62"/>
      <stop offset="100%" stop-color="#f7b79c" stop-opacity="0.06"/>
    </linearGradient>
    <radialGradient id="redSunHalo" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#f26b49" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#f26b49" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="cloudMist" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#fff8eb" stop-opacity="0"/>
      <stop offset="45%" stop-color="#fff6e6" stop-opacity="0.72"/>
      <stop offset="100%" stop-color="#fff8eb" stop-opacity="0"/>
    </linearGradient>
    <!-- 绕山飞行轨迹：后弧（穿过主峰之后）与前弧（掠过山腰云海之前） -->
    <path id="orbitBackPath" d="M 392 92 C 340 42, 165 36, 98 102"/>
    <path id="orbitFrontPath" d="M 98 102 C 168 158, 344 150, 444 96"/>
    <path id="craneSweepPath" d="M 135 128 C 218 166, 336 142, 418 76 C 460 44, 496 60, 528 84"/>
  </defs>

  <!-- 1. 半隐朱砂红日与微晕 -->
  <circle class="svg-redsun-glow" cx="296" cy="46" r="30" fill="url(#redSunHalo)"/>
  <circle cx="296" cy="46" r="15.5" fill="url(#redSunGrad)"/>

  <!-- 2. 绕至山后的远景飞鸟（从右向左掠过主峰背面，营造立体绕山纵深） -->
  <g stroke="#395264" stroke-opacity="0.45" stroke-width="1.3" stroke-linecap="round" fill="none">
    <g>
      <path d="M-5 1 Q-2 -2 0 0 Q2 -2 5 1">
        <animate attributeName="d" dur="0.9s" repeatCount="indefinite" values="M-5 1 Q-2 -3 0 0 Q2 -3 5 1; M-5 -1 Q-2 2 0 0 Q2 2 5 -1; M-5 1 Q-2 -3 0 0 Q2 -3 5 1"/>
      </path>
      <animateMotion dur="13s" begin="0s" repeatCount="indefinite" path="M 398 90 C 335 38, 165 36, 94 104"/>
      <animate attributeName="opacity" dur="13s" begin="0s" repeatCount="indefinite" values="0;0.55;0.55;0"/>
    </g>
    <g>
      <path d="M-4 1 Q-1.5 -2 0 0 Q1.5 -2 4 1">
        <animate attributeName="d" dur="0.82s" repeatCount="indefinite" values="M-4 1 Q-1.5 -2.5 0 0 Q1.5 -2.5 4 1; M-4 -1 Q-1.5 1.8 0 0 Q1.5 1.8 4 -1; M-4 1 Q-1.5 -2.5 0 0 Q1.5 -2.5 4 1"/>
      </path>
      <animateMotion dur="14.5s" begin="2.8s" repeatCount="indefinite" path="M 412 82 C 344 32, 178 42, 108 108"/>
      <animate attributeName="opacity" dur="14.5s" begin="2.8s" repeatCount="indefinite" values="0;0.48;0.48;0"/>
    </g>
    <g>
      <path d="M-3.5 1 Q-1.2 -1.8 0 0 Q1.2 -1.8 3.5 1">
        <animate attributeName="d" dur="0.76s" repeatCount="indefinite" values="M-3.5 1 Q-1.2 -2 0 0 Q1.2 -2 3.5 1; M-3.5 -0.8 Q-1.2 1.5 0 0 Q1.2 1.5 3.5 -0.8; M-3.5 1 Q-1.2 -2 0 0 Q1.2 -2 3.5 1"/>
      </path>
      <animateMotion dur="16s" begin="6.4s" repeatCount="indefinite" path="M 382 96 C 320 50, 158 46, 86 112"/>
      <animate attributeName="opacity" dur="16s" begin="6.4s" repeatCount="indefinite" values="0;0.42;0.42;0"/>
    </g>
  </g>

  <!-- 3. 左侧危崖与巍峨青黛主峰（宋画山水立峰肌理） -->
  <path d="M-8 178 L-8 38 Q12 18 28 32 Q50 50 64 96 Q84 118 112 104 L112 184 Z" fill="url(#inkPeakSide)"/>
  <path d="M96 176 Q116 98 148 76 Q172 60 192 68 Q216 24 238 10 Q256 26 276 66 Q298 112 318 168 L96 176 Z" fill="url(#inkPeakMain)"/>
  <!-- 主峰山脊水墨皴笔 -->
  <path d="M238 12 Q226 56 222 128 M244 26 Q254 74 260 132 M186 72 Q178 108 176 146" stroke="#1b3040" stroke-opacity="0.22" stroke-width="1.4" stroke-linecap="round"/>

  <!-- 右侧遥映青山 -->
  <path d="M412 186 Q444 128 476 92 Q500 66 528 54 L528 214 L412 214 Z" fill="url(#inkPeakSide)"/>

  <!-- 4. 缓流云海与山岚（柔和遮掩山脚） -->
  <g class="svg-cloud-slow">
    <ellipse cx="220" cy="162" rx="165" ry="28" fill="url(#cloudMist)"/>
    <ellipse cx="380" cy="176" rx="135" ry="24" fill="url(#cloudMist)"/>
  </g>
  <g class="svg-cloud-mid">
    <ellipse cx="140" cy="182" rx="145" ry="26" fill="url(#cloudMist)"/>
    <ellipse cx="305" cy="148" rx="115" ry="18" fill="url(#cloudMist)"/>
  </g>

  <!-- 5. 群鸟与白鹤绕过山腰云海飞翔（位于主峰之前，振翅盘旋） -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <!-- 领航墨鹤 1 -->
    <g stroke="#1b2c38" stroke-width="1.7">
      <path d="M-8 1 Q-4 -5 0 0 Q4 -5 8 1">
        <animate attributeName="d" dur="1.15s" repeatCount="indefinite" values="M-8 1 Q-4 -6 0 0 Q4 -6 8 1; M-8 -1 Q-4 4 0 0 Q4 4 8 -1; M-8 1 Q-4 -6 0 0 Q4 -6 8 1"/>
      </path>
      <animateMotion dur="13s" begin="6.2s" repeatCount="indefinite" path="M 94 104 C 170 162, 344 148, 438 92"/>
      <animate attributeName="opacity" dur="13s" begin="6.2s" repeatCount="indefinite" values="0;0.92;0.95;0"/>
    </g>
    <!-- 伴飞群鸟 2 -->
    <g stroke="#243847" stroke-width="1.5">
      <path d="M-6 1 Q-3 -4 0 0 Q3 -4 6 1">
        <animate attributeName="d" dur="0.96s" repeatCount="indefinite" values="M-6 1 Q-3 -4.5 0 0 Q3 -4.5 6 1; M-6 -1 Q-3 3 0 0 Q3 3 6 -1; M-6 1 Q-3 -4.5 0 0 Q3 -4.5 6 1"/>
      </path>
      <animateMotion dur="14.5s" begin="9.0s" repeatCount="indefinite" path="M 106 108 C 184 156, 356 140, 448 84"/>
      <animate attributeName="opacity" dur="14.5s" begin="9.0s" repeatCount="indefinite" values="0;0.85;0.85;0"/>
    </g>
    <!-- 伴飞群鸟 3 -->
    <g stroke="#2b4254" stroke-width="1.35">
      <path d="M-5.5 1 Q-2.5 -3.5 0 0 Q2.5 -3.5 5.5 1">
        <animate attributeName="d" dur="0.88s" repeatCount="indefinite" values="M-5.5 1 Q-2.5 -4 0 0 Q2.5 -4 5.5 1; M-5.5 -1 Q-2.5 2.5 0 0 Q2.5 2.5 5.5 -1; M-5.5 1 Q-2.5 -4 0 0 Q2.5 -4 5.5 1"/>
      </path>
      <animateMotion dur="11.8s" begin="1.2s" repeatCount="indefinite" path="M 122 114 C 204 166, 368 134, 456 76"/>
      <animate attributeName="opacity" dur="11.8s" begin="1.2s" repeatCount="indefinite" values="0;0.82;0.85;0"/>
    </g>
    <!-- 伴飞小鸟 4 -->
    <g stroke="#364f61" stroke-width="1.2">
      <path d="M-4.5 0.8 Q-2 -2.8 0 0 Q2 -2.8 4.5 0.8">
        <animate attributeName="d" dur="0.78s" repeatCount="indefinite" values="M-4.5 0.8 Q-2 -3.2 0 0 Q2 -3.2 4.5 0.8; M-4.5 -0.8 Q-2 2.2 0 0 Q2 2.2 4.5 -0.8; M-4.5 0.8 Q-2 -3.2 0 0 Q2 -3.2 4.5 0.8"/>
      </path>
      <animateMotion dur="12.6s" begin="3.6s" repeatCount="indefinite" path="M 112 100 C 194 148, 352 126, 442 68"/>
      <animate attributeName="opacity" dur="12.6s" begin="3.6s" repeatCount="indefinite" values="0;0.76;0.76;0"/>
    </g>
    <!-- 伴飞小鸟 5 -->
    <g stroke="#293f4f" stroke-width="1.25">
      <path d="M-5 0.8 Q-2.2 -3.2 0 0 Q2.2 -3.2 5 0.8">
        <animate attributeName="d" dur="0.86s" repeatCount="indefinite" values="M-5 0.8 Q-2.2 -3.6 0 0 Q2.2 -3.6 5 0.8; M-5 -0.8 Q-2.2 2.4 0 0 Q2.2 2.4 5 -0.8; M-5 0.8 Q-2.2 -3.6 0 0 Q2.2 -3.6 5 0.8"/>
      </path>
      <animateMotion dur="15.2s" begin="5.4s" repeatCount="indefinite" path="M 142 120 C 224 170, 378 144, 462 92"/>
      <animate attributeName="opacity" dur="15.2s" begin="5.4s" repeatCount="indefinite" values="0;0.78;0.78;0"/>
    </g>
    <!-- 优雅仙鹤（高展双翼滑翔掠过云谷） -->
    <g stroke="#506c80" stroke-width="1.8">
      <path d="M-10 2 Q-5 -7 0 0 Q5 -7 10 2">
        <animate attributeName="d" dur="1.45s" repeatCount="indefinite" values="M-10 2 Q-5 -7.5 0 0 Q5 -7.5 10 2; M-10 -2 Q-5 4.5 0 0 Q5 4.5 10 -2; M-10 2 Q-5 -7.5 0 0 Q5 -7.5 10 2"/>
      </path>
      <circle cx="0" cy="-1" r="1.2" fill="#d44b37" stroke="none"/>
      <animateMotion dur="17s" begin="0.6s" repeatCount="indefinite" path="M 155 154 C 248 182, 368 152, 434 94"/>
      <animate attributeName="opacity" dur="17s" begin="0.6s" repeatCount="indefinite" values="0;0.92;0.92;0"/>
    </g>
  </g>

  <!-- 6. 云中苍松孤屿 -->
  <g>
    <path d="M168 214 Q198 180 242 184 Q282 188 318 212 Q278 228 226 226 Q188 224 168 214 Z" fill="url(#inkIslet)"/>
    <!-- 孤屿松林剪影 -->
    <g stroke="#1f3444" stroke-width="1.4" stroke-linecap="round">
      <path d="M204 186 V174 M200 180 H208 M201 177 H207"/>
      <path d="M214 183 V169 M209 176 H219 M211 172 H217"/>
      <path d="M225 182 V171 M221 177 H229 M222 174 H228"/>
      <path d="M236 184 V175 M233 179 H239"/>
      <path d="M248 186 V178 M245 182 H251"/>
    </g>
  </g>

  <!-- 7. 左下古崖与枯枝墨树 -->
  <path d="M-6 246 L-6 176 Q26 182 54 206 Q72 222 82 246 Z" fill="#182734" fill-opacity="0.92"/>
  <g stroke="#162430" stroke-linecap="round" fill="none">
    <path d="M12 192 Q24 156 18 118" stroke-width="2.1"/>
    <path d="M19 162 Q42 146 62 128" stroke-width="1.4"/>
    <path d="M36 150 Q48 134 54 118" stroke-width="1"/>
    <path d="M20 146 Q6 132 -2 118" stroke-width="1.1"/>
    <path d="M18 132 Q32 118 44 106" stroke-width="1"/>
    <path d="M58 216 Q66 194 74 176" stroke-width="1.3"/>
    <path d="M64 198 Q78 188 88 178" stroke-width="0.9"/>
    <path d="M62 204 Q52 190 48 178" stroke-width="0.9"/>
  </g>

  <!-- 8. 右上留白朱文闲章 -->
  <g opacity="0.72">
    <rect x="478" y="18" width="22" height="44" rx="3" stroke="#c9372c" stroke-width="1.3" fill="#c9372c" fill-opacity="0.08"/>
    <text x="489" y="36" text-anchor="middle" font-size="11" font-family="serif" font-weight="700" fill="#c9372c">琴</text>
    <text x="489" y="52" text-anchor="middle" font-size="11" font-family="serif" font-weight="700" fill="#c9372c">南</text>
  </g>
</svg>`;

function renderBookCard(p, compact = false) {
  const isLin = p.writer_key === 'lin_shu' || (p.writer_name || '').includes('林纾');
  const sealChar = (p.writer_name || '文').trim().slice(0, 1);
  return `<div class="book-card ${isLin ? 'is-lin' : ''}">
    <div class="book-spine" aria-hidden="true"></div>
    <div class="book-body">
      <div class="book-top">
        <div class="writer-seal">${esc(sealChar)}</div>
        <div style="min-width:0;flex:1">
          <div class="book-title">${esc(p.writer_name || '未命名作家')}</div>
          <div class="small muted mono">${esc(p.version)} · ${esc(humanLabel(p.flow_type))}</div>
        </div>
        ${statusChip(p.status)}
      </div>
      <div class="book-meta">
        <span>规则 <b>${p.rule_count || 0}</b></span>
        <span>·</span>
        <span>样例 <b>${p.exemplar_count || 0}</b></span>
        <span>·</span>
        ${packEvalBadge(p)}
      </div>
      <div class="book-actions">
        <button class="muted-button" onclick="showPack('${p.id}')">查阅谱系</button>
        <span class="spacer"></span>
        ${p.status === 'published' ? `<button class="primary" style="padding:5px 11px;font-size:12.5px" onclick="usePackForTranslation('${p.id}')">以此包译写</button>` : `<button style="padding:5px 10px;font-size:12px" onclick="selectTab('packs')">前往管理</button>`}
      </div>
    </div>
  </div>`;
}

function usePackForTranslation(packId) {
  state.preselectPackId = packId;
  selectTab('translate');
}

async function loadOverviewPacks() {
  try {
    const data = await api('GET', '/api/packs');
    state.packs = data.packs || [];
    const shelf = $('#overview-bookshelf');
    if (!shelf) return;
    const byKey = new Map();
    for (const p of state.packs) {
      const prev = byKey.get(p.pack_key);
      if (!prev || (p.status === 'published' && prev.status !== 'published')) {
        byKey.set(p.pack_key, p);
      }
    }
    const featured = Array.from(byKey.values())
      .sort((a, b) => (b.status === 'published') - (a.status === 'published'))
      .slice(0, 6);
    shelf.innerHTML = featured.length
      ? `<div class="bookshelf-grid">${featured.map(p => renderBookCard(p, true)).join('')}</div>`
      : emptyState('藏书架尚无风格包', '前往“语料治学坊”训练语料或导入 .zip 风格包后，名家典藏将陈列于此。');
  } catch { /* ignore background shelf error */ }
}

function renderOverview() {
  const h = state.health;
  const configured = h ? Object.keys(h.configured_roles || {}).length : 0;
  $('#tab-overview').innerHTML = `
    <div class="hero-banner">
      <div>
        <div class="hero-kicker">● 琴南书局 · 可回溯作家文体迁移工坊</div>
        <h2 class="hero-title">以可回溯语料铸家法，以灵活译写传神韵</h2>
        <p class="hero-desc">拒绝把风格迁移简化为“笼统古雅化提示词”。系统在整部作品级防泄漏隔离之上，构建伪平行样本、核验原文规则出处与检索索引；非林纾作家可直接从原文形成风格译文，也可选用两阶段，林纾则保留严格两阶段流程。</p>
        <div class="row">
          <button class="primary" onclick="selectTab('translate')">开启文献风格翻译</button>
          <button class="secondary" onclick="selectTab('training')">进入语料治学坊</button>
          <button onclick="selectTab('packs')">浏览风格包藏书楼</button>
        </div>
      </div>
      <div class="hero-art">${HERO_LANDSCAPE_SVG}</div>
    </div>

    <div class="blueprint-card">
      <div class="blueprint-header">
        <div><h3 style="margin:0">琴南译写与证据链路图</h3></div>
        <span class="small muted">动态矢量流向示意 · 点击任一节点直达工作台</span>
      </div>
      <svg class="bp-conduit-svg" viewBox="0 0 1000 28" preserveAspectRatio="none" aria-hidden="true">
        <path id="bp-motion-path" d="M 110 14 L 890 14" stroke="var(--line)" stroke-width="2" fill="none"/>
        <path class="bp-stream-line" d="M 110 14 L 890 14" stroke="var(--gold)" stroke-width="2" fill="none"/>
        <circle cx="110" cy="14" r="5.5" fill="var(--panel)" stroke="var(--accent)" stroke-width="2"/>
        <circle cx="370" cy="14" r="5.5" fill="var(--panel)" stroke="var(--accent2)" stroke-width="2"/>
        <circle cx="630" cy="14" r="5.5" fill="var(--panel)" stroke="var(--gold)" stroke-width="2"/>
        <circle cx="890" cy="14" r="5.5" fill="var(--panel)" stroke="var(--ok)" stroke-width="2"/>
        <circle r="4" fill="var(--accent)">
          <animateMotion dur="7.6s" repeatCount="indefinite" path="M 110 14 L 890 14"/>
        </circle>
        <circle r="3.5" fill="var(--accent2)">
          <animateMotion dur="7.6s" begin="3.8s" repeatCount="indefinite" path="M 110 14 L 890 14"/>
        </circle>
      </svg>
      <div class="blueprint-flow">
        <div class="bp-node" onclick="selectTab('translate')">
          <div class="bp-node-head">
            <div class="bp-step">STAGE 01 · 解析校勘</div>
            <div class="bp-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg></div>
          </div>
          <div class="bp-title">源文献分块与校订</div>
          <div class="bp-desc">按文件头识别 PDF/DOCX/TXT，支持本地 OCR 与逐页人工文本校勘。</div>
        </div>
        <div class="bp-node" onclick="selectTab('config')">
          <div class="bp-node-head">
            <div class="bp-step">STAGE 02 · 信达基线</div>
            <div class="bp-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m5 8 6 6M4 14l6-6 2-3M2 5h12"/><path d="m22 22-5-10-5 10M14 18h6"/></svg></div>
          </div>
          <div class="bp-title">第一阶段：自然普通中文</div>
          <div class="bp-desc">调用普通翻译角色忠实还原外文语义、叙事事实与人物称谓表。</div>
        </div>
        <div class="bp-node" onclick="selectTab('packs')">
          <div class="bp-node-head">
            <div class="bp-step">STAGE 03 · 证据注入</div>
            <div class="bp-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5M8 11h6M11 8v6"/></svg></div>
          </div>
          <div class="bp-title">风格包规则与样例检索</div>
          <div class="bp-desc">按场景动态检索训练集真实样例、已核验转换规则与反面文体约束。</div>
        </div>
        <div class="bp-node" onclick="selectTab('evaluation')">
          <div class="bp-node-head">
            <div class="bp-step">STAGE 04 · 雅译考据</div>
            <div class="bp-icon"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div>
          </div>
          <div class="bp-title">第二阶段：作家神韵译写</div>
          <div class="bp-desc">生成可溯源风格译文，配合双栏人工精校、四臂对比与匿名盲评验收。</div>
        </div>
      </div>
    </div>

    <div class="stat-strip">
      <div class="stat-card" onclick="selectTab('config')">
        <div class="stat-icon-wrap"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="3"/><path d="M12 2v3m0 14v3M2 12h3m14 0h3"/></svg></div>
        <div class="stat-label"><span>模型角色</span><span class="chip no-dot ${configured === 6 ? 'ok' : 'warn'}">${configured}/6</span></div>
        <div class="stat-value">${configured}<span class="muted" style="font-size:15px"> / 6</span></div>
        <div class="stat-sub">本机加密托管 · 无默认黑盒</div>
      </div>
      <div class="stat-card" onclick="selectTab('packs')">
        <div class="stat-icon-wrap jade"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M5 4h14v16H5z"/><path d="M9 4v16"/></svg></div>
        <div class="stat-label"><span>已发布风格包</span><span class="chip no-dot ok">共 ${h ? h.counts.total_packs : 0} 版</span></div>
        <div class="stat-value">${h ? h.counts.published_packs : '—'}</div>
        <div class="stat-sub">独立作家证据 · 零密钥可移植</div>
      </div>
      <div class="stat-card" onclick="selectTab('translate')">
        <div class="stat-icon-wrap teal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg></div>
        <div class="stat-label"><span>待译文献</span><span>→</span></div>
        <div class="stat-value">${h ? h.counts.source_files : '—'}</div>
        <div class="stat-sub">独立入口 · 物理隔离训练库</div>
      </div>
      <div class="stat-card" onclick="selectTab('training')">
        <div class="stat-icon-wrap gold"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 6h16M4 12h16M4 18h12"/></svg></div>
        <div class="stat-label"><span>作家语料</span><span>→</span></div>
        <div class="stat-value">${h ? h.counts.corpus_files : '—'}</div>
        <div class="stat-sub">整作切分 · 防重复泄漏检测</div>
      </div>
      <div class="stat-card" onclick="selectTab('training')">
        <div class="stat-icon-wrap teal"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg></div>
        <div class="stat-label"><span>语料训练任务</span><span>→</span></div>
        <div class="stat-value">${h ? h.counts.training_jobs : '—'}</div>
        <div class="stat-sub">十步可复核治学流水线</div>
      </div>
      <div class="stat-card" onclick="selectTab('translate')">
        <div class="stat-icon-wrap"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m5 8 6 6M4 14l6-6 2-3M2 5h12M7 2h1"/><path d="m22 22-5-10-5 10M14 18h6"/></svg></div>
        <div class="stat-label"><span>文献翻译任务</span><span>→</span></div>
        <div class="stat-value">${h ? h.counts.translation_jobs : '—'}</div>
        <div class="stat-sub">断点续译 · 双栏精校导出</div>
      </div>
    </div>

    <div class="card" style="margin-bottom:18px">
      <div class="row">
        <div>
          <h3 style="margin:0">名家风格包藏书架</h3>
          <div class="small muted">优先展示已发布及代表性作家版本；点击“以此包译写”可直达文献精译台并自动选定该风格包</div>
        </div>
        <span class="spacer"></span>
        <button onclick="selectTab('packs')">查看全部版本库 (${h ? h.counts.total_packs : '…'})</button>
      </div>
      <div id="overview-bookshelf"><div class="muted" style="padding:14px 0">正在整理藏书架…</div></div>
    </div>

    <div class="grid cols-2">
      <div class="card">
        <h3>学术严谨性与数据隔离准则</h3>
        <ul class="muted" style="padding-left:18px;margin:8px 0 0">
          <li><b>双库物理隔离</b>：待翻译文献与训练语料分别建档，默认互不流入。</li>
          <li><b>终测严格封存</b>：最终测试集在候选包冻结前绝不进入规则挖掘、样例索引或调参。</li>
          <li><b>证据可回查</b>：核心规则必须关联真实语料页码与段落 ID，孤立样本与研究假设分层标注。</li>
          <li><b>密钥零泄漏</b>：模型调用日志自动脱敏请求头，风格包导入导出自动扫描密钥特征。</li>
        </ul>
      </div>
      <div class="card">
        <h3>本机运行环境与快捷入口</h3>
        <div id="overview-counts" class="muted">${h ? `
          <div class="kv" style="margin-top:6px">
            <b>本地 OCR 引擎</b><span>${esc(h.ocr.message)}</span>
            <b>风格包库存</b><span>共 ${h.counts.total_packs} 个版本（其中 ${h.counts.published_packs} 个处于已发布可调用状态）</span>
            <b>任务累计</b><span>语料训练 ${h.counts.training_jobs} 项 · 文献翻译 ${h.counts.translation_jobs} 项</span>
          </div>` : '正在读取本地状态…'}
        </div>
        <div class="row" style="margin-top:16px">
          <button onclick="selectTab('evaluation')">进入人工盲评</button>
          <button onclick="selectTab('history')">查阅调用审计志</button>
          <button onclick="openCommandPalette()">快捷键 Ctrl+K 速达</button>
        </div>
      </div>
    </div>`;
  loadOverviewPacks();
}

const ROLE_STAGE_HINTS = {
  normal_translation: '文献翻译 · 第一阶段直译',
  modern_transcription: '语料训练 · 伪平行样本转写',
  style_analysis: '语料训练 · 结构化规则归纳',
  stylistic_translation: '文献翻译 · 第二阶段风格译写',
  evaluation: '验证校准 · 辅助质量筛查',
  embedding: '样例索引 · 向量混合检索（可选）',
};

function renderModelHubSvg(roles) {
  const coords = [
    { x: 64, y: 34, align: 'start' },
    { x: 64, y: 105, align: 'start' },
    { x: 64, y: 176, align: 'start' },
    { x: 396, y: 34, align: 'end' },
    { x: 396, y: 105, align: 'end' },
    { x: 396, y: 176, align: 'end' },
  ];
  const cx = 230;
  const cy = 105;
  const links = [];
  const nodes = [];
  roles.slice(0, 6).forEach((r, i) => {
    const pt = coords[i];
    const ok = Boolean(r.configured);
    const midX = pt.x < cx ? cx - 64 : cx + 64;
    const pathD = `M ${cx} ${cy} C ${midX} ${cy}, ${midX} ${pt.y}, ${pt.x} ${pt.y}`;
    links.push(`<path d="${pathD}" fill="none" stroke-width="1.8" class="${ok ? 'hub-link-active' : 'hub-link-pending'}"/>`);
    if (ok) {
      links.push(`<circle r="2.8" fill="var(--ok)" fill-opacity="0.88"><animateMotion dur="${(7.2 + i * 0.7).toFixed(2)}s" repeatCount="indefinite" path="${pathD}"/></circle>`);
    }
    const shortLabel = (r.label || r.role).slice(0, 6);
    const boxX = pt.x < cx ? pt.x - 56 : pt.x - 36;
    nodes.push(`<g class="hub-sat-node" onclick="focusRoleCard('${r.role}')">
      <rect x="${boxX}" y="${pt.y - 15}" width="92" height="30" rx="8" fill="var(--panel)" stroke="${ok ? 'var(--ok)' : 'var(--line-strong)'}" stroke-width="1.5"/>
      <circle cx="${boxX + 13}" cy="${pt.y}" r="4" fill="${ok ? 'var(--ok)' : 'var(--warn)'}"/>
      <text x="${boxX + 23}" y="${pt.y + 4}" font-size="11.5" font-weight="600" fill="var(--ink)">${esc(shortLabel)}</text>
    </g>`);
  });
  return `<svg class="model-hub-svg" viewBox="0 0 460 210" xmlns="http://www.w3.org/2000/svg">
    ${links.join('')}
    <circle class="hub-core-ring" cx="${cx}" cy="${cy}" r="38" fill="none" stroke="var(--gold)" stroke-width="1.2" stroke-dasharray="5 5"/>
    <circle cx="${cx}" cy="${cy}" r="29" fill="var(--accent)" stroke="#f0d399" stroke-width="1.5"/>
    <text x="${cx}" y="${cy - 2}" text-anchor="middle" font-size="11.5" font-weight="700" fill="#faebd0">琴南枢机</text>
    <text x="${cx}" y="${cy + 12}" text-anchor="middle" font-size="9.5" fill="#ebd5ac">${roles.filter(x => x.configured).length}/6 就绪</text>
    ${nodes.join('')}
  </svg>`;
}

function focusRoleCard(role) {
  const card = document.getElementById(`role-card-${role}`);
  if (!card) return;
  card.scrollIntoView({ behavior: 'smooth', block: 'center' });
  card.classList.remove('card-flash');
  void card.offsetWidth;
  card.classList.add('card-flash');
  setTimeout(() => card.classList.remove('card-flash'), 1800);
}

function toggleKeyVisibility(btn) {
  const input = btn.parentElement?.querySelector('input[data-field="api_key"]');
  if (!input) return;
  const showing = input.type === 'text';
  input.type = showing ? 'password' : 'text';
  btn.title = showing ? '显示输入内容' : '隐藏输入内容';
  btn.innerHTML = showing
    ? `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7-11-7-11-7Z"/><circle cx="12" cy="12" r="3"/></svg>`
    : `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 19c-7 0-11-7-11-7a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 7 11 7a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>`;
}

async function renderConfig() {
  const data = await api('GET', '/api/config/roles');
  state.roles = data.roles;
  $('#tab-config').innerHTML = `
    <div class="card model-hub-banner">
      <div>
        <span class="step-badge-eyebrow">枢机配置 · 无黑盒默认模型</span>
        <h2>API 与六类模型角色枢机</h2>
        <p class="muted">支持任意 OpenAI 兼容 <code>/chat/completions</code> 与 <code>/embeddings</code> 服务。你只需在任一角色填好 Base URL、API Key 与模型名，点击下方<b>“一键同步至其余角色（含 API Key）”</b>即可自动加密克隆至全部目标角色并落库保存。</p>
        <div class="chip warn">费用与调用提示：长语料转写、规则提取、验证与终测会产生多轮调用；训练前可在“语料治学坊”先行估算 Token。</div>
      </div>
      <div class="model-hub-svg-wrap" id="model-hub-wrap">${renderModelHubSvg(state.roles)}</div>
    </div>
    <div class="grid cols-2" id="role-grid" style="margin-top:16px"></div>`;
  const grid = $('#role-grid');
  for (const role of state.roles) {
    const c = role.config || {};
    const div = document.createElement('div');
    div.className = 'card role-card';
    div.id = `role-card-${role.role}`;
    div.innerHTML = `
      <div class="row">
        <div>
          <h3 style="margin:0">${esc(role.label)}</h3>
          <div class="small muted">${esc(ROLE_STAGE_HINTS[role.role] || role.role)}</div>
        </div>
        <span class="spacer"></span>
        <span data-role-badge="${role.role}">${role.configured ? '<span class="chip ok">已完整配置</span>' : '<span class="chip warn">待配置</span>'}</span>
      </div>
      <label>配置名称</label><input data-field="name" value="${esc(c.name || role.label)}">
      <label>Base URL</label><input data-field="base_url" placeholder="https://api.example.com/v1" value="${esc(c.base_url || '')}">
      <label data-key-label="${role.role}">API Key ${c.api_key_set ? '（已加密保存；留空表示保持原密钥）' : ''}</label>
      <div class="input-key-wrap">
        <input data-field="api_key" type="password" placeholder="${c.api_key_set ? '••••••••（已加密保存，留空保持不变）' : 'sk-...'}" autocomplete="off">
        <button type="button" class="eye-toggle-btn" onclick="toggleKeyVisibility(this)" title="显示输入内容">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8"><path d="M1 12s4-7 11-7 11 7 11 7-4 7-11 7-11-7-11-7Z"/><circle cx="12" cy="12" r="3"/></svg>
        </button>
      </div>
      <div class="grid cols-2">
        <div><label>模型名</label><input data-field="model" placeholder="${role.role === 'embedding' ? '如 text-embedding-3-small' : '如 gpt-4o / deepseek-chat'}" value="${esc(c.model || '')}"></div>
        <div><label>协议</label><select data-field="protocol"><option value="openai_compatible">OpenAI 兼容</option></select></div>
        <div><label>温度</label><input data-field="temperature" type="number" step="0.1" min="0" max="2" value="${esc(c.temperature ?? 0.4)}"></div>
        <div><label>最大输出长度</label><input data-field="max_tokens" type="number" step="128" min="256" value="${esc(c.max_tokens ?? 4096)}"></div>
      </div>
      <label>自定义请求参数（JSON 对象，可留空）</label>
      <textarea data-field="extra_params" style="min-height:74px" placeholder='{"top_p":0.9}'>${esc(JSON.stringify(c.extra_params || {}, null, 2))}</textarea>
      <div class="row" style="margin-top:12px">
        <button class="primary" onclick="saveRole('${role.role}', this)">保存配置</button>
        <button onclick="testRole('${role.role}', this)">测试连接</button>
        ${role.role !== 'embedding' ? `<button class="muted-button" onclick="syncRoleConfig('${role.role}', false, this)" title="将当前卡片的 Base URL、模型名及 API Key（含已加密保存的 Key）一键同步并保存至其余 4 个对话角色">一键同步至其余对话角色（含 Key）</button>` : ''}
        <button class="muted-button" onclick="syncRoleConfig('${role.role}', true, this)" title="将 Base URL 与加密 API Key 一并同步至包含嵌入角色在内的全部角色">同步含嵌入角色</button>
        <span class="small muted" id="test-${role.role}">${c.api_key_set ? 'Key 已加密保存' : ''}</span>
      </div>`;
    grid.appendChild(div);
  }
}

async function syncRoleConfig(sourceRole, includeEmbedding, button) {
  const sourceCard = button.closest('.card');
  const prevText = button.textContent;
  button.disabled = true;
  button.textContent = '同步加密中…';
  try {
    const payload = collectRole(sourceCard);
    payload.source_role = sourceRole;
    payload.include_embedding = Boolean(includeEmbedding);
    const res = await api('POST', '/api/config/sync', payload);
    state.roles = res.roles || state.roles;

    const hub = $('#model-hub-wrap');
    if (hub) hub.innerHTML = renderModelHubSvg(state.roles);

    for (const r of state.roles) {
      const card = document.getElementById(`role-card-${r.role}`);
      if (!card) continue;
      const c = r.config || {};
      if (c.base_url) card.querySelector('[data-field="base_url"]').value = c.base_url;
      if (c.model) card.querySelector('[data-field="model"]').value = c.model;
      const keyInput = card.querySelector('[data-field="api_key"]');
      if (keyInput && c.api_key_set) {
        keyInput.value = '';
        keyInput.placeholder = '••••••••（已加密同步保存，留空保持不变）';
      }
      const keyLbl = card.querySelector(`[data-key-label="${r.role}"]`);
      if (keyLbl && c.api_key_set) keyLbl.textContent = 'API Key （已加密保存；留空表示保持原密钥）';
      const badgeWrap = card.querySelector(`[data-role-badge="${r.role}"]`);
      if (badgeWrap) badgeWrap.innerHTML = r.configured ? '<span class="chip ok">已完整配置</span>' : '<span class="chip warn">待补模型名</span>';
      const statusEl = $(`#test-${r.role}`);
      if (statusEl && c.api_key_set) statusEl.textContent = 'Key 已加密同步保存 ✓';
    }
    await refreshHealth(true);
    toast(`已将 Base URL、模型与加密 API Key 同步保存至 ${(res.synced_roles || []).length} 个角色`);
  } catch (error) {
    toast(error.message, true);
  } finally {
    button.disabled = false;
    button.textContent = prevText;
  }
}

function collectRole(card) {
  const get = (field) => $(`[data-field="${field}"]`, card)?.value ?? '';
  let extra = {};
  try { extra = JSON.parse(get('extra_params') || '{}'); }
  catch (error) { throw new Error('自定义参数不是合法 JSON：' + error.message); }
  return {
    role: card.querySelector('h3')?.textContent ? undefined : undefined,
    name: get('name'), base_url: get('base_url'), api_key: get('api_key'), model: get('model'),
    protocol: get('protocol'), temperature: Number(get('temperature')), max_tokens: Number(get('max_tokens')),
    extra_params: extra,
  };
}

async function saveRole(role, button) {
  const card = button.closest('.card');
  try {
    const payload = collectRole(card);
    payload.role = role;
    const updated = await api('POST', '/api/config/models', payload);
    toast(`已保存 ${role} 配置（Key 已加密）`);
    const idx = state.roles.findIndex(r => r.role === role);
    if (idx >= 0) {
      state.roles[idx].config = updated;
      state.roles[idx].configured = Boolean(updated.base_url && updated.model && updated.api_key_set);
    }
    const hub = $('#model-hub-wrap');
    if (hub) hub.innerHTML = renderModelHubSvg(state.roles);
    const badgeWrap = card.querySelector(`[data-role-badge="${role}"]`);
    if (badgeWrap) badgeWrap.innerHTML = (updated.base_url && updated.model && updated.api_key_set) ? '<span class="chip ok">已完整配置</span>' : '<span class="chip warn">待配置</span>';
    const keyInput = card.querySelector('[data-field="api_key"]');
    if (keyInput && updated.api_key_set) {
      keyInput.value = '';
      keyInput.placeholder = '••••••••（已加密保存，留空保持不变）';
    }
    const keyLbl = card.querySelector(`[data-key-label="${role}"]`);
    if (keyLbl && updated.api_key_set) keyLbl.textContent = 'API Key （已加密保存；留空表示保持原密钥）';
    const statusEl = $(`#test-${role}`);
    if (statusEl && updated.api_key_set) statusEl.textContent = 'Key 已加密保存';
    await refreshHealth(true);
  } catch (error) { toast(error.message, true); }
}

async function testRole(role, button) {
  const card = button.closest('.card');
  const status = $(`#test-${role}`);
  status.textContent = '测试中…';
  try {
    const payload = collectRole(card);
    payload.role = role;
    const result = await api('POST', '/api/config/test', payload);
    status.innerHTML = result.ok ? `<span class="ok-text">连接成功：${esc(result.detail || '')}</span>` : `<span class="danger-text">${esc(result.error || '失败')}</span>`;
  } catch (error) { status.innerHTML = `<span class="danger-text">${esc(error.message)}</span>`; }
}

async function loadFiles(kind) {
  const data = await api('GET', `/api/files?kind=${kind}`);
  if (kind === 'source') state.sourceFiles = data.files;
  else state.corpusFiles = data.files;
  return data.files;
}

async function uploadFiles(input, kind) {
  return uploadFileList(input.files || [], kind);
}

async function uploadFileList(fileList, kind) {
  for (const file of fileList) {
    try {
      const buffer = await file.arrayBuffer();
      const response = await fetch(`/api/files/upload?kind=${kind}&filename=${encodeURIComponent(file.name)}`, {
        method: 'POST',
        headers: { 'X-Filename': encodeURIComponent(file.name), 'Content-Type': 'application/octet-stream' },
        body: buffer,
      });
      if (!response.ok) {
        const data = await response.json().catch(() => ({ detail: response.statusText }));
        throw new Error(data.detail || '上传失败');
      }
      const row = await response.json();
      toast(`已上传 ${file.name}，后台解析中`);
      await waitForFile(row.id);
    } catch (error) {
      toast(`${file.name}：${error.message}`, true);
    }
  }
  await refreshFileViews();
}

async function waitForFile(fileId) {
  for (let i = 0; i < 120; i += 1) {
    const row = await api('GET', `/api/files/${fileId}`);
    if (['ready', 'needs_ocr', 'failed', 'ocr_partial_failed'].includes(row.status)) return row;
    await new Promise(resolve => setTimeout(resolve, 1000));
  }
}

const UPLOAD_VECTOR_SVG = `<svg class="upload-illust-svg" width="48" height="48" viewBox="0 0 48 48" fill="none" aria-hidden="true">
  <circle class="upload-orbit" cx="24" cy="24" r="21" stroke="var(--line-strong)" stroke-width="1.3" stroke-dasharray="4 4"/>
  <g class="svg-float">
    <rect x="14" y="13" width="20" height="24" rx="3" fill="var(--panel)" stroke="var(--accent2)" stroke-width="1.6"/>
    <path d="M24 29V18M20 22l4-4 4 4" stroke="var(--accent)" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M18 32h12" stroke="var(--gold)" stroke-width="1.5" stroke-linecap="round"/>
  </g>
</svg>`;

function fileUploadCard(kind, title, description) {
  const inputId = `upload-${kind}-${Math.random().toString(36).slice(2, 7)}`;
  return `<div class="card card-teal-top">
    <h3>${title}</h3><p class="muted">${description}</p>
    <label class="upload-zone" id="zone-${kind}">
      <input id="${inputId}" type="file" multiple accept=".txt,.md,.markdown,.docx,.pdf,.png,.jpg,.jpeg,.tif,.tiff,.bmp,.webp" />
      ${UPLOAD_VECTOR_SVG}
      <strong>拖入文件至此，或点击选择文档</strong>
      <div class="small muted">支持 TXT / Markdown / DOCX / 文本型 PDF / 扫描型 PDF / 图片（按文件头校验真实格式）</div>
    </label>
  </div>`;
}

function bindUploadZones() {
  if (!window._qinnanDropGuard) {
    window._qinnanDropGuard = true;
    ['dragover', 'drop'].forEach(evt => window.addEventListener(evt, e => {
      if (!e.target.closest?.('.upload-zone')) e.preventDefault();
    }));
  }
  for (const kind of ['source', 'corpus']) {
    const zone = $(`#zone-${kind}`);
    if (!zone || zone.dataset.bound) continue;
    zone.dataset.bound = '1';
    const input = zone.querySelector('input');
    input.addEventListener('change', async () => {
      const files = Array.from(input.files || []);
      input.value = '';
      if (files.length) await uploadFileList(files, kind);
    });
    let dragDepth = 0;
    zone.addEventListener('dragenter', e => { e.preventDefault(); dragDepth += 1; zone.classList.add('drag'); });
    zone.addEventListener('dragover', e => { e.preventDefault(); zone.classList.add('drag'); });
    zone.addEventListener('dragleave', e => {
      e.preventDefault();
      dragDepth = Math.max(0, dragDepth - 1);
      if (dragDepth === 0) zone.classList.remove('drag');
    });
    zone.addEventListener('drop', e => {
      e.preventDefault();
      dragDepth = 0;
      zone.classList.remove('drag');
      if (e.dataTransfer?.files?.length) uploadFileList(e.dataTransfer.files, kind);
    });
  }
}

function fileActions(file, context) {
  const buttons = [];
  buttons.push(`<button class="muted-button" onclick="showFileReport('${file.id}')">报告/页</button>`);
  buttons.push(`<button class="muted-button" onclick="reparseFile('${file.id}')">重解析</button>`);
  if (['pdf_scanned', 'pdf_mixed', 'image'].includes(file.detected_type) || file.status === 'needs_ocr') {
    buttons.push(`<button class="muted-button" onclick="ocrFile('${file.id}')">本地 OCR</button>`);
  }
  if (context === 'corpus') {
    const checked = state.selectedCorpus.has(file.id) ? 'checked' : '';
    buttons.unshift(`<label class="row" style="margin:0"><input type="checkbox" style="width:auto" ${checked} onchange="toggleCorpus('${file.id}', this.checked)"> 选入训练</label>`);
    buttons.push(`<button class="muted-button" onclick="setCorpusScope('${file.id}')">页范围</button>`);
    buttons.push(`<button class="muted-button danger-text" onclick="toggleFileExcluded('${file.id}', ${file.excluded ? 0 : 1})">${file.excluded ? '恢复文件' : '排除文件'}</button>`);
  }
  return `<div class="row" style="gap:14px">${buttons.join('')}</div>`;
}

function renderFileRows(files, context) {
  if (!files.length) return emptyState('当前清单暂无文件', '请使用上方独立上传区域拖入或选择文档（支持 PDF / DOCX / Markdown / TXT / 图片）。');
  return `<div class="scroll"><table class="table"><thead><tr><th>文件</th><th>类型 / 页数</th><th>状态与有效字数</th><th>重复检测</th><th>操作</th></tr></thead><tbody>
    ${files.map(file => {
      const report = file.metadata?.segmentation_report || {};
      return `<tr class="${state.selectedCorpus.has(file.id) && context === 'corpus' ? 'row-selected' : ''}">
        <td><div class="name">${esc(file.original_name)}</div><div class="small muted mono">${esc(file.id.slice(0, 16))}</div>${state.corpusScopes[file.id] ? `<span class="chip info">页范围 ${esc(JSON.stringify(state.corpusScopes[file.id].page_ranges))}</span>` : ''}${file.excluded ? '<span class="chip bad">已排除</span>' : ''}${file.error ? `<div class="danger-text small">${esc(file.error.slice(0, 240))}</div>` : ''}</td>
        <td>${esc(humanLabel(file.detected_type))}<br><span class="muted">${file.page_count || 0} 页</span></td>
        <td>${statusChip(file.status)}<br><span class="small muted">${report.included_chars ? `有效 ${report.included_chars.toLocaleString()} 字 / ${report.included_segment_count} 段` : '尚未完成分段'}</span></td>
        <td>${file.duplicate_of ? `<span class="chip warn">重复于 ${esc(file.duplicate_of.slice(0, 10))}</span>` : '<span class="muted">—</span>'}</td>
        <td>${fileActions(file, context)}</td>
      </tr>`;
    }).join('')}
  </tbody></table></div>`;
}

function toggleCorpus(fileId, checked) {
  if (checked) state.selectedCorpus.add(fileId);
  else state.selectedCorpus.delete(fileId);
  updateSelectedCount();
}

function setCorpusScope(fileId) {
  const current = state.corpusScopes[fileId]?.page_ranges || [];
  const input = window.prompt('设置该文件参与训练的页码范围（1-based，如 1-20,35-80）；留空清除范围并使用全文。', current.map(r => `${r[0]}-${r[1]}`).join(','));
  if (input === null) return;
  if (!input.trim()) {
    delete state.corpusScopes[fileId];
  } else {
    const ranges = parseRangesInput(input);
    if (!ranges?.length) return toast('未能解析页码范围', true);
    state.corpusScopes[fileId] = { page_ranges: ranges };
  }
  refreshFileViews();
}

async function toggleFileExcluded(fileId, excluded) {
  const reason = excluded ? window.prompt('排除理由（可留空，将记录为用户手动排除）：', '用户从训练清单排除') : '';
  if (excluded && reason === null) return;
  try {
    await api('POST', `/api/files/${fileId}/exclude`, { excluded: !!excluded, reason: reason || '' });
    if (excluded) state.selectedCorpus.delete(fileId);
    await refreshFileViews();
  } catch (error) { toast(error.message, true); }
}

async function refreshFileViews() {
  await Promise.all([loadFiles('source'), loadFiles('corpus')]);
  if (state.tab === 'translate') renderTranslate();
  if (state.tab === 'training') renderTraining();
}

async function reparseFile(fileId) {
  try {
    await api('POST', `/api/files/${fileId}/parse`);
    toast('已开始重新解析');
    setTimeout(refreshFileViews, 2500);
  } catch (error) { toast(error.message, true); }
}

async function ocrFile(fileId) {
  const input = window.prompt('输入 OCR 页码范围（1-based，如 1-20,25；留空则只处理尚无文本的页面）', '');
  if (input === null) return;
  const ranges = parseRangesInput(input);
  try {
    await api('POST', `/api/files/${fileId}/ocr`, { page_ranges: ranges, only_missing: true });
    toast('本地 OCR 已在后台开始');
    setTimeout(refreshFileViews, 4000);
  } catch (error) { toast(error.message, true); }
}

function parseRangesInput(input) {
  if (!input.trim()) return null;
  return input.split(/[,，]/).map(part => part.trim()).filter(Boolean).map(part => {
    const match = part.match(/(\d+)\s*[-–—]\s*(\d+)/);
    if (match) return [Number(match[1]), Number(match[2])];
    const single = part.match(/\d+/);
    return single ? [Number(single[0]), Number(single[0])] : null;
  }).filter(Boolean);
}

async function showFileReport(fileId) {
  try {
    const file = await api('GET', `/api/files/${fileId}`);
    const report = file.metadata?.segmentation_report || {};
    const pages = file.pages || [];
    modal(`<h3>${esc(file.original_name)}</h3>
      <p class="muted">${esc(file.detected_type)} · ${file.page_count} 页 · ${statusChip(file.status)} ${file.duplicate_of ? '· 重复文件' : ''}</p>
      <div class="grid cols-3">
        <div class="card"><b>有效字数</b><br>${report.included_chars || 0}</div>
        <div class="card"><b>纳入段落</b><br>${report.included_segment_count || 0} / ${report.segment_count || 0}</div>
        <div class="card"><b>清洗日志</b><br>${report.cleaning_log_count || 0} 条；页眉页脚类型 ${report.boilerplate_line_types || 0}</div>
      </div>
      <h4>页面映射与人工校订</h4>
      <div class="scroll" style="max-height:330px">
        <table class="table"><thead><tr><th>页</th><th>章节/作品</th><th>来源</th><th>OCR</th><th>操作</th></tr></thead><tbody>
        ${pages.map(page => `<tr><td>${page.page_index + 1}</td><td>${esc(page.chapter_title || '')}<br><span class="muted">${esc(page.work_title || '')}</span></td><td>${esc(page.source_mode)}</td><td>${esc(page.ocr_status)}</td><td><button class="muted-button" onclick="editPage('${fileId}',${page.page_index + 1})">查看/校订</button></td></tr>`).join('')}
        </tbody></table>
      </div>
      <details><summary>完整清洗报告 JSON</summary><pre class="textbox">${esc(pretty(report))}</pre></details>`);
  } catch (error) { toast(error.message, true); }
}

async function editPage(fileId, pageNumber1Based) {
  try {
    const page = await api('GET', `/api/files/${fileId}/pages/${pageNumber1Based}`);
    modal(`<h3>第 ${pageNumber1Based} 页文本校订</h3>
      <p class="muted">原始文本层、OCR 与人工校订版本分别保存；保存后会重新分段。</p>
      <textarea id="page-text" style="min-height:360px">${esc(page.effective_text || '')}</textarea>
      <div class="row" style="margin-top:12px"><button class="primary" onclick="savePage('${fileId}',${pageNumber1Based})">保存校订并重分段</button><span id="page-save-status"></span></div>`);
  } catch (error) { toast(error.message, true); }
}

async function savePage(fileId, pageNumber) {
  const text = $('#page-text').value;
  $('#page-save-status').textContent = '保存与重新分段中…';
  try {
    await api('PUT', `/api/files/${fileId}/pages/${pageNumber}`, { text });
    closeModal();
    toast('已保存人工校订并重新分段');
    await refreshFileViews();
  } catch (error) { $('#page-save-status').innerHTML = `<span class="danger-text">${esc(error.message)}</span>`; }
}

async function renderTranslate() {
  const [packs, files, jobs] = await Promise.all([
    api('GET', '/api/packs?status_filter=published'),
    loadFiles('source'),
    api('GET', '/api/translations/jobs?limit=50'),
  ]);
  state.packs = packs.packs;
  state.translationJobs = jobs.jobs;
  const packOptions = state.packs.map(p => `<option value="${p.id}">${esc(p.writer_name)} · ${esc(p.version)} · ${esc(p.flow_type)}</option>`).join('');
  const fileOptions = state.sourceFiles.map(f => `<option value="${f.id}">${esc(f.original_name)}（${f.page_count || 0}页 / ${esc(f.status)}）</option>`).join('');
  $('#tab-translate').innerHTML = `
    <div class="grid cols-2">
      ${fileUploadCard('source', '上传待翻译文献（独立入口）', '这里的文件不会自动进入作家训练语料库。支持文本型/扫描型 PDF、DOCX、TXT、Markdown；扫描页可在文件报告中 OCR 或人工校订。')}
      <div class="card">
        <h3>新建文献翻译任务</h3>
        <label>待翻译文献</label><select id="tr-file">${fileOptions || '<option value="">请先上传文献</option>'}</select>
        <label>已发布风格包</label><select id="tr-pack" onchange="updateFlowHint()">${packOptions || '<option value="">暂无已发布风格包</option>'}</select>
        <div id="flow-hint" class="muted" style="margin:8px 0"></div>
        <div class="grid cols-3">
          <div><label>流程</label><select id="tr-flow"><option value="direct_translation">直接翻译（原文→作家风格译文，一次调用）</option><option value="two_stage">两阶段（原文→普通中文→作家风格译文）</option><option value="direct_zh">中文直接风格迁移（中文→作家风格）</option></select></div>
          <div><label>生成模式</label><select id="tr-mode"><option value="faithful_translation">忠实翻译（默认）</option><option value="strict_faithful">严格忠实（关闭增补/评点）</option><option value="lin_adaptive_retelling">林译式演述/译写（仅林纾包，需显式授权）</option></select></div>
          <div><label>源语言</label><select id="tr-lang"><option value="auto">自动检测</option><option value="en">英文</option><option value="fr">法文</option><option value="zh">中文</option><option value="other">其他</option></select></div>
          <div><label>分块字符数</label><input id="tr-chunk" type="number" value="1400" min="400" step="100"></div>
        </div>
        <label>术语/称谓表（每行：源词=目标词）</label>
        <textarea id="tr-glossary" placeholder="Lord Wilton=威尔顿勋爵&#10;玛丽=玛丽"></textarea>
        <div class="row" style="margin-top:12px">
          <button onclick="estimateTranslation()">估算分块</button>
          <button class="primary" onclick="createTranslation()">创建并开始翻译</button>
          <span id="tr-estimate" class="muted"></span>
        </div>
        <p class="small muted">林纾风格包强制两阶段。其他作家默认从原文直接翻译为作家风格，也可主动切换两阶段；中文原文还可选择直接风格迁移。两阶段的第一阶段使用“普通翻译模型”，第二阶段与直接翻译均使用“风格化翻译模型”。</p>
      </div>
    </div>
    <div class="card" style="margin-top:16px"><h3>待翻译文献清单</h3><div id="source-file-list">${renderFileRows(state.sourceFiles, 'source')}</div></div>
    <div class="card" style="margin-top:16px"><h3>翻译任务历史</h3><div id="translation-job-list">${renderTranslationJobs(state.translationJobs)}</div></div>
    <div id="translation-detail"></div>`;
  bindUploadZones();
  if (state.preselectPackId) {
    const packSel = $('#tr-pack');
    if (packSel && Array.from(packSel.options).some(o => o.value === state.preselectPackId)) {
      packSel.value = state.preselectPackId;
      toast('已为你选定该风格包，请选择待翻译文献后开始');
    }
    state.preselectPackId = null;
  }
  updateFlowHint();
  if (state.currentTranslationId) openTranslation(state.currentTranslationId, true);
}

function updateFlowHint() {
  const packId = $('#tr-pack')?.value;
  const pack = state.packs.find(p => p.id === packId);
  const flowSelect = $('#tr-flow');
  const modeSelect = $('#tr-mode');
  if (!pack || !flowSelect) return;
  const required = pack.writer_key === 'lin_shu';
  Array.from(flowSelect.options).forEach(option => {
    option.disabled = required && option.value !== 'two_stage';
  });
  flowSelect.disabled = required;
  if (required) {
    if (!flowSelect.dataset.linForced) flowSelect.dataset.previousFlow = flowSelect.value || 'direct_translation';
    flowSelect.value = 'two_stage';
    flowSelect.dataset.linForced = '1';
  } else if (flowSelect.dataset.linForced) {
    flowSelect.value = flowSelect.dataset.previousFlow === 'two_stage' ? 'two_stage' : 'direct_translation';
    flowSelect.dataset.linForced = '';
  }
  if (modeSelect) {
    const linAdaptive = modeSelect.querySelector('option[value="lin_adaptive_retelling"]');
    if (linAdaptive) {
      linAdaptive.disabled = pack.writer_key !== 'lin_shu';
      if (pack.writer_key !== 'lin_shu' && modeSelect.value === 'lin_adaptive_retelling') modeSelect.value = 'faithful_translation';
    }
    modeSelect.onchange = () => {
      if (modeSelect.value === 'lin_adaptive_retelling' && pack.writer_key === 'lin_shu' &&
          !window.confirm('林译式演述模式允许有限增补、评点和压缩，并要求审计记录。是否显式启用？')) {
        modeSelect.value = 'faithful_translation';
      }
    };
  }
  $('#flow-hint').innerHTML = required
    ? '<span class="chip bad">该译者风格包强制两阶段</span> 不能用一次“直接模仿林纾”的调用替代。<br><span class="chip info">林纾专用参考层：完整读取灵魂摘要、灵魂全文和译法对照手册；灵魂资料禁止进入译文。忠实模式不增补，演述模式开放有限增益。</span>'
    : `<span class="chip info">可选流程</span> 默认从原文直接翻译为作家风格，一次调用完成；也可切换两阶段。中文原文可选直接风格迁移。研究规范为可选增强，无研究文章时仅用原文规则。`;
}

function parseGlossary(text) {
  const result = {};
  for (const line of (text || '').split(/\r?\n/)) {
    const [source, ...rest] = line.split(/=|：|:/);
    const target = rest.join('=').trim();
    if (source?.trim() && target) result[source.trim()] = target;
  }
  return result;
}

async function estimateTranslation() {
  const source_file_id = $('#tr-file').value;
  if (!source_file_id) return toast('请先选择文献', true);
  try {
    const result = await api('POST', '/api/translations/estimate', {
      source_file_id, pack_id: $('#tr-pack').value, flow_mode: $('#tr-flow').value,
      source_lang: $('#tr-lang').value, chunk_chars: Number($('#tr-chunk').value || 1400),
    });
    const callHint = result.estimated_stage1_calls > 0
      ? '每块 1 次普通翻译 + 1 次风格化翻译'
      : '每块 1 次直接风格翻译';
    $('#tr-estimate').textContent = `约 ${result.chunk_count} 块；${callHint}，合计 ${result.estimated_total_calls} 次调用。${result.note}`;
  } catch (error) { toast(error.message, true); }
}

async function createTranslation() {
  const payload = {
    source_file_id: $('#tr-file').value,
    pack_id: $('#tr-pack').value,
    flow_mode: $('#tr-flow').value,
    source_lang: $('#tr-lang').value,
    chunk_chars: Number($('#tr-chunk').value || 1400),
    generation_mode: $('#tr-mode')?.value || 'faithful_translation',
    glossary: parseGlossary($('#tr-glossary').value),
  };
  if (!payload.source_file_id || !payload.pack_id) return toast('请选择文献和已发布风格包', true);
  try {
    const job = await api('POST', '/api/translations/jobs', payload);
    await api('POST', `/api/translations/jobs/${job.id}/start`);
    state.currentTranslationId = job.id;
    toast('翻译任务已创建并开始');
    await renderTranslate();
  } catch (error) { toast(error.message, true); }
}

let chunkFilterState = { mode: 'all', query: '' };
let currentTranslationJobCache = null;

function renderTranslationJobs(jobs) {
  if (!jobs.length) return emptyState('暂无文献翻译任务', '上传待翻译文献并选择已发布风格包后，即可直接翻译或选用两阶段对照精译。');
  return `<div class="scroll"><table class="table"><thead><tr><th>任务</th><th>作家 / 风格包</th><th>状态</th><th>完成进度</th><th>创建时间</th><th>操作</th></tr></thead><tbody>
    ${jobs.map(job => `<tr class="${state.currentTranslationId === job.id ? 'row-selected' : ''}"><td><div class="name">${esc(job.name)}</div><div class="small muted mono">${esc(job.id.slice(0, 16))}</div></td><td><b>${esc(job.writer_name)}</b><br><span class="small muted">${esc(job.pack_version)}</span></td><td>${statusChip(job.status)}</td><td style="min-width:130px"><div class="progress"><i style="width:${Math.round((job.progress || 0) * 100)}%"></i></div><div class="small muted">${Math.round((job.progress || 0) * 100)}%</div></td><td class="small">${esc((job.created_at || '').replace('T', ' ').slice(0, 19))}</td><td><button class="muted-button" onclick="openTranslation('${job.id}')">打开对照台</button></td></tr>`).join('')}
  </tbody></table></div>`;
}

async function openTranslation(jobId, silent = false) {
  state.currentTranslationId = jobId;
  try {
    const job = await api('GET', `/api/translations/jobs/${jobId}?include_chunks=true`);
    if (state.currentTranslationId !== jobId) return;
    currentTranslationJobCache = job;
    state.translationSignature = [job.status, job.stage, job.progress, (job.chunks || []).filter(c => c.status === 'completed').length].join('|');
    const drafts = {};
    if (silent) {
      $$('#chunk-list textarea[id^="normal-"], #chunk-list textarea[id^="styled-"]').forEach(ta => {
        if (ta.value !== ta.defaultValue) drafts[ta.id] = ta.value;
      });
    }
    const activeId = document.activeElement?.id || '';
    renderTranslationDetail(job);
    if (silent) {
      Object.entries(drafts).forEach(([id, val]) => {
        const el = document.getElementById(id);
        if (el) el.value = val;
      });
      if (activeId && (activeId.startsWith('normal-') || activeId.startsWith('styled-'))) {
        document.getElementById(activeId)?.focus({ preventScroll: true });
      }
    } else {
      const jobList = $('#translation-job-list');
      if (jobList && state.translationJobs?.length) jobList.innerHTML = renderTranslationJobs(state.translationJobs);
      animateReveal($('#translation-detail'), 12, 0, 280);
      $('#translation-detail')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  } catch (error) { if (!silent) toast(error.message, true); }
}

function chunkHasWarning(chunk) {
  const consistency = chunk.consistency || {};
  return Boolean((consistency.forbidden_hits || []).length || ((consistency.retention?.term_issues) || []).length || chunk.error);
}

function setChunkFilter(mode, query, btnEl) {
  if (mode !== undefined) {
    chunkFilterState.mode = mode;
    if (btnEl?.parentElement) {
      Array.from(btnEl.parentElement.querySelectorAll('button')).forEach(b => b.classList.toggle('active', b === btnEl));
    }
  }
  if (query !== undefined) chunkFilterState.query = query;
  if (currentTranslationJobCache) renderTranslationChunksList(currentTranslationJobCache);
}

function renderTranslationChunksList(job) {
  const container = $('#chunk-list');
  if (!container) return;
  const all = job.chunks || [];
  const q = (chunkFilterState.query || '').trim().toLowerCase();
  const filtered = all.filter(c => {
    if (chunkFilterState.mode === 'completed' && c.status !== 'completed') return false;
    if (chunkFilterState.mode === 'pending' && c.status === 'completed') return false;
    if (chunkFilterState.mode === 'warning' && !chunkHasWarning(c)) return false;
    if (q) {
      const hay = `${c.chapter || ''} ${c.source_text || ''} ${c.normal_text || ''} ${c.styled_text || ''}`.toLowerCase();
      if (!hay.includes(q)) return false;
    }
    return true;
  });
  container.innerHTML = filtered.length
    ? filtered.map((c, idx) => renderChunk(c, all.indexOf(c) + 1)).join('')
    : emptyState('没有匹配当前筛选条件的分块', '请切换筛选状态或清空检索关键词。');
}

function renderTranslationDetail(job) {
  const chunks = job.chunks || [];
  const completed = chunks.filter(c => c.styled_text).length;
  const warnCount = chunks.filter(chunkHasWarning).length;
  $('#translation-detail').innerHTML = `<div class="card card-accent-top" style="margin-top:16px">
    <div class="row"><h2 style="margin:0">${esc(job.name)}</h2>${statusChip(job.status)}<span class="chip info no-dot">${esc(job.writer_name)} · ${esc(job.pack_version)}</span><span class="spacer"></span>
      <button onclick="openTranslation('${job.id}')">刷新状态</button>
      ${['running', 'draft', 'partially_failed', 'failed', 'cancelled'].includes(job.status) ? `<button class="primary" onclick="startTranslation('${job.id}')">开始 / 恢复未完成块</button>` : ''}
      ${['running', 'draft'].includes(job.status) ? `<button class="danger" onclick="cancelTranslation('${job.id}')">取消任务</button>` : ''}
    </div>
    <div class="progress" style="margin:12px 0 8px"><i style="width:${Math.round((job.progress || 0) * 100)}%"></i></div>
    <p class="muted">${esc(humanLabel(job.flow_type))} · 已完成 <b>${completed}/${chunks.length}</b> 块 · 快捷键：在译文框内按 <code>Ctrl+S</code> 可即时保存当前块 ${job.error ? `· <span class="danger-text">${esc(job.error)}</span>` : ''}</p>
    <div class="filter-bar">
      <b class="small">导出选项：</b>
      <label class="row" style="margin:0"><input type="checkbox" id="ex-source"> 原文</label>
      <label class="row" style="margin:0"><input type="checkbox" id="ex-normal" checked> 普通中文</label>
      <label class="row" style="margin:0"><input type="checkbox" id="ex-styled" checked> 风格译文</label>
      <label class="row" style="margin:0"><input type="checkbox" id="ex-meta" checked> 元数据与页码</label>
      <span class="spacer"></span>
      <button onclick="exportTranslation('${job.id}','txt')">导出 TXT</button>
      <button onclick="exportTranslation('${job.id}','markdown')">导出 Markdown</button>
      <button class="secondary" onclick="exportTranslation('${job.id}','docx')">导出 DOCX</button>
    </div>
    <div class="filter-bar">
      <div class="tabs-sub" style="margin:0;padding:3px">
        <button class="${chunkFilterState.mode === 'all' ? 'active' : ''}" onclick="setChunkFilter('all', undefined, this)">全部 (${chunks.length})</button>
        <button class="${chunkFilterState.mode === 'completed' ? 'active' : ''}" onclick="setChunkFilter('completed', undefined, this)">已完成 (${completed})</button>
        <button class="${chunkFilterState.mode === 'pending' ? 'active' : ''}" onclick="setChunkFilter('pending', undefined, this)">未完成 (${chunks.length - completed})</button>
        <button class="${chunkFilterState.mode === 'warning' ? 'active' : ''}" onclick="setChunkFilter('warning', undefined, this)">需关注提示 (${warnCount})</button>
      </div>
      <span class="spacer"></span>
      <input type="search" placeholder="检索原文 / 普通中文 / 风格译文…" value="${esc(chunkFilterState.query)}" oninput="setChunkFilter(undefined, this.value)">
    </div>
    <div id="chunk-list"></div>
  </div>`;
  renderTranslationChunksList(job);
}

function handleChunkKeydown(event, chunkId) {
  if ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === 's') {
    event.preventDefault();
    saveChunk(chunkId);
  }
}

function renderChunk(chunk, indexNum = 1) {
  const retrieval = chunk.retrieval || {};
  const consistency = chunk.consistency || {};
  const warnings = [
    ...(consistency.forbidden_hits || []).map(h => h.message),
    ...((consistency.retention?.term_issues) || []).map(t => t.message),
  ];
  const cardCls = warnings.length ? 'has-warning' : (chunk.status === 'completed' ? 'completed' : '');
  return `<div class="chunk-card ${cardCls}">
    <div class="row"><span class="chip no-dot">第 ${indexNum} 块</span><b>${esc(chunk.chapter || '正文')}</b><span class="chip no-dot">${pageLabel(chunk.page_start, chunk.page_end)}</span>${statusChip(chunk.status)}<span class="spacer"></span>
      <button onclick="saveChunk('${chunk.id}')">保存修订 (Ctrl+S)</button>
      <button class="muted-button" onclick="rateChunkModal('${chunk.id}')">质量评分</button>
    </div>
    <details style="margin-top:8px"><summary class="muted" style="cursor:pointer">展开对照源文本（${(chunk.source_text || '').length} 字符）</summary><div class="textbox" style="margin-top:6px">${esc(chunk.source_text || '')}</div></details>
    <div class="compare" style="margin-top:12px">
      <div><h4>第一阶段 · 自然普通中文</h4><textarea class="literary-textarea" id="normal-${chunk.id}" onkeydown="handleChunkKeydown(event,'${chunk.id}')">${esc(chunk.normal_text || '')}</textarea></div>
      <div><h4>第二阶段 · ${esc(chunk.retrieval?.pack_version || '')} 作家风格译文</h4><textarea class="literary-textarea" id="styled-${chunk.id}" onkeydown="handleChunkKeydown(event,'${chunk.id}')">${esc(chunk.styled_text || '')}</textarea></div>
    </div>
    <div class="small muted" style="margin-top:10px">
      <div><b>命中规则：</b>${(retrieval.rules || []).map(r => `<span class="chip no-dot">${esc(r.rule_code)} · ${esc(r.scene_match ? '场景匹配' : '通用')}</span>`).join('') || '—'}</div>
      <div style="margin-top:4px"><b>检索样例：</b>${(retrieval.exemplars || []).map(e => `<span class="chip info no-dot">${esc(e.work_title || '')} p.${Number(e.page_start || 0) + 1} · 相似度 ${Number(e.score || 0).toFixed(2)}</span>`).join('') || '—'}</div>
      <div style="margin-top:6px">${warnings.length ? `<span class="chip bad">一致性提示：${esc(warnings.join('；'))}</span>` : '<span class="chip ok">一致性核查通过（未见明显称谓/数字漂移）</span>'}</div>
      ${chunk.error ? `<div class="danger-text" style="margin-top:4px">${esc(chunk.error)}</div>` : ''}
    </div>
  </div>`;
}

async function saveChunk(chunkId) {
  try {
    await api('PUT', `/api/translations/chunks/${chunkId}`, {
      normal_text: $(`#normal-${chunkId}`).value,
      styled_text: $(`#styled-${chunkId}`).value,
      edited_by_human: true,
    });
    toast('修订已保存');
  } catch (error) { toast(error.message, true); }
}

function rateChunkModal(chunkId) {
  modal(`<h3>人工质量评分</h3><div class="score-grid">
    <label>文体辨识度 1-5<input id="r-style" type="number" min="1" max="5" value="4"></label>
    <label>保真度 1-5<input id="r-fidelity" type="number" min="1" max="5" value="4"></label>
    <label>一致性 1-5<input id="r-consistency" type="number" min="1" max="5" value="4"></label></div>
    <label>评语</label><textarea id="r-comment"></textarea>
    <div class="row" style="margin-top:12px"><button class="primary" onclick="submitChunkRating('${chunkId}')">提交评分</button></div>`);
}

async function submitChunkRating(chunkId) {
  try {
    await api('PUT', `/api/translations/chunks/${chunkId}/rating`, {
      scores: { style: Number($('#r-style').value), fidelity: Number($('#r-fidelity').value), consistency: Number($('#r-consistency').value) },
      comment: $('#r-comment').value,
    });
    closeModal(); toast('评分已保存');
  } catch (error) { toast(error.message, true); }
}

async function startTranslation(jobId) {
  try {
    await api('POST', `/api/translations/jobs/${jobId}/start`);
    toast('已开始/恢复翻译');
    setTimeout(() => openTranslation(jobId), 1500);
  } catch (error) { toast(error.message, true); }
}
async function cancelTranslation(jobId) {
  try {
    await api('POST', `/api/translations/jobs/${jobId}/cancel`);
    toast('已请求取消，当前块结束后停止');
  } catch (error) { toast(error.message, true); }
}

async function exportTranslation(jobId, format) {
  const options = {
    include_source: $('#ex-source')?.checked || false,
    include_normal: $('#ex-normal')?.checked ?? true,
    include_styled: $('#ex-styled')?.checked ?? true,
    include_metadata: $('#ex-meta')?.checked ?? true,
  };
  try {
    const result = await api('POST', `/api/translations/jobs/${jobId}/export`, { format, options });
    downloadUrl(`/api/exports/${result.id}/download`);
    toast(`已导出 ${result.filename}`);
  } catch (error) { toast(error.message, true); }
}

async function renderTraining() {
  const [jobs] = await Promise.all([api('GET', '/api/training/jobs?limit=80'), loadFiles('corpus')]);
  state.trainingJobs = jobs.jobs;
  $('#tab-training').innerHTML = `
    <div class="grid cols-2">
      ${fileUploadCard('corpus', '上传作家训练语料（独立入口）', '不要使用“上传待翻译文献”按钮。支持批量文件、重复检测、来源标注、本地 OCR 与人工校订；默认只有作家正文进入核心样本。')}
      <div class="card">
        <h3>新建训练任务</h3>
        <div id="selected-count" class="chip info">已选 ${state.selectedCorpus.size} 个语料文件</div>
        <div class="grid cols-2">
          <div><label>作家/风格名称</label><input id="tj-writer" placeholder="例如：林纾 / 沈澜"></div>
          <div><label>训练目标</label><select id="tj-goal" onchange="updateTrainingFlowHint()"><option value="translator">翻译家风格（优先译作，默认两阶段）</option><option value="original">原创写作风格（小说/散文等）</option><option value="mixed">综合人物风格（原创/译作/书信分库）</option></select></div>
        </div>
        <div id="training-flow-hint" class="muted" style="margin:8px 0"></div>
        <div class="grid cols-3">
          <div><label>流程选择</label><select id="tj-flow"><option value="two_stage">两阶段（外文→普通中文→风格）</option><option value="direct">中文直接迁移（原创风格可选）</option></select></div>
          <div><label>样本块字数</label><input id="tj-chunk" type="number" value="900" min="300" step="100"></div>
          <div><label>验证案例上限</label><input id="tj-vallimit" type="number" value="12" min="1"></div>
        </div>
        <details><summary class="muted">数据划分、最终测试上限与离线降级选项</summary>
          <div class="grid cols-3">
            <div><label>训练比例</label><input id="tj-train" type="number" value="0.70" step="0.05"></div>
            <div><label>验证比例</label><input id="tj-val" type="number" value="0.15" step="0.05"></div>
            <div><label>测试比例</label><input id="tj-test" type="number" value="0.15" step="0.05"></div>
            <div><label>最终测试案例上限</label><input id="tj-finallimit" type="number" value="30" min="1"></div>
          </div>
          <label class="row" style="margin-top:8px"><input id="tj-aux" type="checkbox" style="width:auto"> 经我确认，将作家序跋/书信作为辅助证据（编辑注释与评论仍排除）</label>
          <label class="row"><input id="tj-localnorm" type="checkbox" style="width:auto"> 允许本地规则转写器降级（非生成模型，质量低，仅流程试验）</label>
          <label class="row"><input id="tj-localrules" type="checkbox" style="width:auto"> 未配置风格分析模型时，允许本地对齐证据归纳生成低置信度草稿包</label>
          <label>作品时期/文类映射 JSON（可选；信息不足可留空，不强行分期）</label>
          <textarea id="tj-workmeta" placeholder='{"巴黎茶花女遗事":{"period":"早期","genre":"译作小说"},"黑奴吁天录":{"period":"成熟期","genre":"译作小说"}}'></textarea>
        </details>
        <div class="row" style="margin-top:12px">
          <button onclick="estimateTraining()">估算文本量/调用/费用风险</button>
          <button class="primary" onclick="createTrainingJob()">创建训练任务</button>
        </div>
        <div id="training-estimate" class="muted" style="margin-top:10px"></div>
      </div>
    </div>
    <div class="card" style="margin-top:16px">
      <div class="row"><h3 style="margin:0">训练语料文件清单</h3><span class="spacer"></span>
        <button class="muted-button" onclick="selectAllCorpus(true)">全选可用</button>
        <button class="muted-button" onclick="selectAllCorpus(false)">清空选择</button>
      </div>
      <div id="corpus-file-list" style="margin-top:10px">${renderFileRows(state.corpusFiles, 'corpus')}</div>
    </div>
    <div class="card" style="margin-top:16px"><h3>训练任务</h3><div id="training-job-list">${renderTrainingJobs(state.trainingJobs)}</div></div>
    <div id="training-detail"></div>`;
  bindUploadZones();
  updateTrainingFlowHint();
  if (state.currentTrainingId) openTraining(state.currentTrainingId, true);
}

function updateSelectedCount() {
  const el = $('#selected-count');
  if (el) el.textContent = `已选 ${state.selectedCorpus.size} 个语料文件`;
}

function selectAllCorpus(select) {
  if (select) {
    state.corpusFiles.filter(f => !f.excluded && !f.duplicate_of).forEach(f => state.selectedCorpus.add(f.id));
  } else {
    state.selectedCorpus.clear();
  }
  updateSelectedCount();
  const list = $('#corpus-file-list');
  if (list) list.innerHTML = renderFileRows(state.corpusFiles, 'corpus');
}

function updateTrainingFlowHint() {
  const goal = $('#tj-goal')?.value || 'translator';
  const hint = $('#training-flow-hint');
  const flow = $('#tj-flow');
  if (!hint || !flow) return;
  if (goal === 'translator') {
    flow.value = 'two_stage';
    hint.innerHTML = '<span class="chip info">翻译家风格</span> 优先使用译作；林纾模式强制两阶段，并构造“合成普通中文→真实林译”样本对。';
  } else if (goal === 'original') {
    hint.innerHTML = '<span class="chip info">原创写作风格</span> 优先使用同文类原创作品；可选择中文直接迁移，或在外文文献任务中使用两阶段。';
  } else {
    hint.innerHTML = '<span class="chip warn">综合人物风格</span> 原创、译作、书信/日记必须分库分标签；请在语料报告中确认主训文体，避免混成单一风格。';
  }
}

function trainingPayloadBase() {
  let workMetadata = {};
  try {
    workMetadata = JSON.parse($('#tj-workmeta')?.value.trim() || '{}');
  } catch (error) {
    toast('时期/文类映射不是合法 JSON，已暂时按空映射处理', true);
  }
  return {
    writer_name: $('#tj-writer').value.trim(),
    goal_type: $('#tj-goal').value,
    flow_choice: $('#tj-flow').value,
    split_ratios: {
      train: Number($('#tj-train').value || 0.7),
      val: Number($('#tj-val').value || 0.15),
      test: Number($('#tj-test').value || 0.15),
    },
    pair_chunk_chars: Number($('#tj-chunk').value || 900),
    validation_case_limit: Number($('#tj-vallimit').value || 12),
    final_case_limit: Number($('#tj-finallimit').value || 30),
    include_auxiliary: $('#tj-aux').checked,
    allow_local_normalizer: $('#tj-localnorm').checked,
    allow_local_only_training: $('#tj-localrules').checked,
    work_metadata: workMetadata,
  };
}

async function estimateTraining() {
  if (!state.selectedCorpus.size) return toast('请先在语料清单中勾选文件', true);
  const base = trainingPayloadBase();
  try {
    const result = await api('POST', '/api/training/estimate', {
      file_ids: Array.from(state.selectedCorpus),
      scopes: state.corpusScopes,
      config: base,
    });
    $('#training-estimate').innerHTML = `<div class="card" style="background:#fbf7ed">
      <b>${result.included_chars}</b> 有效字 / ${result.included_segments} 段 / ${result.works.length} 部作品；
      预计 ${result.estimated_chunks} 个转写块，约 <b>${result.estimated_calls.total}</b> 次 API 调用
      （转写 ${result.estimated_calls.transcription}、规则批次 ${result.estimated_calls.rule_extraction_batches}、验证 ${result.estimated_calls.validation}、最终测试 ${result.estimated_calls.final_test}）。
      <br>Token 估算：输入 ${result.estimated_tokens.input_low}–${result.estimated_tokens.input_high}，输出 ${result.estimated_tokens.output_low}–${result.estimated_tokens.output_high}。
      ${result.estimated_cost ? `<br>估算费用：${result.estimated_cost.low}–${result.estimated_cost.high} ${esc(result.estimated_cost.currency || '')}` : ''}
      <ul>${result.warnings.map(w => `<li>${esc(w)}</li>`).join('')}</ul></div>`;
  } catch (error) { toast(error.message, true); }
}

async function createTrainingJob() {
  const base = trainingPayloadBase();
  if (!base.writer_name) return toast('请填写作家/风格名称', true);
  if (!state.selectedCorpus.size) return toast('请勾选至少一个训练语料文件', true);
  try {
    const job = await api('POST', '/api/training/jobs', { ...base, file_ids: Array.from(state.selectedCorpus), scopes: state.corpusScopes });
    state.currentTrainingId = job.id;
    state.trainingSubtab = 'overview';
    toast('训练任务已创建；请在详情中启动流水线');
    await renderTraining();
    openTraining(job.id);
  } catch (error) { toast(error.message, true); }
}

function renderTrainingJobs(jobs) {
  if (!jobs.length) return emptyState('暂无语料训练任务', '请先在上方语料清单中勾选作家文本，填写作家名称后点击“创建训练任务”。');
  return `<div class="scroll"><table class="table"><thead><tr><th>任务</th><th>作家</th><th>目标 / 流程</th><th>状态</th><th>流水线进度</th><th>当前包版本</th><th>操作</th></tr></thead><tbody>
    ${jobs.map(job => `<tr class="${state.currentTrainingId === job.id ? 'row-selected' : ''}"><td><div class="name">${esc(job.name)}</div><div class="small muted mono">${esc(job.id.slice(0, 16))}</div></td><td><b>${esc(job.writer_name)}</b><br><span class="small muted mono">${esc(job.writer_key)}</span></td><td>${esc(humanLabel(job.goal_type))}<br><span class="small muted">${esc(humanLabel(job.flow_type))}</span></td><td>${statusChip(job.status)}</td><td style="min-width:130px"><div class="progress"><i style="width:${Math.round((job.progress || 0) * 100)}%"></i></div><div class="small muted">${Math.round((job.progress || 0) * 100)}%</div></td><td>${esc(job.current_pack_version || '—')}</td><td><button class="muted-button" onclick="openTraining('${job.id}')">打开工作台</button></td></tr>`).join('')}
  </tbody></table></div>`;
}

const TRAINING_SUBTABS = [
  ['overview', '步骤/日志'], ['data', '隔离与数据'], ['stats', '文体统计'], ['pairs', '伪平行样本'],
  ['rules', '规则卡片'], ['exemplars', '样例索引'], ['evaluation', '验证/测试'], ['artifacts', '产物文件'],
];

let currentTrainingJobCache = null;

async function openTraining(jobId, silent = false) {
  state.currentTrainingId = jobId;
  try {
    const job = await api('GET', `/api/training/jobs/${jobId}`);
    if (state.currentTrainingId !== jobId) return;
    currentTrainingJobCache = job;
    state.trainingSignature = [job.status, job.stage, job.progress, ...(job.steps || []).map(s => s.status + s.progress)].join('|');
    const prevLogTop = silent ? ($('#training-logs')?.scrollTop || 0) : 0;
    renderTrainingShell(job);
    renderTrainingSubtab(job);
    const logs = await api('GET', `/api/training/jobs/${jobId}/logs?limit=120`);
    const logBox = $('#training-logs');
    if (logBox) {
      logBox.textContent = logs.logs.map(l => `[${l.created_at}] ${l.level.toUpperCase()} ${l.message}`).join('\n');
      if (silent && prevLogTop) logBox.scrollTop = prevLogTop;
    }
    if (!silent) {
      const jobList = $('#training-job-list');
      if (jobList && state.trainingJobs?.length) jobList.innerHTML = renderTrainingJobs(state.trainingJobs);
      animateReveal($('#training-detail'), 12, 0, 280);
      $('#training-detail')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  } catch (error) { if (!silent) toast(error.message, true); }
}

function renderTrainingShell(job) {
  const steps = (job.steps || []).map(step => `<div class="step ${esc(step.status)}">
    <div class="num">${step.step_order}</div>
    <div><b>${esc(step.label)}</b><div class="small muted">${esc(step.status)} · 尝试 ${step.attempts} · ${esc(step.error || '')}</div>
      ${step.status === 'running' ? `<div class="progress" style="margin-top:5px"><i style="width:${Math.round((step.progress || 0) * 100)}%"></i></div>` : ''}
    </div><div class="small muted">${esc((step.finished_at || step.started_at || '').replace('T', ' ').slice(0, 19))}</div>
  </div>`).join('');
  $('#training-detail').innerHTML = `<div class="card" style="margin-top:16px">
    <div class="row"><h2 style="margin:0">${esc(job.name)}</h2>${statusChip(job.status)}<span class="chip info">${esc(job.writer_name)} / ${esc(job.writer_key)}</span><span class="spacer"></span>
      <button onclick="openTraining('${job.id}')">刷新</button>
      ${['draft', 'failed', 'waiting_config', 'cancelled'].includes(job.status) ? `<button class="primary" onclick="startTraining('${job.id}')">${job.status === 'draft' ? '启动流水线' : '恢复/重试'}</button>` : ''}
      ${['running'].includes(job.status) ? `<button class="danger" onclick="cancelTraining('${job.id}')">取消</button>` : ''}
      ${job.status === 'awaiting_confirmation' && !job.test_locked ? `<button class="primary" onclick="freezeFinalModal('${job.id}')">冻结候选并运行最终测试</button>` : ''}
      ${job.test_locked && job.status === 'awaiting_confirmation' ? `<button class="primary" onclick="publishTraining('${job.id}')">确认并发布风格包</button>` : ''}
      ${job.status === 'awaiting_confirmation' ? `<button onclick="calibrateModal('${job.id}',${job.test_locked ? 'true' : 'false'})">根据验证反馈校准</button>` : ''}
    </div>
    <p class="muted">当前阶段：${esc(job.stage || '—')}；风格包：${esc(job.current_pack_version || '尚未生成')}；最终测试锁定：${job.test_locked ? '是' : '否'}${job.test_used_for_tuning ? '；<b class="danger-text">测试集曾被用于调参，不能再声称未见数据成绩</b>' : ''}</p>
    ${job.error ? `<div class="chip bad">${esc(job.error)}</div>` : ''}
    <div class="progress" style="margin:10px 0"><i style="width:${Math.round((job.progress || 0) * 100)}%"></i></div>
    ${steps ? `<details open style="margin:12px 0"><summary class="muted"><b>流水线步骤（${(job.steps || []).filter(s => s.status === 'completed').length}/${(job.steps || []).length} 已完成）</b></summary><div class="steps" style="margin-top:8px">${steps}</div></details>` : ''}
    <div class="tabs-sub">${TRAINING_SUBTABS.map(([key, label]) => `<button data-subtab="${key}" class="${state.trainingSubtab === key ? 'active' : ''}" onclick="setTrainingSubtab('${key}','${job.id}')">${label}</button>`).join('')}</div>
    <div id="training-subcontent"><p class="muted">加载中…</p></div>
    <h4>任务日志</h4><div id="training-logs" class="logbox">加载中…</div>
  </div>`;
}

async function setTrainingSubtab(key, jobId) {
  const prevIdx = TRAINING_SUBTABS.findIndex(([k]) => k === state.trainingSubtab);
  const nextIdx = TRAINING_SUBTABS.findIndex(([k]) => k === key);
  const subDir = prevIdx === nextIdx ? 0 : (nextIdx > prevIdx ? 1 : -1);
  state.trainingSubtab = key;
  if (currentTrainingJobCache && currentTrainingJobCache.id === jobId && $('#training-subcontent')) {
    $$('#training-detail .tabs-sub button[data-subtab]').forEach(btn => {
      btn.classList.toggle('active', btn.dataset.subtab === key);
    });
    await renderTrainingSubtab(currentTrainingJobCache);
    animateReveal($('#training-subcontent'), 6, subDir * 12, 230);
    return;
  }
  await openTraining(jobId, true);
}

async function startTraining(jobId) {
  try {
    await api('POST', `/api/training/jobs/${jobId}/start`);
    toast('训练流水线已在后台开始');
    setTimeout(() => openTraining(jobId), 1200);
  } catch (error) { toast(error.message, true); }
}
async function cancelTraining(jobId) {
  try {
    await api('POST', `/api/training/jobs/${jobId}/cancel`);
    toast('已请求取消；已完成步骤和产物会保留');
  } catch (error) { toast(error.message, true); }
}

function freezeFinalModal(jobId) {
  modal(`<h3>冻结候选并运行最终测试</h3>
    <p class="muted">最终测试集此前不得进入规则、索引、样例或参数调整。冻结后将对测试集只运行一次完整基线对照；若之后再根据测试结果改规则，同一成绩不能称为泛化结果。</p>
    <label>案例上限（大规模语料可限量并在报告中披露覆盖范围）</label><input id="final-limit" type="number" value="30" min="1">
    <div class="row" style="margin-top:12px"><button class="primary" onclick="freezeFinal('${jobId}')">确认冻结并运行</button></div>`);
}
async function freezeFinal(jobId) {
  const case_limit = Number($('#final-limit').value || 30);
  try {
    closeModal();
    await api('POST', `/api/training/jobs/${jobId}/freeze-final`, { case_limit });
    toast('最终测试已在后台开始');
    setTimeout(() => openTraining(jobId), 2000);
  } catch (error) { toast(error.message, true); }
}
async function publishTraining(jobId) {
  if (!window.confirm('确认发布包含验证与最终测试报告的 1.0.0 风格包？发布后翻译页可选择该版本。')) return;
  try {
    const pack = await api('POST', `/api/training/jobs/${jobId}/publish`, { confirm: true });
    toast(`已发布 ${pack.writer_name} ${pack.version}`);
    await renderTraining();
  } catch (error) { toast(error.message, true); }
}
function calibrateModal(jobId, locked) {
  modal(`<h3>根据验证集失败案例校准</h3>
    <label>人工反馈（会与规则编辑一起保存）</label><textarea id="cal-feedback" placeholder="例如：对话规则优先于叙述规则；减少四字堆叠；称谓保持“某先生”..."></textarea>
    ${locked ? '<label class="row"><input id="cal-ack" type="checkbox" style="width:auto"> 我已知悉最终测试已运行；本次修改后同一测试集被复用，需新独立测试集或标注评估局限。</label>' : ''}
    <div class="row" style="margin-top:12px"><button class="primary" onclick="submitCalibration('${jobId}',${locked})">保存并重新生成候选/验证</button></div>`);
}
async function submitCalibration(jobId, locked) {
  try {
    await api('POST', `/api/training/jobs/${jobId}/calibrate`, {
      feedback: { note: $('#cal-feedback').value },
      acknowledge_test_reuse: locked ? $('#cal-ack')?.checked : false,
      start: true,
    });
    closeModal(); toast('已创建新的校准轮次');
    setTimeout(() => openTraining(jobId), 1500);
  } catch (error) { toast(error.message, true); }
}

async function getArtifact(jobId, filename) {
  const data = await api('GET', `/api/training/jobs/${jobId}/artifacts`);
  const artifact = data.artifacts.find(a => a.label === filename || a.path.endsWith(`/${filename}`) || a.path.endsWith(filename));
  if (!artifact) return null;
  return api('GET', `/api/training/artifacts/${artifact.id}/content`);
}

async function renderTrainingSubtab(job) {
  const container = $('#training-subcontent');
  if (!container) return;
  const jobId = job.id;
  const key = state.trainingSubtab;
  try {
    if (key === 'overview') {
      const counts = job.counts || {};
      container.innerHTML = `<div class="grid cols-4">${Object.entries(counts).slice(0, 16).map(([k, v]) => `<div class="card"><div class="small muted">${esc(k)}</div><b>${esc(typeof v === 'object' ? JSON.stringify(v) : v)}</b></div>`).join('')}</div>
      <p class="muted">完整步骤状态见上方；日志在底部。规则、样本和报告均可在对应子页查看并回溯出处。</p>`;
    } else if (key === 'data') {
      const [unitsData, filesData, leakage, corpus] = await Promise.all([
        api('GET', `/api/training/jobs/${jobId}/units`),
        api('GET', `/api/training/jobs/${jobId}/files`),
        getArtifact(jobId, 'leakage-report.json'),
        getArtifact(jobId, 'corpus-report.json'),
      ]);
      const units = unitsData.units || [];
      const corpusFiles = corpus?.files || [];
      container.innerHTML = `
        <div class="card"><h4>语料报告</h4>
          <div class="grid cols-4">
            <div><span class="muted">总字数</span><br><b>${corpus?.total_chars ?? '—'}</b></div>
            <div><span class="muted">有效字数</span><br><b>${corpus?.valid_chars ?? '—'}</b></div>
            <div><span class="muted">作品数</span><br><b>${corpus?.work_count ?? '—'}</b></div>
            <div><span class="muted">排除段落</span><br><b>${corpus?.excluded_segment_count ?? '—'}</b></div>
          </div>
          <p class="muted">OCR 异常比例 ${corpus?.ocr_anomaly_ratio ?? '—'}；元数据缺失 ${corpus?.metadata_missing_segments ?? '—'} 段；重复指纹 ${corpus?.duplicate_fingerprint_segments ?? '—'} 段。</p>
          <ul class="small muted">${(corpus?.contamination_risks || []).map(x => `<li>${esc(x)}</li>`).join('')}</ul>
          <div class="scroll" style="max-height:260px"><table class="table"><thead><tr><th>文件</th><th>类型/页</th><th>范围段落</th><th>有效字</th><th>状态</th></tr></thead><tbody>
          ${corpusFiles.map(f => `<tr><td>${esc(f.original_name)}</td><td>${esc(f.detected_type)} / ${f.page_count}</td><td>${f.segments_in_scope}</td><td>${f.included_chars}</td><td>${statusChip(f.status)} ${f.error ? `<span class="danger-text small">${esc(f.error.slice(0,160))}</span>` : ''}</td></tr>`).join('')}
          </tbody></table></div>
          <details><summary>排除内容与理由（前 200 条）</summary><div class="scroll" style="max-height:260px"><table class="table"><tbody>${(corpus?.excluded_items || []).map(i => `<tr><td>${esc(i.work_title)}</td><td>${esc(i.chapter)}</td><td>${i.page_start}</td><td>${esc(i.content_class)}</td><td>${esc(i.exclude_reason)}</td></tr>`).join('')}</tbody></table></div></details>
        </div>
        <div class="card"><h4>泄漏检查</h4><pre class="textbox">${esc(pretty(leakage || { note: '尚未生成；请先运行到数据隔离步骤。' }))}</pre></div>
        <h4>作品/章节划分（${units.length} 个单元）</h4>
        <div class="scroll"><table class="table"><thead><tr><th>集别</th><th>类型</th><th>作品</th><th>章节/页</th><th>字数</th><th>指纹</th><th>理由/限制</th></tr></thead><tbody>
        ${units.map(u => `<tr><td>${statusChip(u.split)}</td><td>${esc(u.unit_type)}</td><td>${esc(u.work_title)}</td><td>${esc(u.chapter || '')}<br><span class="small muted">${pageLabel(u.page_start, u.page_end)}</span></td><td>${u.char_count}</td><td class="small">${esc((u.fingerprint || '').slice(0, 12))}</td><td class="small muted">${esc(u.assignment_reason)} ${esc(u.limitation)}</td></tr>`).join('')}
        </tbody></table></div>
        <h4>输入文件与范围</h4><div class="scroll"><table class="table"><tbody>${(filesData.files || []).map(f => `<tr><td>${esc(f.original_name)}</td><td>${esc(f.sha256.slice(0, 12))}</td><td>${esc(pretty(f.scope))}</td></tr>`).join('')}</tbody></table></div>`;
    } else if (key === 'stats') {
      const stats = await getArtifact(jobId, 'style-statistics.json');
      if (!stats) { container.innerHTML = '<p class="muted">统计尚未生成。</p>'; return; }
      const c = stats.confidence || {};
      container.innerHTML = `<div class="grid cols-3">
        <div class="card"><b>有效段落</b><br>${stats.segment_count}<span class="muted"> / ${stats.cjk_char_count} 中文字</span></div>
        <div class="card"><b>句长中位数</b><br>${stats.sentence_length?.median ?? '—'}<span class="muted">（均值 ${stats.sentence_length?.mean ?? '—'}）</span></div>
        <div class="card"><b>置信度</b><br>${esc(c.label || '—')}<div class="small muted">${(c.warnings || []).map(esc).join('<br>')}</div></div>
      </div>
      <h4>场景分布</h4><div>${Object.entries(stats.scene_distribution || {}).map(([k, v]) => `<span class="chip info">${esc(k)} ${v}</span>`).join('')}</div>
      <h4>作品分布</h4><div>${Object.entries(stats.work_distribution || {}).map(([k, v]) => `<span class="chip">${esc(k)} ${v}</span>`).join('')}</div>
      <h4>完整可复跑统计（含例句出处）</h4><pre class="textbox" style="max-height:520px">${esc(pretty(stats))}</pre>`;
    } else if (key === 'pairs') {
      const data = await api('GET', `/api/training/jobs/${jobId}/pairs?limit=300`);
      state.pairsCache = data.pairs || [];
      renderPaginatedList(container, 'pairs', state.pairsCache, pairCard, '共 {total} 对伪平行样本；输入为合成普通中文（非历史原文），目标为真实作家文本。', p => `${p.work_title || ''} ${p.chapter || ''} ${p.modern_text || ''} ${p.target_text || ''}`);
    } else if (key === 'rules') {
      const data = await api('GET', `/api/training/jobs/${jobId}/rules`);
      state.rulesCache = data.rules || [];
      renderPaginatedList(container, 'rules', state.rulesCache, ruleCard, '共 {total} 条规则与假设；孤立案例和未核验规则默认不进入核心提示词。', r => `${r.rule_code || ''} ${r.name || ''} ${r.trigger_scene || ''} ${r.action || ''} ${r.positive_example || ''} ${r.source_work || ''}`);
    } else if (key === 'exemplars') {
      const data = await api('GET', `/api/training/jobs/${jobId}/exemplars?limit=300`);
      state.exemplarsCache = data.exemplars || [];
      renderPaginatedList(container, 'exemplars', state.exemplarsCache, exemplarCard, '仅来自训练集，共 {total} 条可检索样例。', x => `${x.work_title || ''} ${x.chapter || ''} ${(x.scene_tags || []).join(' ')} ${x.modern_text || ''} ${x.target_text || ''}`);
    } else if (key === 'evaluation') {
      const [data, packsData] = await Promise.all([
        api('GET', `/api/evaluations?job_id=${jobId}`),
        api('GET', '/api/packs'),
      ]);
      state.evalRuns = data.runs;
      const versions = packsData.packs.filter(p => p.job_id === jobId);
      const versionCard = `<div class="card"><h4>风格包版本与报告</h4><div class="scroll"><table class="table"><thead><tr><th>版本</th><th>状态</th><th>组件哈希</th><th>评估</th><th>时间</th></tr></thead><tbody>
        ${versions.map(p => `<tr><td>${esc(p.version)}</td><td>${statusChip(p.status)}</td><td class="small">${esc((p.component_hash || '').slice(0, 16))}</td><td class="small">${p.manifest?.evaluation?.has_final_test ? '最终测试 ✓' : p.manifest?.evaluation?.has_validation ? '验证 ✓' : '未评估'}</td><td class="small">${esc((p.created_at || '').replace('T', ' ').slice(0, 19))}</td></tr>`).join('')}
      </tbody></table></div></div>`;
      container.innerHTML = versionCard + (data.runs.length ? data.runs.map(runSummaryCard).join('') : '<p class="muted">验证/最终测试尚未运行。</p>');
    } else if (key === 'artifacts') {
      const data = await api('GET', `/api/training/jobs/${jobId}/artifacts`);
      container.innerHTML = `<div class="scroll"><table class="table"><thead><tr><th>文件</th><th>步骤</th><th>时间</th><th></th></tr></thead><tbody>
        ${data.artifacts.map(a => `<tr><td>${esc(a.label)}</td><td>${esc(a.step_key)}</td><td class="small">${esc((a.created_at || '').replace('T', ' '))}</td><td><button class="muted-button" onclick="viewArtifact('${a.id}')">查看</button> · <a class="muted-button" href="/api/training/artifacts/${a.id}/download" target="_blank">下载</a></td></tr>`).join('')}
      </tbody></table></div>`;
    }
  } catch (error) {
    container.innerHTML = `<div class="chip bad">加载失败：${esc(error.message)}</div>`;
  }
}

const listPageState = {
  pairs: { limit: 24, query: '' },
  rules: { limit: 24, query: '' },
  exemplars: { limit: 24, query: '' },
};
const listRenderRegistry = {};

function renderPaginatedList(container, listKey, items, renderItem, summaryTpl, searchTextFn) {
  const st = listPageState[listKey] || (listPageState[listKey] = { limit: 24, query: '' });
  container.innerHTML = `
    <div class="filter-bar">
      <span class="muted" id="list-summary-${listKey}"></span>
      <span class="spacer"></span>
      <input type="search" placeholder="输入作品 / 规则 / 原文关键词筛选…" value="${esc(st.query)}" oninput="updateListFilter('${listKey}', this.value)">
    </div>
    <div id="list-body-${listKey}"></div>
    <div id="list-more-${listKey}" style="text-align:center;margin-top:14px"></div>`;
  listRenderRegistry[listKey] = () => {
    const q = (st.query || '').trim().toLowerCase();
    const filtered = q ? items.filter(it => searchTextFn(it).toLowerCase().includes(q)) : items;
    const shown = filtered.slice(0, st.limit);
    const remaining = filtered.length - shown.length;
    const summaryEl = document.getElementById(`list-summary-${listKey}`);
    const bodyEl = document.getElementById(`list-body-${listKey}`);
    const moreEl = document.getElementById(`list-more-${listKey}`);
    if (summaryEl) summaryEl.textContent = summaryTpl.replace('{total}', items.length) + (q ? `（筛选匹配 ${filtered.length} 条）` : '');
    if (bodyEl) bodyEl.innerHTML = shown.length ? shown.map(renderItem).join('') : emptyState('没有匹配的条目', '可尝试调整筛选关键词，或等待对应训练步骤生成结果。');
    if (moreEl) moreEl.innerHTML = remaining > 0 ? `<button onclick="loadMoreList('${listKey}')">展开更多（剩余 ${remaining} 条）</button>` : '';
  };
  listRenderRegistry[listKey]();
}

function updateListFilter(listKey, query) {
  listPageState[listKey].query = query;
  listPageState[listKey].limit = 24;
  listRenderRegistry[listKey]?.();
}

function loadMoreList(listKey) {
  listPageState[listKey].limit += 30;
  listRenderRegistry[listKey]?.();
}

function pairCard(pair) {
  const issues = pair.qc_issues || [];
  return `<div class="rule-card">
    <div class="row"><b>${esc(pair.work_title || '')}</b><span class="chip">${esc(pair.chapter || '')}</span><span class="chip">${pageLabel(pair.page_start, pair.page_end)}</span>${statusChip(pair.qc_status)}<span class="spacer"></span><span class="small muted">${esc(pair.model_name || pair.method)}</span></div>
    <div class="compare"><div><h4>合成普通中文输入</h4><div class="textbox">${esc(pair.modern_text)}</div></div>
    <div><h4>真实作家目标文本</h4><div class="textbox">${esc(pair.target_text)}</div></div></div>
    ${issues.length ? `<div class="chip warn" style="margin-top:8px">${issues.map(esc).join('；')}</div>` : ''}
    <div class="small muted" style="margin-top:6px">来源 segment=${esc(pair.target_segment_id)}；转写模型用途已记录；该输入不是历史原文。</div>
  </div>`;
}

function ruleCard(rule) {
  const counter = Array.isArray(rule.counter_examples) ? rule.counter_examples : [];
  return `<div class="rule-card ${esc(rule.status)}">
    <div class="row"><h4>${esc(rule.rule_code)} · ${esc(rule.name)}</h4><span class="spacer"></span>${statusChip(rule.status)}<span class="chip info">${esc(rule.evidence_level)}</span><span class="chip">置信 ${esc(rule.confidence)}</span></div>
    <div class="kv">
      <b>触发场景</b><span>${esc(rule.trigger_scene)}；${esc(rule.input_features)}</span>
      <b>转换动作</b><span>${esc(rule.action)}</span>
      <b>普通中文例</b><span class="textbox">${esc(rule.modern_example)}</span>
      <b>作家原例</b><span class="textbox">${esc(rule.positive_example)}</span>
      <b>出处</b><span>${esc(rule.source_work)} / ${esc(rule.source_chapter)} / 第 ${esc(rule.source_page || '?')} 页 / <code>${esc(rule.source_segment_id)}</code></span>
      <b>支持范围</b><span>${rule.support_count} 个样本对，${rule.distinct_works} 部作品；${esc(rule.period_scope)} / ${esc(rule.genre_scope)}</span>
      <b>不适用条件</b><span>${esc(rule.exclusions)}</span>
      <b>反例</b><span>${counter.length ? esc(JSON.stringify(counter, null, 2)).slice(0, 1600) : '—'}</span>
      <b>提取方式</b><span>${esc(rule.extraction_method)}</span>
    </div>
    <div class="row" style="margin-top:8px"><button class="muted-button" onclick="editRuleModal('${rule.id}')">人工编辑/降级</button></div>
  </div>`;
}

function exemplarCard(item) {
  return `<div class="rule-card"><div class="row"><b>${esc(item.work_title)}</b><span class="chip">${esc(item.chapter)}</span><span class="chip">${pageLabel(item.page_start, item.page_end)}</span><span class="chip info">${esc((item.scene_tags || []).join('/'))}</span></div>
  <div class="compare"><div><h4>普通中文</h4><div class="textbox">${esc((item.modern_text || '').slice(0, 900))}</div></div><div><h4>真实样例</h4><div class="textbox">${esc((item.target_text || '').slice(0, 900))}</div></div></div></div>`;
}

function runSummaryCard(run) {
  const summary = run.summary || {};
  return `<div class="rule-card"><div class="row"><h4>${esc(run.kind)} / ${esc(run.split)}</h4>${statusChip(run.status)}<span class="spacer"></span><button class="muted-button" onclick="openEvaluationRun('${run.id}')">查看案例</button><button class="muted-button" onclick="createBlindFromRun('${run.id}')">创建盲评</button></div>
  <pre class="textbox">${esc(pretty(summary))}</pre></div>`;
}

async function viewArtifact(artifactId) {
  try {
    const data = await api('GET', `/api/training/artifacts/${artifactId}/content`);
    modal(`<h3>产物预览</h3><pre class="textbox" style="max-height:65vh">${esc(typeof data === 'string' ? data : pretty(data.content || data))}</pre>`);
  } catch (error) { toast(error.message, true); }
}

function editRuleModal(ruleId) {
  const rule = (state.rulesCache || []).find(r => r.id === ruleId);
  if (!rule) return;
  modal(`<h3>${esc(rule.rule_code)} 人工校准</h3>
    <label>名称</label><input id="er-name" value="${esc(rule.name)}">
    <label>状态</label><select id="er-status">${['candidate', 'verified', 'low_confidence', 'unverified', 'disabled'].map(s => `<option value="${s}" ${rule.status === s ? 'selected' : ''}>${s}</option>`).join('')}</select>
    <label>置信度 0-1</label><input id="er-confidence" type="number" step="0.05" min="0" max="1" value="${esc(rule.confidence)}">
    <label>触发特征</label><textarea id="er-input">${esc(rule.input_features)}</textarea>
    <label>转换动作</label><textarea id="er-action">${esc(rule.action)}</textarea>
    <label>不适用条件</label><textarea id="er-exclusions">${esc(rule.exclusions)}</textarea>
    <div class="row" style="margin-top:12px"><button class="primary" onclick="submitRuleEdit('${ruleId}')">保存规则修订</button></div>`);
}

async function submitRuleEdit(ruleId) {
  try {
    await api('PATCH', `/api/training/rules/${ruleId}`, {
      name: $('#er-name').value, status: $('#er-status').value, confidence: Number($('#er-confidence').value),
      input_features: $('#er-input').value, action: $('#er-action').value, exclusions: $('#er-exclusions').value,
    });
    closeModal(); toast('规则已更新；校准后请生成新的包版本');
    if (state.currentTrainingId) openTraining(state.currentTrainingId, true);
  } catch (error) { toast(error.message, true); }
}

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
  const publishedShelf = filtered.filter(p => p.status === 'published');
  $('#tab-packs').innerHTML = `
    <div class="grid cols-2">
      <div class="card card-teal-top"><h3>导入外部风格包</h3><p class="muted">导入其他实例导出的 .zip 归档。系统自动校验 manifest、组件哈希并扫描密钥特征；每位作家保持独立证据库，绝不串用他作家规则。</p>
        <label class="upload-zone" style="min-height:112px;padding:18px"><input id="pack-import" type="file" accept=".zip" /><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" style="color:var(--accent2)"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg><strong>点击选择 .zip 风格包归档</strong></label></div>
      <div class="card card-accent-top"><h3>藏书楼筛选与版本检索</h3>
        <p class="muted">完整收录候选构建、验证校准、终测锁定、正式发布、历史归档与外部导入版本。缺少终测报告的版本会被系统拦截直接发布。</p>
        <div class="pack-filters">
          <select id="pack-filter-writer" onchange="updatePackFilter('writer', this.value)">
            <option value="">全部作家（${writers.length}）</option>
            ${writers.map(w => `<option value="${esc(w)}" ${packFilterState.writer === w ? 'selected' : ''}>${esc(w)}</option>`).join('')}
          </select>
          <select id="pack-filter-status" onchange="updatePackFilter('status', this.value)">
            <option value="">全部状态（${statuses.length}）</option>
            ${statuses.map(s => `<option value="${esc(s)}" ${packFilterState.status === s ? 'selected' : ''}>${esc(humanLabel(s))}</option>`).join('')}
          </select>
          <button onclick="refreshPacks()">刷新</button>
        </div>
      </div>
    </div>
    ${publishedShelf.length ? `<div class="card" style="margin-top:16px">
      <div class="row"><h3 style="margin:0">已发布名家典藏架（${publishedShelf.length}）</h3><span class="small muted">可直接投入两阶段文献翻译工作台使用</span></div>
      <div class="bookshelf-grid">${publishedShelf.map(p => renderBookCard(p)).join('')}</div>
    </div>` : ''}
    <div class="card" style="margin-top:16px">
      <h3>全部版本谱系总表（${filtered.length}/${state.packs.length}）</h3>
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
  closeModal(true);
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
    const pack = await api('GET', `/api/packs/${packId}`);
    const researchData = await api('GET', `/api/research?writer_key=${encodeURIComponent(pack.writer_key || '')}&generation_mode=faithful_translation`).catch(() => null);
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
            <div class="small muted">${esc(r.source?.researcher || '')}${esc(r.source?.article || '')}${esc(r.source?.article_section || '')} · 行 ${esc((r.evidence_quotes?.[0]?.line_start) ?? r.source?.source_line_range?.[0] ?? '?')}</div>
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
        ${packId ? `<button onclick="showPack('${packId}')">返回包详情</button>` : ''}</div>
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
          <div class="row"><b>案例 ${esc(c.case_index)}</b><span class="chip">${esc(c.split || '')}</span>${noop ? '<span class="chip bad">pack 输出与输入同形/空转风险</span>' : ''}<span class="small muted">${esc(typeof c.source_locator === 'object' ? JSON.stringify(c.source_locator) : (c.source_locator || ''))}</span></div>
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
      <div class="row"><h3 style="margin:0">${esc(path)}</h3><span class="spacer"></span>${returnPackId ? `<button onclick="showPack('${returnPackId}')">返回包详情</button>` : ''}</div>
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

async function renderEvaluation() {
  const [runs, sessions] = await Promise.all([api('GET', '/api/evaluations?limit=100'), api('GET', '/api/blind-sessions')]);
  state.evalRuns = runs.runs;
  $('#tab-evaluation').innerHTML = `
    <div class="grid cols-2">
      <div class="card"><h3>基线对照、最终测试与失败案例</h3><p class="muted">自动指标仅作辅助；系统不会因生成模型自评而直接宣布通过。请使用右侧盲评隐藏 A/B/C/D 对应的系统标签，并保留人工评分。</p>
        <div class="scroll" style="max-height:430px"><table class="table"><thead><tr><th>类型</th><th>集别</th><th>状态</th><th>摘要</th><th></th></tr></thead><tbody>
        ${runs.runs.map(r => `<tr><td>${esc(r.kind)}</td><td>${esc(r.split)}</td><td>${statusChip(r.status)}</td><td class="small">案例 ${r.summary?.case_count ?? '—'}；失败 ${r.summary?.failure_case_count ?? '—'}</td><td><button class="muted-button" onclick="openEvaluationRun('${r.id}')">查看</button></td></tr>`).join('')}
        </tbody></table></div>
      </div>
      <div class="card"><h3>人工盲评会话</h3><div class="scroll" style="max-height:430px"><table class="table"><thead><tr><th>标题</th><th>状态</th><th>评分</th><th></th></tr></thead><tbody>
        ${sessions.sessions.map(s => `<tr><td>${esc(s.title)}</td><td>${statusChip(s.status)}</td><td>${s.review_count}</td><td><button class="muted-button" onclick="openBlindSession('${s.id}')">${s.status === 'revealed' ? '查看结果' : '开始盲评'}</button></td></tr>`).join('')}
        </tbody></table></div>
      </div>
    </div>
    <div id="eval-detail"></div>`;
  if (state.currentRunId) openEvaluationRun(state.currentRunId, true);
  if (state.blindSessionId) openBlindSession(state.blindSessionId, true);
}

async function openEvaluationRun(runId, silent = false) {
  state.currentRunId = runId;
  try {
    const run = await api('GET', `/api/evaluations/${runId}`);
    const summary = run.summary || {};
    $('#eval-detail').innerHTML = `<div class="card" style="margin-top:16px">
      <div class="row"><h3>${esc(run.kind)} / ${esc(run.split)}</h3>${statusChip(run.status)}<span class="spacer"></span>
      <button class="primary" onclick="createBlindFromRun('${run.id}')">创建随机盲评</button></div>
      <pre class="textbox" style="max-height:260px">${esc(pretty(summary))}</pre>
      ${(run.cases || []).map(renderEvalCase).join('')}
    </div>`;
    if (!silent) animateReveal($('#eval-detail'), 10, 0, 260);
  } catch (error) { if (!silent) toast(error.message, true); }
}

function renderEvalCase(testCase) {
  const outputs = testCase.outputs || [];
  return `<div class="rule-card"><b>案例 ${testCase.case_index}</b> <span class="muted">${esc(pretty(testCase.source_locator))}</span>
    <div class="compare"><div><h4>普通中文输入</h4><div class="textbox">${esc(testCase.input_text)}</div></div>
    <div><h4>真实封存参考</h4><div class="textbox">${esc(testCase.reference_text)}</div></div></div>
    <div class="compare three" style="margin-top:10px">${outputs.map(o => `<div><h4>${esc(o.arm)} <span class="small muted">${esc(o.model_name || '')}</span></h4><div class="textbox">${esc(o.text || o.error || '')}</div><pre class="small muted">${esc(pretty(o.metrics))}</pre>${(o.retrieved_rule_ids || []).length ? `<div class="small">规则：${o.retrieved_rule_ids.map(esc).join(', ')}</div>` : ''}</div>`).join('')}</div>
  </div>`;
}

async function createBlindFromRun(runId) {
  try {
    const session = await api('POST', `/api/evaluations/${runId}/blind-sessions`, { title: '人工盲评 ' + new Date().toLocaleString() });
    state.blindSessionId = session.id;
    toast('盲评会话已创建；标签已随机化');
    selectTab('evaluation');
    openBlindSession(session.id);
  } catch (error) { toast(error.message, true); }
}

async function openBlindSession(sessionId, silent = false) {
  state.blindSessionId = sessionId;
  try {
    const session = await api('GET', `/api/blind-sessions/${sessionId}`);
    const revealed = session.status === 'revealed';
    const dimensions = session.dimensions?.length ? session.dimensions : [{ key: 'overall', label: '综合', scale: '1-5' }];
    const html = `<div class="card" style="margin-top:16px"><div class="row"><h3>${esc(session.title)}</h3>${statusChip(session.status)}<span class="spacer"></span>
      ${!revealed ? `<button class="primary" onclick="revealBlind('${session.id}')">提交后揭盲</button>` : ''}</div>
      <p class="muted">${esc(session.blind_notice)}</p>
      ${session.cases.map((c, caseIndex) => `<div class="rule-card"><b>案例 ${c.case_index}</b><div class="textbox">${esc(c.input_text)}</div>
        ${revealed ? `<details><summary>真实参考译文</summary><div class="textbox">${esc(c.reference_text)}</div></details>` : ''}
        ${c.outputs.map(o => `<div class="blind-output"><h4>候选 ${esc(o.label)} ${revealed ? `<span class="chip info">${esc(o.arm)}</span>` : ''}</h4><div class="textbox">${esc(o.text)}</div>
          ${revealed ? `<pre class="small muted">${esc(pretty(o.metrics))}</pre>` : ''}
        </div>`).join('')}
        ${!revealed ? `<div class="score-grid">${dimensions.map(d => `<label>${esc(d.label)}（${esc(d.scale || '1-5')}）<input type="number" min="1" max="5" value="4" data-dim="${esc(d.key)}" data-case="${esc(c.case_id)}"></label>`).join('')}</div>
          <label>评语</label><input data-comment-case="${esc(c.case_id)}" placeholder="记录机械古雅、现代腔、增删、称谓漂移等问题">
          <div class="row" style="margin-top:8px"><button onclick="submitBlindReview('${session.id}','${c.case_id}',${dimensions.length})">提交本案例评分</button><span id="blind-saved-${c.case_id}" class="small ok-text"></span></div>` : ''}
      </div>`).join('')}
      ${revealed ? '<p class="ok-text">已揭盲：可对照 arm、模型、风格包与自动指标。</p>' : ''}
    </div>`;
    $('#eval-detail').innerHTML = html;
    if (!silent) animateReveal($('#eval-detail'), 10, 0, 260);
  } catch (error) { if (!silent) toast(error.message, true); }
}

async function submitBlindReview(sessionId, caseId, dimensionCount) {
  try {
    const scores = {};
    $$(`input[data-case="${caseId}"][data-dim]`).forEach(input => { scores[input.dataset.dim] = Number(input.value); });
    const comment = $(`input[data-comment-case="${caseId}"]`)?.value || '';
    await api('POST', `/api/blind-sessions/${sessionId}/reviews`, { case_id: caseId, reviewer_name: '本地评审', scores, comment });
    const target = $(`#blind-saved-${caseId}`);
    if (target) target.textContent = '已保存 ✓';
    toast('盲评分数已保存');
  } catch (error) { toast(error.message, true); }
}

async function revealBlind(sessionId) {
  if (!window.confirm('揭盲后不能继续以匿名状态评分。确认已完成本会话评审？')) return;
  try {
    await api('POST', `/api/blind-sessions/${sessionId}/reveal`);
    openBlindSession(sessionId);
  } catch (error) { toast(error.message, true); }
}

async function renderHistory() {
  const [history, calls] = await Promise.all([api('GET', '/api/history?limit=80'), api('GET', '/api/model-calls?limit=120')]);
  state.history = history;
  $('#tab-history').innerHTML = `
    <div class="card"><h3>任务历史</h3><div class="scroll"><table class="table"><thead><tr><th>类型</th><th>名称</th><th>作家</th><th>状态</th><th>进度</th><th>更新</th></tr></thead><tbody>
    ${history.jobs.map(j => `<tr><td>${esc(j.job_type)}</td><td>${esc(j.name)}</td><td>${esc(j.writer_name)}</td><td>${statusChip(j.status)}</td><td>${Math.round((j.progress || 0) * 100)}%</td><td class="small">${esc((j.updated_at || '').replace('T', ' '))}</td></tr>`).join('')}
    </tbody></table></div></div>
    <div class="card" style="margin-top:16px"><h3>模型调用日志（用途、模型、风格包、Token、错误；不含 API Key）</h3>
      <div class="scroll"><table class="table"><thead><tr><th>时间</th><th>用途/阶段</th><th>模型</th><th>任务</th><th>风格包</th><th>状态</th><th>Token</th><th></th></tr></thead><tbody>
      ${calls.calls.map(c => `<tr><td class="small">${esc((c.created_at || '').replace('T', ' ').slice(5, 19))}</td><td>${esc(c.purpose)}<br><span class="small muted">${esc(c.stage)}</span></td><td>${esc(c.model)}</td><td class="small">${esc(c.job_type)} ${esc((c.job_id || '').slice(0, 12))}</td><td class="small">${esc(c.pack_version || '')}</td><td>${statusChip(c.status)}</td><td class="small">${c.total_tokens || ''}</td><td><button class="muted-button" onclick="showCall('${c.id}')">详情</button></td></tr>`).join('')}
      </tbody></table></div>
      <h4>导出文件</h4>${(history.exports || []).map(e => `<a href="/api/exports/${e.id}/download"><span class="chip info">${esc(e.format)} · ${esc((e.path || '').split('/').pop())}</span></a>`).join('') || '<span class="muted">暂无导出</span>'}
    </div>`;
}

async function showCall(callId) {
  try {
    const call = await api('GET', `/api/model-calls/${callId}`);
    modal(`<h3>调用详情 ${esc(call.purpose)} / ${esc(call.stage)}</h3>
      <p class="muted">${esc(call.provider_name)} · ${esc(call.base_url)} · ${esc(call.model)} · ${call.latency_ms}ms · ${call.total_tokens} tokens</p>
      ${call.error ? `<pre class="textbox danger-text">${esc(call.error)}</pre>` : ''}
      <h4>请求（已脱敏，不含 Authorization 头）</h4><pre class="textbox" style="max-height:360px">${esc(pretty(call.request))}</pre>
      <h4>响应</h4><pre class="textbox" style="max-height:360px">${esc(call.response_text || '')}</pre>`);
  } catch (error) { toast(error.message, true); }
}

async function renderActiveTab() {
  switch (state.tab) {
    case 'overview': renderOverview(); break;
    case 'config': await renderConfig(); break;
    case 'translate': await renderTranslate(); break;
    case 'training': await renderTraining(); break;
    case 'packs': await renderPacks(); break;
    case 'evaluation': await renderEvaluation(); break;
    case 'history': await renderHistory(); break;
  }
}

async function pollActiveJobs() {
  try {
    if (state.tab === 'training' && state.currentTrainingId) {
      const job = await api('GET', `/api/training/jobs/${state.currentTrainingId}`);
      const signature = [job.status, job.stage, job.progress, ...(job.steps || []).map(s => s.status + s.progress)].join('|');
      if (signature !== state.trainingSignature) {
        state.trainingSignature = signature;
        await openTraining(state.currentTrainingId, true);
      }
    }
    if (state.tab === 'translate' && state.currentTranslationId) {
      const job = await api('GET', `/api/translations/jobs/${state.currentTranslationId}?include_chunks=true`);
      const signature = [job.status, job.stage, job.progress, (job.chunks || []).filter(c => c.status === 'completed').length].join('|');
      if (signature !== state.translationSignature) {
        state.translationSignature = signature;
        await openTranslation(state.currentTranslationId, true);
      }
    }
  } catch (error) { /* polling should not spam toasts */ }
}

/* ==========================================================================
   宣纸昼卷 / 玄墨夜读 主题切换 & Ctrl+K 速达指令面板
   ========================================================================== */
function applyTheme(theme) {
  const next = theme === 'dark' ? 'dark' : 'light';
  document.documentElement.setAttribute('data-theme', next);
  try { localStorage.setItem('qinnan_theme_v3', next); } catch {}
  const icon = $('#theme-icon');
  const label = $('#theme-label');
  if (icon) icon.textContent = next === 'dark' ? '☾' : '☀';
  if (label) label.textContent = next === 'dark' ? '月夜天青' : '暖绢山水';
}

function toggleTheme() {
  const cur = document.documentElement.getAttribute('data-theme') || 'light';
  applyTheme(cur === 'dark' ? 'light' : 'dark');
}

let cmdItemsCache = [];
let cmdActiveIndex = 0;

function openCommandPalette() {
  const backdrop = $('#cmd-backdrop');
  if (!backdrop) return;
  backdrop.classList.remove('hidden');
  const input = $('#cmd-input');
  if (input) {
    input.value = '';
    renderCommandItems('');
    setTimeout(() => input.focus(), 10);
  }
}

function closeCommandPalette() {
  $('#cmd-backdrop')?.classList.add('hidden');
}

function buildCommandRegistry() {
  const base = [
    { label: '前往 · 概览书阁', sub: '首页总览、链路蓝图与名家藏书架', run: () => selectTab('overview') },
    { label: '前往 · 文献精译台', sub: '上传外文文献并执行两阶段文学翻译', run: () => selectTab('translate') },
    { label: '前往 · 语料治学坊', sub: '上传作家语料、运行十步训练流水线', run: () => selectTab('training') },
    { label: '前往 · 风格包藏书楼', sub: '查阅、导出、导入、发布或回滚风格包', run: () => selectTab('packs') },
    { label: '前往 · 盲评与考据', sub: '四臂对比与匿名 A/B/C/D 人工盲评', run: () => selectTab('evaluation') },
    { label: '前往 · API 与模型枢机', sub: '配置六个 OpenAI 兼容模型角色', run: () => selectTab('config') },
    { label: '前往 · 任务与调用志', sub: '审计历史任务与脱敏模型调用记录', run: () => selectTab('history') },
    { label: '切换主题 · 宣纸昼卷 / 玄墨夜读', sub: '一键切换日间暖纸或夜间玄墨模式', run: () => toggleTheme() },
  ];
  for (const p of (state.packs || []).slice(0, 25)) {
    base.push({
      label: `查阅风格包 · ${p.writer_name} (${p.version})`,
      sub: `${humanLabel(p.status)} · ${p.rule_count || 0} 规则 / ${p.exemplar_count || 0} 样例`,
      run: () => showPack(p.id),
    });
  }
  return base;
}

function renderCommandItems(query = '') {
  const q = query.trim().toLowerCase();
  const all = buildCommandRegistry();
  cmdItemsCache = q ? all.filter(it => `${it.label} ${it.sub}`.toLowerCase().includes(q)) : all.slice(0, 12);
  cmdActiveIndex = 0;
  paintCommandList();
}

function paintCommandList() {
  const list = $('#cmd-list');
  if (!list) return;
  if (!cmdItemsCache.length) {
    list.innerHTML = `<div class="muted" style="padding:18px;text-align:center">未找到匹配的指令或风格包</div>`;
    return;
  }
  list.innerHTML = cmdItemsCache.map((it, idx) => `
    <button class="cmd-item ${idx === cmdActiveIndex ? 'is-active' : ''}" onclick="runCommandItem(${idx})">
      <span><b>${esc(it.label)}</b><br><small>${esc(it.sub)}</small></span>
      <kbd>↵</kbd>
    </button>`).join('');
}

function runCommandItem(idx) {
  const item = cmdItemsCache[idx];
  closeCommandPalette();
  item?.run?.();
}

document.addEventListener('keydown', (e) => {
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') {
    e.preventDefault();
    const open = !$('#cmd-backdrop')?.classList.contains('hidden');
    if (open) closeCommandPalette(); else openCommandPalette();
    return;
  }
  if (!$('#cmd-backdrop')?.classList.contains('hidden')) {
    if (e.key === 'Escape') { e.preventDefault(); closeCommandPalette(); }
    else if (e.key === 'ArrowDown') {
      e.preventDefault();
      cmdActiveIndex = (cmdActiveIndex + 1) % Math.max(1, cmdItemsCache.length);
      paintCommandList();
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      cmdActiveIndex = (cmdActiveIndex - 1 + Math.max(1, cmdItemsCache.length)) % Math.max(1, cmdItemsCache.length);
      paintCommandList();
    } else if (e.key === 'Enter' && cmdItemsCache[cmdActiveIndex]) {
      e.preventDefault();
      runCommandItem(cmdActiveIndex);
    }
  }
});

(async function init() {
  try { applyTheme(localStorage.getItem('qinnan_theme_v3') || 'light'); } catch { applyTheme('light'); }
  const initialTab = window.location.hash.replace(/^#/, '');
  requestAnimationFrame(updateTabIndicator);
  await refreshHealth(true);
  if (VALID_TABS.has(initialTab) && initialTab !== 'overview') {
    await selectTab(initialTab, false);
  } else {
    renderOverview();
    animateStageEntrance($('#tab-overview'), 0);
    requestAnimationFrame(updateTabIndicator);
  }
  setInterval(refreshHealth, 30000);
  setInterval(pollActiveJobs, 4000);
})();
