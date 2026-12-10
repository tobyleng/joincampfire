// Shared by every page: the header gains a hairline once the page scrolls, and on narrow screens
// the section links fold into one menu button.
(() => {
  const head = document.querySelector('.site-head');
  if (!head) return;
  const onScroll = () => head.classList.toggle('scrolled', scrollY > 8);
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const btn = head.querySelector('.menu-btn');
  if (!btn) return;
  const setOpen = open => {
    head.classList.toggle('menu-open', open);
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
  };
  btn.addEventListener('click', () => setOpen(!head.classList.contains('menu-open')));
  // picking a link, pressing Esc or tapping outside closes it
  head.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => setOpen(false)));
  addEventListener('keydown', e => { if (e.key === 'Escape' && head.classList.contains('menu-open')) { setOpen(false); btn.focus(); } });
  addEventListener('pointerdown', e => { if (head.classList.contains('menu-open') && !head.contains(e.target)) setOpen(false); });
  addEventListener('resize', () => { if (innerWidth > 900) setOpen(false); });
})();
