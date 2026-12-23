/* Angelina Strelow · Anfrage in 15 Fassungen · Blättern mit ← → (man bleibt beim Abschnitt) und die Momente der einzelnen Fassungen. */
(function () {
  'use strict';
  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return [].slice.call((c || document).querySelectorAll(s)); };

  /* ---------- Blättern ---------- */
  var L = window.VARIANTEN || [], N = window.VNR || 0;
  function stelle() {
    var mitte = innerHeight / 2, best = null;
    $$('section[id]').forEach(function (s) { var r = s.getBoundingClientRect(); if (r.top <= mitte && r.bottom > mitte) best = s; });
    return best ? { id: best.id, off: scrollY - (best.getBoundingClientRect().top + scrollY) } : { y: scrollY };
  }
  addEventListener('keydown', function (ev) {
    if (ev.metaKey || ev.ctrlKey || ev.altKey || ev.shiftKey) return;
    var t = ev.target; if (t && (t.isContentEditable || /INPUT|TEXTAREA|SELECT/.test(t.tagName))) return;
    var d = ev.key === 'ArrowRight' ? 1 : ev.key === 'ArrowLeft' ? -1 : 0; if (!d || !L.length) return;
    ev.preventDefault();
    var i = -1; L.forEach(function (x, j) { if (x[0] === N) i = j; });
    var z = L[(i + d + L.length) % L.length][0];
    try { sessionStorage.setItem('vnav-stelle', JSON.stringify(stelle())); } catch (e) {}
    location.href = String(z).padStart(2, '0') + '.html';
  });
  var st = null; try { st = JSON.parse(sessionStorage.getItem('vnav-stelle') || 'null'); sessionStorage.removeItem('vnav-stelle'); } catch (e) {}
  if (st) {
    if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
    var hin = function () { var y = st.y; if (st.id) { var s = document.getElementById(st.id); if (s) y = s.getBoundingClientRect().top + scrollY + st.off; } if (y != null) window.scrollTo({ top: y, behavior: 'instant' }); };
    hin(); [80, 300, 800, 1500].forEach(function (ms) { setTimeout(hin, ms); });
  }

  /* ---------- Hereinkommen: alles mit data-v bekommt .da, sobald es im Bild ist ---------- */
  var ruhig = matchMedia('(prefers-reduced-motion: reduce)').matches;
  $$('[data-v]').forEach(function (g) { [].slice.call(g.children).forEach(function (c, i) { c.style.setProperty('--k', i); }); $$('.uf', g).forEach(function (u, i) { u.style.setProperty('--k', i); }); });
  $$('.v09__2 .uf, .v12__f .uf, .v07__g').forEach(function (u, i) { u.style.setProperty('--k', i); });
  var ziele = $$('[data-v]');
  if (ruhig || !('IntersectionObserver' in window)) ziele.forEach(function (el) { el.classList.add('da'); });
  else {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (!e.isIntersecting) return; io.unobserve(e.target); e.target.classList.add('da'); }); }, { rootMargin: '0px 0px -8% 0px' });
    ziele.forEach(function (el) { io.observe(el); });
  }

  /* ---------- 01 Der Satz: Lücken wachsen beim Schreiben mit ---------- */
  var s01 = $('.v01__s');
  if (s01) {
    $$('.v01__i', s01).forEach(function (w, i) { w.style.setProperty('--k', i); });
    var mess = document.createElement('span'); mess.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;left:-9999px;top:0'; document.body.appendChild(mess);
    $$('.v01__i input', s01).forEach(function (inp) {
      if (inp.type === 'date') { inp.addEventListener('input', function () { inp.parentNode.classList.toggle('voll', !!inp.value); }); return; }
      var cs = getComputedStyle(inp); mess.style.font = cs.font; mess.style.letterSpacing = cs.letterSpacing;
      function mass() { mess.style.font = getComputedStyle(inp).font; mess.textContent = inp.value || inp.placeholder || ''; inp.style.width = (mess.getBoundingClientRect().width + 14) + 'px'; inp.parentNode.classList.toggle('voll', !!inp.value); }
      inp.addEventListener('input', mass); mass(); addEventListener('resize', mass);
    });
  }

  /* ---------- 02 Eine Frage nach der anderen ---------- */
  var f02 = $('[data-schritte]');
  if (f02) {
    var S = $$('.v02__s', f02), bar = $('.v02__bar', f02), at = 0;
    function zeig(n, fokus) {
      n = Math.max(0, Math.min(S.length - 1, n));
      S.forEach(function (s, i) { s.classList.toggle('ist', i === n); s.classList.toggle('war', i < n); });
      bar.style.transform = 'scaleX(' + ((n + 1) / S.length) + ')';
      f02.classList.toggle('hat-zurueck', n > 0); f02.classList.toggle('ende', n === S.length - 1);
      at = n; var h = $('.v02__b', f02); var ist = S[n]; h.style.minHeight = Math.max(230, ist.scrollHeight) + 'px';
      if (fokus) setTimeout(function () { var i = $('input,textarea', ist); if (i && innerWidth > 900) i.focus({ preventScroll: true }); }, 500);
    }
    $('.v02__wtr', f02).addEventListener('click', function () { zeig(at + 1, true); });
    $('[data-zur]', f02).addEventListener('click', function () { zeig(at - 1, true); });
    f02.addEventListener('keydown', function (ev) { if (ev.key === 'Enter' && ev.target.tagName !== 'TEXTAREA' && at < S.length - 1) { ev.preventDefault(); zeig(at + 1, true); } });
    zeig(0);
  }

  /* ---------- 07 Die grossen Angaben: ein Puls beim Schreiben ---------- */
  $$('.v07__g input').forEach(function (inp) {
    var t = 0; inp.addEventListener('input', function () { inp.classList.add('puls'); clearTimeout(t); t = setTimeout(function () { inp.classList.remove('puls'); }, 450); });
  });

  /* ---------- 08 Der Tag: Kalender ---------- */
  var kal = $('[data-kalender]');
  if (kal) {
    var MON = ['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'];
    var heute = new Date(); heute.setHours(0, 0, 0, 0);
    var jahr = heute.getFullYear(), monat = heute.getMonth(), gew = null;
    var tage = $('[data-tage]', kal), monEl = $('[data-monat]', kal), hid = $('[data-datum]'), gewEl = $('[data-gewaehlt]');
    function pad(n) { return String(n).padStart(2, '0'); }
    function bauen() {
      monEl.textContent = MON[monat] + ' ' + jahr; tage.innerHTML = '';
      var erster = new Date(jahr, monat, 1), start = (erster.getDay() + 6) % 7, n = new Date(jahr, monat + 1, 0).getDate();
      for (var i = 0; i < start; i++) { var l = document.createElement('i'); l.className = 'v08__d leer'; tage.appendChild(l); }
      for (var d = 1; d <= n; d++) {
        var b = document.createElement('button'); b.type = 'button'; b.className = 'v08__d'; b.innerHTML = '<span>' + d + '</span>';
        var dat = new Date(jahr, monat, d); b.style.setProperty('--z', Math.floor((start + d - 1) / 7));
        var iso = jahr + '-' + pad(monat + 1) + '-' + pad(d);
        if (dat < heute) b.classList.add('vorbei'); else b.addEventListener('click', (function (iso, dat) { return function () { waehle(iso, dat); }; })(iso, dat));
        if (gew === iso) b.classList.add('gew');
        tage.appendChild(b);
      }
      if (kal.classList.contains('da')) { $$('.v08__tage>*', kal).forEach(function (x) { x.style.transition = 'none'; }); }
    }
    function waehle(iso, dat) {
      gew = iso; hid.value = iso; $$('.v08__d', kal).forEach(function (b) { b.classList.remove('gew'); });
      $$('.v08__d', kal).forEach(function (b) { if (b.textContent == dat.getDate() && !b.classList.contains('vorbei')) b.classList.add('gew'); });
      gewEl.innerHTML = '<span class="kw">Dein Abend · ' + dat.getDate() + '. ' + MON[dat.getMonth()] + ' ' + dat.getFullYear() + '</span>'; gewEl.classList.add('hat');
    }
    $$('[data-m]', kal).forEach(function (b) { b.addEventListener('click', function () { monat += +b.dataset.m; if (monat < 0) { monat = 11; jahr--; } if (monat > 11) { monat = 0; jahr++; } bauen(); }); });
    bauen();
  }

  /* ---------- 10 Der Kaffee zuerst: Text zur Seite, Formular an dieselbe Stelle ---------- */
  var v10 = $('.v10');
  if (v10) {
    var bue = $('[data-buehne]', v10);
    function hoehe() { var h = 0; $$('.v10__p', bue).forEach(function (p) { h = Math.max(h, p.scrollHeight); }); bue.style.minHeight = (h + 20) + 'px'; }
    hoehe(); addEventListener('resize', hoehe); addEventListener('load', hoehe);
    $('[data-zeig]', v10).addEventListener('click', function () { v10.classList.add('zeigt'); });
    $('[data-zurueck]', v10).addEventListener('click', function () { v10.classList.remove('zeigt'); });
  }

  /* ---------- 11 Was du abgibst ---------- */
  var w11 = $('[data-worte]');
  if (w11) {
    var hidW = $('[data-wunsch]');
    $$('.v11__o', w11).forEach(function (o) {
      o.addEventListener('click', function () {
        o.classList.toggle('gew');
        hidW.value = $$('.v11__o.gew', w11).map(function (x) { return x.dataset.wort; }).join(', ');
      });
    });
  }

  /* ---------- 15 Das Fenster ---------- */
  var fen = $('[data-fenster]');
  if (fen) {
    function auf() { fen.hidden = false; document.documentElement.classList.add('v15-auf'); requestAnimationFrame(function () { requestAnimationFrame(function () { fen.classList.add('auf'); }); }); setTimeout(function () { var i = $('input', fen); if (i && innerWidth > 900) i.focus({ preventScroll: true }); }, 700); }
    function zu() { fen.classList.remove('auf'); document.documentElement.classList.remove('v15-auf'); setTimeout(function () { fen.hidden = true; }, 500); }
    $$('[data-fenster-auf]').forEach(function (b) { b.addEventListener('click', auf); });
    $$('[data-zu]', fen).forEach(function (b) { b.addEventListener('click', zu); });
    addEventListener('keydown', function (ev) { if (ev.key === 'Escape' && !fen.hidden) zu(); });
  }
})();
