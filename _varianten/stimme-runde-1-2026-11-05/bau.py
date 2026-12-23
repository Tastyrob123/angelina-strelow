#!/usr/bin/env python3
"""Angelina Strelow · Startseite · Abschnitt «Stimme»: 15 Fassungen (05.11.2026).
Robert: «Gib mir 15 alternative Visualisierungsmöglichkeiten für den Abschnitt.»
Jede Fassung ist ein eigener Gegenstand mit eigener Bewegung (nach der Uhr beim Hereinkommen, nie ans Scrollen gekoppelt),
nur echte Sätze der Gastgeber (stimmen.html, Instagram 09.05.2026), nur Fotos, die auf der Startseite sonst nicht stehen
(p69 = heutiges Bild, p132 Glas im Kerzenlicht, p89 Schwarzweiss). Wechsel mit ← →, man bleibt beim Abschnitt.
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


def fuss(kl='svf'): return '<footer class="%s">%s</footer>' % (kl, kap(QUELLE))
def sek(n, inner, grund='hell tap-h', extra=''): return '<section class="ab %s sv sv%02d %s" id="stimme">%s</section>' % (grund, n, extra, inner)


SIEGEL = '<svg class="sv__sg" aria-hidden="true"><use href="#siegel"/></svg>'
V = []

# 01 Nachgeschenkt: das Foto steigt in seinem stehenden Rahmen von unten herauf wie Wein ins Glas und hält knapp unter dem Rand (Charakterblatt 7).
V.append(('Nachgeschenkt', lambda n: sek(n, f'''<div class="in sv01__in" data-gruppe>
  <div class="sv01__r"><div class="sv01__g">{img('p69.jpg', 'Angelina am Fenster', '50% 30%')}</div></div>
  <blockquote class="sv01__q">{kap(QUELLE)}{zeilen()}</blockquote></div>''')))

# 02 Typoplakat: alle fünf Stimmen als ein Plakat aus Schrift, kurze Sätze gross, lange klein, auf Night.
def v02(n):
    reihe = [2, 3, 1, 4, 0]  # kurz → lang
    bl = ''.join(f'<p class="sv02__s sv02__{j}" data-t><span>«{e(STIMMEN[i][1])}»</span><small>{kw(STIMMEN[i][0])}</small></p>' for j, i in enumerate(reihe))
    return sek(n, f'<div class="in sv02__in">{kap("Stimmen · wörtlich aus Nachrichten nach dem Abend", "sv02__k")}{bl}</div>', 'dunkel tapete')
V.append(('Typoplakat', v02))

# 03 Flankiert: der Satz in der Mitte, zwei Bilder laufen links und rechts an den Rand und kommen von den Seiten herein.
V.append(('Flankiert', lambda n: sek(n, f'''<div class="sv03__in" data-gruppe>
  {bild('p89.jpg', 'Angelina im Sessel, Schwarzweiss', 'sv03__l sw', '50% 50%')}
  <blockquote class="sv03__q">{kap(QUELLE)}{zeilen('sv03__z')}</blockquote>
  {bild('p132.jpg', 'Ein Glas im Kerzenlicht', 'sv03__r', '50% 50%')}</div>''')))

# 04 Drei Worte: die drei Teile des Satzes als drei Säulen zwischen feinen Linien, jede für sich gross.
V.append(('Drei Worte', lambda n: sek(n, f'''<div class="in">{kap(QUELLE, "sv04__k")}
  <div class="sv04__s" data-gruppe><p class="sv04__w">«Fachlich kompetent,</p><p class="sv04__w">unterstützt unaufdringlich,</p><p class="sv04__w"><em>natürliche Freundlichkeit.»</em></p></div></div>''')))

# 05 Zehn von zehn: die Zahl aus derselben Nachricht gross, zehn Rauten aus der Fliege gehen nacheinander an, daneben der Satz.
V.append(('Zehn von zehn', lambda n: sek(n, f'''<div class="in sv05__in">
  <div class="sv05__z"><p class="sv05__n" data-t>10</p><div class="sv05__r" data-gruppe>{''.join('<i></i>' for _ in range(10))}</div><p class="sv05__u" data-t>{kw('«Top Leistung mit 10 Sternen» · Instagram · 9. Mai 2026')}</p></div>
  <blockquote class="sv05__q">{zeilen()}{fuss()}</blockquote></div>''')))

# 06 Fünf Abende: das Bild bleibt stehen, die fünf Stimmen ziehen rechts daran vorbei.
def v06(n):
    li = ''.join(f'<article class="sv06__a" data-t>{kap(a)}<p class="sv06__s">«{e(z)}»</p></article>' for a, z in STIMMEN)
    return sek(n, f'<div class="in sv06__in"><div class="sv06__b" data-gruppe>{bild("p69.jpg", "Angelina am Fenster", "sv06__f", "50% 30%")}</div><div class="sv06__l">{li}</div></div>')
V.append(('Fünf Abende', v06))

# 07 Das Band: die fünf Stimmen als Blätter in einem Band zum seitwärts Blättern (nativ, mit Einrasten), zwei runde Knäufe am Kopf.
def v07(n):
    ka = ''.join(f'<article class="sv07__k">{SIEGEL}{kap(a)}<p class="sv07__s">«{e(z)}»</p></article>' for a, z in STIMMEN)
    return sek(n, f'''<div class="in sv07__kopf">{kap("Was Gastgeber nach ihrem Abend schreiben")}<div class="sv07__kn"><button class="sv07__b" type="button" data-band-l aria-label="Zurück"><svg viewBox="0 0 16 16"><path d="M13 8H3M7 4 3 8l4 4"/></svg></button><button class="sv07__b" type="button" data-band-r aria-label="Weiter"><svg viewBox="0 0 16 16"><path d="M3 8h10M9 4l4 4-4 4"/></svg></button></div></div>
<div class="sv07__band" data-band data-gruppe>{ka}</div>''')
V.append(('Das Band', v07))

# 08 Der Stapel: fünf Blätter übereinander, das oberste liest man; Antippen legt es nach hinten.
def v08(n):
    ka = ''.join(f'<article class="sv08__k">{kap(a)}<p class="sv08__s">«{e(z)}»</p></article>' for a, z in reversed(STIMMEN))
    return sek(n, f'<div class="in sv08__in"><div data-gruppe><div class="sv08__s2" data-stapel>{ka}</div></div><p class="sv08__h">{kw("Antippen für die nächste Stimme")}</p></div>')
V.append(('Der Stapel', v08))

# 09 Im Kreis: der Satz läuft als Ring um das runde Bild und dreht sich langsam.
V.append(('Im Kreis', lambda n: sek(n, f'''<div class="in sv09__in" data-gruppe>
  <div class="sv09__rad"><div class="sv09__b bi">{img('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%')}</div>
    <svg class="sv09__ring" viewBox="0 0 800 800" aria-hidden="true"><defs><path id="sv09p" d="M400,400 m-352,0 a352,352 0 1,1 704,0 a352,352 0 1,1 -704,0"/></defs>
    <text textLength="2211" lengthAdjust="spacing"><textPath href="#sv09p">{e(Z1)} {e(Z2)} {e(Z3)}   ·   {e(QUELLE)}   ·   </textPath></text></svg></div>
  <blockquote class="sv09__q"><p class="sv09__t" data-t>«Fachlich kompetent, unterstützt unaufdringlich, <em>natürliche Freundlichkeit.»</em></p>{fuss()}</blockquote></div>''')))

# 10 Bilder im Satz: der Satz riesig, kleine Bilder sitzen mitten zwischen den Wörtern.
V.append(('Bilder im Satz', lambda n: sek(n, f'''<div class="in">
  <p class="st__z sv10__z"><span class="z"><span>{e(Z1)} <i class="sv10__b">{img('p69.jpg', 'Angelina am Fenster', '50% 30%')}</i> {e(Z2)}</span></span><span class="z"><span><i class="sv10__b">{img('p132.jpg', 'Ein Glas im Kerzenlicht')}</i> <em>{e(Z3)}</em> <i class="sv10__b sw">{img('p89.jpg', 'Angelina im Sessel, Schwarzweiss')}</i></span></span></p>
  {fuss()}</div>''')))

# 11 Gerahmt: der Satz mittig in ihrer doppelten Rahmenlinie; die Linien zeichnen sich beim Ankommen, darüber das Siegel.
V.append(('Gerahmt', lambda n: sek(n, f'''<div class="in"><div class="sv11__r" data-gruppe><i class="sv11__o"></i><i class="sv11__u"></i><i class="sv11__li"></i><i class="sv11__re"></i><i class="sv11__o sv11__i"></i><i class="sv11__u sv11__i"></i><i class="sv11__li sv11__i"></i><i class="sv11__re sv11__i"></i>
  <div class="sv11__k">{SIEGEL}{kap(QUELLE)}{zeilen('sv11__z')}</div></div></div>''')))

# 12 Fenster: das Glas im Kerzenlicht steht, die Seite zieht darüber, der Satz liegt im Licht.
V.append(('Fenster', lambda n: f'''<section class="fe sv sv12" id="stimme" aria-label="Stimme"><div class="fe__b">{img('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%')}</div>
  <div class="fe__t sv12__t"><div>{kap(QUELLE, 'sv12__k')}<p class="fe__s sv12__s"><span class="z"><span>{e(Z1)}</span></span><span class="z"><span>{e(Z2)}</span></span><span class="z"><span><em>{e(Z3)}</em></span></span></p></div></div></section>'''))

# 13 In Berry: ein Band in ihrer Fliegenfarbe über die ganze Breite, der Satz in Weiss und Sand.
V.append(('In Berry', lambda n: sek(n, f'<div class="in sv13__in">{SIEGEL}{kap(QUELLE)}{zeilen()}</div>', 'dunkel sv13')))

# 14 Wort für Wort: der Satz kommt Wort für Wort, wie jemand ihn ausspricht, auf Night.
def v14(n):
    woerter = f'{Z1} {Z2} {Z3}'.split(' ')
    ws = ''.join(f'<span class="sv14__w{" sv14__e" if k >= len(woerter) - 2 else ""}">{e(w)}</span> ' for k, w in enumerate(woerter))
    return sek(n, f'<div class="in sv14__in">{kap(QUELLE)}<p class="sv14__z" data-gruppe>{ws}</p></div>', 'dunkel tapete')
V.append(('Wort für Wort', v14))

# 15 Die Nachricht: die Stimme als das Blatt, auf dem sie ankam, leicht schräg auf dem dunklen Tisch; schwebt herauf.
V.append(('Die Nachricht', lambda n: sek(n, f'''<div class="in"><div class="sv15__in" data-gruppe><article class="sv15__bl">
  <header class="sv15__kopf">{kap('Nachricht nach dem Abend')}{kap('9. Mai 2026')}</header>
  <p class="sv15__s">«Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, <em>alles lief von alleine.</em>»</p>
  <p class="sv15__s2">«Top Leistung mit 10 Sternen.»</p>
  <footer class="sv15__f">{SIEGEL}{kap('Gastgeber · Köln und Umgebung')}</footer></article></div></div>''', 'dunkel tapete')))

# ---------------------------------------------------------------- Seiten
liste = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', f'<link rel="stylesheet" href="../varianten-nav.css?v={VER}"><link rel="stylesheet" href="stimme.css?v={VER}"></head>', 1)
    schild = f'<p class="vschild" aria-hidden="true"><b>{n:02d} / {len(V)}</b><span>{e(name)}</span><i>← →</i></p>'
    s = s.replace('</body>', schild + f'<script>window.VARIANTEN={NAMEN};window.VNR={n};window.VORD=""</script>'
                  f'<script src="../varianten-nav.js?v={VER}"></script><script src="stimme.js?v={VER}"></script></body>', 1)
    open(os.path.join(HIER, f'{n:02d}.html'), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
