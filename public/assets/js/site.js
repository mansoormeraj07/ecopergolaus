/* Eco Pergola — small, dependency-free interactions */
(function () {
  var d = document, w = window, root = d.documentElement;
  var reduce = w.matchMedia && w.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Hero louvres open on load
  w.addEventListener('load', function () { d.body.classList.add('is-loaded'); });
  setTimeout(function () { d.body.classList.add('is-loaded'); }, 1800);

  // Header: solid after scroll, hide on scroll down
  var header = d.querySelector('.site-header'), lastY = 0;
  function onScroll() {
    var y = w.scrollY;
    if (header) {
      header.classList.toggle('is-solid', y > 40);
      header.classList.toggle('is-hidden', y > 400 && y > lastY && !d.querySelector('.drawer.open'));
    }
    lastY = y;
  }
  w.addEventListener('scroll', onScroll, { passive: true }); onScroll();

  // Drawer
  var drawer = d.getElementById('drawer');
  d.querySelectorAll('[data-drawer]').forEach(function (b) {
    b.addEventListener('click', function () {
      var open = drawer.classList.toggle('open');
      drawer.setAttribute('aria-hidden', open ? 'false' : 'true');
      d.querySelectorAll('.burger').forEach(function (x) { x.setAttribute('aria-expanded', open); });
      d.body.style.overflow = open ? 'hidden' : '';
    });
  });

  // Split headings into lines-of-words for the mask reveal
  d.querySelectorAll('[data-lines]').forEach(function (el) {
    var html = el.innerHTML.split(/<br\s*\/?>/i);
    el.innerHTML = html.map(function (part, i) {
      return '<span class="ln" style="--i:' + i + '"><span>' + part.trim() + '</span></span>';
    }).join('');
    el.classList.add('lines');
  });

  // Statement: words light up as you scroll
  var statements = d.querySelectorAll('.statement');
  statements.forEach(function (el) {
    var words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(function (t) { return '<span class="w">' + t + '</span>'; }).join(' ');
  });

  // Reveal on view
  var io = 'IntersectionObserver' in w ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
    });
  }, { rootMargin: '0px 0px -12% 0px', threshold: 0.05 }) : null;
  d.querySelectorAll('[data-reveal], .reveal-img, .lines').forEach(function (el) {
    if (io && !reduce) io.observe(el); else el.classList.add('in');
  });

  // Counters
  var cio = 'IntersectionObserver' in w ? new IntersectionObserver(function (entries) {
    entries.forEach(function (e) {
      if (!e.isIntersecting) return;
      var el = e.target, end = parseInt(el.getAttribute('data-count'), 10), suf = el.getAttribute('data-suffix') || '', t0 = null;
      cio.unobserve(el);
      if (reduce) { el.textContent = end + suf; return; }
      function step(ts) {
        if (!t0) t0 = ts;
        var p = Math.min((ts - t0) / 1600, 1), v = Math.round(end * (1 - Math.pow(1 - p, 3)));
        el.textContent = v + suf;
        if (p < 1) requestAnimationFrame(step);
      }
      requestAnimationFrame(step);
    });
  }, { threshold: 0.6 }) : null;
  d.querySelectorAll('[data-count]').forEach(function (el) { cio ? cio.observe(el) : 0; });

  // Scroll-driven bits (parallax, statement words, process progress)
  var parallax = d.querySelectorAll('.parallax img');
  var steps = d.querySelector('.steps');
  var ticking = false;
  function frame() {
    ticking = false;
    var vh = w.innerHeight;
    if (!reduce) parallax.forEach(function (img) {
      var r = img.parentNode.getBoundingClientRect();
      if (r.bottom < 0 || r.top > vh) return;
      var p = (r.top + r.height / 2 - vh / 2) / vh;
      img.style.transform = 'translate3d(0,' + (p * -8).toFixed(2) + '%,0) scale(1.15)';
    });
    statements.forEach(function (el) {
      var r = el.getBoundingClientRect(), ws = el.querySelectorAll('.w');
      var p = Math.min(Math.max((vh * 0.85 - r.top) / (r.height + vh * 0.35), 0), 1);
      var n = Math.round(p * ws.length);
      ws.forEach(function (x, i) { x.classList.toggle('on', i < n); });
    });
    if (steps) {
      var r = steps.getBoundingClientRect();
      var p = Math.min(Math.max((vh * 0.6 - r.top) / r.height, 0), 1);
      steps.style.setProperty('--prog', (p * 100).toFixed(1) + '%');
      steps.querySelectorAll('.step').forEach(function (s) {
        s.classList.toggle('on', s.getBoundingClientRect().top < vh * 0.6);
      });
    }
  }
  w.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(frame); } }, { passive: true });
  frame();

  // Interactive louvre demo
  var range = d.getElementById('blade');
  if (range) {
    var stage = d.querySelector('.demo-stage'), read = d.getElementById('blade-read'), note = d.getElementById('blade-note');
    var notes = [
      [0, 'Closed. Full shade, and light rain runs into the hidden gutters.'],
      [30, 'Partly open. Filtered light with a breeze through the roof.'],
      [70, 'Open. Air moves freely and warm air escapes upward.'],
      [110, 'Fully rotated. Winter sun reaches the terrace.']
    ];
    function setBlade() {
      var v = +range.value;
      d.querySelectorAll('.demo-roof i').forEach(function (b) { b.style.transform = 'rotate(' + v + 'deg)'; });
      stage.style.setProperty('--rays', Math.sin(Math.min(v, 90) / 90 * Math.PI / 2).toFixed(2));
      stage.style.setProperty('--shade', (0.55 - v / 135 * 0.45).toFixed(2));
      read.textContent = v + '°';
      var t = notes[0][1]; notes.forEach(function (n) { if (v >= n[0]) t = n[1]; });
      note.textContent = t;
    }
    range.addEventListener('input', setBlade); setBlade();
    // auto-demo once when in view
    if (!reduce && 'IntersectionObserver' in w) {
      var dio = new IntersectionObserver(function (es) {
        if (!es[0].isIntersecting) return; dio.disconnect();
        var v = 0, up = true, loops = 0;
        var t = setInterval(function () {
          v += up ? 3 : -3; if (v >= 120) up = false; if (v <= 0) { up = true; loops++; }
          range.value = v; setBlade(); if (loops >= 1) clearInterval(t);
        }, 30);
        range.addEventListener('pointerdown', function () { clearInterval(t); }, { once: true });
      }, { threshold: 0.5 });
      dio.observe(stage);
    }
  }

  // Contact form (progressive enhancement)
  d.querySelectorAll('form[data-ajax]').forEach(function (f) {
    var ts = f.querySelector('[name=ts]'); if (ts) ts.value = Date.now();
    f.addEventListener('submit', function (ev) {
      if (!w.fetch || !w.FormData) return;
      ev.preventDefault();
      var st = f.querySelector('.form-status'), btn = f.querySelector('button[type=submit]');
      st.className = 'form-status'; st.textContent = 'Sending…'; btn.disabled = true;
      fetch(f.action, { method: 'POST', body: new FormData(f), headers: { 'Accept': 'application/json' } })
        .then(function (r) { return r.json(); })
        .then(function (j) {
          if (j.ok) {
            st.className = 'form-status ok'; st.textContent = 'Thank you. Your enquiry has been sent and our team will reply shortly.';
            f.reset();
            if (w.gtag) w.gtag('event', 'generate_lead');
          } else { throw new Error(j.error || 'error'); }
        })
        .catch(function (e) {
          st.className = 'form-status err';
          st.innerHTML = (e && e.message && e.message !== 'error' ? e.message + ' ' : 'Something went wrong. ') + 'Please message us on <a href="https://wa.me/971553399107">WhatsApp</a> instead.';
        })
        .then(function () { btn.disabled = false; });
    });
  });

  // Year
  d.querySelectorAll('[data-year]').forEach(function (e) { e.textContent = new Date().getFullYear(); });
})();
