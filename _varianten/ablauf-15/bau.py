#!/usr/bin/env python3
"""Angelina Strelow · Ablauf «Bis zu deinem Abend.» · 15 Fassungen, 05.11.2026.
Robert: «Gib 15 alternative Visualisierungsmöglichkeiten für den Abschnitt.» Jede Fassung: Kopie der echten Startseite, nur der
Abschnitt #ablauf getauscht, je Fassung ein eigener Gegenstand aus Angelinas Welt. 0 = heutiger Stand (Karte in der Bildwand).
Fotos: nur die, die sonst nirgends auf der Startseite stehen (kirche, gang, p151, p158, flasche, p89, teller, p132).
python3 bau.py → v00.html … v15.html + index.html. Öffnen: vNN.html#ablauf. Pfeiltasten ← → blättern."""
import html, os, re
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(H, '..', '..'))
e = html.escape
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
PRE = '../../'
TAP_H = "url(../../../marke/zeichen/tapete-hell-a.svg)"
TAP_D = "url(../../../marke/zeichen/tapete-dunkel-a.svg)"
CAL = 'https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee'


def img(b, alt, lage='50% 50%'):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s">' % (b, e(alt), w, h, lage)


def bild(b, alt, kl='', lage='50% 50%', zeile=''):
    z = '<figcaption><span class="kw">%s</span></figcaption>' % e(zeile) if zeile else ''
    return '<figure class="bi %s">%s%s</figure>' % (kl, img(b, alt, lage), z)


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t, kl=''): return '<p class="kap %s">%s</p>' % (kl, kw(t))
def kn(t, href='#anfrage', kl=''): return '<a class="kn %s" href="%s"><span>%s</span><i>%s</i></a>' % (kl, href, kw(t), PF)
def sv(n, kl=''): return '<svg class="%s" viewBox="%s" fill="currentColor" aria-hidden="true"><use href="#%s"/></svg>' % (kl, {'siegel': '0 0 691 956', 'wortmarke': '0 0 3044 660', 'fliege': '0 0 100 60'}.get(n, '0 0 100 100'), n)
def titel(a, b, tag='h2', kl='t2'):
    return '<%s class="%s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></%s>' % (tag, kl, e(a), e(b), tag)


KAP = 'Fünf Schritte · dein Abend'
XL = '<a class="vx" href="%s">%s →</a>' % (CAL, kw('oder erst bei einem Kaffee kennenlernen'))
def knopf(mitte=True): return '<div class="knr%s">%s</div>%s' % (' knr--mitte' if mitte else '', kn('Erstgespräch vereinbaren'), XL)
def kopf(satz=''):
    return '<header class="ko">%s%s%s%s</header>' % (sv('siegel', 'ko__sg'), kap(KAP), titel('Bis zu deinem', 'Abend.'), ('<p class="lt2" data-t>%s</p>' % e(satz)) if satz else '')


# Die fünf Schritte, Wortlaut der Seite; je Schritt ein freies Foto
S = [
    dict(t='Das Erstgespräch', s='Wir schauen gemeinsam, wie ich dich bei deinem Abend unterstützen kann.', b='p89.jpg', alt='Angelina sitzt entspannt im Stuhl', l='50% 60%', sw='sw', w='Erstgespräch', wer='Wir'),
    dict(t='Stilvoller Empfang', s='Deine Gäste kommen an, ich empfange sie mit dir.', b='p151.jpg', alt='Flaschen und Gläser für den Empfang', l='50% 50%', sw='', w='Empfang', wer='Ich'),
    dict(t='Du geniesst den Moment', s='Du sitzt mit deinen Gästen am Tisch und führst deine Gespräche.', b='p132.jpg', alt='Ein Weinglas im Kerzenlicht am Tisch', l='50% 50%', sw='', w='Moment', wer='Du'),
    dict(t='Begleitung', s='Im Hintergrund halte ich die Abläufe zusammen, vorausschauend und diskret.', b='gang.jpg', alt='Angelina geht durch den Raum', l='50% 40%', sw='sw', w='Begleitung', wer='Ich'),
    dict(t='Was bleibt', s='Ein Abend voller Genuss und echter Verbundenheit.', b='p158.jpg', alt='Angelina am Abend im Raum', l='50% 35%', sw='', w='Verbundenheit', wer='Du'),
]
LEAD = ('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', '50% 30%')


def sek(kl, inner, id_='ablauf', hell=True):
    return '<section class="ab %s av %s" id="%s">\n%s\n</section>' % ('hell tap-h' if hell else 'dunkel tapete', kl, id_, inner)


F = {}  # nr -> (name, satz, css, html-funktion)

# ------------------------------------------------------------------ 01 Der Brief
F[1] = ('Der Brief', 'Angelina schreibt dir. Ein Bogen Papier mit ihrem Siegel, die fünf Schritte als Absätze, am Ende ihre Unterschrift. Daneben ein Foto von ihr.',
'''.av01 .v1{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(30px,5vw,80px);align-items:center}
.av01 .v1 .bi{aspect-ratio:4/5}
.av01 .v1b{position:relative;padding:clamp(40px,4.6vw,72px) clamp(30px,4vw,64px);border-radius:4px;background:var(--creme) %s 50%% 0/224px auto;color:var(--tinte);box-shadow:var(--schatten)}
.av01 .v1b::before{content:'';position:absolute;inset:14px;border:1px solid var(--linie-h);pointer-events:none}
.av01 .v1sg{width:48px;height:auto;color:var(--berry)}
.av01 .v1b .kap{margin-top:18px}
.av01 .v1b .t2{font-size:clamp(2rem,3vw,3.1rem)}
.av01 .v1b .t2 em{display:inline}
.av01 .v1p{margin-top:clamp(22px,2.4vw,34px);font-size:clamp(1rem,1.1vw,1.1rem);line-height:1.8;max-width:56ch}
.av01 .v1p+.v1p{margin-top:14px}
.av01 .v1p b{font-family:var(--serif);font-weight:400;font-size:1.25em;color:var(--berry);margin-right:6px}
.av01 .v1u{margin-top:clamp(26px,3vw,40px);display:flex;align-items:end;gap:18px;color:var(--tinte)}
.av01 .v1u svg{width:200px;height:auto}
.av01 .v1u small{color:color-mix(in srgb,var(--tinte) 60%%,transparent);padding-bottom:4px}
.av01 .v1b .knr{margin-top:clamp(22px,2.4vw,34px)}
.av01 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av01 .v1{grid-template-columns:1fr}.av01 .v1b{padding:40px 24px}}''' % TAP_H,
lambda: sek('av01',
 '<div class="in v1"><div data-gruppe>%s</div><div data-gruppe><div class="v1b">%s%s%s%s<div class="v1u">%s<small>%s</small></div>%s</div></div></div>'
 % (bild(*LEAD[:2], kl='', lage=LEAD[2]), sv('siegel', 'v1sg'), kap(KAP), titel('Bis zu deinem', 'Abend.'),
    ''.join('<p class="v1p" data-t><b>%s.</b>%s</p>' % (e(s['t']), e(s['s'])) for s in S),
    sv('wortmarke'), kw('Exklusive Gastgeberin · Köln'), knopf(False))))

# ------------------------------------------------------------------ 02 Die Kapitel
F[2] = ('Die Kapitel', 'Jeder Schritt bekommt seine eigene Bühne: ein grosses Foto, daneben der Titel in voller Grösse und ein Satz. Fünf Kapitel untereinander, das Foto wechselt die Seite.',
'''.av02 .v2{display:grid;gap:clamp(60px,7vw,120px);margin-top:clamp(50px,5vw,80px)}
.av02 .v2k{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,90px);align-items:center}
.av02 .v2k:nth-child(even) .bi{order:2}
.av02 .v2k .bi{aspect-ratio:4/5;width:min(100%,520px);justify-self:center}
.av02 .v2k h3{font-family:var(--serif);font-weight:400;font-size:clamp(2.4rem,4.6vw,4.8rem);line-height:1.02}
.av02 .v2k:last-child h3{color:var(--berry)}
.av02 .v2k p{margin-top:18px;max-width:40ch;font-size:clamp(1.05rem,1.2vw,1.2rem);line-height:1.7;color:color-mix(in srgb,var(--tinte) 80%,transparent)}
.av02 .v2e{text-align:center;margin-top:clamp(60px,7vw,110px)}
.av02 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av02 .v2k{grid-template-columns:1fr}.av02 .v2k:nth-child(even) .bi{order:0}}''',
lambda: sek('av02',
 '<div class="in">%s<div class="v2">%s</div><div class="v2e">%s</div></div>'
 % (kopf(), ''.join('<div class="v2k"><div data-gruppe>%s</div><div><h3 class="t2" data-titel><span class="z"><span>%s</span></span></h3><p data-t>%s</p></div></div>' % (bild(s['b'], s['alt'], s['sw'], s['l']), e(s['t']), e(s['s'])) for s in S), knopf())))

# ------------------------------------------------------------------ 03 Die Zeilen
F[3] = ('Die Zeilen', 'Links fünf grosse Zeilen, rechts ein stehender Rahmen. Wo du mit der Maus bist, zeigt der Rahmen den Moment, das alte Bild bleibt, bis das neue da ist.',
'''.av03 .v3{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(30px,5vw,90px);align-items:center}
.av03 .v3l{display:grid}
.av03 .v3l button{all:unset;cursor:pointer;display:grid;gap:6px;padding:clamp(18px,2vw,28px) 0;border-top:1px solid var(--linie-h);color:var(--tinte)}
.av03 .v3l button:last-child{border-bottom:1px solid var(--linie-h)}
.av03 .v3l b{font-family:var(--serif);font-weight:400;font-size:clamp(1.9rem,3.4vw,3.5rem);line-height:1.05;color:color-mix(in srgb,var(--tinte) 48%,transparent);transition:color .4s}
.av03 .v3l button.an b{color:var(--berry)}
.av03 .v3l span{font-size:.95rem;line-height:1.5;color:color-mix(in srgb,var(--tinte) 70%,transparent);max-width:48ch}
.av03 .v3r{position:relative;aspect-ratio:4/5;border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten);background:var(--nacht2)}
.av03 .v3r img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;visibility:hidden}
.av03 .v3r img.an{visibility:visible}
.av03 .v3r figcaption{position:absolute;left:14px;bottom:14px;z-index:2;padding:7px 12px 6px;border-radius:8px;background:color-mix(in srgb,var(--creme) 94%,transparent);color:var(--tinte)}
.av03 .v3e{margin-top:clamp(40px,5vw,70px);text-align:center}
.av03 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av03 .v3{grid-template-columns:1fr}.av03 .v3r{order:-1}}''',
lambda: sek('av03',
 '<div class="in">%s<div class="v3"><div class="v3l" data-gruppe>%s</div><figure class="v3r" data-gruppe>%s<figcaption>%s</figcaption></figure></div><div class="v3e">%s</div></div>'
 '<script>(function(){var bs=[].slice.call(document.querySelectorAll(".av03 .v3l button")),im=[].slice.call(document.querySelectorAll(".av03 .v3r img")),fc=document.querySelector(".av03 .v3r figcaption .kw");function setz(i){bs.forEach(function(b,j){b.classList.toggle("an",j===i)});im.forEach(function(x,j){x.classList.toggle("an",j===i)});fc.textContent=bs[i].querySelector("b").textContent}bs.forEach(function(b,i){b.addEventListener("mouseenter",function(){setz(i)});b.addEventListener("click",function(){setz(i)});b.addEventListener("focus",function(){setz(i)})});setz(0)})()</script>'
 % (kopf(), ''.join('<button type="button"><b>%s</b><span>%s</span></button>' % (e(s['t']), e(s['s'])) for s in S),
    ''.join(img(s['b'], s['alt'], s['l']).replace('<img ', '<img class="%s" ' % s['sw']) for s in S), kw(S[0]['t']), knopf())))

# ------------------------------------------------------------------ 04 Das Memory
F[4] = ('Das Memory', 'Aus ihrem eigenen Abend: die Sitzordnung als Memory-Spiel. Fünf Karten liegen verdeckt mit ihrem Rautenmuster und dem Titel; wer eine berührt, dreht sie um und sieht den Moment.',
'''.av04 .v4{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.6vw,22px);margin-top:clamp(50px,5vw,80px);perspective:1600px}
.av04 .v4k{position:relative;aspect-ratio:4/5.6;cursor:pointer}
.av04 .v4i{position:absolute;inset:0;transform-style:preserve-3d;transition:transform 1.1s var(--e1)}
.av04 .v4k:hover .v4i,.av04 .v4k.auf .v4i{transform:rotateY(180deg)}
.av04 .v4f,.av04 .v4h{position:absolute;inset:0;border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten)}
.av04 .v4f{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:14px;padding:22px 16px;background:var(--creme) %s 50%% 0/112px auto;color:var(--tinte)}
.av04 .v4f::after{content:'';position:absolute;inset:10px;border:1px solid var(--linie-h);border-radius:calc(var(--r) - 8px)}
.av04 .v4f svg{width:34px;height:auto;color:var(--berry)}
.av04 .v4f b{font-family:var(--serif);font-weight:400;font-size:clamp(1.1rem,1.5vw,1.5rem);line-height:1.1}
.av04 .v4f small{color:color-mix(in srgb,var(--tinte) 55%%,transparent)}
.av04 .v4f{visibility:visible;transition:visibility 0s .22s}
.av04 .v4h{transform:rotateY(180deg);background:var(--nacht2);visibility:hidden;transition:visibility 0s .22s}
.av04 .v4k:hover .v4f,.av04 .v4k.auf .v4f{visibility:hidden}
.av04 .v4k:hover .v4h,.av04 .v4k.auf .v4h{visibility:visible}
.av04 .v4h{background-size:cover;background-repeat:no-repeat}
.av04 .v4h p{position:absolute;left:12px;right:12px;bottom:12px;padding:12px 14px;border-radius:10px;background:color-mix(in srgb,var(--creme) 94%%,transparent);color:var(--tinte);font-size:.86rem;line-height:1.45}
.av04 .v4e{margin-top:clamp(40px,5vw,70px);text-align:center}
.av04 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av04 .v4{grid-template-columns:1fr 1fr}.av04 .v4k:last-child{grid-column:1/3;aspect-ratio:4/3}}''' % TAP_H,
lambda: sek('av04',
 '<div class="in">%s<div class="v4" data-gruppe>%s</div><div class="v4e">%s</div></div>'
 '<script>[].slice.call(document.querySelectorAll(".av04 .v4k")).forEach(function(k){k.addEventListener("click",function(){k.classList.toggle("auf")})})</script>'
 % (kopf('Bei ihrem Abend in Bensberg war die Sitzordnung ein Memory-Spiel. Dreh die Karten um.'),
    ''.join('<div class="v4k"><div class="v4i"><div class="v4f">%s<b>%s</b><small>%s</small></div><div class="v4h" role="img" aria-label="%s" style="background-image:url(bilder/%s);background-position:%s"><p>%s</p></div></div></div>' % (sv('siegel'), e(s['t']), kw('umdrehen'), e(s['alt']), s['b'], s['l'], e(s['s'])) for s in S), knopf())))

# ------------------------------------------------------------------ 05 Der Kontaktbogen
F[5] = ('Der Kontaktbogen', 'Fünf Abzüge auf einem Kontaktbogen wie aus dem Fotolabor: Film statt Hochglanz, schwarzweiss mit Perforation, unter jedem Bild der Titel in Sand. Dunkle Fläche.',
'''.av05 .v5{margin-top:clamp(50px,5vw,80px);padding:clamp(24px,3vw,44px) clamp(18px,2.4vw,36px);border-radius:6px;background:#15100F;box-shadow:0 50px 80px -50px #000,inset 0 0 0 1px rgba(225,207,197,.14)}
.av05 .v5r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,1.4vw,20px)}
.av05 .v5a{position:relative;padding:18px 0}
.av05 .v5a::before,.av05 .v5a::after{content:'';position:absolute;left:0;right:0;height:10px;background:repeating-linear-gradient(90deg,transparent 0 9px,rgba(245,245,245,.55) 9px 17px,transparent 17px 26px);mask:linear-gradient(#000,#000)}
.av05 .v5a::before{top:3px}.av05 .v5a::after{bottom:3px}
.av05 .v5a .bi{aspect-ratio:4/5;border-radius:2px;box-shadow:none}
.av05 .v5a .bi img{filter:grayscale(1) contrast(1.08)}
.av05 .v5a b{display:block;margin-top:14px;font-family:var(--serif);font-weight:400;font-size:clamp(1rem,1.25vw,1.3rem);color:var(--sand)}
.av05 .v5a span{display:block;margin-top:6px;font-size:.82rem;line-height:1.45;color:color-mix(in srgb,var(--sand) 66%,transparent)}
.av05 .v5z{display:flex;justify-content:space-between;gap:20px;margin-top:22px;padding-top:16px;border-top:1px solid rgba(225,207,197,.18);color:color-mix(in srgb,var(--sand) 70%,transparent)}
.av05 .v5e{margin-top:clamp(40px,5vw,70px);text-align:center}
.av05 .vx{display:block;margin-top:14px;color:var(--sand)}
@media (max-width:900px){.av05 .v5r{grid-template-columns:1fr 1fr}.av05 .v5a:last-child{grid-column:1/3}}''',
lambda: sek('av05',
 '<div class="in">%s<div class="v5"><div class="v5r" data-gruppe>%s</div><div class="v5z">%s%s</div></div><div class="v5e">%s</div></div>'
 % (kopf(), ''.join('<div class="v5a"><figure class="bi">%s</figure><b>%s</b><span>%s</span></div>' % (img(s['b'], s['alt'], s['l']), e(s['t']), e(s['s'])) for s in S),
    kw('Angelina Strelow · Kontaktbogen'), kw('Fünf Abzüge · dein Abend'), '<div class="knr knr--mitte">%s</div>%s' % (kn('Erstgespräch vereinbaren', '#anfrage', 'kn--hell'), XL)), hell=False))

# ------------------------------------------------------------------ 06 Die Worte
F[6] = ('Die Worte', 'Fünf Worte, so gross wie die Seite breit ist, und in jedem Wort steckt das Foto des Moments. Daneben klein der ganze Satz. Reine Typografie, kein Rahmen.',
'''.av06 .v6{display:grid;gap:clamp(10px,1.4vw,22px);margin-top:clamp(40px,4vw,60px)}
.av06 .v6w{display:grid;grid-template-columns:1fr minmax(240px,.42fr);gap:clamp(20px,3vw,50px);align-items:end;padding-bottom:clamp(10px,1.4vw,22px);border-bottom:1px solid var(--linie-h)}
.av06 .v6w strong{font-family:var(--serif);font-weight:400;font-size:clamp(3.4rem,9.4vw,10rem);line-height:.92;letter-spacing:-.01em;background-size:cover;background-position:50% 40%;-webkit-background-clip:text;background-clip:text;color:transparent;white-space:nowrap}
.av06 .v6w div{padding-bottom:.6em}
.av06 .v6w b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem);color:var(--berry)}
.av06 .v6w span{display:block;margin-top:6px;font-size:.92rem;line-height:1.5;color:color-mix(in srgb,var(--tinte) 72%,transparent)}
.av06 .v6e{margin-top:clamp(40px,5vw,70px);text-align:center}
.av06 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av06 .v6w{grid-template-columns:1fr}.av06 .v6w strong{font-size:clamp(2.6rem,13vw,4.6rem);white-space:normal}}''',
lambda: sek('av06',
 '<div class="in">%s<div class="v6">%s</div><div class="v6e">%s</div></div>'
 % (kopf(), ''.join('<div class="v6w" data-gruppe><strong style="background-image:url(bilder/%s)">%s</strong><div data-t><b>%s</b><span>%s</span></div></div>' % (s['b'], e(s['w']), e(s['t']), e(s['s'])) for s in S), knopf())))

# ------------------------------------------------------------------ 07 Der Tisch deckt sich
F[7] = ('Der Tisch deckt sich', 'Ein Tischtuch in Berry über die ganze Breite. Darauf landen nacheinander fünf Dinge aus ihrem Abend, Flasche, Gläser, Teller, Glas, Kerzenlicht, unter jedem der Schritt.',
'''.av07 .v7{margin-top:clamp(50px,5vw,80px);padding:clamp(40px,4.6vw,70px) clamp(24px,3vw,50px) clamp(34px,4vw,60px);border-radius:calc(var(--r) + 10px);background:linear-gradient(180deg,#56293A,var(--berry) 40%,#3A1823);box-shadow:0 50px 80px -50px rgba(0,0,0,.7),inset 0 1px 0 rgba(255,255,255,.12);color:var(--sand)}
.av07 .v7r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(14px,2vw,30px)}
.av07 .v7g{display:flex;flex-direction:column;align-items:center;text-align:center}
.av07 .v7g .bi{width:100%;aspect-ratio:1;box-shadow:0 30px 40px -24px rgba(0,0,0,.8)}
.av07 .v7g b{display:block;margin-top:18px;font-family:var(--serif);font-weight:400;font-size:clamp(1.1rem,1.4vw,1.45rem);line-height:1.1;color:var(--weiss)}
.av07 .v7g span{display:block;margin-top:8px;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--sand) 80%,transparent);max-width:26ch}
.av07 .v7s{margin-top:clamp(30px,3.4vw,50px);padding-top:clamp(22px,2.4vw,34px);border-top:1px solid rgba(225,207,197,.22);display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.av07 .v7s p{font-family:var(--serif);font-size:clamp(1.4rem,2.2vw,2.3rem);line-height:1.15;color:var(--weiss)}
.av07 .v7s p em{color:var(--sand);font-style:italic}
.av07 .v7s .knr{margin:0}
.av07 .vx{display:block;margin-top:10px;color:var(--sand)}
@media (max-width:900px){.av07 .v7r{grid-template-columns:1fr 1fr}.av07 .v7g:last-child{grid-column:1/3}.av07 .v7g:last-child .bi{aspect-ratio:16/9}}''',
lambda: sek('av07',
 '<div class="in">%s<div class="v7"><div class="v7r" data-gruppe>%s</div><div class="v7s"><p data-t>Der Tisch ist gedeckt. <em>Du setzt dich.</em></p><div>%s%s</div></div></div></div>'
 % (kopf(), ''.join('<div class="v7g"><figure class="bi">%s</figure><b>%s</b><span>%s</span></div>' % (img(b, a, l), e(s['t']), e(s['s'])) for s, (b, a, l) in zip(S, [('flasche.jpg', 'Angelina zeigt die Flasche', '50% 42%'), ('p151.jpg', 'Gläser für den Empfang', '50% 55%'), ('teller.jpg', 'Zwei Teller gehen an den Tisch', '50% 50%'), ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%'), ('p158.jpg', 'Angelina am Abend', '50% 20%')])),
    '<div class="knr">%s</div>' % kn('Erstgespräch vereinbaren', '#anfrage', 'kn--hell'), XL)))

# ------------------------------------------------------------------ 08 Die Linie
def v8s(i, s):
    t = '<div class="v8t" data-t><b>%s</b><span>%s</span></div>' % (e(s['t']), e(s['s']))
    b = bild(s['b'], s['alt'], s['sw'], s['l'])
    return '<div class="v8s"><div class="v8o">%s</div><div class="v8u">%s</div></div>' % ((b, t) if i % 2 == 0 else (t, b))
F[8] = ('Die Linie', 'Ihre Rahmenlinie, einmal quer über die Seite. Die fünf Schritte hängen daran, abwechselnd über und unter der Linie, Foto auf der einen Seite, Wort auf der anderen. Die Linie zeichnet sich beim Hereinkommen.',
'''.av08 .v8{position:relative;margin-top:clamp(60px,6vw,100px);display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.8vw,26px)}
.av08 .v8::before{content:'';position:absolute;left:0;right:0;top:50%;height:1px;background:var(--berry);transform:scaleX(0);transform-origin:left;transition:transform 2.2s var(--e1)}
.av08 .v8.da::before{transform:none}
.av08 .v8s{display:grid;grid-template-rows:1fr 1fr;row-gap:0;position:relative}
.av08 .v8s::before{content:'';position:absolute;left:50%;top:50%;width:9px;height:9px;background:var(--berry);transform:translate(-50%,-50%) rotate(45deg);z-index:2}
.av08 .v8s .bi{aspect-ratio:4/5;width:min(100%,260px);margin:0 auto}
.av08 .v8o,.av08 .v8u{display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:clamp(22px,2.6vw,38px)}
.av08 .v8u{justify-content:flex-start;padding:clamp(22px,2.6vw,38px) 0 0}
.av08 .v8t{text-align:center;padding:0 4px}
.av08 .v8t b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.15rem,1.6vw,1.7rem);line-height:1.1}
.av08 .v8t span{display:block;margin-top:8px;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 72%,transparent)}
.av08 .v8e{margin-top:clamp(50px,5vw,80px);text-align:center}
.av08 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av08 .v8{grid-template-columns:1fr 1fr}.av08 .v8::before{display:none}.av08 .v8s::before{display:none}.av08 .v8s{grid-template-rows:auto auto}.av08 .v8o,.av08 .v8u{padding:0 0 12px}.av08 .v8s:last-child{grid-column:1/3}}''',
lambda: sek('av08',
 '<div class="in">%s<div class="v8" data-gruppe>%s</div><div class="v8e">%s</div></div>'
 % (kopf(), ''.join(v8s(i, s) for i, s in enumerate(S)), knopf())))

# ------------------------------------------------------------------ 09 Der Fotostreifen
F[9] = ('Der Fotostreifen', 'Ein Streifen aus dem Fotoautomaten: fünf Bilder übereinander auf weissem Rand, schwarzweiss. Rechts auf gleicher Höhe die fünf Schritte, Zeile für Zeile.',
'''.av09 .v9{display:grid;grid-template-columns:minmax(220px,280px) 1fr;gap:0 clamp(40px,6vw,110px);margin-top:clamp(50px,5vw,80px)}
.av09 .v9st{grid-column:1;grid-row:1/6;display:grid;grid-template-rows:repeat(5,1fr);gap:10px;padding:14px;background:#FBF8F6;box-shadow:var(--schatten);border-radius:3px}
.av09 .v9st figure{margin:0;aspect-ratio:4/5;overflow:hidden;background:var(--nacht2)}
.av09 .v9st img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.06)}
.av09 .v9z{grid-column:2;display:flex;flex-direction:column;justify-content:center;padding:clamp(18px,2vw,30px) 0;border-top:1px solid var(--linie-h)}
.av09 .v9z:last-child{border-bottom:1px solid var(--linie-h)}
.av09 .v9z b{font-family:var(--serif);font-weight:400;font-size:clamp(1.8rem,3.2vw,3.3rem);line-height:1.04}
.av09 .v9z:last-child b{color:var(--berry)}
.av09 .v9z span{margin-top:10px;max-width:44ch;font-size:clamp(.95rem,1.1vw,1.1rem);line-height:1.6;color:color-mix(in srgb,var(--tinte) 76%,transparent)}
.av09 .v9e{margin-top:clamp(50px,5vw,80px);text-align:center}
.av09 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av09 .v9{grid-template-columns:1fr}.av09 .v9st{grid-row:auto;grid-template-rows:none;grid-template-columns:repeat(5,1fr);width:100%;margin-bottom:30px}.av09 .v9z{grid-column:1}}''',
lambda: sek('av09',
 '<div class="in">%s<div class="v9"><div class="v9st" data-gruppe>%s</div>%s</div><div class="v9e">%s</div></div>'
 % (kopf(), ''.join('<figure>%s</figure>' % img(s['b'], s['alt'], s['l']) for s in S),
    ''.join('<div class="v9z" data-t><b>%s</b><span>%s</span></div>' % (e(s['t']), e(s['s'])) for s in S), knopf())))

# ------------------------------------------------------------------ 10 Die Kaskade
F[10] = ('Die Kaskade', 'Nur Schrift, die wächst: Das Erstgespräch steht klein, jeder Schritt wird grösser, «Was bleibt» füllt die Zeile in Berry. Rechts ein einziges stehendes Foto über die ganze Höhe.',
'''.av10 .v10{display:grid;grid-template-columns:1.25fr .75fr;gap:clamp(30px,5vw,90px);align-items:stretch;margin-top:clamp(40px,4vw,60px)}
.av10 .v10l{display:flex;flex-direction:column;justify-content:space-between;gap:clamp(18px,2.4vw,34px)}
.av10 .v10l div{padding-top:clamp(14px,1.6vw,22px);border-top:1px solid var(--linie-h)}
.av10 .v10l b{display:block;font-family:var(--serif);font-weight:400;line-height:1;font-size:calc(1.3rem + var(--n) * clamp(.5rem,1.1vw,1.2rem))}
.av10 .v10l div:last-child b{color:var(--berry)}
.av10 .v10l span{display:block;margin-top:8px;max-width:48ch;font-size:.95rem;line-height:1.55;color:color-mix(in srgb,var(--tinte) 72%,transparent)}
.av10 .v10r .bi{height:100%;min-height:520px}
.av10 .v10e{margin-top:clamp(50px,5vw,80px);text-align:center}
.av10 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av10 .v10{grid-template-columns:1fr}.av10 .v10r .bi{min-height:0;aspect-ratio:4/5}.av10 .v10l b{font-size:calc(1.3rem + var(--n) * .5rem)}}''',
lambda: sek('av10',
 '<div class="in">%s<div class="v10"><div class="v10l">%s</div><div class="v10r" data-gruppe>%s</div></div><div class="v10e">%s</div></div>'
 % (kopf(), ''.join('<div data-t style="--n:%d"><b>%s</b><span>%s</span></div>' % (i, e(s['t']), e(s['s'])) for i, s in enumerate(S)), bild(*LEAD[:2], kl='', lage=LEAD[2]), knopf())))

# ------------------------------------------------------------------ 11 Das Album
F[11] = ('Das Album', 'Ein aufgeschlagenes Album: links das Foto, rechts der Schritt. Mit den Pfeilen blätterst du, das Blatt dreht sich über den Falz, Seite für Seite bis zu deinem Abend.',
'''.av11 .v11{position:relative;display:grid;grid-template-columns:1fr 1fr;margin:clamp(50px,5vw,80px) auto 0;max-width:1100px;perspective:2200px;border-radius:6px;box-shadow:0 60px 90px -50px rgba(0,0,0,.75)}
.av11 .v11l,.av11 .v11r{position:relative;min-height:clamp(420px,46vw,620px);background:var(--creme) %s 50%% 0/224px auto;color:var(--tinte);padding:clamp(22px,2.6vw,40px)}
.av11 .v11l{border-radius:6px 0 0 6px;box-shadow:inset -24px 0 30px -24px rgba(0,0,0,.35)}
.av11 .v11r{border-radius:0 6px 6px 0;box-shadow:inset 24px 0 30px -24px rgba(0,0,0,.35);display:flex;flex-direction:column;justify-content:center}
.av11 .v11l figure{position:absolute;inset:clamp(22px,2.6vw,40px);margin:0;overflow:hidden;border-radius:4px;background:var(--nacht2)}
.av11 .v11l img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;visibility:hidden}
.av11 .v11l img.an{visibility:visible}
.av11 .v11r svg{width:40px;height:auto;color:var(--berry)}
.av11 .v11r b{display:block;margin-top:22px;font-family:var(--serif);font-weight:400;font-size:clamp(1.9rem,3.2vw,3.4rem);line-height:1.04}
.av11 .v11r p{margin-top:16px;max-width:36ch;font-size:clamp(1rem,1.15vw,1.15rem);line-height:1.7;color:color-mix(in srgb,var(--tinte) 80%%,transparent)}
.av11 .v11n{display:flex;gap:10px;margin-top:clamp(26px,3vw,40px)}
.av11 .v11n button{all:unset;cursor:pointer;width:46px;height:46px;border-radius:50%%;display:grid;place-items:center;background:linear-gradient(180deg,#fff,var(--sand));color:var(--berry);box-shadow:inset 0 1px 0 #fff,0 10px 18px -10px rgba(0,0,0,.5);transition:transform .5s var(--e1)}
.av11 .v11n button:hover{transform:translateY(-2px)}.av11 .v11n button:active{transform:translateY(1px) scale(.97)}
.av11 .v11n svg{width:14px;height:14px;stroke:currentColor;fill:none;stroke-width:1.4;color:var(--berry)}
.av11 .v11b{position:absolute;left:50%%;top:0;bottom:0;width:50%%;background:var(--creme) %s 50%% 0/224px auto;border-radius:0 6px 6px 0;transform-origin:left center;transform:rotateY(0);visibility:hidden;box-shadow:inset 24px 0 30px -24px rgba(0,0,0,.35);backface-visibility:hidden;-webkit-backface-visibility:hidden}
.av11 .v11b.lauf{visibility:visible;transition:transform .95s cubic-bezier(.5,0,.3,1);transform:rotateY(-180deg)}
.av11 .v11e{margin-top:clamp(50px,5vw,80px);text-align:center}
.av11 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av11 .v11{grid-template-columns:1fr}.av11 .v11l{min-height:0;aspect-ratio:4/5;border-radius:6px 6px 0 0}.av11 .v11r{min-height:0;border-radius:0 0 6px 6px}.av11 .v11b{display:none}}''' % (TAP_H, TAP_H),
lambda: sek('av11',
 '<div class="in">%s<div class="v11" data-gruppe><div class="v11l"><figure>%s</figure></div><div class="v11r">%s<b></b><p></p><div class="v11n"><button type="button" data-r="-1" aria-label="Zurück"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg></button><button type="button" data-r="1" aria-label="Weiter"><svg viewBox="0 0 16 16"><path d="M6 3l5 5-5 5"/></svg></button></div></div><div class="v11b" aria-hidden="true"></div></div><div class="v11e">%s</div></div>'
 '<script>(function(){var D=%s,i=0,im=[].slice.call(document.querySelectorAll(".av11 .v11l img")),b=document.querySelector(".av11 .v11r b"),p=document.querySelector(".av11 .v11r p"),bl=document.querySelector(".av11 .v11b"),lauf=false;function zeig(){im.forEach(function(x,j){x.classList.toggle("an",j===i)});b.textContent=D[i][0];p.textContent=D[i][1]}zeig();[].slice.call(document.querySelectorAll(".av11 .v11n button")).forEach(function(k){k.addEventListener("click",function(){if(lauf)return;var z=(i+ +k.getAttribute("data-r")+D.length)%%D.length;if(matchMedia("(max-width:900px)").matches){i=z;zeig();return}lauf=true;bl.classList.add("lauf");setTimeout(function(){i=z;zeig()},430);setTimeout(function(){bl.classList.remove("lauf");lauf=false},960)})})})()</script>'
 % (kopf(), ''.join(img(s['b'], s['alt'], s['l']) for s in S), sv('siegel'), knopf(),
    '[' + ','.join('["%s","%s"]' % (s['t'].replace('"', '\\"'), s['s'].replace('"', '\\"')) for s in S) + ']')))

# ------------------------------------------------------------------ 12 Du und ich im Wechsel
F[12] = ('Du und ich', 'Fünf Bänder über die ganze Breite, jedes in der Farbe dessen, der gerade dran ist: Wir in Berry, Ich auf Nacht, Du auf Papier. Ein grosses Wort, ein Satz, ein Foto am Rand.',
'''.av12{padding-bottom:0!important}
.av12 .v12{margin-top:clamp(50px,5vw,80px)}
.av12 .v12b{padding:clamp(44px,5vw,80px) 0}
.av12 .v12b .in{display:grid;grid-template-columns:1fr minmax(240px,.38fr);gap:clamp(30px,5vw,90px);align-items:center}
.av12 .v12b .bi{aspect-ratio:4/5;width:min(100%%,360px);justify-self:end}
.av12 .v12b .kap{letter-spacing:.3em}
.av12 .v12b h3{margin-top:14px;font-family:var(--serif);font-weight:400;font-size:clamp(2.6rem,5vw,5.2rem);line-height:1.02}
.av12 .v12b p{margin-top:16px;max-width:44ch;font-size:clamp(1rem,1.2vw,1.2rem);line-height:1.7}
.av12 .v12b.wir{background:linear-gradient(180deg,#56293A,var(--berry));color:var(--weiss)}.av12 .v12b.wir .kap{color:var(--sand)}.av12 .v12b.wir h3,.av12 .v12b.ich h3{color:var(--weiss)}
.av12 .v12b.ich{background-color:var(--night);background-image:%s;background-size:224px auto;color:var(--weiss)}.av12 .v12b.ich .kap{color:var(--sand)}
.av12 .v12b.du{background-color:var(--papier);background-image:%s;background-size:224px auto;color:var(--tinte)}.av12 .v12b.du .kap{color:var(--berry)}.av12 .v12b.du h3{color:var(--berry)}
.av12 .v12e{padding:clamp(50px,5vw,80px) 0 clamp(96px,9vw,150px);text-align:center}
.av12 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av12 .v12b .in{grid-template-columns:1fr}.av12 .v12b .bi{justify-self:start}}''' % (TAP_D, TAP_H),
lambda: sek('av12',
 '<div class="in">%s</div><div class="v12">%s</div><div class="in v12e">%s</div>'
 % (kopf(), ''.join('<div class="v12b %s"><div class="in"><div>%s<h3 class="t2" data-titel><span class="z"><span>%s</span></span></h3><p data-t>%s</p></div><div data-gruppe>%s</div></div></div>' % (s['wer'].lower(), kap(s['wer']), e(s['t']), e(s['s']), bild(s['b'], s['alt'], s['sw'], s['l'])) for s in S), knopf())))

# ------------------------------------------------------------------ 13 Das Bild folgt dir
F[13] = ('Das Bild folgt dir', 'Fünf Zeilen über die ganze Breite, sonst nichts. Fährst du mit der Maus über eine Zeile, kommt ihr Foto mit und folgt dir weich über die Seite. Am Handy steht das Foto neben der Zeile.',
'''.av13 .v13{margin-top:clamp(50px,5vw,80px);position:relative}
.av13 .v13z{display:grid;grid-template-columns:1.1fr .9fr;gap:30px;align-items:center;padding:clamp(22px,2.6vw,38px) 0;border-top:1px solid var(--linie-h);cursor:default}
.av13 .v13z:last-child{border-bottom:1px solid var(--linie-h)}
.av13 .v13z b{font-family:var(--serif);font-weight:400;font-size:clamp(2rem,4vw,4.2rem);line-height:1.02;transition:color .4s}
.av13 .v13z:hover b{color:var(--berry)}
.av13 .v13z span{font-size:clamp(.95rem,1.1vw,1.1rem);line-height:1.6;color:color-mix(in srgb,var(--tinte) 76%,transparent);max-width:44ch}
.av13 .v13z .bi{display:none}
.av13 .v13f{position:fixed;left:0;top:0;z-index:40;width:clamp(200px,20vw,300px);aspect-ratio:4/5;pointer-events:none;visibility:hidden;will-change:transform}
.av13 .v13f.an{visibility:visible}
.av13 .v13f img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;visibility:hidden}
.av13 .v13f img.an{visibility:visible}
.av13 .v13e{margin-top:clamp(50px,5vw,80px);text-align:center}
.av13 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (hover:none),(max-width:900px){.av13 .v13f{display:none}.av13 .v13z{grid-template-columns:1fr 110px}.av13 .v13z .bi{display:block;grid-row:1/3;grid-column:2;aspect-ratio:4/5}.av13 .v13z span{grid-column:1}}''',
lambda: sek('av13',
 '<div class="in">%s<div class="v13">%s</div><figure class="bi v13f">%s</figure><div class="v13e">%s</div></div>'
 '<script>(function(){var f=document.querySelector(".av13 .v13f"),im=[].slice.call(f.querySelectorAll("img")),zs=[].slice.call(document.querySelectorAll(".av13 .v13z")),x=0,y=0,tx=0,ty=0,an=false,uhr=0;function lauf(){x+=(tx-x)*.12;y+=(ty-y)*.12;f.style.transform="translate("+(x+24)+"px,"+(y-f.offsetHeight/2)+"px)";if(an||Math.abs(tx-x)>.5)uhr=requestAnimationFrame(lauf);else uhr=0}zs.forEach(function(z,i){z.addEventListener("mouseenter",function(){im.forEach(function(q,j){q.classList.toggle("an",j===i)});an=true;f.classList.add("an");if(!uhr)uhr=requestAnimationFrame(lauf)});z.addEventListener("mouseleave",function(){an=false;f.classList.remove("an")});z.addEventListener("mousemove",function(ev){tx=ev.clientX;ty=ev.clientY;if(!x&&!y){x=tx;y=ty}})})})()</script>'
 % (kopf(), ''.join('<div class="v13z" data-t><b>%s</b><span>%s</span>%s</div>' % (e(s['t']), e(s['s']), bild(s['b'], s['alt'], s['sw'], s['l'])) for s in S),
    ''.join(img(s['b'], s['alt'], s['l']) for s in S), knopf())))

# ------------------------------------------------------------------ 14 Das Magazin
F[14] = ('Das Magazin', 'Wie eine Doppelseite aus einem Magazin: oben ein breites Foto, darunter der Titel in grosser Zeile, dann der Text in drei Spalten mit feinen Linien, die fünf Schritte als Absätze.',
'''.av14 .v14h{aspect-ratio:21/9;max-height:62vh}
.av14 .v14h img{object-position:50% 12%}
.av14 .v14t{display:grid;grid-template-columns:1fr auto;gap:30px;align-items:end;margin-top:clamp(30px,3.4vw,50px);padding-bottom:clamp(18px,2vw,28px);border-bottom:1px solid var(--tinte)}
.av14 .v14t .t2{font-size:clamp(2.8rem,6vw,6.4rem);margin:0}
.av14 .v14t .t2 em{display:inline}
.av14 .v14t .kap{text-align:right;padding-bottom:12px}
.av14 .v14c{column-count:3;column-gap:clamp(30px,3.4vw,50px);column-rule:1px solid var(--linie-h);margin-top:clamp(26px,3vw,44px);font-size:clamp(.98rem,1.08vw,1.08rem);line-height:1.75}
.av14 .v14c p{break-inside:avoid;margin:0 0 18px}
.av14 .v14c p b{font-family:var(--serif);font-weight:400;font-size:1.5em;line-height:1.1;color:var(--berry);display:block;margin-bottom:6px}
.av14 .v14e{margin-top:clamp(40px,5vw,70px);text-align:center}
.av14 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av14 .v14h{aspect-ratio:4/5;max-height:none}.av14 .v14t{grid-template-columns:1fr}.av14 .v14t .kap{text-align:left}.av14 .v14c{column-count:1}}''',
lambda: sek('av14',
 '<div class="in"><div data-gruppe>%s</div><div class="v14t">%s%s</div><div class="v14c">%s</div><div class="v14e">%s</div></div>'
 % (bild('kirche.jpg', 'Angelina mit Flasche im Kirchenraum', 'v14h', '50% 12%'), titel('Bis zu deinem', 'Abend.'), kap(KAP),
    ''.join('<p data-t><b>%s</b>%s</p>' % (e(s['t']), e(s['s'])) for s in S), knopf())))

# ------------------------------------------------------------------ 15 Die Säulen
F[15] = ('Die Säulen', 'Fünf Fotos stehen Wand an Wand über die ganze Breite, ohne Fuge, jedes so hoch wie der Bildschirm. Der Titel läuft als stehende Zeile am Bildrand hinauf, der Satz liegt unten auf Papier.',
'''.av15{padding-bottom:0!important}
.av15 .v15{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:clamp(50px,5vw,80px);height:min(84vh,820px)}
.av15 .v15s{position:relative;overflow:hidden;background:var(--nacht2)}
.av15 .v15s img{width:100%;height:100%;object-fit:cover}
.av15 .v15s b{position:absolute;left:18px;bottom:18px;transform-origin:left bottom;transform:rotate(-90deg) translateY(100%);white-space:nowrap;font-family:var(--serif);font-weight:400;font-size:clamp(1.2rem,1.9vw,2rem);color:var(--weiss);text-shadow:0 1px 2px rgba(0,0,0,.4)}
.av15 .v15u{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));border-bottom:1px solid var(--linie-h)}
.av15 .v15u div{padding:clamp(18px,2vw,30px) clamp(14px,1.6vw,24px) clamp(18px,2vw,30px) 0;border-top:1px solid var(--linie-h);font-size:.9rem;line-height:1.5;color:color-mix(in srgb,var(--tinte) 76%,transparent)}
.av15 .v15u div+div{padding-left:clamp(14px,1.6vw,24px);border-left:1px solid var(--linie-h)}
.av15 .v15e{padding:clamp(50px,5vw,80px) 0 clamp(96px,9vw,150px);text-align:center}
.av15 .vx{display:block;margin-top:14px;color:var(--berry)}
@media (max-width:900px){.av15 .v15{grid-template-columns:1fr;height:auto}.av15 .v15s{aspect-ratio:4/5}.av15 .v15u{grid-template-columns:1fr}.av15 .v15u div+div{padding-left:0;border-left:0}}''',
lambda: sek('av15',
 '<div class="in">%s</div><div class="v15" data-gruppe>%s</div><div class="in"><div class="v15u">%s</div></div><div class="in v15e">%s</div>'
 % (kopf(), ''.join('<div class="v15s bi %s" style="border-radius:0;box-shadow:none">%s<b>%s</b></div>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['t'])) for s in S),
    ''.join('<div data-t>%s</div>' % e(s['s']) for s in S), knopf())))


# ------------------------------------------------------------------ Bau
src = open(os.path.join(W, 'index.html'), encoding='utf-8').read()
m = re.search(r'<section class="ab hell tap-h" id="ablauf">.*?</section>\n(?=<section class="ab dunkel tapete" id="angelina")', src, re.S)
assert m, 'Abschnitt #ablauf nicht gefunden'
heute = m.group(0).rstrip('\n')


def pfade(s):
    """Alle relativen Pfade zwei Ordner hoch (Kopie liegt in website/_varianten/ablauf-15/)."""
    def r(mm):
        v = mm.group(2)
        if re.match(r'(https?:|mailto:|#|data:|/|tel:)', v): return mm.group(0)
        return '%s="%s%s"' % (mm.group(1), PRE, v)
    s = re.sub(r'\b(src|href|poster)="([^"]+)"', r, s)
    return s.replace('url(bilder/', 'url(%sbilder/' % PRE)


N = sorted(F)
alle = [0] + N
for k, nr in enumerate(alle):
    if nr == 0:
        name, satz, css, teil = 'Heute', 'Der heutige Stand: die Karte in der Bildwand mit Fuge in Berry.', '', heute
    else:
        name, satz, css, fn = F[nr]; teil = fn()
    prev = 'v%02d.html#ablauf' % alle[k - 1]
    nxt = 'v%02d.html#ablauf' % alle[(k + 1) % len(alle)]
    s = src.replace(m.group(0).rstrip('\n'), teil)
    s = pfade(s)
    s = s.replace('<title>', '<title>%d · %s · ' % (nr, name))
    extra = '<style>\n.av .vx{color:var(--berry)}\n.js .av .da .bi img,.js .av13 .v13f img{transform:none}\n%s\n</style>\n' % css if css else ''
    s = s.replace('</head>', extra + '</head>')
    bl = ('<div class="blaettern" style="position:fixed;z-index:999;left:50%%;bottom:18px;transform:translateX(-50%%);display:flex;gap:4px;align-items:center;padding:6px;border-radius:99px;background:rgba(12,10,11,.9);color:#fff;font:500 13px/1 system-ui,sans-serif;box-shadow:0 10px 30px -10px #000;white-space:nowrap">'
          '<a href="%s" style="color:#fff;text-decoration:none;padding:10px 14px">&larr;</a><a href="index.html" style="color:#fff;text-decoration:none;padding:10px 10px;opacity:.8">%d · %s</a>'
          '<a href="%s" style="color:#0C0A0B;background:#fff;border-radius:99px;text-decoration:none;padding:10px 16px">Weiter &rarr;</a></div>'
          '<script>addEventListener("keydown",function(e){if(e.target.closest("input,textarea,select"))return;if(e.key=="ArrowRight")location="%s";if(e.key=="ArrowLeft")location="%s"})</script>') % (prev, nr, e(name), nxt, nxt, prev)
    s = s.replace('</body>', bl + '</body>')
    open(os.path.join(H, 'v%02d.html' % nr), 'w', encoding='utf-8').write(s)

rows = ''.join('<li><a href="v%02d.html#ablauf"><b>%d</b><span><strong>%s</strong>%s</span></a></li>' % (nr, nr, e('Heute' if nr == 0 else F[nr][0]), e('Der heutige Stand.' if nr == 0 else F[nr][1])) for nr in alle)
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write('''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Bis zu deinem Abend · 15 Fassungen · Angelina Strelow</title>
<style>body{margin:0;background:#F4EFEC;color:#1A1215;font:400 16px/1.5 system-ui,sans-serif;padding:60px 24px}main{max-width:820px;margin:0 auto}h1{font-weight:400;font-size:28px}p.s{color:#6b5f63}ul{list-style:none;padding:0;margin:30px 0 0}li a{display:grid;grid-template-columns:44px 1fr;gap:16px;align-items:start;padding:16px 0;border-top:1px solid rgba(26,18,21,.14);color:inherit;text-decoration:none}li:last-child a{border-bottom:1px solid rgba(26,18,21,.14)}li b{font-weight:500;color:#49202D;font-size:22px}li strong{display:block;font-weight:500}li span{color:#4a3f43}li a:hover strong{color:#49202D}</style></head>
<body><main><h1>Bis zu deinem Abend · 15 Fassungen</h1><p class="s">Der Ablauf in fünf Schritten. 0 = heutiger Stand. Auf jeder Fassung blättern die Pfeiltasten ← →.</p><ul>%s</ul></main></body></html>''' % rows)
print('gebaut:', len(alle), 'Fassungen')
