/* Angelina Strelow · Abschnitt «Stimme» · Fassungen: Band-Knäufe (07) und Stapel (08). */
(function () {
  'use strict';
  var band = document.querySelector('[data-band]');
  if (band) {
    var schritt = function () { var k = band.querySelector('.sv07__k'); return k ? k.getBoundingClientRect().width + 20 : 400; };
    var l = document.querySelector('[data-band-l]'), r = document.querySelector('[data-band-r]');
    if (l) l.addEventListener('click', function () { band.scrollBy({ left: -schritt(), behavior: 'smooth' }); });
    if (r) r.addEventListener('click', function () { band.scrollBy({ left: schritt(), behavior: 'smooth' }); });
  }
  var st = document.querySelector('[data-stapel]');
  if (st) {
    var lauf = false;
    st.addEventListener('click', function () {
      if (lauf) return; lauf = true;
      var o = st.lastElementChild; o.classList.add('weg');
      setTimeout(function () { o.classList.remove('weg'); st.insertBefore(o, st.firstElementChild); lauf = false; }, 620);
    });
  }
})();
