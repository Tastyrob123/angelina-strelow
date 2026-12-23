#!/usr/bin/env python3
"""Angelina Strelow · Über mich · Seitenkopf: 15 Fassungen (05.11.2026).
In der Sprache der Seite (Regel nach der Runde «Stimme»): nur Bausteine, die Startseite und Unterseiten schon tragen
(Seitenkopf Text links / Foto zum Rand, Auftakt mittig mit Bildstreifen, Karte über dem Foto, Bildgruppe, Platte in Berry,
Infozeile, Knöpfe, Fenster, Night mit Sand), dieselbe Bildbehandlung, Bewegung nach der Uhr. Titel immer gross.
Fotos nur solche, die auf «Über mich» sonst nicht stehen (unten stehen studio-fenster, p89, dunkel, p69, kirche).
Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 15.html"""
import html, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e = html.escape
VER = str(int(os.path.getmtime(os.path.join(HIER, 'kopf.css'))))
kw, kap, kn, titel, sv, img = BAU.kw, BAU.kap, BAU.kn, BAU.titel, BAU.sv, BAU.img

basis = open(os.path.join(W, 'ueber-mich.html')).read()
A = basis.index('<section class="at sk"')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff (Wortlaut wie heute)
SATZ = 'Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben und wertvolle Erfahrungen sammeln. Kulinarik, Weinvielfalt, exklusiver Service.'
GAST = '… wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.'
INFO = ['Seit 2009 in der gehobenen Gastronomie', 'Gastronomiebetriebswirtin (IST)', 'Wein-Events · Deutsches Weininstitut',
        'Private Abende in Köln und Umgebung', 'Erstgespräch bei einem virtuellen Kaffee']
KAFFEE = 'https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee'


def text(extra='', kl='sk__t'):
    return '<div class="%s">%s%s%s<p class="ak__s">%s</p>%s</div>' % (
        kl, sv('siegel', 'ak__sg'), kap('Über mich'), titel('Ich bin Angelina,', 'deine Gastgeberin.', 'h1', 'ak__t'), SATZ, extra)


def foto(b, alt, lage='50% 30%', kl='sk__b aw'):
    return '<div class="%s">%s</div>' % (kl, img(b, alt, lage, True))


def fig(b, alt, kl, lage='50% 30%'):
    return '<figure class="uk__f %s">%s</figure>' % (kl, img(b, alt, lage, True))


def sek(n, inner, kl='at sk'): return '<section class="%s uk uk%02d" aria-label="Seitenkopf">%s</section>' % (kl, n, inner)


STUDIO = ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 22%')
knoepfe = '<div class="knr">%s%s</div>' % (kn('Abend anfragen', 'index.html#anfrage'), kn('Kennenlernen bei einem Kaffee', KAFFEE))
V = []

# 01 Gespiegelt: das Foto links zum Rand, der Text rechts.
V.append(('Gespiegelt', lambda n: sek(n, foto(*STUDIO) + text())))

# 02 Wie der Auftakt der Startseite: Siegel, Titel und Satz mittig, darunter der Bildstreifen aus vier Fotos.
V.append(('Wie der Auftakt', lambda n: sek(n, text(kl='ak') + '<div class="aw">%s%s%s%s</div>' % (
    img('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 20%', True), img('gang.jpg', 'Angelina bringt den Gang', '50% 30%', True),
    img('p158.jpg', 'Angelina im Raum, Schwarzweiss', '50% 25%', True), img('flasche.jpg', 'Angelina mit einer Flasche Wein', '50% 25%', True)), 'at')))

# 03 Auf Night: derselbe Aufbau wie heute, dunkler Grund mit Sand, ein Foto vom Abend.
V.append(('Auf Night', lambda n: sek(n, text() + foto('kerze.jpg', 'Angelina zündet eine Kerze an', '62% 35%'))))

# 04 Zwei Fotos: Text links, rechts zwei Fotos nebeneinander bis zum Rand.
V.append(('Zwei Fotos', lambda n: sek(n, text() + '<div class="sk__b aw">%s%s</div>' % (
    img(*STUDIO, True), img('p158.jpg', 'Angelina im Raum, Schwarzweiss', '50% 25%', True)))))

# 05 Karte über dem Foto: das Foto füllt die rechte Seite, die helle Karte mit dem Titel sitzt links darauf.
V.append(('Karte über dem Foto', lambda n: sek(n, fig('gang.jpg', 'Angelina bringt den Gang', 'uk05__b', '50% 28%') + text(kl='uk05__k'), 'at')))

# 06 Bildgruppe: Text links, rechts drei Fotos als Gruppe wie bei «So hat alles angefangen».
V.append(('Bildgruppe', lambda n: sek(n, text() + '<div class="uk06__g">%s%s%s</div>' % (
    fig(*STUDIO[:2], 'uk06__a', STUDIO[2]), fig('p158.jpg', 'Angelina im Raum, Schwarzweiss', 'uk06__b', '50% 25%'),
    fig('flasche.jpg', 'Angelina mit einer Flasche Wein', 'uk06__c', '50% 25%')))))

# 07 Platte in Berry: zwei Fotos rahmen die helle Karte mit Siegel und Titel, Fuge in Berry.
V.append(('Platte in Berry', lambda n: sek(n, '<div class="uk07__p">%s%s%s</div>' % (
    fig(*STUDIO[:2], 'uk07__b', STUDIO[2]), text(kl='uk07__k'), fig('p158.jpg', 'Angelina im Raum, Schwarzweiss', 'uk07__b', '50% 25%')), 'at')))

# 08 Mit Infozeile: wie heute, unten läuft die Zeile in Berry mit ihren Stationen.
def v08(n):
    zug = ''.join('<span>%s</span><i aria-hidden="true"></i>' % e(t) for t in INFO)
    return sek(n, text() + foto(*STUDIO) + '<div class="iz uk08__iz" data-laufband><div class="iz__z"><div class="iz__h">%s</div><div class="iz__h" aria-hidden="true">%s</div></div></div>' % (zug, zug))
V.append(('Mit Infozeile', v08))

# 09 Mit Knöpfen: wie heute, unter dem Satz «Abend anfragen» und «Kennenlernen bei einem Kaffee».
V.append(('Mit Knöpfen', lambda n: sek(n, text(knoepfe) + foto(*STUDIO))))

# 10 Schwarzweiss: wie heute, das Porträt in Schwarzweiss, Berry bleibt nur im Titel.
V.append(('Schwarzweiss', lambda n: sek(n, text() + foto(*STUDIO, kl='sk__b aw sw'))))

# 11 Fenster: ein Foto über den ganzen ersten Bildschirm, der Titel mittig in Weiss und Sand.
V.append(('Fenster', lambda n: sek(n, foto('p156.jpg', 'Angelina schenkt Sekt ein, Schwarzweiss', '50% 42%', 'uk11__b') + text(kl='ak'), 'at')))

# 12 Kopf und breites Bild: Siegel, Titel und Satz mittig, darunter ein einziges breites Foto.
V.append(('Kopf und breites Bild', lambda n: sek(n, text(kl='ak') + fig('flasche.jpg', 'Angelina mit einer Flasche Wein', 'uk12__b', '50% 8%'), 'at')))

# 13 Mit einer Stimme: wie heute, auf dem Foto eine helle Karte mit einem Satz eines Gastes.
V.append(('Mit einer Stimme', lambda n: sek(n, text() + '<div class="sk__b aw">%s<div class="uk13__k"><p>«%s»</p><span class="be__u">%s</span></div></div>' % (
    img(*STUDIO, True), e(GAST), kw('Ein Gast')))))

# 14 Zwischen zwei Fotos: der Titel mittig, links und rechts je ein Foto bis zum Rand.
V.append(('Zwischen zwei Fotos', lambda n: sek(n, foto(*STUDIO, kl='uk14__b uk14__l aw') + text(kl='ak') + foto('p158.jpg', 'Angelina im Raum, Schwarzweiss', '50% 25%', 'uk14__b uk14__r aw'), 'at')))

# 15 Grosse Zahlen: wie heute, unter dem Satz 2009 und 2025 als grosse Zahlen.
V.append(('Grosse Zahlen', lambda n: sek(n, text('<dl class="uk15__z"><div><dt>2009</dt><dd>%s</dd></div><div><dt>2025</dt><dd>%s</dd></div></dl>' % (
    kw('In der gehobenen Gastronomie'), kw('Gastronomiebetriebswirtin (IST)'))) + foto(*STUDIO))))

# ---------------------------------------------------------------- Seiten
DUNKEL = {3, 11}
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="kopf.css?v=%s"></head>' % (VER, VER), 1)
    if n in DUNKEL: s = s.replace('<body>', '<body class="ukd">', 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
open(os.path.join(HIER, 'fassungen.md'), 'w').write('# Über mich · Seitenkopf · 15 Fassungen (05.11.2026)\n\n' + '\n'.join('%d. **%s**' % (n, name) for n, name, _ in liste) + '\n')
print(len(V), 'Fassungen →', HIER)
