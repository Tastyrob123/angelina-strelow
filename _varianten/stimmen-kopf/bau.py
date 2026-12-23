#!/usr/bin/env python3
"""Angelina Strelow · Unterseite Stimmen · Seitenkopf: 15 Fassungen (05.11.2026).
In der Sprache der Seite (Regel nach Runde «Stimme»): nur Bausteine, die Startseite und Unterseiten tragen (Bildwand, Seitenkopf,
Karte über dem Foto, Platte in Berry, Bildgruppe, Night mit Tapete, Infozeile, Kacheln, Fenster), runde Bildecken mit Schatten,
keine Rahmen um Bilder, Bewegung nach der Uhr beim Hereinkommen. Titel gross (~100 px am Rechner). Fotos nur solche, die auf der
Stimmen-Seite sonst nicht stehen. Zitate wörtlich aus Angelinas Feedback-Highlights, gekürzt nur mit «…».
Wechsel mit ← →.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('kopf.css', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="at sk"')
Z = basis.index('</section>', A) + len('</section>')

T1, T2 = 'Was Gastgeber', 'über ihren Abend sagen.'
SATZ = 'Wörtlich aus Nachrichten, die Angelina nach ihren Einsätzen bekommen hat.'
PRIVAT = ('Privater Abend', 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.')
KURZ = [('Privater Abend', 'Fachlich kompetent, unterstützt unaufdringlich …'), ('Eröffnung', 'Mit Liebe zum Detail denkt sie einfach an alles.'),
        ('Hochzeit', '… stets aufmerksam, aber nie aufdringlich …'), ('Event', '… ich war selten so entspannt vor dem Event!'),
        ('Gast', 'Unfassbarer Profi.')]


def img(b, alt, lage='50% 40%'): return B.img(b, alt, lage, True)
def bi(b, alt, kl, lage='50% 40%', k=0): return '<figure class="bi %s" style="--k:%d">%s</figure>' % (kl, k, img(b, alt, lage))
SG = B.sv('siegel', 'ak__sg')
KAP = B.kap('Stimmen')
TITEL = B.titel(T1, T2, 'h1', 'ak__t')
S = '<p class="ak__s">%s</p>' % e(SATZ)
KN = lambda kl='': '<div class="knr">%s</div>' % B.kn('Abend anfragen', 'index.html#anfrage', kl)
TEXT = SG + KAP + TITEL + S
def sek(n, inner, extra=''): return '<section class="at kv kv%02d %s" aria-label="Seitenkopf">%s</section>' % (n, extra, inner)

P158 = lambda kl, k=0, lage='50% 22%': bi('p158.jpg', 'Angelina im Raum, Schwarzweiss', kl, lage, k)
KERZE = lambda kl, k=0, lage='50% 40%': bi('kerze.jpg', 'Angelina zündet die Kerzen an', kl, lage, k)
EIN = lambda kl, k=0, lage='50% 30%': bi('einschenken.jpg', 'Sekt ins Glas, weisser Handschuh', kl, lage, k)
HINT = lambda kl, k=0, lage='50% 30%': bi('hintergrund.jpg', 'Angelina öffnet eine Flasche', kl, lage, k)
P140 = lambda kl, k=0, lage='50% 35%': bi('p140.jpg', 'Angelina bei den Gästen am Tisch', kl, lage, k)
GANG = lambda kl, k=0, lage='50% 30%': bi('gang.jpg', 'Angelina trägt die Teller hinein, Schwarzweiss', kl + ' sw', lage, k)
TAFEL = lambda kl, k=0, lage='50% 55%': bi('tafel.jpg', 'Die gedeckte Tafel', kl, lage, k)

V = []
# 01 Bildwand wie der Auftakt der Startseite: Titel mittig, vier Bilder steigen nacheinander herauf, die helle Pille trägt eine Stimme.
V.append(('Bildwand mit Stimme', lambda n: sek(n, '''<div class="ak">%s</div><div class="aw">%s%s%s%s</div>
<p class="al kv01__p"><span class="kv01__z">«%s»</span><span class="kw">%s</span></p>''' % (
    TEXT, img('p158.jpg', 'Angelina im Raum', '50% 22%'), img('kerze.jpg', 'Angelina zündet die Kerzen an', '50% 40%'),
    img('einschenken.jpg', 'Sekt ins Glas', '50% 30%'), img('hintergrund.jpg', 'Angelina öffnet eine Flasche', '50% 30%'), e(PRIVAT[1]), e(PRIVAT[0])))))

# 02 Night: Titel in Weiss und Sand auf der dunklen Tapete, das Foto rechts mit runden Ecken, es zieht sich langsam heran.
V.append(('Auf Night', lambda n: sek(n, '''<div class="kv__t">%s<p class="kv02__z">«Unfassbarer Profi.»<span class="kw">Gast</span></p></div><div class="kv02__b">%s</div>''' % (
    TEXT, P158('kv02__f')), 'dunkel kv--dunkel')))

# 03 Karte über dem Foto (wie «Du bleibst Gastgeber»): grosses Foto rechts, die helle Karte schwebt links darüber.
V.append(('Karte über dem Foto', lambda n: sek(n, '''%s<div class="kv03__k">%s%s</div>''' % (P140('kv03__b'), TEXT, KN()))))

# 04 Platte in Berry: vier Bilder um die helle Mitte, die Bilder steigen in ihren Feldern herauf.
V.append(('Platte in Berry', lambda n: sek(n, '''<div class="kv04__p">%s%s<div class="kv04__k">%s</div>%s%s</div>''' % (
    P158('kv04__1', 0), KERZE('kv04__2', 2), TEXT, EIN('kv04__3', 1), P140('kv04__4', 3)))))

# 05 Seitenkopf mit Infozeile: Titel links, Foto rechts, darunter läuft das Berry-Band mit den Stimmen.
def v05(n):
    zug = ''.join('<span class="kv05__s">«%s»</span><span>%s</span><i aria-hidden="true"></i>' % (e(z), e(a)) for a, z in KURZ)
    return sek(n, '''<div class="kv05__o"><div class="kv__t">%s</div><div class="kv05__b">%s</div></div>
<div class="iz kv05__iz" data-laufband><div class="iz__z"><div class="iz__h">%s</div><div class="iz__h" aria-hidden="true">%s</div></div></div>''' % (
        TEXT, GANG('kv05__f'), zug, zug))
V.append(('Mit Laufzeile der Stimmen', v05))

# 06 Bildgruppe rechts (wie «Für welche Abende»): drei Bilder übereinander, sie schweben nacheinander herauf.
V.append(('Bildgruppe', lambda n: sek(n, '''<div class="kv__t">%s</div><div class="kv06__g">%s%s%s</div>''' % (
    TEXT, P158('kv06__a', 0), KERZE('kv06__b', 1), EIN('kv06__c sw', 2)))))

# 07 Drei Hochformate Wand an Wand bis zum Rand, die Bilder steigen herauf wie Wein ins Glas.
V.append(('Drei Hochformate', lambda n: sek(n, '''<div class="kv__t">%s</div><div class="kv07__w">%s%s%s</div>''' % (
    TEXT, '<div style="--k:0">%s</div>' % img('hintergrund.jpg', 'Angelina öffnet eine Flasche', '50% 30%'),
    '<div style="--k:1">%s</div>' % img('p158.jpg', 'Angelina im Raum', '55% 22%'),
    '<div style="--k:2">%s</div>' % img('p140.jpg', 'Angelina bei den Gästen', '50% 35%')))))

# 08 Titel zwischen zwei Bildern: links kommt ein Bild von unten, rechts eins von oben.
V.append(('Zwischen zwei Bildern', lambda n: sek(n, '''%s<div class="kv08__m">%s</div>%s''' % (GANG('kv08__l'), TEXT, EIN('kv08__r')))))

# 09 Bildband oben, Titel gross darunter: fünf Bilder zoomen der Reihe nach heran.
V.append(('Bildband oben', lambda n: sek(n, '''<div class="kv09__band">%s%s%s%s%s</div><div class="kv09__u"><div>%s%s</div><div>%s%s%s</div></div>''' % (
    TAFEL('', 0), P158('', 1), KERZE('', 2), EIN('', 3), P140('', 4), KAP, TITEL, SG, S, KN()))))

# 10 Gespiegelt: Foto links läuft zum Rand aus, Titel rechts, eine Stimme schwebt auf die Bildkante.
V.append(('Gespiegelt mit Stimme', lambda n: sek(n, '''<div class="kv10__b">%s</div><div class="kv__t">%s</div><blockquote class="kv10__k">%s<p>«Unfassbarer Profi.»</p></blockquote>''' % (
    img('hintergrund.jpg', 'Angelina öffnet eine Flasche', '50% 28%'), TEXT, B.kap('Gast')))))

# 11 Nur Schrift auf Night: grosses Siegel, Titel mittig aus dem Schlitz, eine Stimme in Sand.
V.append(('Nur Schrift auf Night', lambda n: sek(n, '''<div class="kv11__m">%s<p class="kv11__z">«Mit Liebe zum Detail denkt sie einfach an alles.»<span class="kw">Eröffnung</span></p></div>''' % TEXT,
    'dunkel kv--dunkel')))

# 12 Kacheln: Titel oben, vier Bilder mit je einer Stimme darunter, sie steigen nacheinander herauf.
def v12(n):
    k = ''.join('<article class="kv12__k" style="--k:%d">%s<p>«%s»</p><span class="kw">%s</span></article>' % (i, f('kv12__b'), e(z), e(a))
                for i, (f, (a, z)) in enumerate(zip((KERZE, EIN, HINT, P140), (KURZ[0], KURZ[1], KURZ[3], KURZ[4]))))
    return sek(n, '''<div class="kv12__o"><div>%s%s%s</div>%s</div><div class="kv12__ka">%s</div>''' % (SG, KAP, TITEL, S, k))
V.append(('Kacheln mit Stimmen', v12))

# 13 Halbe Platte in Berry: links die Berry-Fläche mit dem Titel in Weiss und Sand, rechts das Foto.
V.append(('Halbe Platte in Berry', lambda n: sek(n, '''<div class="kv13__p"><div class="kv__t">%s</div></div><div class="kv13__b">%s</div>''' % (TEXT, EIN('kv13__f')))))

# 14 Titel quer über die ganze Breite: oben Siegel, Satz und Foto, unten der Titel gross aus dem Schlitz.
V.append(('Titel über die ganze Breite', lambda n: sek(n, '''<div class="kv14__o"><div>%s%s%s%s</div>%s</div>%s''' % (
    SG, KAP, S, KN(), P158('kv14__b', 0, '50% 18%'), TITEL))))

# 15 Fenster: Titel oben, darunter das Fenster auf die gedeckte Tafel, die Seite zieht darüber.
V.append(('Fenster auf die Tafel', lambda n: sek(n, '''<div class="kv15__o"><div>%s%s%s</div><div>%s%s</div></div><div class="kv15__f"><div class="kv15__fb">%s</div></div>''' % (
    SG, KAP, TITEL, S, KN(), img('tafel.jpg', 'Die gedeckte Tafel', '50% 50%')))))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./|data:)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[Z:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="kopf.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
print(len(V), 'Fassungen →', HIER)
