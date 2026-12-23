#!/usr/bin/env python3
"""Angelina Strelow · Unterseite Stimmen · Kopf (Platte in Berry) und Stimmen-Reihen als EIN Abschnitt: 15 Fassungen (05.11.2026).
Robert: «15 visuelle Alternativen, wie man diesen Abschnitt und den Abschnitt darüber gemeinsam fassen und zu einem geilen
Abschnitt machen kann.» In der Sprache der Seite: Platte in Berry, helle Karten mit Tapete, runde Bildecken mit Schatten,
Night mit Tapete, Liste mit feinen Linien, Fenster, Kacheln; keine Rahmen um Bilder; Bewegung nach der Uhr beim Hereinkommen.
Zitate wörtlich wie auf der Seite. Der Abend darunter bleibt.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
from PIL import Image
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('vz.css', 'vz.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="at skp"')
Z = basis.index('</section>', basis.index('<div class="in sms">')) + len('</section>')

T1, T2 = 'Was Gastgeber', 'über ihren Abend sagen.'
SATZ = 'Wörtlich aus Nachrichten, die Angelina nach ihren Einsätzen bekommen hat.'
Q = [('Hochzeit', 'Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.', 'p156.jpg', True, '50% 35%'),
     ('Eröffnung', 'Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.', 'empfang.jpg', False, '50% 45%'),
     ('Privater Abend', 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.', 'handschuh.jpg', True, '50% 45%'),
     ('Event', 'Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!', 'glas.jpg', False, '50% 50%'),
     ('Gast', 'Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.', 'p152.jpg', True, '50% 35%')]
HB = {'p158': ('p158.jpg', 'Angelina im Raum, Schwarzweiss', '50% 22%'), 'kerze': ('kerze.jpg', 'Angelina zündet die Kerzen an', '50% 40%'),
      'ein': ('einschenken.jpg', 'Sekt ins Glas, weisser Handschuh', '50% 30%'), 'p140': ('p140.jpg', 'Angelina bei den Gästen am Tisch', '50% 35%')}


def img(b, alt, lage='50% 40%', erst=True):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    a = ' loading="eager" decoding="sync" fetchpriority="high"' if erst else ' loading="eager" decoding="async"'
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d"%s style="object-position:%s">' % (b, e(alt), w, h, a, lage)
def fig(b, alt, lage, kl='', sw=False, k=0, erst=True, v=''):
    return '<figure class="bi %s%s%s" style="--k:%d"%s>%s</figure>' % (kl, ' sw' if sw else '', (' ' + v) if v else '', k, ' data-v' if v else '', img(b, alt, lage, erst))
def hf(n, kl='', k=0, v=''): b, a, l = HB[n]; return fig(b, a, l, kl, False, k, True, v)
def qf(i, kl='', k=0, v='', erst=False, lage=None): a, z, b, sw, l = Q[i]; return fig(b, 'Angelina bei der Arbeit · ' + a, lage or l, kl, sw, k, erst, v)
def qz(i, kl='vq', extra=''): a, z, b, sw, l = Q[i]; return '<blockquote class="%s"%s>%s<p class="vq__z">«%s»</p></blockquote>' % (kl, extra, B.kap(a), e(z))
SG = B.sv('siegel', 'ak__sg'); KAP = B.kap('Stimmen'); TITEL = B.titel(T1, T2, 'h1', 'ak__t'); S = '<p class="ak__s">%s</p>' % e(SATZ)
TEXT = SG + KAP + TITEL + S
def sek(n, inner, extra=''): return '<section class="at vz vz%02d %s" aria-label="Stimmen">%s</section>' % (n, extra, inner)

V = []

# 01 Die Platte läuft weiter: unter dem Kopf trägt dieselbe Berry-Platte die fünf Stimmen, Bild und helle Karte im Wechsel.
def v01(n):
    r = ''
    for i in range(5):
        k = '<div class="vz-k vz01__k">%s</div>' % qz(i, 'vq', ' data-t')
        f = qf(i, 'vz01__b', 0, 'v-st')
        r += (f + k.replace('vz01__k', 'vz01__k vz01__k--r')) if i % 2 == 0 else (k.replace('vz01__k', 'vz01__k vz01__k--l') + f)
    return sek(n, '<div class="vz01__p">%s%s<div class="vz-k vz01__t">%s</div>%s%s%s</div>' % (
        hf('p158', 'vz01__1', 0, 'v-st'), hf('kerze', 'vz01__2', 2, 'v-st'), TEXT, hf('ein', 'vz01__3', 1, 'v-st'), hf('p140', 'vz01__4', 3, 'v-st'), r))
V.append(('Die Platte läuft weiter', v01))

# 02 Der Titel bleibt stehen: links Siegel und Titel, sie halten beim Lesen; rechts ziehen die fünf Stimmen mit ihren Bildern vorbei.
V.append(('Titel bleibt stehen', lambda n: sek(n, '<div class="vz02__l"><div class="vz02__t">%s</div></div><div class="vz02__r">%s</div>' % (
    TEXT, ''.join('<article class="vz02__e v-s" data-v>%s%s</article>' % (qf(i, 'vz02__b', 0, '', i == 0), qz(i)) for i in range(5))))))

# 03 Bildwand mit den Stimmen darunter: Titel mittig, fünf Bilder Wand an Wand steigen herauf, unter jedem Bild seine Stimme.
V.append(('Bildwand mit Stimmen', lambda n: sek(n, '<div class="ak">%s</div><div class="vz03__w">%s</div><div class="vz03__q">%s</div>' % (
    TEXT, ''.join('<div class="vz03__c v-st" data-v style="--k:%d">%s</div>' % (i, img(Q[i][2], 'Angelina bei der Arbeit', Q[i][4])) for i in range(5)),
    ''.join(qz(i, 'vq vz03__z', ' data-t') for i in range(5))))))

# 04 Auf Night: Titel mittig in Weiss und Sand, darunter die Stimmen gross im Wechsel links und rechts, Bilder in Schwarzweiss.
V.append(('Auf Night, Stimmen im Wechsel', lambda n: sek(n, '<div class="ak">%s</div><div class="vz04__l">%s</div>' % (
    TEXT, ''.join('<article class="vz04__e vz04__e--%d">%s%s</article>' % (i % 2, qf(i, 'vz04__b sw', 0, 'v-z'), qz(i, 'vq v-s', ' data-v')) for i in range(5))),
    'kv--dunkel')))

# 05 Band zum Blättern: Titel mittig mit zwei Knäufen, darunter die fünf Stimmen als helle Karten mit Bild in einer Reihe.
V.append(('Band zum Blättern', lambda n: sek(n, '<div class="vz05__o"><div>%s%s%s</div><div>%s<div class="vz05__kn"><button class="vz05__p" data-band-l aria-label="Zurück"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg></button><button class="vz05__p" data-band-r aria-label="Weiter"><svg viewBox="0 0 16 16"><path d="m6 3 5 5-5 5"/></svg></button></div></div></div><div class="vz05__band" data-band data-gruppe>%s</div>' % (
    SG, KAP, TITEL, S, ''.join('<article class="vz05__k">%s%s</article>' % (qf(i, 'vz05__b', 0, '', i < 3), qz(i)) for i in range(5))))))

# 06 Karte über dem Foto, fünfmal: oben der Titel auf der Karte, dann jede Stimme als Karte über ihrem Foto, die Seiten wechseln.
V.append(('Karte über dem Foto, im Wechsel', lambda n: sek(n, '<div class="vz06__r vz06__h">%s<div class="vz-k vz06__k v-s" data-v>%s</div></div>%s' % (
    hf('p158', 'vz06__b', 0, 'v-z'), TEXT,
    ''.join('<div class="vz06__r vz06__r--%d">%s<div class="vz-k vz06__k v-s" data-v>%s</div></div>' % (i % 2, qf(i, 'vz06__b', 0, 'v-z'), qz(i)) for i in range(5))))))

# 07 Ein Raster aus Bildern und Karten: die Titelkarte in der Mitte, darunter die Stimmen als Karten zwischen den Bildern.
V.append(('Raster aus Bildern und Karten', lambda n: sek(n, '<div class="vz07__g" data-gruppe>%s<div class="vz-k vz07__t">%s</div>%s<div class="vz-k vz07__q1">%s</div>%s<div class="vz-k vz07__q2">%s</div><div class="vz-k vz07__q3">%s</div>%s<div class="vz-k vz07__q4">%s</div><div class="vz-k vz07__q5">%s</div></div>' % (
    hf('p158', 'vz07__a'), TEXT, hf('kerze', 'vz07__b'), qz(0), qf(0, 'vz07__c'), qz(1), qz(2), qf(3, 'vz07__d'), qz(3), qz(4)))))

# 08 Das Foto bleibt stehen: links Titel und darunter die Stimmen zwischen feinen Linien, rechts hält das Foto beim Lesen.
V.append(('Foto bleibt stehen', lambda n: sek(n, '<div class="vz08__l"><div class="vz08__t">%s</div>%s</div><div class="vz08__r">%s</div>' % (
    TEXT, ''.join(qz(i, 'vq vz08__q', ' data-t') for i in range(5)), hf('p158', 'vz08__b', 0, 'v-z')))))

# 09 Fenster: Titel mittig, darunter das Fenster mit der kürzesten Stimme, die Seite zieht darüber; vier Karten greifen über die Kante.
V.append(('Fenster mit Stimme', lambda n: sek(n, '<div class="ak">%s</div><div class="vz09__f"><div class="vz09__fb">%s</div><div class="vz09__ft"><p>«%s»</p>%s</div></div><div class="vz09__k" data-gruppe>%s</div>' % (
    TEXT, img('einschenken.jpg', 'Sekt ins Glas, weisser Handschuh', '50% 40%'), e(Q[2][1]), B.kw(Q[2][0]),
    ''.join('<div class="vz-k">%s</div>' % qz(i) for i in (0, 1, 3, 4))))))

# 10 Berry-Band: Titel links, Foto rechts, darunter ein Band in Berry mit den fünf Stimmen nebeneinander zwischen feinen Linien.
V.append(('Berry-Band mit fünf Stimmen', lambda n: sek(n, '<div class="vz10__o"><div class="vz10__t">%s</div>%s</div><div class="vz10__band" data-gruppe>%s</div>' % (
    TEXT, hf('p140', 'vz10__b', 0, 'v-z'), ''.join(qz(i, 'vq vz10__q') for i in range(5))))))

# 11 Bildgruppe des Abends: Titel oben, darunter fünf Bilder in versetzter Gruppe, jedes trägt seine Stimme auf einer hellen Karte.
def v11(n):
    rf = [4, 3, 2, 1, 0]  # Bild-Reihenfolge: grosse Bilder tragen die langen Stimmen
    g = ''.join('<div class="vz11__e vz11__%d">%s<div class="vz-k vz11__k">%s</div></div>' % (j + 1, qf(i, 'vz11__b', 0, '', False), qz(i)) for j, i in enumerate(rf))
    return sek(n, '<div class="vz11__o"><div>%s%s%s</div>%s</div><div class="vz11__g" data-gruppe>%s</div>' % (SG, KAP, TITEL, S, g))
V.append(('Bildgruppe mit Stimmen', v11))

# 12 Platte mit Liste: die Berry-Platte des Kopfes, in der hellen Mitte unter dem Titel alle fünf Stimmen als Liste mit feinen Linien.
V.append(('Platte mit Liste', lambda n: sek(n, '<div class="vz12__p">%s%s%s<div class="vz-k vz12__k">%s<ul class="mw__l vz12__l">%s</ul></div>%s%s%s</div>' % (
    hf('p158', 'vz12__1', 0, 'v-st'), hf('kerze', 'vz12__2', 2, 'v-st'), qf(0, 'vz12__3', 4, 'v-st', True), TEXT,
    ''.join('<li data-t><b>%s</b><span>«%s»</span></li>' % (e(Q[i][0]), e(Q[i][1])) for i in range(5)),
    hf('ein', 'vz12__4', 1, 'v-st'), hf('p140', 'vz12__5', 3, 'v-st'), qf(3, 'vz12__6', 5, 'v-st', True)))))

# 13 Zeilen mit feinen Linien: Titel links, Satz rechts, darunter jede Stimme als Zeile: Anlass, Stimme, Bild.
V.append(('Zeilen mit Linien', lambda n: sek(n, '<div class="vz13__o"><div>%s%s%s</div>%s</div><div class="vz13__z">%s</div>' % (
    SG, KAP, TITEL, S, ''.join('<article class="vz13__r v-s" data-v>%s<p class="vq__z">«%s»</p>%s</article>' % (B.kw(Q[i][0]), e(Q[i][1]), qf(i, 'vz13__b', 0, 'v-z', i == 0)) for i in range(5))))))

# 14 Eine Stimme als Kopf: Titel und die Stimme vom privaten Abend gross, darunter vier Karten mit Bild und Stimme.
V.append(('Eine Stimme als Kopf', lambda n: sek(n, '<div class="vz14__o"><div>%s%s%s%s</div><blockquote class="vz14__g">%s<p>«%s»</p></blockquote></div><div class="vz14__k" data-gruppe>%s</div>' % (
    SG, KAP, TITEL, S, B.kap(Q[2][0]), e(Q[2][1]),
    ''.join('<article class="vz-k vz14__e">%s%s</article>' % (qf(i, 'vz14__b', 0, '', False), qz(i)) for i in (0, 1, 3, 4))))))

# 15 Zwei Spalten versetzt: Titel mittig, darunter Karten und Bilder in zwei Spalten, die rechte Spalte versetzt, alles schwebt nacheinander herauf.
def v15(n):
    l = qz(0, 'vz-k vq v-s', ' data-v') + qf(1, 'vz15__b v-s', 0, '', False).replace('class="bi vz15__b v-s', 'data-v class="bi vz15__b v-s') + qz(2, 'vz-k vq v-s', ' data-v') + qf(3, 'vz15__b v-s', 0, '', False).replace('class="bi vz15__b v-s', 'data-v class="bi vz15__b v-s') + qz(4, 'vz-k vq v-s', ' data-v')
    r = qf(0, 'vz15__b v-s', 0, '', False).replace('class="bi vz15__b v-s', 'data-v class="bi vz15__b v-s') + qz(1, 'vz-k vq v-s', ' data-v') + qf(2, 'vz15__b v-s', 0, '', False).replace('class="bi vz15__b v-s', 'data-v class="bi vz15__b v-s') + qz(3, 'vz-k vq v-s', ' data-v')
    return sek(n, '<div class="ak">%s</div><div class="vz15__s"><div>%s</div><div>%s</div></div>' % (TEXT, l, r))
V.append(('Zwei Spalten versetzt', v15))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./|data:)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[Z:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="vz.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="vz.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
print(len(V), 'Fassungen →', HIER)
