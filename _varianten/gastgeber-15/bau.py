#!/usr/bin/env python3
"""Angelina Strelow · Leistungen · Abschnitt «Du bleibst Gastgeber» · 15 Fassungen zum Durchklicken.
Robert 05.11.2026: «Gib mir 15 visuelle Alternativen für den [Abschnitt]» (Bildschirmfoto: Karte über raum.jpg).
Wahlseite = Kopie der echten Leistungen-Seite, nur der Abschnitt wird an seiner Stelle durch alle Fassungen geschaltet (0 = heute).
Alle Fassungen bleiben in der Sprache der Seite: helle Karte mit Schatten, runde Bilder, Hochschweben, Knopf mit Knauf,
Tapete hell/dunkel. Text wörtlich wie heute. Bilder nur solche, die auf der Leistungen-Seite noch nicht stehen (ausser raum.jpg).
Pfeiltasten ← →, Stand in der Adresse (?f=N).   python3 bau.py   → index.html"""
import os, json

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(H, '..', '..'))
quelle = open(os.path.join(W, 'leistungen.html'), encoding='utf-8').read()

# ---------- Bausteine (Wortlaut wie heute) ----------
KAP = '<p class="kap"><span class="kw">Du bestimmst</span></p>'
def T2(kl='t2'):
    return '<h2 class="%s"><span class="z"><span>Du bleibst</span></span><span class="z"><span><em>Gastgeber.</em></span></span></h2>' % kl
P = '<p class="lt2">Du bleibst Gastgeber und bestimmst, wie dein Abend gestaltet wird. Ich ergänze dich individuell nach deinen Wünschen und Bedürfnissen.</p>'
PFEIL = '<i><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg></i>'
def kn(text, href, kl=''):
    return '<a class="kn %s" href="%s"><span><span class="kw">%s</span></span>%s</a>' % (kl, href, text, PFEIL)
def KN(kl='', mitte=False):
    return '<div class="knr%s">%s</div>' % (' knr--mitte' if mitte else '', kn('Erstgespräch vereinbaren', '../../index.html#anfrage', kl))
def KN2(kl=''):
    return '<div class="knr">%s%s</div>' % (kn('Erstgespräch vereinbaren', '../../index.html#anfrage', kl),
        kn('Kennenlernen bei einem Kaffee', 'https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee', kl))
TEXT = KAP + T2() + P
BILD = {'raum': ('raum.jpg', 'Angelina zwischen Tafel und Fenster', '50% 30%', 1080, 1350),
        'raum-sw': ('p158.jpg', 'Angelina zwischen Tafel und Fenster, schwarzweiss', '50% 30%', 1350, 1688),
        'gaeste': ('p155.jpg', 'Deine Gäste am Tisch, Angelina im Hintergrund', '50% 45%', 1080, 1350),
        'service': ('p140.jpg', 'Angelina serviert am Tisch', '50% 35%', 1080, 1350),
        'handschuh': ('handschuh.jpg', 'Weisser Handschuh, die Flasche in der Hand', '50% 45%', 1080, 1350),
        'reichen': ('p151.jpg', 'Angelina reicht einen Teller', '50% 40%', 1080, 1350),
        'festtafel': ('festtafel.jpg', 'Die gedeckte Festtafel mit Kerzen', '50% 55%', 1350, 1688)}
def img(k, lage=None):
    b, alt, l, w, h = BILD[k]
    return '<img src="../../bilder/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async" style="object-position:%s">' % (b, alt, w, h, lage or l)
def fig(k, kl='', lage=None):
    return '<figure class="bi %s">%s</figure>' % (kl, img(k, lage))

HELL, DUNKEL = 'ab hell tap-h', 'ab dunkel tapete'
F = []  # (name, satz, klasse der section, html, css)

# 0 Heute
A0 = '<section class="ab hell tap-h abend">'
a = quelle.index(A0)
b = quelle.index('</section>', a)
heute = quelle[a + len(A0):b].replace('src="bilder/', 'src="../../bilder/').replace('href="index.html#', 'href="../../index.html#')
F.append(('Heute', 'Der Stand von heute: helle Karte links über dem grossen Bild.', HELL, heute, ''))

# Bühne: Bild und Karte im selben Raster, die Karte steht immer mittig auf der Bildhöhe
BU_CSS = '''.bu{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));align-items:center}
.bu__b{grid-column:5/13;grid-row:1;height:min(84vh,800px)}
.bu__k{grid-column:1/6;grid-row:1;position:relative;z-index:2;padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten);color:var(--tinte)}
.bu__k .kap{color:var(--berry)}.bu__k .t2{font-size:clamp(2.4rem,3.8vw,3.9rem);color:var(--tinte)}.bu__k .t2 em{color:var(--berry)}
.bu--r .bu__b{grid-column:1/9}.bu--r .bu__k{grid-column:8/13}
@media(max-width:900px){.bu{grid-template-columns:minmax(0,1fr)}.bu__b,.bu--r .bu__b{grid-column:1;grid-row:1;height:96vw}.bu__k,.bu--r .bu__k{grid-column:1;grid-row:2;margin-top:-60px}}'''
def BU(kl, bild, karte, lage=None, rechts=False):
    return '<div class="in bu %s%s" data-gruppe><figure class="bi bu__b">%s</figure><div class="bu__k">%s</div></div>' % (kl, ' bu--r' if rechts else '', img(bild, lage), karte)

# 1 Gespiegelt
F.append(('Gespiegelt', 'Bild links, Karte rechts, mittig auf der Bildhöhe.', HELL,
BU('g1', 'raum', TEXT + KN(), rechts=True), BU_CSS))

# 2 Auf Dunkel
F.append(('Auf Dunkel', 'Der Abschnitt auf der dunklen Tapete, die helle Karte mittig vor dem Bild.', DUNKEL,
BU('g2', 'raum', TEXT + KN()), ''))

# 3 Berry-Karte
F.append(('Berry-Karte', 'Die Karte in ihrer Fliegenfarbe Berry, Schrift in Sand und Weiss, der Knopf hell.', HELL,
BU('g3', 'raum', TEXT + KN('kn--hell')),
'''.g3 .bu__k{background:linear-gradient(180deg,#5A2838,var(--berry));color:var(--weiss);box-shadow:var(--schatten),inset 0 1px 0 rgba(255,255,255,.12)}
.g3 .bu__k .kap{color:var(--sand)}.g3 .bu__k .t2{color:var(--weiss)}.g3 .bu__k .t2 em{color:var(--sand)}'''))

# 4 Nachtkarte, Schwarzweiss
F.append(('Nachtkarte, Schwarzweiss', 'Das Bild in Schwarzweiss, die Karte in Night, der Knopf hell.', HELL,
BU('g4', 'raum-sw', TEXT + KN('kn--hell'), '50% 32%'),
'''.g4 .bu__k{background:var(--night);color:var(--weiss)}
.g4 .bu__k .kap{color:var(--sand)}.g4 .bu__k .t2{color:var(--weiss)}.g4 .bu__k .t2 em{color:var(--sand)}'''))

# 5 Die Gäste im Bild
F.append(('Die Gäste im Bild', 'Im Bild sitzen deine Gäste am Tisch, Angelina steht hinten; die Karte mittig davor.', HELL,
BU('g5', 'gaeste', TEXT + KN(), '50% 50%'), ''))

# 6 Die gedeckte Tafel
F.append(('Die gedeckte Tafel', 'Statt Angelina die gedeckte Festtafel im Bild, die Karte mittig davor.', HELL,
BU('g6', 'festtafel', TEXT + KN(), '50% 55%'), ''))

# 7 Zwei Bilder, Karte dazwischen
F.append(('Karte zwischen zwei Bildern', 'Links Angelina, rechts der Service am Tisch, die Karte liegt in der Mitte über beiden.', HELL,
f'''<div class="in g7" data-gruppe>{fig('raum', 'g7__a')}<div class="g7__k">{TEXT}{KN()}</div>{fig('service', 'g7__b')}</div>''',
'''.g7{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr) minmax(0,1fr);align-items:center}
.g7 .bi{aspect-ratio:4/5}
.g7__k{position:relative;z-index:2;margin:0 -12%;padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.g7__k .t2{font-size:clamp(2.4rem,3.8vw,3.9rem)}
@media(max-width:900px){.g7{grid-template-columns:1fr 1fr}.g7__a{grid-row:1}.g7__b{grid-row:1}.g7__k{grid-column:1/3;margin:-60px 0 0}}'''))

# 8 Bildgruppe um die Karte
F.append(('Bildgruppe um die Karte', 'Wie «Kaum sitzt du» auf der Startseite: die Karte oben in der Mitte, vier Bilder des Abends darum.', HELL,
f'''<div class="in"><div class="bento g8" data-gruppe>{fig('raum', 'be__1')}<div class="be__k g8__k">{TEXT}{KN(mitte=True)}</div>{fig('service', 'be__2')}{fig('handschuh', 'be__3')}{fig('gaeste', 'be__4')}</div></div>''',
'''.g8{grid-template-rows:clamp(300px,25vw,380px) clamp(220px,19vw,300px)}
.g8__k .t2{font-size:clamp(2.4rem,3.6vw,3.8rem)}.g8__k .t2 em{display:inline}.g8__k .lt2{margin-left:auto;margin-right:auto}'''))

# 9 Collage
F.append(('Collage', 'Grosses Bild, ein zweites kleineres liegt unten rechts davor, die Karte mittig links über der Bildkante.', HELL,
f'''<div class="in g9"><div class="g9__c" data-gruppe>{fig('raum', 'g9__a')}{fig('reichen', 'g9__b sw')}</div><div class="g9__k" data-gruppe><div>{TEXT}{KN()}</div></div></div>''',
'''.g9{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));align-items:center}
.g9__c{grid-column:5/13;grid-row:1;position:relative;height:min(92vh,880px)}
.g9__c .bi{position:absolute}.g9__a{left:0;top:0;width:78%;height:88%}.g9__b{right:0;bottom:0;width:34%;height:44%;z-index:2}
.g9__k{grid-column:1/6;grid-row:1;position:relative;z-index:3}
.g9__k>div{padding:clamp(30px,3.4vw,52px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.g9__k .t2{font-size:clamp(2.4rem,3.8vw,3.9rem)}
@media(max-width:900px){.g9{grid-template-columns:minmax(0,1fr)}.g9__c{grid-column:1;height:130vw}.g9__a{width:84%;height:80%}.g9__b{width:44%;height:36%}.g9__k{grid-column:1;grid-row:2;margin-top:-40px}}'''))

# 10 Kopf mittig, drei Bilder
F.append(('Kopf mittig, drei Bilder', 'Siegel, Titel und Satz mittig wie die Kapitelköpfe, darunter drei Bilder, das mittlere grösser.', HELL,
f'''<div class="in g10"><header class="ko"><svg class="ko__sg" viewBox="0 0 691 956" fill="currentColor" aria-hidden="true"><use href="#siegel"/></svg>{KAP}{T2()}<p class="lt2" data-t>Du bleibst Gastgeber und bestimmst, wie dein Abend gestaltet wird. Ich ergänze dich individuell nach deinen Wünschen und Bedürfnissen.</p>{KN(mitte=True)}</header>
<div class="g10__r" data-gruppe>{fig('service')}{fig('raum')}{fig('gaeste')}</div></div>''',
'''.g10 .ko{margin-bottom:clamp(44px,5vw,70px)}.g10 .ko .lt2{margin-left:auto;margin-right:auto}
.g10__r{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:clamp(12px,1.4vw,22px);align-items:center}
.g10__r .bi{aspect-ratio:4/5}.g10__r .bi:nth-child(2){aspect-ratio:4/5.2}
@media(max-width:900px){.g10__r{grid-template-columns:1fr 1fr}.g10__r .bi:nth-child(2){grid-column:1/3;grid-row:1}}'''))

# 11 Ohne Karte, grosser Titel
F.append(('Ohne Karte, grosser Titel', 'Keine Karte: Titel gross direkt auf der Tapete, das Bild rechts daneben im Hochformat.', HELL,
f'''<div class="in an g11"><div data-gruppe><div>{KAP}{T2()}{P}{KN()}</div></div>{'<div data-gruppe>' + fig('raum') + '</div>'}</div>''',
'''.g11{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(40px,6vw,110px);align-items:center}
.g11 .t2{font-size:clamp(3.4rem,7vw,7.4rem);line-height:.96}
.g11 .lt2{font-size:clamp(1.05rem,1.3vw,1.25rem)}
.g11 .bi{aspect-ratio:4/5;max-height:860px}
@media(max-width:900px){.g11{grid-template-columns:1fr}}'''))

# 12 Hochformat, Karte daneben
F.append(('Hochformat, Karte daneben', 'Das ganze Hochformat ohne Beschnitt links, die breitere Karte greift von rechts über die Bildkante.', HELL,
f'''<div class="in g12" data-gruppe>{fig('raum', 'g12__b')}<div class="g12__k">{TEXT}{KN()}</div></div>''',
'''.g12{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:center}
.g12__b{aspect-ratio:4/5;max-height:900px}
.g12__k{position:relative;z-index:2;margin-left:-14%;padding:clamp(34px,4vw,64px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.g12__k .t2{font-size:clamp(2.8rem,4.8vw,5rem)}
.g12__k .lt2{font-size:clamp(1.05rem,1.25vw,1.2rem)}
@media(max-width:900px){.g12{grid-template-columns:1fr}.g12__k{margin:-60px 0 0}}'''))

# 13 Karte quer
F.append(('Karte quer', 'Breites Bild oben, darunter eine querliegende Karte über die Bildkante: Titel links, Satz und Knopf rechts.', HELL,
f'''<div class="in g13" data-gruppe>{fig('raum', 'g13__b', '50% 26%')}<div class="g13__k"><div>{KAP}{T2()}</div><div>{P}{KN()}</div></div></div>''',
'''.g13{max-width:1240px}
.g13__b{aspect-ratio:16/8.4}
.g13__k{position:relative;z-index:2;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,4vw,70px);align-items:end;width:88%;margin:-120px auto 0;padding:clamp(30px,3.6vw,56px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}
.g13__k .t2{font-size:clamp(2.8rem,4.8vw,5rem)}.g13__k .lt2{margin-top:0}
@media(max-width:900px){.g13__b{aspect-ratio:4/5}.g13__k{grid-template-columns:1fr;width:100%;margin-top:-60px}}'''))

# 14 Dunkel, ohne Karte
F.append(('Dunkel, ohne Karte', 'Auf der dunklen Tapete: Bild links, Titel in Weiss und Sand rechts daneben, heller Knopf.', DUNKEL,
f'''<div class="in g14">{'<div data-gruppe>' + fig('raum') + '</div>'}<div data-gruppe><div>{KAP}{T2()}{P}{KN('kn--hell')}</div></div></div>''',
'''.g14{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(40px,6vw,110px);align-items:center}
.g14 .t2{font-size:clamp(3.4rem,7vw,7.4rem);line-height:.96}
.g14 .lt2{font-size:clamp(1.05rem,1.3vw,1.25rem)}
.g14 .bi{aspect-ratio:4/5;max-height:860px}
@media(max-width:900px){.g14{grid-template-columns:1fr}}'''))

# 15 Breite Karte, zwei Knöpfe
F.append(('Breite Karte, zwei Knöpfe', 'Die Karte breiter mit grösserem Titel und beiden Wegen: Erstgespräch und Kaffee.', HELL,
BU('g15', 'raum', TEXT + KN2()),
'''.g15 .bu__b{grid-column:6/13}.g15 .bu__k{grid-column:1/8}
.g15 .bu__k .t2{font-size:clamp(3rem,5vw,5.4rem)}.g15 .bu__k .lt2{font-size:clamp(1.05rem,1.25vw,1.2rem)}'''))

assert len(F) == 16, len(F)

# ---------- Seite zusammensetzen ----------
s = quelle
s = s.replace('"../marke/', '"../../../marke/')
import re
s = re.sub(r'(href|src)="(?!https?:|mailto:|#|\.\./|/)([^"]+)"', r'\1="../../\2"', s)

fassungen = ''.join(f'<div class="wv" data-n="{n}" data-kl="{kl}"{"" if n == 0 else " hidden"}>{h}</div>' for n, (_, _, kl, h, _) in enumerate(F))
neu = f'<section class="{HELL}" id="gastgeber">{fassungen}</section>'
a = s.index('<section class="ab hell tap-h abend">')
b = s.index('</section>', a) + len('</section>')
s = s[:a] + neu + s[b:]

css = '\n'.join(c for (_, _, _, _, c) in F)
css += '''
.wl{position:fixed;z-index:999;left:50%;bottom:18px;transform:translateX(-50%);display:flex;gap:4px;align-items:center;padding:6px;border-radius:99px;background:rgba(12,10,11,.9);color:#fff;font:500 13px/1 system-ui,sans-serif;box-shadow:0 10px 30px -10px #000;border:1px solid rgba(225,207,197,.25);max-width:calc(100vw - 24px)}
.wl button{all:unset;cursor:pointer;padding:10px 16px;border-radius:99px;color:#fff}.wl button:hover{background:rgba(255,255,255,.1)}
.wl span{padding:10px 10px;white-space:nowrap;opacity:.9;overflow:hidden;text-overflow:ellipsis}.wl span b{font-weight:600;color:#E1CFC5}
.wl .wl__a{background:#fff;color:#111;padding:10px 16px}
'''
namen = [[n, satz] for (n, satz, _, _, _) in F]
js = '''<script>(function(){
var N=%s, q=new URLSearchParams(location.search), n=+(q.get('f')||0), ab=document.getElementById('gastgeber');
var wv=[].slice.call(ab.querySelectorAll(':scope>.wv'));
function zeige(k,springen){n=(k+N.length)%%N.length;wv.forEach(function(v){v.hidden=+v.dataset.n!==n;if(+v.dataset.n===n)ab.className=v.dataset.kl;});
 document.querySelector('[data-wl-nr]').innerHTML='<b>'+n+'</b> / '+(N.length-1)+' · '+N[n][0];
 document.title=n+' · '+N[n][0]+' · Du bleibst Gastgeber';
 var u=new URL(location.href);u.searchParams.set('f',n);history.replaceState(null,'',u);
 if(springen){scrollTo({top:ab.getBoundingClientRect().top+scrollY,behavior:'instant'});}}
document.querySelector('[data-wl-zur]').addEventListener('click',function(){zeige(n-1,true)});
document.querySelector('[data-wl-vor]').addEventListener('click',function(){zeige(n+1,true)});
addEventListener('keydown',function(e){if(e.target.matches('input,textarea,select'))return;if(e.key==='ArrowRight')zeige(n+1,true);if(e.key==='ArrowLeft')zeige(n-1,true)});
zeige(n,false);
addEventListener('load',function(){setTimeout(function(){scrollTo({top:ab.getBoundingClientRect().top+scrollY,behavior:'instant'});},50)});
})();</script>'''
leiste = '<div class="wl"><button type="button" data-wl-zur aria-label="Vorige Fassung">‹ Zurück</button><span data-wl-nr></span><button type="button" class="wl__a" data-wl-vor aria-label="Nächste Fassung">Weiter ›</button></div>'
s = s.replace('</head>', '<style>' + css + '</style>\n</head>', 1)
s = s.replace('</body>', leiste + (js % json.dumps(namen, ensure_ascii=False)) + '</body>', 1)
s = s.replace('<title>', '<title>Fassungen Du bleibst Gastgeber · ', 1)
open(os.path.join(H, 'index.html'), 'w', encoding='utf-8').write(s)
open(os.path.join(H, 'fassungen.md'), 'w', encoding='utf-8').write('# Leistungen · «Du bleibst Gastgeber» · 15 Fassungen (05.11.2026)\n\n' + '\n'.join(f'{n}. **{a}** — {b}' for n, (a, b, _, _, _) in enumerate(F)) + '\n')
print('ok', len(s))
