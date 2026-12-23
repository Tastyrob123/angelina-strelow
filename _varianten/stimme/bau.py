#!/usr/bin/env python3
"""Angelina Strelow · Startseite · Abschnitt «Stimme»: Runde 3, 15 Fassungen (05.11.2026).
Runde 1 und 2 (../stimme-runde-1-2026-11-05/, ../stimme-runde-2-2026-11-05/) erfanden je Fassung eine neue Welt. Robert:
«Keiner der Vorschläge trifft … eine ästhetische Gesamtharmonie des gesamten Seitenverlaufs. Wir können nicht mit jedem
Abschnitt eine neue Welt bauen.» Diese Runde bleibt in der Sprache der Seite: nur Bausteine, die die Startseite und ihre
Unterseiten schon tragen (Bildgruppe um die Karte, Karte über dem Foto, Kapitelkopf mit Siegel, Bildgruppe des Abends,
Platte in Berry, Zwei Spalten wie «Angelina», Fenster, Fakten-Band, Kacheln, Stimmen-Reihe, Infozeile, Anfrage-Karte),
dieselbe Bildbehandlung, dieselbe Bewegung. Fotos nur solche, die auf der Startseite sonst nicht stehen (p69, p132, p89, p136, p140).
Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 15.html"""
import html, json, os, re, sys
from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)  # die echten Helfer der Seite: img, bild, kn, kap, titel, kopf
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('stimme.css', 'stimme.js'))))

basis = open(os.path.join(W, 'index.html')).read()
A = basis.index('<section class="ab hell tap-h st" id="stimme">')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff
Z12, Z3 = '«Fachlich kompetent, unterstützt unaufdringlich,', 'natürliche Freundlichkeit.»'
QUELLE = 'Gastgeber nach ihrem Abend · Mai 2026'
STIMMEN = [('Hochzeit', 'Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.'),
           ('Eröffnung', 'Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.'),
           ('Privater Abend', 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.'),
           ('Event', 'Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!'),
           ('Gast', 'Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.')]
HOCHZEIT, EROEFFNUNG, PRIVAT, EVENT, GAST = STIMMEN
kw, kap, kn, titel, kopf, bild, sv = BAU.kw, BAU.kap, BAU.kn, BAU.titel, BAU.kopf, BAU.bild, BAU.sv

P69 = lambda kl, lage='50% 30%', z='': bild('p69.jpg', 'Angelina am Fenster', kl, lage, z)
P132 = lambda kl, lage='50% 50%', z='': bild('p132.jpg', 'Ein Glas im Kerzenlicht', kl, lage, z)
P89 = lambda kl, lage='50% 50%', z='': bild('p89.jpg', 'Angelina im Sessel, Schwarzweiss', kl + ' sw', lage, z)
P136 = lambda kl, lage='50% 30%', z='': bild('p136.jpg', 'Angelina schenkt nach', kl, lage, z)
P140 = lambda kl, lage='50% 30%', z='': bild('p140.jpg', 'Angelina am Tisch der Gäste', kl, lage, z)


def zitat_titel(tag='h2', kl='t2'): return titel(Z12, Z3, tag, kl)
def st_zeilen():
    """Der heutige Satz in drei Zeilen aus dem Schlitz."""
    return ('<p class="st__z" data-titel><span class="z"><span>«Fachlich kompetent,</span></span><span class="z"><span>unterstützt unaufdringlich,</span></span>'
            '<span class="z"><span><em>natürliche Freundlichkeit.»</em></span></span></p>')
def sek(n, inner, grund='hell tap-h', extra=''): return '<section class="ab %s sv sv%02d %s" id="stimme">%s</section>' % (grund, n, extra, inner)


V = []

# 01 Drei Bilder, die Karte darunter: drei Bilder in einer Reihe, darunter die helle Karte mit dem Satz über die ganze Breite.
V.append(('Drei Bilder, Karte darunter', lambda n: sek(n, '''<div class="in"><div class="sv01__g" data-gruppe>%s%s%s<div class="be__k"><p>%s</p><p class="be__d"><em>%s</em></p><span class="be__u">%s</span></div></div></div>''' % (
    P69('sv01__b'), P136('sv01__b'), P132('sv01__b'), e(Z12), e(Z3), kw(QUELLE)))))

# 02 Karte über dem Foto, gespiegelt: Foto links, die helle Karte sitzt rechts unten darauf, mit Knopf.
V.append(('Karte über dem Foto', lambda n: sek(n, '''<div class="kb">%s<div class="kb__k" data-karte>%s%s<div class="knr">%s</div></div></div>''' % (
    P136('kb__b', '50% 30%'), kap(QUELLE), zitat_titel(), kn('Alle Stimmen', 'stimmen.html')))))

# 03 Kopf und Bildpaar: Siegel und Satz als Kapitelkopf, darunter zwei grosse Bilder nebeneinander mit Bildzeile.
V.append(('Kopf und Bildpaar', lambda n: sek(n, '''%s<div class="in"><div class="sv03__p" data-gruppe>%s%s</div></div>''' % (
    kopf('Stimmen', Z12, Z3, QUELLE), P136('sv03__b', '50% 30%', 'Ein Abend in Bensberg'), P69('sv03__b', '50% 30%', 'Angelina Strelow')))))

# 04 Platte in Berry, eine Reihe: zwei Bilder flankieren die helle Karte mit Siegel und Satz, Fuge in Berry.
V.append(('Platte in Berry', lambda n: sek(n, '''<div class="in"><div class="mw sv04__mw" data-gruppe>%s<div class="mw__k">%s<p class="mw__kap">%s</p><h2 class="mw__t">%s<br><em>%s</em></h2><div class="knr knr--mitte">%s</div></div>%s</div></div>''' % (
    P69('mw__1'), sv('siegel', 'mw__sg'), kw(QUELLE), e(Z12), e(Z3), kn('Alle Stimmen', 'stimmen.html'), P136('mw__3')))))

# 05 Wie «Angelina», gespiegelt und hell: links die Bildgruppe aus drei Bildern, rechts Satz und zweite Stimme.
V.append(('Wie Angelina, gespiegelt', lambda n: sek(n, '''<div class="in an sv05__an"><div class="cl cl--an" data-gruppe>%s%s%s</div><div class="an__t">%s%s<p class="lt2" data-t>«%s»</p><p class="lt2" data-t>%s</p></div></div>''' % (
    P136('cl__a', '50% 30%', 'Ein Abend in Bensberg'), P132('cl__b'), P89('cl__c'), kap(QUELLE), zitat_titel(), e(EVENT[1]), kw('Gastgeber nach einem Event')))))

# 06 Fenster: das Glas im Kerzenlicht steht, die Seite zieht darüber, der Satz im Fenster.
V.append(('Fenster', lambda n: '''<section class="fe sv sv06" id="stimme" aria-label="Stimme"><div class="fe__b">%s</div><div class="fe__t" data-titel><p class="fe__s"><span class="z"><span>«Fachlich kompetent,</span></span><span class="z"><span>unterstützt unaufdringlich,</span></span><span class="z"><span><em>natürliche Freundlichkeit.»</em></span></span></p></div></section>''' % BAU.img('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%')))

# 07 Heute auf Night: derselbe Aufbau wie heute, auf dem dunklen Grund mit Sand.
V.append(('Heute auf Night', lambda n: sek(n, '''<div class="in st__in">%s<blockquote class="st__q">%s<footer>%s</footer></blockquote></div>''' % (P69('st__b'), st_zeilen(), kap(QUELLE)), 'dunkel tapete st')))

# 08 Heute gespiegelt mit Knöpfen: Satz links, Foto vom Abend rechts, darunter zwei Knöpfe.
V.append(('Gespiegelt mit Knöpfen', lambda n: sek(n, '''<div class="in st__in"><blockquote class="st__q">%s%s<footer>%s</footer><div class="knr">%s%s</div></blockquote>%s</div>''' % (
    kap(QUELLE), st_zeilen(), kap('Privater Abend · alles lief von alleine'), kn('Alle Stimmen', 'stimmen.html'), kn('Abend anfragen', '#anfrage'), P136('st__b')), 'hell tap-h st')))

# 09 Heute mit drei Karten: der heutige Aufbau, darunter drei helle Karten mit weiteren Stimmen.
V.append(('Mit drei Karten', lambda n: sek(n, '''<div class="in st__in">%s<blockquote class="st__q">%s<footer>%s</footer></blockquote></div>
<div class="in"><div class="sv09__k" data-gruppe>%s</div></div>''' % (
    P69('st__b'), st_zeilen(), kap(QUELLE), ''.join('<div class="be__k"><p>«%s»</p><span class="be__u">%s</span></div>' % (e(z), kw(a)) for a, z in (EVENT, EROEFFNUNG, GAST))), 'hell tap-h st')))

# 10 Zwei Karten in der Bildwand (wie «Über mich»): die grosse Karte mit dem Satz, darunter zwei Karten mit weiteren Stimmen.
V.append(('Zwei Karten in der Bildwand', lambda n: sek(n, '''<div class="in"><div class="bento" data-gruppe>
    %s<div class="be__k"><p>%s</p><p class="be__d"><em>%s</em></p><span class="be__u">%s</span></div>
    <div class="be__k be__k--2"><p>«%s»</p><span class="be__u">%s</span></div><div class="be__k be__k--3"><p>«%s»</p><span class="be__u">%s</span></div>%s</div></div>''' % (
    P69('be__1'), e(Z12), e(Z3), kw(QUELLE), e(EVENT[1]), kw('Event'), e(EROEFFNUNG[1]), kw('Eröffnung'), P136('be__4')), 'dunkel tapete')))

# 11 Kacheln (wie «Leistungen»): Kapitelkopf, darunter drei Kacheln mit Foto, Anlass und Stimme.
V.append(('Kacheln', lambda n: sek(n, '''%s<div class="in"><div class="ka sv11__ka" data-gruppe>%s</div></div>''' % (
    kopf('Stimmen', 'Was Gastgeber', 'nach ihrem Abend sagen.'),
    ''.join('<div class="ka__k">%s<h3>%s</h3><p>«%s»</p></div>' % (b, e(a), e(z)) for (a, z), b in ((PRIVAT, P69('ka__b')), (EVENT, P136('ka__b')), (EROEFFNUNG, P132('ka__b'))))))))

# 12 Stimmen-Reihe (wie die Seite «Stimmen»): Bild und Satz im Wechsel, zwei Stimmen, dann der Knopf zu allen.
V.append(('Stimmen-Reihe', lambda n: sek(n, '''<div class="in sms"><article class="sm sm--0" data-gruppe>%s<blockquote class="sm__q">%s<p class="sm__z">«%s»</p></blockquote></article>
<article class="sm sm--1" data-gruppe>%s<blockquote class="sm__q">%s<p class="sm__z">«%s»</p></blockquote></article></div><div class="in"><div class="knr knr--mitte">%s</div></div>''' % (
    P69('sm__b'), kap('Privater Abend · Mai 2026'), e(PRIVAT[1]), P136('sm__b'), kap('Event'), e(EVENT[1]), kn('Alle Stimmen', 'stimmen.html')))))

# 13 Kopf und Zeile: Siegel und Satz als Kapitelkopf, darunter die Zeile mit allen Stimmen wie unter dem Auftakt.
def v13(n):
    zug = ''.join('<span>«%s» · %s</span><i aria-hidden="true"></i>' % (e(z), e(a)) for a, z in STIMMEN)
    return sek(n, '''%s<div class="iz sv13__iz" data-laufband><div class="iz__z"><div class="iz__h">%s</div><div class="iz__h" aria-hidden="true">%s</div></div></div>''' % (
        kopf('Stimmen', Z12, Z3, QUELLE), zug, zug))
V.append(('Kopf und Zeile', v13))

# 14 Satz zwischen zwei Bildern: zwei Bilder links und rechts, der Satz mittig dazwischen, auf Night.
V.append(('Satz zwischen zwei Bildern', lambda n: sek(n, '''<div class="in sv14__in" data-gruppe>%s<blockquote class="sv14__q">%s%s<footer>%s</footer></blockquote>%s</div>''' % (
    P69('sv14__b'), kap(QUELLE), st_zeilen(), kap('Privater Abend'), P136('sv14__b')), 'dunkel tapete st')))

# 15 Kopf und ein grosses Bild: Siegel und Satz als Kapitelkopf, darunter ein einziges breites Foto mit Bildzeile.
V.append(('Kopf und grosses Bild', lambda n: sek(n, '''%s<div class="in"><div data-gruppe>%s</div></div>''' % (
    kopf('Stimmen', Z12, Z3, QUELLE), P136('sv15__b', '50% 32%', 'Ein Abend in Bensberg · Dezember 2025')))))

# ---------------------------------------------------------------- Seiten
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="stimme.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="stimme.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
