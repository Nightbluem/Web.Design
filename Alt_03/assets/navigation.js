(() => {
  const header = document.querySelector('.bim-header');
  const nav = document.querySelector('#bim-nav');
  const toggle = header.querySelector('.bim-toggle');
  const shade = document.querySelector('.mega-shade');
  const items = [...nav.querySelectorAll('details')];
  const compact = matchMedia('(max-width: 1000px)');
  let hoverItem;
  let closeTimer;

  function openItem(item) {
    clearTimeout(closeTimer);
    for (const menu of items) menu.open = menu === item;
    shade.hidden = !item || compact.matches;
  }

  function closeNav() {
    openItem(null);
    hoverItem = null;
    nav.classList.remove('is-open');
    toggle.setAttribute('aria-expanded', 'false');
  }

  header.classList.add('nav-ready');
  for (const item of items) {
    const trigger = item.querySelector('summary');
    trigger.addEventListener('pointerenter', event => {
      if (compact.matches || event.pointerType !== 'mouse') return;
      clearTimeout(closeTimer);
      if (item.open) return;
      hoverItem = item;
      openItem(item);
    });
    trigger.addEventListener('click', event => {
      event.preventDefault();
      const keepOpen = event.detail && item === hoverItem;
      openItem(item.open && !keepOpen ? null : item);
      hoverItem = null;
    });
  }
  nav.addEventListener('pointerenter', () => clearTimeout(closeTimer));
  nav.addEventListener('pointerleave', () => {
    if (hoverItem && !compact.matches) closeTimer = setTimeout(closeNav, 200);
  });
  toggle.addEventListener('click', () => {
    if (nav.classList.contains('is-open')) closeNav();
    else {
      nav.classList.add('is-open');
      toggle.setAttribute('aria-expanded', 'true');
    }
  });
  document.addEventListener('pointerdown', event => {
    if (!header.contains(event.target)) closeNav();
  });
  document.addEventListener('focusin', event => {
    if (!header.contains(event.target)) closeNav();
    else if (!nav.contains(event.target)) openItem(null);
    else if (items.some(item => item.open && !item.contains(event.target))) openItem(null);
  });
  document.addEventListener('keydown', event => {
    if (event.key !== 'Escape') return;
    const active = items.find(item => item.open);
    if (active) {
      openItem(null);
      hoverItem = null;
      active.querySelector('summary').focus();
    } else if (nav.classList.contains('is-open')) {
      closeNav();
      toggle.focus();
    }
  });
  compact.addEventListener('change', closeNav);
  window.addEventListener('pageshow', closeNav);
})();
