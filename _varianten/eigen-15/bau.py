#!/usr/bin/env python3
"""Angelina Strelow · Über mich · Abschnitt «Was mich ausmacht» (Ordnung, Neugier und kleine Momente): 15 Fassungen (05.11.2026).
Robert 05.11.2026: «Gib mir 15 alternative Visualisierungen für den Abschnitt.»
In der Sprache der Seite (Regel aus der Stimme-Runde): nur Bausteine, die Startseite und Unterseiten schon tragen (Kapitelkopf mit
Siegel, Kacheln, Bild und Satz im Wechsel, Karte in der Bildwand mit Berry-Fuge, Karte über dem Foto, Text und Bildgruppe,
Belege-Leiste, Fenster, Bildgruppe um die Karte, Band des Abends), dieselbe Bildbehandlung, dieselbe Bewegung, Night mit Tapete.
Ihre Sätze wörtlich. Fotos nur solche, die auf «Über mich» sonst nicht stehen (tafel, hintergrund, glas, kerzen, p158, flasche)
plus die beiden des Abschnitts (p69, kirche).   Wechsel mit ← →, man bleibt beim Abschnitt.   python3 bau.py → 00.html … 15.html"""
import html, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)  # die echten Helfer der Seite
e = html.escape
kw, kap, titel, kopf, bild, sv = BAU.kw, BAU.kap, BAU.titel, BAU.kopf, BAU.bild, BAU.sv
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('eigen.css', 'bau.py'))))

basis = open(os.path.join(W, 'ueber-mich.html')).read()
A = basis.index('<section class="ab dunkel tapete" id="eigen">')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff (wörtlich von der Seite)
O1 = '«Ich mag keine Unordnung und schätze es, wenn alles seinen Platz hat. Das hilft mir, den Kopf frei zu behalten.»'
O2 = '«Ich liebe Struktur in meinem Alltag, weil sie mir Klarheit und Balance gibt.»'
NE = '«Neugier treibt mich an, ich liebe es, Neues zu lernen und neue Erfahrungen zu sammeln. Herausforderungen sehe ich als Chance, an denen ich wachsen kann.»'
MO = '«Ich liebe kleine Momente im Leben: ein Spaziergang in der Natur, ein Lachen mit Lieblingsmenschen oder einfach ein Glas Wein in toller Atmosphäre.»'
DREI = [('Ordnung', [O1, O2]), ('Neugier', [NE]), ('Kleine Momente', [MO])]
KAP, T1, T2 = 'Was mich ausmacht', 'Ordnung, Neugier', 'und kleine Momente.'
KOPF = kopf(KAP, T1, T2)

P69 = lambda kl, lage='50% 30%': bild('p69.jpg', 'Angelina am Fenster', kl, lage)
KIRCHE = lambda kl, lage='50% 30%': bild('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', kl, lage)
TAFEL = lambda kl, lage='50% 50%': bild('tafel.jpg', 'Die gedeckte Tafel', kl, lage)
NEU = lambda kl, lage='50% 35%': bild('hintergrund.jpg', 'Angelina öffnet eine Flasche und lacht', kl, lage)
GLAS = lambda kl, lage='50% 50%': bild('glas.jpg', 'Ein Glas Wein im Kerzenlicht', kl, lage)
KERZEN = lambda kl, lage='50% 50%': bild('kerzen.jpg', 'Kerzen auf der Tafel', kl, lage)
P158 = lambda kl, lage='50% 30%': bild('p158.jpg', 'Angelina im Raum, Schwarzweiss', kl + ' sw', lage)
BILD3 = [TAFEL, NEU, GLAS]


def saetze(s, kl=''):
    """Die Sätze eines Gedankens; bei Ordnung der zweite in Berry/Sand wie heute."""
    return ''.join('<p class="%s%s">%s</p>' % (kl, ' ev__d' if i else '', e(z)) for i, z in enumerate(s))
def karte(wort, s, kl=''): return '<div class="be__k ev__k %s">%s%s</div>' % (kl, kap(wort), saetze(s))
def sek(n, inner, grund='dunkel tapete'): return '<section class="ab %s ev ev%02d" id="eigen">%s</section>' % (grund, n, inner)


V = []

# 01 Kacheln (wie «Leistungen»): Kapitelkopf, drei Kacheln mit Foto, darunter das Wort und ihr Satz.
V.append(('Kacheln', lambda n: sek(n, '<div class="in">%s<div class="ka ev01__ka" data-gruppe>%s</div></div>' % (
    KOPF, ''.join('<div class="ka__k">%s<h3>%s</h3>%s</div>' % (b('ka__b'), e(w), saetze(s)) for (w, s), b in zip(DREI, BILD3))))))

# 02 Drei Bilder, Karten darunter (wie «Stimme»): drei Fotos in einer Reihe, unter jedem seine helle Karte.
V.append(('Drei Bilder, Karten darunter', lambda n: sek(n, '<div class="in">%s<div class="ev02__g" data-gruppe>%s%s</div></div>' % (
    KOPF, ''.join(b('ev02__b') for b in BILD3), ''.join(karte(w, s) for w, s in DREI)))))

# 03 Bild und Satz im Wechsel (wie die Seite «Stimmen»): drei Reihen, das Foto wechselt die Seite.
V.append(('Bild und Satz im Wechsel', lambda n: sek(n, '<div class="in">%s<div class="sms">%s</div></div>' % (
    KOPF, ''.join('<article class="sm sm--%d" data-gruppe>%s<blockquote class="sm__q">%s%s</blockquote></article>' % (
        i % 2, b('sm__b'), kap(w), saetze(s, 'sm__z')) for i, ((w, s), b) in enumerate(zip(DREI, [TAFEL, NEU, GLAS])))))))

# 04 Karte in der Bildwand (wie «Ablauf»): Berry-Fuge, in der Mitte die Karte mit Titel und den drei Gedanken als Liste.
V.append(('Karte in der Bildwand', lambda n: sek(n, '''<div class="in"><div class="mw" data-gruppe>%s%s<div class="mw__k">%s<p class="mw__kap">%s</p><h2 class="mw__t">%s <em>%s</em></h2>
<ol class="mw__l">%s</ol></div>%s%s</div></div>''' % (
    P69('mw__1'), TAFEL('mw__2 sw'), sv('siegel', 'mw__sg'), kw(KAP), e(T1), e(T2),
    ''.join('<li><b>%s</b>%s</li>' % (e(w), ''.join('<span>%s</span>' % e(z) for z in s)) for w, s in DREI),
    GLAS('mw__3'), KIRCHE('mw__4')))))

# 05 Karte über dem Foto (wie der Abend beim Schäfli): grosses Foto rechts, die helle Karte mit den drei Gedanken liegt links darauf.
V.append(('Karte über dem Foto', lambda n: sek(n, '%s<div class="kb">%s<div class="kb__k ev05__k">%s</div></div>' % (
    '<div class="in">%s</div>' % KOPF, KIRCHE('kb__b', '50% 28%'),
    ''.join('<div class="ev05__p">%s%s</div>' % (kap(w), saetze(s)) for w, s in DREI)))))

# 06 Bildgruppe links, Text rechts (gespiegelt zu «So hat alles angefangen»): drei Fotos übereinander geschoben, rechts Titel und Sätze.
V.append(('Bildgruppe und Text', lambda n: sek(n, '<div class="in an ev06__an"><div class="cl cl--an" data-gruppe>%s%s%s</div><div class="an__t">%s%s%s</div></div>' % (
    P69('cl__a'), TAFEL('cl__b sw'), GLAS('cl__c'), kap(KAP), titel(T1, T2),
    ''.join('<div class="ev06__p" data-t>%s%s</div>' % (kap(w), saetze(s, 'lt2')) for w, s in DREI)))))

# 07 Grosses Foto, drei Spalten mit Linien (wie die Belege unter «Angelina»): ein breites Bild, darunter Wort und Satz in drei Spalten.
V.append(('Grosses Foto, drei Spalten', lambda n: sek(n, '<div class="in">%s<div data-gruppe>%s</div><div class="bel ev07__bel" data-gruppe>%s</div></div>' % (
    KOPF, TAFEL('ev07__b', '50% 55%'), ''.join('<div><b>%s</b>%s</div>' % (e(w), saetze(s)) for w, s in DREI)))))

# 08 Fenster, dann drei Karten: der Titel steht fest im Fenster über der Tafel, danach die drei Karten in einer Reihe.
def v08(n):
    fe = '''<section class="fe" id="eigen-fenster" aria-label="Was mich ausmacht"><div class="fe__b">%s</div>
  <div class="fe__t"><p class="fe__s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></p></div></section>''' % (
        BAU.img('kerzen.jpg', 'Kerzen auf der Tafel', '50% 50%'), e(T1), e(T2))
    return fe + sek(n, '<div class="in"><div class="ev08__g" data-gruppe>%s</div></div>' % ''.join(karte(w, s) for w, s in DREI))
V.append(('Fenster, dann drei Karten', v08))

# 09 Grosse Karte links (Bildgruppe um die Karte, umgestellt): Ordnung als hohe Karte, rechts zwei Fotos und zwei Karten.
V.append(('Grosse Karte links', lambda n: sek(n, '<div class="in">%s<div class="ev09__g" data-gruppe>%s%s%s%s%s</div></div>' % (
    KOPF, karte('Ordnung', [O1, O2], 'ev09__o'), P69('ev09__b1'), GLAS('ev09__b2'), karte('Neugier', [NE]), karte('Kleine Momente', [MO])))))

# 10 Karten auf den Fotos: drei hohe Fotos, auf jedem liegt unten seine helle Karte.
V.append(('Karten auf den Fotos', lambda n: sek(n, '<div class="in">%s<div class="ev10__g" data-gruppe>%s</div></div>' % (
    KOPF, ''.join('<div class="ev10__s">%s%s</div>' % (b('ev10__b'), karte(w, s)) for (w, s), b in zip(DREI, BILD3))))))

# 11 Zwei Fotos, drei Karten mit Siegel: zwei breite Porträts nebeneinander, darunter die drei Karten, jede mit dem Zeichen.
V.append(('Zwei Fotos, Karten mit Siegel', lambda n: sek(n, '<div class="in">%s<div class="ev11__p" data-gruppe>%s%s</div><div class="ev11__k" data-gruppe>%s</div></div>' % (
    KOPF, P69('ev11__b', '50% 28%'), KIRCHE('ev11__b', '50% 26%'),
    ''.join('<div class="be__k ev__k">%s%s%s</div>' % (sv('siegel', 'ev11__sg'), kap(w), saetze(s)) for w, s in DREI)))))

# 12 Band (wie «Der Abend»): Fotos mit Wort und Satz ziehen langsam vorbei, stehen still, sobald sie aus dem Bild sind.
def v12(n):
    st = [(TAFEL, 'Ordnung', O1), (P158, 'Ordnung', O2), (NEU, 'Neugier', NE), (GLAS, 'Kleine Momente', MO)]
    zug = ''.join('<div>%s<b>%s</b><span>%s</span></div>' % (b(''), e(w), e(z)) for b, w, z in st) * 2
    return sek(n, '<div class="in">%s</div><div class="v9b" data-laufband><div class="v9t">%s%s</div></div>' % (KOPF, zug, zug), 'dunkel tapete av09')
V.append(('Band', v12))

# 13 Grosses Foto, drei Karten darüber: ein breites Bild, die drei Karten liegen in einer Reihe auf seiner Unterkante.
V.append(('Foto mit drei Karten', lambda n: sek(n, '<div class="in">%s<div data-gruppe>%s</div><div class="ev13__k" data-gruppe>%s</div></div>' % (
    KOPF, bild('raum.jpg', 'Angelina zwischen gedeckter Tafel und Fenster', 'ev13__b', '50% 32%'), ''.join(karte(w, s) for w, s in DREI)))))

# 14 Porträt und Liste: grosses Porträt links, rechts Titel und die drei Gedanken mit feinen Linien dazwischen.
V.append(('Porträt und Liste', lambda n: sek(n, '<div class="in ev14__in">%s<div class="ev14__t">%s%s<ol class="ev14__l" data-gruppe>%s</ol></div></div>' % (
    '<div data-gruppe>%s</div>' % P69('ev14__b'), kap(KAP), titel(T1, T2),
    ''.join('<li><b>%s</b>%s</li>' % (e(w), saetze(s)) for w, s in DREI)))))

# 15 Wechsel in der Berry-Fuge: Karten und Fotos im Wechsel, zwei Reihen in einem Rahmen in Berry.
V.append(('Wechsel in der Berry-Fuge', lambda n: sek(n, '<div class="in">%s<div class="mw ev15__mw" data-gruppe>%s%s%s%s%s%s</div></div>' % (
    KOPF, karte('Ordnung', [O1, O2]), P69('ev15__b'), karte('Neugier', [NE]), TAFEL('ev15__b sw'), karte('Kleine Momente', [MO]), KIRCHE('ev15__b')))))

# ---------------------------------------------------------------- Seiten
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="eigen.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
