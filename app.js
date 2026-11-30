'use strict';

/**
 * HOJA DE RUTA PYTHON — COLOMBIA
 * Script Principal v4.0 (Multipágina + Python Colombia)
 */

/* =============================================
   1. HEADER STICKY AL HACER SCROLL
   ============================================= */

function initSidebar() {
  var sidebar   = document.getElementById('sidebar');
  var fab       = document.getElementById('sidebar-fab');
  var reopenBtn = document.getElementById('sidebar-reopen');
  var overlay   = document.getElementById('sidebar-overlay');
  var closeBtn  = document.getElementById('sidebar-close');

  if (!sidebar) return;

  function syncAria() {
    var expanded = sidebar.classList.contains('is-open') ? 'true' : 'false';
    if (fab)       fab.setAttribute('aria-expanded', expanded);
    if (reopenBtn) reopenBtn.setAttribute('aria-expanded', expanded);
  }

  function openSidebar(moveFocus) {
    sidebar.classList.add('is-open');
    document.body.classList.add('sidebar-open');
    if (overlay)  overlay.classList.add('is-visible');
    if (reopenBtn) reopenBtn.classList.remove('is-visible');
    syncAria();
    if (moveFocus === true && closeBtn) closeBtn.focus();
  }

  function closeSidebar(returnFocusTo) {
    sidebar.classList.remove('is-open');
    document.body.classList.remove('sidebar-open');
    if (overlay) overlay.classList.remove('is-visible');
    if (reopenBtn && window.innerWidth >= 900) {
      reopenBtn.classList.add('is-visible');
    }
    syncAria();
    if (returnFocusTo && returnFocusTo.focus) returnFocusTo.focus();
  }

  if (closeBtn)  closeBtn.addEventListener('click', function () {
    closeSidebar(window.innerWidth < 900 ? fab : reopenBtn);
  });
  if (reopenBtn) reopenBtn.addEventListener('click', function () { openSidebar(true); });
  if (fab)       fab.addEventListener('click', function () { openSidebar(true); });
  if (overlay)   overlay.addEventListener('click', function () { closeSidebar(fab); });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && window.innerWidth < 900 && sidebar.classList.contains('is-open')) {
      closeSidebar(fab);
    }

function initHeader() {
  var header = document.getElementById('site-header');
  if (!header) return;

  function onScroll() {
    header.classList.toggle('is-scrolled', window.scrollY > 8);
  }

  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });
}

/* =============================================
   2. DRAWER DE ÍNDICE COMPLETO
   ============================================= */
function initDrawer() {
  var drawer  = document.getElementById('index-drawer');
  var overlay = document.getElementById('drawer-overlay');
  var toggle  = document.getElementById('menu-toggle');
  var close   = document.getElementById('drawer-close');

  if (!drawer || !toggle) return;

  function openDrawer() {
    drawer.classList.add('is-open');
    drawer.setAttribute('aria-hidden', 'false');
    if (overlay) overlay.classList.add('is-visible');
    toggle.setAttribute('aria-expanded', 'true');
  }

  function closeDrawer() {
    drawer.classList.remove('is-open');
    drawer.setAttribute('aria-hidden', 'true');
    if (overlay) overlay.classList.remove('is-visible');
    toggle.setAttribute('aria-expanded', 'false');
  }

  toggle.addEventListener('click', function () {
    if (drawer.classList.contains('is-open')) closeDrawer();
    else openDrawer();

  });

  if (close)   close.addEventListener('click', closeDrawer);
  if (overlay) overlay.addEventListener('click', closeDrawer);


  window.addEventListener('resize', function () {
    if (window.innerWidth >= 900) {
      if (!sidebar.classList.contains('is-open')) openSidebar();
      if (overlay) overlay.classList.remove('is-visible');
    } else {
      sidebar.classList.remove('is-open');
      document.body.classList.remove('sidebar-open');
      if (reopenBtn) reopenBtn.classList.remove('is-visible');
      syncAria();

  window.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && drawer.classList.contains('is-open')) {
      closeDrawer();
      toggle.focus();

    }
  });

  drawer.querySelectorAll('a').forEach(function (link) {
    link.addEventListener('click', closeDrawer);
  });
}

/* =============================================
   3. PANEL INTERACTIVO DE FASES EN EL HERO
   ============================================= */
var HERO_PHASES = {
  '1': {
    badge: 'Fase 1 · Sin código',
    badgeClass: 'badge badge--prev',
    hours: '10 Horas',
    title: '1. Pensamiento Computacional (Sin código)',
    desc: 'Algoritmos lógicos, detección de bugs humanos, descomposición de problemas y modelo Entrada → Proceso → Salida.',
    tools: 'CS Unplugged · Papel y lógica · 0% código',
    target: 'fase1',
    pageUrl: 'fase-1.html'
  },
  '2': {
    badge: 'Fase 2 · Inicio',
    badgeClass: 'badge badge--prev',
    hours: '15 Horas',
    title: '2. Primeros Pasos con Python',
    desc: 'Cómo funciona print() por dentro, variables, tipos primitivos, input() y lógica secuencial con Turtle.',
    tools: 'Python 3.12 · Google Colab · Turtle',
    target: 'fase2',
    pageUrl: 'fase-2.html'
  },
  '3': {
    badge: 'Fase 3 · Visual',
    badgeClass: 'badge badge--active',
    hours: '46 Horas · 8 Semanas',
    title: '3. Programación Visual y Creativa (py5)',
    desc: 'Coordenadas, condicionales if, bucles for/while, funciones, animación y 11 proyectos visuales en Processing / Colab.',
    tools: 'Google Colab · lienzo.py · py5 · Processing 4',
    target: 'fase3',
    pageUrl: 'fase-3.html'
  },
  '4': {
    badge: 'Fase 4 · Práctica Real',
    badgeClass: 'badge badge--next',
    hours: '52 Horas · 9 Semanas',
    title: '4. Python para Resolver Problemas Reales',
    desc: 'Listas, tuplas, conjuntos, diccionarios, CSV/JSON/SVG, automatización segura y proyecto integrador "Cuentas Claras".',
    tools: 'VS Code · Biblioteca Estándar · 6 Cuadernos .ipynb',
    target: 'fase4',
    pageUrl: 'fase-4.html'
  },
  '5': {
    badge: 'Fase 5 · Intermedio–Avanzado',
    badgeClass: 'badge badge--future',
    hours: '35 Horas',
    title: '5. Python Intermedio–Avanzado',
    desc: 'Excepciones try/except, entornos virtuales venv/pip, Programación Orientada a Objetos, APIs REST y pruebas unitarias.',
    tools: 'venv · POO & dataclasses · requests · pytest',
    target: 'fase5',
    pageUrl: 'fase-5.html'
  },
  '6': {
    badge: 'Fase 6 · Ecosistema',
    badgeClass: 'badge badge--future',
    hours: '40 Horas',
    title: '6. Ecosistema de Frameworks y Rutas de Datos e IA',
    desc: 'Cómo trabajar con frameworks según tu meta: Datos 2026 (Científico, Ingeniero, Analista), IA/Visión, APIs y Apps.',
    tools: 'Pandas · PyTorch · OpenCV · FastAPI · Flask · Streamlit',
    target: 'fase6',
    pageUrl: 'fase-6.html'
  }
};

function selectHeroPhase(key) {
  var pills      = document.querySelectorAll('.hero-phase-pill[data-phase]');
  var badgeEl    = document.getElementById('hpp-badge');
  var hoursEl    = document.getElementById('hpp-hours');
  var titleEl    = document.getElementById('hpp-title');
  var descEl     = document.getElementById('hpp-desc');
  var toolsEl    = document.getElementById('hpp-tools');
  var linkEl     = document.getElementById('hpp-link');
  var pageLinkEl = document.getElementById('hpp-page-link');

  var data = HERO_PHASES[String(key)];
  if (!pills.length || !titleEl || !data) return;

  pills.forEach(function (p) {
    var active = p.getAttribute('data-phase') === String(key);
    p.classList.toggle('is-active', active);
    p.setAttribute('aria-pressed', active ? 'true' : 'false');
  });

  if (badgeEl) {
    badgeEl.textContent = data.badge;
    badgeEl.className = data.badgeClass;
  }
  if (hoursEl) hoursEl.textContent = data.hours;
  if (titleEl) titleEl.textContent = data.title;
  if (descEl)  descEl.textContent  = data.desc;
  if (toolsEl) toolsEl.textContent = data.tools;
  if (linkEl) {
    linkEl.setAttribute('href', '#' + data.target);
    linkEl.setAttribute('data-open-phase', data.target);
  }
  if (pageLinkEl) {
    pageLinkEl.setAttribute('href', data.pageUrl);
  }
}

function initHeroRoadmap() {
  var pills = document.querySelectorAll('.hero-phase-pill[data-phase]');
  if (!pills.length) return;

  pills.forEach(function (pill) {
    pill.addEventListener('click', function () {
      selectHeroPhase(pill.getAttribute('data-phase'));
    });
  });

  var current = getCurrentPhaseNum(loadState(STORAGE_KEY));
  selectHeroPhase(current);
}

/* =============================================
   4. SCROLLSPY (SEGUIMIENTO DE SECCIONES)
   ============================================= */
function initScrollSpy() {
  if (!('IntersectionObserver' in window)) return;

  var navLinks    = document.querySelectorAll('.nav-link[data-section]');
  var drawerLinks = document.querySelectorAll('.drawer-link[data-section]');
  var sections    = [];

  document.querySelectorAll('main > section[id]').forEach(function (el) {
    sections.push(el);
  });

  if (!sections.length) return;

  function setActive(id) {
    navLinks.forEach(function (l) {
      l.classList.toggle('is-active', l.getAttribute('data-section') === id);
    });
    drawerLinks.forEach(function (l) {
      l.classList.toggle('is-active', l.getAttribute('data-section') === id);
    });
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        setActive(entry.target.id);
      }
    });
  }, { threshold: 0.14, rootMargin: '-70px 0px -50% 0px' });

  sections.forEach(function (sec) { observer.observe(sec); });
}

/* =============================================
   5. ACORDEONES MÓDULOS DE FASES
   ============================================= */
function setModuleExpanded(btn, expanded) {
  var targetId = btn.getAttribute('data-target');
  var content  = document.getElementById(targetId);
  if (!content) return;
  btn.setAttribute('aria-expanded', expanded ? 'true' : 'false');
  content.hidden = !expanded;
}

function openPhaseById(phaseId) {
  var card = document.getElementById(phaseId);
  if (!card) return;
  var btn = card.querySelector('.module-toggle');
  if (btn) setModuleExpanded(btn, true);
}

function initModuleToggles() {
  var toggles   = document.querySelectorAll('.module-toggle');
  var toggleAll = document.getElementById('toggle-all-fases');

  function syncToggleAllLabel() {
    if (!toggleAll || !toggles.length) return;
    var allOpen = Array.from(toggles).every(function (b) {
      return b.getAttribute('aria-expanded') === 'true';
    });
    toggleAll.textContent = allOpen ? 'Contraer todas' : 'Expandir todas';
  }

  toggles.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var isOpen = btn.getAttribute('aria-expanded') === 'true';
      setModuleExpanded(btn, !isOpen);
      syncToggleAllLabel();
    });
  });

  if (toggleAll) {
    toggleAll.addEventListener('click', function () {
      var allOpen = Array.from(toggles).every(function (b) {
        return b.getAttribute('aria-expanded') === 'true';
      });
      toggles.forEach(function (btn) {
        setModuleExpanded(btn, !allOpen);
      });
      syncToggleAllLabel();
    });
  }

  document.querySelectorAll('[data-open-phase]').forEach(function (trigger) {
    trigger.addEventListener('click', function () {
      var phaseId = trigger.getAttribute('data-open-phase');
      if (phaseId) {
        openPhaseById(phaseId);
        syncToggleAllLabel();
      }
    });
  });

  if (window.location.hash && /^#fase[1-6]$/.test(window.location.hash)) {
    openPhaseById(window.location.hash.slice(1));
    syncToggleAllLabel();
  }
}

/* =============================================
   6. BOTÓN COPIAR COMANDOS O BLOQUES DE CÓDIGO
   ============================================= */
function copyText(text, btn) {
  function markCopied() {
    var orig = btn.textContent;
    btn.textContent = '¡Copiado!';
    btn.classList.add('is-copied');
    setTimeout(function () {
      btn.textContent = orig;
      btn.classList.remove('is-copied');
    }, 1600);
  }

  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(markCopied).catch(function () {});
  } else {
    var tmp = document.createElement('textarea');
    tmp.value = text;
    tmp.style.position = 'fixed';
    tmp.style.opacity = '0';
    document.body.appendChild(tmp);
    tmp.select();
    try {
      document.execCommand('copy');
      markCopied();
    } catch (e) {}
    tmp.remove();
  }
}

function initCopyCommands() {
  document.querySelectorAll('.copy-cmd-btn[data-copy]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var cmd = btn.getAttribute('data-copy');
      if (cmd) copyText(cmd, btn);
    });
  });

  document.querySelectorAll('[data-copy-target]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var target = document.getElementById(btn.getAttribute('data-copy-target'));
      if (target) copyText(target.textContent, btn);
    });
  });
}

/* =============================================
   7. CHECKLIST GLOBAL (30 HITOS) + CHECKLISTS DE FASE
   ============================================= */
var STORAGE_KEY  = 'py_ruta_checklist_v8';
var TOTAL        = 30;
var BLOCK_TOTALS = { b1: 5, b2: 5, b3: 5, b4: 5, b5: 5, b6: 5 };

var GLOBAL_MILESTONE_IDS = [
  'f1-m1', 'f1-m2', 'f1-m3', 'f1-m4', 'f1-m5',
  'f2-m1', 'f2-m2', 'f2-m3', 'f2-m4', 'f2-m5',
  'f3-m1', 'f3-m2', 'f3-m3', 'f3-m4', 'f3-m5',
  'f4-m1', 'f4-m2', 'f4-m3', 'f4-m4', 'f4-m5',
  'f5-m1', 'f5-m2', 'f5-m3', 'f5-m4', 'f5-m5',
  'f6-m1', 'f6-m2', 'f6-m3', 'f6-m4', 'f6-m5'
];

function loadState(key) {
  try { return JSON.parse(localStorage.getItem(key || STORAGE_KEY)) || {}; }
  catch (e) { return {}; }
}

function saveState(state, key) {
  try { localStorage.setItem(key || STORAGE_KEY, JSON.stringify(state)); }
  catch (e) {}
}

function itemKey(cb) {
  var explicit = cb.getAttribute('data-milestone-id');
  if (explicit) return explicit;
  var lbl = cb.closest('label');
  return lbl ? lbl.textContent.trim().substring(0, 90) : null;
}

function applyItem(cb, checked) {
  cb.checked = checked;
  var li = cb.closest('li');
  if (li) li.classList.toggle('is-checked', checked);
}

function countGlobalDone(state) {
  var total = 0;
  var domCbs = document.querySelectorAll('.cl-list[data-scope="global"] input[type="checkbox"], .cl-list:not([data-scope]) input[type="checkbox"]');
  if (domCbs.length === TOTAL) {
    domCbs.forEach(function (cb) {
      if (cb.checked) total++;
    });
    return total;
  }
  Object.keys(state).forEach(function (k) {
    if (state[k]) total++;
  });
  return Math.min(TOTAL, total);
}

function getPhaseCounts(state) {
  var counts = { 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0 };
  for (var p = 1; p <= 6; p++) {
    for (var m = 1; m <= 5; m++) {
      if (state['f' + p + '-m' + m]) counts[p]++;
    }
  }
  return counts;
}

function getCurrentPhaseNum(state) {
  var counts = getPhaseCounts(state);
  for (var p = 1; p <= 6; p++) {
    if (counts[p] < 5) return p;
  }
  return 6;
}

function updateDynamicPhaseBadges(state) {
  var counts = getPhaseCounts(state);
  var current = getCurrentPhaseNum(state);
  var cards = document.querySelectorAll('#ruta .phases-grid > li.phase-card');
  if (!cards.length) return;

  cards.forEach(function (card, idx) {
    var phaseNum = idx + 1;
    var badge = card.querySelector('.badge');
    card.classList.remove('phase--done', 'phase--active', 'phase--next', 'phase--future');

    if (counts[phaseNum] >= 5) {
      card.classList.add('phase--done');
      if (badge) { badge.className = 'badge badge--prev'; badge.textContent = 'Fase ' + phaseNum + ' · Completada ✓'; }
    } else if (phaseNum === current) {
      card.classList.add('phase--active');
      if (badge) { badge.className = 'badge badge--active'; badge.textContent = 'Fase Actual (' + counts[phaseNum] + '/5)'; }
    } else if (phaseNum === current + 1) {
      card.classList.add('phase--next');
      if (badge) { badge.className = 'badge badge--next'; badge.textContent = 'Siguiente'; }
    } else {
      card.classList.add('phase--future');
      if (badge) { badge.className = 'badge badge--future'; badge.textContent = 'Fase ' + phaseNum; }
    }
  });

  // Sincronizar badges de HERO_PHASES dinámicamente
  for (var p = 1; p <= 6; p++) {
    if (!HERO_PHASES[String(p)]) continue;
    if (counts[p] >= 5) {
      HERO_PHASES[String(p)].badge = 'Completada (' + counts[p] + '/5) ✓';
      HERO_PHASES[String(p)].badgeClass = 'badge badge--prev';
    } else if (p === current) {
      HERO_PHASES[String(p)].badge = 'Fase Actual (' + counts[p] + '/5)';
      HERO_PHASES[String(p)].badgeClass = 'badge badge--active';
    } else if (p === current + 1) {
      HERO_PHASES[String(p)].badge = 'Siguiente Fase';
      HERO_PHASES[String(p)].badgeClass = 'badge badge--next';
    } else {
      HERO_PHASES[String(p)].badge = 'Fase ' + p;
      HERO_PHASES[String(p)].badgeClass = 'badge badge--future';
    }
  }
  var activePill = document.querySelector('.hero-phase-pill.is-active');
  if (activePill) selectHeroPhase(activePill.getAttribute('data-phase'));
}

function refreshCounts() {
  var state = loadState(STORAGE_KEY);
  var total = countGlobalDone(state);
  updateDynamicPhaseBadges(state);

  Object.keys(BLOCK_TOTALS).forEach(function (bid) {
    var block   = document.getElementById('block-' + bid);
    var countEl = document.getElementById('count-' + bid);
    var barEl   = document.getElementById('bar-' + bid);
    if (!block || !countEl) return;

    var done = 0;
    block.querySelectorAll('input[type="checkbox"]').forEach(function (cb) {
      if (cb.checked) done++;
    });

    var max = BLOCK_TOTALS[bid];
    countEl.textContent = done + ' / ' + max;
    if (barEl) barEl.style.width = Math.round((done / max) * 100) + '%';
  });

  var pct = Math.round((total / TOTAL) * 100);

  var gEl  = document.getElementById('cl-global-count');
  var gPct = document.getElementById('cl-global-pct');
  var gBar = document.getElementById('cl-global-bar');
  if (gEl)  gEl.textContent = total + ' / ' + TOTAL + ' completados';
  if (gPct) gPct.textContent = pct + '%';
  if (gBar) gBar.style.width = pct + '%';

  var spBar = document.getElementById('sp-bar');
  var spCnt = document.getElementById('sp-count');
  if (spBar) spBar.style.width = pct + '%';
  if (spCnt) spCnt.textContent = total + ' / ' + TOTAL;

  var navCnt = document.getElementById('nav-progress-count');
  var navBar = document.getElementById('nav-progress-bar');
  if (navCnt) navCnt.textContent = total + '/' + TOTAL;
  if (navBar) navBar.style.width = pct + '%';

  var hCnt = document.getElementById('hero-prog-count');
  var hPct = document.getElementById('hero-prog-pct');
  var hBar = document.getElementById('hero-prog-bar');
  if (hCnt) hCnt.textContent = total + ' / ' + TOTAL;
  if (hPct) hPct.textContent = pct + '%';
  if (hBar) hBar.style.width = pct + '%';

  // Actualizar barras locales por fase si existen
  document.querySelectorAll('[data-phase-checklist]').forEach(function (container) {
    var storageKey = container.getAttribute('data-storage-key');
    var cbs = container.querySelectorAll('input[type="checkbox"]');
    var doneLocal = 0;
    cbs.forEach(function (cb) { if (cb.checked) doneLocal++; });
    var countTarget = document.getElementById(container.getAttribute('data-count-id'));
    var barTarget = document.getElementById(container.getAttribute('data-bar-id'));
    var pctLocal = cbs.length ? Math.round((doneLocal / cbs.length) * 100) : 0;
    if (countTarget) countTarget.textContent = doneLocal + ' / ' + cbs.length + ' (' + pctLocal + '%)';
    if (barTarget) barTarget.style.width = pctLocal + '%';
    if (storageKey) {
      container.querySelectorAll('.cl-block').forEach(function (blk) {
        var bCbs = blk.querySelectorAll('input[type="checkbox"]');
        var bDone = 0;
        bCbs.forEach(function (c) { if (c.checked) bDone++; });
        var bCount = blk.querySelector('.cl-block-count');
        var bBar = blk.querySelector('.cl-block-bar');
        if (bCount) bCount.textContent = bDone + ' / ' + bCbs.length;
        if (bBar) bBar.style.width = (bCbs.length ? Math.round((bDone / bCbs.length) * 100) : 0) + '%';
      });
    }
  });
}

function launchConfetti() {
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
    return;
  }
  var colors = ['#e24329', '#f58220', '#ffd43b', '#2fb350', '#4b8bbe', '#5c4ee5'];
  for (var i = 0; i < 25; i++) {
    var p = document.createElement('div');
    p.className = 'confetti-particle';
    p.style.left = (Math.random() * 80 + 10) + 'vw';
    p.style.background = colors[Math.floor(Math.random() * colors.length)];
    document.body.appendChild(p);
    setTimeout(function (particle) { particle.remove(); }, 2000, p);
  }
}

function initChecklist() {
  var state      = loadState(STORAGE_KEY);
  var checkboxes = document.querySelectorAll('.cl-list:not([data-scope="phase"]) input[type="checkbox"]');

  checkboxes.forEach(function (cb) {
    var k = itemKey(cb);
    var altKey = cb.closest('label') ? cb.closest('label').textContent.trim().substring(0, 90) : null;
    var isChecked = !!(k && state[k]) || !!(altKey && state[altKey]);
    if (isChecked && k && !state[k]) {
      state[k] = true;
      saveState(state, STORAGE_KEY);
    }
    applyItem(cb, isChecked);
  });

  checkboxes.forEach(function (cb) {
    cb.addEventListener('change', function () {
      var k = itemKey(cb);
      if (!k) return;
      var s = loadState(STORAGE_KEY);
      if (cb.checked) s[k] = true; else delete s[k];
      saveState(s, STORAGE_KEY);
      applyItem(cb, cb.checked);
      refreshCounts();

      var block = cb.closest('.cl-block');
      if (block) {
        var blockCbs = block.querySelectorAll('input[type="checkbox"]');
        var allDone  = Array.from(blockCbs).every(function (c) { return c.checked; });
        if (allDone && cb.checked) launchConfetti();
      }
    });
  });

  var resetBtn = document.getElementById('cl-reset');
  if (resetBtn) {
    resetBtn.addEventListener('click', function () {
      if (!confirm('¿Reiniciar todo el progreso guardado en el checklist?')) return;
      localStorage.removeItem(STORAGE_KEY);
      checkboxes.forEach(function (cb) { applyItem(cb, false); });
      refreshCounts();
    });
  }

  // Checklists detallados de cada fase (ej. Fase 3 con 39 ítems, Fase 4 con 70 ítems)
  document.querySelectorAll('[data-phase-checklist]').forEach(function (container) {
    var sKey = container.getAttribute('data-storage-key');
    var pState = loadState(sKey);
    var pCbs = container.querySelectorAll('input[type="checkbox"]');

    pCbs.forEach(function (cb, idx) {
      var lbl = cb.closest('label');
      var k = cb.getAttribute('data-item-id') || (lbl ? lbl.textContent.trim().substring(0, 90) : 'item-' + idx);
      cb.setAttribute('data-item-id', k);
      applyItem(cb, !!pState[k]);

      cb.addEventListener('change', function () {
        var st = loadState(sKey);
        if (cb.checked) st[k] = true; else delete st[k];
        saveState(st, sKey);
        applyItem(cb, cb.checked);
        refreshCounts();
      });
    });

    var pReset = document.getElementById(container.getAttribute('data-reset-id'));
    if (pReset) {
      pReset.addEventListener('click', function () {
        if (!confirm('¿Reiniciar el checklist detallado de esta fase?')) return;
        localStorage.removeItem(sKey);
        pCbs.forEach(function (cb) { applyItem(cb, false); });
        refreshCounts();
      });
    }
  });

  refreshCounts();
}

/* =============================================
   8. PLAYGROUND INTERACTIVO CON PYODIDE
   ============================================= */
var pyodide        = null;
var pyodideLoading = false;
var pyodideReady   = false;
var PYODIDE_CDN    = 'https://cdn.jsdelivr.net/pyodide/v0.27.5/full/pyodide.js';

var DEFAULT_SNIPPETS = {
  hola: "# Código de prueba interactivo\nprint('¡Hola desde la Hoja de Ruta de Python Colombia!')\nfrutas = ['Manzana', 'Pera', 'Uva']\nfor fruta in frutas:\n    print(f'Procesando: {fruta}')",
  bucles: "# Fase 3: Bucles for y comprensión de listas\ncuadrados = [n ** 2 for n in range(1, 6)]\nfor i, valor in enumerate(cuadrados, start=1):\n    print(f'{i}^2 = {valor}')",
  diccionarios: "# Fase 4: Estructurando datos con diccionarios\ncomunidad = {\n    'pais': 'Colombia',\n    'fases': 6,\n    'ciudades': ['Bogotá', 'Medellín', 'Tunja', 'Cali']\n}\nprint('Red:', comunidad['pais'])\nprint('Capítulos:', ', '.join(comunidad['ciudades']))",
  funciones: "# Modularización con funciones (def)\ndef calcular_progreso(completados, total=30):\n    porcentaje = round((completados / total) * 100, 1)\n    return f'Avance actual: {completados}/{total} ({porcentaje}%)'\n\nprint(calcular_progreso(12))"
};

function getSnippetsMap() {
  return window.PAGE_SNIPPETS || DEFAULT_SNIPPETS;
}

function setOut(text, isError) {
  var el = document.getElementById('py-output');
  var svgWrap = document.getElementById('py-svg-preview');
  if (!el) return;
  el.textContent = text;
  el.className   = 'output-content' + (isError ? ' output-error' : '');

  if (svgWrap) {
    if (!isError && text && text.indexOf('<svg') !== -1) {
      var start = text.indexOf('<svg');
      var end = text.lastIndexOf('</svg>');
      if (end !== -1) {
        svgWrap.innerHTML = text.substring(start, end + 6);
        svgWrap.hidden = false;
        return;
      }
    }
    svgWrap.hidden = true;
    svgWrap.innerHTML = '';
  }
}

function setOutHTML(html) {
  var el = document.getElementById('py-output');
  if (!el) return;
  el.innerHTML = html;
  el.className = 'output-content';
}

function loadPyScript(cb, onErr) {
  if (document.getElementById('pyodide-script') && typeof window.loadPyodide === 'function') {
    cb();
    return;
  }
  var existing = document.getElementById('pyodide-script');
  if (existing) existing.remove();

  var s    = document.createElement('script');
  s.id     = 'pyodide-script';
  s.src    = PYODIDE_CDN;
  s.async  = true;
  s.onload = cb;
  s.onerror = onErr;
  document.head.appendChild(s);
}

async function ensurePyodide() {
  if (pyodideReady)   return true;
  if (pyodideLoading) return false;
  pyodideLoading = true;
  setOutHTML('<span class="output-loading">Cargando intérprete de Python en el navegador...</span>');

  return new Promise(function (resolve) {
    loadPyScript(
      async function () {
        try {
          pyodide = await window.loadPyodide();
          pyodide.runPython("import sys, io\n_buf = io.StringIO()\nsys.stdout = _buf\nsys.stderr = _buf\n");
          pyodideReady   = true;
          pyodideLoading = false;
          setOutHTML('<span class="output-hint">Entorno listo. Presiona Ctrl+Enter para ejecutar.</span>');
          resolve(true);
        } catch (err) {
          pyodideLoading = false;
          setOut('Error al inicializar Pyodide: ' + (err.message || String(err)), true);
          resolve(false);
        }
      },
      function () {
        pyodideLoading = false;
        setOut('No se pudo cargar Pyodide desde el CDN. Verifica tu conexión a internet.', true);
        resolve(false);
      }
    );
  });
}

async function runPython() {
  var editor = document.getElementById('py-editor');
  if (!editor) return;
  var code = editor.value.trim();
  if (!code) return;
  var ok = await ensurePyodide();
  if (!ok) return;

  try {
    pyodide.runPython("_buf.truncate(0); _buf.seek(0)");
    pyodide.runPython(code);
    var output = pyodide.runPython("_buf.getvalue()");
    setOut(output || 'Ejecutado correctamente (sin salida en consola).', false);
  } catch (err) {
    setOut(err.message || String(err), true);
  }
}

function initPlayground() {
  var editor   = document.getElementById('py-editor');
  var runBtn   = document.getElementById('run-btn');
  var clearBtn = document.getElementById('clear-btn');
  var chips    = document.querySelectorAll('.snippet-chip[data-snippet]');
  if (!editor || !runBtn) return;

  var snippets = getSnippetsMap();
  var firstKey = Object.keys(snippets)[0];
  if (firstKey) editor.value = snippets[firstKey];

  runBtn.addEventListener('click', runPython);

  if (clearBtn) {
    clearBtn.addEventListener('click', function () {
      editor.value = '';
      setOutHTML('<span class="output-hint">Consola limpia.</span>');
      var svgWrap = document.getElementById('py-svg-preview');
      if (svgWrap) { svgWrap.hidden = true; svgWrap.innerHTML = ''; }
    });
  }

  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var key = chip.getAttribute('data-snippet');
      var map = getSnippetsMap();
      if (!map[key]) return;
      chips.forEach(function (c) { c.classList.remove('is-active'); });
      chip.classList.add('is-active');
      editor.value = map[key];
      setOutHTML('<span class="output-hint">Ejemplo cargado. Presiona Ejecutar o Ctrl+Enter.</span>');
    });
  });

  editor.addEventListener('keydown', function (e) {
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
      e.preventDefault();
      runPython();
    } else if (e.key === 'Tab') {
      e.preventDefault();
      var start = editor.selectionStart;
      var end   = editor.selectionEnd;
      editor.value = editor.value.substring(0, start) + '    ' + editor.value.substring(end);
      editor.selectionStart = editor.selectionEnd = start + 4;
    }
  });
}

/* =============================================
   9. PESTAÑAS GENÉRICAS Y WIDGETS DE SUBPÁGINAS
   ============================================= */
function initTabs() {
  document.querySelectorAll('[data-tab-group]').forEach(function (group) {
    var btns = group.querySelectorAll('.tab-btn[data-tab]');
    var panels = group.querySelectorAll('[data-tab-panel]');
    if (!btns.length) return;

    btns.forEach(function (btn) {
      btn.addEventListener('click', function () {
        var target = btn.getAttribute('data-tab');
        btns.forEach(function (b) {
          var active = b === btn;
          b.classList.toggle('is-active', active);
          b.setAttribute('aria-selected', active ? 'true' : 'false');
        });
        panels.forEach(function (p) {
          p.hidden = p.getAttribute('data-tab-panel') !== target;
        });
      });
    });
  });
}

function initSelfRatingMatrix() {
  var matrix = document.getElementById('f3-self-matrix');
  if (!matrix) return;
  var KEY = 'py_ruta_f3_self_rating';
  var saved = loadState(KEY);
  var avgEl = document.getElementById('f3-self-avg');

  function updateAvg() {
    var rows = matrix.querySelectorAll('.self-rating-row');
    var sum = 0;
    var count = 0;
    rows.forEach(function (row) {
      var sel = row.querySelector('.rating-btn.is-selected');
      if (sel) {
        sum += Number(sel.getAttribute('data-val'));
        count++;
      }
    });
    if (avgEl) {
      if (count === 0) avgEl.textContent = 'Sin valorar aún (0 / ' + rows.length + ')';
      else {
        var avg = (sum / count).toFixed(2);
        avgEl.textContent = 'Promedio actual: ' + avg + ' / 5 (' + count + '/' + rows.length + ' competencias)';
      }
    }
  }

  matrix.querySelectorAll('.self-rating-row').forEach(function (row) {
    var rowId = row.getAttribute('data-comp');
    row.querySelectorAll('.rating-btn').forEach(function (btn) {
      var val = btn.getAttribute('data-val');
      if (saved[rowId] === val) btn.classList.add('is-selected');

      btn.addEventListener('click', function () {
        row.querySelectorAll('.rating-btn').forEach(function (b) { b.classList.remove('is-selected'); });
        btn.classList.add('is-selected');
        saved[rowId] = val;
        saveState(saved, KEY);
        updateAvg();
      });
    });
  });
  updateAvg();
}

/* =============================================
   10. BARRA DE PROGRESO DE LECTURA Y REVEAL
   ============================================= */
function initReadProgress() {
  var bar = document.getElementById('read-progress');
  if (!bar) return;

  function updateProgress() {
    var scrollable = document.documentElement.scrollHeight - window.innerHeight;
    var pct = scrollable > 0 ? Math.min(100, Math.round((window.scrollY / scrollable) * 100)) : 0;
    bar.style.width = pct + '%';
    bar.setAttribute('aria-valuenow', String(pct));
  }

  updateProgress();
  window.addEventListener('scroll', updateProgress, { passive: true });
}

function initScrollReveal() {
  var sections = document.querySelectorAll('.reveal');
  if (!sections.length) return;

  if (!('IntersectionObserver' in window) ||
      (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
    sections.forEach(function (sec) { sec.classList.add('is-visible'); });
    return;
  }

  var observer = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.02 });

  sections.forEach(function (sec) {
    if (!sec.classList.contains('is-visible')) observer.observe(sec);
  });
}

/* =============================================
   INICIALIZACIÓN AL CARGAR EL DOM
   ============================================= */
document.addEventListener('DOMContentLoaded', function () {
  initHeader();
  initDrawer();
  initHeroRoadmap();
  initScrollSpy();
  initModuleToggles();
  initCopyCommands();
  initChecklist();
  initPlayground();
  initTabs();
  initSelfRatingMatrix();
  initReadProgress();
  initScrollReveal();
});
