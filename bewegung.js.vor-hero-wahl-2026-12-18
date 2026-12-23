/* Angelina Strelow · Bewegung · 18.12.2026 (Machart der abgenommenen Häuser: Gilles Varone, Rivage).
   Erster Blick: die Seite bleibt verborgen, bis die Fotos des ersten Bildschirms geladen sind, dann erscheint alles in einem Moment.
   Auftritte: Stücke mit data-r steigen deckend von unten («da»). Überschriften und Absätze werden in Zeilen gefasst und rollen
   aus dem Schlitz («an»). Fotos zoomen im Rahmen heran («zm»), sobald sie selbst im Bild sind, und werden vorher geholt und entpackt.
   Leiste: Menü-Knopf am Handy. Nur Klassen, keine Stilwerte ausser den Zählern --i und --z. */
(function () {
  'use strict';
  var doc = document, html = doc.documentElement, main = doc.querySelector('main');
  var ruhig = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  window.__bewegung = 1;

  // ---- Zeilen: jede sichtbare Zeile bekommt einen Schlitz, Auszeichnungen (Schmuckwort, fett, Link) bleiben erhalten
  function esc(t) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function zeilen(el) {
    if (el._roh == null) el._roh = el.innerHTML; else el.innerHTML = el._roh;
    var tw = doc.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), n, texte = [];
    while ((n = tw.nextNode())) texte.push(n);
    var leer = false, erstes = false;
    texte.forEach(function (t) {
      var f = doc.createDocumentFragment();
      t.nodeValue.split(/(\s+)/).forEach(function (s) {
        if (!s) return;
        if (/^\s+$/.test(s)) { f.appendChild(doc.createTextNode(' ')); leer = true; return; }
        // nach einem Bindestrich im Wort darf umbrochen werden (Laden-Neueröffnung), dort beginnt ein eigenes Stück ohne Leerzeichen davor
        var stuecke = [], rest = s, tr;
        while ((tr = /^(.*?[A-Za-zÄÖÜäöüß]-)(?=[A-Za-zÄÖÜäöüß])/.exec(rest))) { stuecke.push(tr[1]); rest = rest.slice(tr[1].length); }
        stuecke.push(rest);
        stuecke.forEach(function (st, q) {
          var w = doc.createElement('span'); w.className = 'zw'; w._leer = !q && (leer || !erstes); w._text = st;
          if (w._leer || q) { var m = doc.createElement('span'); m.className = 'zp'; w.appendChild(m); }   // Messpunkt am Zeilenkopf, nur wo ohnehin umbrochen werden darf
          w.appendChild(doc.createTextNode(st)); f.appendChild(w);
        });
        leer = false; erstes = true;
      });
      t.parentNode.replaceChild(f, t);
    });
    var ws = [].slice.call(el.querySelectorAll('.zw')), breit = el.clientWidth, reihen = [], top = null, zu = false;
    ws.forEach(function (w) {
      if (w.offsetWidth > breit + 1) zu = true;
      var m = w.firstChild && w.firstChild.className === 'zp' ? w.firstChild : null;
      if (m) { var t = m.offsetTop; if (top === null || Math.abs(t - top) > 3) { reihen.push([]); top = t; } }
      if (!reihen.length) reihen.push([]);
      reihen[reihen.length - 1].push(w);
    });
    if (zu || !reihen.length) { el.innerHTML = el._roh; return false; }   // ein Wort breiter als die Spalte: Silbentrennung behalten, kein Schlitz
    el.innerHTML = reihen.map(function (r, k) {
      var s = '', offen = null;
      r.forEach(function (w, j) {
        var p = w.parentNode === el ? null : w.parentNode;
        if (j && w._leer) s += ' ';
        if (p !== offen) {
          if (offen) s += '</' + offen.localName + '>';
          if (p) s += p.cloneNode(false).outerHTML.replace(/<\/[^>]+>$/, '');
          offen = p;
        }
        s += esc(w._text);
      });
      if (offen) s += '</' + offen.localName + '>';
      return '<span class="zei" style="--z:' + k + '"><span>' + s + (reihen[k + 1] && reihen[k + 1][0]._leer ? ' ' : '') + '</span></span>';
    }).join('');
    return true;
  }
  var REIN = 'B,STRONG,EM,A,I,SPAN,BR';
  function nurText(el) { return [].every.call(el.children, function (c) { return REIN.indexOf(c.tagName) > -1 && !c.children.length; }); }
  var gefasst = [];
  function fass1(el) {
    if (!el.offsetParent || el.closest('form,figure,a,button,.rt,.sc,.afe')) return false;
    var titel = el.matches('.t1,.t2');
    if (!titel && (el.matches('.kap,.kw') || el.textContent.trim().length < 40)) return false;
    if (!nurText(el) || el.querySelector('br')) return false;
    if (!zeilen(el)) return false;
    el.classList.add('zeilen'); gefasst.push(el); return true;
  }
  function fassen() {
    if (!main || ruhig) return;
    [].slice.call(main.querySelectorAll('.t1,.t2,p,blockquote')).forEach(fass1);
  }
  var breiteVor = window.innerWidth, wt;
  window.addEventListener('resize', function () {
    if (window.innerWidth === breiteVor) return;
    breiteVor = window.innerWidth; clearTimeout(wt);
    wt = setTimeout(function () { gefasst = gefasst.filter(function (el) { return el.isConnected; }); gefasst.forEach(function (el) { zeilen(el); }); }, 220);
  });

  // nach dem Hereinrollen steht wieder der gewöhnliche Text da: markierbar, bricht bei jeder Breite von selbst um
  function ruhe(el) {
    if (el._roh == null) return;
    var z = el.querySelectorAll('.zei').length, i = parseFloat(getComputedStyle(el).getPropertyValue('--i')) || 0;
    setTimeout(function () {
      var k = gefasst.indexOf(el); if (k > -1) gefasst.splice(k, 1);
      el.innerHTML = el._roh;
    }, i * 90 + z * 95 + 1350 + 80);
  }

  // ---- Fotos: anderthalb Bildschirme vorher holen und entpacken, der Auftritt wartet höchstens 2,5 s auf sein Foto
  function holen(b) {
    if (b._geholt) return b._geholt;
    b._geholt = new Promise(function (ok) {
      function fertig() { if (b.decode) b.decode().then(ok, ok); else ok(); }
      if (b.loading === 'lazy') b.loading = 'eager';
      if (b.complete && b.naturalWidth) fertig();
      else { b.addEventListener('load', fertig); b.addEventListener('error', ok); }
    });
    return b._geholt;
  }
  function mitFoto(el, dann) {
    var bs = el.matches('img') ? [el] : [].slice.call(el.querySelectorAll('img'));
    if (!bs.length) { dann(); return; }
    var los = false; function ab() { if (!los) { los = true; dann(); } }
    Promise.all(bs.map(holen)).then(ab, ab); setTimeout(ab, 2500);
  }

  // ---- Auftritte
  var nah, io, spaet;
  function art(s) {   // Stücke ohne eigene Art: mit Foto wachsen sie beim Steigen, reiner Text steigt den kürzeren Weg
    if (s.getAttribute('data-r') !== '') return;
    if (s.matches('.ra')) return;
    s.setAttribute('data-r', s.querySelector('.bi') || s.matches('figure,article,li') ? 'b' : 't');
  }
  function beobachten() {
    var stuecke = [].slice.call(doc.querySelectorAll('[data-r]'));
    var rahmen = main ? [].slice.call(main.querySelectorAll('.bi')) : [];
    var spaete = gefasst.concat([].slice.call(doc.querySelectorAll('main .dl,.hw .dl')));
    if (ruhig || !('IntersectionObserver' in window)) {
      stuecke.forEach(function (s) { s.classList.add('da'); });
      rahmen.forEach(function (f) { f.classList.add('zm'); });
      spaete.forEach(function (s) { s.classList.add('an'); });
      return;
    }
    stuecke.forEach(art);
    nah = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { holen(e.target); nah.unobserve(e.target); } });
    }, { rootMargin: '150% 0px 150% 0px' });
    if (main) [].forEach.call(main.querySelectorAll('img'), function (b) { nah.observe(b); });
    io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting && e.boundingClientRect.bottom >= 0) return;
        io.unobserve(e.target); mitFoto(e.target, function () { e.target.classList.add('da'); });
      });
    }, { rootMargin: '0px 0px 12% 0px', threshold: 0 });
    // Zeilen, Fotos und Linien starten erst, wenn sie selbst im Bild sind: man sieht das Hereinrollen und das Heranzoomen
    spaet = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting && e.boundingClientRect.bottom >= 0) return;
        spaet.unobserve(e.target);
        if (e.target.matches('.bi')) mitFoto(e.target, function () { e.target.classList.add('zm'); });
        else { e.target.classList.add('an'); ruhe(e.target); }
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0 });
    stuecke.forEach(function (s) { io.observe(s); });
    rahmen.forEach(function (f) { spaet.observe(f); });
    spaete.forEach(function (s) { spaet.observe(s); });
  }

  // ---- ein Abschnitt wurde ausgetauscht (Fassungen mit ← →): seine Stücke treten auf wie beim ersten Blick
  window.__bewegungNeu = function (w) {
    try {
      var neu = [];
      if (!ruhig) [].forEach.call(w.querySelectorAll('.t1,.t2,p,blockquote'), function (el) { if (fass1(el)) neu.push(el); });
      var st = [].slice.call(w.querySelectorAll('[data-r]')), ra = [].slice.call(w.querySelectorAll('.bi')), sp = neu.concat([].slice.call(w.querySelectorAll('.dl')));
      if (!spaet) {
        st.forEach(function (s) { s.classList.add('da'); }); ra.forEach(function (f) { f.classList.add('zm'); }); sp.forEach(function (s) { s.classList.add('an'); });
        return;
      }
      st.forEach(function (s) { art(s); io.observe(s); });
      ra.forEach(function (f) { spaet.observe(f); });
      sp.forEach(function (s) { spaet.observe(s); });
    } catch (e) { html.classList.remove('js'); }
  };

  // ---- erster Blick
  var gezeigt = false;
  function zeigen() {
    if (gezeigt) return; gezeigt = true;
    try { fassen(); } catch (e) { /* ohne Zeilen geht es auch */ }
    html.classList.remove('wartet');
    requestAnimationFrame(function () { try { beobachten(); } catch (e) { html.classList.remove('js'); } });
  }
  var erst = [].slice.call(doc.querySelectorAll('img[loading="eager"]')).filter(function (b) { return b.offsetParent !== null; });
  var offen = erst.filter(function (b) { return !b.complete; }).length;
  function einer() { if (--offen <= 0) weiter(); }
  function weiter() { (doc.fonts && doc.fonts.ready ? doc.fonts.ready : Promise.resolve()).then(zeigen, zeigen); }
  if (!offen) weiter();
  else erst.forEach(function (b) { if (!b.complete) { b.addEventListener('load', einer); b.addEventListener('error', einer); } });
  setTimeout(zeigen, 2600);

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
