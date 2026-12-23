#!/usr/bin/env python3
"""Angelina Strelow · Unterseite Stimmen · Abschnitt «Ein Abend · Dezember 2025»: 15 Fassungen (05.11.2026).
In der Sprache der Seite: Night mit Tapete, Siegel, Titel aus dem Schlitz, runde Bildecken mit Schatten, helle Karte, Platte in Berry,
Bildgruppe, Bildwand, Fenster, Kacheln, feine Linien in Sand; keine Rahmen um Bilder; Bewegung nach der Uhr beim Hereinkommen.
Nur Fotos dieses Abends. Text wörtlich wie heute, die Stationen nur als Wörter aus diesem Text.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('vx.css', 'vx.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab dunkel tapete abend">')
Z = basis.index('</section>', A) + len('</section>')

KAP, T1, T2 = 'Ein Abend · Dezember 2025', 'Stell dir vor,', 'du darfst einfach Gast sein.'
SATZ = ('Klaus und Tanja haben mir ihr Vertrauen geschenkt, und ich durfte ihren Abend in ihren eigenen vier Wänden begleiten. Vom Sektempfang über ein '
        'Flying Buffet bis zur Sitzordnung mit Memory-Spiel. Das Dreigängemenü, liebevoll von Klaus selbst zubereitet, hatte das Gänseessen als zentrales '
        'Thema und wurde begleitet von abgestimmten Weinen.')
I = {'teller': ('teller.jpg', 'Der Gang kommt', '50% 50%', False), 'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%', False),
     'p155': ('p155.jpg', 'Der Abend im Gange', '50% 50%', True), 'tisch': ('tisch.jpg', 'Nachschenken am Tisch', '50% 40%', False),
     'p151': ('p151.jpg', 'Flaschen und Gläser für den Empfang', '50% 50%', True), 'p150': ('p150.jpg', 'Die gedeckte Tafel im Abendlicht', '50% 50%', False),
     'p136': ('p136.jpg', 'Angelina schenkt am Tisch ein', '50% 35%', False), 'tafel': ('tafel.jpg', 'Die lange Tafel', '50% 55%', False),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%', False)}
GAENGE = [('Sektempfang', '', 'p151'), ('Flying Buffet', '', 'p150'), ('Sitzordnung mit Memory-Spiel', '', 'tafel'),
          ('Dreigängemenü', 'Liebevoll von Klaus selbst zubereitet, das Gänseessen als zentrales Thema.', 'teller'), ('Abgestimmte Weine', '', 'tisch')]


def f(n, kl='', k=0, v='', zeile='', lage=None, sw=None):
    b, alt, l, s = I[n]; s = s if sw is None else sw
    z = '<figcaption>%s</figcaption>' % B.kw(zeile) if zeile else ''
    return '<figure class="bi %s%s%s" style="--k:%d"%s>%s%s</figure>' % (kl, ' sw' if s else '', (' ' + v) if v else '', k, ' data-v' if v else '', B.img(b, alt, lage or l), z)
def nackt(n, lage=None): b, alt, l, s = I[n]; return B.img(b, alt, lage or l)
SG = B.sv('siegel', 'ko__sg vx__sg')
TITEL = B.titel(T1, T2)
S = '<p class="lt2" data-t>%s</p>' % e(SATZ)
KOPF = B.kopf(KAP, T1, T2, SATZ)
LINKS = SG + B.kap(KAP) + TITEL + S
def sek(n, inner, extra='dunkel tapete'): return '<section class="ab %s vx vxs%02d" id="abend-kap">%s</section>' % (extra, n, inner)
KN = '<div class="vx__kn"><button class="vx__p" data-band-l aria-label="Zurück"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg></button><button class="vx__p" data-band-r aria-label="Weiter"><svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5"/></svg></button></div>'

V = []
# 01 Bildwand: Kopf mittig, darunter fünf Bilder Wand an Wand bis an die Ränder, sie steigen nacheinander herauf.
V.append(('Bildwand', lambda n: sek(n, '<div class="in">%s</div><div class="vx01__w">%s</div>' % (
    KOPF, ''.join('<div class="v-st" data-v style="--k:%d">%s</div>' % (k, nackt(x)) for k, x in enumerate(('teller', 'kerzen', 'tisch', 'p155', 'p150')))))))
# 02 Karte über dem Foto: grosses Foto rechts, die helle Karte mit Titel und Text schwebt links darüber.
V.append(('Karte über dem Foto', lambda n: sek(n, '<div class="vx02">%s<div class="vx-k vx02__k v-s" data-v>%s</div></div>' % (
    f('tisch', 'vx02__b', 0, 'v-z'), B.kap(KAP) + TITEL + S))))
# 03 Platte in Berry: vier Bilder des Abends um die dunkle Mitte, die Bilder steigen in ihren Feldern herauf.
V.append(('Platte in Berry', lambda n: sek(n, '<div class="in"><div class="vx03__p">%s%s<div class="vx03__k">%s</div>%s%s</div></div>' % (
    f('teller', 'vx03__1', 0, 'v-st'), f('p155', 'vx03__2', 2, 'v-st'), SG + B.kap(KAP) + TITEL + S, f('kerzen', 'vx03__3', 1, 'v-st'), f('tisch', 'vx03__4', 3, 'v-st')))))
# 04 Zwei Spalten wie «Für welche Abende»: Text links, rechts die Bildgruppe aus drei Bildern, sie schwebt nacheinander herauf.
V.append(('Text und Bildgruppe', lambda n: sek(n, '<div class="in an"><div class="an__t">%s</div><div class="cl cl--an" data-gruppe>%s%s%s</div></div>' % (
    LINKS, f('tisch', 'cl__a', 0, '', 'Weinbegleitung'), f('kerzen', 'cl__b'), f('p155', 'cl__c')))))
# 05 Der Abend in Stationen: Titel und Text nebeneinander, darunter jede Station als Zeile zwischen feinen Linien, mit ihrem Bild.
V.append(('Der Abend in Stationen', lambda n: sek(n, '<div class="in"><div class="vx05__o"><div>%s%s%s</div>%s</div><div class="vx05__z">%s</div></div>' % (
    SG, B.kap(KAP), TITEL, S, ''.join('<article class="vx05__r v-s" data-v><div><h3>%s</h3>%s</div>%s</article>' % (e(t), ('<p>%s</p>' % e(u)) if u else '', f(b, 'vx05__b', 0, 'v-z')) for t, u, b in GAENGE)))))
# 06 Fenster: der Titel steht im Fenster auf den Kerzen, die Seite zieht darüber; darunter Text und drei Bilder.
V.append(('Fenster', lambda n: sek(n, '<div class="vx06__f"><div class="vx06__fb">%s</div><div class="vx06__ft">%s%s</div></div><div class="in"><p class="lt2 vx06__s" data-t>%s</p><div class="vx06__r" data-gruppe>%s%s%s</div></div>' % (
    nackt('kerzen'), B.kap(KAP), '<p class="vx06__t"><span>%s</span><em>%s</em></p>' % (e(T1), e(T2)), e(SATZ), f('teller', 'vx06__b'), f('tisch', 'vx06__b'), f('p155', 'vx06__b')))))
# 07 Seitenkopf-Art: Titel und Text links, rechts zwei Bilder übereinander, sie ziehen sich langsam heran.
V.append(('Text links, zwei Bilder rechts', lambda n: sek(n, '<div class="in vx07"><div class="vx07__t">%s</div><div class="vx07__b">%s%s</div></div>' % (
    LINKS, f('teller', 'vx07__1', 0, 'v-z'), f('p155', 'vx07__2', 1, 'v-z')))))
# 08 Kacheln: Kopf mittig, darunter die Stationen des Abends als Kacheln mit Bild, sie steigen nacheinander herauf.
V.append(('Kacheln der Stationen', lambda n: sek(n, '<div class="in">%s<div class="ka vx08__ka" data-gruppe>%s</div></div>' % (
    KOPF, ''.join('<article class="ka__k">%s<h3>%s</h3>%s</article>' % (f(b, 'ka__b'), e(t), ('<p>%s</p>' % e(u)) if u else '') for t, u, b in GAENGE)))))
# 09 Band zum Blättern: Titel links, Text und zwei Knäufe rechts, darunter das Band mit den Bildern des Abends.
V.append(('Band zum Blättern', lambda n: sek(n, '<div class="in vx09__o"><div>%s%s%s</div><div>%s%s</div></div><div class="vx09__band" data-band data-gruppe>%s</div>' % (
    SG, B.kap(KAP), TITEL, S, KN, ''.join(f(x, 'vx09__b', 0, '', z) for x, z in (('teller', 'Der Gang'), ('kerzen', 'Die Tafel'), ('p155', ''), ('tisch', 'Weinbegleitung'), ('p151', 'Empfang'), ('p150', ''), ('tafel', 'Sitzordnung')))))))
# 10 Zwischen zwei Bildern: Titel und Text mittig, links kommt ein Bild von unten, rechts eins von oben.
V.append(('Zwischen zwei Bildern', lambda n: sek(n, '<div class="in vx10">%s<div class="vx10__m">%s</div>%s</div>' % (
    f('p136', 'vx10__l'), SG + B.kap(KAP) + TITEL + S, f('kerzen', 'vx10__r')))))
# 11 Raster: die dunkle Textfläche oben links, die Bilder des Abends füllen das Raster, alles schwebt nacheinander herauf.
V.append(('Raster', lambda n: sek(n, '<div class="in"><div class="vx11" data-gruppe><div class="vx11__k">%s</div>%s%s%s%s%s</div></div>' % (
    SG + B.kap(KAP) + TITEL + S, f('tafel', 'vx11__a'), f('teller', 'vx11__b'), f('p155', 'vx11__c'), f('tisch', 'vx11__d'), f('kerzen', 'vx11__e')))))
# 12 Grosses Querbild, Karte darunter: die lange Tafel über die ganze Breite, die helle Karte greift von unten hinein.
V.append(('Querbild mit Karte', lambda n: sek(n, '<div class="in">%s<div class="vx-k vx12__k v-s" data-v>%s</div></div>' % (
    f('tafel', 'vx12__b', 0, 'v-z', '', '50% 60%'), B.kap(KAP) + TITEL + S))))
# 13 Titel bleibt stehen: links Titel und Text, sie halten beim Lesen; rechts ziehen die Bilder des Abends mit ihren Schildern vorbei.
V.append(('Titel bleibt stehen', lambda n: sek(n, '<div class="vx13"><div class="vx13__l"><div class="vx13__t">%s</div></div><div class="vx13__r">%s</div></div>' % (
    LINKS, ''.join(f(b, 'vx13__b v-s', 0, 'v-s', t).replace(' v-s v-s', ' v-s') for t, u, b in GAENGE)), 'dunkel tapete vx--voll')))
# 14 Bildgruppe um ein grosses Bild: Kopf mittig, darunter ein grosses Bild in der Mitte, vier Bilder greifen an seinen Ecken an.
V.append(('Bildgruppe um die Mitte', lambda n: sek(n, '<div class="in">%s<div class="vx14" data-gruppe>%s%s%s%s%s</div></div>' % (
    KOPF, f('tisch', 'vx14__m', 0, '', 'Weinbegleitung'), f('teller', 'vx14__1', 0, '', 'Der Gang'), f('kerzen', 'vx14__2'), f('p155', 'vx14__3'), f('p151', 'vx14__4')))))
# 15 Drei Hochformate: Text links, rechts drei Bilder Wand an Wand bis zum Rand, sie steigen herauf wie Wein ins Glas.
V.append(('Drei Hochformate', lambda n: sek(n, '<div class="vx15"><div class="vx15__t">%s</div><div class="vx15__w">%s</div></div>' % (
    LINKS, ''.join('<div class="v-st" data-v style="--k:%d">%s</div>' % (k, nackt(x)) for k, x in enumerate(('p136', 'tisch', 'kerzen')))), 'dunkel tapete vx--voll')))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, fn) for n, (name, fn) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./|data:)')
for n, name, fn in liste:
    s = basis.replace('<section class="ab dunkel tapete abend">', '<section class="ab dunkel tapete abend" id="abend-kap">', 1) if fn is None else basis[:A] + fn(n) + basis[Z:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="vx.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="vx.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
print(len(V), 'Fassungen →', HIER)
