#!/usr/bin/env python3
"""Angelina Strelow · Über mich · Abschnitt «Ausbildung» (Gelernt, geprüft, weitergebildet.) · 15 Fassungen, Runde 2 (05.11.2026).
Robert 05.11.2026, 19:14: «Gib mir 15 alternative Visualisierungsmöglichkeiten für den Abschnitt.» Runde 1 (ausbildung-15) setzte nur die
Bausteine der Seite neu. Robert am selben Abend zu einer solchen Runde: «immer wieder dieselben Vorstellungen … total homogen … was weiterdenkt
und den Stil der Seite aufgreift, aber halt jetzt nicht aussieht wie der Rest der Seite.»
Darum hier: Farben, Schrift, Siegel, Tapete und Bewegung der Seite, aber Formen aus der Welt der Urkunde und des Weins (Weinkarte, Mappe,
Wachssiegel, Vitrine, Prägung, Leporello, Etikett …), die es sonst nirgends auf der Seite gibt.
Inhalt nur aus den Urkunden und Angelinas eigenem Satz «Seit 2009 in der gehobenen Gastronomie».
Wechsel mit ← →, man bleibt beim Abschnitt.    python3 bau.py   → 00.html … 15.html"""
import html, importlib.util, json, os, re

HIER = os.path.dirname(os.path.abspath(__file__))
W = os.path.abspath(os.path.join(HIER, '..', '..'))
_sp = importlib.util.spec_from_file_location('seitenbau', os.path.join(W, '_bau', 'bau.py'))
BAU = importlib.util.module_from_spec(_sp); _sp.loader.exec_module(BAU)
e = html.escape
kw, kap, titel, kopf, bild, sv, img = BAU.kw, BAU.kap, BAU.titel, BAU.kopf, BAU.bild, BAU.sv, BAU.img
VER = str(int(max(os.path.getmtime(os.path.join(HIER, f)) for f in ('ausbildung.css', 'bau.py'))))

basis = open(os.path.join(W, 'ueber-mich.html')).read()
M = basis.index('<span class="kw">Ausbildung</span>')
A = basis.rindex('<section', 0, M)
B = basis.index('</section>', M) + len('</section>')
HEUTE = basis[A:B]

# ---------------------------------------------------------------- Stoff (Wortlaut der Urkunden)
DIP_N, DIP_W, DIP_O, DIP_D = 'Gastronomiebetriebswirtin (IST)', 'IST-Studieninstitut mit DEHOGA', 'Düsseldorf', 'Januar 2025'
ZER_N, ZER_K, ZER_W, ZER_D = 'Professionelles Eventmanagement', 'Special Edition Wein-Events', 'Deutsches Weininstitut mit AdCoach', 'Dezember 2025'
T1, T2 = 'Gelernt, geprüft,', 'weitergebildet.'
SATZ = 'Seit 2009 in der gehobenen Gastronomie.'


def DIP(kl='', lage='50% 45%'): return bild('diplom.jpg', 'Diplom Gastronomiebetriebswirtin (IST)', kl, lage)
def ZER(kl='', lage='50% 50%'): return bild('zertifikat.jpg', 'Zertifikat Professionelles Eventmanagement, Wein-Events', kl, lage)
def HAND(kl='', lage='50% 40%'): return bild('handschuh.jpg', 'Weisser Handschuh, eine Flasche Pinot Rosé', kl, lage)
def AUS(datei, alt, w, h): return '<img src="../../_varianten/ausbildung-15-runde-2/%s" alt="%s" width="%d" height="%d" loading="lazy" decoding="async">' % (datei, e(alt), w, h)
def sek(n, inner, grund='hell tap-h'): return '<section class="ab %s a2 a2-%02d" id="ausbildung">%s</section>' % (grund, n, inner)
def satz(t=SATZ, kl='lt2'): return '<p class="%s" data-t>%s</p>' % (kl, e(t))


V = []

# 01 Weinkarte: links Titel und eine Karte wie eine Weinkarte (Abschluss · Jahrgang, gepunktete Führungslinie), rechts die Urkunden versetzt.
def v01(n):
    z = lambda a, j, d: '<div class="wk__z"><b>%s</b><i></i><span>%s</span>%s</div>' % (e(a), e(j), ('<small>%s</small>' % kw(d)) if d else '')
    return sek(n, '''<div class="in a2-01__g"><div>%s%s
  <div class="wk" data-t><div class="wk__h">%s%s</div>%s%s%s</div></div>
  <div class="a2-01__u" data-gruppe>%s%s</div></div>''' % (
        kap('Ausbildung'), titel(T1, T2), kw('Abschluss'), kw('Jahrgang'),
        z(DIP_N, '2025', '%s · %s' % (DIP_W, DIP_O)), z('Eventmanagement · Wein-Events', '2025', ZER_W), z('Gehobene Gastronomie', 'seit 2009', ''),
        DIP('a2u'), ZER('a2u')))
V.append(('Weinkarte', v01))

# 02 Zeitstrahl: eine feine Linie in Berry quer durch, drei Stationen mit grosser Jahreszahl, Punkt auf der Linie, Bild darunter.
def v02(n):
    st = lambda vor, j, b, a, d: '<div class="zs__s"><small>%s</small><p class="zs__j">%s</p><span class="zs__p"></span>%s<b>%s</b>%s</div>' % (kw(vor), j, b, e(a), ('<em>%s</em>' % kw(d)) if d else '')
    return sek(n, '''<div class="in">%s<div class="zs" data-gruppe>%s%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2),
        st('seit', '2009', HAND('a2u'), 'Gehobene Gastronomie', ''),
        st('Januar', '2025', DIP('a2u'), DIP_N, DIP_W),
        st('Dezember', '2025', ZER('a2u'), 'Wein-Events', ZER_W)))
V.append(('Zeitstrahl 2009 bis 2025', v02))

# 03 Geöffnete Mappe: auf Night eine Urkundenmappe in Berry, aufgeschlagen, links das Diplom, rechts das Zertifikat.
def v03(n):
    s = lambda k, b, a, d: '<div class="mp__s">%s%s<b>%s</b><span>%s</span></div>' % (kap(k), b, e(a), e(d))
    return sek(n, '''<div class="in">%s<div class="mp" data-t>%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2, SATZ),
        s('Diplom', DIP('a2u'), DIP_N, '%s · %s' % (DIP_W, DIP_D)),
        s('Zertifikat', ZER('a2u'), 'Eventmanagement · Wein-Events', '%s · %s' % (ZER_W, ZER_D))), 'dunkel tapete')
V.append(('Geöffnete Mappe', v03))

# 04 Wachssiegel: die beiden Urkunden leicht gedreht, auf jeder Ecke ein Siegel in Berry mit Angelinas Zeichen.
def v04(n):
    k = lambda b, a, d: '<figure class="ws__k"><div class="ws__b">%s<span class="ws__s">%s</span></div><figcaption><b>%s</b><span>%s</span></figcaption></figure>' % (b, sv('siegel'), e(a), e(d))
    return sek(n, '''<div class="in">%s<div class="ws" data-gruppe>%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2),
        k(DIP('a2u'), DIP_N, '%s · %s' % (DIP_W, DIP_D)), k(ZER('a2u'), 'Eventmanagement · Wein-Events', '%s · %s' % (ZER_W, ZER_D))))
V.append(('Wachssiegel', v04))

# 05 Vitrine im Dunkeln: zwei Nischen, warmes Licht von oben, darunter ein Schild in Sand wie im Museum.
def v05(n):
    ni = lambda b, a, d: '<div class="vt__n">%s<p class="vt__sch"><b>%s</b><span>%s</span></p></div>' % (b, e(a), kw(d))
    return sek(n, '''<div class="in">%s<div class="vt" data-gruppe>%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2, SATZ),
        ni(DIP('a2u'), DIP_N, 'IST · DEHOGA · %s' % DIP_D), ni(ZER('a2u'), 'Wein-Events', 'Deutsches Weininstitut · %s' % ZER_D)), 'dunkel a2-nacht')
V.append(('Vitrine im Dunkeln', v05))

# 06 Fächer: auf Night links der Titel, rechts die beiden Urkunden wie zwei Blätter aufgefächert.
def v06(n):
    li = '<ul class="fa__l" data-t><li><b>%s</b>%s</li><li><b>%s</b>%s</li></ul>' % (e(DIP_N), kw('%s · %s' % (DIP_W, DIP_D)), e('Eventmanagement · Wein-Events'), kw('%s · %s' % (ZER_W, ZER_D)))
    return sek(n, '''<div class="in fa"><div class="fa__t">%s%s%s%s</div>
  <div class="fa__g" data-gruppe><div class="fa__c fa__c--1">%s</div><div class="fa__c fa__c--2">%s</div></div></div>''' % (
        kap('Ausbildung'), titel(T1, T2), satz(), li, ZER('a2u'), DIP('a2u')), 'dunkel tapete')
V.append(('Fächer auf Night', v06))

# 07 Grosse Jahreszahl: «2025» riesig Ton in Ton hinter den Urkunden.
def v07(n):
    return sek(n, '''<div class="in">%s<div class="jz"><p class="jz__z" aria-hidden="true">2025</p>
  <div class="jz__u" data-gruppe>%s%s</div></div>
  <div class="jz__c" data-gruppe><p><b>%s</b>%s</p><p><b>%s</b>%s</p></div></div>''' % (
        kopf('Ausbildung', T1, T2), DIP('a2u'), ZER('a2u'),
        e(DIP_N), kw('%s · %s' % (DIP_W, DIP_D)), e('Eventmanagement · Wein-Events'), kw('%s · %s' % (ZER_W, ZER_D))), 'hell')
V.append(('Grosse Jahreszahl', v07))

# 08 Ausschnitte: die beiden Urkunden gross, daneben drei Ausschnitte aus dem Zertifikat mit feiner Zeile.
def v08(n):
    a = lambda k, i: '<div class="as__a">%s<div class="as__b">%s</div></div>' % (kw(k), i)
    return sek(n, '''<div class="in">%s<div class="as"><div class="as__u" data-gruppe>%s%s</div>
  <div class="as__d" data-gruppe>%s%s%s</div></div></div>''' % (
        kopf('Ausbildung', T1, T2), DIP('a2u'), ZER('a2u'),
        a('Ausgestellt auf', AUS('aus-name.jpg', 'Angelina Strelow, Ausschnitt aus dem Zertifikat', 480, 100)),
        a('Kurs · Dezember 2025', AUS('aus-kurs.jpg', 'Professionelles Eventmanagement, Special Edition Wein Events', 820, 140)),
        a('Deutsches Weininstitut', AUS('aus-siegel.jpg', 'Siegel Event Master', 320, 290))))
V.append(('Ausschnitte', v08))

# 09 Ein Blatt: der Abschnitt selbst als Urkunde, helles Blatt mit Siegel, Titel, beiden Urkunden und zwei Unterschriftszeilen.
def v09(n):
    u = lambda a, d: '<div class="bl__z"><p>Angelina Strelow</p><b>%s</b>%s</div>' % (e(a), kw(d))
    return sek(n, '''<div class="in"><div class="bl" data-t>%s%s%s<div class="bl__u">%s%s</div><div class="bl__f">%s%s</div></div></div>''' % (
        sv('siegel', 'bl__sg'), kap('Ausbildung'), titel(T1, T2), DIP('a2u'), ZER('a2u'),
        u(DIP_N, '%s · %s, %s' % (DIP_W, DIP_O, DIP_D)), u('Eventmanagement · Wein-Events', '%s · %s' % (ZER_W, ZER_D))))
V.append(('Der Abschnitt als Urkunde', v09))

# 10 Leporello: vier Felder, gefaltet wie ein Leporello, Text und Urkunde im Wechsel.
def v10(n):
    t = lambda k, a, d: '<div class="lp__p lp__t">%s%s<b>%s</b><span>%s</span></div>' % (sv('siegel', 'lp__sg'), kap(k), e(a), e(d))
    f = lambda x: '<div class="lp__f">%s</div>' % x
    return sek(n, '''<div class="in">%s<div class="lp" data-gruppe>%s%s%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2, SATZ),
        f(t(DIP_D, DIP_N, '%s, %s' % (DIP_W, DIP_O))), f('<div class="lp__p lp__i">%s</div>' % DIP('a2u')),
        f(t(ZER_D, 'Wein-Events', '%s, %s' % (ZER_N, ZER_W))), f('<div class="lp__p lp__i lp__i--w">%s</div>' % ZER('a2u'))))
V.append(('Leporello', v10))

# 11 Schriftzug: die Abschlüsse in gesperrten Grossbuchstaben wie die Wortmarke ANGELINA STRELOW, je Zeile eine kleine Urkunde.
def v11(n):
    z = lambda nm, d, b: '<div class="sz__z" data-t><div><p class="sz__n">%s</p>%s</div>%s</div>' % (e(nm), kw(d), b)
    return sek(n, '''<div class="in sz">%s%s<div class="sz__l">%s%s%s</div></div>''' % (
        kap('Ausbildung'), titel(T1, T2),
        z('Gastronomiebetriebswirtin', 'IST-Studieninstitut mit DEHOGA · Düsseldorf · Januar 2025', DIP('a2u')),
        z('Wein-Events', 'Professionelles Eventmanagement · Deutsches Weininstitut · Dezember 2025', ZER('a2u')),
        z('Gehobene Gastronomie', 'Seit 2009', HAND('a2u'))), 'dunkel tapete')
V.append(('Schriftzug wie die Wortmarke', v11))

# 12 Prägung: Angelinas Siegel gross ins Papier geprägt, links und rechts je eine Urkunde.
def v12(n):
    u = lambda b, a, d: '<div data-gruppe><figure class="pg__u">%s<figcaption><b>%s</b>%s</figcaption></figure></div>' % (b, e(a), kw(d))
    return sek(n, '''<div class="in">%s<div class="pg">%s<div class="pg__s">%s</div>%s</div></div>''' % (
        kopf('Ausbildung', T1, T2), u(DIP('a2u'), DIP_N, 'IST · DEHOGA · %s' % DIP_D),
        sv('siegel'), u(ZER('a2u'), 'Wein-Events', 'Deutsches Weininstitut · %s' % ZER_D)), 'hell')
V.append(('Siegel geprägt', v12))

# 13 Naht: links Night mit Titel, rechts Papier mit den Urkunden, auf der Naht das Siegel.
def v13(n):
    li = '<ul class="fa__l" data-t><li><b>%s</b>%s</li><li><b>%s</b>%s</li></ul>' % (e(DIP_N), kw('%s · %s' % (DIP_W, DIP_D)), e('Eventmanagement · Wein-Events'), kw('%s · %s' % (ZER_W, ZER_D)))
    return '<section class="ab a2 a2-13" id="ausbildung"><div class="nt"><div class="nt__d dunkel tapete"><div class="nt__t">%s%s%s%s</div></div><div class="nt__h tap-h"><div class="nt__u" data-gruppe>%s%s</div></div><span class="nt__sg">%s</span></div></section>' % (
        kap('Ausbildung'), titel(T1, T2), satz(), li, DIP('a2u'), ZER('a2u'), sv('siegel'))
V.append(('Naht zwischen Night und Papier', v13))

# 14 Doppelseite: wie ein Magazin, links Titel und Text mit Initiale, rechts die Urkunden als Abb. 1 und Abb. 2.
def v14(n):
    p1 = 'Seit 2009 in der gehobenen Gastronomie. Im Januar 2025 die staatlich zugelassene IST-Weiterbildung zur Gastronomiebetriebswirtin, mit Erfolg abgeschlossen, gemeinsam mit der DEHOGA.'
    p2 = 'Im Dezember 2025 das Zertifikat «Professionelles Eventmanagement, Special Edition Wein-Events» des Deutschen Weininstituts mit der AdCoach Academy: Planung und Organisation von Abenden rund um den Wein.'
    f = lambda b, nr, t: '<figure class="mg__f">%s<figcaption>%s<span>%s</span></figcaption></figure>' % (b, kw(nr), e(t))
    return sek(n, '''<div class="in"><div class="mg"><div class="mg__l">%s%s<p class="mg__p" data-t>%s</p><p class="mg__p" data-t>%s</p></div>
  <div class="mg__r" data-gruppe>%s%s</div></div><div class="mg__fu">%s%s%s</div></div>''' % (
        kap('Ausbildung'), titel(T1, T2), e(p1), e(p2),
        f(DIP('a2u'), 'Abb. 1', 'Diplom · Gastronomiebetriebswirtin (IST)'), f(ZER('a2u'), 'Abb. 2', 'Zertifikat · Wein-Events'),
        kw('Angelina Strelow'), kw('Ausbildung'), kw('Köln')), 'hell')
V.append(('Doppelseite wie im Magazin', v14))

# 15 Etikett: drei Bilder, unter jedem ein Etikett wie auf der Flasche, mit Jahrgang.
def v15(n):
    k = lambda b, j, a, d: '<div class="et__k">%s<div class="et__e">%s%s<b>%s</b>%s</div></div>' % (b, sv('siegel', 'et__sg'), kw(j), e(a), ('<span>%s</span>' % e(d)) if d else '')
    return sek(n, '''<div class="in">%s<div class="et" data-gruppe>%s%s%s</div></div>''' % (
        kopf('Ausbildung', T1, T2),
        k(HAND('a2u'), 'seit 2009', 'Gehobene Gastronomie', ''),
        k(DIP('a2u'), 'Jahrgang 2025', DIP_N, 'IST · DEHOGA'),
        k(ZER('a2u'), 'Jahrgang 2025', 'Wein-Events', 'Deutsches Weininstitut')))
V.append(('Etikett wie auf der Flasche', v15))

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
