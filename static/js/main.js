/* ════════════════════════════════
   Dance Verse  —  main.js
   ════════════════════════════════ */

// ── Cursor Glow ───────────────────────────────────────────────────────────────
const glow = document.getElementById('cursor-glow');
if (glow) {
  document.addEventListener('mousemove', e => {
    glow.style.left = e.clientX + 'px';
    glow.style.top  = e.clientY + 'px';
  });
}

// ── Navbar scroll effect ──────────────────────────────────────────────────────
const navbar = document.getElementById('navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 40);
  });
}

// ── Mobile hamburger menu ─────────────────────────────────────────────────────
const hamburger = document.getElementById('hamburger');
const navLinks  = document.getElementById('nav-links');
if (hamburger && navLinks) {
  hamburger.addEventListener('click', () => {
    navLinks.classList.toggle('open');
    // Animate hamburger bars
    const bars = hamburger.querySelectorAll('span');
    navLinks.classList.contains('open')
      ? (bars[0].style.transform='rotate(45deg) translate(5px,5px)',
         bars[1].style.opacity='0',
         bars[2].style.transform='rotate(-45deg) translate(5px,-5px)')
      : (bars[0].style.transform='',
         bars[1].style.opacity='',
         bars[2].style.transform='');
  });
}

// ── Scroll Reveal ─────────────────────────────────────────────────────────────
const revealObserver = new IntersectionObserver(
  entries => entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.classList.add('visible');
      revealObserver.unobserve(e.target);
    }
  }),
  { threshold: 0.12 }
);
document.querySelectorAll('.reveal').forEach((el, i) => {
  el.style.transitionDelay = (i % 4) * 0.1 + 's';
  revealObserver.observe(el);
});

// ── Auto-dismiss flash messages after 4s ─────────────────────────────────────
document.querySelectorAll('.flash').forEach(f => {
  setTimeout(() => f.remove(), 4000);
});
