/* Angelina Strelow · Seite «Stimmen» · Runde 2, Fassung 06: das stehende Foto wechselt zu der Stimme, die gerade in der Mitte steht. */
(function () {
  'use strict';
  var f = document.querySelector('.sy06__b');
  if (!f || !('IntersectionObserver' in window)) return;
  var bilder = [].slice.call(f.querySelectorAll('.bi'));
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (!e.isIntersecting) return;
      var i = +e.target.getAttribute('data-i');
      bilder.forEach(function (b, j) { b.classList.toggle('jetzt', j === i); });
    });
  }, { rootMargin: '-45% 0px -45% 0px' });
  [].slice.call(document.querySelectorAll('.sy06__q')).forEach(function (q) { io.observe(q); });
})();
