#!/usr/bin/env python3
"""Angelina Strelow · Über mich · Abschnitt «Ausbildung» (Gelernt, geprüft, weitergebildet.) · 15 Fassungen (05.11.2026).
Robert 05.11.2026: «Gib mir 15 alternative Visualisierungen für ein Abschnitt.» (Bildschirmfoto: Diplom und Zertifikat nebeneinander.)
In der Sprache der Seite (Robert, Abschnitt «Stimme»: keine neue Welt je Abschnitt): nur Bausteine, die Startseite und Unterseiten schon
tragen (Zwei Spalten mit Bildgruppe, Bildgruppe um die helle Karte, Bildwand mit Fuge in Berry, Stimmen-Reihe, Kacheln, drei Bilder mit
Karte darunter, Infozeile, Karte über dem Foto, Belege-Linie, Fenster, Seitenkopf), dieselbe Bildbehandlung, dieselbe Bewegung.
Inhalt nur aus den Urkunden und Angelinas eigenem Satz «Seit 2009 in der gehobenen Gastronomie». Fotos nur solche, die auf «Über mich»
sonst nicht stehen (handschuh, hintergrund, flasche).
Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 15.html"""
import html, importlib.util, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e = html.escape
kw, kap, kn, titel, kopf, bild, sv = BAU.kw, BAU.kap, BAU.kn, BAU.titel, BAU.kopf, BAU.bild, BAU.sv
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('ausbildung.css', 'bau.py'))))

basis = open(os.path.join(W, 'ueber-mich.html')).read()
M = basis.index('<span class="kw">Ausbildung</span>')
A = basis.rindex('<section', 0, M)
B = basis.index('</section>', M) + len('</section>')
HEUTE = basis[A:B]

# ---------------------------------------------------------------- Stoff (Wortlaut der Urkunden)
DIP_N, DIP_W, DIP_D = 'Gastronomiebetriebswirtin (IST)', 'IST-Studieninstitut mit DEHOGA', 'Düsseldorf, Januar 2025'
DIP_S = 'Staatlich zugelassene Weiterbildung, mit Erfolg abgeschlossen.'
ZER_N, ZER_W, ZER_D = 'Professionelles Eventmanagement · Wein-Events', 'Deutsches Weininstitut mit AdCoach', 'Dezember 2025'
ZER_S = 'Planung und Organisation von Veranstaltungen rund um das Thema Wein.'
SEIT_N, SEIT_S = 'Seit 2009', 'in der gehobenen Gastronomie'
T1, T2 = 'Gelernt, geprüft,', 'weitergebildet.'


def DIP(kl, lage='50% 50%', z=''): return bild('diplom.jpg', 'Diplom Gastronomiebetriebswirtin (IST)', kl, lage, z)
def ZER(kl, lage='50% 50%', z=''): return bild('zertifikat.jpg', 'Zertifikat Professionelles Eventmanagement, Wein-Events', kl, lage, z)
def liste(kl='mw__l au__l', mit_seit=True):
    p = [(DIP_N, '%s · %s' % (DIP_W, DIP_D)), (ZER_N, '%s · %s' % (ZER_W, ZER_D))]
    if mit_seit: p.append((SEIT_N, SEIT_S))
    return '<ol class="%s" data-t>%s</ol>' % (kl, ''.join('<li><b>%s</b><span>%s</span></li>' % (e(a), e(b)) for a, b in p))
def belege(kl='bel'):
    p = [('Gastronomie&shy;betriebswirtin', 'IST · DEHOGA · 2025'), ('Wein-Events', 'Deutsches Weininstitut · 2025'), (SEIT_N, SEIT_S)]
    return '<div class="%s" data-gruppe>%s</div>' % (kl, ''.join('<div><b>%s</b><small>%s</small></div>' % (a, kw(b)) for a, b in p))
def sek(n, inner, grund='hell tap-h'): return '<section class="ab %s au au%02d" id="ausbildung">%s</section>' % (grund, n, inner)
SATZ = '<p class="lt2" data-t>Seit 2009 in der gehobenen Gastronomie. 2025 die staatlich zugelassene Weiterbildung zur Gastronomiebetriebswirtin und das Zertifikat für Wein-Events.</p>'


V = []

# 01 Zwei Spalten: Titel und Abschlüsse links, die beiden Urkunden rechts als versetzte Bildgruppe.
V.append(('Zwei Spalten, Urkunden versetzt', lambda n: sek(n, '''<div class="in an">
  <div class="an__t">%s%s%s%s</div>
  <div class="cl au01__cl" data-gruppe>%s%s</div></div>''' % (kap('Ausbildung'), titel(T1, T2), SATZ, liste(), DIP('cl__a'), ZER('cl__b')))))

# 02 Gespiegelt auf Night: Urkunden links, Titel rechts, darunter die Belege-Linie wie im Abschnitt «Angelina» der Startseite.
V.append(('Gespiegelt auf Night', lambda n: sek(n, '''<div class="in an">
  <div class="cl au02__cl" data-gruppe>%s%s</div>
  <div class="an__t">%s%s%s</div></div><div class="in">%s</div>''' % (ZER('cl__b'), DIP('cl__a'), kap('Ausbildung'), titel(T1, T2), SATZ, belege()), 'dunkel tapete')))

# 03 Bildgruppe um die helle Karte: Diplom und Zertifikat hoch an den Rändern, Titel in der Karte, zwei kleine Karten mit den Abschlüssen.
V.append(('Bildgruppe um die Karte', lambda n: sek(n, '''<div class="in"><div class="bento" data-gruppe>
  %s<div class="be__k">%s%s</div>
  <div class="be__k be__k--2"><p>%s</p><span class="be__u">%s</span></div>
  <div class="be__k be__k--3"><p>%s</p><span class="be__u">%s</span></div>%s</div></div>''' % (
    DIP('be__1'), kap('Ausbildung'), titel(T1, T2), e(DIP_N), kw('%s · %s' % (DIP_W, DIP_D)), e(ZER_N), kw('%s · %s' % (ZER_W, ZER_D)), ZER('be__4 blatt')))))

# 04 Bildwand mit Fuge in Berry (wie «Ablauf»): die Karte mit Siegel und Abschlüssen in der Mitte, links das Diplom, rechts das Zertifikat.
V.append(('Bildwand mit Fuge in Berry', lambda n: sek(n, '''<div class="in"><div class="mw" data-gruppe>%s
  <div class="mw__k">%s<p class="mw__kap">%s</p><h2 class="mw__t">%s<br><em>%s</em></h2>%s</div>%s</div></div>''' % (
    DIP('mw__1'), sv('siegel', 'mw__sg'), kw('Ausbildung'), e(T1), e(T2), liste('mw__l'), ZER('mw__3 blatt')))))

# 05 Stimmen-Reihe (wie die Seite «Stimmen»): Urkunde und Text im Wechsel, der Abschluss gross in der Titelschrift.
V.append(('Urkunde und Text im Wechsel', lambda n: sek(n, '''<div class="in">%s</div><div class="in sms">
  <article class="sm sm--0" data-gruppe>%s<div class="sm__q">%s<p class="sm__z">%s</p><p class="lt2">%s %s</p></div></article>
  <article class="sm sm--1" data-gruppe>%s<div class="sm__q">%s<p class="sm__z">%s</p><p class="lt2">%s %s.</p></div></article></div>''' % (
    kopf('Ausbildung', T1, T2), DIP('sm__b'), kap(DIP_D), e(DIP_N), e(DIP_W) + '.', e(DIP_S), ZER('sm__b'), kap(ZER_D), e(ZER_N), e(ZER_S), e(ZER_W)))))

# 06 Kacheln (wie «Leistungen»): drei Kacheln, die beiden Urkunden und ein Foto für «Seit 2009».
V.append(('Drei Kacheln', lambda n: sek(n, '''<div class="in">%s<div class="ka" data-gruppe>
  <article class="ka__k">%s<h3>%s</h3><p>%s · %s</p></article>
  <article class="ka__k">%s<h3>Eventmanagement · Wein-Events</h3><p>%s · %s</p></article>
  <article class="ka__k">%s<h3>%s</h3><p>In der gehobenen Gastronomie.</p></article></div></div>''' % (
    kopf('Ausbildung', T1, T2), DIP('ka__b'), e(DIP_N), e(DIP_W), e(DIP_D), ZER('ka__b'), e(ZER_W), e(ZER_D),
    bild('hintergrund.jpg', 'Angelina öffnet eine Flasche', 'ka__b', '50% 30%'), e(SEIT_N)))))

# 07 Drei Bilder, die Karte darunter (wie «Stimme» der Startseite): Diplom, Handschuh, Zertifikat, darunter die helle Karte.
V.append(('Drei Bilder, Karte darunter', lambda n: sek(n, '''<div class="in"><div class="au07__g" data-gruppe>%s%s%s
  <div class="be__k au07__k"><div>%s%s</div>%s</div></div></div>''' % (
    DIP('au07__f'), bild('handschuh.jpg', 'Weisser Handschuh, Flasche Wein', 'au07__f sw', '50% 40%'), ZER('au07__f blatt'),
    kap('Ausbildung'), titel(T1, T2), liste('mw__l au07__l', False)))))

# 08 Kopf und Infozeile: der Kapitelkopf, darunter das Band in Berry mit den Abschlüssen, dann die beiden Urkunden gross.
def v08(n):
    zug = ''.join('<span>%s</span><i aria-hidden="true"></i>' % e(t) for t in (
        '%s · %s · %s' % (DIP_N, DIP_W, DIP_D), '%s · %s · %s' % (ZER_N, ZER_W, ZER_D), '%s %s' % (SEIT_N, SEIT_S)) * 2)
    return sek(n, '''<div class="in">%s</div><div class="iz au08__iz" data-laufband><div class="iz__z"><div class="iz__h">%s</div><div class="iz__h" aria-hidden="true">%s</div></div></div>
  <div class="in"><div class="au08__u" data-gruppe>%s%s</div></div>''' % (kopf('Ausbildung', T1, T2), zug, zug, DIP('au__u'), ZER('au__u')))
V.append(('Kopf und Infozeile', v08))

# 09 Karte über dem Foto (wie «Du bleibst Gastgeber»): Angelina mit der Flasche, die helle Karte mit den Urkunden als kleine Blätter.
def v09(n):
    zeile = lambda b, nm, w: '<li>%s<div><b>%s</b><span>%s</span></div></li>' % (b, e(nm), e(w))
    return sek(n, '''<div class="kb">%s<div class="kb__k" data-karte>%s%s<ol class="au09__l" data-t>%s%s</ol><p class="au09__s">%s</p></div></div>''' % (
        bild('flasche.jpg', 'Angelina mit einer Flasche Wein', 'kb__b', '50% 30%'), kap('Ausbildung'), titel(T1, T2),
        zeile(DIP('au09__m'), DIP_N, '%s · %s' % (DIP_W, DIP_D)), zeile(ZER('au09__m'), ZER_N, '%s · %s' % (ZER_W, ZER_D)), kw('%s %s' % (SEIT_N, SEIT_S))))
V.append(('Karte über dem Foto', v09))

# 10 Urkunden gross auf Night: Kapitelkopf, die beiden Urkunden gross, ihr Name als Schild im Bild.
V.append(('Urkunden gross auf Night', lambda n: sek(n, '''<div class="in">%s<div class="au10__u" data-gruppe>%s%s</div></div>''' % (
    kopf('Ausbildung', T1, T2, 'Seit 2009 in der gehobenen Gastronomie.'),
    DIP('au__u', '50% 50%', 'Gastronomiebetriebswirtin (IST) · 2025'), ZER('au__u', '50% 50%', 'Wein-Events · Deutsches Weininstitut · 2025')), 'dunkel tapete')))

# 11 Urkunden mit Belege-Linie: die beiden Urkunden ohne Bildzeile, darunter die drei Belege als feine Linie wie auf der Startseite.
V.append(('Urkunden mit Belege-Linie', lambda n: sek(n, '''<div class="in">%s<div class="au08__u" data-gruppe>%s%s</div>%s</div>''' % (
    kopf('Ausbildung', T1, T2), DIP('au__u'), ZER('au__u'), belege('bel au11__bel')))))

# 12 Platte in Berry: eine Tafel in Berry, Titel und Abschlüsse links, die Urkunden rechts.
V.append(('Platte in Berry', lambda n: sek(n, '''<div class="in"><div class="au12__p">
  <div class="au12__t">%s%s%s</div><div class="au12__u" data-gruppe>%s%s</div></div></div>''' % (
    kap('Ausbildung'), titel(T1, T2), liste('mw__l au12__l'), DIP('au__u'), ZER('au__u')))))

# 13 Fenster, dann die Urkunden: der Satz steht im Fenster über dem Handschuh, danach die beiden Urkunden mit Bildzeile.
V.append(('Fenster, dann die Urkunden', lambda n: '''<section class="fe" id="fenster-ausbildung" aria-label="Weisser Handschuh"><div class="fe__b">%s</div>
<div class="fe__t" data-titel><p class="fe__s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></p></div></section>
''' % (BAU.img('handschuh.jpg', 'Weisser Handschuh, Flasche Wein', '50% 40%'), e(T1), e(T2)) + sek(n, '''<div class="in"><div class="ur" data-gruppe>
    <figure class="ur__k">%s<figcaption><b>%s</b><span>%s · %s</span></figcaption></figure>
    <figure class="ur__k">%s<figcaption><b>%s</b><span>%s · %s</span></figcaption></figure></div></div>''' % (
    DIP('ur__b au__u'), e(DIP_N), e(DIP_W), e(DIP_D), ZER('ur__b au__u'), e(ZER_N), e(ZER_W), e(ZER_D)))))

# 14 Wie der Seitenkopf: Titel gross links auf Papier mit Siegel, die beiden Urkunden gross daneben.
V.append(('Titel gross links, Urkunden daneben', lambda n: sek(n, '''<div class="au14__g">
  <div class="au14__t">%s%s%s%s</div><div class="au14__u" data-gruppe>%s%s</div></div>''' % (
    sv('siegel', 'ak__sg'), kap('Ausbildung'), titel(T1, T2), SATZ, DIP('au__u'), ZER('au__u')))))

# 15 Urkunde mit Karte: jede Urkunde mit einer kleinen hellen Karte, die unten auf dem Bild sitzt (wie Karte über dem Foto, klein).
V.append(('Urkunde mit Karte', lambda n: sek(n, '''<div class="in">%s<div class="au15__g" data-gruppe>
  <div class="au15__k">%s<div class="au15__c">%s<p>%s</p><span>%s</span></div></div>
  <div class="au15__k">%s<div class="au15__c">%s<p>%s</p><span>%s</span></div></div></div></div>''' % (
    kopf('Ausbildung', T1, T2), DIP('au__u'), kap(DIP_D), e(DIP_N), e(DIP_W), ZER('au__u'), kap(ZER_D), e(ZER_N), e(ZER_W)))))

# ---------------------------------------------------------------- Seiten
liste_f = [(0, 'Heutiger Stand', None)] + [(n, name, f) for n, (name, f) in enumerate(V, 1)]
NAMEN = json.dumps([[n, name] for n, name, _ in liste_f], ensure_ascii=False)
PF = re.compile(r'(src|href)="(?!https?:|mailto:|#|\.\./\.\./)')
for n, name, f in liste_f:
    neu = HEUTE.replace('<section class="ab hell tap-h">', '<section class="ab hell tap-h" id="ausbildung">', 1) if f is None else f(n)
    s = basis[:A] + neu + basis[B:]
    s = PF.sub(r'\1="../../', s)
    s = s.replace('url(../marke', 'url(../../../marke')
    s = s.replace('<title>', '<title>Fassung %02d · ' % n, 1)
    s = s.replace('</head>', '<link rel="stylesheet" href="../varianten-nav.css?v=%s"><link rel="stylesheet" href="ausbildung.css?v=%s"></head>' % (VER, VER), 1)
    schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(V), e(name))
    s = s.replace('</body>', schild + '<script>window.VARIANTEN=%s;window.VNR=%d;window.VORD=""</script><script src="../varianten-nav.js?v=%s"></script></body>' % (NAMEN, n, VER), 1)
    open(os.path.join(HIER, '%02d.html' % n), 'w').write(s)
json.dump([dict(n=n, name=name) for n, name, _ in liste_f], open(os.path.join(HIER, 'liste.json'), 'w'), ensure_ascii=False, indent=1)
print(len(V), 'Fassungen →', HIER)
