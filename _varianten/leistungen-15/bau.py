#!/usr/bin/env python3
"""Angelina Strelow · Leistungen · «Was ich übernehme» · 15 Fassungen, 05.11.2026.
Robert: «Gib mir 15 visuelle Alternativen für den Abschnitt.» Alle Fassungen bleiben in der Sprache der Seite
(runde Bilder mit Schatten, Siegel-Kopf, helle Karte, Bildwand mit Fuge, Collage, Laufband, Fenster) — nur neu gesetzt.
Jede Fassung ist eine Kopie der echten Leistungen-Seite, nur dieser Abschnitt ist getauscht. 0 = heutiger Stand.
python3 bau.py → 00.html … 15.html. Öffnen: 01.html#uebernehme. Pfeiltasten ← → blättern."""
import html, os, re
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


def img(b, alt, lage='50% 50%', extra=''):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s"%s>' % (b, e(alt), w, h, lage, extra)


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t=KAP): return '<p class="kap">%s</p>' % kw(t)
def kn(t='Abend anfragen', href='index.html#anfrage', kl=''): return '<a class="kn %s" href="%s"><span>%s</span><i>%s</i></a>' % (kl, href, kw(t), PF)
def titel(kl='t2'): return '<h2 class="%s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></h2>' % (kl, e(T1), e(T2))
def lt2(): return '<p class="lt2" data-t>%s</p>' % e(P)
def ko(): return '<header class="ko">%s%s%s%s</header>' % (SG % 'ko__sg', kap(), titel(), lt2())
def bi(x, kl='', sw=False, chip=False):
    c = '<figcaption class="lv-ch"><b>%s</b><span>%s</span></figcaption>' % (e(x['n']), e(x['s'])) if chip else ''
    return '<figure class="bi %s%s">%s%s</figure>' % (kl, ' sw' if sw else '', img(x['b'], x['n'], x['l']), c)
def karte(x, kl='', sw=False, bkl=''):
    return '<article class="lv-k %s">%s<h3>%s</h3><p>%s</p></article>' % (kl, bi(x, bkl, sw), e(x['n']), e(x['s']))
def sek(kl, inner, hell=True):
    return '<section class="ab %s lv %s" id="%s">%s</section>' % ('hell tap-h' if hell else 'dunkel tapete', kl, ID, inner)


GRUND = '''
/* gemeinsame Teile der Fassungen */
.lv .bi img{height:100%}
.js .lv .da .bi img,.js .lv .bi.da img{transform:none}
.lv-k{display:flex;flex-direction:column;align-items:center;text-align:center}
.lv-k .bi{width:100%;aspect-ratio:4/5}
.lv-k h3{margin-top:22px;font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,1.7vw,1.75rem);line-height:1.1}
.lv-k p{margin-top:8px;font-size:.95rem;color:color-mix(in srgb,var(--tinte) 74%,transparent);max-width:30ch}
.lv-ch{position:absolute;left:14px;right:auto;bottom:14px;z-index:2;max-width:calc(100% - 28px);padding:12px 16px 11px;border-radius:12px;background:color-mix(in srgb,var(--creme) 95%,transparent);color:var(--tinte);text-align:left}
.lv-ch b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem);line-height:1.15}
.lv-ch span{display:block;margin-top:4px;font-size:.8rem;line-height:1.4;color:color-mix(in srgb,var(--tinte) 72%,transparent)}
.lv-kopf .ko__sg{display:block;width:clamp(44px,3.6vw,56px);height:auto;color:var(--berry);margin-bottom:20px}
.lv-kopf .t2 em{display:block}
.lv-kopf .knr{margin-top:28px}
.lv-li{list-style:none;margin:clamp(26px,2.8vw,38px) 0 0;padding:0}
.lv-li li{display:flex;flex-direction:column;gap:4px;padding:16px 0;border-top:1px solid var(--linie-h)}
.lv-li li:last-child{border-bottom:1px solid var(--linie-h)}
.lv-li b{font-family:var(--serif);font-weight:400;font-size:clamp(1.25rem,1.6vw,1.6rem);line-height:1.15}
.lv-li span{font-size:.92rem;line-height:1.5;color:color-mix(in srgb,var(--tinte) 74%,transparent)}
'''

F = {}

# ------------------------------------------------------------------ 01 Fünf in einer Reihe
F[1] = ('Fünf in einer Reihe', '''
.lv01 .r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.4vw,22px)}
.lv01 .lv-k .bi{aspect-ratio:3/4.6}
@media (max-width:900px){.lv01 .r{grid-template-columns:1fr 1fr}.lv01 .r>:last-child{grid-column:1/3}}''',
lambda: sek('lv01', '<div class="in">%s<div class="r" data-gruppe>%s</div></div>' % (ko(), ''.join(karte(x) for x in L))))

# ------------------------------------------------------------------ 02 Bildwand mit Fuge
F[2] = ('Bildwand mit Fuge', '''
.lv02 .mw{grid-template-columns:1fr 1.25fr 1fr}
.lv02 .mw .bi{min-height:clamp(300px,27vw,430px)}
.lv02 .mw__t em{display:block;color:var(--berry)}
.lv02 .mw__k .lt2{max-width:40ch;margin-top:16px;font-size:.98rem}
.lv02 .mw__l li{align-items:center}''',
lambda: sek('lv02', '<div class="in"><div class="mw">%s%s<div class="mw__k">%s<p class="mw__kap">%s</p><h2 class="mw__t">%s<em>%s</em></h2>%s<ol class="mw__l">%s</ol></div>%s%s</div></div>' % (
    bi(L[0], 'mw__1'), bi(L[1], 'mw__2', sw=True), SG % 'mw__sg', kw(KAP), e(T1), e(T2), lt2(),
    ''.join('<li><b>%s</b><span>%s</span></li>' % (e(x['n']), e(x['s'])) for x in L), bi(L[3], 'mw__3'), bi(L[2], 'mw__4'))))

# ------------------------------------------------------------------ 03 Helle Karte in der Bildgruppe
F[3] = ('Helle Karte in der Bildgruppe', '''
.lv03 .g{display:grid;grid-template-columns:1fr 1.25fr 1.25fr 1fr;grid-template-rows:clamp(260px,22vw,340px) clamp(260px,22vw,340px);gap:clamp(12px,1.2vw,18px)}
.lv03 .g1{grid-column:1;grid-row:1/3}.lv03 .g2{grid-column:2;grid-row:2}.lv03 .g3{grid-column:3;grid-row:2}.lv03 .g4{grid-column:4;grid-row:1}.lv03 .g5{grid-column:4;grid-row:2}
.lv03 .k{grid-column:2/4;grid-row:1;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:clamp(24px,2.6vw,44px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.lv03 .k .t2{font-size:clamp(2.1rem,3.2vw,3.3rem);margin-top:10px}
.lv03 .k .t2 em{display:block}
.lv03 .k .lt2{margin-top:14px;font-size:.98rem;max-width:56ch}
.lv03 .k .ko__sg{width:40px;height:auto;color:var(--berry);margin-bottom:14px}
@media (max-width:900px){.lv03 .g{grid-template-columns:1fr 1fr;grid-template-rows:none;grid-auto-rows:62vw}.lv03 .k{grid-column:1/3;grid-row:auto}.lv03 .g1,.lv03 .g2,.lv03 .g3,.lv03 .g4,.lv03 .g5{grid-column:auto;grid-row:auto}.lv03 .g1{grid-column:1/3}}''',
lambda: sek('lv03', '<div class="in"><div class="g" data-gruppe>%s<div class="k">%s%s%s%s</div>%s%s%s%s</div></div>' % (
    bi(L[0], 'g1', chip=True), SG % 'ko__sg', kap(), titel(), lt2(), bi(L[1], 'g2', sw=True, chip=True), bi(L[2], 'g3', chip=True), bi(L[3], 'g4', chip=True), bi(L[4], 'g5', chip=True))))

# ------------------------------------------------------------------ 04 Das Laufband
F[4] = ('Das Laufband', '''
.lv04 .v9k{grid-template-columns:1.15fr .85fr}
.lv04 .v9k .t2{font-size:clamp(2.8rem,4.4vw,4.6rem)}
.lv04 .v9k .t2 em{display:block}''',
lambda: sek('av09 lv04', '<div class="in v9k"><div>%s%s</div><div>%s</div></div><div class="v9b" data-laufband><div class="v9t">%s</div></div><div class="in v9e"><p data-t>Ich halte dir <em>den Rücken frei.</em></p><div class="knr">%s</div></div>' % (
    kap(), titel(), lt2(),
    ''.join('<div>%s<b>%s</b><span>%s</span></div>' % (bi(x, sw=(i % 2 == 1)), e(x['n']), e(x['s'])) for i, x in enumerate(L * 2)), kn())))

# ------------------------------------------------------------------ 05 Bild und Satz im Wechsel
F[5] = ('Bild und Satz im Wechsel', '''
.lv05 .w{display:grid;gap:clamp(36px,4vw,64px);max-width:1080px;margin:0 auto}
.lv05 .z5{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(30px,5vw,90px);align-items:center}
.lv05 .z5:nth-child(even){grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}
.lv05 .z5:nth-child(even) .bi{order:2}
.lv05 .z5 .bi{aspect-ratio:16/10}
.lv05 .z5 h3{font-family:var(--serif);font-weight:400;font-size:clamp(2rem,3.2vw,3.3rem);line-height:1.05;margin-top:14px}
.lv05 .z5 p{margin-top:14px;font-size:clamp(1rem,1.15vw,1.12rem);color:color-mix(in srgb,var(--tinte) 78%,transparent);max-width:36ch}
@media (max-width:900px){.lv05 .z5,.lv05 .z5:nth-child(even){grid-template-columns:1fr}.lv05 .z5:nth-child(even) .bi{order:0}}''',
lambda: sek('lv05', '<div class="in">%s<div class="w">%s</div></div>' % (ko(), ''.join(
    '<div class="z5" data-gruppe>%s<div>%s<h3>%s</h3><p>%s</p></div></div>' % (bi(x, sw=(i == 1)), kap(KAP), e(x['n']), e(x['s'])) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 06 Grosses Foto mit Karte
F[6] = ('Grosses Foto mit Karte', '''
.lv06 .kb{padding:0;min-height:min(86vh,820px)}
.lv06 .kb__b{right:0;width:64%}
.lv06 .kb__k{margin-top:clamp(110px,14vh,180px)}
.lv06 .kb__k .t2 em{display:block}
.lv06 .kb__k .lt2{font-size:.98rem}
.lv06 .r{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(14px,1.6vw,24px);margin-top:clamp(70px,7vw,110px)}
@media (max-width:900px){.lv06 .kb{min-height:0;display:flex;flex-direction:column}.lv06 .kb__b{position:relative;width:100%;height:110vw;right:auto}.lv06 .kb__k{width:auto;margin:-60px 14px 0}.lv06 .r{grid-template-columns:1fr 1fr}}''',
lambda: sek('lv06', '<div class="in"><div class="kb">%s<div class="kb__k">%s%s%s</div></div><div class="r" data-gruppe>%s</div></div>' % (
    bi(L[0], 'kb__b', chip=True), kap(), titel(), lt2(), ''.join(karte(x, sw=(i == 1)) for i, x in enumerate(L[1:])))))

# ------------------------------------------------------------------ 07 Collage und Liste
F[7] = ('Collage und Liste', '''
.lv07 .an{align-items:center}
.lv07 .cl{height:min(64vw,760px)}
.lv07 .c1{left:0;top:0;width:54%;height:56%;z-index:1}
.lv07 .c2{right:2%;top:6%;width:38%;height:40%;z-index:2}
.lv07 .c3{left:6%;top:60%;width:36%;height:40%;z-index:2}
.lv07 .c4{left:46%;top:50%;width:30%;height:44%;z-index:3}
.lv07 .c5{right:0;top:58%;width:20%;height:30%;z-index:2}
@media (max-width:900px){.lv07 .an{grid-template-columns:1fr}.lv07 .cl{height:120vw}}''',
lambda: sek('lv07', '<div class="in an"><div class="cl" data-gruppe>%s</div><div class="lv-kopf">%s%s%s%s<ol class="lv-li" data-t>%s</ol><div class="knr">%s</div></div></div>' % (
    bi(L[0], 'c1') + bi(L[1], 'c2', sw=True) + bi(L[2], 'c3') + bi(L[3], 'c4') + bi(L[4], 'c5'), SG % 'ko__sg', kap(), titel(), lt2(),
    ''.join('<li><b>%s</b><span>%s</span></li>' % (e(x['n']), e(x['s'])) for x in L), kn())))

# ------------------------------------------------------------------ 08 Grosse Kachel und vier
F[8] = ('Grosse Kachel und vier', '''
.lv08 .g{display:grid;grid-template-columns:1.25fr 1fr 1fr;grid-template-rows:clamp(280px,24vw,380px) clamp(280px,24vw,380px);gap:clamp(12px,1.3vw,20px)}
.lv08 .g .bi:first-child{grid-row:1/3}
@media (max-width:900px){.lv08 .g{grid-template-columns:1fr 1fr;grid-template-rows:none;grid-auto-rows:62vw}.lv08 .g .bi:first-child{grid-row:auto;grid-column:1/3;height:110vw}}''',
lambda: sek('lv08', '<div class="in">%s<div class="g" data-gruppe>%s</div></div>' % (ko(), ''.join(bi(x, sw=(i == 2), chip=True) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 09 Zwei oben, drei unten
F[9] = ('Zwei oben, drei unten', '''
.lv09 .r{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(34px,3.4vw,54px) clamp(16px,1.8vw,28px)}
.lv09 .lv-k{grid-column:span 2}
.lv09 .lv-k:nth-child(-n+2){grid-column:span 3}
.lv09 .lv-k:nth-child(-n+2) .bi{aspect-ratio:4/3}
@media (max-width:900px){.lv09 .r{grid-template-columns:1fr 1fr}.lv09 .lv-k,.lv09 .lv-k:nth-child(-n+2){grid-column:auto}.lv09 .lv-k:first-child{grid-column:1/3}}''',
lambda: sek('lv09', '<div class="in">%s<div class="r" data-gruppe>%s</div></div>' % (ko(), ''.join(karte(x, sw=(i == 3)) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 10 Hängend
F[10] = ('Hängend', '''
.lv10 .r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.4vw,22px);align-items:start}
.lv10 .lv-k:nth-child(even){margin-top:clamp(60px,7vw,120px)}
.lv10 .lv-k .bi{aspect-ratio:3/4.4}
@media (max-width:900px){.lv10 .r{grid-template-columns:1fr 1fr}.lv10 .lv-k:nth-child(even){margin-top:60px}.lv10 .r>:last-child{grid-column:1/3;margin-top:0}}''',
lambda: sek('lv10', '<div class="in">%s<div class="r" data-gruppe>%s</div></div>' % (ko(), ''.join(karte(x, sw=(i % 2 == 1)) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 11 Kopf links, Kacheln rechts
F[11] = ('Kopf links, Kacheln rechts', '''
.lv11 .s{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(40px,6vw,110px);align-items:start}
.lv11 .lv-kopf{align-self:center}
.lv11 .lv-kopf .t2{font-size:clamp(2.6rem,3.9vw,4.1rem)}
.lv11 .lv-k .bi{aspect-ratio:4/4.3}
.lv11 .r{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,3vw,48px) clamp(16px,1.8vw,26px)}
.lv11 .r{align-items:start}
.lv11 .lv-k:nth-child(even){margin-top:clamp(50px,5vw,90px)}
.lv11 .lv-k:last-child{grid-column:1/3;width:calc(50% - 13px);margin:0 auto}
@media (max-width:900px){.lv11 .s{grid-template-columns:1fr}.lv11 .lv-k:nth-child(even){margin-top:0}}''',
lambda: sek('lv11', '<div class="in s"><div class="lv-kopf">%s%s%s%s<div class="knr">%s</div></div><div class="r" data-gruppe>%s</div></div>' % (
    SG % 'ko__sg', kap(), titel(), lt2(), kn(), ''.join(karte(x, sw=(i == 2)) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 12 Liste mit wechselndem Bild
F[12] = ('Liste mit wechselndem Bild', '''
.lv12 .s{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(40px,6vw,110px);align-items:center}
.lv12 .bb{position:relative;aspect-ratio:4/4.8}
.lv12 .bb .bi{position:absolute;inset:0;opacity:0;transition:opacity .7s var(--e1)}
.lv12 .bb .bi.an{opacity:1}
.lv12 .lv-li li{padding:0}
.lv12 .lv-li button{all:unset;cursor:pointer;display:flex;flex-direction:column;gap:4px;width:100%;padding:16px 0 16px 0;transition:padding .5s var(--e1),color .4s}
.lv12 .lv-li button:hover,.lv12 .lv-li button:focus-visible,.lv12 .lv-li button.an{padding-left:18px;color:var(--berry)}
.lv12 .lv-li button span{color:color-mix(in srgb,var(--tinte) 74%,transparent)}
@media (max-width:900px){.lv12 .s{grid-template-columns:1fr}}''',
lambda: sek('lv12', '<div class="in s"><div class="bb" data-gruppe><div>%s</div></div><div class="lv-kopf">%s%s%s%s<ol class="lv-li">%s</ol></div></div>'
    '<script>(function(){var s=document.querySelector(".lv12"),b=s.querySelectorAll(".bb .bi"),k=s.querySelectorAll(".lv-li button");function w(i){b.forEach(function(x,j){x.classList.toggle("an",i==j)});k.forEach(function(x,j){x.classList.toggle("an",i==j)})}k.forEach(function(x,i){x.addEventListener("mouseenter",function(){w(i)});x.addEventListener("focus",function(){w(i)});x.addEventListener("click",function(){w(i)})})})()</script>' % (
    ''.join(bi(x, 'an' if i == 0 else '') for i, x in enumerate(L)), SG % 'ko__sg', kap(), titel(), lt2(),
    ''.join('<li><button type="button" class="%s"><b>%s</b><span>%s</span></button></li>' % ('an' if i == 0 else '', e(x['n']), e(x['s'])) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 13 Mit Fenster
F[13] = ('Mit Fenster', '''
.lv13f .fe__b::after{background:rgba(12,10,11,.56)}
.lv13{padding-top:clamp(70px,7vw,110px)}
.lv13 .ko{margin-bottom:clamp(40px,4vw,64px)}
.lv13 .r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.4vw,22px)}
@media (max-width:900px){.lv13 .r{grid-template-columns:1fr 1fr}.lv13 .r>:last-child{grid-column:1/3}}''',
lambda: '<section class="fe lv13f" aria-label="Was ich übernehme"><div class="fe__b">%s</div><div class="fe__t" data-titel><p class="fe__s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></p></div></section>\n' % (
    img('tafel.jpg', 'Die gedeckte Tafel', '50% 50%').replace('loading="lazy"', 'loading="eager"'), e(T1), e(T2)) +
    sek('lv13', '<div class="in"><header class="ko">%s%s%s</header><div class="r" data-gruppe>%s</div></div>' % (SG % 'ko__sg', kap(), lt2(), ''.join(karte(x, sw=(i == 1)) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 14 Kopf zweispaltig, Bilder gross
F[14] = ('Kopf zweispaltig, Bilder gross', '''
.lv14 .h{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,80px);align-items:end;margin-bottom:clamp(50px,5vw,80px)}
.lv14 .h{grid-template-columns:1.15fr .85fr}
.lv14 .h .t2{font-size:clamp(2.8rem,4.4vw,4.6rem)}
.lv14 .h .t2 em{display:block}
.lv14 .h .knr{margin-top:24px}
.lv14 .r{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:clamp(34px,3.4vw,54px) clamp(16px,1.8vw,28px)}
.lv14 .lv-k{grid-column:span 2;align-items:flex-start;text-align:left}
.lv14 .lv-k:nth-child(n+4){grid-column:span 3}
.lv14 .lv-k:nth-child(n+4) .bi{aspect-ratio:16/10}
@media (max-width:900px){.lv14 .h{grid-template-columns:1fr}.lv14 .r{grid-template-columns:1fr 1fr}.lv14 .lv-k,.lv14 .lv-k:nth-child(n+4){grid-column:auto}.lv14 .lv-k:last-child{grid-column:1/3}}''',
lambda: sek('lv14', '<div class="in"><div class="h"><div>%s%s</div><div>%s<div class="knr">%s</div></div></div><div class="r" data-gruppe>%s</div></div>' % (
    kap(), titel(), lt2(), kn(), ''.join(karte(x, sw=(i == 4)) for i, x in enumerate(L)))))

# ------------------------------------------------------------------ 15 Bilder oben, Karte darunter
F[15] = ('Bilder oben, Karte darunter', '''
.lv15 .g{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.2vw,18px)}
.lv15 .g .bi{height:clamp(320px,30vw,470px)}
.lv15 .k{grid-column:1/6;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,4vw,70px);align-items:center;padding:clamp(30px,3.4vw,56px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.lv15 .k .t2{font-size:clamp(2.4rem,3.5vw,3.7rem)}
.lv15 .k .t2 em{display:block}
.lv15 .k .lt2{margin-top:16px;font-size:.98rem}
.lv15 .k .lv-li{margin:0}
@media (max-width:900px){.lv15 .g{grid-template-columns:1fr 1fr}.lv15 .g .bi{height:62vw}.lv15 .g .bi:nth-child(5){grid-column:1/3}.lv15 .k{grid-column:1/3;grid-template-columns:1fr}}''',
lambda: sek('lv15', '<div class="in"><div class="g" data-gruppe>%s<div class="k"><div>%s%s%s</div><ol class="lv-li">%s</ol></div></div></div>' % (
    ''.join(bi(x, sw=(i == 1)) for i, x in enumerate(L)), kap(), titel(), lt2(),
    ''.join('<li><b>%s</b><span>%s</span></li>' % (e(x['n']), e(x['s'])) for x in L))))

# ------------------------------------------------------------------ Bau
src = open(os.path.join(W, 'leistungen.html'), encoding='utf-8').read()
m = re.search(r'<section class="ab hell tap-h"><div class="in">\n  <header class="ko">.*?Was ich übernehme.*?</section>\n', src, re.S)
assert m, 'Abschnitt «Was ich übernehme» nicht gefunden'
heute = m.group(0).rstrip('\n')


def pfade(s):
    """Alle relativen Pfade zwei Ordner hoch (Kopie liegt in website/_varianten/leistungen-15/)."""
    def r(mm):
        v = mm.group(2)
        if re.match(r'(https?:|mailto:|#|data:|/|tel:)', v): return mm.group(0)
        return '%s="%s%s"' % (mm.group(1), PRE, v)
    s = re.sub(r'\b(src|href|poster)="([^"]+)"', r, s)
    return s.replace("url(../marke/", "url(../../../marke/")


alle = [0] + sorted(F)
liste = [[n, 'Heute' if n == 0 else F[n][0]] for n in alle]
import json
for nr in alle:
    if nr == 0:
        name, css, teil = 'Heute', '', heute.replace('<section class="ab hell tap-h">', '<section class="ab hell tap-h" id="%s">' % ID, 1)
    else:
        name, css, fn = F[nr]; teil = fn()
    s = src.replace(m.group(0).rstrip('\n'), teil)
    s = pfade(s)
    s = s.replace('<title>', '<title>%d · %s · ' % (nr, name), 1)
    s = s.replace('</head>', '<style>%s\n%s\n</style><link rel="stylesheet" href="../varianten-nav.css"></head>' % (GRUND, css), 1)
    nav = ('<p class="vschild"><b>%02d / 15</b><span>%s</span><i>← →</i></p><script>window.VARIANTEN=%s;window.VNR=%d;window.VORD="";'
           'if(!sessionStorage.getItem("vnav-stelle")&&!location.hash)sessionStorage.setItem("vnav-stelle",JSON.stringify({id:"%s",off:-90}));</script><script src="../varianten-nav.js"></script>') % (
        nr, e(name), json.dumps(liste, ensure_ascii=False), nr, ID)
    s = s.replace('</body>', nav + '</body>', 1)
    open(os.path.join(H, '%02d.html' % nr), 'w', encoding='utf-8').write(s)
print('gebaut:', len(alle), 'Fassungen')
