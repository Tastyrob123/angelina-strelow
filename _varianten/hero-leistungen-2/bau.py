#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · eingebauter Kopf (Übergang-Fassung 4): 15 Bildideen (05.11.2026).
Robert wählte den mittigen Kopf ohne zweiten Kopf, die erste Leistung ragt ins Bild. Danach: «15 alternative Visualisierungsmöglichkeiten
für den Hero hier.» Aufbau bleibt (mittig, kein zweiter Kopf, Zickzack schliesst an); jede Fassung bringt eine Bildidee dazu, die zum
Zickzack darunter passt: Fotos vom Rand, Vorschau der fünf Leistungen, Flächen, Rahmen, kleine Fotos an ruhigen Stellen.
Grundlage ist die gebaute Seite leistungen.html (00 = heute).   python3 bau.py → 00 … 15"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('kopf.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk1" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'
L = [('Empfang deiner Gäste', 'empfang.jpg', '50% 45%', False), ('Gästebetreuung', 'p152.jpg', '50% 35%', True),
     ('Koordination des Ablaufs', 'hintergrund.jpg', '45% 40%', False), ('Wein und Service am Tisch', 'tisch.jpg', '50% 40%', False),
     ('Die Details im Hintergrund', 'kerze.jpg', '50% 40%', False)]
F = {'flasche': ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 28%'), 'kirche': ('kirche.jpg', 'Angelina mit Champagner vor einem Kirchenfenster', '50% 30%'),
     'p140': ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%'), 'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%'),
     'p158': ('p158.jpg', 'Angelina zwischen den Stühlen', '50% 22%'), 'hand': ('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', '50% 45%'),
     'p156': ('p156.jpg', 'Wein wird eingeschenkt', '50% 40%'), 'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%'),
     'tafel': ('tafel.jpg', 'Die gedeckte Tafel', '50% 55%'), 'festtafel': ('festtafel.jpg', 'Eine Festtafel mit Kerzenleuchtern', '50% 50%')}
SW = {'p156', 'p158'}


def foto(k, kl, i=0, lage=None):
    b, alt, l = F[k]
    return '<figure class="kx %s%s" style="--k:%d">%s</figure>' % (kl, ' sw' if k in SW else '', i, img(b, alt, lage or l, True))


def mitte(dunkel=False, siegel=True, oben='', unten='', kl=''):
    kh = ' kn--hell' if dunkel else ''
    return '<div class="ak %s">%s%s%s<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div>%s</div>' % (
        kl, oben or (sv('siegel', 'ak__sg') if siegel else ''), kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ),
        kn('Abend anfragen', 'index.html#anfrage', kh), kn('Der Abend', 'index.html#abend', kh), unten)


def vorschau(kl=''):
    return '<div class="vs %s">%s</div>' % (kl, ''.join('<a class="vk" href="#l%d" style="--k:%d"><figure class="vk__b%s">%s</figure><b>%s</b></a>' % (
        i + 1, i, ' sw' if sw else '', img(b, t, l, True), e(t)) for i, (t, b, l, sw) in enumerate(L)))


def sek(n, inner, grund=''):
    return '<section class="at sk1 hk%02d %s" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)


V = []  # (Name, Funktion, Körperklasse)
# 01 Der Zickzack beginnt oben: ein Foto kommt rechts oben vom Rand, die erste Leistung darunter kommt von links.
V.append(('Foto vom rechten Rand', lambda n: sek(n, foto('kirche', 'kx--r kx--oben') + mitte()), ''))
# 02 Je ein Foto links und rechts, versetzt: links auf Höhe des Titels, rechts tiefer bei den Knöpfen; darunter weiter im Wechsel.
V.append(('Links und rechts versetzt', lambda n: sek(n, foto('p132', 'kx--l kx--hoch') + foto('p140', 'kx--r kx--tief', 1) + mitte()), ''))
# 03 Vorschau unter den Knöpfen: die fünf Leistungen als kleine Fotos, jedes springt zu seiner Zeile.
V.append(('Vorschau unter den Knöpfen', lambda n: sek(n, mitte(unten=vorschau())), ''))
# 04 Leistungsleiste: unter dem Kopf eine ruhige Berry-Leiste mit den fünf Leistungen, jede springt zu ihrer Zeile.
def v04(n):
    z = ''.join('<a href="#l%d">%s</a>%s' % (i + 1, e(t), '' if i == 4 else '<i aria-hidden="true"></i>') for i, (t, _, _, _) in enumerate(L))
    return sek(n, mitte() + '<nav class="iz kk04__iz" aria-label="Leistungen"><div class="iz__h">%s</div></nav>' % z)
V.append(('Leiste mit den fünf Leistungen', v04, ''))
# 05 Night-Kopf: derselbe Kopf auf dem dunklen Grund, die erste Leistung beginnt hell darunter.
V.append(('Night-Kopf', lambda n: sek(n, mitte(dunkel=True), 'dunkel tapete'), 'hvd'))
# 06 Berry-Kopf.
V.append(('Berry-Kopf', lambda n: sek(n, mitte(dunkel=True), 'dunkel kk--berry'), 'hvd'))
# 07 Im Rahmen: der Kopf steht in einem fein doppelt gerahmten Feld, wie ihre Kacheln.
V.append(('Im Rahmen', lambda n: sek(n, mitte(kl='ak--rahmen')), ''))
# 08 Titel auf einer Zeile: der Kopf wird niedriger, von der ersten Leistung ist mehr zu sehen.
V.append(('Titel auf einer Zeile', lambda n: sek(n, mitte(siegel=False, kl='ak--eins')), ''))
# 09 Kleine Fotos in den Ecken: vier kleine Fotos kommen aus den Ecken des Kopfs.
V.append(('Kleine Fotos in den Ecken', lambda n: sek(n, foto('hand', 'kx--l kx--e1') + foto('p132', 'kx--r kx--e2', 1) + foto('p158', 'kx--l kx--e3', 2) + foto('kerzen', 'kx--r kx--e4', 3) + mitte()), ''))
# 10 Foto statt Siegel: über dem Titel ein kleines Foto im Format der Zeilen darunter.
V.append(('Foto statt Siegel', lambda n: sek(n, mitte(oben=foto('p132', 'kx--kopf'))), ''))
# 11 Drei kleine Fotos über dem Titel.
V.append(('Drei Fotos über dem Titel', lambda n: sek(n, mitte(oben='<div class="kk11">%s%s%s</div>' % (foto('hand', 'kx--klein'), foto('kirche', 'kx--klein', 1), foto('p132', 'kx--klein', 2)))), ''))
# 12 Angeschnitten: links und rechts je ein Hochformat, nur halb im Bild, auf verschiedener Höhe.
V.append(('Angeschnitten an beiden Rändern', lambda n: sek(n, foto('flasche', 'kx--an kx--an-l') + foto('p158', 'kx--an kx--an-r', 1) + mitte()), ''))
# 13 Night-Kopf, Vorschau auf der Kante: die fünf Fotos sitzen halb im Dunkeln, halb auf dem hellen Abschnitt.
V.append(('Night, Vorschau auf der Kante', lambda n: sek(n, mitte(dunkel=True) + vorschau('vs--kante'), 'dunkel tapete kk--kante'), 'hvd'))
# 14 Siegel als Wasserzeichen: ihr Siegel gross und ganz hell hinter dem Titel.
V.append(('Siegel als Wasserzeichen', lambda n: sek(n, sv('siegel', 'kk14__w') + mitte(siegel=False)), ''))
# 15 Schmales Querbild: unter den Knöpfen ein einziges schmales Querfoto der Tafel, dann beginnt der Zickzack.
V.append(('Schmales Querbild', lambda n: sek(n, mitte(unten=foto('tafel', 'kx--quer', 6))), ''))

liste = [(0, 'Heutiger Stand', None, '')] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
k = [0]
def anker(m):
    k[0] += 1; return '<div class="lw__z" id="l%d" data-gruppe>' % k[0]
rest = re.sub(r'<div class="lw__z" data-gruppe>', anker, basis[B:])
for n, name, f, koerper in liste:
    s = basis if f is None else basis[:A] + f(n) + rest
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Kopf %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="kopf.css?v=%s"></head>' % (VER, VER), 1)
    if koerper: s = s.replace('<body', '<body class="%s"' % koerper, 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
