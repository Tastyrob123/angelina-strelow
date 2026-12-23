#!/usr/bin/env python3
"""Angelina Strelow · Seite «Stimmen» · Abschnitt mit den fünf Stimmen: Runde 2, 15 weitere Fassungen (05.11.2026).
Robert nach Runde 1 (../stimmen-15/): «Bitte 15 weitere Vorschläge.» Weiter in der Sprache der Seite (Bildwand des Auftakts,
Laufband des Abends, Platte, Karte über dem Foto, Kacheln, Collage, Fenster, Night mit Tapete), keine Anordnung aus Runde 1.
Wortlaut der Stimmen unverändert, kein Foto doppelt auf der Seite (Kopf p158, Abend teller/kerzen/p155/tisch/p151 bleiben frei).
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
H, ER, PR, EV, G = S


def fb(s, i, kl, lage=None, zeile=''):
    """Foto i der Stimme s als Bild der Seite."""
    d, alt, l, schwarz = s['f'][i]
    return bild(d, alt, kl + (' sw' if schwarz else ''), lage or l, zeile)


def satz(s, kl='sy__z', t=False): return '<p class="%s"%s>«%s»</p>' % (kl, ' data-t' if t else '', e(s['z']))
def karte(s, kl='be__k'): return '<div class="%s">%s%s</div>' % (kl, kap(s['a']), satz(s))
def sek(n, inner, grund='hell tap-h', extra='', sid='stimmen'):
    return '<section class="ab %s sy w%02d %s"%s>%s</section>' % (grund, n, extra, (' id="%s"' % sid) if sid else '', inner)


V = []

# 01 Laufband der Stimmen (wie «Der Abend», Fassung 9 der Startseite): Foto, Anlass und Satz wandern langsam ohne Ende, unter der Maus steht das Band.
def v01(n):
    k = ''.join('<div>%s<b>%s</b><span>«%s»</span></div>' % (fb(s, 0, ''), e(s['a']), e(s['z'])) for s in S)
    return sek(n, '<div class="v9b sy01__b" data-laufband><div class="v9t">%s%s</div></div>' % (k, k), extra='av09')
V.append(('Laufband der Stimmen', v01))

# 02 Bildwand mit Karte (wie der Auftakt): vier Fotos Kante an Kante, die Hochzeit als helle Karte darauf, darunter vier Karten.
V.append(('Bildwand mit Karte', lambda n: sek(n, '<div class="sy02"><div class="sy02__w" data-gruppe>%s%s%s%s</div><div class="be__k sy02__k">%s%s</div></div><div class="in"><div class="sy02__r" data-gruppe>%s</div></div>' % (
    fb(H, 1, ''), fb(H, 0, ''), fb(ER, 0, ''), fb(G, 2, ''), kap(H['a']), satz(H), ''.join(karte(s) for s in (ER, PR, EV, G))))))

# 03 Fünf Bilder, fünf Sätze: fünf Hochformate in einer Reihe, unter jedem sein Anlass und sein Satz.
V.append(('Fünf Bilder, fünf Sätze', lambda n: sek(n, '<div class="in"><div class="sy03" data-gruppe>%s</div></div>' % ''.join(
    '<div class="sy03__s">%s%s%s</div>' % (fb(s, 0, 'sy03__b'), kap(s['a']), satz(s)) for s in S))))

# 04 Eine Platte für alle (wie «Ablauf»): Berry-Platte, links und rechts je drei Fotos, in der Mitte die Karte mit allen fünf Stimmen.
V.append(('Eine Platte für alle', lambda n: sek(n, '<div class="in"><div class="mw sy04" data-gruppe><div class="sy04__s">%s%s%s</div><div class="mw__k">%s<p class="mw__kap">%s</p><ol class="sy04__l">%s</ol></div><div class="sy04__s">%s%s%s</div></div></div>' % (
    fb(H, 0, ''), fb(ER, 0, ''), fb(PR, 1, ''), sv('siegel', 'mw__sg'), kw('Fünf Stimmen'),
    ''.join('<li>%s%s</li>' % (kap(s['a']), satz(s)) for s in S), fb(PR, 0, ''), fb(EV, 0, ''), fb(G, 0, '')))))

# 05 Karte hängt am Foto: Kacheln drei und zwei, die helle Karte mit dem Satz hängt über der Unterkante des Fotos.
V.append(('Karte hängt am Foto', lambda n: sek(n, '<div class="in"><div class="sy05" data-gruppe>%s</div></div>' % ''.join(
    '<div class="sy05__k">%s%s</div>' % (fb(s, 0, 'sy05__b'), karte(s, 'sy05__c')) for s in S))))

# 06 Foto zum Rand bleibt stehen: links steht ein Foto über die ganze Höhe bis an den Fensterrand, rechts ziehen die Stimmen vorbei, das Foto wechselt mit.
V.append(('Foto zum Rand bleibt stehen', lambda n: sek(n, '<div class="sy06"><div class="sy06__b">%s</div><div class="sy06__t">%s</div></div>' % (
    ''.join(fb(s, 0, 'sy06__i' + (' jetzt' if i == 0 else '')) for i, s in enumerate(S)),
    ''.join('<blockquote class="sy06__q" data-i="%d"><div class="sy06__m" data-gruppe>%s</div>%s%s</blockquote>' % (i, fb(s, 0, 'sy06__mb'), kap(s['a']), satz(s, t=True)) for i, s in enumerate(S))))))

# 07 Breites Foto, Karte darunter: je Stimme ein breites Foto, die helle Karte sitzt mittig auf seiner Unterkante.
V.append(('Breites Foto, Karte darunter', lambda n: sek(n, '<div class="in sy07">%s</div>' % ''.join(
    '<article class="sy07__r" data-gruppe>%s%s</article>' % (fb(s, k, 'sy07__b', lage), karte(s, 'sy07__c'))
    for s, k, lage in ((H, 1, '50% 55%'), (ER, 0, '50% 50%'), (PR, 1, '50% 45%'), (EV, 2, '50% 50%'), (G, 1, '50% 35%'))))))

# 08 Bühne für jeden Satz: je Stimme der Satz gross in der Mitte, zwei kleine Fotos in den Ecken, die Ecken wechseln.
V.append(('Bühne für jeden Satz', lambda n: sek(n, '<div class="in sy08">%s</div>' % ''.join(
    '<article class="sy08__r sy08__r--%d"><div class="sy08__f" data-gruppe>%s%s</div><div class="sy08__t">%s%s</div></article>' % (
        i % 2, fb(s, 0, 'sy08__b sy08__b1'), fb(s, 1, 'sy08__b sy08__b2'), kap(s['a']), satz(s, 'sy08__z', True)) for i, s in enumerate(S)))))

# 09 Zwei Spalten versetzt: Foto, Anlass und Satz untereinander, zwei Spalten, die rechte beginnt tiefer.
def v09(n):
    st = lambda s, k, kl: '<article class="sy09__s" data-gruppe>%s<div>%s%s</div></article>' % (fb(s, k, 'sy09__b ' + kl), kap(s['a']), satz(s))
    l = st(H, 0, 'sy09__h') + st(PR, 1, 'sy09__q') + st(G, 0, 'sy09__h')
    r = st(ER, 0, 'sy09__q') + st(EV, 0, 'sy09__h')
    return sek(n, '<div class="in"><div class="sy09"><div>%s</div><div class="sy09__r">%s</div></div></div>' % (l, r))
V.append(('Zwei Spalten versetzt', v09))

# 10 Grosses Anführungszeichen: der Satz breit, davor ein grosses Anführungszeichen in Berry, schmales Foto im Wechsel.
V.append(('Grosses Anführungszeichen', lambda n: sek(n, '<div class="in sy10">%s</div>' % ''.join(
    '<article class="sy10__r%s" data-gruppe>%s<blockquote class="sy10__q"><span class="sy10__a" aria-hidden="true">«</span>%s<p class="sy10__z">%s»</p></blockquote></article>' % (
        ' sy10__r--l' if i % 2 else '', fb(s, 0, 'sy10__b'), kap(s['a']), e(s['z'])) for i, s in enumerate(S)))))

# 11 Dunkle Platte je Stimme: auf Papier je Stimme eine Platte in Night mit Tapete, Foto und Satz in Weiss, Seite wechselt.
V.append(('Dunkle Platte je Stimme', lambda n: sek(n, '<div class="in sy11">%s</div>' % ''.join(
    '<article class="sy11__p tapete dunkel%s" data-gruppe>%s<blockquote>%s%s</blockquote></article>' % (' sy11__p--l' if i % 2 else '', fb(s, 0, 'sy11__b'), kap(s['a']), satz(s)) for i, s in enumerate(S)))))

# 12 Collage mit Karten (wie die Bildgruppe des Abends): eine grosse Komposition, Fotos und helle Karten greifen ineinander.
def v12(n):
    t = [fb(H, 0, 'sy12__a'), karte(H, 'be__k sy12__k1'), fb(H, 1, 'sy12__b'), fb(ER, 0, 'sy12__c'), karte(ER, 'be__k sy12__k2'),
         fb(PR, 0, 'sy12__d'), karte(PR, 'be__k sy12__k3'), fb(EV, 0, 'sy12__e'), karte(EV, 'be__k sy12__k4'), fb(G, 0, 'sy12__f'), karte(G, 'be__k sy12__k5')]
    return sek(n, '<div class="in"><div class="cl sy12" data-gruppe>%s</div></div>' % ''.join(t))
V.append(('Collage mit Karten', v12))

# 13 Ein grosser Satz, vier in Linien: die Hochzeit in grosser Schrift, darunter eine Reihe Fotos, dann vier Stimmen zwischen feinen Linien.
V.append(('Ein grosser Satz, vier in Linien', lambda n: sek(n, '<div class="in"><div class="sy13__h" data-gruppe><div>%s%s</div></div><div class="sy13__f" data-gruppe>%s%s%s%s</div><div class="sy13__l">%s</div></div>' % (
    kap(H['a']), satz(H, 'sy13__z'), fb(H, 1, ''), fb(ER, 0, ''), fb(PR, 1, ''), fb(G, 2, ''),
    ''.join('<blockquote data-t>%s%s</blockquote>' % (kap(s['a']), satz(s)) for s in (ER, PR, EV, G))))))

# 14 Karte über dem Foto auf Night: der Wechsel aus Foto und heller Karte, auf Night mit Tapete wie «Angelina».
V.append(('Karte über dem Foto auf Night', lambda n: sek(n, ''.join(
    '<article class="kb sy14__r%s">%s<div class="kb__k">%s%s</div></article>' % (' sy14__r--l' if i % 2 else '', fb(s, k, 'kb__b'), kap(s['a']), satz(s))
    for i, (s, k) in enumerate(((H, 1), (ER, 1), (PR, 1), (EV, 2), (G, 1)))), 'dunkel tapete')))

# 15 Hochzeit im Fenster, dann Kacheln: die Hochzeit steht im Fenster über der Festtafel, darunter vier Kacheln mit den übrigen Stimmen.
def v15(n):
    fe = ('<section class="fe sy15f" id="stimmen" aria-label="%s"><div class="fe__b">%s</div><div class="fe__t" data-titel><div class="sy15__t">%s'
          '<p class="fe__s sy15__s"><span class="z"><span>«%s»</span></span></p></div></div></section>') % (e(H['a']), img('festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%'), kap(H['a']), e(H['z']))
    ka = ''.join('<div class="ka__k">%s<h3>%s</h3><p>«%s»</p></div>' % (fb(s, 0, 'ka__b'), e(s['a']), e(s['z'])) for s in (ER, PR, EV, G))
    return fe + sek(n, '<div class="in"><div class="ka sy15" data-gruppe>%s</div></div>' % ka, sid='')
V.append(('Hochzeit im Fenster, dann Kacheln', v15))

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
