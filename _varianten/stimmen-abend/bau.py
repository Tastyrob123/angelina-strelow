#!/usr/bin/env python3
"""Angelina Strelow · Unterseite Stimmen · Abschnitt «Ein Abend · Dezember 2025»: Runde 3, 15 Fassungen (05.11.2026).
Runde 1 (nur Bausteine der Seite umgestellt): «immer wieder dieselben Vorstellungen … total homogen». Runde 2 (Kapseln im Titel,
Raute, Kino, Jalousie …): «gefällt mir nichts … muss besser zum Stil der Seite passen und generell geil sein».
Diese Runde: Stil der Seite wie auf der Startseite (grosse echte Fotos mit runden Ecken und tiefem Schatten, Della Respira gross,
Night mit Tapete, Sand, Berry, ruhige Bewegung: Hochschweben, Titel aus dem Schlitz, Heranziehen, Aufsteigen im Feld), aber
Anordnungen, die es auf der Seite noch nicht gibt. Keine Effekt-Spielereien. Nur Fotos dieses Abends, Text wörtlich.
python3 bau.py → 00.html … 15.html"""
import html, json, os, re
import importlib.util

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
B = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(B)
e = html.escape
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('vw.css', 'vw.js', 'bau.py'))))

basis = open(os.path.join(W, 'stimmen.html')).read()
A = basis.index('<section class="ab dunkel tapete abend">')
Z = basis.index('</section>', A) + len('</section>')

KAP, T1, T2 = 'Ein Abend · Dezember 2025', 'Stell dir vor,', 'du darfst einfach Gast sein.'
S1 = 'Klaus und Tanja haben mir ihr Vertrauen geschenkt, und ich durfte ihren Abend in ihren eigenen vier Wänden begleiten.'
S2 = 'Vom Sektempfang über ein Flying Buffet bis zur Sitzordnung mit Memory-Spiel.'
S3 = 'Das Dreigängemenü, liebevoll von Klaus selbst zubereitet, hatte das Gänseessen als zentrales Thema und wurde begleitet von abgestimmten Weinen.'
SATZ = ' '.join((S1, S2, S3))
I = {'teller': ('teller.jpg', 'Der Gang kommt', '50% 50%', 0), 'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%', 0),
     'p155': ('p155.jpg', 'Der Abend im Gange', '50% 45%', 1), 'tisch': ('tisch.jpg', 'Nachschenken am Tisch', '50% 40%', 0),
     'p151': ('p151.jpg', 'Flaschen und Gläser für den Empfang', '50% 50%', 1), 'p150': ('p150.jpg', 'Die gedeckte Tafel im Abendlicht', '50% 50%', 0),
     'p136': ('p136.jpg', 'Angelina schenkt am Tisch ein', '50% 35%', 0), 'tafel': ('tafel.jpg', 'Die lange Tafel', '50% 55%', 0),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%', 0)}
ST = [('Sektempfang', 'p151', ''), ('Flying Buffet', 'p150', ''), ('Sitzordnung mit Memory-Spiel', 'tafel', ''),
      ('Dreigängemenü', 'teller', 'Liebevoll von Klaus selbst zubereitet, das Gänseessen als zentrales Thema.'), ('Abgestimmte Weine', 'tisch', '')]


def im(n, lage=None): b, alt, l, sw = I[n]; return B.img(b, alt, lage or l)
def fi(n, kl='', k=0, v='', zeile='', lage=None):
    b, alt, l, sw = I[n]
    z = '<figcaption>%s</figcaption>' % B.kw(zeile) if zeile else ''
    return '<figure class="bi %s%s%s" style="--k:%d"%s>%s%s</figure>' % (kl, ' sw' if sw else '', (' ' + v) if v else '', k, ' data-v' if v else '', im(n, lage), z)
SG = B.sv('siegel', 'vw__sg')
KAPH = B.kap(KAP)
TITEL = B.titel(T1, T2)
S = '<p class="lt2" data-t>%s</p>' % e(SATZ)
KN = '<div class="knr">%s</div>' % B.kn('Deinen Abend anfragen', 'index.html#anfrage', 'kn--hell')
def sek(n, inner, grund='dunkel tapete'): return '<section class="ab %s vw vws%02d" id="abend-kap">%s</section>' % (grund, n, inner)
def kopf2(): return '<div class="vw__o"><div>%s%s%s</div><div>%s</div></div>' % (SG, KAPH, TITEL, S)

V = []
# 01 Doppelseite: zwei grosse Fotos nebeneinander, ungleich breit und versetzt, wie eine aufgeschlagene Seite; Titel oben, Text unter dem kleinen Bild.
V.append(('Doppelseite', lambda n: sek(n, '<div class="in"><div class="vw01"><div class="vw01__t">%s%s%s</div>%s<div class="vw01__r">%s%s%s</div></div></div>' % (
    SG, KAPH, TITEL, fi('p136', 'vw01__a', 0, 'v-z'), fi('kerzen', 'vw01__b', 1, 'v-z'), S, KN))))

# 02 Der Abend im Verlauf: eine feine Linie in der Mitte wächst nach unten, an ihr die Stationen im Wechsel links und rechts, jede mit grossem Foto.
def v02(n):
    r = ''.join('<article class="vw02__e vw02__e--%d v-s" data-v><figure class="bi vw02__b%s">%s</figure><i class="vw02__p" aria-hidden="true"></i><div class="vw02__x"><h3>%s</h3>%s</div></article>' % (
        i % 2, ' sw' if I[b][3] else '', im(b), e(t), ('<p>%s</p>' % e(u)) if u else '') for i, (t, b, u) in enumerate(ST))
    return sek(n, '<div class="in">%s<div class="vw02" data-v><span class="vw02__l"></span>%s</div></div>' % (B.kopf(KAP, T1, T2, SATZ), r))
V.append(('Der Abend im Verlauf', v02))

# 03 Karten, die sich stapeln: jeder der drei Sätze eine grosse Tafel mit Foto, beim Lesen legt sich die nächste darüber.
def v03(n):
    k = ''.join('<article class="vw03__k" style="--i:%d"><figure class="bi vw03__b%s">%s</figure><div class="vw03__x">%s<p class="vw03__z">%s</p></div></article>' % (
        i, ' sw' if I[b][3] else '', im(b), B.kap(KAP), e(z)) for i, (z, b) in enumerate(((S1, 'p136'), (S2, 'p151'), (S3, 'teller'))))
    return sek(n, '<div class="in">%s<div class="vw03">%s</div></div>' % ('<div class="vw__o"><div>%s%s%s</div><div></div></div>' % (SG, KAPH, TITEL), k))
V.append(('Karten, die sich stapeln', v03))

# 04 Bild wählen: ein grosses Foto, rechts Titel, Text und die Stationen; wer über eine Station fährt, sieht ihr Bild.
V.append(('Bild wählen', lambda n: sek(n, '<div class="in vw04" data-wahl><div class="vw04__b">%s</div><div class="vw04__t">%s%s%s<ul class="vw04__l">%s</ul></div><p class="vw04__z">%s</p></div>' % (
    ''.join(im(b).replace('<img ', '<img class="ist" ' if i == 0 else '<img ', 1) for i, (t, b, u) in enumerate(ST)),
    KAPH, TITEL, S, ''.join('<li><button type="button" data-i="%d"%s>%s</button></li>' % (i, ' class="ist"' if i == 0 else '', e(t)) for i, (t, b, u) in enumerate(ST)),
    ''.join('<span%s>%s</span>' % (' class="ist"' if i == 0 else '', B.kw(t)) for i, (t, b, u) in enumerate(ST))))))

# 05 Triptychon: drei hohe Fotos in der Mitte, das mittlere grösser und höher, Titel darüber, Text darunter; das mittlere schwebt zuerst.
V.append(('Triptychon', lambda n: sek(n, '<div class="in">%s<div class="vw05" data-gruppe>%s%s%s</div><p class="lt2 vw05__s" data-t>%s</p></div>' % (
    '<header class="ko">%s%s%s</header>' % (B.sv('siegel', 'ko__sg'), KAPH, TITEL), fi('teller', 'vw05__a'), fi('p136', 'vw05__m'), fi('kerzen', 'vw05__c'), e(SATZ)))))

# 06 Breitbild: ein sehr breites Foto mit runden Ecken, der Titel steht unten links im Bild; darunter der Text in zwei Spalten.
V.append(('Breitbild mit Titel', lambda n: sek(n, '<div class="in"><div class="vw06" data-v>%s<div class="vw06__t">%s<h2 class="vw06__h"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></h2></div></div><div class="vw06__s"><p data-t>%s</p><p data-t>%s %s</p></div></div>' % (
    im('p150', '50% 50%'), KAPH, e(T1), e(T2), e(S1), e(S2), e(S3)))))

# 07 Platte in Sand: eine helle Fläche in Sand mit Titel in Berry, ein Foto ragt oben aus der Fläche heraus.
V.append(('Platte in Sand', lambda n: sek(n, '<div class="in"><div class="vw07" data-v><div class="vw07__t">%s%s%s%s</div>%s</div></div>' % (
    B.sv('siegel', 'vw__sg vw07__sg'), KAPH, TITEL, S, fi('tisch', 'vw07__b', 0, 'v-s')))))

# 08 Aufmacher: Titel über die Breite, darunter ein grosses Foto und zwei kleine übereinander, der Text in zwei Spalten darunter.
V.append(('Aufmacher', lambda n: sek(n, '<div class="in"><div class="vw08__k">%s<h2 class="vw08__h">%s <em>%s</em></h2></div><div class="vw08" data-gruppe>%s%s%s</div><div class="vw08__s"><p data-t>%s</p><p data-t>%s %s</p></div></div>' % (
    KAPH, e(T1), e(T2), fi('p136', 'vw08__a'), fi('teller', 'vw08__b'), fi('kerzen', 'vw08__c'), e(S1), e(S2), e(S3)))))

# 09 Treppe: fünf Fotos der Stationen, jedes ein Stück höher als das vorige, darunter ihr Name; Titel und Text darüber.
V.append(('Treppe der Stationen', lambda n: sek(n, '<div class="in">%s<div class="vw09" data-gruppe>%s</div></div>' % (
    kopf2(), ''.join('<figure class="vw09__e">%s<figcaption><h3>%s</h3></figcaption></figure>' % (fi(b, 'vw09__b'), e(t)) for t, b, u in ST)))))

# 10 Halb und halb: links Titel und Text auf Night, rechts vier Fotos Kante an Kante über die volle Höhe, sie ziehen sich nacheinander heran.
V.append(('Halb und halb', lambda n: sek(n, '<div class="vw10"><div class="vw10__t">%s%s%s%s</div><div class="vw10__g">%s%s%s%s</div></div>' % (
    SG, KAPH, TITEL, S, fi('p136', '', 0, 'v-z'), fi('teller', '', 1, 'v-z'), fi('kerzen', '', 2, 'v-z'), fi('p155', '', 3, 'v-z')), 'dunkel tapete vw--voll')))

# 11 Stationen zum Aufklappen: links Titel und Text, rechts die Stationen untereinander; wer eine anklickt, sieht ihr Foto.
V.append(('Stationen zum Aufklappen', lambda n: sek(n, '<div class="in vw11"><div class="vw11__t">%s%s%s%s</div><div class="vw11__l" data-klapp>%s</div></div>' % (
    SG, KAPH, TITEL, S, ''.join('<div class="vw11__e%s"><button type="button"><span>%s</span><i aria-hidden="true"></i></button><div class="vw11__c">%s%s</div></div>' % (
        ' ist' if i == 0 else '', e(t), fi(b, 'vw11__b'), ('<p>%s</p>' % e(u)) if u else '') for i, (t, b, u) in enumerate(ST))))))

# 12 Plakat: der Titel gross in der Mitte, vier Fotos in verschiedenen Grössen an den Ecken, der Text darunter.
V.append(('Plakat', lambda n: sek(n, '<div class="in"><div class="vw12" data-gruppe>%s%s%s%s<div class="vw12__m">%s%s%s</div></div><p class="lt2 vw12__s" data-t>%s</p></div>' % (
    fi('teller', 'vw12__1'), fi('p151', 'vw12__2'), fi('kerzen', 'vw12__3'), fi('p136', 'vw12__4'), B.sv('siegel', 'ko__sg'), KAPH, TITEL, e(SATZ)))))

# 13 Ein Porträt, drei Szenen: links ein hohes Foto von Angelina am Tisch, rechts Titel und Text, darunter drei Szenen des Abends.
V.append(('Ein Porträt, drei Szenen', lambda n: sek(n, '<div class="in vw13">%s<div class="vw13__t">%s%s%s%s<div class="vw13__r" data-gruppe>%s%s%s</div></div></div>' % (
    fi('tisch', 'vw13__p', 0, 'v-z', '', '42% 40%'), SG, KAPH, TITEL, S, fi('teller', 'vw13__s'), fi('kerzen', 'vw13__s'), fi('p155', 'vw13__s')))))

# 14 Titel bleibt, Fotos ziehen vorbei: links Titel und Text stehen, rechts zwei versetzte Spalten mit grossen Fotos.
V.append(('Titel bleibt, Fotos ziehen', lambda n: sek(n, '<div class="vw14"><div class="vw14__l"><div class="vw14__t">%s%s%s%s</div></div><div class="vw14__r"><div>%s%s%s</div><div>%s%s%s</div></div></div>' % (
    SG, KAPH, TITEL, S, fi('p136', '', 0, 'v-s'), fi('teller', '', 0, 'v-s'), fi('p151', '', 0, 'v-s'), fi('kerzen', '', 0, 'v-s'), fi('tafel', '', 0, 'v-s'), fi('p155', '', 0, 'v-s')), 'dunkel tapete vw--voll')))

# 15 Ein Bild, eine Zeile: Titel mittig, darunter ein grosses breites Foto, unter ihm die Stationen in einer Zeile mit Rauten dazwischen.
V.append(('Ein Bild, eine Zeile', lambda n: sek(n, '<div class="in">%s%s<p class="vw15__z" data-t>%s</p><p class="lt2 vw15__s" data-t>%s</p></div>' % (
    '<header class="ko">%s%s%s</header>' % (B.sv('siegel', 'ko__sg'), KAPH, TITEL), fi('tafel', 'vw15__b', 0, 'v-z', '', '50% 60%'),
    '<i aria-hidden="true"></i>'.join('<span>%s</span>' % e(t) for t, b, u in ST), e(SATZ)))))

liste = [(0, 'Heutiger Stand', None)] + [(n, name, fn) for n, (name, fn) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./|data:)')
for n, name, fn in liste:
    s = basis.replace('<section class="ab dunkel tapete abend">', '<section class="ab dunkel tapete abend" id="abend-kap">', 1) if fn is None else basis[:A] + fn(n) + basis[Z:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="vw.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script><script src="vw.js?v=%s"></script></body>' % (NAMEN, n, VER, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
print(len(V), 'Fassungen →', HIER)
