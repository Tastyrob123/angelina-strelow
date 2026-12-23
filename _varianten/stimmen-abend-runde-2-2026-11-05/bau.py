#!/usr/bin/env python3
"""Angelina Strelow · Unterseite Stimmen · Abschnitt «Ein Abend · Dezember 2025»: Runde 2, 15 Fassungen (05.11.2026).
Runde 1 (../stimmen-abend-runde-1-2026-11-05/) setzte nur die Bausteine der Seite neu zusammen. Robert: «immer wieder dieselben
Vorstellungen … total homogen … was passt, was weiterdenkt und den Stil der Seite aufgreift, aber halt jetzt nicht aussieht wie der
Rest der Seite.» Diese Runde: dieselben Stoffe (Night, Sand, Berry, Della Respira, Montserrat, Raute aus der Fliege, runde Ecken),
aber Formen, die nirgends sonst auf der Seite stehen. Nur Fotos dieses Abends, Text wörtlich.   python3 bau.py   → 00.html … 15.html"""
import html, json, os, re, random
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('vy.css', 'vy.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab dunkel tapete abend">')
Z = basis.index('</section>', A) + len('</section>')

KAP, T1, T2 = 'Ein Abend · Dezember 2025', 'Stell dir vor,', 'du darfst einfach Gast sein.'
S1 = 'Klaus und Tanja haben mir ihr Vertrauen geschenkt, und ich durfte ihren Abend in ihren eigenen vier Wänden begleiten.'
S2 = 'Vom Sektempfang über ein Flying Buffet bis zur Sitzordnung mit Memory-Spiel.'
S3 = 'Das Dreigängemenü, liebevoll von Klaus selbst zubereitet, hatte das Gänseessen als zentrales Thema und wurde begleitet von abgestimmten Weinen.'
SATZ = ' '.join((S1, S2, S3))
I = {'teller': ('teller.jpg', 'Der Gang kommt', '50% 50%'), 'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%'),
     'p155': ('p155.jpg', 'Der Abend im Gange', '50% 50%'), 'tisch': ('tisch.jpg', 'Nachschenken am Tisch', '50% 40%'),
     'p151': ('p151.jpg', 'Flaschen und Gläser für den Empfang', '50% 50%'), 'p150': ('p150.jpg', 'Die gedeckte Tafel im Abendlicht', '50% 50%'),
     'p136': ('p136.jpg', 'Angelina schenkt am Tisch ein', '50% 35%'), 'tafel': ('tafel.jpg', 'Die lange Tafel', '50% 55%'),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%')}
STATIONEN = [('Sektempfang', 'p151'), ('Flying Buffet', 'p150'), ('Sitzordnung mit Memory-Spiel', 'tafel'), ('Dreigängemenü', 'teller'), ('Abgestimmte Weine', 'tisch')]


def im(n, lage=None, kl=''):
    b, alt, l = I[n]; return B.img(b, alt, lage or l).replace('<img ', '<img class="%s" ' % kl if kl else '<img ', 1)
def url(n): return '../../bilder/' + I[n][0]
KAPH = B.kap(KAP)
TITEL = B.titel(T1, T2)
S = '<p class="lt2" data-t>%s</p>' % e(SATZ)
SG = B.sv('siegel', 'vy__sg')
def sek(n, inner, grund='dunkel tapete'): return '<section class="ab %s vy vys%02d" id="abend-kap">%s</section>' % (grund, n, inner)

V = []

# 01 Bilder in der Titelzeile: der Titel steht riesig, zwischen seinen Wörtern sitzen drei Bilder als runde Kapseln und öffnen sich.
def v01(n):
    cap = lambda x, k: '<span class="vy01__c" style="--k:%d"><span>%s</span></span>' % (k, im(x))
    t = '<h2 class="vy01__t" data-v>Stell dir vor, %s <em>du darfst %s einfach Gast %s sein.</em></h2>' % (cap('tisch', 0), cap('kerzen', 1), cap('teller', 2))
    return sek(n, '<div class="in vy01">%s%s%s<p class="vy01__s" data-t>%s</p></div>' % (SG, KAPH, t, e(SATZ)))
V.append(('Bilder in der Titelzeile', v01))

# 02 Bild im Schriftzug: «Gast sein.» über die ganze Breite, die Buchstaben sind mit dem Foto vom Tisch gefüllt.
V.append(('Bild im Schriftzug', lambda n: sek(n, '<div class="in vy02"><div class="vy02__o"><div>%s%s<p class="vy02__a">%s <em>du darfst einfach</em></p></div><p class="lt2" data-t>%s</p></div><h2 class="vy02__w" data-v aria-label="%s %s"><span style="background-image:url(%s)">Gast sein.</span></h2></div>' % (
    SG, KAPH, e(T1), e(SATZ), e(T1), e(T2), url('kerzen')))))

# 03 Raute als Fenster: das Bild steht in der Raute aus der Fliege, der Titel teilt sich links und rechts davon.
V.append(('Raute als Fenster', lambda n: sek(n, '<div class="in vy03"><div class="vy03__r">%s<h2 class="vy03__l">%s</h2><div class="vy03__d" data-v><span class="vy03__lin"></span><div class="vy03__m">%s</div></div><h2 class="vy03__rt"><em>%s</em></h2></div><p class="lt2 vy03__s" data-t>%s</p></div>' % (
    '', e(T1), im('p136'), e(T2), e(SATZ)))))

# 04 Rautengitter aus Fotos: die Tapete wird zum Bild, neun Rauten mit den Fotos des Abends greifen ineinander.
def v04(n):
    pos = [(0, 0), (2, 0), (4, 0), (1, 1), (3, 1), (5, 1), (0, 2), (2, 2), (4, 2)]
    r = ''.join('<div class="vy04__r" style="--x:%d;--y:%d;--k:%d">%s</div>' % (x, y, k, im(b)) for k, ((x, y), b) in enumerate(zip(pos, ('teller', 'kerzen', 'p155', 'tisch', 'p151', 'p150', 'p136', 'tafel', 'p132'))))
    return sek(n, '<div class="in vy04"><div class="vy04__t">%s%s%s%s</div><div class="vy04__g" data-v>%s</div></div>' % (SG, KAPH, TITEL, S, r))
V.append(('Rautengitter aus Fotos', v04))

# 05 Kino: Vorspann mit Titel, dann ein Breitbild; die drei Sätze laufen als Untertitel, das Bild wechselt mit ihnen.
V.append(('Kino mit Untertiteln', lambda n: sek(n, '<div class="vy05__v">%s<h2 class="vy05__t">%s <em>%s</em></h2></div><div class="vy05__k" data-v data-kino><div class="vy05__b">%s%s%s</div><span class="vy05__bal vy05__bal--o"></span><span class="vy05__bal vy05__bal--u"></span><p class="vy05__s"><span class="an">%s</span><span>%s</span><span>%s</span></p></div>' % (
    KAPH, e(T1), e(T2), im('p136', '50% 40%', 'an'), im('p151', '50% 55%'), im('teller', '50% 45%'), e(S1), e(S2), e(S3)), 'vy--kino')))

# 06 Stationen mit Bild an der Maus: die Stationen des Abends gross untereinander, beim Darüberfahren erscheint ihr Bild neben der Maus.
V.append(('Stationen, Bild folgt der Maus', lambda n: sek(n, '<div class="in vy06"><div class="vy06__o"><div>%s%s</div><div>%s</div></div><ul class="vy06__l" data-folge>%s</ul><div class="vy06__f" aria-hidden="true">%s</div></div>' % (
    KAPH, TITEL, S, ''.join('<li data-i="%d"><span>%s</span><i>%s</i></li>' % (k, e(t), im(b, None, 'vy06__h')) for k, (t, b) in enumerate(STATIONEN)),
    ''.join(im(b, None, 'vy06__fi') for t, b in STATIONEN)))))

# 07 Erzählt beim Lesen: links steht das Bild, rechts die drei Sätze nacheinander; bei jedem Satz wechselt das Bild.
V.append(('Erzählt beim Lesen', lambda n: sek(n, '<div class="vy07"><div class="vy07__l"><div class="vy07__b" data-bilder>%s%s%s%s</div></div><div class="vy07__r"><div class="vy07__s" data-schritt="0">%s%s</div><p class="vy07__s" data-schritt="1">%s</p><p class="vy07__s" data-schritt="2">%s</p><p class="vy07__s" data-schritt="3">%s</p></div></div>' % (
    im('kerzen', None, 'an'), im('p136'), im('p151'), im('teller'), KAPH, TITEL, e(S1), e(S2), e(S3)), 'dunkel tapete vy--voll')))

# 08 Der Faden: eine feine Linie in Sand zeichnet sich durch den Abschnitt und verbindet Titel, Bilder und Text.
V.append(('Der Faden', lambda n: sek(n, '<div class="in"><div class="vy08" data-v><svg class="vy08__p" viewBox="0 0 1000 1000" preserveAspectRatio="none" aria-hidden="true"><path d="M40 300 C 260 380, 520 80, 700 130 S 990 300, 760 360 S 330 330, 250 430 S 360 700, 470 760 S 700 620, 800 700"/></svg><div class="vy08__t">%s%s</div><figure class="bi vy08__a">%s</figure><figure class="bi vy08__b">%s</figure><p class="lt2 vy08__s" data-t>%s</p><figure class="bi vy08__c">%s</figure><figure class="bi vy08__d sw">%s</figure></div></div>' % (
    KAPH, TITEL, im('tisch'), im('teller'), e(SATZ), im('kerzen'), im('p155')))))

# 09 Jalousie: ein grosses Bild in sieben Streifen, die Streifen gleiten abwechselnd von oben und unten an ihren Platz.
V.append(('Jalousie', lambda n: sek(n, '<div class="in vy09"><div class="vy09__t">%s%s%s%s</div><div class="vy09__j" data-v>%s</div></div>' % (
    SG, KAPH, TITEL, S, ''.join('<div class="vy09__s" style="--i:%d">%s</div>' % (i, im('p136', '45% 40%')) for i in range(7))))))

# 10 Berry, dann Farbe: der Abschnitt in Berry, das Foto erst im Ton der Fliege, dann kommt langsam die Farbe.
V.append(('Berry, dann Farbe', lambda n: sek(n, '<div class="vy10"><div class="vy10__t">%s%s%s%s</div><div class="vy10__b" data-v>%s%s</div></div>' % (
    SG, KAPH, TITEL, S, im('tisch', '50% 35%', 'vy10__d'), im('tisch', '50% 35%', 'vy10__f')), 'vy--berry')))

# 11 Kontaktbogen: acht Bilder des Abends in Schwarzweiss wie ein Abzugsbogen, immer eines wird farbig.
V.append(('Kontaktbogen', lambda n: sek(n, '<div class="in"><div class="vy11__o"><div>%s%s</div>%s</div><div class="vy11__k" data-v data-bogen>%s</div></div>' % (
    KAPH, TITEL, S, ''.join('<div class="vy11__f" style="--k:%d">%s%s</div>' % (k, im(b, None, 'vy11__sw'), im(b, None, 'vy11__fa')) for k, b in enumerate(('p136', 'teller', 'p151', 'kerzen', 'tisch', 'p155', 'p150', 'p132')))))))

# 12 Titel über der Bildkante: die Tafel als breites Band bis an die Ränder, der grosse Titel sitzt halb darüber.
V.append(('Titel über der Bildkante', lambda n: sek(n, '<div class="in vy12__o"><div>%s%s</div>%s</div><h2 class="vy12__t" data-v><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></h2><div class="vy12__b" data-v>%s</div>' % (
    SG, KAPH, S, e(T1), e(T2), im('tafel', '50% 62%')), 'dunkel tapete vy--unten')))

# 13 Gesetzt wie ein Magazin: Titel zwischen zwei feinen Linien, der Text in zwei Spalten mit grossem Anfangsbuchstaben, daneben ein hohes Bild.
V.append(('Gesetzt wie ein Magazin', lambda n: sek(n, '<div class="in vy13"><header class="vy13__k">%s<h2 class="vy13__t">%s <em>%s</em></h2></header><div class="vy13__c"><p class="vy13__x" data-t>%s</p><figure class="vy13__f">%s<figcaption>%s</figcaption></figure></div></div>' % (
    KAPH, e(T1), e(T2), e(SATZ), '<div class="bi vy13__b">%s</div>' % im('p136'), B.kw('Angelina schenkt nach · Dezember 2025')))))

# 14 Bild durch die Tapete: das Foto liegt unter der Rautentapete, die Rauten lösen sich nach und nach und geben es frei.
def v14(n):
    random.seed(7)
    zellen = ''.join('<i style="--d:%dms"></i>' % random.randint(0, 1800) for _ in range(16 * 16))
    return sek(n, '<div class="in"><div class="vy14__o"><div>%s%s%s</div>%s</div><div class="vy14__b" data-v>%s<div class="vy14__z" aria-hidden="true"><div>%s</div></div></div></div>' % (SG, KAPH, TITEL, S, im('kerzen', '50% 55%'), zellen))
V.append(('Bild durch die Tapete', v14))

# 15 Panorama: die lange Tafel als schmales Breitband, das ganz langsam vorbeizieht, Titel darüber, Text darunter.
V.append(('Panorama der Tafel', lambda n: sek(n, '<div class="in vy15__o">%s%s%s</div><div class="vy15__p" data-v><div class="vy15__z">%s%s%s%s</div></div><div class="in"><p class="lt2 vy15__s" data-t>%s</p></div>' % (
    SG, KAPH, TITEL, im('tafel', '50% 60%'), im('p150', '50% 55%'), im('tafel', '50% 60%'), im('p150', '50% 55%'), e(SATZ)))))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, fn) for n, (name, fn) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./|data:)')
for n, name, fn in liste:
    s = basis.replace('<section class="ab dunkel tapete abend">', '<section class="ab dunkel tapete abend" id="abend-kap">', 1) if fn is None else basis[:A] + fn(n) + basis[Z:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="vy.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="vy.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
print(len(V), 'Fassungen →', HIER)
