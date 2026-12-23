#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero, neue Richtung: 20 Fassungen (05.11.2026).
Robert nach Bildreihen: «geh mal weg von dem Bildband, überleg dir mal 20 neue Alternativen … keine riesigen Bilder links oder rechts
plakatiert … Ich will nicht, dass es so homogen aussieht wie der Rest der Seite.» Darum: der Kopf hebt sich ab, durch Schrift, Flächen,
Rahmenlinien, Teilung, kleine Bilder an überraschender Stelle. Bausteine bleiben ihre (Farben, Schriften, Siegel, Rahmenlinie, Berry-Platte,
Night-Tapete, Knopf, Nachschenken aus dem Charakterblatt). Titel immer gross, Satz um 20 px. Nichts läuft dauerhaft.
Fotos nur solche, die auf «Leistungen» sonst nicht stehen (ausser der Flasche, die heute im Kopf steht).   python3 bau.py → 00 … 20"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('neu.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'
L1, L2 = 'Ich halte dir', 'den Rücken frei.'
LEIST = ['Empfang deiner Gäste', 'Gästebetreuung', 'Koordination des Ablaufs', 'Wein und Service am Tisch', 'Die Details im Hintergrund']
FAKTEN = [('Gastronomie&shy;betriebswirtin', 'IST-Studieninstitut · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), ('Seit 2009', 'in der gehobenen Gastronomie')]
F = {'flasche': ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 28%'),
     'hand': ('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', '50% 45%'),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%'),
     'p158': ('p158.jpg', 'Angelina zwischen den Stühlen', '50% 22%'),
     'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%'),
     'p140': ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%'),
     'tafel': ('tafel.jpg', 'Die gedeckte Tafel', '50% 55%'),
     'p156': ('p156.jpg', 'Wein wird eingeschenkt', '50% 40%'),
     'studio': ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 20%')}


def hb(k, kl='', sw=False, lage=None, k_=0):
    b, alt, l = F[k]
    return '<figure class="hb %s%s" style="--k:%d">%s</figure>' % (kl, ' sw' if sw else '', k_, img(b, alt, lage or l, True))


def ib(k, kl='', sw=False):
    """Bild in der Zeile des Titels."""
    b, alt, l = F[k]
    w, h = 1080, 1350
    return '<span class="ib %s%s"><img src="bilder/%s" alt="%s" width="%d" height="%d" loading="eager" decoding="sync" fetchpriority="high" style="object-position:%s"></span>' % (kl, ' sw' if sw else '', b, e(alt), w, h, l)


def T(a=L1, b=L2): return BAU.titel(a, b, 'h1', 'ak__t')
SG = lambda kl='ak__sg': sv('siegel', kl)
KAP = kap('Leistungen')
S = '<p class="ak__s">%s</p>' % e(SATZ)
def K(dunkel=False, zwei=False, k=5):
    kh = ' kn--hell' if dunkel else ''
    return '<div class="knr" data-auf style="--k:%d">%s%s</div>' % (k, kn('Abend anfragen', 'index.html#anfrage', kh), kn('Der Abend', 'index.html#abend', kh) if zwei else '')
def sek(n, inner, grund=''): return '<section class="at hn hn%02d %s" id="kopf" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)
def mitte(*teile, kl=''): return '<div class="hn__m %s">%s</div>' % (kl, ''.join(teile))

V = []  # (Name, Funktion, Körperklasse)
# 01 Nur Schrift: der Titel riesig mittig auf Papier, kein Foto.
V.append(('Nur Schrift, riesig', lambda n: sek(n, mitte(SG(), KAP, T(), S, K())), ''))
# 02 Nur Schrift auf Night: dunkle Rautentapete, Titel in Weiss und Sand.
V.append(('Nur Schrift auf Night', lambda n: sek(n, mitte(SG(), KAP, T(), S, K(True)), 'dunkel tapete'), 'hvd'))
# 03 Zweigeteilt: links Papier, rechts Night; «Ich halte dir» links, «den Rücken frei.» rechts, über die Kante gestaffelt.
V.append(('Zweigeteilt hell und dunkel', lambda n: sek(n, '<div class="hn03__l">%s%s<h1 class="ak__t hn03__t"><span class="z"><span>%s</span></span><span class="sr"> %s</span></h1>%s</div><div class="hn03__r"><p class="ak__t hn03__t" aria-hidden="true"><span class="z"><span><em>%s</em></span></span></p>%s</div>' % (SG(), KAP, e(L1), e(L2), S, e(L2), K(True))), 'hvs'))
# 04 Oben Night, unten Papier: Titel im Dunkeln, ein kleines Porträt sitzt auf der Kante, Satz darunter.
V.append(('Oben dunkel, unten hell', lambda n: sek(n, '<div class="hn04__o">%s%s</div>%s<div class="hn04__u">%s%s</div>' % (KAP, T(), hb('flasche', 'hn04__b'), S, K())), 'hvd'))
# 05 Bilder im Titel: kleine Fotos stehen zwischen den Wörtern.
V.append(('Bilder im Titel', lambda n: sek(n, mitte(KAP, '<h1 class="ak__t"><span class="z"><span>Ich %s halte dir</span></span><span class="z"><span><em>den Rücken %s frei.</em></span></span></h1>' % (ib('hand'), ib('p132')), S, K())), ''))
# 06 Ein Bild zwischen den Zeilen: erste Zeile, ein schmales Querbild, zweite Zeile.
V.append(('Bild zwischen den Zeilen', lambda n: sek(n, mitte(KAP, '<h1 class="ak__t"><span class="z"><span>%s</span></span><span class="hn06__b">%s</span><span class="z"><span><em>%s</em></span></span></h1>' % (
    e(L1), ib('tafel', 'ib--quer'), e(L2)), S, K())), ''))
# 07 Diagonale: erste Zeile oben links, ein kleines Porträt in der Mitte, zweite Zeile unten rechts.
V.append(('Diagonale', lambda n: sek(n, '<div class="hn07__g"><p class="ak__t hn07__1" aria-hidden="true"><span class="z"><span>%s</span></span></p><div class="hn07__k">%s%s</div>%s<div class="hn07__s">%s%s</div><h1 class="ak__t hn07__2"><span class="sr">%s </span><span class="z"><span><em>%s</em></span></span></h1></div>' % (
    e(L1), SG(), KAP, hb('studio', 'hn07__b'), S, K(), e(L1), e(L2))), ''))
# 08 Im Rahmen auf Night: ein fein doppelt gerahmtes Feld mittig, wie ihre Kacheln, darin alles.
V.append(('Im Rahmen auf Night', lambda n: sek(n, '<div class="hn08__r">%s</div>' % mitte(SG(), KAP, T(), S, K(True)), 'dunkel tapete'), 'hvd'))
# 09 Nachschenken: ein kleines gerahmtes Porträt, das Bild steigt darin herauf wie Wein ins Glas; der Titel darunter.
V.append(('Nachschenken', lambda n: sek(n, mitte('<div class="hn09__f"><div class="hn09__i">%s</div></div>' % img('p156.jpg', 'Wein wird eingeschenkt', '50% 40%', True), KAP, T(), S, K())), ''))
# 10 Kleine Fotos um den Titel: vier kleine Fotos verstreut um den Titel in der Mitte.
V.append(('Kleine Fotos um den Titel', lambda n: sek(n, hb('hand', 'hn10__1') + hb('p132', 'hn10__2', k_=1) + hb('p158', 'hn10__3', True, k_=2) + hb('kerzen', 'hn10__4', k_=3) + mitte(SG(), KAP, T(), S, K())), ''))
# 11 Unten links verankert: Satz oben rechts, der Titel riesig unten links, ein kleines Foto unten rechts.
V.append(('Unten links verankert', lambda n: sek(n, '<div class="hn11__o">%s%s</div><div class="hn11__s">%s%s</div><div class="hn11__t">%s</div>%s' % (SG(), KAP, S, K(), T(), hb('hand', 'hn11__b'))), ''))
# 12 Drei Spalten mit Haarlinien: Siegel, Titel, Satz, getrennt von feinen senkrechten Linien.
V.append(('Drei Spalten, feine Linien', lambda n: sek(n, '<div class="hn12__g"><div class="hn12__1">%s%s</div><div class="hn12__2">%s</div><div class="hn12__3">%s%s</div></div>' % (SG(), KAP, T(), S, K())), ''))
# 13 Berry-Platte mittig: auf Papier eine Platte in Berry mit dem Titel, der Satz darunter auf Papier.
V.append(('Berry-Platte mittig', lambda n: sek(n, mitte('<div class="hn13__p">%s%s%s</div>' % (SG(), KAP, T()), S, K())), ''))
# 14 Die fünf Leistungen als Zeile: Titel und Satz oben, darunter ihre fünf Leistungen mit kleinem Foto, durch Linien getrennt.
def v14(n):
    kl = ['hand', 'p140', 'p158', 'p132', 'kerzen']
    zeile = ''.join('<div class="hn14__z" style="--k:%d">%s<b>%s</b></div>' % (i, hb(k, sw=(k == 'p158'), k_=i), e(t)) for i, (k, t) in enumerate(zip(kl, LEIST)))
    return sek(n, '<div class="hn__zwei">%s%s%s%s</div><div class="hn14__r">%s</div>' % (KAP, T(), S, K(), zeile))
V.append(('Die fünf Leistungen', v14, ''))
# 15 Titel auf der Linie: eine feine Berry-Linie zieht sich unter dem Titel durch, am Ende steht ein kleines Foto darauf.
V.append(('Titel auf der Linie', lambda n: sek(n, '<div class="hn15__o">%s%s</div><div class="hn15__t">%s%s</div><i class="hn15__l"></i><div class="hn15__u">%s%s</div>' % (SG(), KAP, T(), hb('hand', 'hn15__b'), S, K())), ''))
# 16 Licht im Dunkeln: Night, ein kleines Foto mit Kerzenlicht über dem Titel.
V.append(('Licht im Dunkeln', lambda n: sek(n, mitte(hb('p132', 'hn16__b'), KAP, T(), S, K(True)), 'dunkel tapete'), 'hvd'))
# 17 Abschlüsse statt Fotos: Night, Titel gross links, rechts ruhig ihre drei Abschlüsse zwischen Linien.
V.append(('Abschlüsse statt Fotos', lambda n: sek(n, '<div class="hn17__t">%s%s%s%s</div><div class="hn17__f" data-auf style="--k:6">%s</div>' % (
    SG(), KAP, T(), S + K(True), ''.join('<div><b>%s</b><small>%s</small></div>' % (b, kw(z)) for b, z in FAKTEN)), 'dunkel tapete'), 'hvd'))
# 18 Treppe: erste Zeile links, zweite Zeile rechts, riesig; Satz und Knopf unten links.
V.append(('Treppe', lambda n: sek(n, '<div class="hn18__k">%s%s</div>%s<div class="hn18__u">%s%s</div>' % (SG(), KAP, T(), S, K())), ''))
# 19 Ein schmales Querbild: Titel mittig auf einer Zeile, Satz, Knopf, darunter ein einziges Querbild der Tafel.
V.append(('Ein schmales Querbild', lambda n: sek(n, mitte(KAP, T(), S, K(), hb('tafel', 'hn19__b', k_=6), kl='hn__eins')), ''))
# 20 Mit Leistungsleiste: Night, Titel mittig, unten die Berry-Leiste mit ihren fünf Leistungen, ruhig stehend.
V.append(('Mit Leistungsleiste', lambda n: sek(n, mitte(SG(), KAP, T(), S, K(True)) + '<div class="iz hn20__iz" data-auf style="--k:7"><div class="iz__h">%s</div></div>' % ''.join('<span>%s</span>%s' % (e(t), '' if i == 4 else '<i aria-hidden="true"></i>') for i, t in enumerate(LEIST)), 'dunkel tapete'), 'hvd'))

liste = [(0, 'Heutiger Stand', None, '')] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, koerper in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Neu %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="neu.css?v=%s"></head>' % (VER, VER), 1)
    if koerper: s = s.replace('<body', '<body class="%s"' % koerper, 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
