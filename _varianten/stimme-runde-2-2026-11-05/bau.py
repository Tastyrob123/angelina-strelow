#!/usr/bin/env python3
"""Angelina Strelow · Startseite · Abschnitt «Stimme»: Runde 2, 15 Fassungen (05.11.2026).
Runde 1 liegt in ../stimme-runde-1-2026-11-05/ (Robert: «da gefällt mir keiner von. Müssen wir alle nochmal neu machen»).
Diese Runde ist bildgetrieben und gross: jede Fassung ein eigener Gegenstand mit eigener Bewegung (nach der Uhr beim
Hereinkommen, nie ans Scrollen gekoppelt), nur echte Sätze der Gastgeber, nur Fotos, die auf der Startseite sonst nicht stehen
(p69, p132, p89; dazu p136, p140 von ihrem Abend in Bensberg). Wechsel mit ← →, man bleibt beim Abschnitt.
    python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('stimme.css', 'stimme.js'))))

basis = open(os.path.join(W, 'index.html')).read()
A = basis.index('<section class="ab hell tap-h st" id="stimme">')
B = basis.index('</section>', A) + len('</section>')

# ---------------------------------------------------------------- Stoff
Z1, Z2, Z3 = '«Fachlich kompetent,', 'unterstützt unaufdringlich,', 'natürliche Freundlichkeit.»'
QUELLE = 'Gastgeber nach ihrem Abend · Mai 2026'
STIMMEN = [('Hochzeit', 'Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.'),
           ('Eröffnung', 'Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.'),
           ('Privater Abend', 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.'),
           ('Event', 'Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!'),
           ('Gast', 'Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.')]
Q2 = STIMMEN[3]


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t, kl=''): return '<p class="kap %s">%s</p>' % (kl, kw(t))


def img(b, alt, lage='50% 50%'):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s">' % (b, e(alt), w, h, lage)


def bild(b, alt, kl, lage='50% 50%'): return '<figure class="bi %s">%s</figure>' % (kl, img(b, alt, lage))


def zeilen(kl=''):
    """Die drei Zeilen des Satzes, jede aus dem Schlitz (bewegung.js versorgt .st__z mit data-titel und --k)."""
    return ('<p class="st__z svz %s"><span class="z"><span>%s</span></span><span class="z"><span>%s</span></span>'
            '<span class="z"><span><em>%s</em></span></span></p>' % (kl, e(Z1), e(Z2), e(Z3)))


def zeile1(t, kl='', em=False):
    t = e(t)
    return '<p class="st__z svz %s"><span class="z"><span>%s</span></span></p>' % (kl, ('<em>%s</em>' % t) if em else t)


def fuss(kl='svf'): return '<footer class="%s">%s</footer>' % (kl, kap(QUELLE))
def sek(n, inner, grund='hell tap-h', extra=''): return '<section class="ab %s sv sv%02d %s" id="stimme">%s</section>' % (grund, n, extra, inner)
def voll(n, inner): return '<section class="sv sv%02d" id="stimme" aria-label="Stimme">%s</section>' % (n, inner)


SIEGEL = '<svg class="sv__sg" aria-hidden="true"><use href="#siegel"/></svg>'
P69 = lambda kl, lage='50% 50%': bild('p69.jpg', 'Angelina am Fenster', kl, lage)
P132 = lambda kl, lage='50% 50%': bild('p132.jpg', 'Ein Glas im Kerzenlicht', kl, lage)
P89 = lambda kl, lage='50% 50%': bild('p89.jpg', 'Angelina im Sessel, Schwarzweiss', kl + ' sw', lage)
P136 = lambda kl, lage='50% 30%': bild('p136.jpg', 'Angelina schenkt nach', kl, lage)
P140 = lambda kl, lage='50% 30%': bild('p140.jpg', 'Angelina am Tisch der Gäste', kl, lage)
V = []

# 01 Auf der Wand: das Foto füllt den ganzen Bildschirm, der Satz steht auf der weissen Wand über ihr.
V.append(('Auf der Wand', lambda n: voll(n, '<div class="sv01__g" data-gruppe>%s</div><div class="sv01__t">%s%s</div>' % (P69('sv01__b', '62% 14%'), kap(QUELLE), zeilen('sv01__z')))))

# 02 Halb und halb: links das Foto bis an den Rand, rechts Night mit dem Satz; ein ganzer Bildschirm.
V.append(('Halb und halb', lambda n: voll(n, '<div class="sv02__g" data-gruppe>%s</div><div class="sv02__t dunkel tapete"><div>%s%s</div></div>' % (P69('sv02__b', '50% 60%'), kap(QUELLE), zeilen()))))

# 03 Triptychon: der Satz oben, darunter drei hohe Bilder bis an die Ränder, die als Welle heraufkommen.
V.append(('Triptychon', lambda n: sek(n, '<div class="in sv03__k">%s%s</div><div class="sv03__r" data-gruppe>%s%s%s</div>' % (kap(QUELLE), zeilen('sv03__z'), P89('sv03__b'), P136('sv03__b'), P132('sv03__b')))))

# 04 Vorhang: zwei dunkle Flächen gehen von der Mitte auseinander und geben Bild und Satz frei.
V.append(('Vorhang', lambda n: sek(n, '<div class="sv04__w" data-gruppe><i class="sv04__pl"></i><i class="sv04__pr"></i><div class="in sv04__in">%s<blockquote class="sv04__q">%s%s</blockquote></div></div>' % (P136('sv04__b'), kap(QUELLE), zeilen()))))

# 05 Das grosse Zeichen: ein riesiges Anführungszeichen in Berry, daneben der Satz.
V.append(('Das grosse Zeichen', lambda n: sek(n, '<div class="in sv05__in"><span class="sv05__a" data-t>«</span><blockquote class="sv05__q"><p class="st__z svz sv05__z"><span class="z"><span>Fachlich kompetent,</span></span><span class="z"><span>unterstützt unaufdringlich,</span></span><span class="z"><span><em>natürliche Freundlichkeit.»</em></span></span></p>%s</blockquote></div>' % fuss())))

# 06 Die Zeile: der Satz als eine riesige Zeile, die langsam über die ganze Breite zieht.
def v06(n):
    satz = '<span class="sv06__s">%s %s <em>%s</em></span><i aria-hidden="true"></i>' % (e(Z1), e(Z2), e(Z3))
    return sek(n, '<div class="in sv06__k">%s</div><div class="sv06__z" data-laufband><div class="sv06__h">%s%s%s</div></div>' % (kap(QUELLE), satz, satz, satz))
V.append(('Die Zeile', v06))

# 07 Schachbrett: vier gleich grosse Felder bis an die Ränder, Bild, Papier, Berry, Bild; zwei echte Stimmen.
V.append(('Schachbrett', lambda n: voll(n, '<div class="sv07__g" data-gruppe>%s<div class="sv07__f sv07__f--p">%s%s</div><div class="sv07__f sv07__f--b">%s<p class="sv07__s">«%s»</p></div>%s</div>' % (
    P69('sv07__b'), kap(STIMMEN[2][0] + ' · Mai 2026'), zeilen('sv07__z'), kap(Q2[0]), e(Q2[1]), P132('sv07__b')))))

# 08 Das Licht geht an: das Bild steht erst im Dunkeln, dann hebt sich der Schleier, während der Satz kommt.
V.append(('Das Licht geht an', lambda n: sek(n, '<div class="in sv08__in" data-gruppe><div class="sv08__b">%s<i class="sv08__v"></i></div><blockquote class="sv08__q">%s%s</blockquote></div>' % (P132('sv08__f'), kap(QUELLE), zeilen()), 'dunkel tapete')))

# 09 Verschränkt: zwei Bilder greifen übereinander, zwei Stimmen sitzen in den freien Ecken.
V.append(('Verschränkt', lambda n: sek(n, '<div class="in"><div class="sv09__c" data-gruppe>%s<blockquote class="sv09__q sv09__q1">%s%s</blockquote>%s<blockquote class="sv09__q sv09__q2">%s<p class="sv09__s">«%s»</p></blockquote></div></div>' % (
    P136('sv09__1'), kap(QUELLE), zeilen('sv09__z'), P132('sv09__2'), kap(Q2[0]), e(Q2[1])))))

# 10 Verstreut: der Satz mittig und gross, kleine Bilder schweben lose an den Rändern.
V.append(('Verstreut', lambda n: sek(n, '<div class="in sv10__in"><div class="sv10__f" data-gruppe>%s%s%s</div><blockquote class="sv10__q">%s%s</blockquote></div>' % (
    P89('sv10__a'), P132('sv10__b2'), P140('sv10__c'), kap(QUELLE), zeilen('sv10__z')))))

# 11 Die Säule: ein hohes Bild in der Mitte, der Satz läuft links hinein und rechts wieder heraus.
V.append(('Die Säule', lambda n: sek(n, '<div class="in sv11__in" data-gruppe><blockquote class="sv11__l">%s<p class="st__z svz sv11__z"><span class="z"><span>%s</span></span><span class="z"><span>%s</span></span></p></blockquote>%s<blockquote class="sv11__r">%s<p class="sv11__s" data-t>«%s»</p>%s</blockquote></div>' % (
    kap(QUELLE), e(Z1), e(Z2), P69('sv11__b'), zeile1(Z3, 'sv11__z', True), e(Q2[1]), kap(Q2[0])))))

# 12 Streifen: zwei Bildstreifen über die ganze Breite, dazwischen das Band in Berry mit dem Satz.
V.append(('Streifen', lambda n: voll(n, '<div class="sv12__g" data-gruppe>%s<div class="sv12__m">%s%s</div>%s</div>' % (P140('sv12__s1', '50% 18%'), kap(QUELLE), zeilen('sv12__z'), P132('sv12__s2')))))

# 13 Das Blatt: ein breites helles Blatt auf Night, darauf Bild und Satz; schwebt als Ganzes herauf.
V.append(('Das Blatt', lambda n: sek(n, '<div class="in"><div class="sv13__w" data-gruppe><div class="sv13__bl">%s<blockquote class="sv13__q">%s%s%s</blockquote></div></div></div>' % (P136('sv13__b'), SIEGEL, kap(QUELLE), zeilen()), 'dunkel tapete')))

# 14 Treppe: die drei Zeilen steigen von links nach rechts über die Breite, in den Stufen sitzen zwei Bilder.
V.append(('Treppe', lambda n: sek(n, '<div class="in sv14__in" data-gruppe><div class="sv14__r1">%s%s</div><div class="sv14__r2">%s</div><div class="sv14__r3">%s<div>%s%s</div></div></div>' % (
    zeile1(Z1, 'sv14__z'), P132('sv14__b'), zeile1(Z2, 'sv14__z'), P89('sv14__b'), zeile1(Z3, 'sv14__z', True), fuss()))))

# 15 Das Bild zuerst: ein einziges Foto, riesig über die Inhaltsbreite, der Satz steht darunter wie eine Bildzeile.
V.append(('Das Bild zuerst', lambda n: sek(n, '<div class="in sv15__in"><div data-gruppe>%s</div><blockquote class="sv15__q">%s%s</blockquote></div>' % (P136('sv15__b', '50% 32%'), zeilen('sv15__z'), fuss()))))

# ---------------------------------------------------------------- Seiten
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="stimme.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="stimme.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
