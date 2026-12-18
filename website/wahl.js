/* Angelina Strelow · Fassungen an Ort und Stelle (Robert 06.12.2026): der Abschnitt mit data-wahl wird in der echten Seite getauscht.
   Nur mit ?wahl in der Adresse. ← → oder Wischen schaltet durch, 0 ist der heutige Stand. Die Tafel zeigt «Name · 3 / 15 · ← →»
   und ist nur da, solange der Abschnitt im Bild ist. Die Fassungen liegen als <template data-f> am Ende der Seite. */
(function () {
  'use strict';
  var m = /[?&]wahl(?:=(\d+))?(?:&|$)/.exec(location.search);
  if (!m) return;
  var doc = document, sek = doc.querySelector('[data-wahl]');
  var vorl = [].slice.call(doc.querySelectorAll('template[data-f]'));
  if (!sek || !vorl.length) return;
  var heute = { kl: sek.className, st: sek.getAttribute('style') || '', html: sek.innerHTML };
  var n = 0, imBild = true;

  var tafel = doc.createElement('div');
  tafel.className = 'wt'; tafel.setAttribute('role', 'group'); tafel.setAttribute('aria-label', 'Fassungen: ' + sek.getAttribute('data-wahl'));
  tafel.innerHTML = '<button type="button" aria-label="Vorige Fassung">←</button><span class="wt__n" aria-live="polite"></span><button type="button" aria-label="Nächste Fassung">→</button>';
  var schild = tafel.querySelector('.wt__n'), kn = tafel.querySelectorAll('button');

  function setzen(k, erst) {
    n = (k + vorl.length + 1) % (vorl.length + 1);
    var q = heute, name = 'Heute';
    if (n) {
      var s = vorl[n - 1].content.firstElementChild;
      q = { kl: s.className, st: s.getAttribute('style') || '', html: s.innerHTML };
      name = vorl[n - 1].getAttribute('data-name');
    }
    sek.className = q.kl; sek.setAttribute('style', q.st); sek.innerHTML = q.html;
    schild.innerHTML = '';
    schild.appendChild(doc.createTextNode(name + ' · '));
    var b = doc.createElement('b'); b.textContent = n + ' / ' + vorl.length; schild.appendChild(b);
    try { history.replaceState(null, '', location.pathname + '?wahl=' + n + location.hash); } catch (e) { /* Adresse bleibt */ }
    if (!erst && window.__bewegungNeu) window.__bewegungNeu(sek);
  }
  setzen(Math.min(vorl.length, parseInt(m[1] || '0', 10) || 0), true);

  function bereit() {
    doc.body.appendChild(tafel);
    // alle Fotos der Fassungen holen, damit jeder Wechsel sofort vollständig dasteht
    var da = {};
    vorl.forEach(function (t) {
      [].forEach.call(t.content.querySelectorAll('img'), function (b) {
        var u = b.getAttribute('src'); if (da[u]) return; da[u] = 1;
        var i = new Image(); i.srcset = b.getAttribute('srcset') || ''; i.sizes = b.getAttribute('sizes') || ''; i.src = u;
      });
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        imBild = es[es.length - 1].isIntersecting; tafel.classList.toggle('wt--weg', !imBild);
      }, { threshold: .12 }).observe(sek);
    }
  }
  if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', bereit); else bereit();

  kn[0].addEventListener('click', function () { setzen(n - 1); });
  kn[1].addEventListener('click', function () { setzen(n + 1); });
  doc.addEventListener('keydown', function (e) {
    if (!imBild || e.metaKey || e.ctrlKey || e.altKey) return;
    if (e.target.closest && e.target.closest('input,textarea,select,[contenteditable],[role="dialog"]')) return;
    if (e.key === 'ArrowRight') { e.preventDefault(); setzen(n + 1); }
    else if (e.key === 'ArrowLeft') { e.preventDefault(); setzen(n - 1); }
  });
  var x0 = null, y0 = 0;
  sek.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
  sek.addEventListener('touchend', function (e) {
    if (x0 === null) return;
    var dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0; x0 = null;
    if (Math.abs(dx) > 60 && Math.abs(dx) > 2 * Math.abs(dy)) setzen(n + (dx < 0 ? 1 : -1));
  }, { passive: true });
})();
