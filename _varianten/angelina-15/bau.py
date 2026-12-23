#!/usr/bin/env python3
"""Angelina Strelow · Startseite · Abschnitt «Angelina» (Kulinarik, Wein, exklusiver Service) · 15 Fassungen zum Durchklicken.
Robert 05.11.2026: «Gib mir 15 alternative Visualisierungsmöglichkeiten für den Abschnitt.»
Wahlseite = Kopie der echten Startseite, nur der Abschnitt wird an seiner Stelle durch alle Fassungen geschaltet (0 = heute).
Pfeiltasten ← →, Stand in der Adresse (?f=N). Bilder: nur die drei Porträts des Abschnitts (studio, dunkel, studio-fenster),
kein Foto doppelt auf der Seite.   python3 bau.py   → index.html"""
import os, re

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(H, '..', '..'))
quelle = open(os.path.join(W, 'index.html'), encoding='utf-8').read()

# ---------- Bausteine ----------
def kw(t): return '<span class="kw">%s</span>' % t
KAP = '<p class="kap">%s</p>' % kw('Seit 2009 in der gehobenen Gastronomie')
def T2(kl='t2', em_block=True):
    return '<h2 class="%s"><span class="z"><span>Kulinarik, Wein,</span></span><span class="z"><span><em>exklusiver Service.</em></span></span></h2>' % kl
P1 = '<p class="lt2" data-t>Ich bin Angelina, deine persönliche Gastgeberin. Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben.</p>'
ZITAT = 'Ich liebe, was ich tue, und freue mich darauf, besondere Momente mit Professionalität, Herzlichkeit und Liebe zum Detail mitzugestalten.'
P2 = '<p class="lt2" data-t>«%s»</p>' % ZITAT
BILD = {'studio': ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 25%'),
        'dunkel': ('dunkel.jpg', 'Angelina, Porträt', '50% 30%'),
        'fenster': ('studio-fenster.jpg', 'Angelina am Fenster', '50% 30%')}
def img(k, lage=None):
    b, alt, l = BILD[k]
    return '<img src="../../bilder/%s" alt="%s" width="1080" height="1350" loading="lazy" decoding="async" style="object-position:%s">' % (b, alt, lage or l)
def fig(k, kl='', zeile='', lage=None):
    z = '<figcaption>%s</figcaption>' % kw(zeile) if zeile else ''
    return '<figure class="bi %s">%s%s</figure>' % (kl, img(k, lage), z)
BELEGE = [('Gastronomie&shy;betriebswirtin', 'IST-Studieninstitut · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), ('Seit 2009', 'in der gehobenen Gastronomie')]
BEL = '<div class="in"><div class="bel" data-gruppe>' + ''.join('<div><b>%s</b><small>%s</small></div>' % (a, kw(b)) for a, b in BELEGE) + '</div></div>'
def belege(kl):
    return '<div class="%s" data-gruppe>' % kl + ''.join('<div><b>%s</b><small>%s</small></div>' % (a, kw(b)) for a, b in BELEGE) + '</div>'
SIEGEL = '<svg class="%s" viewBox="0 0 691 956" fill="currentColor" aria-hidden="true"><use href="#siegel"/></svg>'

F = []  # (name, satz, html, css)

# 0 Heute
a = quelle.index('<section class="ab dunkel tapete" id="angelina">'); b = quelle.index('</section>', a) + 10
heute = quelle[a:b]
heute_innen = heute[len('<section class="ab dunkel tapete" id="angelina">'):-len('</section>')].replace('src="bilder/', 'src="../../bilder/')
F.append(('Heute', 'Der Stand von heute: Text links, drei Bilder als Gruppe rechts, Belege darunter.', heute_innen, ''))

# 1 Ein Bild, ein Satz
F.append(('Ein Bild, ein Satz', 'Ein einziges grosses Porträt, der Titel greift riesig über die Bildkante, die Belege stehen als Zeile darunter.',
f'''<div class="in f1"><figure class="bi f1__b">{img('studio', '50% 20%')}</figure>
<div class="f1__t">{KAP}{T2()}<div class="f1__p">{P1}{P2}</div>{belege('f1__bel')}</div></div>''',
'''.f1{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);align-items:center}
.f1__b{aspect-ratio:4/5;max-height:800px}
.f1__t{position:relative;z-index:2;margin-left:-16%}
.f1 .t2{font-size:clamp(3rem,7.6vw,8rem);line-height:.96}
.f1__p{margin-left:18%}.f1__p .lt2{max-width:46ch}
.f1__bel{display:flex;gap:clamp(24px,3vw,48px);margin:40px 0 0 18%;flex-wrap:wrap}
.f1__bel>div{display:flex;flex-direction:column;gap:6px;padding-top:14px;border-top:1px solid var(--linie-d);min-width:160px}
.f1__bel b{font-family:var(--serif);font-weight:400;font-size:1.3rem;color:var(--weiss)}.f1__bel small{color:var(--sand)}
@media(max-width:900px){.f1{grid-template-columns:1fr}.f1__t{margin:28px 0 0}.f1__p,.f1__bel{margin-left:0}}'''))

# 2 Das Zitat
F.append(('Das Zitat', 'Ihr Satz ist die Hauptsache: riesig und mittig, darunter ein einziges breites Bild und die Vorstellung.',
f'''<div class="in f2">{KAP}<blockquote class="f2__q t2"><span class="z"><span>«Ich liebe, was ich tue,</span></span><span class="z"><span>und freue mich darauf,</span></span><span class="z"><span><em>besondere Momente</em></span></span><span class="z"><span>mit Professionalität, Herzlichkeit</span></span><span class="z"><span>und Liebe zum Detail mitzugestalten.»</span></span></blockquote>
<p class="f2__n" data-t>{kw('Angelina Strelow · Exklusive Gastgeberin · Köln')}</p>
<figure class="bi f2__b">{img('fenster', '50% 18%')}</figure>
<div class="f2__u">{P1}{belege('f2__bel')}</div></div>''',
'''.f2{text-align:center}.f2 .kap{text-align:center}
.f2__q{font-size:clamp(1.9rem,3.9vw,4rem);line-height:1.12;max-width:26ch;margin:18px auto 0}.f2__q em{display:inline}
.f2__n{margin-top:28px;color:var(--sand)}
.f2__b{aspect-ratio:16/8;max-width:980px;margin:clamp(40px,5vw,70px) auto 0}
.f2__u{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:start;text-align:left;margin-top:clamp(40px,5vw,70px)}
.f2__u .lt2{margin-top:0}
.f2__bel>div{display:grid;grid-template-columns:1fr auto;gap:20px;align-items:baseline;padding:14px 0;border-top:1px solid var(--linie-d)}.f2__bel>div:last-child{border-bottom:1px solid var(--linie-d)}
.f2__bel b{font-family:var(--serif);font-weight:400;font-size:1.25rem;color:var(--weiss)}.f2__bel small{color:var(--sand);text-align:right}
@media(max-width:900px){.f2__u{grid-template-columns:1fr}.f2__b{aspect-ratio:4/5}}'''))

# 3 Die Zeitachse
F.append(('Die Zeitachse', 'Ihr Weg als Linie von 2009 bis heute mit vier Stationen, die sich beim Hereinkommen zeichnet.',
f'''<div class="in f3"><div class="f3__k"><div>{KAP}{T2()}{P1}</div><figure class="bi f3__b">{img('dunkel', '50% 25%')}</figure></div>
<div class="f3__z" data-gruppe>
  <div><b>2009</b><small>{kw('Einstieg in die gehobene Gastronomie')}</small></div>
  <div><b>2025</b><small>{kw('Gastronomiebetriebswirtin · IST · DEHOGA')}</small></div>
  <div><b>2025</b><small>{kw('Wein-Events · Deutsches Weininstitut')}</small></div>
  <div><b>Heute</b><small>{kw('Exklusive Gastgeberin · Köln')}</small></div>
</div></div>''',
'''.f3__k{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,.8fr);gap:clamp(30px,5vw,90px);align-items:center}
.f3__b{aspect-ratio:4/5;max-height:560px;justify-self:end;width:min(100%,440px)}
.f3__z{position:relative;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px;margin-top:clamp(60px,7vw,110px);padding-top:34px}
.f3__z::before{content:'';position:absolute;left:0;right:0;top:0;height:1px;background:var(--sand)}
.f3__z>div{position:relative;display:flex;flex-direction:column;gap:8px}
.f3__z>div::before{content:'';position:absolute;left:0;top:-38px;width:9px;height:9px;border-radius:50%;background:var(--sand)}
.f3__z b{font-family:var(--serif);font-weight:400;font-size:clamp(2.2rem,3.6vw,3.6rem);line-height:1;color:var(--weiss)}.f3__z small{color:var(--sand);max-width:22ch}
.js .f3__z::before{transform:scaleX(0);transform-origin:left;transition:transform 2s var(--e1)}.js .f3__z.da::before{transform:none}
.js .f3__z[data-gruppe]>div::before{opacity:0;transition:opacity .6s calc(var(--k,0) * 380ms + 300ms)}.js .f3__z[data-gruppe].da>div::before{opacity:1}
@media(max-width:900px){.f3__k{grid-template-columns:1fr}.f3__b{justify-self:start}.f3__z{grid-template-columns:1fr 1fr}}'''))

# 4 Die Visitenkarte
F.append(('Die Visitenkarte', 'Eine helle Karte auf dem Dunkel: links ihr Porträt, rechts Siegel, Titel, Text und die Abschlüsse wie auf einem Briefbogen.',
f'''<div class="in"><div class="f4__k"><figure class="f4__b">{img('studio', '50% 20%')}</figure>
<div class="f4__t">{SIEGEL % 'f4__sg'}{KAP}{T2()}{P1}{P2}{belege('f4__bel')}</div></div></div>''',
'''.f4__k{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,3fr);max-width:1180px;margin:0 auto;background:var(--creme);color:var(--tinte);border-radius:var(--r);box-shadow:var(--schatten);overflow:hidden}
.f4__b{min-height:100%;margin:0}.f4__b img{width:100%;height:100%;object-fit:cover;min-height:560px}
.f4__t{padding:clamp(34px,4.4vw,70px)}
.f4__sg{width:38px;color:var(--berry);margin-bottom:18px}
.f4__k .kap{color:var(--berry)}.f4__k .t2{color:var(--tinte);font-size:clamp(2.4rem,4vw,4.2rem)}.f4__k .t2 em{color:var(--berry)}
.f4__k .lt2{color:color-mix(in srgb,var(--tinte) 84%,transparent)}
.f4__bel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:34px;padding-top:22px;border-top:1px solid var(--linie-h)}
.f4__bel>div{display:flex;flex-direction:column;gap:5px}.f4__bel b{font-family:var(--serif);font-weight:400;font-size:1.15rem;color:var(--tinte)}.f4__bel small{color:var(--berry)}
@media(max-width:900px){.f4__k{grid-template-columns:1fr}.f4__b img{min-height:0;aspect-ratio:4/5}.f4__bel{grid-template-columns:1fr}}'''))

# 5 Das Diptychon
F.append(('Das Diptychon', 'Zwei Hälften: links das Porträt bis an den Rand, rechts der Text; die Belege laufen als Zeile senkrecht am Rand.',
f'''<div class="f5"><figure class="f5__b">{img('dunkel', '50% 20%')}</figure>
<div class="f5__t"><div>{KAP}{T2()}{P1}{P2}</div></div>
<p class="f5__v">{kw('Gastronomiebetriebswirtin · IST · DEHOGA 2025 — Wein-Events · Deutsches Weininstitut 2025 — Seit 2009 in der gehobenen Gastronomie')}</p></div>''',
'''.f5{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);margin:calc(-1 * clamp(96px,9vw,150px)) 0;min-height:min(92vh,900px)}
.f5__b{margin:0}.f5__b img{width:100%;height:100%;object-fit:cover}
.f5__t{display:flex;align-items:center;padding:clamp(60px,7vw,110px) clamp(70px,6vw,110px) clamp(60px,7vw,110px) clamp(40px,5vw,90px)}
.f5 .t2{font-size:clamp(2.6rem,4.4vw,4.6rem)}
.f5__v{position:absolute;right:22px;top:50%;transform:translateY(-50%);writing-mode:vertical-rl;color:var(--sand);white-space:nowrap}
@media(max-width:900px){.f5{grid-template-columns:1fr}.f5__b img{aspect-ratio:4/5;height:auto}.f5__v{display:none}.f5__t{padding:40px var(--rand)}}'''))

# 6 Seit 2009
F.append(('Seit 2009', 'Die Jahreszahl ist das Bild: riesig in ihrer Schrift, daneben ein Porträt, darunter ihr Satz.',
f'''<div class="in f6"><div class="f6__l"><p class="f6__s">{kw('Seit')}</p><p class="t2 f6__z"><span class="z"><span>2009</span></span></p><p class="f6__u">{kw('in der gehobenen Gastronomie')}</p>{T2('t2 f6__t')}{P1}</div>
<div class="f6__r"><figure class="bi f6__b">{img('fenster', '50% 22%')}</figure>{P2}</div></div>{BEL}''',
'''.f6{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(30px,5vw,90px);align-items:end}
.f6__s{color:var(--sand)}.f6 .f6__z{font-size:clamp(7rem,19vw,19rem);line-height:.88;letter-spacing:-.02em;margin-top:8px}
.f6__u{color:var(--sand);margin-top:14px}
.f6__t{font-size:clamp(1.9rem,2.8vw,2.9rem);margin-top:34px}.f6__t em{display:inline}
.f6__b{aspect-ratio:4/5;max-height:640px}.f6__r .lt2{margin-top:28px}
@media(max-width:900px){.f6{grid-template-columns:1fr}}'''))

# 7 Das Band
worte = ['Kulinarik', 'Wein', 'exklusiver Service']
zug = ''.join(f'<span class="f7__w">{w}</span>{fig(k, "f7__i")}' for w, k in zip(worte, ['studio', 'dunkel', 'fenster']))
F.append(('Das Band', 'Die drei Worte und die drei Bilder ziehen als ruhiges Band von rechts nach links, Titel und Text stehen mittig darüber.',
f'''<div class="in f7__k"><header class="ko">{SIEGEL % 'ko__sg'}{KAP}{T2()}</header>{P1}</div>
<div class="f7__b" data-laufband aria-label="Kulinarik, Wein, exklusiver Service"><div class="f7__z"><div class="f7__h">{zug}</div><div class="f7__h" aria-hidden="true">{zug}</div></div></div>
<div class="in f7__u">{P2}{belege('f7__bel')}</div>''',
'''.f7__k{text-align:center}.f7__k .ko{margin-bottom:0}.f7__k .lt2{margin:24px auto 0}
.f7__b{overflow:hidden;margin-top:clamp(50px,6vw,90px);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.f7__z{display:flex;width:max-content;animation:f7 48s linear infinite}.f7__b.still .f7__z{animation-play-state:paused}
.f7__h{display:flex;align-items:center;gap:clamp(30px,4vw,64px);padding-right:clamp(30px,4vw,64px)}
.f7__w{font-family:var(--serif);font-size:clamp(3.4rem,7vw,7.4rem);color:var(--sand);white-space:nowrap;line-height:1}
.f7__i{width:clamp(200px,22vw,300px);aspect-ratio:4/5;flex:none}
@keyframes f7{to{transform:translateX(-50%)}}
@media(prefers-reduced-motion:reduce){.f7__z{animation:none}}
.f7__u{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);margin-top:clamp(50px,6vw,90px);align-items:start}
.f7__u .lt2{margin-top:0}
.f7__bel>div{display:grid;grid-template-columns:1fr auto;gap:20px;align-items:baseline;padding:14px 0;border-top:1px solid var(--linie-d)}.f7__bel>div:last-child{border-bottom:1px solid var(--linie-d)}
.f7__bel b{font-family:var(--serif);font-weight:400;font-size:1.25rem;color:var(--weiss)}.f7__bel small{color:var(--sand);text-align:right}
@media(max-width:900px){.f7__u{grid-template-columns:1fr}}'''))

# 8 Der Fächer
F.append(('Der Fächer', 'Die drei Porträts liegen wie Karten in einer Hand und fächern sich beim Hereinkommen auf.',
f'''<div class="in f8"><div>{KAP}{T2()}{P1}{P2}</div>
<div class="f8__f" data-gruppe><figure class="bi f8__a">{img('dunkel', '50% 20%')}</figure><figure class="bi f8__c">{img('fenster', '50% 20%')}</figure><figure class="bi f8__b">{img('studio', '50% 20%')}<figcaption>{kw('Angelina Strelow')}</figcaption></figure></div></div>{BEL}''',
'''.f8{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,4vw,70px);align-items:center}
.f8__f{position:relative;height:min(48vw,640px)}
.f8__f figure{position:absolute;left:50%;bottom:0;width:58%;aspect-ratio:4/5;transform-origin:50% 115%;transform:translateX(-50%)}
.f8__b{z-index:3}.f8__a{z-index:1}.f8__c{z-index:2}
.js .f8__f[data-gruppe]>figure{transform:translateX(-50%) rotate(0);transition:transform 1.9s var(--e1)}
.js .f8__f[data-gruppe].da>.f8__b{transform:translateX(-50%) rotate(0)}
.js .f8__f[data-gruppe].da>.f8__a{transform:translateX(-50%) rotate(-13deg)}
.js .f8__f[data-gruppe].da>.f8__c{transform:translateX(-50%) rotate(13deg)}
@media(max-width:900px){.f8{grid-template-columns:1fr}.f8__f{height:min(96vw,520px);margin-top:30px}.f8__f figure{width:66%}}'''))

# 9 Die Mitte
F.append(('Die Mitte', 'Der Mensch steht in der Mitte: ein Porträt zwischen Titel links und Text rechts, das Siegel liegt gross und leise dahinter.',
f'''<div class="in f9">{SIEGEL % 'f9__sg'}<div class="f9__l">{KAP}{T2()}</div><figure class="bi f9__b">{img('studio', '50% 20%')}</figure>
<div class="f9__r">{P1}{P2}{belege('f9__bel')}</div></div>''',
'''.f9{position:relative;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,.8fr) minmax(0,1fr);gap:clamp(24px,4vw,70px);align-items:center}
.f9__sg{position:absolute;left:50%;top:50%;width:min(70vw,720px);height:auto;transform:translate(-50%,-50%);color:var(--sand);opacity:.05;pointer-events:none}
.f9__l,.f9__b,.f9__r{position:relative;z-index:1}
.f9 .t2{font-size:clamp(2.4rem,3.8vw,4rem)}
.f9__b{aspect-ratio:4/5}
.f9__r .lt2:first-child{margin-top:0}
.f9__bel{margin-top:30px}.f9__bel>div{display:flex;flex-direction:column;gap:4px;padding:12px 0;border-top:1px solid var(--linie-d)}
.f9__bel b{font-family:var(--serif);font-weight:400;font-size:1.2rem;color:var(--weiss)}.f9__bel small{color:var(--sand)}
@media(max-width:900px){.f9{grid-template-columns:1fr}}'''))

# 10 Die Magazinseite
F.append(('Die Magazinseite', 'Wie eine Reportage: Kopfzeile mit Linie, Schlagzeile über die ganze Breite, grosses Bild, daneben Vorspann, Zitat und Steckbrief.',
f'''<div class="in f10"><p class="f10__kopf"><span>{kw('Angelina Strelow')}</span><span>{kw('Über mich')}</span><span>{kw('Seit 2009 in der gehobenen Gastronomie')}</span></p>
{T2('t2 f10__t')}
<div class="f10__g"><figure class="bi f10__b">{img('fenster', '50% 22%')}</figure>
<div class="f10__r"><p class="f10__v" data-t>Ich bin Angelina, deine persönliche Gastgeberin. Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben.</p>
<blockquote class="f10__q" data-t><span>«</span>{ZITAT}»</blockquote>
<dl class="f10__d" data-gruppe>{''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (kw(b), a) for a, b in BELEGE)}</dl></div></div></div>''',
'''.f10__kopf{display:flex;justify-content:space-between;gap:20px;padding-bottom:16px;border-bottom:1px solid var(--sand);color:var(--sand)}
.f10__t{font-size:clamp(3.2rem,8.2vw,8.8rem);line-height:.95;margin-top:clamp(24px,3vw,44px)}.f10__t em{display:inline}
.f10__g{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(30px,4vw,70px);margin-top:clamp(34px,4vw,60px);align-items:start}
.f10__b{aspect-ratio:4/5;border-radius:6px}
.f10__v{font-size:clamp(1.15rem,1.5vw,1.45rem);line-height:1.6;color:var(--weiss)}
.f10__q{position:relative;margin-top:28px;padding-left:46px;font-family:var(--serif);font-size:clamp(1.3rem,1.8vw,1.7rem);line-height:1.4;color:var(--sand)}
.f10__q span{position:absolute;left:0;top:-.1em;font-size:3.2em;line-height:1;color:var(--sand);opacity:.6}
.f10__d{margin-top:34px;border-top:1px solid var(--linie-d)}.f10__d>div{display:grid;grid-template-columns:1fr auto;gap:20px;align-items:baseline;padding:12px 0;border-bottom:1px solid var(--linie-d)}
.f10__d dt{color:var(--sand)}.f10__d dd{font-family:var(--serif);font-size:1.2rem;color:var(--weiss);text-align:right;white-space:nowrap}
@media(max-width:900px){.f10__kopf span:nth-child(2){display:none}.f10__g{grid-template-columns:1fr}}'''))

# 11 Der Lichtkegel
F.append(('Der Lichtkegel', 'Warmes Licht im Dunkeln: der Text steht in einem leisen Lichtschein, das Porträt läuft rechts aus dem Bild.',
f'''<div class="in f11"><div class="f11__t">{KAP}{T2()}{P1}{P2}<p class="f11__bel" data-t>{kw('Gastronomiebetriebswirtin · IST · DEHOGA 2025 — Wein-Events · Deutsches Weininstitut 2025')}</p></div>
<figure class="bi f11__b">{img('dunkel', '50% 20%')}</figure></div>''',
'''.f11{position:relative;display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);align-items:center;gap:clamp(20px,3vw,60px);min-height:min(80vh,820px)}
.f11::before{content:'';position:absolute;left:-18%;top:50%;width:min(80vw,980px);aspect-ratio:1;transform:translateY(-50%);background:radial-gradient(circle,rgba(225,207,197,.2),rgba(225,207,197,.06) 40%,transparent 66%);pointer-events:none}
.f11__t{position:relative;z-index:1}.f11 .t2{font-size:clamp(3rem,6vw,6.4rem)}
.f11__bel{margin-top:30px;color:var(--sand);max-width:40ch;line-height:2}
.f11__b{height:min(76vh,780px);aspect-ratio:3/4;justify-self:end;margin-right:calc(-1 * var(--rand));border-radius:var(--r) 0 0 var(--r)}
@media(max-width:900px){.f11{grid-template-columns:1fr}.f11__b{height:auto;aspect-ratio:4/5;margin-right:0;border-radius:var(--r);width:100%}}'''))

# 12 Der Kontaktbogen
F.append(('Der Kontaktbogen', 'Schwarzweiss wie ihre Porträts: drei gleich grosse Abzüge in einer Reihe mit Bildzeilen, der Titel darüber, ihr Satz darunter.',
f'''<div class="in f12"><div class="f12__k"><div>{KAP}{T2()}</div>{P1}</div>
<div class="f12__r" data-gruppe>{''.join('<figure class="f12__a"><div class="bi">%s</div><figcaption>%s</figcaption></figure>' % (img(k, '50% 20%'), kw(z)) for k, z in [('studio', 'Angelina im weissen Hemd mit Fliege'), ('dunkel', 'Angelina, Porträt'), ('fenster', 'Angelina am Fenster')])}</div>
<div class="f12__u">{P2}{belege('f12__bel')}</div></div>''',
'''.f12__k{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}.f12__k .lt2{margin-top:0}
.f12__r{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,2vw,28px);margin-top:clamp(44px,5vw,80px)}
.f12__a .bi{aspect-ratio:4/5;border-radius:6px;box-shadow:none}.f12__a img{filter:grayscale(1) contrast(1.05)}
.f12__a figcaption{display:block;margin-top:12px;padding-top:10px;border-top:1px solid var(--linie-d);color:var(--sand)}
.f12__u{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);margin-top:clamp(44px,5vw,80px);align-items:start}.f12__u .lt2{margin-top:0}
.f12__bel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}.f12__bel>div{display:flex;flex-direction:column;gap:5px;padding-top:12px;border-top:1px solid var(--linie-d)}
.f12__bel b{font-family:var(--serif);font-weight:400;font-size:1.1rem;color:var(--weiss)}.f12__bel small{color:var(--sand)}
@media(max-width:900px){.f12__k,.f12__u{grid-template-columns:1fr}.f12__r{grid-template-columns:1fr}.f12__bel{grid-template-columns:1fr}}'''))

# 13 Die Treppe
F.append(('Die Treppe', 'Drei Bilder steigen von links nach rechts wie Stufen an, der Text steht am Fuss der Treppe.',
f'''<div class="in f13"><div class="f13__t">{KAP}{T2()}{P1}{P2}</div>
<div class="f13__s" data-gruppe><figure class="bi">{img('fenster', '50% 20%')}</figure><figure class="bi">{img('dunkel', '50% 20%')}</figure><figure class="bi">{img('studio', '50% 20%')}<figcaption>{kw('Angelina Strelow')}</figcaption></figure></div></div>{BEL}''',
'''.f13{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(30px,4vw,70px);align-items:end}
.f13__s{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(10px,1.4vw,20px);align-items:end}
.f13__s figure{aspect-ratio:4/5}.f13__s figure:nth-child(2){margin-bottom:22%}.f13__s figure:nth-child(3){margin-bottom:44%}
.f13__t .t2{font-size:clamp(2.6rem,4.4vw,4.6rem)}
@media(max-width:900px){.f13{grid-template-columns:1fr}.f13__s{margin-top:30px}}'''))

# 14 Das Wortbild
F.append(('Das Wortbild', 'Die drei Worte des Titels tragen die Bilder in sich: Porträts stehen klein zwischen den Buchstaben, riesig über die ganze Breite.',
f'''<div class="in f14">{KAP}<h2 class="t2 f14__t"><span class="z"><span>Kulinarik, <i>{img('studio', '50% 18%')}</i> Wein,</span></span><span class="z"><span><i>{img('dunkel', '50% 18%')}</i> <em>exklusiver</em></span></span><span class="z"><span><em>Service.</em> <i>{img('fenster', '50% 18%')}</i></span></span></h2>
<div class="f14__u">{P1}{P2}</div>{belege('f14__bel')}</div>''',
'''.f14 .kap{text-align:center}
.f14__t{text-align:center;font-size:clamp(3.2rem,8.6vw,9.4rem);line-height:1.02}.f14__t em{display:inline}
.f14__t i{display:inline-block;height:.86em;aspect-ratio:4/5;vertical-align:-.1em;border-radius:.14em;overflow:hidden;margin:0 .06em;background:var(--nacht2)}
.f14__t i img{width:100%;height:100%;object-fit:cover}
.f14__u{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);margin-top:clamp(40px,5vw,70px);max-width:1100px;margin-inline:auto}
.f14__bel{display:flex;justify-content:center;gap:clamp(24px,4vw,70px);flex-wrap:wrap;margin-top:clamp(40px,5vw,70px);padding-top:26px;border-top:1px solid var(--linie-d)}
.f14__bel>div{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px}.f14__bel b{font-family:var(--serif);font-weight:400;font-size:1.3rem;color:var(--weiss)}.f14__bel small{color:var(--sand)}
@media(max-width:900px){.f14__u{grid-template-columns:1fr}}'''))

# 15 Die Spalte
F.append(('Die Spalte', 'Eine schmale Bildspalte links mit den drei Porträts übereinander, rechts der Text in grosser Schrift mit dem Zitat als Auftritt.',
f'''<div class="in f15"><div class="f15__s" data-gruppe><figure class="bi">{img('studio', '50% 20%')}</figure><figure class="bi">{img('dunkel', '50% 20%')}</figure><figure class="bi">{img('fenster', '50% 20%')}</figure><p>{kw('Angelina Strelow')}</p></div>
<div class="f15__t">{KAP}{T2()}{P1}<blockquote class="f15__q" data-t><span>«</span>{ZITAT}»</blockquote>{belege('f15__bel')}</div></div>''',
'''.f15{display:grid;grid-template-columns:clamp(150px,15vw,210px) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:start}
.f15__s{display:flex;flex-direction:column;gap:12px}.f15__s figure{aspect-ratio:4/5;border-radius:10px}.f15__s p{color:var(--sand);margin-top:8px}
.f15__t .t2{font-size:clamp(3rem,6.6vw,7rem);line-height:.96}
.f15__t .lt2{font-size:clamp(1.05rem,1.3vw,1.25rem);max-width:56ch}
.f15__q{position:relative;margin-top:30px;padding-left:54px;max-width:38ch;font-family:var(--serif);font-size:clamp(1.4rem,2vw,2rem);line-height:1.35;color:var(--sand)}
.f15__q span{position:absolute;left:0;top:-.15em;font-size:3.4em;line-height:1;opacity:.6}
.f15__bel{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:40px;max-width:760px}
.f15__bel>div{display:flex;flex-direction:column;gap:5px;padding-top:12px;border-top:1px solid var(--linie-d)}.f15__bel b{font-family:var(--serif);font-weight:400;font-size:1.15rem;color:var(--weiss)}.f15__bel small{color:var(--sand)}
@media(max-width:900px){.f15{grid-template-columns:1fr}.f15__s{flex-direction:row}.f15__s p{display:none}.f15__bel{grid-template-columns:1fr}}'''))

assert len(F) == 16, len(F)

# ---------- Seite zusammensetzen ----------
s = quelle
s = s.replace('"../marke/', '"../../../marke/')
s = re.sub(r'(href|src)="(?!https?:|mailto:|#|\.\./|/)([^"]+)"', r'\1="../../\2"', s)
# Sprungziele innerhalb der Seite bleiben auf dieser Seite (index.html#abend → #abend)
s = s.replace('href="../../index.html#', 'href="#')

fassungen = ''.join(f'<div class="wv" data-n="{n}"{"" if n == 0 else " hidden"}>{h}</div>' for n, (_, _, h, _) in enumerate(F))
neu = f'<section class="ab dunkel tapete" id="angelina">{fassungen}</section>'
s = s[:s.index('<section class="ab dunkel tapete" id="angelina">')] + neu + s[s.index('</section>', s.index('id="angelina"')) + 10:]

css = '\n'.join(c for (_, _, _, c) in F)
css += '''
.wl{position:fixed;z-index:999;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:4px;align-items:center;padding:6px;border-radius:99px;background:rgba(12,10,11,.9);color:#fff;font:500 13px/1 system-ui,sans-serif;box-shadow:0 10px 30px -10px #000;border:1px solid rgba(225,207,197,.25);max-width:calc(100vw - 24px)}
.wl button{all:unset;cursor:pointer;padding:10px 16px;border-radius:99px;color:#fff}.wl button:hover{background:rgba(255,255,255,.1)}
.wl span{padding:10px 10px;white-space:nowrap;opacity:.9}.wl span b{font-weight:600;color:#E1CFC5}
.wl .wl__a{background:#fff;color:#111;padding:10px 16px}
'''
namen = [[n, satz] for (n, satz, _, _) in F]
js = '''<script>(function(){
var N=%s, q=new URLSearchParams(location.search), n=+(q.get('f')||0), ab=document.getElementById('angelina');
var wv=[].slice.call(ab.querySelectorAll(':scope>.wv'));
function zeige(k,springen){n=(k+N.length)%%N.length;wv.forEach(function(v){v.hidden=+v.dataset.n!==n;});
 document.querySelector('[data-wl-nr]').innerHTML='<b>'+n+'</b> / '+(N.length-1)+' · '+(n===0?'Heute':N[n][0]);
 document.title=n+' · '+(n===0?'Heute':N[n][0])+' · Angelina';
 var u=new URL(location.href);u.searchParams.set('f',n);history.replaceState(null,'',u);
 if(springen){scrollTo({top:ab.getBoundingClientRect().top+scrollY-60,behavior:'instant'});}}
document.querySelector('[data-wl-zur]').addEventListener('click',function(){zeige(n-1,true)});
document.querySelector('[data-wl-vor]').addEventListener('click',function(){zeige(n+1,true)});
addEventListener('keydown',function(e){if(e.target.matches('input,textarea,select'))return;if(e.key==='ArrowRight')zeige(n+1,true);if(e.key==='ArrowLeft')zeige(n-1,true)});
zeige(n,false);
addEventListener('load',function(){setTimeout(function(){scrollTo({top:ab.getBoundingClientRect().top+scrollY-60,behavior:'instant'});},50)});
})();</script>'''
import json
leiste = '<div class="wl"><button type="button" data-wl-zur aria-label="Vorige Fassung">‹ Zurück</button><span data-wl-nr></span><button type="button" class="wl__a" data-wl-vor aria-label="Nächste Fassung">Weiter ›</button></div>'
s = s.replace('</head>', '<style>' + css + '</style>\n</head>', 1)
s = s.replace('</body>', leiste + (js % json.dumps(namen, ensure_ascii=False)) + '</body>', 1)
s = s.replace('<title>', '<title>Fassungen Angelina · ', 1)
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(H, 'fassungen.md'), 'w', encoding='utf-8').write('# Angelina-Abschnitt · 15 Fassungen (05.11.2026)\n\n' + '\n'.join(f'{n}. **{a}** — {b}' for n, (a, b, _, _) in enumerate(F)) + '\n')
print('ok', len(s))
