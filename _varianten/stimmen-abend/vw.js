/* Angelina Strelow · «Ein Abend» · Runde 3: Hereinkommen nach der Uhr, Bild wählen, Stationen aufklappen. */
(function () {
  'use strict';
  var $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };
  var ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
  $$('[data-v]').forEach(function (el) {
    if (ruhig || !('IntersectionObserver' in window)) { el.classList.add('da'); return; }
    var io = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { io.disconnect(); el.classList.add('da'); } }, { rootMargin: '0px 0px -12% 0px' }); io.observe(el);
  });
  function zeige(l, i) { l.forEach(function (x, j) { x.classList.toggle('ist', j === i); }); }
  /* Galerie: Station wählen, grosses Bild und Zeile wechseln */
  $$('[data-wahl]').forEach(function (g) {
    var knoepfe = $$('[data-i]', g), bilder = $$('.vw04__b img', g), zeilen = $$('.vw04__z > span', g);
    knoepfe.forEach(function (k) {
      var los = function () { var i = +k.dataset.i; zeige(knoepfe, i); zeige(bilder, i); zeige(zeilen, i); };
      k.addEventListener('click', los); k.addEventListener('mouseenter', los);
    });
  });
  /* Stationen aufklappen: immer eine offen */
  $$('[data-klapp]').forEach(function (l) {
    var z = $$('.vw11__e', l);
    z.forEach(function (e) { e.querySelector('button').addEventListener('click', function () { zeige(z, z.indexOf(e)); }); });
  });
})();
