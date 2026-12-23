/* Angelina Strelow · Seite «Stimmen» · Runde 3: Nachschenken. Das Foto steigt im Rahmen herauf, sobald der Rahmen ins Bild kommt. */
(function () {
  'use strict';
  var r = [].slice.call(document.querySelectorAll('[data-nach]'));
  if (!r.length) return;
  if (!('IntersectionObserver' in window)) { r.forEach(function (f) { f.classList.add('da'); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.classList.add('da'); });
  }, { rootMargin: '0px 0px -12% 0px' });
  r.forEach(function (f) { io.observe(f); });
})();
