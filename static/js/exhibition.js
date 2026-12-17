let glbModPromise = null;
function loadGlbModule() {
  if (!glbModPromise) {
    glbModPromise = import('./glb_viewer.js');
  }
  return glbModPromise;
}

function getLoadedGLBViewer(el) {
  if (!el) return null;
  return loadGlbModule().then((m) => m.getGLBViewer(el));
}

/**
 * Coordinates interactive exhibition controls across museum pages:
 * - Mobile drawer navigation + keyboard dropdown submenus
 * - Global archival search & photo lightbox modals with focus trap/restoration
 * - Graceful archival image error fallback
 * - On-demand Three.js local GLB loading & Sketchfab dual-engine controls
 */
function initMuseumUI() {
  // Independent Show More / Show Less controls for homepage collection sections
  document.querySelectorAll('[data-expand-section]').forEach((section) => {
    const limit = Math.max(1, parseInt(section.dataset.initialLimit || '4', 10));
    const cards = Array.from(section.querySelectorAll('[data-expand-card]'));
    const toggleBtn = section.querySelector('[data-expand-toggle]');
    const countMeta = section.querySelector('[data-expand-count]');
    const itemNoun = section.dataset.itemNoun || 'entries';
    if (!toggleBtn || cards.length <= limit) return;

    let isExpanded = false;

    const renderExpandState = (animateReveal) => {
      cards.forEach((card, idx) => {
        if (idx < limit) {
          card.classList.remove('is-expand-hidden', 'is-expand-revealing');
          card.removeAttribute('aria-hidden');
          return;
        }
        if (isExpanded) {
          card.classList.remove('is-expand-hidden');
          card.removeAttribute('aria-hidden');
          if (animateReveal) {
            card.classList.add('is-expand-revealing');
          }
        } else {
          card.classList.add('is-expand-hidden');
          card.classList.remove('is-expand-revealing');
          card.setAttribute('aria-hidden', 'true');
        }
      });

      const remaining = cards.length - limit;
      toggleBtn.setAttribute('aria-expanded', isExpanded ? 'true' : 'false');
      toggleBtn.textContent = isExpanded
        ? 'Show Less ↑'
        : `Show More (${remaining} More) ↓`;
      if (countMeta) {
        countMeta.textContent = isExpanded
          ? `Showing all ${cards.length} ${itemNoun}`
          : `Showing ${limit} of ${cards.length} ${itemNoun}`;
      }
    };

    toggleBtn.addEventListener('click', () => {
      isExpanded = !isExpanded;
      renderExpandState(isExpanded);
      if (!isExpanded) {
        const rect = toggleBtn.getBoundingClientRect();
        if (rect.top < 80 || rect.top > window.innerHeight) {
          section.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      }
    });

    renderExpandState(false);
  });

  // Global Collapsible Filter Systems across catalogues
  document.querySelectorAll('[data-filter-system]').forEach((sys) => {
    const toggleBtn = sys.querySelector('[data-filter-toggle]');
    const drawer = sys.querySelector('[data-filter-drawer]');
    if (!toggleBtn || !drawer) return;

    const filterKey = sys.dataset.filterKey || window.location.pathname;
    const storageKey = `ma_filter_open:${filterKey}`;
    const hasQueryParams = Boolean(window.location.search && window.location.search !== '?');

    const applyDrawerState = (open, skipAnim = false) => {
      if (skipAnim) {
        drawer.classList.add('no-anim');
      }
      drawer.classList.toggle('is-open', open);
      drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
      toggleBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
      if (skipAnim) {
        requestAnimationFrame(() => drawer.classList.remove('no-anim'));
      }
    };

    // Hide by default unless user explicitly kept it open while filtering via GET params
    let shouldOpen = false;
    try {
      if (hasQueryParams && sessionStorage.getItem(storageKey) === '1') {
        shouldOpen = true;
      } else if (!hasQueryParams) {
        sessionStorage.removeItem(storageKey);
      }
    } catch (_) {
      shouldOpen = false;
    }
    applyDrawerState(shouldOpen, true);

    toggleBtn.addEventListener('click', () => {
      const nextOpen = !drawer.classList.contains('is-open');
      applyDrawerState(nextOpen, false);
      try {
        sessionStorage.setItem(storageKey, nextOpen ? '1' : '0');
      } catch (_) {}
    });

    const clearBtn = sys.querySelector('[data-clear-filters]');
    if (clearBtn) {
      clearBtn.addEventListener('click', () => {
        try {
          sessionStorage.removeItem(storageKey);
        } catch (_) {}
      });
    }
  });

  // Mobile navigation drawer + accessible submenu toggles
  const navToggle = document.querySelector('[data-nav-toggle]');
  const navLinks = document.querySelector('[data-nav-links]');

  const setNavOpen = (isOpen) => {
    if (!navToggle || !navLinks) return;
    navLinks.classList.toggle('open', isOpen);
    navToggle.setAttribute('aria-expanded', isOpen ? 'true' : 'false');
    if (!isOpen) {
      navLinks.querySelectorAll('.nav-item-dropdown.is-open').forEach((dd) => {
        dd.classList.remove('is-open');
        const btn = dd.querySelector('[data-submenu-toggle]');
        if (btn) btn.setAttribute('aria-expanded', 'false');
      });
    }
  };

  if (navToggle && navLinks) {
    navToggle.addEventListener('click', () => {
      setNavOpen(!navLinks.classList.contains('open'));
    });

    navLinks.querySelectorAll('[data-submenu-toggle]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.preventDefault();
        e.stopPropagation();
        const dropdown = btn.closest('.nav-item-dropdown');
        if (!dropdown) return;
        const willOpen = !dropdown.classList.contains('is-open');
        navLinks.querySelectorAll('.nav-item-dropdown.is-open').forEach((other) => {
          if (other !== dropdown) {
            other.classList.remove('is-open');
            const otherBtn = other.querySelector('[data-submenu-toggle]');
            if (otherBtn) otherBtn.setAttribute('aria-expanded', 'false');
          }
        });
        dropdown.classList.toggle('is-open', willOpen);
        btn.setAttribute('aria-expanded', willOpen ? 'true' : 'false');
      });
    });

    navLinks.querySelectorAll('a').forEach((link) => {
      link.addEventListener('click', () => {
        setNavOpen(false);
      });
    });

    document.addEventListener('click', (e) => {
      if (!e.target.closest('.site-nav')) {
        setNavOpen(false);
      }
    });

    window.addEventListener('resize', () => {
      if (window.innerWidth > 1080 && navLinks.classList.contains('open')) {
        setNavOpen(false);
      }
    });
  }

  // Graceful fallback for any broken museum archival photograph
  document.addEventListener(
    'error',
    (e) => {
      const img = e.target;
      if (!(img instanceof HTMLImageElement)) return;
      if (img.classList.contains('leaflet-tile') || img.id === 'modal-photo-img') return;
      if (img.dataset.fallbackApplied) return;
      img.dataset.fallbackApplied = '1';
      img.style.display = 'none';
      const parent = img.parentElement;
      if (parent && !parent.querySelector('.media-fallback-box')) {
        parent.classList.add('is-broken-media');
        const fallback = document.createElement('div');
        fallback.className = 'media-fallback-box';
        const badge = document.createElement('span');
        badge.className = 'media-fallback-badge';
        badge.textContent = 'Archival Visual Unavailable';
        const label = document.createElement('span');
        label.style.fontSize = '0.82rem';
        label.textContent = img.getAttribute('alt') || 'Preserved museum record';
        fallback.appendChild(badge);
        fallback.appendChild(label);
        parent.appendChild(fallback);
      }
    },
    true
  );

  // Layout switcher on /models
  const exhibitionList = document.getElementById('exhibition-list');
  const layoutButtons = document.querySelectorAll('[data-layout-mode]');
  if (exhibitionList && layoutButtons.length) {
    layoutButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        layoutButtons.forEach((b) => b.classList.remove('active'));
        btn.classList.add('active');
        if (btn.dataset.layoutMode === 'grid') {
          exhibitionList.classList.add('grid-mode');
        } else {
          exhibitionList.classList.remove('grid-mode');
        }
        window.dispatchEvent(new Event('resize'));
      });
    });
  }

  // Mount Three.js viewers only when present in the page
  if (document.querySelector('[data-glb-viewer]')) {
    loadGlbModule().then((mod) => mod.mountAllGLBViewers(document));
  }

  // Sketchfab iframe loading states
  document.querySelectorAll('.viewer-stage').forEach((stage) => {
    attachIframeLoader(stage);
  });

  // Delegate viewer toolbar interactions
  document.addEventListener('click', async (event) => {
    const btn = event.target.closest('[data-action]');
    if (!btn) return;

    const action = btn.dataset.action;
    const shell = btn.closest('.viewer-shell, .detail-viewer-box');
    const stage = shell ? shell.querySelector('.viewer-stage') : null;

    if (action === 'fullscreen' && (shell || stage)) {
      const fsTarget = shell && shell.classList.contains('viewer-shell') ? shell : stage;
      if (!fsTarget) return;
      if (document.fullscreenElement === fsTarget || document.fullscreenElement === stage) {
        document.exitFullscreen();
      } else if (fsTarget.requestFullscreen) {
        fsTarget.requestFullscreen();
      }
      return;
    }

    if (action === 'reset-camera' && stage) {
      const glbEl = stage.querySelector('[data-glb-viewer]');
      if (glbEl) {
        const viewer = await getLoadedGLBViewer(glbEl);
        if (viewer) viewer.resetCamera();
        return;
      }
      const iframe = stage.querySelector('iframe.sketchfab-iframe');
      if (iframe) {
        const loading = stage.querySelector('.viewer-loading');
        if (loading) loading.classList.remove('is-ready');
        const currentSrc = iframe.getAttribute('src');
        iframe.setAttribute('src', currentSrc);
      }
      return;
    }

    if (action === 'toggle-rotate' && stage) {
      const glbEl = stage.querySelector('[data-glb-viewer]');
      const viewer = await getLoadedGLBViewer(glbEl);
      if (viewer) {
        const active = viewer.toggleAutoRotate();
        btn.classList.toggle('active', active);
      }
      return;
    }

    if (action === 'zoom-in' && stage) {
      const glbEl = stage.querySelector('[data-glb-viewer]');
      const viewer = await getLoadedGLBViewer(glbEl);
      if (viewer) viewer.zoomStep(0.82);
      return;
    }

    if (action === 'zoom-out' && stage) {
      const glbEl = stage.querySelector('[data-glb-viewer]');
      const viewer = await getLoadedGLBViewer(glbEl);
      if (viewer) viewer.zoomStep(1.22);
      return;
    }

    if (action === 'toggle-wireframe' && stage) {
      const glbEl = stage.querySelector('[data-glb-viewer]');
      const viewer = await getLoadedGLBViewer(glbEl);
      if (viewer) {
        const wire = viewer.toggleWireframe();
        btn.classList.toggle('active', wire);
      }
      return;
    }

    if (action === 'switch-engine' && shell) {
      await switchEngine(shell, btn);
      return;
    }

    if (action === 'open-photo-modal') {
      openPhotoModal(btn.dataset.photoSrc, btn.dataset.photoTitle, btn.dataset.photoAttribution, btn);
    }
  });

  // Update fullscreen toggle button labels
  document.addEventListener('fullscreenchange', () => {
    document.querySelectorAll('[data-action="fullscreen"]').forEach((fsBtn) => {
      const shell = fsBtn.closest('.viewer-shell, .detail-viewer-box');
      const isActive =
        Boolean(document.fullscreenElement) &&
        Boolean(shell && (document.fullscreenElement === shell || shell.contains(document.fullscreenElement)));
      fsBtn.classList.toggle('active', isActive);
      fsBtn.setAttribute('aria-pressed', isActive ? 'true' : 'false');
    });
  });

  // Modal Accessibility, Focus Trap & Focus Restoration
  let lastFocusedTrigger = null;

  const getFocusableIn = (root) =>
    Array.from(
      root.querySelectorAll(
        'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'
      )
    ).filter((el) => el.offsetParent !== null || el === document.activeElement);

  const openAccessibleModal = (modalEl, focusTarget, triggerEl) => {
    if (!modalEl) return;
    lastFocusedTrigger = triggerEl || document.activeElement;
    modalEl.classList.add('is-open');
    modalEl.setAttribute('aria-hidden', 'false');
    setTimeout(() => {
      if (focusTarget) focusTarget.focus();
    }, 30);
  };

  const closeAccessibleModal = (modalEl) => {
    if (!modalEl || !modalEl.classList.contains('is-open')) return;
    modalEl.classList.remove('is-open');
    modalEl.setAttribute('aria-hidden', 'true');
    if (lastFocusedTrigger && typeof lastFocusedTrigger.focus === 'function') {
      lastFocusedTrigger.focus();
      lastFocusedTrigger = null;
    }
  };

  const modal = document.getElementById('photo-modal');
  if (modal) {
    modal.addEventListener('click', (e) => {
      if (e.target === modal || e.target.closest('[data-close-modal]')) {
        closeAccessibleModal(modal);
      }
    });
  }

  // Global Museum Search modal
  const searchModal = document.getElementById('search-modal');
  const searchInput = document.getElementById('global-search-input');
  const searchResults = document.getElementById('global-search-results');
  const openSearchBtn = document.querySelector('[data-open-search]');

  const renderSearchMessage = (msg) => {
    if (!searchResults) return;
    searchResults.replaceChildren();
    const box = document.createElement('div');
    box.className = 'search-status-msg';
    box.textContent = msg;
    searchResults.appendChild(box);
  };

  if (searchModal && searchInput && searchResults && openSearchBtn) {
    openSearchBtn.addEventListener('click', () => {
      setNavOpen(false);
      if (!searchInput.value.trim()) {
        renderSearchMessage('Enter at least 1 character to search weapons, warriors, forts, or battles.');
      }
      openAccessibleModal(searchModal, searchInput, openSearchBtn);
    });

    searchModal.addEventListener('click', (e) => {
      if (e.target === searchModal || e.target.closest('[data-close-search]')) {
        closeAccessibleModal(searchModal);
      }
    });

    let debounceTimer = null;
    let activeController = null;
    searchInput.addEventListener('input', () => {
      clearTimeout(debounceTimer);
      if (activeController) {
        activeController.abort();
        activeController = null;
      }
      const q = searchInput.value.trim();
      if (!q) {
        renderSearchMessage('Enter at least 1 character to search weapons, warriors, forts, or battles.');
        return;
      }
      renderSearchMessage('Searching museum archive...');
      debounceTimer = setTimeout(async () => {
        activeController = new AbortController();
        try {
          const resp = await fetch(`/api/search?q=${encodeURIComponent(q)}`, {
            signal: activeController.signal,
          });
          if (!resp.ok) {
            renderSearchMessage('Unable to search museum archive right now. Please try again.');
            return;
          }
          const data = await resp.json();
          if (!data.results || !data.results.length) {
            renderSearchMessage(`No historical exhibits found matching "${q}".`);
            return;
          }
          searchResults.replaceChildren();
          data.results.forEach((item) => {
            const card = document.createElement('a');
            card.href = item.url || '#';
            card.className = 'search-result-card';

            const left = document.createElement('div');
            const titleEl = document.createElement('div');
            titleEl.className = 'search-result-title';
            titleEl.textContent = item.title || 'Museum Exhibit';
            left.appendChild(titleEl);
            if (item.subtitle) {
              const metaEl = document.createElement('div');
              metaEl.className = 'search-result-meta';
              metaEl.textContent = item.subtitle;
              left.appendChild(metaEl);
            }

            const badgeEl = document.createElement('span');
            badgeEl.className = 'search-result-type';
            badgeEl.textContent = item.type || 'Archive';

            card.appendChild(left);
            card.appendChild(badgeEl);
            card.addEventListener('click', () => closeAccessibleModal(searchModal));
            searchResults.appendChild(card);
          });
        } catch (err) {
          if (err && err.name === 'AbortError') return;
          renderSearchMessage('Network error while searching museum archive. Please try again.');
        }
      }, 180);
    });
  }

  document.addEventListener('keydown', (e) => {
    const activeModal = document.querySelector('.modal-backdrop.is-open');
    if (e.key === 'Escape') {
      if (activeModal) {
        closeAccessibleModal(activeModal);
        return;
      }
      if (navLinks && navLinks.classList.contains('open')) {
        setNavOpen(false);
        if (navToggle) navToggle.focus();
      }
      return;
    }

    if (e.key === 'Tab' && activeModal) {
      const focusables = getFocusableIn(activeModal);
      if (!focusables.length) return;
      const first = focusables[0];
      const last = focusables[focusables.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    }
  });

  function openPhotoModal(src, title, attribution, triggerEl) {
    if (!modal || !src) return;
    modal.querySelector('#modal-photo-title').textContent = title || 'Archival Photograph';
    const img = modal.querySelector('#modal-photo-img');
    img.src = src;
    img.alt = title || 'Historical museum photograph';
    modal.querySelector('#modal-photo-attribution').textContent = attribution || '';
    const closeBtn = modal.querySelector('[data-close-modal]');
    openAccessibleModal(modal, closeBtn, triggerEl);
  }
}

if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', initMuseumUI);
} else {
  initMuseumUI();
}

function attachIframeLoader(stage) {
  const iframe = stage.querySelector('iframe.sketchfab-iframe');
  const loading = stage.querySelector('.viewer-loading');
  if (!iframe || !loading) return;

  const markReady = () => loading.classList.add('is-ready');
  iframe.addEventListener('load', markReady);
  // Safety fallback in case cross-origin embed delays onload signal
  setTimeout(markReady, 4500);
}

async function switchEngine(shell, btn) {
  const stage = shell.querySelector('.viewer-stage');
  if (!stage) return;

  const current = stage.dataset.activeMethod;
  const sketchfabUrl = stage.dataset.sketchfabUrl;
  const glbUrl = stage.dataset.glbUrl;
  const title = stage.dataset.title || '3D Artifact';
  const nextMethod = current === 'sketchfab' ? 'local_glb' : 'sketchfab';

  if (nextMethod === 'local_glb' && !glbUrl) return;
  if (nextMethod === 'sketchfab' && !sketchfabUrl) return;

  // Clean up existing GLB renderer if switching away
  const oldGlb = stage.querySelector('[data-glb-viewer]');
  if (oldGlb) {
    const oldViewer = await getLoadedGLBViewer(oldGlb);
    if (oldViewer) oldViewer.dispose();
  }

  stage.innerHTML = `
    <div class="viewer-loading">
      <div class="loader-ring"></div>
      <div class="viewer-loading-text">Initializing 3D Specimen <span class="viewer-progress"></span></div>
    </div>
  `;

  if (nextMethod === 'local_glb') {
    const glbDiv = document.createElement('div');
    glbDiv.className = 'glb-stage';
    glbDiv.dataset.glbViewer = '';
    glbDiv.dataset.modelUrl = glbUrl;
    glbDiv.dataset.title = title;
    stage.appendChild(glbDiv);

    const hint = document.createElement('div');
    hint.className = 'viewer-hint-pill';
    hint.textContent = 'Drag to rotate 360° · Scroll or pinch to zoom · Right-drag to pan';
    stage.appendChild(hint);

    stage.dataset.activeMethod = 'local_glb';
    btn.textContent = 'Switch to Sketchfab Embed';
    toggleGlbControls(shell, true);
    const glbMod = await loadGlbModule();
    glbMod.mountAllGLBViewers(stage);
  } else {
    const iframe = document.createElement('iframe');
    iframe.className = 'sketchfab-iframe';
    iframe.title = `${title} — Interactive 3D Model`;
    iframe.src = `${sketchfabUrl}?ui_theme=dark&ui_hint=2&dnt=1`;
    iframe.allow = 'autoplay; fullscreen; xr-spatial-tracking';
    iframe.allowFullscreen = true;
    stage.appendChild(iframe);

    stage.dataset.activeMethod = 'sketchfab';
    btn.textContent = 'Switch to Local GLB';
    toggleGlbControls(shell, false);
    attachIframeLoader(stage);
  }

  const engineLabel = shell.querySelector('.engine-tag');
  if (engineLabel) {
    engineLabel.textContent = nextMethod === 'local_glb' ? 'Three.js Local GLB' : 'Sketchfab Interactive 3D';
  }
}

function toggleGlbControls(shell, show) {
  shell.querySelectorAll('[data-glb-only]').forEach((el) => {
    el.style.display = show ? 'inline-flex' : 'none';
  });
}

// Note: openPhotoModal is scoped inside DOMContentLoaded above to access modal focus management
