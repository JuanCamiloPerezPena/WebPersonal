(function () {
  'use strict';

  let bgRaf, loaderRaf, expRaf;
  const expBoxes = [], expCanvases = [], expCards = [], expParticleSets = [];

  // ── Init ────────────────────────────────────────────────────────────────

  function init() {
    setupRevealObserver();
    startBgCanvas();
    startLoader();

    const expSection = document.getElementById('exp-section');
    let scrollTicking = false;
    window.addEventListener('scroll', function () {
      if (scrollTicking) return;
      scrollTicking = true;
      requestAnimationFrame(function () {
        updateExpProgress(expSection);
        scrollTicking = false;
      });
    }, { passive: true });

    // Collect experience card DOM nodes
    document.querySelectorAll('[data-reveal^="exp-"]').forEach(function (wrapper, i) {
      expBoxes[i] = wrapper.querySelector('.exp-box');
      expCanvases[i] = wrapper.querySelector('.exp-canvas');
      expCards[i] = wrapper.querySelector('.exp-card');
    });

    startExpParticles();
  }

  // ── Section reveal observer ──────────────────────────────────────────────

  function setupRevealObserver() {
    const observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        const id = entry.target.getAttribute('data-reveal');
        entry.target.classList.add('is-visible');
        // Activate timeline dot for experience cards
        const dot = entry.target.querySelector('.exp-dot');
        if (dot) dot.classList.add('active');
      });
    }, { threshold: 0.15 });

    setTimeout(function () {
      document.querySelectorAll('[data-reveal]').forEach(function (el) {
        observer.observe(el);
      });
    }, 50);
  }

  // ── Experience progress bar ──────────────────────────────────────────────

  function updateExpProgress(section) {
    if (!section) return;
    const rect = section.getBoundingClientRect();
    const vh = window.innerHeight;
    let p = (vh * 0.85 - rect.top) / ((rect.height - vh * 0.3) || 1);
    p = Math.max(0, Math.min(1, p));
    const bar = document.getElementById('exp-progress');
    if (bar) bar.style.height = (p * 100) + '%';
  }

  // ── Experience card particles ────────────────────────────────────────────

  function startExpParticles() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);

    (function loop() {
      const vh = window.innerHeight;
      for (let i = 0; i < expBoxes.length; i++) {
        const box = expBoxes[i];
        const canvas = expCanvases[i];
        const card = expCards[i];
        if (!box || !canvas || !card) continue;

        const rect = box.getBoundingClientRect();
        const centerY = rect.top + rect.height / 2;
        const dist = Math.abs(centerY - vh / 2);
        let progress = 1 - dist / (vh * 0.55);
        progress = Math.max(0, Math.min(1, progress));
        const eased = progress * progress * (3 - 2 * progress);

        card.style.opacity = eased;
        card.style.transform = 'translateY(' + ((1 - eased) * 24) + 'px)';

        const w = Math.max(1, Math.round(rect.width) + 80);
        const h = Math.max(1, Math.round(rect.height) + 80);
        if (canvas._w !== w || canvas._h !== h) {
          canvas.width = w * dpr;
          canvas.height = h * dpr;
          canvas.style.width = w + 'px';
          canvas.style.height = h + 'px';
          canvas.getContext('2d').setTransform(dpr, 0, 0, dpr, 0, 0);
          canvas._w = w;
          canvas._h = h;
          expParticleSets[i] = Array.from({ length: 36 }, function () {
            return {
              x: Math.random() * (w - 80) + 40,
              y: Math.random() * (h - 80) + 40,
              angle: Math.random() * Math.PI * 2,
              dist: 20 + Math.random() * 70,
              r: 1 + Math.random() * 1.3
            };
          });
        }

        const ctx = canvas.getContext('2d');
        ctx.clearRect(0, 0, canvas._w, canvas._h);
        const scatter = 1 - eased;
        if (scatter > 0.01) {
          ctx.fillStyle = 'rgba(145,132,217,' + (scatter * 0.85) + ')';
          (expParticleSets[i] || []).forEach(function (p) {
            const x = p.x + Math.cos(p.angle) * p.dist * scatter;
            const y = p.y + Math.sin(p.angle) * p.dist * scatter;
            ctx.beginPath();
            ctx.arc(x, y, p.r, 0, Math.PI * 2);
            ctx.fill();
          });
        }
      }
      expRaf = requestAnimationFrame(loop);
    })();
  }

  // ── Background canvas (floating node graph) ──────────────────────────────

  function startBgCanvas() {
    const canvas = document.getElementById('bg-canvas');
    if (!canvas) { setTimeout(startBgCanvas, 50); return; }
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    let w, h, nodes;

    function resize() {
      w = window.innerWidth;
      h = window.innerHeight;
      canvas.width = w * dpr;
      canvas.height = h * dpr;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      const count = Math.round((w * h) / 26000);
      nodes = Array.from({ length: count }, function (_, i) {
        return {
          x: Math.random() * w,
          y: Math.random() * h,
          vx: (Math.random() - 0.5) * 0.2,
          vy: (Math.random() - 0.5) * 0.2,
          accent: i % 5 === 0
        };
      });
    }
    resize();
    window.addEventListener('resize', resize);

    (function loop() {
      ctx.clearRect(0, 0, w, h);
      const scrollFrac = Math.min(1, (window.scrollY || 0) / ((document.body.scrollHeight - window.innerHeight) || 1));

      nodes.forEach(function (n) {
        n.x += n.vx; n.y += n.vy;
        if (n.x < 0 || n.x > w) n.vx *= -1;
        if (n.y < 0 || n.y > h) n.vy *= -1;
      });

      for (let i = 0; i < nodes.length; i++) {
        for (let j = i + 1; j < nodes.length; j++) {
          const dx = nodes[i].x - nodes[j].x;
          const dy = nodes[i].y - nodes[j].y;
          const d = Math.sqrt(dx * dx + dy * dy);
          if (d < 130) {
            ctx.strokeStyle = 'rgba(147,151,171,' + (0.14 * (1 - d / 130)) + ')';
            ctx.lineWidth = 1;
            ctx.beginPath();
            ctx.moveTo(nodes[i].x, nodes[i].y);
            ctx.lineTo(nodes[j].x, nodes[j].y);
            ctx.stroke();
          }
        }
      }

      nodes.forEach(function (n) {
        const alpha = n.accent ? 0.3 + scrollFrac * 0.5 : 0.18;
        ctx.fillStyle = n.accent
          ? 'rgba(145,132,217,' + alpha + ')'
          : 'rgba(147,151,171,' + alpha + ')';
        ctx.beginPath();
        ctx.arc(n.x, n.y, 1.4, 0, Math.PI * 2);
        ctx.fill();
      });

      bgRaf = requestAnimationFrame(loop);
    })();
  }

  // ── Loader canvas (JCP particle assembly) ───────────────────────────────

  function startLoader() {
    const canvas = document.getElementById('loader-canvas');
    if (!canvas) { setTimeout(startLoader, 50); return; }
    const ctx = canvas.getContext('2d');
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = window.innerWidth, h = window.innerHeight;
    canvas.width = w * dpr;
    canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);

    // Rasterize "JCP" text into a point cloud
    const off = document.createElement('canvas');
    off.width = 640; off.height = 220;
    const octx = off.getContext('2d');
    octx.fillStyle = '#fff';
    octx.font = '500 170px "Inter", sans-serif';
    octx.textAlign = 'center';
    octx.textBaseline = 'middle';
    octx.fillText('JCP', off.width / 2, off.height / 2);
    const imgData = octx.getImageData(0, 0, off.width, off.height).data;
    const pts = [];
    for (let y = 0; y < off.height; y += 5) {
      for (let x = 0; x < off.width; x += 5) {
        if (imgData[(y * off.width + x) * 4 + 3] > 128) pts.push({ x: x, y: y });
      }
    }

    const scale = Math.min(w / off.width, h / off.height) * 0.8;
    const offsetX = w / 2 - (off.width * scale) / 2;
    const offsetY = h / 2 - (off.height * scale) / 2;
    const targets = pts.map(function (p) {
      return { x: p.x * scale + offsetX, y: p.y * scale + offsetY };
    });
    const loaderNodes = targets.map(function (t) {
      const angle = Math.random() * Math.PI * 2;
      const d = Math.max(w, h) * (0.6 + Math.random() * 0.5);
      return { x: w / 2 + Math.cos(angle) * d, y: h / 2 + Math.sin(angle) * d, tx: t.x, ty: t.y };
    });

    const ASSEMBLE = 1300, HOLD = 500, FADE = 500;
    const ease = function (x) { return 1 - Math.pow(1 - x, 3); };
    const loader = document.getElementById('loader');
    const start = performance.now();

    (function loop(now) {
      const elapsed = now - start;
      ctx.clearRect(0, 0, w, h);
      const et = ease(Math.min(1, elapsed / ASSEMBLE));
      ctx.fillStyle = '#9184d9';
      loaderNodes.forEach(function (n) {
        const x = n.x + (n.tx - n.x) * et;
        const y = n.y + (n.ty - n.y) * et;
        ctx.beginPath();
        ctx.arc(x, y, 1.7, 0, Math.PI * 2);
        ctx.fill();
      });

      if (elapsed < ASSEMBLE + HOLD + FADE) {
        loaderRaf = requestAnimationFrame(loop);
      } else {
        if (loader) {
          loader.style.opacity = '0';
          loader.style.pointerEvents = 'none';
        }
      }
    })(performance.now());
  }

  // ── Boot ─────────────────────────────────────────────────────────────────

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
