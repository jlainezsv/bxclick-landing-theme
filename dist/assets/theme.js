(() => {
  // Carry campaign attribution within this navigation, without stored identifiers.
  const campaign = new URLSearchParams(location.search);
  const clickIds = new Set(['gclid', 'gbraid', 'wbraid', 'dclid', 'msclkid', 'fbclid', 'ttclid']);
  document.querySelectorAll('a[data-registration]').forEach((link) => {
    const target = new URL(link.href);
    for (const [key, value] of campaign) {
      if ((key.startsWith('utm_') || clickIds.has(key)) && !target.searchParams.has(key)) {
        target.searchParams.set(key, value);
      }
    }
    link.href = target.href;
  });

  document.querySelectorAll('[data-mobile-menu]').forEach((menu) => {
    const summary = menu.querySelector('summary');
    menu.addEventListener('click', (event) => {
      if (event.target.closest('a')) menu.open = false;
    });
    menu.addEventListener('keydown', (event) => {
      if (event.key === 'Escape' && menu.open) {
        menu.open = false;
        summary.focus();
      }
    });
    document.addEventListener('click', (event) => {
      if (menu.open && !menu.contains(event.target)) menu.open = false;
    });
  });

  if (!window.gsap) return;
  const tokens = getComputedStyle(document.documentElement);
  const timing = (key) => parseFloat(tokens.getPropertyValue(key));
  const ease = tokens.getPropertyValue('--ease-reveal').trim();
  if (window.ScrollTrigger) gsap.registerPlugin(ScrollTrigger);
  gsap.matchMedia().add('(prefers-reduced-motion: no-preference)', () => {
    gsap.from('[data-motion="hero"]', {
      y: 18, duration: timing('--motion-hero'), ease, stagger: timing('--motion-stagger'),
      clearProps: 'transform'
    });
    if (!window.ScrollTrigger) return;
    document.querySelectorAll('[data-motion-group]').forEach((group) => {
      const items = group.querySelectorAll('[data-motion="reveal"]');
      if (!items.length) return;
      gsap.from(items, {
        y: 18, opacity: 0.88, duration: timing('--motion-reveal'), ease,
        stagger: timing('--motion-stagger'), clearProps: 'transform,opacity',
        scrollTrigger: {trigger: group, start: 'top 90%', once: true}
      });
    });
  });
})();
