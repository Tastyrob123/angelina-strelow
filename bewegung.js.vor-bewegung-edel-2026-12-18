/* Angelina Strelow · Bewegung · 17.12.2026 (Neubau nach dem Brandbooklet).
   Erster Blick: die Seite bleibt verborgen, bis die Fotos des ersten Bildschirms geladen sind, dann erscheint alles in einem Moment.
   Hereinkommen: Elemente mit data-r bekommen die Klasse «da», sobald sie im Bild sind (nach der Uhr, nie ans Scrollen gekoppelt).
   Leiste: Menü-Knopf am Handy. Nur Klassen, keine Stilwerte. */
(function () {
  'use strict';
  var doc = document, html = doc.documentElement;

  // ---- erster Blick
  function zeigen() { html.classList.remove('wartet'); }
  var erst = [].slice.call(doc.querySelectorAll('img[loading="eager"]')).filter(function (b) { return b.offsetParent !== null; });
  var offen = erst.filter(function (b) { return !b.complete; }).length;
  function einer() { if (--offen <= 0) weiter(); }
  function weiter() { (doc.fonts && doc.fonts.ready ? doc.fonts.ready : Promise.resolve()).then(zeigen, zeigen); }
  if (!offen) weiter();
  else erst.forEach(function (b) { if (!b.complete) { b.addEventListener('load', einer); b.addEventListener('error', einer); } });

  // ---- hereinkommen
  var teile = [].slice.call(doc.querySelectorAll('[data-r]'));
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('da'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    teile.forEach(function (t) { io.observe(t); });
  } else teile.forEach(function (t) { t.classList.add('da'); });

  // ---- Menü am Handy
  var lt = doc.querySelector('.lt'), mk = doc.querySelector('[data-menue-knopf]');
  if (lt && mk) {
    mk.addEventListener('click', function () {
      var auf = lt.classList.toggle('offen');
      mk.setAttribute('aria-expanded', auf ? 'true' : 'false');
    });
    lt.addEventListener('click', function (e) {
      if (e.target.closest('.lt__k a')) { lt.classList.remove('offen'); mk.setAttribute('aria-expanded', 'false'); }
    });
    doc.addEventListener('keydown', function (e) { if (e.key === 'Escape') { lt.classList.remove('offen'); mk.setAttribute('aria-expanded', 'false'); } });
  }
})();
