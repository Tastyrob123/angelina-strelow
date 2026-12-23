/* Stimmen-Fassungen: Bühne zum Anklicken (04) und Band zum Blättern (05). Nur Klicks, die Pfeiltasten gehören dem Fassungswechsel. */
(function () {
  [].forEach.call(document.querySelectorAll('[data-buehne]'), function (b) {
    b.addEventListener('click', function (ev) {
      var t = ev.target.closest('[data-bn]'); if (!t) return;
      [].forEach.call(b.querySelectorAll('[data-bn]'), function (x) { x.classList.toggle('an', x === t); });
      [].forEach.call(b.querySelectorAll('[data-bp]'), function (p) { p.classList.toggle('an', p.getAttribute('data-bp') === t.getAttribute('data-bn')); });
    });
  });
  [].forEach.call(document.querySelectorAll('[data-bd]'), function (k) {
    k.addEventListener('click', function () {
      var band = k.closest('section').querySelector('[data-band]'), blatt = band.querySelector('.bd__k');
      band.scrollBy({ left: (+k.getAttribute('data-bd')) * (blatt.getBoundingClientRect().width + 24), behavior: 'smooth' });
    });
  });
})();
