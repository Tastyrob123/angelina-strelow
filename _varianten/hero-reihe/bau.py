#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero mit Bildreihe: 15 Fassungen (05.11.2026).
Robert nach der Band-Runde: «Kein durchlaufendes Band mit riesigen Bildern, sondern einfach Bilder auf die Breite verteilt und nicht links und rechts.»
Darum: Titel gross, die Fotos stehen ruhig als Reihe über die Breite verteilt (innerhalb der Ränder), keine Fotos seitlich neben dem Text,
nichts läuft. Bewegung wie auf der Seite: Fotos schweben beim Aufgehen gestaffelt herauf und zoomen in Ruhe.
Fotos nur solche, die auf der Seite «Leistungen» sonst nicht stehen.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('reihe.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'

# Kürzel: (Datei, Beschreibung, Lage, schwarzweiss)
F = {'flasche': ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 28%', False),
     'einsch': ('einschenken.jpg', 'Sekt wird eingeschenkt', '50% 40%', True),
     'p140': ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%', False),
     'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%', False),
     'p158': ('p158.jpg', 'Angelina zwischen den Stühlen', '50% 25%', True),
     'hand': ('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', '50% 45%', False),
     'gang': ('gang.jpg', 'Angelina bringt die Gläser', '50% 40%', False),
     'teller': ('teller.jpg', 'Zwei Teller auf dem Weg zum Tisch', '50% 50%', False),
     'p151': ('p151.jpg', 'Vorbereitung am Buffet', '50% 50%', True),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%', False)}
LEIST = ['Empfang deiner Gäste', 'Gästebetreuung', 'Koordination des Ablaufs', 'Wein und Service am Tisch', 'Die Details im Hintergrund']
FAKTEN = [('Gastronomie&shy;betriebswirtin', 'IST-Studieninstitut · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), ('Seit 2009', 'in der gehobenen Gastronomie')]


def reihe(namen, kl='', sw=None, zeilen=False):
    """Fotos als ruhige Reihe über die Breite. sw: 'alle' = alles Schwarzweiss ausser der Flasche, 'keins' = alles in Farbe."""
    out = []
    for i, k in enumerate(namen):
        b, alt, lage, s = F[k]
        if sw == 'alle': s = k != 'flasche'
        if sw == 'keins': s = False
        z = '<b>%s</b>' % e(LEIST[i]) if zeilen else ''
        out.append('<div class="hr__s" style="--k:%d"><figure class="hb%s">%s</figure>%s</div>' % (i, ' sw' if s else '', img(b, alt, lage, True), z))
    return '<div class="hr hr--%d %s">%s</div>' % (len(namen), kl, ''.join(out))


def text(kl='', knoepfe=1, dunkel=False, siegel=False):
    kh = ' kn--hell' if dunkel else ''
    k2 = kn('Der Abend', 'index.html#abend', kh) if knoepfe == 2 else ''
    return ('<div class="hv__t %s">%s%s%s<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div></div>' % (
        kl, sv('siegel', 'ak__sg') if siegel else '', kap('Leistungen'), BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), e(SATZ),
        kn('Abend anfragen', 'index.html#anfrage', kh), k2))


def sek(n, inner, grund=''):
    return '<section class="at hv hr%02d %s" id="kopf" aria-label="Seitenkopf">%s</section>' % (n, grund, inner)


FUENF = ['flasche', 'einsch', 'p140', 'kerzen', 'hand']
VIER = ['flasche', 'einsch', 'p140', 'kerzen']
V = []  # (Name, Funktion, dunkle Leiste?)
# 01 Titel mittig auf einer Zeile, darunter fünf gleich grosse Fotos über die Breite.
V.append(('Titel mittig, fünf Fotos', lambda n: sek(n, text('hv__m hv__eins') + reihe(FUENF)), False))
# 02 Titel links, Satz und Knopf rechts, darunter vier Fotos.
V.append(('Titel links, vier Fotos', lambda n: sek(n, text('hv__zwei') + reihe(VIER)), False))
# 03 Siegel und Titel mittig zweizeilig, darunter sechs kleinere Fotos.
V.append(('Sechs kleinere Fotos', lambda n: sek(n, text('hv__m', siegel=True) + reihe(['flasche', 'einsch', 'p140', 'kerzen', 'hand', 'gang'], 'hr--niedrig')), False))
# 04 Fünf Fotos mit Bildzeilen: unter jedem Foto eine ihrer Leistungen.
V.append(('Fotos mit ihren Leistungen', lambda n: sek(n, text('hv__zwei') + reihe(FUENF, 'hr--zeilen', zeilen=True)), False))
# 05 Versetzt: die Fotos stehen abwechselnd höher und tiefer.
V.append(('Versetzt', lambda n: sek(n, text('hv__zwei') + reihe(FUENF, 'hr--versetzt')), False))
# 06 Zur Mitte hin grösser: aussen kleiner, in der Mitte das grösste Foto, unten bündig.
V.append(('Zur Mitte grösser', lambda n: sek(n, text('hv__m hv__eins') + reihe(['einsch', 'p140', 'flasche', 'hand', 'kerzen'], 'hr--mitte')), False))
# 07 Auf Night: Titel links, Satz rechts, vier Fotos.
V.append(('Auf Night', lambda n: sek(n, text('hv__zwei', dunkel=True) + reihe(VIER), 'dunkel tapete'), True))
# 08 In der Berry-Fuge: die Fotos sitzen in einer Berry-Platte mit feiner Fuge, wie im Ablauf.
V.append(('In der Berry-Fuge', lambda n: sek(n, text('hv__zwei') + reihe(FUENF, 'hr--berry')), False))
# 09 Schwarzweiss mit einem Farbpunkt: alle Fotos schwarzweiss, in der Mitte die Flasche in Farbe.
V.append(('Schwarzweiss, ein Farbpunkt', lambda n: sek(n, text('hv__m hv__eins') + reihe(['einsch', 'p140', 'flasche', 'kerzen', 'gang'], sw='alle')), False))
# 10 Fotos oben, Titel darunter.
V.append(('Fotos oben, Titel darunter', lambda n: sek(n, reihe(FUENF) + text('hv__zwei'), 'hv--oben'), False))
# 11 Sieben schmale Hochformate unter einem grossen Titel mit Siegel.
V.append(('Sieben schmale Fotos', lambda n: sek(n, text('hv__m', siegel=True, knoepfe=2) + reihe(['einsch', 'p140', 'kerzen', 'flasche', 'hand', 'gang', 'p132'], 'hr--niedrig')), False))
# 12 Zwischen zwei Linien: die Reihe steht zwischen zwei feinen Rahmenlinien in Berry.
V.append(('Zwischen zwei Linien', lambda n: sek(n, text('hv__zwei') + reihe(FUENF, 'hr--linien')), False))
# 13 Mit Fakten-Band: vier Fotos, darunter ruhig ihre drei Abschlüsse.
def v13(n):
    bel = '<div class="bel hv13__bel" data-auf style="--k:7">%s</div>' % ''.join('<div><b>%s</b><small>%s</small></div>' % (b, kw(z)) for b, z in FAKTEN)
    return sek(n, text('hv__zwei') + reihe(VIER) + bel, 'hv--drei')
V.append(('Mit Fakten-Band', v13, False))
# 14 Auf Berry: der ganze Kopf in Berry, fünf Fotos.
V.append(('Auf Berry', lambda n: sek(n, text('hv__zwei', dunkel=True) + reihe(FUENF), 'dunkel hv--berry'), True))
# 15 Wechselnde Formate: Hochformat und Quadrat im Wechsel, gleich hoch, mittig gesetzt.
V.append(('Hoch und quadratisch', lambda n: sek(n, text('hv__m hv__eins') + reihe(['flasche', 'kerzen', 'p140', 'p132', 'hand'], 'hr--formate')), False))

liste = [(0, 'Heutiger Stand', None, False)] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, dunkel in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Reihe %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="reihe.css?v=%s"></head>' % (VER, VER), 1)
    if dunkel: s = s.replace('<body', '<body class="hvd"', 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
