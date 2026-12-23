#!/usr/bin/env python3
"""Angelina Strelow · Seite «Stimmen» · Abschnitt mit den fünf Stimmen (zieht sich über die ganze Seite): 15 Fassungen (05.11.2026).
In der Sprache der Seite (Regel nach Runde 1 und 2 der Startseiten-Stimme): nur Bausteine, die die Website schon trägt
(Karte über dem Foto, Bildgruppe um die Karte, Bildgruppe wie «Über mich», Platte in Berry, Night mit Tapete, Fenster,
Kapitelkopf mit Siegel, Kacheln, Seitenkopf-Foto zum Rand), dieselbe Bildbehandlung, dieselbe Bewegung.
Wortlaut der Stimmen unverändert. Kein Foto doppelt auf der Seite (Kopf p158, Abend teller/kerzen/p155/tisch/p151 bleiben frei).
Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e = html.escape
kw, kap, bild, sv, img = BAU.kw, BAU.kap, BAU.bild, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('stimmen.css', 'stimmen.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab hell tap-h"><div class="in sms">')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff (wörtlich wie auf der Seite)
# je Stimme: Anlass, Satz, drei Fotos (Datei, Beschreibung, Ausschnitt, schwarzweiss)
S = [dict(a='Hochzeit', z='Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.',
          f=[('p156.jpg', 'Sekt ins Glas, weisser Handschuh', '50% 40%', 1), ('festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%', 0), ('flasche.jpg', 'Angelina mit Flasche', '50% 30%', 0)]),
     dict(a='Eröffnung', z='Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.',
          f=[('empfang.jpg', 'Sektempfang', '50% 40%', 0), ('hintergrund.jpg', 'Angelina öffnet eine Flasche', '45% 40%', 0), ('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', '50% 30%', 0)]),
     dict(a='Privater Abend', z='Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.',
          f=[('handschuh.jpg', 'Flasche im weissen Handschuh', '50% 40%', 1), ('p136.jpg', 'Angelina schenkt nach', '50% 30%', 0), ('kerze.jpg', 'Angelina zündet die Kerzen an', '50% 40%', 0)]),
     dict(a='Event', z='Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!',
          f=[('glas.jpg', 'Ein Glas im Kerzenlicht', '50% 40%', 0), ('gang.jpg', 'Angelina geht durch den Raum', '50% 40%', 1), ('p150.jpg', 'Die gedeckte Tafel', '50% 50%', 0)]),
     dict(a='Gast', z='Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.',
          f=[('p152.jpg', 'Angelina mit Flasche am Tisch', '50% 40%', 1), ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%', 0), ('raum.jpg', 'Angelina zwischen Tafel und Fenster', '50% 30%', 0)])]


def fb(s, i, kl, lage=None, zeile=''):
    """Foto i der Stimme s als Bild der Seite."""
    d, alt, l, schwarz = s['f'][i]
    return bild(d, alt, kl + (' sw' if schwarz else ''), lage or l, zeile)


def satz(s, kl='sx__z', t=False): return '<p class="%s"%s>«%s»</p>' % (kl, ' data-t' if t else '', e(s['z']))
def sek(n, inner, grund='hell tap-h', extra='', sid='stimmen', stil=''):
    return '<section class="ab %s sx v%02d %s"%s%s>%s</section>' % (grund, n, extra, (' id="%s"' % sid) if sid else '', (' style="%s"' % stil) if stil else '', inner)


V = []

# 01 Karte über dem Foto, im Wechsel (wie «Der Abend» der Startseite): grosses Foto, die helle Karte mit dem Satz sitzt darauf, Seite wechselt.
V.append(('Karte über dem Foto', lambda n: sek(n, ''.join(
    '<article class="kb sx01__r%s">%s<div class="kb__k">%s%s</div></article>' % (' sx01__r--l' if i % 2 else '', fb(s, 0, 'kb__b'), kap(s['a']), satz(s))
    for i, s in enumerate(S)))))

# 02 Bildgruppe um die Karte (wie «Kaum sitzt du»): Hochzeit in der ersten Gruppe, drei Karten in einer Reihe, Gast in der zweiten Gruppe.
def v02(n):
    h, er, pr, ev, g = S
    def gruppe(s, b):
        return '<div class="bento sx02__g" data-gruppe>%s<div class="be__k">%s%s</div>%s%s%s</div>' % (
            b[0], kap(s['a']), satz(s), b[1], b[2], b[3])
    g1 = gruppe(h, [fb(h, 1, 'be__1'), fb(h, 0, 'be__2'), fb(h, 2, 'be__3'), fb(er, 0, 'be__4')])
    reihe = '<div class="sx02__k" data-gruppe>%s</div>' % ''.join('<div class="be__k">%s%s</div>' % (kap(s['a']), satz(s)) for s in (er, pr, ev))
    g2 = gruppe(g, [fb(g, 0, 'be__1'), fb(g, 1, 'be__2'), fb(pr, 0, 'be__3'), fb(g, 2, 'be__4')])
    return sek(n, '<div class="in">%s%s%s</div>' % (g1, reihe, g2))
V.append(('Bildgruppe um die Karte', v02))

# 03 Bildgruppe wie «Über mich»: je Stimme drei Fotos übereinander geschoben, der Satz daneben, Seite wechselt.
V.append(('Bildgruppe wie «Über mich»', lambda n: sek(n, '<div class="in sx03">%s</div>' % ''.join(
    '<article class="an sx03__r%s"><div class="sx03__t">%s%s</div><div class="cl cl--an" data-gruppe>%s%s%s</div></article>' % (
        ' sx03__r--l' if i % 2 else '', kap(s['a']), satz(s, t=True), fb(s, 0, 'cl__a'), fb(s, 1, 'cl__b'), fb(s, 2, 'cl__c'))
    for i, s in enumerate(S)))))

# 04 Platte in Berry (wie «Ablauf»): je Stimme eine Platte, Karte mit Satz zwischen zwei Fotos, die Karte wandert von links nach rechts.
V.append(('Platte in Berry', lambda n: sek(n, '<div class="in sx04">%s</div>' % ''.join(
    '<div class="mw sx04__p sx04__p--%d" data-gruppe>%s<div class="mw__k">%s<p class="mw__kap">%s</p>%s</div>%s</div>' % (
        i % 3, fb(s, 0, 'sx04__b'), sv('siegel', 'mw__sg'), kw(s['a']), satz(s), fb(s, 1, 'sx04__b'))
    for i, s in enumerate(S)))))

# 05 Auf Night mit Tapete: der heutige Wechsel von Bild und Satz, dunkel wie «Angelina» und die Anfrage, Satz in Weiss.
V.append(('Auf Night', lambda n: sek(n, '<div class="in sms">%s</div>' % ''.join(
    '<article class="sm sm--%d" data-gruppe>%s<blockquote class="sm__q">%s%s</blockquote></article>' % (i % 2, fb(s, 0, 'sm__b'), kap(s['a']), satz(s, 'sm__z'))
    for i, s in enumerate(S)), 'dunkel tapete')))

# 06 Fenster im Wechsel: Hochzeit und Event stehen im Fenster über der Festtafel und der gedeckten Tafel, dazwischen Bild und Satz.
def v06(n):
    h, er, pr, ev, g = S
    def fenster(s, d, alt, lage, sid=''):
        return ('<section class="fe sx06f"%s aria-label="%s"><div class="fe__b">%s</div><div class="fe__t" data-titel><div class="sx06__t">%s'
                '<p class="fe__s sx06__s"><span class="z"><span>«%s»</span></span></p></div></div></section>') % (
            (' id="%s"' % sid) if sid else '', e(s['a']), img(d, alt, lage), kap(s['a']), e(s['z']))
    def reihen(ss, k0): return '<div class="in sms">%s</div>' % ''.join(
        '<article class="sm sm--%d" data-gruppe>%s<blockquote class="sm__q">%s%s</blockquote></article>' % ((k0 + i) % 2, fb(s, 0, 'sm__b'), kap(s['a']), satz(s, 'sm__z'))
        for i, s in enumerate(ss))
    return (fenster(h, 'festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%', 'stimmen') + sek(n, reihen([er, pr], 1), sid='') +
            fenster(ev, 'tafel.jpg', 'Gedeckte Tafel mit Kerzen und Gläsern', '50% 55%') + sek(n, reihen([g], 0), sid=''))
V.append(('Fenster im Wechsel', v06))

# 07 Kapitel je Stimme: Anlass und Satz mittig wie ein Kapitelkopf, darunter zwei grosse Fotos nebeneinander.
V.append(('Kapitel je Stimme', lambda n: sek(n, '<div class="in sx07">%s</div>' % ''.join(
    '<article class="sx07__r"><header class="ko">%s%s%s</header><div class="sx07__p" data-gruppe>%s%s</div></article>' % (
        sv('siegel', 'ko__sg') if i == 0 else '', kap(s['a']), satz(s, 'sx07__z', True), fb(s, 0, 'sx07__b'), fb(s, 1, 'sx07__b'))
    for i, s in enumerate(S)))))

# 08 Bild bleibt stehen: links steht ein Foto still, rechts ziehen die Stimmen vorbei; zu jeder Stimme blendet ihr Foto ein.
V.append(('Bild bleibt stehen', lambda n: sek(n, '<div class="in sx08"><div class="sx08__b"><div class="sx08__f">%s</div></div><div class="sx08__t">%s</div></div>' % (
    ''.join(fb(s, 0, 'sx08__i' + (' jetzt' if i == 0 else '')) for i, s in enumerate(S)),
    ''.join('<blockquote class="sx08__q" data-i="%d"><div class="sx08__m" data-gruppe>%s</div>%s%s</blockquote>' % (i, fb(s, 0, 'sx08__mb'), kap(s['a']), satz(s, t=True))
            for i, s in enumerate(S))))))

# 09 Kacheln (wie «Leistungen»): fünf Kacheln, drei und zwei, grosses Foto, Anlass, Satz.
V.append(('Kacheln', lambda n: sek(n, '<div class="in"><div class="ka sx09" data-gruppe>%s</div></div>' % ''.join(
    '<div class="ka__k">%s<h3>%s</h3><p>«%s»</p></div>' % (fb(s, 0, 'ka__b'), e(s['a']), e(s['z'])) for s in S))))

# 10 Grosse Schrift, Bild eingeschoben: der Satz läuft gross über die Breite und umfliesst ein Foto, feine Linie zwischen den Stimmen.
V.append(('Grosse Schrift, Bild eingeschoben', lambda n: sek(n, '<div class="in sx10">%s</div>' % ''.join(
    '<article class="sx10__r%s" data-gruppe>%s<div class="sx10__t">%s%s</div></article>' % (' sx10__r--l' if i % 2 else '', fb(s, 0, 'sx10__b'), kap(s['a']), satz(s, 'sx10__z'))
    for i, s in enumerate(S)))))

# 11 Hell und Dunkel im Wechsel: jede Stimme ein eigenes Band, Papier und Night abwechselnd, das Foto ragt über die Kante ins nächste Band.
V.append(('Hell und Dunkel im Wechsel', lambda n: ''.join(
    sek(n, '<div class="in"><article class="sm sm--%d sx11__r" data-gruppe>%s<blockquote class="sm__q">%s%s</blockquote></article></div>' % (
        i % 2, fb(s, 0, 'sm__b'), kap(s['a']), satz(s, 'sm__z')), 'hell tap-h' if i % 2 == 0 else 'dunkel tapete',
        'sx11--%d%s' % (i % 2, ' sx11--letzt' if i == len(S) - 1 else ''), 'stimmen' if i == 0 else '', 'z-index:%d' % (10 - i))
    for i, s in enumerate(S))))

# 12 Satz zwischen zwei Bildern: je Stimme zwei Fotos links und rechts, der Satz mittig dazwischen.
V.append(('Satz zwischen zwei Bildern', lambda n: sek(n, '<div class="in sx12">%s</div>' % ''.join(
    '<article class="sx12__r" data-gruppe>%s<blockquote class="sx12__q">%s%s</blockquote>%s</article>' % (fb(s, 0, 'sx12__b'), kap(s['a']), satz(s), fb(s, 1, 'sx12__b'))
    for s in S))))

# 13 Foto zum Rand (wie der Seitenkopf): je Stimme ein hohes Foto, das an den Fensterrand läuft, der Satz auf der anderen Hälfte.
V.append(('Foto zum Rand', lambda n: sek(n, '<div class="sx13">%s</div>' % ''.join(
    '<article class="sx13__r%s" data-gruppe>%s<div class="sx13__t">%s%s</div></article>' % (' sx13__r--l' if i % 2 else '', fb(s, 0, 'sx13__b'), kap(s['a']), satz(s))
    for i, s in enumerate(S)))))

# 14 Bildwand mit allen Stimmen: drei Spalten, Fotos und helle Karten im Wechsel, die mittlere Spalte versetzt.
def v14(n):
    h, er, pr, ev, g = S
    k = lambda s: '<div class="be__k">%s%s</div>' % (kap(s['a']), satz(s))
    sp = [[fb(h, 0, 'sx14__b'), k(h), fb(h, 1, 'sx14__b sx14__b--q')],
          [k(er), fb(er, 0, 'sx14__b'), k(ev), fb(ev, 1, 'sx14__b')],
          [fb(pr, 0, 'sx14__b'), k(pr), fb(g, 0, 'sx14__b'), k(g)]]
    return sek(n, '<div class="in"><div class="sx14">%s</div></div>' % ''.join('<div class="sx14__s" data-gruppe>%s</div>' % ''.join(x) for x in sp))
V.append(('Bildwand mit allen Stimmen', v14))

# 15 Eine gross, vier daneben: Hochzeit als Karte über dem Foto, darunter die vier weiteren Stimmen paarweise mit kleinem Foto.
def v15(n):
    h, rest = S[0], S[1:]
    gross = '<article class="kb sx15__kb">%s<div class="kb__k">%s%s</div></article>' % (fb(h, 0, 'kb__b'), kap(h['a']), satz(h))
    klein = ''.join('<article class="sx15__r" data-gruppe>%s<blockquote>%s%s</blockquote></article>' % (fb(s, 0, 'sx15__b'), kap(s['a']), satz(s)) for s in rest)
    return sek(n, '%s<div class="in"><div class="sx15">%s</div></div>' % (gross, klein))
V.append(('Eine gross, vier daneben', v15))

# ---------------------------------------------------------------- Seiten
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
heute = basis[:A] + basis[A:B].replace('<section class="ab hell tap-h">', '<section class="ab hell tap-h" id="stimmen">', 1) + basis[B:]
for n, name, f in liste:
    s = heute if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="stimmen.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="stimmen.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
