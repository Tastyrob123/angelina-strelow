/* Angelina Strelow · Stimmen gemeinsam · Fassungen: Hereinkommen nach der Uhr ([data-v] bekommt «da»), Band zum Blättern. */
(function () {
  'use strict';
  var $$ = function (s) { return [].slice.call(document.querySelectorAll(s)); };
  var el = $$('[data-v]');
  if (matchMedia('(prefers-reduced-motion: reduce)').matches || !('IntersectionObserver' in window)) el.forEach(function (x) { x.classList.add('da'); });
  else { var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { io.unobserve(e.target); e.target.classList.add('da'); } }); }, { rootMargin: '0px 0px -8% 0px' });
    el.forEach(function (x) { io.observe(x); }); }
  var band = document.querySelector('[data-band]');
  if (band) {
    var schritt = function () { var k = band.firstElementChild; return k ? k.getBoundingClientRect().width + 24 : 400; };
    var l = document.querySelector('[data-band-l]'), r = document.querySelector('[data-band-r]');
    if (l) l.addEventListener('click', function () { band.scrollBy({ left: -schritt(), behavior: 'smooth' }); });
    if (r) r.addEventListener('click', function () { band.scrollBy({ left: schritt(), behavior: 'smooth' }); });
  }
})();
