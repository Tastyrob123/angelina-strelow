#!/usr/bin/env python3
"""Angelina Strelow · Seite «Stimmen» · Abschnitt mit den fünf Stimmen: Runde 3, 20 Fassungen (05.11.2026).
Robert zu Runde 1 und 2: «Auch alles scheiße … Gib mir 20.» Fehler dort: kleine Schrift in Kästchen, kleine Bilder,
Standard-Anordnungen (Briefing: «Variantenrunden aus Bausteinen … Standard-Templates», «Text links, Foto rechts, darunter Leere»).
Neu in dieser Runde: Jede Stimme bekommt einen grossen Titel aus ihrem stärksten Satz (wörtlich, zweite Zeile in Berry,
gesetzt wie die Titel der Seite, Zeilen aus dem Schlitz), darunter der ganze Satz. Bilder gross, als Gruppe, Wand oder Fenster.
Nachschenken (Charakterblatt 7): das Foto steigt im stehenden Rahmen herauf wie Wein ins Glas und hält knapp unter dem Rand.
Kein Foto doppelt auf der Seite (Kopf p158, Abend teller/kerzen/p155/tisch/p151 bleiben frei).
Wechsel mit ← →.    python3 bau.py   → 00.html … 20.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e = html.escape
kw, kap, bild, sv, img, titel = BAU.kw, BAU.kap, BAU.bild, BAU.sv, BAU.img, BAU.titel
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('stimmen.css', 'stimmen.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab hell tap-h"><div class="in sms">')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff (Sätze wörtlich wie auf der Seite; Titel = wörtlicher Ausschnitt)
S = [dict(a='Hochzeit', t=('Ohne dass wir überhaupt', 'darum bitten mussten.'),
          z='Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.',
          f=[('p156.jpg', 'Sekt ins Glas, weisser Handschuh', '50% 40%', 1), ('festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%', 0), ('flasche.jpg', 'Angelina mit Flasche', '50% 30%', 0), ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%', 0)]),
     dict(a='Eröffnung', t=('Mit Liebe zum Detail', 'denkt sie einfach an alles.'),
          z='Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.',
          f=[('empfang.jpg', 'Sektempfang', '50% 40%', 0), ('hintergrund.jpg', 'Angelina öffnet eine Flasche', '45% 40%', 0), ('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', '50% 30%', 0), ('p69.jpg', 'Angelina am Fenster', '50% 30%', 0)]),
     dict(a='Privater Abend', t=('Alles lief', 'von alleine.'),
          z='Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.',
          f=[('handschuh.jpg', 'Flasche im weissen Handschuh', '50% 40%', 1), ('p136.jpg', 'Angelina schenkt nach', '50% 30%', 0), ('kerze.jpg', 'Angelina zündet die Kerzen an', '50% 40%', 0), ('dunkel.jpg', 'Angelina im Sessel', '50% 30%', 0)]),
     dict(a='Event', t=('Ich war selten so entspannt', 'vor dem Event!'),
          z='Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!',
          f=[('glas.jpg', 'Ein Glas im Kerzenlicht', '50% 40%', 0), ('gang.jpg', 'Angelina geht durch den Raum', '50% 40%', 1), ('p150.jpg', 'Die gedeckte Tafel', '50% 50%', 0), ('studio-fenster.jpg', 'Angelina am Fenster im Studio', '50% 25%', 0)]),
     dict(a='Gast', t=('Unfassbarer', 'Profi.'),
          z='Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.',
          f=[('p152.jpg', 'Angelina mit Flasche am Tisch', '50% 40%', 1), ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%', 0), ('raum.jpg', 'Angelina zwischen Tafel und Fenster', '50% 30%', 0), ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 25%', 0)])]
H, ER, PR, EV, G = S
FENSTER = {'Hochzeit': ('festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%'), 'Event': ('tafel.jpg', 'Gedeckte Tafel mit Kerzen und Gläsern', '50% 55%')}


def fb(s, i, kl='', sw=False):
    d, alt, l, schwarz = s['f'][i]
    return bild(d, alt, kl + (' sw' if (schwarz or sw) else ''), l)


def fbs(s, idx, kl='', sw=False): return ''.join(fb(s, i, kl, sw) for i in idx)
def satz(s, kl=''): return '<p class="sz__q %s" data-t>«%s»</p>' % (kl, e(s['z']))
def kopf(s, tag='h2', kl='t2'): return kap(s['a']) + titel(s['t'][0], s['t'][1], tag, kl)
def tx(s, kl=''): return '<div class="sz-t %s">%s%s</div>' % (kl, kopf(s), satz(s))


# ---------------------------------------------------------------- Bausteine je Stimme
def m_lr(s, i, sw=False):
    """Titel links, Satz rechts, Haarlinie, darunter drei Bilder (Briefing: Abschnittskopf links/rechts)."""
    return ('<article class="sz-lr"><div class="sz-lr__k"><div>%s</div>%s</div><div class="sz-g3%s" data-gruppe>%s</div></article>'
            % (kopf(s), satz(s), ' sz-g3--l' if i % 2 else '', fbs(s, (0, 1, 2), '', sw)))


def m_mitte(s, i, siegel=False):
    """Mittig wie die Kapitelköpfe, darunter drei hohe Bilder."""
    return ('<article class="sz-mi"><header class="ko">%s%s%s</header><div class="sz-mi__w" data-gruppe>%s</div></article>'
            % (sv('siegel', 'ko__sg') if siegel else '', kopf(s), satz(s), fbs(s, (1, 0, 2))))


def m_side(s, i, sw=False):
    """Titel und Satz neben einer Bildgruppe: ein grosses Bild, so hoch wie die zwei kleinen."""
    return ('<article class="sz-si%s">%s<div class="sz-gb" data-gruppe>%s</div></article>'
            % (' sz-si--l' if i % 2 else '', tx(s), fbs(s, (0, 1, 2), '', sw)))


def m_nach(s, i):
    """Nachschenken: der Titel steht links und rechts des hohen Rahmens, das Foto steigt darin herauf."""
    d, alt, l, schwarz = s['f'][0]
    return ('<article class="sz-na"><div class="sz-na__r"><p class="t2 sz-na__a"><span class="z"><span>%s</span></span></p>'
            '<div class="sz-na__f%s" data-nach><div class="sz-na__i">%s</div></div>'
            '<p class="t2 sz-na__b"><span class="z"><span><em>%s</em></span></span></p></div><div class="sz-na__u">%s%s</div></article>'
            % (e(s['t'][0]), ' sw' if schwarz else '', img(d, alt, l), e(s['t'][1]), kap(s['a']), satz(s)))


def fenster(s, sid=''):
    d, alt, l = FENSTER[s['a']]
    return ('<section class="fe sz-fe"%s aria-label="%s"><div class="fe__b">%s</div><div class="fe__t" data-titel><div class="sz-fe__t">%s'
            '<p class="fe__s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></p><p class="sz-fe__q">«%s»</p></div></div></section>'
            % ((' id="%s"' % sid) if sid else '', e(s['a']), img(d, alt, l), kap(s['a']), e(s['t'][0]), e(s['t'][1]), e(s['z'])))


def m_kessel(s, i):
    """Karte eingekesselt von Bildern (wie «Kaum sitzt du»), Titel gross in der Karte."""
    return ('<div class="bento sz-ke%s" data-gruppe>%s<div class="be__k">%s%s</div>%s%s%s</div>'
            % (' sz-ke--l' if i % 2 else '', fb(s, 0, 'be__1'), kopf(s), satz(s), fb(s, 1, 'be__2'), fb(s, 3, 'be__3'), fb(s, 2, 'be__4')))


def m_zick(s, i):
    """Zickzack: grosses Bild, Text versetzt daneben, kleines Bild darunter, Seite wechselt."""
    return ('<article class="sz-zz%s"><div class="sz-zz__b" data-gruppe>%s</div>%s<div class="sz-zz__k" data-gruppe>%s</div></article>'
            % (' sz-zz--l' if i % 2 else '', fb(s, 0), tx(s, 'sz-zz__t'), fb(s, 1)))


def m_breit(s, i):
    """Titel über die ganze Breite, darunter Satz und eine Reihe ungleich breiter Bilder."""
    return ('<article class="sz-br">%s%s<div class="sz-br__u">%s<div class="sz-br__g" data-gruppe>%s</div></div></article>'
            % (kap(s['a']), titel(s['t'][0], s['t'][1], 'h2', 't2 sz-br__t'), satz(s), fbs(s, (0, 1, 2))))


def m_streifen(s, i):
    """Titel mittig, darunter ein Bildstreifen Kante an Kante über die ganze Breite."""
    return ('<article class="sz-st"><div class="in"><header class="ko">%s%s</header></div><div class="sz-st__w" data-gruppe>%s</div></article>'
            % (kopf(s), satz(s), fbs(s, (0, 1, 2, 3))))


def m_rand(s, i):
    """Satz in der Mitte, links und rechts je ein Foto bis an den Fensterrand."""
    return ('<article class="sz-ra"><div class="sz-ra__l" data-gruppe>%s</div><header class="ko">%s%s</header><div class="sz-ra__r" data-gruppe>%s</div></article>'
            % (fb(s, 0, '', True), kopf(s), satz(s), fb(s, 1, '', True)))


def m_treppe(s, i):
    """Titel und Satz, darunter drei Bilder als Treppe über die ganze Breite; die Richtung wechselt."""
    return ('<article class="sz-tr%s">%s<div class="sz-tr__g" data-gruppe>%s</div></article>'
            % (' sz-tr--l' if i % 2 else '', tx(s), fbs(s, (0, 1, 2))))


def m_ziegel(s, i):
    """Titel links, Satz rechts, darunter Bildgruppe: ein grosses Bild und drei quer."""
    return ('<article class="sz-lr"><div class="sz-lr__k"><div>%s</div>%s</div><div class="sz-zi%s" data-gruppe>%s</div></article>'
            % (kopf(s), satz(s), ' sz-zi--l' if i % 2 else '', fbs(s, (0, 1, 2, 3))))


def m_klein(s, kl='sz-v'):
    """Kleinere Stimme mit Bild oben (für Reihen und Paare)."""
    return '<article class="%s"><div data-gruppe>%s</div>%s</article>' % (kl, fb(s, 0), tx(s))


# ---------------------------------------------------------------- Abschnitte zusammensetzen
def liste(mod, ss=S, **kw_):
    return '<div class="in sz-li">%s</div>' % ''.join(mod(s, i, **kw_) for i, s in enumerate(ss))


def zug(n, teile):
    """teile: [('hell'|'dunkel'|'fe', html_ohne_section)]. Gleichfarbige Nachbarn rücken zusammen."""
    out, vor = [], None
    for k, (grund, inner) in enumerate(teile):
        sid = ' id="stimmen"' if k == 0 else ''
        if grund == 'fe':
            out.append(inner.replace('<section class="fe sz-fe"', '<section class="fe sz-fe"%s' % sid, 1)); vor = 'fe'; continue
        g = 'hell tap-h' if grund == 'hell' else 'dunkel tapete'
        nah = ' sz--nah' if vor == grund else ''
        out.append('<section class="ab %s sz u%02d%s"%s>%s</section>' % (g, n, nah, sid, inner)); vor = grund
    return ''.join(out)


V = []
V.append(('Titel links, Satz rechts, drei Bilder', lambda n: zug(n, [('hell', liste(m_lr))])))
V.append(('Mittig, drei hohe Bilder', lambda n: zug(n, [('hell', '<div class="in sz-li">%s</div>' % ''.join(m_mitte(s, i, i == 0) for i, s in enumerate(S)))])))
V.append(('Titel neben der Bildgruppe', lambda n: zug(n, [('hell', liste(m_side))])))
V.append(('Nachschenken', lambda n: zug(n, [('hell', liste(m_nach))])))
V.append(('Zwei Fenster', lambda n: zug(n, [('fe', fenster(H)), ('hell', '<div class="in sz-li">%s%s</div>' % (m_side(ER, 0), m_side(PR, 1))),
                                            ('fe', fenster(EV)), ('hell', '<div class="in sz-li">%s</div>' % m_side(G, 0))])))
V.append(('Night, Schwarzweiss', lambda n: zug(n, [('dunkel', liste(m_lr, sw=True))])))
V.append(('Hell und Night im Wechsel', lambda n: zug(n, [('hell' if i % 2 == 0 else 'dunkel', '<div class="in">%s</div>' % m_side(s, i)) for i, s in enumerate(S)])))
V.append(('Eingekesselt von Bildern', lambda n: zug(n, [('hell', liste(m_kessel))])))
V.append(('Zickzack', lambda n: zug(n, [('hell', liste(m_zick))])))
V.append(('Wechselnde Einstiege I', lambda n: zug(n, [('fe', fenster(H)), ('hell', '<div class="in">%s</div>' % m_lr(ER, 0)),
                                                      ('dunkel', '<div class="in">%s</div>' % m_side(PR, 1, True)),
                                                      ('hell', '<div class="in sz-li">%s%s</div>' % (m_mitte(EV, 0), m_kessel(G, 0)))])))
V.append(('Wechselnde Einstiege II', lambda n: zug(n, [('hell', '<div class="in sz-li">%s%s%s</div>' % (m_mitte(H, 0, True), m_zick(ER, 0), m_zick(PR, 1))),
                                                       ('fe', fenster(EV)), ('hell', '<div class="in">%s</div>' % m_side(G, 0))])))
V.append(('Titel über die ganze Breite', lambda n: zug(n, [('hell', liste(m_breit))])))


def v13(n):
    op = ('<article class="sz-op"><div class="in"><header class="ko">%s%s%s</header></div><div class="sz-op__w" data-gruppe>%s</div></article>'
          % (sv('siegel', 'ko__sg'), kap(G['a']), titel(G['t'][0], G['t'][1], 'h2', 't2 sz-op__t') + satz(G), fbs(G, (1, 0, 2, 3))))
    vier = '<div class="in"><div class="sz-vi">%s</div></div>' % ''.join(m_klein(s) for s in (H, ER, PR, EV))
    return zug(n, [('hell', op + vier)])
V.append(('Der stärkste Satz zuerst', v13))


def v14(n):
    l = m_klein(H, 'sz-v sz-pa__s') + m_klein(PR, 'sz-v sz-pa__s')
    r = m_klein(ER, 'sz-v sz-pa__s') + m_klein(EV, 'sz-v sz-pa__s')
    return zug(n, [('hell', '<div class="in"><div class="sz-pa"><div>%s</div><div class="sz-pa__r">%s</div></div>%s</div>' % (l, r, m_mitte(G, 0)))])
V.append(('Paare, versetzt', v14))
V.append(('Bildstreifen zwischen den Stimmen', lambda n: zug(n, [('hell', '<div class="sz-li">%s</div>' % ''.join(m_streifen(s, i) for i, s in enumerate(S)))])))
V.append(('Fotos bis zum Rand, Night', lambda n: zug(n, [('dunkel', '<div class="sz-li">%s</div>' % ''.join(m_rand(s, i) for i, s in enumerate(S)))])))


def v17(n):
    drei = '<div class="in"><div class="sz-dr">%s</div></div>' % ''.join(m_klein(s) for s in (ER, PR, EV))
    return zug(n, [('fe', fenster(H)), ('hell', drei), ('hell', '<div class="in">%s</div>' % m_mitte(G, 0))])
V.append(('Anfang und Schluss gross', v17))
V.append(('Treppe aus Bildern', lambda n: zug(n, [('hell', liste(m_treppe))])))
V.append(('Ein grosses Bild, drei quer', lambda n: zug(n, [('hell', liste(m_ziegel))])))
V.append(('Wechselnde Einstiege III', lambda n: zug(n, [('hell', '<div class="in sz-li">%s%s</div>' % (m_zick(H, 0), m_nach(ER, 0))),
                                                        ('hell', m_streifen(PR, 0)), ('dunkel', m_rand(EV, 0)),
                                                        ('hell', '<div class="in">%s</div>' % m_breit(G, 0))])))

# ---------------------------------------------------------------- Seiten
liste_ = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste_], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
heute = basis[:A] + basis[A:B].replace('<section class="ab hell tap-h">', '<section class="ab hell tap-h" id="stimmen">', 1) + basis[B:]
for n, name, f in liste_:
    s = heute if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="stimmen.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="stimmen.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste_], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
