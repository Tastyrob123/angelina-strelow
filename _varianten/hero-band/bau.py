#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero mit Bilderband: 15 Fassungen (05.11.2026).
Robert nach 30 Fassungen mit Fotos seitlich: «Versuch mal bitte mit so einem Bilderband zu arbeiten, was von links nach rechts geht.
Wir können … nicht links oder rechts noch Bilder machen, weil das beißt sich mit dem, was danach kommt» (danach: Bild und Text im Wechsel).
Darum: Titel gross, darunter oder darüber ein Band über die ganze Breite, das langsam ohne Ende von links nach rechts wandert
(wie das Band «Dein Abend» der Startseite, nur andere Richtung). Ein Element in Bewegung, nur transform, steht still ausserhalb des Bildes.
Fotos nur solche, die auf der Seite «Leistungen» sonst nicht stehen.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('band.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'

# (Datei, Beschreibung, Lage, schwarzweiss)
BILDER = [('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 28%', False),
          ('einschenken.jpg', 'Sekt wird eingeschenkt', '50% 40%', True),
          ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%', False),
          ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%', False),
          ('p158.jpg', 'Angelina zwischen den Stühlen', '50% 25%', True),
          ('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', '50% 45%', False),
          ('gang.jpg', 'Angelina bringt die Gläser', '50% 40%', False),
          ('teller.jpg', 'Zwei Teller auf dem Weg zum Tisch', '50% 50%', False),
          ('p151.jpg', 'Vorbereitung am Buffet', '50% 50%', True),
          ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%', False)]
LEIST = ['Empfang deiner Gäste', 'Gästebetreuung', 'Koordination des Ablaufs', 'Wein und Service am Tisch', 'Die Details im Hintergrund']


def band(kl='', bilder=BILDER, sw=None, zeilen=False):
    """Band über die ganze Breite; zweimal derselbe Satz Bilder, damit es ohne Ende läuft. sw: None = wie angegeben, 'alle' = alles Schwarzweiss ausser der Flasche."""
    def stueck(i, b, alt, lage, s):
        if sw == 'alle': s = b != 'flasche.jpg'
        if sw == 'keins': s = False
        z = '<b>%s</b>' % e(LEIST[i % len(LEIST)]) if zeilen else ''
        return '<div class="hvb__s"><figure class="hb%s">%s</figure>%s</div>' % (' sw' if s else '', img(b, alt, lage, True), z)
    satz = ''.join(stueck(i, *x) for i, x in enumerate(bilder))
    return '<div class="hvb %s" data-laufband><div class="hvb__z"><div class="hvb__h">%s</div><div class="hvb__h" aria-hidden="true">%s</div></div></div>' % (kl, satz, satz)


def text(kl='', knoepfe=1, dunkel=False, siegel=True):
    kh = ' kn--hell' if dunkel else ''
    k2 = kn('Der Abend', 'index.html#abend', kh) if knoepfe == 2 else ''
    return ('<div class="hv__t %s">%s%s%s<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div></div>' % (
        kl, sv('siegel', 'ak__sg') if siegel else '', kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ),
        kn('Abend anfragen', 'index.html#anfrage', kh), k2))


def sek(n, inner, grund=''):
    return '<section class="at hv hb%02d %s" id="kopf" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)


FAKTEN = [('Gastronomie&shy;betriebswirtin', 'IST-Studieninstitut · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), ('Seit 2009', 'in der gehobenen Gastronomie')]

V = []  # (Name, Funktion, dunkle Leiste?)
# 01 Titel mittig auf einer Zeile, darunter das Band bis an beide Ränder.
V.append(('Titel mittig, Band darunter', lambda n: sek(n, text('hv__m hv__eins', siegel=False) + band()), False))
# 02 Titel links, Satz und Knopf rechts, darunter das Band.
V.append(('Titel links, Satz rechts, Band', lambda n: sek(n, text('hv__zwei', siegel=False) + band()), False))
# 03 Band oben unter der Leiste, Titel und Satz darunter.
V.append(('Band oben, Titel darunter', lambda n: sek(n, band() + text('hv__zwei', siegel=False), 'hv--oben'), False))
# 04 Band mit Bildzeilen: unter jedem Foto eine ihrer Leistungen.
V.append(('Band mit Bildzeilen', lambda n: sek(n, text('hv__zwei', siegel=False) + band('hvb--zeilen', zeilen=True)), False))
# 05 Wechselnde Höhen: die Fotos stehen unten bündig, abwechselnd hoch und niedriger.
V.append(('Wechselnde Höhen', lambda n: sek(n, text('hv__zwei', siegel=False) + band('hvb--hoehen')), False))
# 06 Wechselnde Formate: Hochformat, Quadrat, Hochformat, breites Format, gleiche Höhe.
V.append(('Wechselnde Formate', lambda n: sek(n, text('hv__zwei', siegel=False) + band('hvb--formate')), False))
# 07 Auf Night: Titel links, Satz rechts, das Band auf dem dunklen Grund.
V.append(('Auf Night', lambda n: sek(n, text('hv__zwei', dunkel=True, siegel=False) + band(), 'dunkel tapete'), True))
# 08 Band in der Berry-Fuge: die Fotos laufen in einer Berry-Leiste mit feiner Fuge, wie die Platte im Ablauf.
V.append(('Band in Berry', lambda n: sek(n, text('hv__zwei', siegel=False) + band('hvb--berry')), False))
# 09 Schwarzweiss mit einem Farbpunkt: alle Fotos schwarzweiss, nur die Flasche in Farbe.
V.append(('Schwarzweiss, ein Farbpunkt', lambda n: sek(n, text('hv__zwei', siegel=False) + band(sw='alle')), False))
# 10 Hohes Band: Titel kompakt auf einer Zeile links, das Band nimmt den grössten Teil der Höhe.
V.append(('Hohes Band', lambda n: sek(n, text('hv__eins hv__links', siegel=False) + band('hvb--hoch')), False))
# 11 Band in der Mitte: Siegel, Kapitel und Titel oben, das Band dazwischen, Satz und Knopf darunter.
def v11(n):
    kopf = '<div class="hv__t hv__m hv__eins">%s%s</div>' % (kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'))
    fuss = '<div class="hv__t hv__m hv11__f"><p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div></div>' % (
        e(SATZ), kn('Abend anfragen', 'index.html#anfrage'), kn('Der Abend', 'index.html#abend'))
    return sek(n, kopf + band() + fuss, 'hv--mitte')
V.append(('Band in der Mitte', v11, False))
# 12 Zwischen zwei Linien: das Band läuft zwischen zwei feinen Rahmenlinien in Berry, wie ihre Kacheln.
V.append(('Zwischen zwei Linien', lambda n: sek(n, text('hv__zwei', siegel=False) + band('hvb--linien')), False))
# 13 Mit Fakten-Band: Titel, laufendes Band, darunter ruhig ihre drei Abschlüsse.
def v13(n):
    bel = '<div class="bel hv13__bel" data-auf style="--k:7">%s</div>' % ''.join('<div><b>%s</b><small>%s</small></div>' % (b, kw(z)) for b, z in FAKTEN)
    return sek(n, text('hv__zwei', siegel=False) + band() + bel, 'hv--drei')
V.append(('Mit Fakten-Band', v13, False))
# 14 Auf Berry: der ganze Kopf in Berry, Titel in Weiss und Sand, das Band darunter.
V.append(('Auf Berry', lambda n: sek(n, text('hv__zwei', dunkel=True, siegel=False) + band(), 'dunkel hv--berry'), True))
# 15 Kleine Fotos, viel Luft: Siegel und Titel gross mittig, darunter ein niedriges Band mit vielen kleinen Fotos.
V.append(('Kleine Fotos, viel Luft', lambda n: sek(n, text('hv__m', knoepfe=2) + band('hvb--klein')), False))

liste = [(0, 'Heutiger Stand', None, False)] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, dunkel in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Band %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="band.css?v=%s"></head>' % (VER, VER), 1)
    if dunkel: s = s.replace('<body', '<body class="hvd"', 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
