#!/usr/bin/env python3
"""Angelina Strelow · Leistungen · «Was ich übernehme» · Fassungen gegen «zu mittig», 05.11.2026.
Robert: «Das ist mir alles zu mittig zentriert. In dem Abschnitt mit den Bildern und so.»
Gleiche Bilder, gleiche Sätze, gleiche Bausteine (runde Bilder mit Schatten, Siegel-Kopf, helle Karte) — nur anders gesetzt:
breiter, an den Rand, versetzt, Text nicht mehr in der Mitte. 0 = heutiger Stand.
python3 bau.py → 00.html … NN.html. Öffnen: 01.html. Pfeiltasten ← → blättern."""
import html, json, os, re
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(H, '..', '..'))
e = html.escape
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
SG = '<svg class="%s" viewBox="0 0 691 956" fill="currentColor" aria-hidden="true"><use href="#siegel"/></svg>'
PRE = '../../'
ID = 'uebernehme'

# Wortlaut unverändert aus leistungen.html
KAP = 'Was ich übernehme'
T1, T2 = 'Ob Empfang oder', 'die Details im Hintergrund.'
P = 'Ob Empfang deiner Gäste, Gästebetreuung, Koordination des Ablaufs oder die vielen kleinen Details im Hintergrund: Ich halte dir den Rücken frei, damit du dich auf das Wesentliche konzentrieren kannst, deine Gäste und den Moment selbst.'
L = [
    dict(b='empfang.jpg', n='Empfang deiner Gäste', s='Vom Sektempfang an.', l='50% 45%'),
    dict(b='p152.jpg', n='Gästebetreuung', s='Deine Gäste sind bestens versorgt.', l='50% 35%'),
    dict(b='hintergrund.jpg', n='Koordination des Ablaufs', s='Im Hintergrund halte ich die Abläufe zusammen.', l='45% 40%'),
    dict(b='tisch.jpg', n='Wein und Service am Tisch', s='Der Wein wird nachgeschenkt. Der nächste Gang kommt.', l='50% 40%'),
    dict(b='kerze.jpg', n='Die Details im Hintergrund', s='Mit Liebe zum Detail.', l='50% 40%'),
]


def img(b, alt, lage='50% 50%'):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s">' % (b, e(alt), w, h, lage)


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t=KAP): return '<p class="kap">%s</p>' % kw(t)
def titel(): return '<h2 class="t2"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></h2>' % (e(T1), e(T2))
def lt2(): return '<p class="lt2" data-t>%s</p>' % e(P)
def ko(): return '<header class="ko">%s%s%s%s</header>' % (SG % 'ko__sg', kap(), titel(), lt2())
def hk(): return '<header class="hk"><div>%s%s%s</div><div>%s</div></header>' % (SG % 'hk__sg', kap(), titel(), lt2())
def bi(x, sw): return '<figure class="bi%s">%s</figure>' % (' sw' if sw else '', img(x['b'], x['n'], x['l']))
def tx(x): return '<div class="tx">%s<h3>%s</h3><p>%s</p></div>' % (kap(), e(x['n']), e(x['s']))
def zeile(i, x, st=''): return '<div class="lz"%s data-gruppe>%s%s</div>' % (st, bi(x, i == 1), tx(x))
def zeilen(st=lambda i: ''): return ''.join(zeile(i, x, st(i)) for i, x in enumerate(L))
def sek(kl, inner): return '<section class="ab hell tap-h lm %s" id="%s">%s</section>' % (kl, ID, inner)


GRUND = '''
/* gemeinsame Teile der Fassungen */
.lm{--aus:calc(max(0px,(100vw - var(--max)) / 2) + var(--rand))}
.lm .w{display:grid;gap:clamp(56px,6vw,110px)}
.lm .lz{display:grid;align-items:center}
.lm .bi img{height:100%}
.lm .tx h3{font-family:var(--serif);font-weight:400;font-size:clamp(2rem,3.2vw,3.3rem);line-height:1.05;margin-top:14px}
.lm .tx p{margin-top:14px;font-size:clamp(1rem,1.15vw,1.12rem);color:color-mix(in srgb,var(--tinte) 78%,transparent);max-width:36ch}
.lm .hk{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(30px,5vw,90px);align-items:end;margin-bottom:clamp(60px,6vw,100px)}
.lm .hk__sg{display:block;width:clamp(44px,3.6vw,56px);height:auto;color:var(--berry);margin-bottom:20px}
.lm .hk .t2{font-size:clamp(2.8rem,4.4vw,4.6rem)}
.lm .hk .lt2{margin-top:0}
@media (max-width:900px){
  .lm .hk{grid-template-columns:1fr}
  .lm .lz,.lm .lz:nth-child(even){grid-template-columns:1fr!important;gap:22px}
  .lm .lz>.bi,.lm .lz:nth-child(even)>.bi{order:0!important;grid-column:auto!important;grid-row:auto!important;margin:0!important;border-radius:var(--r)!important;aspect-ratio:4/3!important}
  .lm .lz>.tx,.lm .lz:nth-child(even)>.tx{grid-column:auto!important;grid-row:auto!important;padding:0!important}
}'''

F = {}

F[1] = ('Bilder bis an den Rand', '''
.lm1 .lz{grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:clamp(40px,6vw,110px)}
.lm1 .lz>.bi{aspect-ratio:16/10;margin-left:calc(-1 * var(--aus));border-radius:0 var(--r) var(--r) 0}
.lm1 .lz:nth-child(even){grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr)}
.lm1 .lz:nth-child(even)>.bi{order:2;margin-left:0;margin-right:calc(-1 * var(--aus));border-radius:var(--r) 0 0 var(--r)}''',
lambda: sek('lm1', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen())))

F[2] = ('Volle Breite, grössere Bilder', '''
.lm2 .lz{grid-template-columns:minmax(0,1.45fr) minmax(0,.55fr);gap:clamp(40px,5vw,90px)}
.lm2 .lz:nth-child(even){grid-template-columns:minmax(0,.55fr) minmax(0,1.45fr)}
.lm2 .lz:nth-child(even)>.bi{order:2}
.lm2 .lz>.bi{aspect-ratio:16/9}''',
lambda: sek('lm2', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen())))

F[3] = ('Treppe nach rechts', '''
.lm3 .w{gap:clamp(44px,4.6vw,80px)}
.lm3 .lz{grid-template-columns:calc(var(--s) * 1%) minmax(0,42%) minmax(0,1fr)}
.lm3 .lz>.bi{grid-column:2;aspect-ratio:16/10}
.lm3 .lz>.tx{grid-column:3;padding-left:clamp(28px,3.4vw,56px)}''',
lambda: sek('lm3', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen(lambda i: ' style="--s:%d"' % (i * 6)))))

F[4] = ('Text an der Unterkante', '''
.lm4 .lz{grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(40px,5vw,90px);align-items:end}
.lm4 .lz:nth-child(even){grid-template-columns:minmax(0,.75fr) minmax(0,1.25fr)}
.lm4 .lz:nth-child(even)>.bi{order:2}
.lm4 .lz>.bi{aspect-ratio:3/2}''',
lambda: sek('lm4', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen())))

F[5] = ('Helle Karte über der Bildkante', '''
.lm5 .lz{grid-template-columns:repeat(12,minmax(0,1fr))}
.lm5 .lz>.bi{grid-column:1/9;grid-row:1;aspect-ratio:16/10}
.lm5 .lz>.tx{grid-column:8/13;grid-row:1;position:relative;z-index:2;padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.lm5 .lz:nth-child(even)>.bi{grid-column:5/13}
.lm5 .lz:nth-child(even)>.tx{grid-column:1/6}
@media (max-width:900px){.lm5 .lz>.tx,.lm5 .lz:nth-child(even)>.tx{padding:28px!important;margin:-60px 14px 0!important}}''',
lambda: sek('lm5', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen())))

F[6] = ('Kopf links, Bilder immer links', '''
.lm6 .lz{grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(40px,6vw,110px)}
.lm6 .lz>.bi{aspect-ratio:16/10}''',
lambda: sek('lm6', '<div class="in">%s<div class="w">%s</div></div>' % (hk(), zeilen())))

F[7] = ('Kopf bleibt stehen, Bilder laufen rechts', '''
.lm7 .sp{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(40px,6vw,110px);align-items:start}
.lm7 .sp__k{position:sticky;top:clamp(110px,16vh,170px)}
.lm7 .sp__k .hk__sg{display:block;width:clamp(44px,3.6vw,56px);height:auto;color:var(--berry);margin-bottom:20px}
.lm7 .sp__k .t2{font-size:clamp(2.6rem,3.9vw,4.1rem)}
.lm7 .w{gap:clamp(60px,6vw,100px)}
.lm7 .lz{grid-template-columns:1fr;gap:22px}
.lm7 .lz>.bi{aspect-ratio:16/10}
.lm7 .tx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:clamp(24px,3vw,48px);align-items:end}
.lm7 .tx .kap{grid-column:1/3}
.lm7 .tx p{margin-top:0;padding-bottom:6px}
@media (max-width:900px){.lm7 .sp{grid-template-columns:1fr}.lm7 .sp__k{position:static}.lm7 .tx{grid-template-columns:1fr}.lm7 .tx p{margin-top:14px}}''',
lambda: sek('lm7', '<div class="in"><div class="sp"><div class="sp__k">%s%s%s%s</div><div class="w">%s</div></div></div>' % (
    SG % 'hk__sg', kap(), titel(), lt2(), zeilen())))

F[8] = ('Breitbild am Rand, Satz darunter', '''
.lm8 .w{gap:clamp(70px,7vw,120px)}
.lm8 .lz{grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(20px,2.4vw,40px);row-gap:clamp(22px,2.2vw,34px);align-items:start}
.lm8 .lz>.bi{grid-column:1/10;aspect-ratio:2/1;margin-left:calc(-1 * var(--aus));border-radius:0 var(--r) var(--r) 0}
.lm8 .lz>.tx{grid-column:1/10;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:clamp(24px,3vw,48px);align-items:end}
.lm8 .lz:nth-child(even)>.bi{grid-column:4/13;margin-left:0;margin-right:calc(-1 * var(--aus));border-radius:var(--r) 0 0 var(--r)}
.lm8 .lz:nth-child(even)>.tx{grid-column:4/13}
.lm8 .lz:nth-child(2) img{object-position:50% 18%!important}
.lm8 .lz:nth-child(3) img{object-position:45% 22%!important}
.lm8 .tx .kap{grid-column:1/3}
.lm8 .tx p{margin-top:0;padding-bottom:6px}
@media (max-width:900px){.lm8 .tx{grid-template-columns:1fr}.lm8 .tx p{margin-top:14px}}''',
lambda: sek('lm8', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), zeilen())))

F[9] = ('Zwei Spalten, versetzt', '''
.lm9 .sp2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,4vw,70px);align-items:start}
.lm9 .sp2>div{display:grid;gap:clamp(56px,5.4vw,90px)}
.lm9 .sp2>div:last-child{padding-top:clamp(140px,17vw,260px)}
.lm9 .lz{grid-template-columns:1fr;gap:20px}
.lm9 .lz>.bi{aspect-ratio:6/5}
@media (max-width:900px){.lm9 .sp2{grid-template-columns:1fr}.lm9 .sp2>div:last-child{padding-top:0}}''',
lambda: sek('lm9', '<div class="in">%s<div class="sp2"><div>%s</div><div>%s</div></div></div>' % (
    hk(), ''.join(zeile(i, L[i]) for i in (0, 2, 4)), ''.join(zeile(i, L[i]) for i in (1, 3)))))

F[10] = ('Gross und klein im Wechsel', '''
.lm10 .lz{grid-template-columns:repeat(12,minmax(0,1fr))}
.lm10 .lz>.bi{grid-column:1/9;grid-row:1;aspect-ratio:16/10}
.lm10 .lz>.tx{grid-column:9/13;grid-row:1;padding-left:clamp(28px,3.4vw,56px)}
.lm10 .lz:nth-child(even)>.bi{grid-column:8/13;aspect-ratio:1/1}
.lm10 .lz:nth-child(even)>.tx{grid-column:1/7;padding-left:0}''',
lambda: sek('lm10', '<div class="in">%s<div class="w">%s</div></div>' % (hk(), zeilen())))


# ------------------------------------------------------------------ Bau
src = open(os.path.join(W, 'leistungen.html'), encoding='utf-8').read()
m = re.search(r'<section class="ab hell tap-h"><div class="in">\n  <header class="ko">.*?Was ich übernehme.*?</section>\n', src, re.S)
assert m, 'Abschnitt «Was ich übernehme» nicht gefunden'
heute = m.group(0).rstrip('\n')


def pfade(s):
    """Alle relativen Pfade zwei Ordner hoch (Kopie liegt in website/_varianten/leistungen-mitte/)."""
    def r(mm):
        v = mm.group(2)
        if re.match(r'(https?:|mailto:|#|data:|/|tel:)', v): return mm.group(0)
        return '%s="%s%s"' % (mm.group(1), PRE, v)
    s = re.sub(r'\b(src|href|poster)="([^"]+)"', r, s)
    return s.replace("url(../marke/", "url(../../../marke/")


alle = [0] + sorted(F)
liste = [[n, 'Heute' if n == 0 else F[n][0]] for n in alle]
for nr in alle:
    if nr == 0:
        name, css, teil = 'Heute', '', heute.replace('<section class="ab hell tap-h">', '<section class="ab hell tap-h" id="%s">' % ID, 1)
    else:
        name, css, fn = F[nr]; teil = fn()
    s = src.replace(heute, teil)
    s = pfade(s)
    s = s.replace('<title>', '<title>%d · %s · ' % (nr, name), 1)
    s = s.replace('</head>', '<style>%s\n%s\n</style><link rel="stylesheet" href="../varianten-nav.css"></head>' % (GRUND, css), 1)
    nav = ('<p class="vschild"><b>%02d / %d</b><span>%s</span><i>← →</i></p><script>window.VARIANTEN=%s;window.VNR=%d;window.VORD="";'
           'if(!sessionStorage.getItem("vnav-stelle")&&!location.hash)sessionStorage.setItem("vnav-stelle",JSON.stringify({id:"%s",off:-90}));</script><script src="../varianten-nav.js"></script>') % (
        nr, len(F), e(name), json.dumps(liste, ensure_ascii=False), nr, ID)
    s = s.replace('</body>', nav + '</body>', 1)
    open(os.path.join(H, '%02d.html' % nr), 'w', encoding='utf-8').write(s)
print('gebaut:', len(alle), 'Fassungen')
