#!/usr/bin/env python3
"""Angelina Strelow · Der Abend · 15 Fassungen, 05.11.2026.
Robert: «Gib mir 15 alternative Visualisierungsmöglichkeiten für den Abschnitt … Das muss so zwei Abschnitte, das muss so eine
Story sein, die sich dann darüber zieht, über die beiden Abschnitte.» Jede Fassung: eine Kopie der echten Startseite, nur der
Abschnitt #abend getauscht; beide Bildschirme erzählen den Abend in Bensberg als eine Geschichte. 0 = heutiger Stand.
python3 bau.py → v00.html … v15.html + index.html. Öffnen: vNN.html#abend. Pfeiltasten ← → blättern."""
import html, os, re, sys
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(H, '..', '..'))
e = html.escape
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
PRE = '../../'


def img(b, alt, lage='50% 50%'):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s">' % (b, e(alt), w, h, lage)


def bild(b, alt, kl='', lage='50% 50%', zeile=''):
    z = '<figcaption><span class="kw">%s</span></figcaption>' % e(zeile) if zeile else ''
    return '<figure class="bi %s">%s%s</figure>' % (kl, img(b, alt, lage), z)


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t, kl=''): return '<p class="kap %s">%s</p>' % (kl, kw(t))
def kn(t, href='#anfrage', kl=''): return '<a class="kn %s" href="%s"><span>%s</span><i>%s</i></a>' % (kl, href, kw(t), PF)
def titel(a, b, tag='h2', kl='t2'):
    return '<%s class="%s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></%s>' % (tag, kl, e(a), e(b), tag)


KAP = 'Ein Abend in Bensberg · Dezember 2025'
P = 'Vom Sektempfang über ein Flying Buffet bis zum Drei-Gänge-Menü, liebevoll vom Gastgeber selbst zubereitet und begleitet von abgestimmten Weinen. Ein Abend in den eigenen vier Wänden, ganz ohne Stress.'
KNOPF = '<div class="knr">%s</div>' % kn('Deinen Abend anfragen')

# Die Stationen des Abends (Wortlaut aus ihrem Material: Sektempfang, Flying Buffet, Sitzordnung als Memory-Spiel, Drei Gänge vom Gastgeber gekocht, Weinbegleitung)
ST = [
    dict(b='hintergrund.jpg', alt='Angelina öffnet eine Flasche beim Empfang', n='Der Empfang', s='Sektempfang. Deine Gäste kommen an.', l='45% 40%', sw=''),
    dict(b='p150.jpg', alt='Die gedeckte Tafel', n='Die Tafel', s='Flying Buffet, dann die Sitzordnung als Memory-Spiel.', l='50% 50%', sw='sw'),
    dict(b='p140.jpg', alt='Angelina bringt den Gang an den Tisch', n='Der Gang', s='Drei Gänge, vom Gastgeber selbst gekocht.', l='50% 30%', sw=''),
    dict(b='p136.jpg', alt='Angelina schenkt am Tisch nach', n='Nachschenken', s='Begleitet von abgestimmten Weinen. Du bleibst sitzen.', l='50% 40%', sw=''),
    dict(b='kerze.jpg', alt='Die letzte Kerze', n='Die letzte Kerze', s='Ein Abend in den eigenen vier Wänden, ganz ohne Stress.', l='50% 40%', sw=''),
]
LEAD = ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 30%')


def karte(kl='', extra=''):
    return '<div class="%s">%s%s<p class="lt2">%s</p>%s%s</div>' % (kl, kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P), extra, KNOPF)


def sek(kl, inner, id_='abend'):
    return '<section class="ab hell tap-h av %s" id="%s">\n%s\n</section>' % (kl, id_, inner)


F = {}  # nr -> (name, satz, css, html)

# ------------------------------------------------------------------ 01 Nachschenken
F[1] = ('Nachschenken', 'Ihre eigene Bewegung: Jedes Bild steigt in seinem stehenden Rahmen von unten herauf wie Wein ins Glas und hält knapp unter dem Rand. Erst eines, dann der ganze Abend in fünf Gläsern.',
'''.av01 .v1a{display:grid;grid-template-columns:1fr .78fr;gap:clamp(30px,5vw,80px);align-items:center;min-height:min(84vh,820px)}
.av01 .v1k{padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.av01 .v1k .t2{font-size:clamp(2.4rem,3.8vw,3.9rem)}
.v1g{margin:0;position:relative;display:flex;flex-direction:column;border-radius:var(--r);background:var(--creme);box-shadow:inset 0 0 0 1px var(--linie-h),var(--schatten);padding:clamp(26px,2.6vw,40px) 10px 10px}
.v1g__b{position:relative;overflow:hidden;border-radius:calc(var(--r) - 6px);aspect-ratio:4/5;background:var(--creme)}
.v1g__b img{width:100%;height:100%;object-fit:cover;display:block}
.v1g__b::after{content:'';position:absolute;inset:0;border-radius:inherit;box-shadow:inset 0 0 0 1px var(--linie-h);pointer-events:none}
.v1g--eins{width:min(100%,440px);margin-left:auto}
.v1g figcaption{padding:16px 10px 8px;text-align:center}
.v1g figcaption b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.1rem,1.3vw,1.3rem);line-height:1.15}
.v1g figcaption span{display:block;margin-top:6px;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av01 .v1b{margin-top:clamp(80px,9vw,140px)}
.av01 .v1z{text-align:center;max-width:60ch;margin:0 auto clamp(30px,4vw,56px);font-family:var(--serif);font-size:clamp(1.5rem,2.3vw,2.3rem);line-height:1.2}
.av01 .v1z em{color:var(--berry);font-style:italic}
.v1r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,1.4vw,18px);align-items:end}
.js .av01 [data-gruppe]>*{transform:none}
.js .av01 .v1g__b img{transform:translateY(102%) scale(1.06);transition:transform 2s var(--e1);transition-delay:calc(var(--k,0) * 220ms + .1s)}
.js .av01 .da .v1g__b img{transform:none}
@media (max-width:900px){.av01 .v1a{grid-template-columns:1fr}.v1g--eins{margin:0 auto}.v1r{grid-template-columns:1fr 1fr}.v1r>:last-child{grid-column:1/3}}''',
lambda: sek('av01',
 '<div class="in v1a"><div data-gruppe>%s</div><div data-gruppe><figure class="v1g v1g--eins"><div class="v1g__b">%s</div><figcaption><b>Der Wein wird nachgeschenkt.</b><span>Bis der letzte Gang auf dem Tisch steht.</span></figcaption></figure></div></div>'
 % (karte('v1k'), img(*LEAD)) +
 '<div class="in v1b"><p class="v1z" data-t>Ein Abend füllt sich Glas für Glas. <em>Du hältst keins davon.</em></p><div class="v1r" data-gruppe>%s</div></div>'
 % ''.join('<figure class="v1g %s"><div class="v1g__b">%s</div><figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for s in ST)))

# ------------------------------------------------------------------ 02 Ein Satz, zwei Bildschirme
F[2] = ('Ein Satz, zwei Bildschirme', 'Ihr Satz wird zum Bauplan: «Dein Abend.» füllt den ersten Bildschirm mit den Gästen, «Mein Service.» den zweiten mit ihrer Arbeit. Nur Schrift und Foto, nichts dazwischen.',
'''.av02 .v2t{font-family:var(--serif);font-weight:400;font-size:clamp(4rem,10.5vw,11rem);line-height:.95;letter-spacing:-.01em;color:var(--tinte);margin-top:18px}
.av02 .v2t em{font-style:italic;color:var(--berry)}
.av02 .v2a{display:grid;grid-template-columns:1.15fr .85fr;gap:clamp(30px,5vw,80px);align-items:center;min-height:min(88vh,880px)}
.av02 .v2a .bi{aspect-ratio:4/5;width:min(100%,520px);margin-left:auto}
.av02 .v2u{max-width:40ch;margin-top:clamp(20px,2.4vw,34px);font-size:clamp(1.05rem,1.3vw,1.25rem);line-height:1.6;color:color-mix(in srgb,var(--tinte) 80%,transparent)}
.av02 .v2b{margin-top:clamp(90px,11vw,170px);text-align:right}
.av02 .v2r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(10px,1.4vw,18px);margin-top:clamp(34px,4vw,60px);text-align:left}
.av02 .v2r .bi{aspect-ratio:4/5}
.av02 .v2r b{display:block;margin-top:12px;font-family:var(--serif);font-weight:400;font-size:clamp(1rem,1.2vw,1.2rem)}
.av02 .v2r span{display:block;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av02 .v2e{display:flex;justify-content:flex-end;align-items:end;gap:40px;margin-top:clamp(34px,4vw,60px)}
.av02 .v2e p{max-width:56ch;text-align:left}
.av02 .v2e .knr{margin:0}
@media (max-width:900px){.av02 .v2a{grid-template-columns:1fr}.av02 .v2a .bi{margin:0}.av02 .v2r{grid-template-columns:1fr 1fr}.av02 .v2r>:last-child{grid-column:1/3}.av02 .v2e{flex-direction:column;align-items:flex-start}}''',
lambda: sek('av02',
 '<div class="in v2a"><div>%s<h2 class="v2t" data-titel><span class="z"><span>Dein</span></span><span class="z"><span>Abend.</span></span></h2><p class="v2u" data-t>Du sitzt mit deinen Gästen am Tisch und führst deine Gespräche.</p></div><div data-gruppe>%s</div></div>'
 % (kap(KAP), bild('p136.jpg', 'Angelina schenkt am Tisch nach', '', '50% 40%')) +
 '<div class="in v2b"><h2 class="v2t" data-titel><span class="z"><span><em>Mein</em></span></span><span class="z"><span><em>Service.</em></span></span></h2><div class="v2r" data-gruppe>%s</div><div class="v2e"><p class="lt2" data-t>%s</p>%s</div></div>'
 % (''.join('<div><figure class="bi %s">%s</figure><b>%s</b><span>%s</span></div>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for s in [ST[0], ST[1], ST[2], dict(ST[3], b='p156.jpg', alt='Einschenken', sw='sw', l='50% 40%'), ST[4]]), e(P), KNOPF)))

# ------------------------------------------------------------------ 03 Du / Ich
F[3] = ('Du und ich', 'Zwei Spalten über beide Bildschirme, dazwischen eine feine Linie: links, was du tust (nur Sätze, gross), rechts, was sie tut (nur Fotos). Zwei Rollen, ein Abend.',
'''.av03 .v3{display:grid;grid-template-columns:1fr 1px 1fr;gap:0 clamp(30px,4.5vw,72px)}
.av03 .v3__l{background:var(--linie-h)}
.av03 .v3h{font-family:var(--serif);font-weight:400;font-size:clamp(2.6rem,4.6vw,4.8rem);line-height:1;margin-top:14px}
.av03 .v3h em{font-style:italic;color:var(--berry)}
.av03 .v3du .bi{aspect-ratio:4/5;margin-top:clamp(30px,3.4vw,50px);width:min(100%,460px)}
.av03 .v3ich .bi{aspect-ratio:4/5;margin-top:clamp(30px,3.4vw,50px);width:min(100%,460px);margin-left:auto}
.av03 .v3m{grid-column:1/4;display:grid;grid-template-columns:1fr 1px 1fr;gap:0 clamp(30px,4.5vw,72px);margin-top:clamp(50px,6vw,90px)}
.av03 .v3m>i{background:var(--linie-h)}
.av03 .v3m>div{display:flex;flex-direction:column;justify-content:center;font-family:var(--serif);font-size:clamp(2rem,3.4vw,3.6rem);line-height:1.08;padding:clamp(20px,2.4vw,36px) 0}
.av03 .v3m>div em{color:var(--berry);font-style:italic}
.av03 .v3m>div small{display:block;margin-top:14px;font:400 .95rem/1.5 var(--sans);color:color-mix(in srgb,var(--tinte) 66%,transparent);max-width:34ch}
.av03 .v3m figure{margin:0;width:min(100%,400px);margin-left:auto;padding:clamp(10px,1.2vw,18px) 0}
.av03 .v3m figure:nth-child(3n) .bi{aspect-ratio:4/4.6}
.av03 .v3m figure b{display:block;margin-top:10px;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem)}
.av03 .v3f b{display:block;margin-top:12px;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem)}
.av03 .v3f span{display:block;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av03 .v3e{text-align:center;margin-top:clamp(50px,6vw,90px)}
.av03 .v3e p{max-width:60ch;margin:0 auto}
.av03 .v3e .knr{justify-content:center}
@media (max-width:900px){.av03 .v3,.av03 .v3m{grid-template-columns:1fr}.av03 .v3__l,.av03 .v3m>i{display:none}.av03 .v3ich{margin-top:60px}.av03 .v3ich .bi,.av03 .v3m figure{margin-left:0}.av03 .v3m{grid-column:1}}''',
lambda: sek('av03',
 '<div class="in"><div class="v3"><div class="v3du">%s<h2 class="v3h" data-titel><span class="z"><span>Dein Abend.</span></span></h2><div data-gruppe>%s</div></div><div class="v3__l"></div><div class="v3ich">%s<h2 class="v3h" data-titel><span class="z"><span><em>Mein Service.</em></span></span></h2><div data-gruppe>%s</div></div><div class="v3m">%s</div></div><div class="v3e"><p class="lt2" data-t>%s</p>%s</div></div>'
 % (kap('Du'), bild('p136.jpg', 'Du sitzt mit deinen Gästen am Tisch', '', '50% 40%'),
    kap('Ich'), bild(*LEAD[:2], kl='', lage=LEAD[2]),
    ''.join('<div data-t>%s<small>%s</small></div><i></i><figure data-gruppe><div class="bi %s">%s</div><b>%s</b></figure>' % (t, e(s['s']), s['sw'], img(s['b'], s['alt'], s['l']), e(s['n'])) for t, s in zip(['Du lädst ein.', 'Du sitzt am Tisch.', 'Du führst deine Gespräche.', 'Du geniesst den Moment.', '<em>Du bleibst sitzen.</em>'], [ST[0], ST[1], ST[2], dict(ST[3], b='p156.jpg', alt='Einschenken', sw='sw', l='50% 40%'), ST[4]])),
    e(P), KNOPF)))

# ------------------------------------------------------------------ 04 Die Säule
F[4] = ('Die Säule', 'Ein einziges stehendes Bild, zwei Bildschirme lang: die fünf Momente des Abends Wand an Wand übereinander in einer Säule rechts. Links läuft der Text an ihr herunter, Station für Station.',
'''.av04 .v4{display:grid;grid-template-columns:1fr 46%;gap:0 clamp(30px,5vw,80px);grid-auto-rows:auto}
.av04 .v4k{grid-column:1;grid-row:1;align-self:center;padding-right:clamp(0px,2vw,30px)}
.av04 .v4k .t2{font-size:clamp(2.6rem,4.2vw,4.4rem)}
.av04 .v4s{grid-column:2;grid-row:1/7;display:flex;flex-direction:column;border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten);background:var(--nacht2)}
.av04 .v4s figure{margin:0;flex:0 0 auto;aspect-ratio:4/3.3;overflow:hidden}
.av04 .v4s img{width:100%;height:100%;object-fit:cover;display:block}
.av04 .v4c{grid-column:1;display:flex;flex-direction:column;justify-content:center;padding:clamp(24px,3vw,44px) 0;border-top:1px solid var(--linie-h)}
.av04 .v4c:nth-child(2){border-top:0;margin-top:clamp(40px,5vw,80px)}
.av04 .v4c i{display:block;font-style:normal;color:var(--berry);font-family:var(--serif);font-size:clamp(2.4rem,4vw,4.4rem);line-height:1}
.av04 .v4c b{display:block;margin-top:10px;font-family:var(--serif);font-weight:400;font-size:clamp(1.6rem,2.4vw,2.5rem);line-height:1.1}
.av04 .v4c p{margin-top:10px;max-width:40ch;color:color-mix(in srgb,var(--tinte) 76%,transparent)}
.av04 .v4e{grid-column:1;padding-top:clamp(30px,3vw,44px)}
.js .av04 .v4s img{transform:scale(1.1);transition:transform 2.6s var(--e1)}
.js .av04 .v4s.da img{transform:none}
@media (max-width:900px){.av04 .v4{grid-template-columns:1fr}.av04 .v4s{grid-column:1;grid-row:auto;margin-top:30px}.av04 .v4c{grid-column:1}.av04 .v4c:nth-child(2){margin-top:30px}}''',
lambda: sek('av04',
 '<div class="in"><div class="v4"><div class="v4k">%s</div>%s<div class="v4s" data-gruppe>%s</div><div class="v4e">%s</div></div></div>'
 % ('%s%s<p class="lt2" data-t>%s</p>' % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P)),
    ''.join('<div class="v4c" data-t><i>%s</i><b>%s</b><p>%s</p></div>' % (['I', 'II', 'III', 'IV', 'V'][i], e(s['n']), e(s['s'])) for i, s in enumerate(ST)),
    ''.join('<figure class="%s">%s</figure>' % (s['sw'], img(s['b'], s['alt'], s['l'])) for s in ST), KNOPF)))

# ------------------------------------------------------------------ 05 Die Treppe
F[5] = ('Die Treppe', 'Der Abend geht die Treppe hinunter: fünf Bilder steigen schräg von links oben nach rechts unten über beide Bildschirme, oben rechts die Karte, unten links der Schlusssatz.',
'''.av05 .v5{position:relative;height:clamp(1250px,128vw,1700px)}
.av05 .v5 .bi{position:absolute;width:24%;aspect-ratio:4/5}
.av05 .v5s1{left:0;top:0}.av05 .v5s2{left:19%;top:18%}.av05 .v5s3{left:38%;top:36%}.av05 .v5s4{left:57%;top:54%}.av05 .v5s5{left:76%;top:72%}
.av05 .v5k{position:absolute;right:0;top:0;width:min(520px,38%);padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.av05 .v5k .t2{font-size:clamp(2.2rem,3.4vw,3.5rem)}
.av05 .v5e{position:absolute;left:0;bottom:2%;width:min(520px,44%)}
.av05 .v5e p{font-family:var(--serif);font-size:clamp(2.4rem,4.4vw,4.6rem);line-height:1.04}
.av05 .v5e em{color:var(--berry);font-style:italic}
@media (max-width:900px){.av05 .v5{height:auto;display:grid;gap:18px}.av05 .v5k,.av05 .v5e{position:static;width:100%}.av05 .v5 .bi{position:relative;left:auto;top:auto;width:100%}.av05 .v5k{order:-1}}''',
lambda: sek('av05',
 '<div class="in"><div class="v5"><div data-gruppe>%s</div><div data-gruppe>%s</div><div class="v5e"><p data-titel><span class="z"><span>Du bleibst sitzen.</span></span><span class="z"><span><em>Der Abend geht weiter.</em></span></span></p>%s</div></div></div>'
 % (karte('v5k'), ''.join(bild(s['b'], s['alt'], 'v5s%d %s' % (i + 1, s['sw']), s['l'], s['n']) for i, s in enumerate(ST)), KNOPF)))

# ------------------------------------------------------------------ 06 Es wird Nacht
F[6] = ('Es wird Nacht', 'Die Seite selbst erzählt die Zeit: Der Empfang liegt im Hellen, über den zweiten Bildschirm wird das Papier zur Nacht, am Ende brennt nur noch die letzte Kerze.',
'''.av06{background-image:linear-gradient(180deg,var(--papier) 0%,var(--papier) 36%,var(--night) 50%,var(--night) 100%)!important;background-size:auto!important}
.av06 .v6a{display:grid;grid-template-columns:.8fr 1.2fr .8fr;gap:clamp(18px,2.4vw,36px);align-items:center}
.av06 .v6a .bi{aspect-ratio:4/5}
.av06 .v6k{text-align:center;padding:clamp(30px,3.4vw,52px) clamp(20px,2.6vw,44px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.av06 .v6k .t2{font-size:clamp(2.2rem,3.4vw,3.5rem)}.av06 .v6k .t2 em{display:block}
.av06 .v6k .knr{justify-content:center}
.av06 .v6a .bi:first-child{margin-top:14%}.av06 .v6a .bi:last-child{margin-top:-14%}
.av06 .v6b{margin-top:clamp(200px,24vw,360px);color:var(--weiss)}
.av06 .v6b .kap{color:var(--sand);text-align:center}
.av06 .v6t{font-family:var(--serif);font-weight:400;font-size:clamp(2.8rem,5vw,5.2rem);line-height:1.02;text-align:center;margin-top:14px;color:var(--weiss)}
.av06 .v6t em{color:var(--sand);font-style:italic}
.av06 .v6r{display:grid;grid-template-columns:1fr 1.3fr 1fr;gap:clamp(14px,2vw,30px);align-items:end;margin-top:clamp(40px,5vw,70px)}
.av06 .v6r .bi{aspect-ratio:4/5}.av06 .v6r>:nth-child(2) .bi{aspect-ratio:4/5.4}
.av06 .v6r b{display:block;margin-top:14px;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem);color:var(--weiss)}
.av06 .v6r span{display:block;font-size:.84rem;line-height:1.45;color:var(--sand)}
.av06 .v6e{text-align:center;max-width:52ch;margin:clamp(40px,5vw,70px) auto 0;font-family:var(--serif);font-size:clamp(1.4rem,2vw,2rem);line-height:1.25;color:var(--sand)}
@media (max-width:900px){.av06 .v6a,.av06 .v6r{grid-template-columns:1fr}.av06 .v6a .bi{margin:0!important}.av06 .v6k{order:-1}}''',
lambda: sek('av06',
 '<div class="in v6a"><div data-gruppe>%s</div><div data-gruppe>%s</div><div data-gruppe>%s</div></div>'
 % (bild('hintergrund.jpg', 'Angelina öffnet eine Flasche beim Empfang', '', '45% 40%', 'Der Empfang'), karte('v6k'), bild('p140.jpg', 'Der Gang kommt an den Tisch', '', '50% 30%', 'Der Gang')) +
 '<div class="in v6b">%s<h3 class="v6t" data-titel><span class="z"><span>Später am Abend.</span></span><span class="z"><span><em>Du bleibst sitzen.</em></span></span></h3><div class="v6r" data-gruppe>%s</div><p class="v6e" data-t>Begleitet von abgestimmten Weinen, bis die letzte Kerze brennt. Ein Abend in den eigenen vier Wänden, ganz ohne Stress.</p></div>'
 % (kap('Der Abend wird Nacht'), ''.join('<div><figure class="bi %s">%s</figure><b>%s</b><span>%s</span></div>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for s in [dict(ST[3], b='p156.jpg', alt='Einschenken', sw='sw', l='50% 40%', n='Der Wein', s='Begleitet von abgestimmten Weinen.'), dict(ST[3], n='Du bleibst sitzen', s='Ich schenke nach, du führst deine Gespräche.'), dict(ST[4], b='p132.jpg', alt='Ein Glas im Kerzenlicht', s='Bis die letzte Kerze brennt.')]))))

# ------------------------------------------------------------------ 07 Die Spur
F[7] = ('Die Spur', 'Angelinas Weg durch den Abend als gezeichnete Linie in ihrem Rahmenstrich: von der Tür zur Tafel, zur Küche und zurück. Die Linie zeichnet sich beim Hereinkommen, die Momente liegen an ihr.',
'''.av07 .v7a{display:grid;grid-template-columns:1fr .8fr;gap:clamp(30px,5vw,80px);align-items:center}
.av07 .v7a .bi{aspect-ratio:4/5;width:min(100%,460px);margin-left:auto}
.av07 .v7k .t2{font-size:clamp(2.6rem,4.2vw,4.4rem)}
.av07 .v7b{position:relative;height:clamp(1000px,92vw,1240px);margin-top:clamp(70px,8vw,120px)}
.av07 .v7b>svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.av07 .v7b>svg path{fill:none;stroke:var(--berry);stroke-width:1.5;vector-effect:non-scaling-stroke;stroke-dasharray:4000;stroke-dashoffset:4000;transition:stroke-dashoffset 3.6s cubic-bezier(.4,0,.2,1)}
.av07 .v7b.da>svg path{stroke-dashoffset:0}
.av07 .v7b>svg circle{fill:var(--papier);stroke:var(--berry);stroke-width:1.5;vector-effect:non-scaling-stroke}
.av07 .v7b .bi{position:absolute;width:22%;aspect-ratio:4/5;transform:translate(-50%,-50%)}
.av07 .v7p1{left:13%;top:16%}.av07 .v7p2{left:42%;top:30%}.av07 .v7p3{left:74%;top:40%}.av07 .v7p4{left:44%;top:70%}.av07 .v7p5{left:84%;top:84%}
.av07 .v7w{position:absolute;left:4%;top:54%;width:min(360px,30%);font-family:var(--serif);font-size:clamp(1.5rem,2.3vw,2.3rem);line-height:1.2}
.av07 .v7w em{color:var(--berry);font-style:italic}
.av07 .v7w .knr{margin-top:22px;font:400 17px/1.72 var(--sans)}
.js .av07 .v7b [data-gruppe]>*{transform:translate(-50%,-50%) translateY(56px) scale(.97)}
.js .av07 .v7b [data-gruppe].da>*{transform:translate(-50%,-50%)}
@media (max-width:900px){.av07 .v7a{grid-template-columns:1fr}.av07 .v7a .bi{margin:0}.av07 .v7b{height:auto;display:grid;gap:18px}.av07 .v7b svg{display:none}.av07 .v7w{position:static;width:100%}.av07 .v7b .bi{position:relative;left:auto;top:auto;width:100%;transform:none!important}}''',
lambda: sek('av07',
 '<div class="in v7a"><div class="v7k">%s%s<p class="lt2" data-t>%s</p></div><div data-gruppe>%s</div></div>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P), bild(*LEAD[:2], kl='', lage=LEAD[2])) +
 '<div class="in"><div class="v7b" data-gruppe><svg viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true"><path d="M130 160 C 240 110, 330 220, 420 300 S 640 360, 740 400 S 620 620, 440 700 S 760 790, 840 840"/><circle cx="130" cy="160" r="5"/><circle cx="420" cy="300" r="5"/><circle cx="740" cy="400" r="5"/><circle cx="440" cy="700" r="5"/><circle cx="840" cy="840" r="5"/></svg>%s<div class="v7w"><p data-t>Von der Tür zur Tafel, zur Küche und zurück. <em>Du merkst davon nichts.</em></p>%s</div></div></div>'
 % (''.join(bild(s['b'], s['alt'], 'v7p%d %s' % (i + 1, s['sw']), s['l'], s['n']) for i, s in enumerate(ST)), KNOPF)))

# ------------------------------------------------------------------ 08 Der Fächer
F[8] = ('Der Fächer', 'Die fünf Momente liegen wie Karten in einer Hand: gestapelt, beim Hereinkommen fächern sie auf. Oben die Karte, unten der Fächer, darunter die Namen.',
'''.av08 .v8k{text-align:center;max-width:62ch;margin:0 auto}
.av08 .v8k .t2 em{display:block}.av08 .v8k .lt2{margin-left:auto;margin-right:auto}.av08 .v8k .knr{justify-content:center}
.av08 .v8f{position:relative;height:clamp(520px,44vw,640px);margin-top:clamp(70px,8vw,120px)}
.av08 .v8f .bi{position:absolute;left:50%;bottom:0;width:min(26%,320px);aspect-ratio:4/5;transform-origin:50% 118%;transform:translateX(-50%) rotate(var(--w));transition:transform 2.2s var(--e1);transition-delay:calc(var(--k,0) * 60ms)}
.av08 .v8f .bi:nth-child(1){--w:-30deg}.av08 .v8f .bi:nth-child(2){--w:-15deg}.av08 .v8f .bi:nth-child(3){--w:0deg}.av08 .v8f .bi:nth-child(4){--w:15deg}.av08 .v8f .bi:nth-child(5){--w:30deg}
.js .av08 .v8f[data-gruppe]>*{transform:translateX(-50%) rotate(0deg) translateY(40px)}
.js .av08 .v8f[data-gruppe].da>*{transform:translateX(-50%) rotate(var(--w))}
.av08 .v8n{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin-top:clamp(40px,5vw,70px);text-align:center;border-top:1px solid var(--linie-h);padding-top:clamp(24px,3vw,40px)}
.av08 .v8n b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem)}
.av08 .v8n span{display:block;margin-top:6px;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
@media (max-width:900px){.av08 .v8f{height:auto;display:grid;gap:14px}.av08 .v8f .bi{position:static;width:100%;transform:none!important}.av08 .v8n{grid-template-columns:1fr 1fr}}''',
lambda: sek('av08',
 '<div class="in"><div class="v8k">%s%s<p class="lt2" data-t>%s</p></div><div class="v8f" data-gruppe>%s</div><div class="v8n" data-gruppe>%s</div><div class="knr knr--mitte">%s</div></div>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P),
    ''.join(bild(s['b'], s['alt'], s['sw'], s['l']) for s in ST),
    ''.join('<div><b>%s</b><span>%s</span></div>' % (e(s['n']), e(s['s'])) for s in ST), kn('Deinen Abend anfragen'))))

# ------------------------------------------------------------------ 09 Das Laufband
F[9] = ('Der Abend zieht vorbei', 'Du sitzt, der Abend läuft an dir vorbei: ein breites Band mit den Momenten, das langsam und ohne Ende wandert. Oben die Karte, darunter das Band, zum Schluss ein Satz.',
'''.av09 .v9k{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,80px);align-items:end}
.av09 .v9k .t2{font-size:clamp(3rem,5.4vw,5.6rem)}
.av09 .v9b{overflow:hidden;margin-top:clamp(60px,7vw,110px);padding:10px 0 30px}
.av09 .v9t{display:flex;width:max-content;animation:v9lauf 60s linear infinite}
.av09 .v9b.still .v9t{animation-play-state:paused}
.av09 .v9t>div{flex:0 0 auto;width:clamp(220px,24vw,340px);margin-right:clamp(14px,1.6vw,24px)}
.av09 .v9t .bi{aspect-ratio:4/5}
.av09 .v9t b{display:block;margin-top:12px;font-family:var(--serif);font-weight:400;font-size:clamp(1rem,1.2vw,1.2rem)}
.av09 .v9t span{display:block;font-size:.82rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
@keyframes v9lauf{to{transform:translateX(-50%)}}
.av09 .v9e{display:grid;grid-template-columns:1fr auto;gap:40px;align-items:center;margin-top:clamp(30px,4vw,60px);border-top:1px solid var(--linie-h);padding-top:clamp(24px,3vw,40px)}
.av09 .v9e p{font-family:var(--serif);font-size:clamp(1.6rem,2.6vw,2.7rem);line-height:1.15;max-width:30ch}
.av09 .v9e em{color:var(--berry);font-style:italic}
.av09 .v9e .knr{margin:0}
@media (max-width:900px){.av09 .v9k,.av09 .v9e{grid-template-columns:1fr}}''',
lambda: sek('av09',
 '<div class="in v9k"><div>%s%s</div><div><p class="lt2" data-t>%s</p></div></div>' % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P)) +
 '<div class="v9b" data-laufband><div class="v9t">%s</div></div>' % (2 * ''.join('<div><figure class="bi %s">%s</figure><b>%s</b><span>%s</span></div>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for s in [ST[0], ST[1], ST[2], dict(b='p156.jpg', alt='Einschenken', n='Der Wein', s='Begleitet von abgestimmten Weinen.', l='50% 40%', sw='sw'), ST[3], ST[4], dict(b='p155.jpg', alt='Angelina im Hintergrund', n='Im Hintergrund', s='Vorausschauend und diskret.', l='50% 40%', sw='sw')])) +
 '<div class="in v9e"><p data-t>Du bleibst sitzen. <em>Der Abend läuft an dir vorbei, ohne dass du aufstehst.</em></p>%s</div>' % KNOPF))

# ------------------------------------------------------------------ 10 Bühne mit Abzügen
F[10] = ('Bühne mit Abzügen', 'Eine grosse Bühne über den ersten Bildschirm, darunter fünf Abzüge: Ein Klick holt den Moment auf die Bühne, der Name darunter wechselt mit. Die Karte liegt auf der Bühne.',
'''.av10 .v10s{position:relative;border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten);background:var(--nacht2);aspect-ratio:3/2}
.av10 .v10s img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:0;transition:opacity 1s var(--e1)}
.av10 .v10s img.an{opacity:1}
.av10 .v10s .v10n{position:absolute;right:clamp(18px,2.4vw,36px);bottom:clamp(18px,2.4vw,36px);padding:12px 18px 10px;border-radius:10px;background:color-mix(in srgb,var(--creme) 94%,transparent);color:var(--tinte);font-family:var(--serif);font-size:clamp(1.1rem,1.5vw,1.5rem)}
.av10 .v10k{position:relative;z-index:2;width:min(560px,46%);margin:clamp(-120px,-9vw,-60px) 0 0 clamp(20px,3vw,50px);padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.av10 .v10k .t2{font-size:clamp(2.2rem,3.4vw,3.5rem)}
.av10 .v10a{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(12px,1.6vw,22px);margin-top:clamp(50px,6vw,90px)}
.av10 .v10a button{all:unset;cursor:pointer;display:block;text-align:left}
.av10 .v10a .bi{aspect-ratio:4/5}
.av10 .v10a b{display:block;margin-top:12px;padding-bottom:8px;font-family:var(--serif);font-weight:400;font-size:clamp(1rem,1.2vw,1.2rem);border-bottom:2px solid transparent;transition:border-color .4s}
.av10 .v10a button.an b{border-color:var(--berry)}
.av10 .v10a span{display:block;font-size:.82rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av10 .v10h{text-align:center;margin-top:clamp(20px,2.4vw,34px);color:color-mix(in srgb,var(--tinte) 60%,transparent)}
@media (max-width:900px){.av10 .v10s{aspect-ratio:4/5}.av10 .v10k{width:auto;margin:-40px 10px 0}.av10 .v10a{grid-template-columns:1fr 1fr}}''',
lambda: sek('av10',
 '<div class="in"><div class="v10s" data-gruppe>%s<div class="v10n" data-name>%s</div></div><div data-gruppe>%s</div><div class="v10a" data-gruppe>%s</div><p class="v10h">%s</p></div><script>(function(){var s=document.querySelector(".av10 .v10s"),n=s.querySelector("[data-name]"),bs=[].slice.call(document.querySelectorAll(".av10 .v10a button"));bs.forEach(function(b,i){b.addEventListener("click",function(){bs.forEach(function(x){x.classList.remove("an")});[].slice.call(s.querySelectorAll("img")).forEach(function(im){im.classList.remove("an")});b.classList.add("an");s.querySelectorAll("img")[i].classList.add("an");n.textContent=b.getAttribute("data-n")})})})()</script>'
 % (''.join('<img src="bilder/%s" alt="%s" loading="lazy" decoding="async" class="%s" style="object-position:%s">' % (s['b'], e(s['alt']), 'an' if i == 0 else '', l) for i, (s, l) in enumerate(zip(ST, ['50% 26%', '50% 60%', '50% 30%', '50% 42%', '50% 45%']))),
    e(ST[0]['n']), karte('v10k'),
    ''.join('<button type="button" class="%s" data-n="%s"><figure class="bi %s">%s</figure><b>%s</b><span>%s</span></button>' % ('an' if i == 0 else '', e(s['n']), s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for i, s in enumerate(ST)),
    kw('Einen Moment antippen, er kommt auf die Bühne'))))

# ------------------------------------------------------------------ 11 Die Rauten
F[11] = ('Die Rauten', 'Das Rautengitter aus ihrer Fliege wird zum Bildträger: erst eine grosse Raute neben der Karte, dann ein Gitter aus fünf Rauten, in dem jeder Moment seinen Platz hat.',
'''.av11 .v11a{display:grid;grid-template-columns:1fr .9fr;gap:clamp(30px,5vw,80px);align-items:center}
.av11 .v11a .v11d{width:min(100%,560px);margin-left:auto}
.av11 .v11k .t2{font-size:clamp(2.6rem,4.2vw,4.4rem)}
.av11 .v11d{position:relative;aspect-ratio:1;clip-path:polygon(50% 0,100% 50%,50% 100%,0 50%);overflow:hidden;background:var(--nacht2)}
.av11 .v11d img{width:100%;height:100%;object-fit:cover;display:block}
.av11 .v11l{position:relative;aspect-ratio:1000/560;margin-top:clamp(70px,8vw,120px)}
.av11 .v11l .v11d{position:absolute;width:30%}
.av11 .v11r1{left:10%;top:0}.av11 .v11r2{left:40%;top:0}.av11 .v11r3{left:70%;top:0}.av11 .v11r4{left:25%;top:26.8%}.av11 .v11r5{left:55%;top:26.8%}
.av11 .v11l figcaption{position:absolute;left:0;right:0;bottom:-8px;text-align:center}
.av11 .v11l figure{margin:0}
.av11 .v11n{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:18px;margin-top:clamp(30px,4vw,60px);text-align:center}
.av11 .v11n b{display:block;font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem)}
.av11 .v11n span{display:block;margin-top:6px;font-size:.84rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av11 .v11n i{display:block;width:10px;height:10px;margin:0 auto 10px;background:var(--berry);transform:rotate(45deg)}
.js .av11 .v11d img{transform:scale(1.12);transition:transform 2.6s var(--e1)}
.js .av11 .da .v11d img{transform:none}
.av11 .v11e{display:flex;justify-content:center;margin-top:clamp(30px,4vw,50px)}
@media (max-width:900px){.av11 .v11a{grid-template-columns:1fr}.av11 .v11a .v11d{margin:0}.av11 .v11l{aspect-ratio:auto;display:grid;grid-template-columns:1fr 1fr;gap:10px}.av11 .v11l .v11d{position:static;width:100%}.av11 .v11n{grid-template-columns:1fr 1fr}}''',
lambda: sek('av11',
 '<div class="in v11a"><div class="v11k">%s%s<p class="lt2" data-t>%s</p></div><div data-gruppe><div class="v11d">%s</div></div></div>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P), img(*LEAD)) +
 '<div class="in"><div class="v11l" data-gruppe>%s</div><div class="v11n" data-gruppe>%s</div><div class="v11e">%s</div></div>'
 % (''.join('<div class="v11d v11r%d %s">%s</div>' % (i + 1, s['sw'], img(s['b'], s['alt'], s['l'])) for i, s in enumerate(ST)),
    ''.join('<div><i></i><b>%s</b><span>%s</span></div>' % (e(s['n']), e(s['s'])) for s in ST), kn('Deinen Abend anfragen'))))

# ------------------------------------------------------------------ 12 Vom Detail zum Raum
F[12] = ('Vom Detail zum Raum', 'Erst das kleinste Detail, dann der ganze Raum: ein Glas im Kerzenlicht unter dem grossen Titel, darunter das Bild vom Tisch mit Punkten, die beim Antippen sagen, was dort gerade passiert.',
'''.av12 .v12a{text-align:center}
.av12 .v12a .t2{font-size:clamp(3.2rem,6.4vw,6.8rem)}.av12 .v12a .t2 em{display:block}
.av12 .v12a .v12d{width:min(300px,34vw);margin:clamp(30px,3.4vw,50px) auto 0;aspect-ratio:4/5}
.av12 .v12a .lt2{max-width:60ch;margin:clamp(24px,3vw,40px) auto 0}
.av12 .v12b{position:relative;margin-top:clamp(70px,8vw,120px);border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten);aspect-ratio:4/3;background:var(--nacht2)}
.av12 .v12b img{width:100%;height:100%;object-fit:cover;object-position:50% 55%;display:block}
.av12 .v12p{position:absolute;left:var(--x);top:var(--y);transform:translate(-50%,-50%);z-index:2}
.av12 .v12p button{all:unset;cursor:pointer;display:block;width:22px;height:22px;border-radius:50%;background:var(--sand);box-shadow:0 0 0 2px rgba(0,0,0,.3),0 0 0 9px color-mix(in srgb,var(--sand) 38%,transparent);animation:v12puls 2.4s ease-in-out infinite}
@keyframes v12puls{50%{transform:scale(.8)}}
.av12 .v12p span{position:absolute;left:50%;top:-14px;transform:translate(-50%,-100%) scale(.92);white-space:nowrap;padding:9px 14px 8px;border-radius:8px;background:color-mix(in srgb,var(--creme) 95%,transparent);color:var(--tinte);font-family:var(--serif);font-size:1rem;opacity:0;transition:opacity .4s,transform .5s var(--e1);pointer-events:none}
.av12 .v12p.an span{opacity:1;transform:translate(-50%,-100%)}
.av12 .v12p.an button{animation:none}
.av12 .v12e{display:grid;grid-template-columns:1fr auto;gap:40px;align-items:center;margin-top:clamp(30px,4vw,56px)}
.av12 .v12e p{font-family:var(--serif);font-size:clamp(1.5rem,2.3vw,2.3rem);line-height:1.2;max-width:34ch}
.av12 .v12e em{color:var(--berry);font-style:italic}.av12 .v12e .knr{margin:0}
.js .av12 .v12b img{transform:scale(1.08);transition:transform 2.6s var(--e1)}.js .av12 .v12b.da img{transform:none}
@media (max-width:900px){.av12 .v12b{aspect-ratio:4/5}.av12 .v12b img{object-position:50% 50%}.av12 .v12e{grid-template-columns:1fr}}''',
lambda: sek('av12',
 '<div class="in"><div class="v12a">%s%s<div data-gruppe>%s</div><p class="lt2" data-t>%s</p></div><div class="v12b" data-gruppe>%s%s</div><div class="v12e"><p data-t>Liebe zum Detail. <em>Vom ersten Glas bis zur letzten Kerze.</em></p>%s</div></div><script>(function(){var ps=[].slice.call(document.querySelectorAll(".av12 .v12p"));ps.forEach(function(p){p.querySelector("button").addEventListener("click",function(){var an=p.classList.contains("an");ps.forEach(function(x){x.classList.remove("an")});if(!an)p.classList.add("an")})})})()</script>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), bild('p132.jpg', 'Ein Glas im Kerzenlicht', 'v12d', '50% 50%'), e(P),
    img('p136.jpg', 'Angelina schenkt den Gästen am Tisch nach', '50% 55%'),
    ''.join('<div class="v12p" style="--x:%s;--y:%s"><button type="button" aria-label="%s"></button><span>%s</span></div>' % (x, y, e(t), e(t)) for x, y, t in [('27%', '58%', 'Nachschenken, du bleibst sitzen'), ('13%', '86%', 'Die Kerzen'), ('49%', '88%', 'Die Tafel'), ('72%', '78%', 'Das Glas, abgestimmt auf den Gang')]),
    KNOPF)))

# ------------------------------------------------------------------ 13 Der Satz mit Bildern
F[13] = ('Der Satz mit Bildern', 'Ihr Text wird gross und bekommt die Bilder in die Zeile: Wo «Sektempfang», «Flying Buffet» oder «Weine» steht, sitzt das Foto mitten im Satz. Zwei Bildschirme Lesen, nichts daneben.',
'''.av13 .v13a{text-align:center}
.av13 .v13a .t2{font-size:clamp(3.2rem,6.4vw,6.8rem)}.av13 .v13a .t2 em{display:block}
.av13 .v13p{margin-top:clamp(60px,7vw,110px);font-family:var(--serif);font-size:clamp(1.9rem,3.6vw,3.7rem);line-height:1.5;text-align:left;max-width:30ch;margin-left:auto;margin-right:auto}
.av13 .v13p em{color:var(--berry);font-style:italic}
.av13 .v13i{display:inline-block;vertical-align:-.55em;width:3.6em;height:2.1em;margin:0 .14em;border-radius:12px;overflow:hidden;box-shadow:var(--schatten);background:var(--nacht2)}
.av13 .v13i img{width:100%;height:100%;object-fit:cover;display:block}
.av13 .v13e{display:flex;justify-content:center;margin-top:clamp(40px,5vw,70px)}
.js .av13 .v13i img{transform:scale(1.14);transition:transform 2.6s var(--e1)}.js .av13 .da .v13i img{transform:none}
@media (max-width:900px){.av13 .v13p{font-size:clamp(1.5rem,6vw,2rem)}.av13 .v13i{width:3em;height:1.9em}}''',
lambda: sek('av13',
 '<div class="in"><div class="v13a">%s%s</div><p class="v13p" data-gruppe>%s</p><div class="v13e">%s</div></div>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'),
    'Vom <span class="v13i">%s</span>Sektempfang über ein <span class="v13i">%s</span>Flying Buffet bis zum <span class="v13i">%s</span>Drei-Gänge-Menü, liebevoll vom Gastgeber selbst zubereitet und begleitet von <span class="v13i sw">%s</span>abgestimmten Weinen. Ein Abend in den eigenen vier Wänden, <span class="v13i">%s</span><em>ganz ohne Stress.</em>'
    % (img('hintergrund.jpg', 'Sektempfang', '45% 35%'), img('p150.jpg', 'Die Tafel', '50% 50%'), img('p140.jpg', 'Der Gang', '50% 30%'), img('p156.jpg', 'Einschenken', '50% 40%'), img('p136.jpg', 'Du bleibst sitzen', '50% 45%')),
    kn('Deinen Abend anfragen'))))

# ------------------------------------------------------------------ 14 Der Tisch von oben
F[14] = ('Der Tisch von oben', 'Der Abend als Plan in ihrem Rahmenstrich: die Tafel von oben, acht Plätze, einer davon deiner. Um den Plan liegen die Momente und feine Linien zeigen, wo am Tisch sie passieren.',
'''.av14 .v14a{text-align:center;max-width:64ch;margin:0 auto}
.av14 .v14a .t2 em{display:block}.av14 .v14a .lt2{margin-left:auto;margin-right:auto}
.av14 .v14b{position:relative;aspect-ratio:1000/760;margin-top:clamp(70px,8vw,120px)}
.av14 .v14b svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.av14 .v14b svg *{vector-effect:non-scaling-stroke}
.av14 .v14b .tb{fill:var(--creme);stroke:var(--berry);stroke-width:1.5}
.av14 .v14b .pl{fill:var(--papier);stroke:var(--berry);stroke-width:1.5}
.av14 .v14b .du{fill:var(--berry);stroke:var(--berry)}
.av14 .v14b .ln{fill:none;stroke:var(--berry);stroke-width:1;stroke-dasharray:3 4}
.av14 .v14b text{font:500 11px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;fill:var(--berry)}
.av14 .v14b text.w{fill:var(--sand)}
.av14 .v14b .bi{position:absolute;width:22%;aspect-ratio:4/5}
.av14 .v14p1{left:0;top:0}.av14 .v14p2{right:0;top:0}.av14 .v14p3{left:0;bottom:0}.av14 .v14p4{right:0;bottom:0}.av14 .v14p5{left:39%;top:0;width:22%}
.av14 .v14e{display:flex;justify-content:center;gap:40px;align-items:center;margin-top:clamp(40px,5vw,70px)}
.av14 .v14e p{font-family:var(--serif);font-size:clamp(1.5rem,2.3vw,2.3rem);line-height:1.2;max-width:34ch}
.av14 .v14e em{color:var(--berry);font-style:italic}.av14 .v14e .knr{margin:0}
@media (max-width:900px){.av14 .v14b{aspect-ratio:auto;display:grid;grid-template-columns:1fr 1fr;gap:12px}.av14 .v14b svg{display:none}.av14 .v14b .bi{position:relative;inset:auto;width:100%}.av14 .v14e{flex-direction:column}}''',
lambda: sek('av14',
 '<div class="in"><div class="v14a">%s%s<p class="lt2" data-t>%s</p></div><div class="v14b" data-gruppe><svg viewBox="0 0 1000 760" aria-hidden="true">%s</svg>%s</div><div class="v14e"><p data-t>Acht Plätze, einer davon deiner. <em>Du bleibst sitzen.</em></p>%s</div></div>'
 % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P),
    '<rect class="tb" x="290" y="330" width="420" height="110" rx="55"/>'
    + ''.join('<circle class="pl" cx="%d" cy="%d" r="22"/>' % (x, y) for x, y in [(370, 282), (500, 282), (630, 282), (370, 488), (500, 488), (630, 488), (242, 385)])
    + '<circle class="du" cx="758" cy="385" r="22"/><text class="w" x="758" y="389" text-anchor="middle">Du</text>'
    + '<text x="500" y="389" text-anchor="middle">Die Tafel</text>'
    + '<path class="ln" d="M220 150 L 242 363"/><path class="ln" d="M780 150 L 630 260"/><path class="ln" d="M220 610 L 370 510"/><path class="ln" d="M780 610 L 758 407"/><path class="ln" d="M500 180 L 500 330"/>',
    ''.join(bild(s['b'], s['alt'], 'v14p%d %s' % (i + 1, s['sw']), s['l'], s['n']) for i, s in enumerate([ST[0], ST[2], ST[4], ST[3], ST[1]])),
    KNOPF)))

# ------------------------------------------------------------------ 15 Von deinem Platz aus
F[15] = ('Von deinem Platz aus', 'Der Abend auf Augenhöhe: ein breites Band, das du selbst nach links schiebst, wie der Blick vom Platz durch den Raum. Jeder Moment füllt den Blick, die Karte steht davor.',
'''.av15 .v15a{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,80px);align-items:end}
.av15 .v15a .t2{font-size:clamp(3rem,5.4vw,5.6rem)}
.av15 .v15h{display:flex;justify-content:space-between;align-items:center;gap:20px;margin-top:clamp(50px,6vw,90px);padding:0 var(--rand)}
.av15 .v15h p{font-family:var(--serif);font-size:clamp(1.3rem,1.8vw,1.8rem)}
.av15 .v15h div{display:flex;gap:8px}
.av15 .v15h button{all:unset;cursor:pointer;width:46px;height:46px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(180deg,var(--berry-h),var(--berry) 60%,#3A1823);color:#fff;box-shadow:0 10px 18px -10px rgba(0,0,0,.6)}
.av15 .v15h svg{width:16px;height:16px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round}
.av15 .v15s{display:flex;gap:clamp(14px,1.6vw,24px);overflow-x:auto;scroll-snap-type:x mandatory;padding:20px var(--rand) 40px;margin-top:clamp(16px,2vw,28px);scrollbar-width:none;-webkit-overflow-scrolling:touch}
.av15 .v15s::-webkit-scrollbar{display:none}
.av15 .v15s>div{flex:0 0 min(64vw,820px);scroll-snap-align:center}
.av15 .v15s .bi{aspect-ratio:16/10}
.av15 .v15s b{display:block;margin-top:14px;font-family:var(--serif);font-weight:400;font-size:clamp(1.1rem,1.4vw,1.4rem)}
.av15 .v15s span{display:block;font-size:.86rem;line-height:1.45;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
.av15 .v15e{display:flex;justify-content:center}
@media (max-width:900px){.av15 .v15a{grid-template-columns:1fr}.av15 .v15s>div{flex-basis:84vw}.av15 .v15s .bi{aspect-ratio:4/5}}''',
lambda: sek('av15',
 '<div class="in v15a"><div>%s%s</div><div><p class="lt2" data-t>%s</p></div></div>' % (kap(KAP), titel('Dein Abend.', 'Mein Service.'), e(P)) +
 '<div class="v15h"><p data-t>Von deinem Platz aus siehst du:</p><div><button type="button" data-r="-1" aria-label="Zurück"><svg viewBox="0 0 16 16"><path d="M10 3 5 8l5 5"/></svg></button><button type="button" data-r="1" aria-label="Weiter"><svg viewBox="0 0 16 16"><path d="M6 3l5 5-5 5"/></svg></button></div></div>'
 '<div class="v15s" data-gruppe>%s</div><div class="in v15e">%s</div><script>(function(){var s=document.querySelector(".av15 .v15s");[].slice.call(document.querySelectorAll(".av15 .v15h button")).forEach(function(b){b.addEventListener("click",function(){s.scrollBy({left:+b.getAttribute("data-r")*s.firstElementChild.getBoundingClientRect().width,behavior:"smooth"})})})})()</script>'
 % (''.join('<div><figure class="bi %s">%s</figure><b>%s</b><span>%s</span></div>' % (s['sw'], img(s['b'], s['alt'], s['l']), e(s['n']), e(s['s'])) for s in [dict(ST[0], l='45% 30%'), dict(ST[1], l='50% 60%'), dict(ST[2], l='50% 32%'), dict(ST[3], l='50% 42%'), dict(ST[4], l='50% 45%')]), KNOPF)))


# ------------------------------------------------------------------ Bau
src = open(os.path.join(W, 'index.html'), encoding='utf-8').read()
m = re.search(r'<section class="ab hell tap-h abend" id="abend">.*?</section>\n(?=<section class="fe")', src, re.S)
assert m, 'Abschnitt #abend nicht gefunden'
heute = m.group(0).rstrip('\n')


def pfade(s):
    """Alle relativen Pfade zwei Ordner hoch (Kopie liegt in website/_varianten/abend-15/)."""
    def r(mm):
        v = mm.group(2)
        if re.match(r'(https?:|mailto:|#|data:|/|tel:)', v): return mm.group(0)
        return '%s="%s%s"' % (mm.group(1), PRE, v)
    return re.sub(r'\b(src|href|poster)="([^"]+)"', r, s)


N = sorted(F)
def leiste(i):
    p = 'v%02d.html#abend' % (N[i - 1] if i > 0 else 0) if i > 0 else 'v%02d.html#abend' % N[-1]
    n = 'v%02d.html#abend' % (N[i + 1] if i + 1 < len(N) else 0)
    return p, n


alle = [0] + N
for k, nr in enumerate(alle):
    if nr == 0:
        name, satz, css, teil = 'Heute', 'Der heutige Stand.', '', heute
    else:
        name, satz, css, fn = F[nr]; teil = fn()
    prev = 'v%02d.html#abend' % alle[k - 1]
    nxt = 'v%02d.html#abend' % alle[(k + 1) % len(alle)]
    s = src.replace(m.group(0).rstrip('\n'), teil)
    s = pfade(s)
    s = s.replace('<title>', '<title>%d · %s · ' % (nr, name))
    extra = '<style>\n.av{padding:clamp(96px,9vw,150px) 0}\n%s\n</style>\n' % css if css else ''
    s = s.replace('</head>', extra + '</head>')
    bl = ('<div class="blaettern" style="position:fixed;z-index:999;left:50%%;bottom:18px;transform:translateX(-50%%);display:flex;gap:4px;align-items:center;padding:6px;border-radius:99px;background:rgba(12,10,11,.9);color:#fff;font:500 13px/1 system-ui,sans-serif;box-shadow:0 10px 30px -10px #000;white-space:nowrap">'
          '<a href="%s" style="color:#fff;text-decoration:none;padding:10px 14px">&larr;</a><a href="index.html" style="color:#fff;text-decoration:none;padding:10px 10px;opacity:.8">%d · %s</a>'
          '<a href="%s" style="color:#0C0A0B;background:#fff;border-radius:99px;text-decoration:none;padding:10px 16px">Weiter &rarr;</a></div>'
          '<script>addEventListener("keydown",function(e){if(e.target.closest("input,textarea,select"))return;if(e.key=="ArrowRight")location="%s";if(e.key=="ArrowLeft")location="%s"})</script>') % (prev, nr, e(name), nxt, nxt, prev)
    s = s.replace('</body>', bl + '</body>')
    open(os.path.join(H, 'v%02d.html' % nr), 'w', encoding='utf-8').write(s)

rows = ''.join('<li><a href="v%02d.html#abend"><b>%d</b><span><strong>%s</strong>%s</span></a></li>' % (nr, nr, e('Heute' if nr == 0 else F[nr][0]), e('Der heutige Stand.' if nr == 0 else F[nr][1])) for nr in alle)
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write('''<!doctype html><html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Der Abend · 15 Fassungen · Angelina Strelow</title>
<style>body{margin:0;background:#F4EFEC;color:#1A1215;font:400 16px/1.5 system-ui,sans-serif;padding:60px 24px}main{max-width:820px;margin:0 auto}h1{font-weight:400;font-size:28px}p.s{color:#6b5f63}ul{list-style:none;padding:0;margin:30px 0 0}li a{display:grid;grid-template-columns:44px 1fr;gap:16px;align-items:start;padding:16px 0;border-top:1px solid rgba(26,18,21,.14);color:inherit;text-decoration:none}li:last-child a{border-bottom:1px solid rgba(26,18,21,.14)}li b{font-weight:500;color:#49202D;font-size:22px}li strong{display:block;font-weight:500}li span{color:#4a3f43}li a:hover strong{color:#49202D}</style></head>
<body><main><h1>Der Abend in Bensberg · 15 Fassungen</h1><p class="s">Beide Bildschirme als eine Geschichte. 0 = heutiger Stand. Auf jeder Fassung blättern die Pfeiltasten ← →.</p><ul>%s</ul></main></body></html>''' % rows)
print('gebaut:', len(alle), 'Fassungen')
