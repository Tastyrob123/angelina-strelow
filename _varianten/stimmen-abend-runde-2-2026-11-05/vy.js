/* Angelina Strelow · «Ein Abend» · Runde 2: Hereinkommen nach der Uhr, Kino, Bild an der Maus, Erzählen beim Lesen, Kontaktbogen. */
(function () {
  'use strict';
  var $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };
  var ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var sicht = function (el, an, aus, rm) { if (!('IntersectionObserver' in window)) { an(); return; }
    new IntersectionObserver(function (es) { es[0].isIntersecting ? an() : aus && aus(); }, { rootMargin: rm || '0px' }).observe(el); };

  /* [data-v] bekommt «da», sobald es ins Bild kommt */
  $$('[data-v]').forEach(function (el) {
    if (ruhig || !('IntersectionObserver' in window)) { el.classList.add('da'); return; }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); el.classList.add('da'); } }, { rootMargin: '0px 0px -12% 0px' }); io.observe(el);
  });

  /* Wechsler: zeigt Nummer i in einer Gruppe */
  function zeige(liste, i) { liste.forEach(function (x, j) { x.classList.toggle('an', j === i); }); }

  /* Kino: Untertitel und Bild wechseln alle 5,5 s, nur im Bild */
  $$('[data-kino]').forEach(function (k) {
    var s = $$('.vy05__s span', k), b = $$('.vy05__b img', k), i = 0, uhr = 0;
    sicht(k, function () { if (uhr || ruhig) return; uhr = setInterval(function () { i = (i + 1) % s.length; zeige(s, i); zeige(b, i); }, 5500); },
      function () { clearInterval(uhr); uhr = 0; });
  });

  /* Bild an der Maus: gleitet weich hinter dem Zeiger her (nur transform) */
  $$('[data-folge]').forEach(function (l) {
    var box = l.parentNode.querySelector('.vy06__f'), bilder = $$('img', box), x = 0, y = 0, zx = 0, zy = 0, lauf = 0;
    if (!box || matchMedia('(hover: none)').matches) return;
    function tick() { x += (zx - x) * .14; y += (zy - y) * .14; box.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)';
      lauf = (Math.abs(zx - x) > .3 || Math.abs(zy - y) > .3) ? requestAnimationFrame(tick) : 0; }
    l.addEventListener('mousemove', function (ev) { zx = ev.clientX + 28; zy = ev.clientY - box.offsetHeight / 2; if (!lauf) lauf = requestAnimationFrame(tick); });
    $$('li', l).forEach(function (li) {
      li.addEventListener('mouseenter', function (ev) { if (!box.classList.contains('an')) { x = zx = ev.clientX + 28; y = zy = ev.clientY - box.offsetHeight / 2; box.style.transform = 'translate3d(' + x + 'px,' + y + 'px,0)'; }
        zeige(bilder, +li.dataset.i); box.classList.add('an'); l.classList.add('wahl'); $$('li', l).forEach(function (o) { o.classList.toggle('an', o === li); }); });
    });
    l.addEventListener('mouseleave', function () { box.classList.remove('an'); l.classList.remove('wahl'); $$('li', l).forEach(function (o) { o.classList.remove('an'); }); });
  });

  /* Erzählt beim Lesen: der Satz in der Bildschirmmitte bestimmt das Bild */
  $$('[data-bilder]').forEach(function (b) {
    var bilder = $$('img', b), schritte = $$('[data-schritt]', b.closest('section'));
    if (!('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { var i = +e.target.dataset.schritt; zeige(bilder, i); zeige(schritte, i); } }); }, { rootMargin: '-45% 0px -45% 0px' });
    schritte.forEach(function (s) { io.observe(s); }); zeige(schritte, 0);
  });

  /* Kontaktbogen: immer ein Bild farbig, wandert weiter */
  $$('[data-bogen]').forEach(function (k) {
    var f = $$('.vy11__f', k), i = 0, uhr = 0; zeige(f, 0);
    sicht(k, function () { if (uhr || ruhig) return; uhr = setInterval(function () { i = (i + 1) % f.length; zeige(f, i); }, 2600); }, function () { clearInterval(uhr); uhr = 0; });
  });
})();
