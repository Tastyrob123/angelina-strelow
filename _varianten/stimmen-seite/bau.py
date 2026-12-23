#!/usr/bin/env python3
"""Angelina Strelow · Seite «Stimmen» · Abschnitt mit den fünf Stimmen: 15 Fassungen (05.11.2026).
Robert: «… für den Abschnitt, das sind auch mehrere Abschnitte, also in einem Abschnitt, aber mehrere Bereiche, auch nochmal eine
Alternative wieder Visualisierungen, weil das gefällt mir noch nicht.» Heute: fünfmal derselbe Aufbau untereinander (Titel, Satz, Linie,
drei Fotos), rund 5000 px. Es bleibt, was Robert für Stimmen festgelegt hat: grosser Titel wörtlich aus dem stärksten Satz, der ganze Satz
lesbar daneben, Fotos gross, keine Zitat-Kärtchen. Neu ist, wie die fünf Stimmen zueinander stehen: Zickzack, Wechsel, Raster, Bühne,
Band, Paare. Bausteine aus der Seite (Bild mit runden Ecken, Kapitelzeile, Titel mit zweiter Zeile in Berry, Haarlinie, Berry-Platte).
Grundlage ist die gebaute stimmen.html (00 = heute).   python3 bau.py → 00 … 15"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('stimmen.css', 'stimmen.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab hell tap-h"><div class="in stls">')
B = basis.index('</section>', A) + len('</section>')

# dieselben Stimmen und Fotos wie auf der Seite (Wortlaut aus unterseiten.py)
ST = [('Hochzeit', ('Ohne dass wir überhaupt', 'darum bitten mussten.'), 'Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.',
       [('p156.jpg', 'Sekt ins Glas, weisser Handschuh', '50% 40%', 1), ('festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%', 0), ('flasche.jpg', 'Angelina mit Flasche', '50% 30%', 0)]),
      ('Eröffnung', ('Mit Liebe zum Detail', 'denkt sie einfach an alles.'), 'Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.',
       [('empfang.jpg', 'Sektempfang', '50% 40%', 0), ('hintergrund.jpg', 'Angelina öffnet eine Flasche', '45% 40%', 0), ('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', '50% 30%', 0)]),
      ('Privater Abend', ('Alles lief', 'von alleine.'), 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.',
       [('handschuh.jpg', 'Flasche im weissen Handschuh', '50% 40%', 1), ('p136.jpg', 'Angelina schenkt nach', '50% 30%', 0), ('dunkel.jpg', 'Angelina im Sessel', '50% 30%', 0)]),
      ('Event', ('Ich war selten so entspannt', 'vor dem Event!'), 'Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!',
       [('glas.jpg', 'Ein Glas im Kerzenlicht', '50% 40%', 0), ('gang.jpg', 'Angelina geht durch den Raum', '50% 40%', 1), ('p150.jpg', 'Die gedeckte Tafel', '50% 50%', 0)]),
      ('Gast', ('Unfassbarer', 'Profi.'), 'Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.',
       [('p152.jpg', 'Angelina mit Flasche am Tisch', '50% 40%', 1), ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 25%', 0), ('raum.jpg', 'Angelina zwischen Tafel und Fenster', '50% 30%', 0)])]


def T(i, tag='h2'):
    a, t, _, _ = ST[i]; return kap(a) + BAU.titel(t[0], t[1], tag)
def Q(i): return '<p class="stl__q" data-t>«%s»</p>' % e(ST[i][2])
def F(i, j, kl=''):
    d, alt, lage, sw = ST[i][3][j]; return BAU.bild(d, alt, (kl + (' sw' if sw else '')).strip(), lage)
def zeile_heute(i):
    """die heutige Reihe (Titel links, Satz rechts, Linie, drei Fotos)"""
    return '<article class="stl"><div class="stl__k"><div>%s</div>%s</div><div class="stl__g%s" data-gruppe>%s</div></article>' % (
        T(i), Q(i), ' stl__g--l' if i % 2 else '', ''.join(F(i, j) for j in range(3)))
def sek(n, inner, grund='ab hell tap-h'):
    return '<section class="%s sv%02d" id="stimmen">%s</section>' % (grund, n, inner)
R = range(5)

V = []
# 01 Zickzack, ein breites Foto: je Stimme ein breites Foto vom Rand, Titel und Satz daneben, die Seite wechselt (wie die Leistungen).
V.append(('Zickzack, ein breites Foto', lambda n: sek(n, '<div class="in zz">%s</div>' % ''.join(
    '<article class="zz__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'zz__b'), T(i), Q(i)) for i in R))))
# 02 Zickzack mit Bildgruppe: drei Fotos leicht übereinander auf einer Seite, Titel und Satz auf der anderen, im Wechsel.
V.append(('Zickzack mit Bildgruppe', lambda n: sek(n, '<div class="in zg">%s</div>' % ''.join(
    '<article class="zg__z"><div class="cl zg__g" data-gruppe>%s%s%s</div><div>%s%s</div></article>' % (F(i, 0, 'zg__1'), F(i, 1, 'zg__2'), F(i, 2, 'zg__3'), T(i), Q(i)) for i in R))))
# 03 Eine gross, vier im Raster: die Hochzeit wie heute, die vier weiteren Stimmen als Raster aus zwei mal zwei.
V.append(('Eine gross, vier im Raster', lambda n: sek(n, '<div class="in stls">%s<div class="r4">%s</div></div>' % (zeile_heute(0), ''.join(
    '<article class="r4__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'r4__b'), T(i), Q(i)) for i in range(1, 5))))))
# 04 Bühne: links die fünf Stimmen zum Anklicken, rechts gross die gewählte mit Titel, Satz und zwei Fotos.
def v04(n):
    nav = ''.join('<button class="bn__t%s" type="button" data-bn="%d">%s<b>%s</b></button>' % (' an' if i == 0 else '', i, kap(ST[i][0]), e(ST[i][1][0] + ' ' + ST[i][1][1])) for i in R)
    tafeln = ''.join('<article class="bn__p%s" data-bp="%d"><div class="bn__k">%s%s</div><div class="bn__g" data-gruppe>%s%s</div></article>' % (
        ' an' if i == 0 else '', i, T(i), Q(i), F(i, 0), F(i, 1)) for i in R)
    return sek(n, '<div class="in bn" data-buehne><nav class="bn__n" aria-label="Stimmen">%s</nav><div class="bn__s">%s</div></div>' % (nav, tafeln))
V.append(('Bühne zum Anklicken', v04))
# 05 Band zum Blättern: die fünf Stimmen nebeneinander als hohe Blätter, mit den Knöpfen weiter, das Band läuft bis an den Rand.
def v05(n):
    blaetter = ''.join('<article class="bd__k" data-gruppe>%s<div class="bd__x">%s%s</div></article>' % (F(i, 0, 'bd__b'), T(i), Q(i)) for i in R)
    pf = BAU.PF
    return sek(n, '<div class="in bd__o">%s<div class="bd__p"><button class="bd__f" type="button" data-bd="-1" aria-label="Zurück"><i>%s</i></button><button class="bd__f" type="button" data-bd="1" aria-label="Weiter"><i>%s</i></button></div></div><div class="bd" data-band><div class="bd__t">%s</div></div>' % (
        kap('Fünf Stimmen · zum Blättern'), pf, pf, blaetter))
V.append(('Band zum Blättern', v05))
# 06 Hell und Night im Wechsel: jede Stimme bekommt ihren eigenen Grund, hell und dunkel abwechselnd.
V.append(('Hell und Night im Wechsel', lambda n: ''.join('<section class="ab %s sv06 sv06--%d"%s><div class="in stls">%s</div></section>' % (
    'dunkel tapete' if i % 2 else 'hell tap-h', i, ' id="stimmen"' if i == 0 else '', zeile_heute(i)) for i in R)))
# 07 Titel über die Breite: der Titel steht gross über die ganze Breite, darunter Satz und ein breites Foto, die Seite wechselt.
V.append(('Titel über die Breite', lambda n: sek(n, '<div class="in tb">%s</div>' % ''.join(
    '<article class="tb__z"><div class="tb__k">%s</div><div class="tb__u" data-gruppe>%s%s</div></article>' % (T(i), Q(i), F(i, 0, 'tb__b')) for i in R))))
# 08 Zwei Spalten versetzt: die Stimmen in zwei Spalten, die rechte tiefer gesetzt, je ein grosses Foto, Titel und Satz.
def v08(n):
    it = lambda i: '<article class="zs__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'zs__b'), T(i), Q(i))
    return sek(n, '<div class="in zs"><div class="zs__s">%s</div><div class="zs__s zs__s--r">%s</div></div>' % (''.join(it(i) for i in (0, 2, 4)), ''.join(it(i) for i in (1, 3))))
V.append(('Zwei Spalten versetzt', v08))
# 09 Titel bleibt stehen: links bleiben Titel und Satz stehen, rechts ziehen zwei Fotos der Stimme vorbei (ein breites, ein hohes).
V.append(('Titel bleibt, Fotos ziehen vorbei', lambda n: sek(n, '<div class="in sk9">%s</div>' % ''.join(
    '<article class="sk9__z"><div class="sk9__k">%s%s</div><div class="sk9__g" data-gruppe>%s%s</div></article>' % (T(i), Q(i), F(i, 0), F(i, 2)) for i in R))))
# 10 Mittig, Fotos vom Rand: jede Stimme mittig wie ein Kopf, links und rechts kommt je ein Foto vom Rand, versetzt.
V.append(('Mittig, Fotos vom Rand', lambda n: sek(n, '<div class="mr">%s</div>' % ''.join(
    '<article class="mr__z" data-gruppe>%s%s<div class="mr__k">%s%s</div></article>' % (F(i, 0, 'mr__l'), F(i, 1, 'mr__r'), T(i), Q(i)) for i in R))))
# 11 Raster: die erste Stimme über zwei Spalten, die übrigen vier in Spalten daneben und darunter.
V.append(('Raster, erste Stimme breit', lambda n: sek(n, '<div class="in ra">%s</div>' % ''.join(
    '<article class="ra__z%s" data-gruppe>%s<div>%s%s</div></article>' % (' ra__z--g' if i == 0 else '', F(i, 0, 'ra__b'), T(i), Q(i)) for i in R))))
# 12 Paare: je zwei Stimmen nebeneinander, die letzte über die ganze Breite wie heute.
V.append(('Paare, die letzte breit', lambda n: sek(n, '<div class="in stls"><div class="pa">%s</div><div class="pa">%s</div>%s</div>' % (
    ''.join('<article class="pa__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'pa__b'), T(i), Q(i)) for i in (0, 1)),
    ''.join('<article class="pa__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'pa__b'), T(i), Q(i)) for i in (2, 3)), zeile_heute(4)))))
# 13 Berry-Platte zuerst: die Hochzeit in der Berry-Platte (Karte mittig, Fotos rundum), danach die vier weiteren im Zickzack.
def v13(n):
    platte = '<div class="mw sv13__mw" data-gruppe>%s%s<div class="mw__k">%s<p class="mw__kap">%s</p><h2 class="mw__t">%s<br><em>%s</em></h2><p class="sv13__q">«%s»</p></div>%s</div>' % (
        F(0, 0, 'mw__1'), F(0, 1, 'mw__2'), sv('siegel', 'mw__sg'), kw(ST[0][0]), e(ST[0][1][0]), e(ST[0][1][1]), e(ST[0][2]), F(0, 2, 'mw__3 sv13__3'))
    return sek(n, '<div class="in">%s<div class="zz sv13__zz">%s</div></div>' % (platte, ''.join(
        '<article class="zz__z" data-gruppe>%s<div>%s%s</div></article>' % (F(i, 0, 'zz__b'), T(i), Q(i)) for i in range(1, 5))))
V.append(('Berry-Platte zuerst, dann Zickzack', v13))
# 14 Hochformat, Querformat, Text: je Stimme ein hohes Foto, daneben oben Titel und Satz, darunter ein breites Foto; im Wechsel gespiegelt.
V.append(('Hoch- und Querformat im Wechsel', lambda n: sek(n, '<div class="in hq">%s</div>' % ''.join(
    '<article class="hq__z" data-gruppe>%s<div class="hq__k">%s%s</div>%s</article>' % (F(i, 2, 'hq__h'), T(i), Q(i), F(i, 0, 'hq__q')) for i in R))))
# 15 Jede Stimme anders: dieselben Bausteine, aber jede Stimme in einer anderen Anordnung (heute, Zickzack, mittig, Hoch/Quer, Titel breit).
def v15(n):
    z0 = zeile_heute(0)
    z1 = '<div class="zz"><article class="zz__z zz__z--r" data-gruppe>%s<div>%s%s</div></article></div>' % (F(1, 0, 'zz__b'), T(1), Q(1))
    z2 = '<div class="mr mr--ein"><article class="mr__z" data-gruppe>%s%s<div class="mr__k">%s%s</div></article></div>' % (F(2, 0, 'mr__l'), F(2, 1, 'mr__r'), T(2), Q(2))
    z3 = '<div class="hq"><article class="hq__z" data-gruppe>%s<div class="hq__k">%s%s</div>%s</article></div>' % (F(3, 2, 'hq__h'), T(3), Q(3), F(3, 0, 'hq__q'))
    z4 = '<div class="tb"><article class="tb__z"><div class="tb__k">%s</div><div class="tb__u" data-gruppe>%s%s</div></article></div>' % (T(4), Q(4), F(4, 0, 'tb__b'))
    return sek(n, '<div class="in stls sv15">%s%s%s%s%s</div>' % (z0, z1, z2, z3, z4))
V.append(('Jede Stimme anders', v15))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    if f is None: s = s.replace('<section class="ab hell tap-h"><div class="in stls">', '<section class="ab hell tap-h" id="stimmen"><div class="in stls">', 1)
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Stimmen %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="stimmen.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="stimmen.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
