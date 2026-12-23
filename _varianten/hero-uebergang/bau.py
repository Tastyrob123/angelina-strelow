#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero, der in den nächsten Abschnitt übergeht: 12 Fassungen (05.11.2026).
Robert nach 35 Bildkompositionen: «Es muss halt auch irgendwie mit dem, was da drunter kommt, besser matchen … jetzt steht das halt immer
dann so für sich und dann geht der nächste Abschnitt los, aber das passt halt gar nicht zusammen.»
Darunter kommt: ein zweiter Kopf mittig («Was ich übernehme · Ob Empfang oder die Details im Hintergrund.») und dann die fünf Leistungen
im Zickzack, je ein breites Foto 16:10, abwechselnd an den linken und rechten Rand gesetzt.
Darum kündigt der Kopf genau das an: dieselben fünf Fotos im selben Format als Vorschau (mit Sprung zur Zeile), oder er beginnt den Zickzack
selbst, oder Kopf und zweiter Kopf werden eins. Fassungen «ohne zweiten Kopf» nehmen den mittigen Kopf darunter heraus (im Schild genannt).
Geprüft wird immer der Übergang: Kopf und Anfang des nächsten Abschnitts zusammen.   python3 bau.py → 00 … 12"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('uebergang.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
KO_A = basis.index('<header class="ko">', B); KO_B = basis.index('</header>', KO_A) + len('</header>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'
# die fünf Zeilen darunter, gleiche Fotos, gleiche Lage, gleiche Reihenfolge
L = [('Empfang deiner Gäste', 'empfang.jpg', '50% 45%', False), ('Gästebetreuung', 'p152.jpg', '50% 35%', True),
     ('Koordination des Ablaufs', 'hintergrund.jpg', '45% 40%', False), ('Wein und Service am Tisch', 'tisch.jpg', '50% 40%', False),
     ('Die Details im Hintergrund', 'kerze.jpg', '50% 40%', False)]
PFEIL = BAU.PF


def kachel(i, kl='', name=True):
    t, b, l, sw = L[i]
    return '<a class="vk %s" href="#l%d" style="--k:%d"><figure class="vk__b%s">%s</figure>%s</a>' % (
        kl, i + 1, i, ' sw' if sw else '', img(b, t, l, True), '<b>%s</b>' % e(t) if name else '')


def vorschau(kl='', name=True): return '<div class="vs %s">%s</div>' % (kl, ''.join(kachel(i, name=name) for i in range(5)))


def text(kl='', dunkel=False, siegel=True, satz=SATZ, zwei=False):
    kh = ' kn--hell' if dunkel else ''
    k2 = kn('Der Abend', 'index.html#abend', kh) if zwei else ''
    return ('<div class="ht %s">%s%s%s<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div></div>' % (
        kl, sv('siegel', 'ak__sg') if siegel else '', kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(satz),
        kn('Abend anfragen', 'index.html#anfrage', kh), k2))


def sek(n, inner, grund=''):
    return '<section class="at hu hu%02d %s" id="kopf" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)


def bleed(k, kl, lage='50% 40%'):
    b, alt = {'flasche': ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein'), 'kirche': ('kirche.jpg', 'Angelina mit Champagner vor einem Kirchenfenster'),
              'p140': ('p140.jpg', 'Angelina am Tisch der Gäste'), 'p156': ('p156.jpg', 'Wein wird eingeschenkt')}[k]
    return '<figure class="hu__x %s%s">%s</figure>' % (kl, ' sw' if k == 'p156' else '', img(b, alt, lage, True))


V = []  # (Name, Funktion, Körperklasse, ohne zweiten Kopf)
# 01 Vorschau: Titel links, Satz rechts, darunter die fünf Leistungen als kleine Fotos im Format der Zeilen darunter, jedes springt zu seiner Zeile.
V.append(('Vorschau der fünf Leistungen', lambda n: sek(n, text('ht--zwei', siegel=False) + vorschau()), '', False))
# 02 Inhalt: Titel links, rechts die fünf Leistungen als Liste mit kleinem Foto und Pfeil, getrennt von feinen Linien.
def v02(n):
    zeilen = ''.join('<a class="il" href="#l%d" style="--k:%d"><figure class="vk__b%s">%s</figure><b>%s</b><i>%s</i></a>' % (
        i + 1, i, ' sw' if sw else '', img(b, t, l, True), e(t), PFEIL) for i, (t, b, l, sw) in enumerate(L))
    return sek(n, text('ht--links') + '<nav class="hu02__l" aria-label="Leistungen">%s</nav>' % zeilen)
V.append(('Inhalt mit kleinen Fotos', v02, '', False))
# 03 Der Zickzack beginnt im Kopf: ein Foto kommt vom linken Rand, eines vom rechten, wie die Zeilen darunter; Titel und Satz in den Lücken.
V.append(('Zickzack beginnt im Kopf', lambda n: sek(n, bleed('kirche', 'hu__x--l', '50% 32%') + bleed('p140', 'hu__x--r', '50% 30%') +
    '<div class="hu03__t">%s%s%s</div><div class="hu03__s"><p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s</div></div>' % (
        sv('siegel', 'ak__sg'), kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ), kn('Abend anfragen', 'index.html#anfrage'))), '', False))
# 04 Kopf und Einleitung in einem: der Kopf steht mittig wie der Kopf darunter, der zweite Kopf entfällt, die erste Leistung ragt schon ins Bild.
V.append(('Ein Kopf, Zickzack ragt ins Bild', lambda n: sek(n, text('ht--mitte', zwei=True), 'hu--kurz'), '', True))
# 05 Vorschau als Welle: die fünf Fotos stehen abwechselnd etwas höher und tiefer, wie der Zickzack darunter im Kleinen.
V.append(('Vorschau als Welle', lambda n: sek(n, text('ht--zwei', siegel=False) + vorschau('vs--welle')), '', False))
# 06 Vorschau auf der Kante: Titel mittig, die fünf Fotos sitzen auf der Kante zum nächsten Abschnitt und verbinden beide.
V.append(('Vorschau auf der Kante', lambda n: sek(n, text('ht--mitte') + vorschau('vs--kante', name=False)), '', False))
# 07 Night-Kopf, Vorschau auf der Kante: der Kopf dunkel, die Fotos halb im Dunkeln, halb auf dem hellen Abschnitt darunter.
V.append(('Night, Fotos auf der Kante', lambda n: sek(n, text('ht--mitte', dunkel=True) + vorschau('vs--kante', name=False), 'dunkel tapete'), 'hvd', False))
# 08 Berry-Kopf, Vorschau auf der Kante.
V.append(('Berry, Fotos auf der Kante', lambda n: sek(n, text('ht--mitte', dunkel=True) + vorschau('vs--kante', name=False), 'dunkel hu--berry'), 'hvd', False))
# 09 Kopf, Einleitung und Vorschau in einem: der zweite Kopf entfällt, sein Satz steht im Kopf, darunter die Vorschau, dann sofort der Zickzack.
EINL = 'Ob Empfang deiner Gäste, Gästebetreuung, Koordination des Ablaufs oder die vielen kleinen Details im Hintergrund: Ich halte dir den Rücken frei, damit du dich auf das Wesentliche konzentrieren kannst, deine Gäste und den Moment selbst.'
V.append(('Ein Kopf mit Vorschau', lambda n: sek(n, text('ht--zwei', siegel=False, satz=EINL) + vorschau()), '', True))
# 10 Vorschau im Rahmen: die fünf Fotos stehen in einem fein doppelt gerahmten Band wie ihre Kacheln.
V.append(('Vorschau im Rahmen', lambda n: sek(n, text('ht--zwei', siegel=False) + vorschau('vs--rahmen')), '', False))
# 11 Zickzack beginnt im Kopf, auf Night.
V.append(('Zickzack beginnt, Night', lambda n: sek(n, bleed('flasche', 'hu__x--l', '50% 28%') + bleed('p156', 'hu__x--r', '50% 40%') +
    '<div class="hu03__t">%s%s%s</div><div class="hu03__s"><p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s</div></div>' % (
        sv('siegel', 'ak__sg'), kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ), kn('Abend anfragen', 'index.html#anfrage', ' kn--hell')), 'dunkel tapete hu03'), 'hvd', False))
# 12 Eine gross, vier klein: die erste Leistung als grösseres Foto, die vier weiteren daneben im Viererfeld, darüber der Titel.
def v12(n):
    return sek(n, text('ht--zwei', siegel=False) + '<div class="vs vs--feld">%s%s</div>' % (kachel(0, 'vk--gross'), ''.join(kachel(i) for i in range(1, 5))))
V.append(('Eine gross, vier klein', v12, '', False))

liste = [(0, 'Heutiger Stand', None, '', False)] + [(n, name, f, d, o) for n, (name, f, d, o) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, koerper, ohne in liste:
    rest = basis[B:]
    if ohne:
        rest = basis[B:KO_A] + basis[KO_B:]
        rest = rest.replace('src="bilder/empfang.jpg" alt="Empfang deiner Gäste" width="1080" height="1350" loading="lazy" decoding="async"',
                            'src="bilder/empfang.jpg" alt="Empfang deiner Gäste" width="1080" height="1350" loading="eager" decoding="sync" fetchpriority="high"', 1)
    # Sprungziele für die Vorschau: die fünf Zeilen bekommen eine Kennung
    k = [0]
    def anker(m):
        k[0] += 1; return '<div class="lw__z" id="l%d" data-gruppe>' % k[0]
    rest = re.sub(r'<div class="lw__z" data-gruppe>', anker, rest)
    s = basis if f is None else basis[:A] + f(n) + rest
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Übergang %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="uebergang.css?v=%s"></head>' % (VER, VER), 1)
    if koerper: s = s.replace('<body', '<body class="%s"' % koerper, 1)
    zusatz = ' · ohne zweiten Kopf' if ohne else ''
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s%s</span><i>← →</i></p>' % (n, len(V), e(name), zusatz)
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name, ohne_zweiten_kopf=o) for n, name, _, _, o in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
