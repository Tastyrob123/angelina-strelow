#!/usr/bin/env python3
"""Angelina Strelow · Seite «Leistungen» · Hero mit Bildkompositionen: 15 Fassungen (05.11.2026).
Robert nach der reinen Schrift-Runde: «Brauchst ja trotzdem schon Bilder, aber halt nicht so riesige Einzelbilder, sondern überleg dir doch
mal irgendwas Schönes.» Davor abgelehnt: grosses Foto seitlich, laufendes Band, gleichmässige Reihe, nur Schrift.
Darum: viele Fotos in mittlerer Grösse, komponiert wie eine Hängung, ein Mosaik, ein Bogen, ein Fenster, eine Treppe; der Titel gross mittendrin.
Jede Komposition wird auf einer Bühne in Prozent gesetzt (x, y, Breite, Höhe), damit sie bei jeder Bildschirmgrösse gleich bleibt.
Fotos nur solche, die auf «Leistungen» sonst nicht stehen (ausser der Flasche aus dem heutigen Kopf). Runde 2 (16–35) am selben Abend.   python3 bau.py → 00 … 35"""
import html, json, os, re
HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
import importlib.util
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e, kw, kap, kn, sv, img = html.escape, BAU.kw, BAU.kap, BAU.kn, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('bilder.css', 'bau.py'))))

basis = open(os.path.join(W, 'leistungen.html')).read()
A = basis.index('<section class="at sk" aria-label="Seitenkopf">')
B = basis.index('</section>', A) + len('</section>')
SATZ = 'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.'

F = {'flasche': ('flasche.jpg', 'Angelina präsentiert eine Flasche Wein', '50% 28%'),
     'hand': ('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Noir', '50% 45%'),
     'p132': ('p132.jpg', 'Ein Glas im Kerzenlicht', '50% 50%'),
     'p158': ('p158.jpg', 'Angelina zwischen den Stühlen', '50% 22%'),
     'kerzen': ('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%'),
     'p140': ('p140.jpg', 'Angelina am Tisch der Gäste', '50% 30%'),
     'tafel': ('tafel.jpg', 'Die gedeckte Tafel', '50% 55%'),
     'p156': ('p156.jpg', 'Wein wird eingeschenkt', '50% 40%'),
     'studio': ('studio.jpg', 'Angelina im weissen Hemd mit Fliege', '50% 20%'),
     'festtafel': ('festtafel.jpg', 'Eine Festtafel mit Kerzenleuchtern', '50% 50%'),
     'kirche': ('kirche.jpg', 'Angelina mit Champagner vor einem Kirchenfenster', '50% 30%'),
     'p155': ('p155.jpg', 'Gäste am Tisch, Angelina im Hintergrund', '50% 40%'),
     'dunkel': ('dunkel.jpg', 'Angelina, Porträt im Dunkeln', '50% 30%'),
     'p69': ('p69.jpg', 'Angelina am Fenster', '50% 30%'),
     'p89': ('p89.jpg', 'Angelina im Sessel', '50% 60%'),
     'fenster': ('studio-fenster.jpg', 'Angelina am Fenster, Porträt', '50% 25%')}
SW = {'p156', 'p158', 'p155', 'p89'}  # von Haus aus Schwarzweiss gezeigt


def bild(k, x, y, w, h, i=0, sw=None, kl='', zeile='', extra=''):
    b, alt, l = F[k]
    s = (k in SW) if sw is None else sw
    z = '<figcaption>%s</figcaption>' % kw(zeile) if zeile else ''
    return '<figure class="hb %s%s" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%;--k:%d%s">%s%s</figure>' % (
        kl, ' sw' if s else '', x, y, w, h, i, extra, img(b, alt, l, True), z)


def text(x, y, w, h, kl='', knoepfe=1, dunkel=False, siegel=True, karte=False, satz=True):
    kh = ' kn--hell' if dunkel else ''
    k2 = kn('Der Abend', 'index.html#abend', kh) if knoepfe == 2 else ''
    unten = '<p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s%s</div>' % (e(SATZ), kn('Abend anfragen', 'index.html#anfrage', kh), k2) if satz else ''
    return ('<div class="ht %s%s" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%"><div class="ht__i">%s%s%s%s</div></div>' % (
        kl, ' ht--karte' if karte else '', x, y, w, h, sv('siegel', 'ak__sg') if siegel else '', kap('Leistungen'),
        BAU.titel('Ich halte dir', 'den Rücken frei.', 'h1', 'ak__t'), unten))


def sek(n, inner, grund=''):
    return '<section class="at hk hk%02d %s" id="kopf" aria-label="Seitenkopf"><div class="hk__b">%s</div></section>' % (n, grund, inner)


V = []  # (Name, Funktion, Körperklasse)

# 01 Hängung um den Titel: der Titel auf einer hellen Karte in der Mitte, sieben Fotos verschiedener Grösse rundherum wie an einer Wand.
V.append(('Hängung um den Titel', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 19.5, 55, 0), bild('p158', 0, 58, 19.5, 42, 4),
    bild('tafel', 21, 0, 20, 33, 1), bild('hand', 42.5, 0, 15, 33, 2), bild('kerzen', 59, 0, 20, 33, 3),
    bild('p140', 80.5, 0, 19.5, 40, 5), bild('flasche', 80.5, 43, 19.5, 57, 6),
    text(21, 36, 58, 64, karte=True, siegel=False)])), ''))

# 02 Hängung auf Night: Titel unten links, die Fotos füllen oben und rechts.
V.append(('Hängung auf Night', lambda n: sek(n, ''.join([
    bild('festtafel', 0, 0, 27, 37, 0), bild('dunkel', 29, 0, 14, 37, 1), bild('p132', 45, 0, 13, 37, 2),
    bild('kirche', 60, 0, 19, 52, 3), bild('hand', 81, 0, 19, 32, 4), bild('p156', 60, 55, 19, 45, 5), bild('p140', 81, 35, 19, 65, 6),
    text(0, 40, 58, 60, dunkel=True, kl='ht--links', siegel=False)]), 'dunkel tapete'), 'hvd'))

# 03 Schwarzweiss mit einem Farbpunkt: Titel oben in der Mitte, alle Fotos schwarzweiss, nur die Flasche in Farbe.
V.append(('Schwarzweiss, ein Farbpunkt', lambda n: sek(n, ''.join([
    bild('p69', 0, 0, 19.5, 62, 0, True), bild('p89', 0, 65, 19.5, 35, 4, True),
    bild('p155', 21, 65, 18, 35, 1, True), bild('flasche', 41, 60, 18, 40, 2, False), bild('p156', 61, 65, 18, 35, 3, True),
    bild('fenster', 80.5, 0, 19.5, 40, 5, True), bild('p158', 80.5, 43, 19.5, 57, 6, True),
    text(21, 0, 58, 62, siegel=False)])), ''))

# 04 Bogen: sieben Hochformate stehen über dem Titel, zur Mitte hin höher, wie ein Bogen.
def v04(n):
    hs = [20, 30, 37, 42, 37, 30, 20]; ks = ['p132', 'p158', 'hand', 'flasche', 'kirche', 'p156', 'kerzen']
    return sek(n, ''.join(bild(k, round(i * 14.67, 2), 46 - h, 12, h, i) for i, (k, h) in enumerate(zip(ks, hs))) + text(0, 50, 100, 50, kl='ht--mitte ht--eins', siegel=False))
V.append(('Bogen aus Bildern', v04, ''))

# 05 Fächer: fünf Fotos aufgefächert wie Karten in der Hand, darunter der Titel.
def v05(n):
    ks = ['p158', 'hand', 'flasche', 'p132', 'p156']; rs = [-24, -12, 0, 12, 24]
    return sek(n, ''.join(bild(k, 43, 4, 14, 42, i, extra=';--r:%ddeg;z-index:%d' % (r, 5 - abs(i - 2)), kl='hb--f') for i, (k, r) in enumerate(zip(ks, rs))) + text(0, 54, 100, 46, kl='ht--mitte ht--eins', siegel=False))
V.append(('Fächer', v05, ''))

# 06 Treppe aus Bildern: Titel oben links, vier Fotos steigen nach rechts oben an, Satz unten links.
V.append(('Treppe aus Bildern', lambda n: sek(n, ''.join([
    bild('p158', 40, 62, 14, 38, 0), bild('hand', 55.5, 44, 14, 40, 1), bild('kirche', 71, 24, 14, 42, 2), bild('flasche', 86, 4, 14, 44, 3),
    text(0, 0, 60, 100, kl='ht--treppe')])), ''))

# 07 Sprossenfenster: acht Fotos hinter einem Fenster mit dunklen Sprossen, wie die Stahlfenster auf ihren Fotos; darunter der Titel.
def v07(n):
    ks = ['kirche', 'hand', 'p132', 'p158', 'kerzen', 'flasche', 'p156', 'p140']
    scheiben = ''.join('<figure class="hb hb--s%s" style="--k:%d">%s</figure>' % (' sw' if k in SW else '', i, img(F[k][0], F[k][1], F[k][2], True)) for i, k in enumerate(ks))
    return sek(n, '<div class="hk07__f" style="left:8%%;top:0;width:84%%;height:55%%">%s</div>' % scheiben + text(0, 58, 100, 42, kl='ht--mitte ht--eins', siegel=False))
V.append(('Sprossenfenster', v07, ''))

# 08 Wie eine Magazinseite: Titel oben links, Fotos in verschiedenen Grössen mit Bildzeilen verteilt, Satz rechts unten.
V.append(('Magazinseite', lambda n: sek(n, ''.join([
    bild('kirche', 62, 0, 21, 50, 0, zeile='Empfang'), bild('hand', 85, 8, 15, 34, 1),
    bild('p158', 0, 60, 20, 40, 2, zeile='Am Tisch'), bild('p132', 22, 70, 16, 30, 3), bild('kerzen', 40, 58, 18, 42, 4, zeile='Die Details'),
    text(0, 0, 60, 56, kl='ht--oben', siegel=False, satz=False),
    '<div class="ht hk08__s" style="left:62%;top:56%;width:38%;height:44%"><p class="ak__s">' + e(SATZ) + '</p><div class="knr" data-auf style="--k:5">' + kn('Abend anfragen', 'index.html#anfrage') + '</div></div>'])), ''))

# 09 Vier Ecken: in jeder Ecke ein Foto, der Titel gross dazwischen.
V.append(('Vier Ecken', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 19, 46, 0), bild('p132', 81, 0, 19, 38, 1), bild('p158', 0, 54, 19, 46, 2), bild('flasche', 81, 46, 19, 54, 3),
    text(20.5, 0, 59, 100, kl='ht--mitte')])), ''))

# 10 Bildgruppe: oben rechts drei Fotos leicht übereinander wie die Gruppen der Startseite, Titel unten links.
V.append(('Bildgruppe', lambda n: sek(n, ''.join([
    bild('hand', 0, 0, 16, 36, 0),
    bild('festtafel', 52, 4, 28, 46, 1, extra=';z-index:1'), bild('flasche', 77, 0, 20, 60, 2, extra=';z-index:2'), bild('p132', 64, 44, 18, 40, 3, extra=';z-index:3'),
    text(0, 44, 60, 56, kl='ht--links', siegel=False)])), ''))

# 11 Mosaik unter dem Titel: Titel auf einer Zeile, darunter zwei Reihen Fotos in ungleichen Breiten.
V.append(('Mosaik unter dem Titel', lambda n: sek(n, ''.join([
    text(0, 0, 100, 40, kl='ht--mitte ht--eins', siegel=False),
    bild('festtafel', 0, 44, 30, 27, 0), bild('hand', 31.5, 44, 17, 27, 1), bild('p158', 50, 44, 22, 27, 2), bild('p132', 73.5, 44, 26.5, 27, 3),
    bild('kirche', 0, 73, 20, 27, 4), bild('kerzen', 21.5, 73, 32, 27, 5), bild('flasche', 55, 73, 18, 27, 6), bild('p156', 74.5, 73, 25.5, 27, 7)])), ''))

# 12 In der Berry-Fuge: die ganze Komposition liegt in einer Berry-Platte, die Titelkarte oben links, Fotos rundum.
V.append(('In der Berry-Fuge', lambda n: sek(n, '<div class="hk12__p"><div class="hk12__i">%s</div></div>' % ''.join([
    text(0, 0, 58, 58, karte=True, siegel=False),
    bild('festtafel', 0, 60, 28.8, 40, 0), bild('p158', 29.2, 60, 28.8, 40, 1),
    bild('kirche', 58.4, 0, 20.6, 46, 2), bild('hand', 79.4, 0, 20.6, 32, 3), bild('p132', 58.4, 46.6, 20.6, 53.4, 4), bild('flasche', 79.4, 32.6, 20.6, 67.4, 5)])), ''))

# 13 Gerahmte Hängung: jedes Foto mit feinem Passepartout und Rahmenlinie wie ihre Kacheln, Titel links unten ohne Karte.
V.append(('Gerahmte Hängung', lambda n: sek(n, ''.join([
    bild('hand', 0, 0, 15, 30, 0, kl='hb--r'), bild('p132', 17, 4, 13, 24, 1, kl='hb--r'),
    bild('kirche', 61, 0, 18, 46, 2, kl='hb--r'), bild('p158', 81, 6, 19, 32, 3, kl='hb--r'), bild('kerzen', 63, 50, 16, 30, 4, kl='hb--r'), bild('flasche', 81, 42, 19, 58, 5, kl='hb--r'),
    text(0, 30, 60, 70, kl='ht--links')])), ''))

# 14 Hängend: schlanke Fotos hängen in verschiedenen Längen von oben an feinen Linien, der Titel darunter.
def v14(n):
    ks = ['p132', 'kirche', 'hand', 'p158', 'flasche', 'kerzen', 'p156']; hs = [30, 44, 26, 38, 48, 28, 36]; ys = [6, 0, 12, 4, 0, 10, 2]
    return sek(n, ''.join(bild(k, round(i * 14.67, 2), y, 12, h, i, kl='hb--h') for i, (k, h, y) in enumerate(zip(ks, hs, ys))) + text(0, 56, 100, 44, kl='ht--mitte ht--eins', siegel=False))
V.append(('Hängend', v14, ''))

# 15 Karte über dem Mosaik: die ganze Bühne ist ein Mosaik aus neun Fotos, die helle Titelkarte liegt in der Mitte darauf.
V.append(('Karte über dem Mosaik', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 24, 49, 0), bild('festtafel', 25, 0, 26, 32, 1), bild('hand', 52, 0, 22, 40, 2), bild('p158', 75, 0, 25, 49, 3),
    bild('p132', 0, 51, 24, 49, 4), bild('kerzen', 25, 34, 26, 66, 5), bild('flasche', 52, 42, 22, 58, 6), bild('p156', 75, 51, 25, 49, 7),
    text(18, 15, 64, 70, karte=True, kl='ht--mitte ht--auf')])), ''))

# ================================================================ Runde 2 (16–35, Robert 05.11.2026: «Schon deutlich besser, aber noch nicht super. 20 weitere, bitte.»)
import math
def satzfeld(x, y, w, h, dunkel=False):
    kh = ' kn--hell' if dunkel else ''
    return '<div class="ht hk08__s" style="left:%s%%;top:%s%%;width:%s%%;height:%s%%"><p class="ak__s">%s</p><div class="knr" data-auf style="--k:5">%s</div></div>' % (x, y, w, h, e(SATZ), kn('Abend anfragen', 'index.html#anfrage', kh))

# 16 Hängung im Winkel: Titelkarte unten links, die Fotos legen sich oben und rechts als Winkel darum.
V.append(('Hängung im Winkel', lambda n: sek(n, ''.join([
    bild('festtafel', 0, 0, 18, 31, 0), bild('hand', 19.5, 0, 20, 31, 1), bild('p132', 41, 0, 17, 31, 2),
    bild('kirche', 60, 0, 19, 46, 3), bild('p158', 81, 0, 19, 30, 4), bild('kerzen', 60, 49, 19, 51, 5), bild('flasche', 81, 33, 19, 67, 6),
    text(0, 34, 58, 66, karte=True, siegel=False)])), ''))

# 17 Gerahmte Hängung auf Night: sechs Fotos mit hellem Passepartout und Rahmenlinie, links und rechts gehängt, der Titel frei in der Mitte.
V.append(('Gerahmt auf Night', lambda n: sek(n, ''.join([
    bild('kirche', 0, 3, 17, 32, 0, kl='hb--r'), bild('p132', 2.5, 39, 13, 24, 1, kl='hb--r'), bild('p158', 0, 67, 18, 33, 2, kl='hb--r'),
    bild('flasche', 82, 0, 18, 36, 3, kl='hb--r'), bild('kerzen', 83.5, 40, 15, 24, 4, kl='hb--r'), bild('p156', 81, 68, 19, 32, 5, kl='hb--r'),
    text(21, 0, 58, 100, kl='ht--mitte', dunkel=True)]), 'dunkel tapete'), 'hvd'))

# 18 Bogen auf Night: sieben Fotos stehen zur Mitte hin höher über dem Titel, auf dem dunklen Grund.
def v18(n):
    hs = [20, 30, 37, 42, 37, 30, 20]; ks = ['kerzen', 'p156', 'kirche', 'flasche', 'hand', 'p158', 'p132']
    return sek(n, ''.join(bild(k, round(i * 14.67, 2), 46 - h, 12, h, i) for i, (k, h) in enumerate(zip(ks, hs))) + text(0, 50, 100, 50, kl='ht--mitte ht--eins', siegel=False, dunkel=True), 'dunkel tapete')
V.append(('Bogen auf Night', v18, 'hvd'))

# 19 Grosser Fächer auf Night: sieben Fotos weit aufgefächert über dem Titel.
def v19(n):
    ks = ['p132', 'p158', 'hand', 'flasche', 'kirche', 'p156', 'kerzen']; rs = [-33, -22, -11, 0, 11, 22, 33]
    return sek(n, ''.join(bild(k, 44, 6, 12, 40, i, extra=';--r:%ddeg;z-index:%d' % (r, 7 - abs(i - 3)), kl='hb--f hb--f2') for i, (k, r) in enumerate(zip(ks, rs))) + text(0, 54, 100, 46, kl='ht--mitte ht--eins', siegel=False, dunkel=True), 'dunkel tapete')
V.append(('Grosser Fächer auf Night', v19, 'hvd'))

# 20 Treppe hinab: die Fotos steigen von links oben nach unten ab, der Titel steht oben rechts, der Satz unten rechts.
V.append(('Treppe hinab', lambda n: sek(n, ''.join([
    bild('flasche', 0, 0, 14, 44, 0), bild('kirche', 15.5, 20, 14, 42, 1), bild('hand', 31, 40, 14, 40, 2), bild('p158', 46.5, 62, 14, 38, 3),
    text(46, 0, 54, 56, kl='ht--oben', siegel=False, satz=False), satzfeld(63, 62, 37, 38)])), ''))

# 21 Mosaik mit Titelkarte: acht Fotos im Raster, die Titelkarte nimmt unten links zwei Felder ein.
V.append(('Mosaik mit Titelkarte', lambda n: sek(n, ''.join([
    bild('festtafel', 0, 0, 28.25, 31.6, 0), bild('hand', 29.75, 0, 28.25, 31.6, 1), bild('kirche', 59.5, 0, 19.5, 31.6, 2), bild('p132', 80.5, 0, 19.5, 31.6, 3),
    bild('p158', 59.5, 34.2, 19.5, 31.6, 4), bild('kerzen', 80.5, 34.2, 19.5, 31.6, 5), bild('flasche', 59.5, 68.4, 19.5, 31.6, 6), bild('p156', 80.5, 68.4, 19.5, 31.6, 7),
    text(0, 34.2, 58, 65.8, karte=True, siegel=False)])), ''))

# 22 Sprossenfenster in Berry auf Night: acht Fotos hinter Sprossen in Berry, darunter der Titel auf dem dunklen Grund.
def v22(n):
    ks = ['flasche', 'p132', 'p158', 'kirche', 'hand', 'kerzen', 'p140', 'p156']
    scheiben = ''.join('<figure class="hb hb--s%s" style="--k:%d">%s</figure>' % (' sw' if k in SW else '', i, img(F[k][0], F[k][1], F[k][2], True)) for i, k in enumerate(ks))
    return sek(n, '<div class="hk07__f hk22__f" style="left:8%%;top:0;width:84%%;height:55%%">%s</div>' % scheiben + text(0, 58, 100, 42, kl='ht--mitte ht--eins', siegel=False, dunkel=True), 'dunkel tapete')
V.append(('Sprossen in Berry, Night', v22, 'hvd'))

# 23 Hängend auf Night: schlanke Fotos hängen an feinen Linien in Sand von oben, der Titel darunter.
def v23(n):
    ks = ['kerzen', 'flasche', 'p158', 'kirche', 'p132', 'hand', 'p156']; hs = [32, 46, 28, 40, 30, 44, 34]; ys = [4, 0, 10, 2, 8, 0, 6]
    return sek(n, ''.join(bild(k, round(i * 14.67, 2), y, 12, h, i, kl='hb--h') for i, (k, h, y) in enumerate(zip(ks, hs, ys))) + text(0, 56, 100, 44, kl='ht--mitte ht--eins', siegel=False, dunkel=True), 'dunkel tapete')
V.append(('Hängend auf Night', v23, 'hvd'))

# 24 Ring: zehn kleine Fotos liegen in einem weiten Oval um den Titel.
def v24(n):
    ks = ['flasche', 'p132', 'kirche', 'kerzen', 'p158', 'hand', 'p156', 'festtafel', 'p140', 'p89']
    out = []
    for i, k in enumerate(ks):
        a = math.radians(-90 + i * 36); cx, cy = 50 + 44 * math.cos(a), 50 + 40 * math.sin(a)
        out.append(bild(k, round(cx - 4.75, 2), round(cy - 9.5, 2), 9.5, 19, i))
    return sek(n, ''.join(out) + text(21, 22, 58, 56, kl='ht--mitte', siegel=False))
V.append(('Ring um den Titel', v24, ''))

# 25 Tal: aussen hohe Fotos, zur Mitte hin niedriger; der Titel steht über dem Tal.
def v25(n):
    hs = [60, 44, 30, 18, 30, 44, 60]; ks = ['kirche', 'p158', 'hand', 'p132', 'kerzen', 'p156', 'flasche']
    return sek(n, ''.join(bild(k, round(i * 14.67, 2), 100 - h, 12, h, i) for i, (k, h) in enumerate(zip(ks, hs))) + text(21, 0, 58, 74, kl='ht--mitte', siegel=False))
V.append(('Tal aus Bildern', v25, ''))

# 26 Symmetrische Hängung: links und rechts je drei Fotos gespiegelt gehängt, der Titel frei in der Mitte.
V.append(('Symmetrische Hängung', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 20, 40, 0), bild('p132', 3, 44, 14, 22, 1), bild('p158', 0, 70, 20, 30, 2),
    bild('flasche', 80, 0, 20, 40, 3), bild('kerzen', 83, 44, 14, 22, 4), bild('hand', 80, 70, 20, 30, 5),
    text(22, 0, 56, 100, kl='ht--mitte')])), ''))

# 27 Bildpaare: vier Paare aus je einem grossen und einem kleinen Foto, leicht übereinander, in den Ecken; der Titel in der Mitte.
V.append(('Bildpaare', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 15, 40, 0), bild('p132', 10, 24, 11, 26, 1, extra=';z-index:2'),
    bild('flasche', 85, 0, 15, 42, 2), bild('hand', 79, 26, 11, 26, 3, extra=';z-index:2'),
    bild('p158', 0, 60, 15, 40, 4), bild('kerzen', 10, 74, 11, 26, 5, extra=';z-index:2'),
    bild('festtafel', 85, 58, 15, 42, 6), bild('p156', 79, 72, 11, 28, 7, extra=';z-index:2'),
    text(22, 0, 56, 100, kl='ht--mitte')])), ''))

# 28 Magazinseite auf Night: Titel oben links, Fotos mit Bildzeilen verteilt, Satz rechts unten, alles auf dem dunklen Grund.
V.append(('Magazinseite auf Night', lambda n: sek(n, ''.join([
    bild('flasche', 62, 0, 21, 50, 0, zeile='Der Wein'), bild('p132', 85, 8, 15, 34, 1),
    bild('p156', 0, 60, 20, 40, 2, zeile='Nachschenken'), bild('hand', 22, 70, 16, 30, 3), bild('kirche', 40, 58, 18, 42, 4, zeile='Empfang'),
    text(0, 0, 60, 56, kl='ht--oben', siegel=False, satz=False, dunkel=True), satzfeld(62, 56, 38, 44, True)]), 'dunkel tapete'), 'hvd'))

# 29 Karte über dem Mosaik, Schwarzweiss: das Mosaik ganz in Schwarzweiss, nur die Flasche in Farbe, die Titelkarte mittig darauf.
V.append(('Mosaik in Schwarzweiss', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 24, 49, 0, True), bild('festtafel', 25, 0, 26, 32, 1, True), bild('hand', 52, 0, 22, 40, 2, True), bild('p158', 75, 0, 25, 49, 3, True),
    bild('p132', 0, 51, 24, 49, 4, True), bild('kerzen', 25, 34, 26, 66, 5, True), bild('flasche', 52, 42, 22, 58, 6, False), bild('p69', 75, 51, 25, 49, 7, True),
    text(18, 15, 64, 70, karte=True, kl='ht--mitte ht--auf')])), ''))

# 30 Vier Ecken mit je zwei Fotos: in jeder Ecke ein grosses und ein kleines Foto, der Titel dazwischen.
V.append(('Vier Ecken, je zwei', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 13, 42, 0), bild('p132', 14.5, 0, 8, 24, 1), bild('flasche', 87, 0, 13, 42, 2), bild('hand', 77.5, 0, 8, 24, 3),
    bild('p158', 0, 58, 13, 42, 4), bild('kerzen', 14.5, 76, 8, 24, 5), bild('festtafel', 87, 58, 13, 42, 6), bild('p156', 77.5, 76, 8, 24, 7),
    text(23.5, 0, 53, 100, kl='ht--mitte')])), ''))

# 31 Bilderrahmen oben und unten: oben und unten je fünf Fotos in wechselnden Breiten, der Titel dazwischen auf einer Zeile.
def v31(n):
    oben = [('festtafel', 16), ('hand', 22), ('p132', 14), ('kirche', 20), ('kerzen', 24)]
    unten = [('p158', 22), ('flasche', 14), ('tafel', 24), ('p156', 18), ('fenster', 18)]
    out, x = [], 0
    for i, (k, w) in enumerate(oben): out.append(bild(k, x, 0, w, 24, i)); x += w + 1
    x = 0
    for i, (k, w) in enumerate(unten): out.append(bild(k, x, 76, w, 24, i + 5)); x += w + 1
    return sek(n, ''.join(out) + text(0, 27, 100, 46, kl='ht--mitte ht--eins', siegel=False))
V.append(('Bilderrahmen oben und unten', v31, ''))

# 32 Hängung mit Bildzeilen: Titel oben mittig, Fotos rundum, einige mit kleiner Bildzeile.
V.append(('Hängung mit Bildzeilen', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 19.5, 56, 0, zeile='Empfang'), bild('p158', 0, 60, 19.5, 40, 1),
    bild('p156', 21, 60, 18, 40, 2, zeile='Nachschenken'), bild('flasche', 41, 60, 18, 40, 3), bild('kerzen', 61, 60, 18, 40, 4, zeile='Die Details'),
    bild('hand', 80.5, 0, 19.5, 40, 5), bild('p140', 80.5, 44, 19.5, 56, 6, zeile='Am Tisch'),
    text(21, 0, 58, 58, siegel=False)])), ''))

# 33 Mosaik oben, Titel unten: oben ein dichtes Mosaik aus sieben Fotos, unten links der Titel, rechts Satz und Knopf.
V.append(('Mosaik oben, Titel unten', lambda n: sek(n, ''.join([
    bild('kirche', 0, 0, 24, 58, 0), bild('festtafel', 25.5, 0, 30, 28, 1), bild('p132', 25.5, 30, 14, 28, 2), bild('hand', 41, 30, 14.5, 28, 3),
    bild('flasche', 57, 0, 19, 58, 4), bild('kerzen', 77.5, 0, 22.5, 28, 5), bild('p158', 77.5, 30, 22.5, 28, 6),
    text(0, 61, 60, 39, kl='ht--links', siegel=False, satz=False), satzfeld(62, 61, 38, 39)])), ''))

# 34 Hängung in der Berry-Fuge: die ganze Hängung liegt in Berry, die helle Titelkarte in der Mitte.
V.append(('Hängung in Berry, Karte mittig', lambda n: sek(n, '<div class="hk12__p"><div class="hk12__i">%s</div></div>' % ''.join([
    bild('kirche', 0, 0, 20, 55, 0), bild('p158', 0, 56.6, 20, 43.4, 1),
    bild('tafel', 20.6, 0, 19.7, 34, 2), bild('hand', 40.9, 0, 18.2, 34, 3), bild('kerzen', 59.7, 0, 19.7, 34, 4),
    bild('p132', 80, 0, 20, 41, 5), bild('flasche', 80, 41.6, 20, 58.4, 6),
    text(20.6, 34.6, 58.8, 65.4, karte=True, siegel=False)])), ''))

# 35 Fächer von unten: der Titel oben auf einer Zeile, sieben Fotos fächern sich vom unteren Rand nach oben auf.
def v35(n):
    ks = ['p132', 'p158', 'hand', 'flasche', 'kirche', 'p156', 'kerzen']; rs = [-36, -24, -12, 0, 12, 24, 36]
    return sek(n, text(0, 0, 100, 42, kl='ht--mitte ht--eins', siegel=False) + ''.join(bild(k, 44, 50, 12, 56, i, extra=';--r:%ddeg;z-index:%d' % (r, 7 - abs(i - 3)), kl='hb--f hb--f3') for i, (k, r) in enumerate(zip(ks, rs))))
V.append(('Fächer von unten', v35, ''))

liste = [(0, 'Heutiger Stand', None, '')] + [(n, name, f, d) for n, (name, f, d) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _, _ in liste], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f, koerper in liste:
    s = basis if f is None else basis[:A] + f(n) + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('<title>', '<title>Bilder %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="bilder.css?v=%s"></head>' % (VER, VER), 1)
    if koerper: s = s.replace('<body', '<body class="%s"' % koerper, 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _, _ in liste], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
