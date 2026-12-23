#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero: 15 Fassungen (05.11.2026).
In der Sprache der Seite (Robert 05.11.: keine neue Welt je Abschnitt): Siegel, Kapitelzeile, Titel aus dem Schlitz, Knopf mit Knauf,
Fotos mit runden Ecken und weichem Schatten, Papier- oder Night-Tapete, Platte in Berry, Karte über dem Foto, Bildgruppe, Rahmenlinie,
Infozeile. Titel immer gross (am Desktop um 100 px), Satz um 20 px. Fotos beginnen unter der Leiste.
Runde 2 (16–30) am selben Abend dazu, gleiche Regeln. Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 30.html"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('hero.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')

SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'
LEIST = ['Empfang deiner Gäste', 'Gästebetreuung', 'Koordination des Ablaufs', 'Wein und Service am Tisch', 'Die Details im Hintergrund']


def hb(b, alt, kl='', lage='50% 30%', k=0):
    """Hero-Foto: sofort geladen, runde Ecken, weicher Schatten, zoomt beim Aufgehen in Ruhe."""
    return '<figure class="hb %s" style="--k:%d">%s</figure>' % (kl, k, img(b, alt, lage, True))


FLASCHE = lambda kl='', lage='50% 30%', k=0: hb('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', kl, lage, k)
HAND = lambda kl='', lage='50% 50%', k=0: hb('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', kl, lage, k)
EINSCH = lambda kl='', lage='50% 40%', k=0: hb('einschenken.jpg', 'Sekt wird eingeschenkt, Schwarzweiss', kl + ' sw', lage, k)
GLAS = lambda kl='', lage='50% 50%', k=0: hb('glas.jpg', 'Ein Glas Weisswein im Kerzenlicht', kl, lage, k)
P158 = lambda kl='', lage='50% 25%', k=0: hb('p158.jpg', 'Angelina am Tisch, Schwarzweiss', kl + ' sw', lage, k)
GANG = lambda kl='', lage='50% 40%', k=0: hb('gang.jpg', 'Angelina bringt die Gläser', kl, lage, k)
P136 = lambda kl='', lage='50% 30%', k=0: hb('p136.jpg', 'Angelina schenkt nach', kl, lage, k)


def text(kl='', knoepfe=1, dunkel=False):
    kh = ' kn--hell' if dunkel else ''
    k2 = kn('Der Abend', 'index.html#abend', kh) if knoepfe == 2 else ''
    return ('<div class="hv__t %s">%s%s%s<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div></div>' % (
        kl, sv('siegel', 'ak__sg'), kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ),
        kn('Abend anfragen', 'index.html#anfrage', kh), k2))


def sek(n, inner, grund='', ):
    return '<section class="at hv hv%02d %s" id="kopf" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)


V = []  # (Name, Funktion, dunkle Leiste?)
# 01 Gespiegelt: das Foto links vom Rand her, der Text rechts auf Papier.
V.append(('Gespiegelt', lambda n: sek(n, FLASCHE('hv01__b') + text()), False))
# 02 Foto gerahmt: der Text links, das Foto rechts frei stehend mit runden Ecken, unter der Leiste.
V.append(('Foto frei stehend', lambda n: sek(n, text() + FLASCHE('hv02__b')), False))
# 03 Zwei Bilder versetzt: rechts Flasche hoch und Handschuh tiefer, wie die Bildgruppe auf «Über mich».
V.append(('Zwei Bilder versetzt', lambda n: sek(n, text() + '<div class="hv__g">%s%s</div>' % (FLASCHE('hv03__1', k=0), HAND('hv03__2', '50% 45%', 1))), False))
# 04 Bildgruppe aus drei: Flasche gross, Einschenken in Schwarzweiss, Handschuh, wie «Angelina» auf der Startseite.
V.append(('Bildgruppe aus drei', lambda n: sek(n, text() + '<div class="hv__g">%s%s%s</div>' % (FLASCHE('hv04__1'), EINSCH('hv04__2', k=1), HAND('hv04__3', k=2))), False))
# 05 Titel mittig, drei Bilder darunter: wie der Auftakt der Startseite, die Bilder als Reihe mit runden Ecken.
V.append(('Titel mittig, Bildreihe', lambda n: sek(n, text('hv__m') + '<div class="hv05__r">%s%s%s</div>' % (HAND('', '50% 45%', 0), FLASCHE('', '50% 25%', 1), GLAS('', '50% 50%', 2))), False))
# 06 Karte über dem Foto: grosses Foto rechts, die helle Karte mit dem Titel liegt links darauf (wie «Der Abend»).
V.append(('Karte über dem Foto', lambda n: sek(n, FLASCHE('hv06__b', '50% 28%') + '<div class="hv06__k">%s</div>' % text()), False))
# 07 Heute auf Night: der heutige Aufbau auf dem dunklen Grund, Akzent Sand.
V.append(('Heute auf Night', lambda n: sek(n, text(dunkel=True) + FLASCHE('hv07__b'), 'dunkel tapete'), True))
# 08 Platte in Berry: rechts drei Fotos in der Berry-Fuge (wie der Ablauf der Startseite).
V.append(('Platte in Berry', lambda n: sek(n, text() + '<div class="hv08__p">%s%s%s</div>' % (FLASCHE('hv08__1'), HAND('hv08__2', '50% 40%', 1), GLAS('hv08__3', '50% 50%', 2))), False))
# 09 Titel links, Satz rechts, vier Bilder darunter: wie die Bildwand im Auftakt der Startseite.
V.append(('Bildwand darunter', lambda n: sek(n, '<div class="hv09__o">%s</div><div class="hv09__r">%s%s%s%s</div>' % (
    text(), HAND('', '50% 45%', 0), FLASCHE('', '50% 25%', 1), EINSCH('', '50% 40%', 2), GLAS('', '50% 50%', 3))), False))
# 10 Gespiegelt auf Night: das Foto links frei stehend, der Text rechts, dunkel.
V.append(('Gespiegelt auf Night', lambda n: sek(n, FLASCHE('hv10__b') + text(dunkel=True), 'dunkel tapete'), True))
# 11 Zwei Bilder flankieren: Flasche links, Handschuh rechts, der Titel mittig dazwischen.
V.append(('Zwei Bilder flankieren', lambda n: sek(n, FLASCHE('hv11__b') + text('hv__m') + HAND('hv11__b', '50% 45%', 1)), False))
# 12 Rahmenlinie: feine Linie um den ganzen ersten Bildschirm und um das Foto, wie ihre Kacheln.
V.append(('Rahmenlinie', lambda n: sek(n, '<div class="hv12__r">%s<div class="hv12__f">%s</div></div>' % (text(knoepfe=2), FLASCHE('hv12__b'))), False))
# 13 Schwarzweiss und Farbe: rechts zwei Fotos nebeneinander, eines in Schwarzweiss, eines in Farbe.
V.append(('Schwarzweiss und Farbe', lambda n: sek(n, text() + '<div class="hv13__p">%s%s</div>' % (P158('hv13__1'), HAND('hv13__2', '50% 45%', 1))), False))
# 14 Auf Berry: der ganze Kopf in Berry, Titel in Weiss und Sand, das Foto rechts frei stehend.
V.append(('Auf Berry', lambda n: sek(n, text(dunkel=True) + FLASCHE('hv14__b'), 'dunkel'), True))
# 15 Mit Leistungszeile: der heutige Aufbau, unten läuft die Berry-Zeile mit den fünf Leistungen.
def v15(n):
    zug = ''.join('<span>%s</span><i aria-hidden="true"></i>' % e(t) for t in LEIST)
    return sek(n, '<div class="hv15__o">%s%s</div><div class="iz" data-laufband><div class="iz__z"><div class="iz__h">%s</div><div class="iz__h" aria-hidden="true">%s</div></div></div>' % (
        text(knoepfe=2), FLASCHE('hv15__b'), zug, zug))
V.append(('Mit Leistungszeile', v15, False))

# ================================================================ Runde 2 (16–30, Robert 05.11.2026: «Bitte 15 weitere Alternativen.»)
STUDIO = lambda kl='', lage='50% 22%', k=0: hb('studio.jpg', 'Angelina im weissen Hemd mit Fliege', kl, lage, k)
P152 = lambda kl='', lage='50% 30%', k=0: hb('p152.jpg', 'Angelina mit einer Flasche, Schwarzweiss', kl + ' sw', lage, k)
P156 = lambda kl='', lage='50% 40%', k=0: hb('p156.jpg', 'Wein wird eingeschenkt, Schwarzweiss', kl + ' sw', lage, k)
KERZEN = lambda kl='', lage='50% 55%', k=0: hb('kerzen.jpg', 'Kerzen auf der Tafel', kl, lage, k)
P140 = lambda kl='', lage='50% 30%', k=0: hb('p140.jpg', 'Angelina am Tisch der Gäste', kl, lage, k)
KACHELN = [('Empfang deiner Gäste', 'einschenken.jpg', '50% 40%', True), ('Gästebetreuung', 'p140.jpg', '50% 30%', False),
           ('Koordination des Ablaufs', 'gang.jpg', '50% 40%', False), ('Wein und Service am Tisch', 'handschuh.jpg', '50% 45%', False),
           ('Die Details im Hintergrund', 'kerzen.jpg', '50% 55%', False)]
FAKTEN = [('Gastronomie&shy;betriebswirtin', 'IST-Studieninstitut · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), ('Seit 2009', 'in der gehobenen Gastronomie')]
def anfrage_leiste():
    return ('<form class="al hv27__al" action="../../index.html#anfrage" data-auf style="--k:6">'
            '<label><small>%s</small><select name="anlass"><option>Privates Dinner</option><option>Geburtstag</option><option>Jubiläum</option><option>Feier zu Hause</option></select></label>'
            '<label><small>%s</small><input type="date" name="datum"></label>'
            '<label><small>%s</small><select name="gaeste"><option>bis 6 Gäste</option><option selected>bis 10 Gäste</option><option>bis 16 Gäste</option><option>mehr</option></select></label>'
            '<button class="kn" type="submit"><span>%s</span><i>%s</i></button></form>') % (kw('Anlass'), kw('Datum'), kw('Gäste'), kw('Abend anfragen'), BAU.PF)

# 16 Bildgruppe um die Karte (wie «Kaum sitzt du»): links und rechts ein hohes Foto, mittig die helle Karte, darunter zwei Fotos.
V.append(('Bildgruppe um die Karte', lambda n: sek(n, '<div class="hv16__g">%s<div class="hv16__k">%s</div>%s%s%s</div>' % (
    FLASCHE('hv16__1'), text('hv__m'), GLAS('hv16__2', k=1), KERZEN('hv16__3', k=2), HAND('hv16__4', '50% 45%', 3))), False))
# 17 Bilder oben, Titel unten: drei Fotos unter der Leiste, darunter Titel links und Satz rechts.
V.append(('Bilder oben, Titel unten', lambda n: sek(n, '<div class="hv17__r">%s%s%s</div><div class="hv09__o hv17__o">%s</div>' % (
    EINSCH('', '50% 40%', 0), FLASCHE('', '50% 25%', 1), KERZEN('', '50% 55%', 2), text())), False))
# 18 Mit Fakten-Band: der Text links trägt unten das Band mit ihren Abschlüssen (wie «Angelina» auf der Startseite), Foto rechts.
V.append(('Mit Fakten-Band', lambda n: sek(n, '<div class="hv18__l">%s<div class="bel hv18__bel" data-auf style="--k:6">%s</div></div>%s' % (
    text(), ''.join('<div><b>%s</b><small>%s</small></div>' % (b, kw(z)) for b, z in FAKTEN), FLASCHE('hv18__b'))), False))
# 19 Night, Titel mittig, drei Bilder darunter: Schwarzweiss, Farbe, Schwarzweiss.
V.append(('Night, Bildreihe', lambda n: sek(n, text('hv__m', dunkel=True) + '<div class="hv05__r">%s%s%s</div>' % (P156('', '50% 40%', 0), FLASCHE('', '50% 25%', 1), P152('', '50% 25%', 2)), 'dunkel tapete hv05'), True))
# 20 Karte über dem Foto, gespiegelt, auf Night: Foto links, die helle Karte rechts darauf.
V.append(('Karte über dem Foto, Night', lambda n: sek(n, FLASCHE('hv20__b', '50% 28%') + '<div class="hv06__k hv20__k">%s</div>' % text(), 'dunkel tapete hv06'), True))
# 21 Mit den fünf Leistungen: Titel oben, darunter fünf kleine Kacheln mit Foto und Name.
V.append(('Mit den fünf Leistungen', lambda n: sek(n, '<div class="hv09__o">%s</div><div class="hv21__r">%s</div>' % (
    text(), ''.join('<div class="hv21__k" style="--k:%d">%s<b>%s</b></div>' % (i, hb(b, t, 'sw' if sw else '', l, i), e(t)) for i, (t, b, l, sw) in enumerate(KACHELN)))), False))
# 22 Porträt im Studio: das klare Porträt mit Fliege links, der Text rechts.
V.append(('Porträt im Studio', lambda n: sek(n, STUDIO('hv22__b') + text()), False))
# 23 Rahmenlinie um den Text: der Text sitzt in einem fein gerahmten Feld wie ihre Kacheln, das Foto daneben frei.
V.append(('Rahmen um den Text', lambda n: sek(n, '<div class="hv23__f">%s</div>%s' % (text(), FLASCHE('hv23__b'))), False))
# 24 Ganze Platte in Berry: Karte mittig, links und rechts je zwei Fotos in der Berry-Fuge (wie der Ablauf).
V.append(('Ganze Platte in Berry', lambda n: sek(n, '<div class="hv24__p">%s%s<div class="hv24__k">%s</div>%s%s</div>' % (
    FLASCHE('hv24__1'), EINSCH('hv24__2', k=1), text('hv__m', knoepfe=2), HAND('hv24__3', '50% 45%', 2), GLAS('hv24__4', k=3))), False))
# 25 Heute in Schwarzweiss: der heutige Aufbau mit einem Schwarzweiss-Foto, das Foto steht frei.
V.append(('Heute in Schwarzweiss', lambda n: sek(n, text() + P152('hv02__b', '50% 25%')), False))
# 26 Zwei Fotos übereinander: rechts zwei breite Fotos gestapelt, links der Text.
V.append(('Zwei Fotos übereinander', lambda n: sek(n, text() + '<div class="hv26__p">%s%s</div>' % (P140('', '50% 30%', 0), GLAS('', '50% 62%', 1))), False))
# 27 Mit Anfrage-Leiste: Text und Foto, unten quer die helle Anfrage-Leiste der Startseite (Anlass, Datum, Gäste).
V.append(('Mit Anfrage-Leiste', lambda n: sek(n, text() + FLASCHE('hv02__b') + anfrage_leiste()), False))
# 28 Mit einer Stimme: Text links, Foto rechts, darauf unten die kleine helle Karte mit einem Satz eines Gastgebers.
V.append(('Mit einer Stimme', lambda n: sek(n, text() + '<div class="hv28__w">%s<blockquote class="hv28__k" data-auf style="--k:7"><p>«Fachlich kompetent, unterstützt unaufdringlich, <em>natürliche Freundlichkeit.»</em></p>%s</blockquote></div>' % (
    FLASCHE('hv28__b'), kap('Gastgeber nach ihrem Abend · Mai 2026'))), False))
# 29 Night, zwei Bilder flankieren: Schwarzweiss links, Kerzen rechts, Titel mittig.
V.append(('Night, zwei Bilder flankieren', lambda n: sek(n, P156('hv11__b') + text('hv__m', dunkel=True) + KERZEN('hv11__b', '50% 55%', 1), 'dunkel tapete hv11'), True))
# 30 Zwei Blätter: links ein helles Blatt mit dem Text, rechts das Foto, beide gleich hoch nebeneinander.
V.append(('Zwei Blätter', lambda n: sek(n, '<div class="hv30__k">%s</div>%s' % (text(), FLASCHE('hv30__b'))), False))

liste = [(0, 'Heutiger Stand', None, False)] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, dunkel in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="hero.css?v=%s"></head>' % (VER, VER), 1)
    if dunkel: s = s.replace('<body', '<body class="hvd"', 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
