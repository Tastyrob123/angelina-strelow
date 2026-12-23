#!/usr/bin/env python3
"""Angelina Strelow · 15 Fassungen je Hero (Robert 18.12.2026: «für die Hero-Sektion jeweils noch 15 Möglichkeiten für alle Hero-Sektionen»).
Jede Fassung steht als <template> in der echten Seite; wahl.js tauscht den Hero an Ort und Stelle (Adresse mit ?wahl, Pfeiltasten ← →).
Stoffe nur aus dem Brandbooklet (Night, Berry, Olive, Blush, Weiss, Tenor Sans, Raleway, Luxurious Script, offener Rahmen, Doppellinie,
Bild im Farbrand, Siegel), Texte nur die des heutigen Heros. Jede Anordnung kommt auf der ganzen Website nur einmal vor.
Raster: 12 Spalten × 6 Zeilen, Fläche = 'Zeile/Spalte/Zeile/Spalte' (Rasterlinien)."""
import html, os, re
from PIL import Image

e = html.escape
B = None          # bau.py (Helfer)
S = None          # Texte der Seite
SP = 12
ALL = '1/1/7/13'
G8 = '8px'
PD = 'clamp(16px,2.4vw,40px)'
FU = 'clamp(10px,1.2vw,18px)'

ALT = {'kerzen': 'Kerzen auf der Tafel', 'festtafel': 'Festlich gedeckte Tafel mit Kerzen', 'glas': 'Ein Weinglas im Kerzenlicht',
       'sekt': 'Sekt wird in Gläser eingeschenkt', 'teller': 'Zwei Teller werden an den Tisch getragen', 'flasche': 'Angelina mit einer Flasche Wein',
       'p69': 'Angelina im Studio, weißes Hemd mit Fliege', 'p155': 'Angelina trägt die Teller an den Tisch', 'studio-fenster': 'Angelina am Fenster, weißes Hemd mit Fliege',
       'studio': 'Angelina im weißen Hemd mit Fliege', 'p158': 'Angelina an der gedeckten Tafel', 'service-handschuh': 'Mit weißem Handschuh wird der Teller serviert',
       'einschenken': 'Sekt wird mit weißem Handschuh eingeschenkt', 'tafel': 'Die lange gedeckte Tafel', 'tafel-kerzen': 'Gedeckte Tafel mit Kerzen und Gläsern',
       'p150': 'Gedeckte Tafel am Fenster', 'p140': 'Angelina bei den Gästen am Tisch', 'p136': 'Angelina schenkt den Gästen am Tisch ein',
       'tisch': 'Angelina schenkt am Tisch ein', 'weiss-fliege': 'Angelina im weißen Hemd mit Fliege am Fenster', 'tafel-rotwein': 'Gedeckte Tafel mit Rotwein und Kerze', 'kerze': 'Angelina zündet die Kerzen an der Tafel an'}
LAGE = {'kerzen': '50% 60%', 'festtafel': '50% 55%', 'glas': '50% 45%', 'sekt': '45% 55%', 'teller': '50% 50%', 'flasche': '35% 18%', 'p69': '58% 28%',
        'p155': '55% 25%', 'studio-fenster': '50% 24%', 'studio': '55% 24%', 'p158': '52% 16%', 'service-handschuh': '50% 58%', 'einschenken': '40% 45%',
        'tafel': '50% 58%', 'tafel-kerzen': '50% 45%', 'p150': '50% 50%', 'p140': '50% 32%', 'p136': '60% 22%', 'tisch': '58% 30%', 'weiss-fliege': '50% 24%', 'tafel-rotwein': '50% 50%', 'kerze': '60% 28%'}
Q = {'ganz': 1.389, 'sekundaer': 2.84, 'siegel': .718, 'dgs': .718, 'fliege': .352, 'wortmarke': 4.62}


def _a(a):
    t = a.split('|')
    return '--a:' + t[0] + (';--am:' + t[1] if len(t) > 1 else '')


def _img(n, a, lage):
    a = a.split('|')[0]
    d = n + '.jpg'
    w, h = Image.open(os.path.join(B.W, 'bilder', d)).size
    z1, s1, z2, s2 = [int(x) for x in a.split('/')]
    vw = max(46, round(100 * (s2 - s1) / SP))
    gross = ', bilder/g/%s 2400w' % d if vw > 55 and os.path.exists(os.path.join(B.W, 'bilder', 'g', d)) else ''
    return ('<img src="bilder/%s" alt="%s" width="%d" height="%d" srcset="bilder/m/%s 720w, bilder/%s %dw%s" sizes="(max-width:900px) 100vw, %dvw" '
            'loading="eager" decoding="sync" fetchpriority="high" style="object-position:%s">' % (d, e(ALT[n]), w, h, d, d, w, gross, vw, lage or LAGE[n]))


def b(n, a, lage=None, i=0, kl=''):
    return '<figure class="hb %s" style="%s;--i:%d">%s</figure>' % (kl, _a(a), i, _img(n, a, lage))


def p(n, farbe, a, lage=None, i=0):
    return '<figure class="hp hp--%s" style="%s;--i:%d"><div class="hb">%s</div></figure>' % (farbe, _a(a), i, _img(n, a, lage))


def mk(n, kl=''):
    return B.sv(n, 'hm ' + kl, '')


def f(farbe, a, innen='', kl=''):
    return '<div class="hfl g-%s %s" style="%s">%s</div>' % (farbe, kl, _a(a), innen)


def v(a, kl=''):
    return '<div class="hv %s" style="%s"></div>' % ('hv--' + kl if kl else '', _a(a))


def r(a, kl='ra--2'):
    unten = ' hra-u' if a.split('/')[2] == '7' else ''
    return '<span class="ra %s%s" aria-hidden="true" style="%s"><i></i><i></i></span>' % (kl, unten, _a(a))


def z(a, n='siegel'):
    return '<div class="hzz" style="%s">%s</div>' % (_a(a), B.sv(n, '', ''))


def sg(a, kl=''):
    return '<div class="hs %s" style="%s">%s</div>' % (kl, _a(a), B.sv('dgs', '', ''))


def lg(a, n='ganz', kl='', linien=False):
    s = B.sv(n, '', 'Angelina Strelow · Exklusive Gastgeberin')
    if linien:
        s = '<span class="dl"></span>' + s + '<span class="dl dl--u"></span>'
    return '<h1 class="hl %s" style="%s;--q:%s">%s</h1>' % (kl, _a(a), Q[n], s)


def _kl(kl):
    return ' '.join(('ht--' + k if not k.startswith('g-') else k) for k in kl.split())


def _t(a, kl, teile, zeichen=False, linien=False):
    s = ''
    if zeichen: s += B.sv('dgs', 'he he--m' if zeichen == 'm' else 'he', '')
    if 'k' in teile: s += B.kap(S['kap'])
    if linien: s += '<span class="dl"></span>'
    if 'h' in teile: s += '<h1 class="t1">%s</h1>' % B.T(S['titel'])
    if linien: s += '<span class="dl dl--u"></span>'
    if 's' in teile and S['satz']: s += '<p class="lt2">%s</p>' % e(S['satz'])
    if 'n' in teile and S['knoepfe']: s += S['knoepfe']
    return '<div class="ht %s" style="%s">%s</div>' % (_kl(kl), _a(a), s)


def t(a, kl='', z=False, lin=False): return _t(a, kl, 'khsn', z, lin)
def th(a, kl='', z=False, lin=False): return _t(a, kl, 'kh', z, lin)
def ts(a, kl=''): return _t(a, kl, 'sn')
def tl(a, kl=''): return _t(a, kl, 's')
def tk(a, kl=''): return _t(a, kl, 'n')
def thk(a, kl=''): return _t(a, kl, 'khn')
def tks(a, kl='', z=False): return _t(a, kl, 'ksn', z)
def tt(a, kl=''): return _t(a, kl, 'h')


def F(name, teile, g='night', sp=None, zl=None, fu=None, pd=None, kl=''):
    st = ['--tq:%s' % S['tq']]
    if sp: st.append('--sp:' + sp)
    if zl: st.append('--zl:' + zl)
    if fu: st.append('--fu:' + fu)
    if pd: st.append('--pd:' + pd)
    reihen = len(re.split(r' (?![^(]*\))', zl)) if zl else 6
    teile = [re.sub(r'<(div|figure) class="(ht|hp)( [^"]*)?" style="--a:(\d+/\d+/(\d+)/\d+)', lambda m: '<%s class="%s%s%s" style="--a:%s' % (m.group(1), m.group(2), ' %s--boden' % m.group(2) if int(m.group(5)) == reihen + 1 else '', m.group(3) or '', m.group(4)), x) for x in teile]
    k = ' '.join(['hw', 'g-' + g] + ['hw--' + x for x in kl.split()] + (['hw--pd'] if pd else []))
    return name, '<section class="%s" style="%s" aria-label="%s">%s</section>' % (k, ';'.join(st), e(S['label']), ''.join(teile))


# ---------------------------------------------------------------- Startseite (Logo, kein Text)
def index():
    global SP
    r5 = 'repeat(5,minmax(0,1fr))'
    aus = [
        F('Zwei Hälften', [lg('1/2/7/12'), b('kerzen', '1/1/7/7'), b('tafel-rotwein', '1/7/7/10', i=1, kl='nm'), b('flasche', '1/10/7/13|1/7/7/13', '38% 14%', i=2), v(ALL, 'm'), r(ALL)], kl='ue'),
    ]
    SP = 5
    aus.append(F('Fünf Streifen', [lg('1/1/7/6', linien=True), b('kerzen', '1/1/7/2|1/1/7/3'), b('flasche', '1/2/7/3', i=1, kl='nm'), b('festtafel', '1/3/7/4', i=2),
                                   b('teller', '1/4/7/5', i=3, kl='nm'), b('glas', '1/5/7/6|1/4/7/6', i=4), v('1/1/7/6')], sp=r5, kl='ue'))
    SP = 12
    aus += [
        F('Berry und Tafel', [lg('1/1/7/7', 'ganz', 'g-berry'), r('1/1/7/7'), b('festtafel', '1/7/7/13')]),
        F('Zwei Bilder im Farbrand', [lg('1/4/7/10'), z('1/4/7/10'), p('kerzen', 'olive', '1/1/7/4'), p('glas', 'blush', '1/10/7/13', i=1)], pd=PD, fu=PD, kl='m2'),
        F('Tafel in der Mitte', [lg('1/2/7/12'), f('berry', '1/1/7/5'), b('festtafel', '1/5/7/9'), v('1/5/7/9'), f('olive', '1/9/7/13')], kl='ue'),
        F('Blush oben, vier Bilder unten', [lg('1/1/5/13'), b('kerzen', '5/1/7/4'), b('festtafel', '5/4/7/7', i=1), b('glas', '5/7/7/10', i=2), b('teller', '5/10/7/13', i=3)], g='blush', kl='m2'),
        F('Olive mit Mosaik', [lg('1/1/7/6', 'ganz', 'g-olive'), b('kerzen', '1/6/4/10'), b('teller', '1/10/4/13', i=1), b('flasche', '4/6/7/9', '35% 14%', i=2), b('glas', '4/9/7/13', i=3)], fu=G8, kl='m2'),
        F('Band in der Mitte', [f('berry', '1/5/3/9', mk('siegel', 'hm--g')), b('festtafel', '3/1/5/13', '50% 64%'), lg('5/3/7/11|5/1/7/13', 'sekundaer')], g='berry', kl='ue'),
        F('Bild im Berry-Rand', [lg('1/2/7/12'), b('festtafel', ALL), v(ALL)], g='berry', pd=PD, kl='ue'),
        F('Weiss mit schmalen Rändern', [lg('1/3/7/11', linien=True), b('kerzen', '1/1/7/3'), b('glas', '1/11/7/13', i=1)], g='weiss', kl='m2'),
        F('Treppe', [lg('1/1/7/7'), p('kerzen', 'olive', '4/7/7/9'), p('festtafel', 'berry', '2/9/7/11', i=1), p('glas', 'blush', '1/11/7/13', i=2)], pd=PD, fu=FU, kl='m3'),
        F('L-Form', [lg('1/5/5/13', 'ganz', 'g-olive'), b('kerzen', '1/1/7/5'), b('festtafel', '5/5/7/13', '50% 64%', i=1)], fu=G8, kl='m2'),
        F('Rahmenbild', [lg('2/3/6/11'), b('festtafel', '2/3/6/11'), v('2/3/6/11'), r(ALL)], g='olive', kl='ue'),
        F('Logo unten links', [lg('3/1/7/7', 'ganz', 'hl--lu'), b('festtafel', ALL, '50% 45%'), v(ALL, 'lu')], kl='ue'),
        F('Ohne Bild', [lg('1/2/7/12'), z(ALL), r(ALL)], g='berry', kl='ue'),
    ]
    return aus


# ---------------------------------------------------------------- Über mich
def ueber():
    return [
        F('Portrait links, Text auf Blush', [t('1/6/7/13', 'r g-blush'), b('studio-fenster', '1/1/7/6')]),
        F('Portrait in der Mitte', [th('1/1/7/7', 'l'), b('p69', '1/7/7/10'), ts('1/10/7/13', 'r u')]),
        F('Titel über die ganze Breite', [th('1/1/2/13', 'l r'), ts('2/1/3/6', 'l u'), b('studio-fenster', '2/6/3/13', '50% 24%')], g='berry', zl='auto minmax(260px,1fr)'),
        F('Zwei Portraits versetzt', [t('1/1/7/7', 'l fl'), p('studio-fenster', 'blush', '1/7/6/10'), p('p69', 'olive', '2/10/7/13', i=1)], pd=PD, fu=FU, kl='m2'),
        F('Olive, Portrait im offenen Rahmen', [t('1/1/7/7', 'l'), b('studio-fenster', '2/8/6/12'), r('1/7/7/13')], g='olive'),
        F('Titel auf der hellen Wand', [t('1/1/7/9', 'l'), b('p69', '1/5/7/13', '62% 28%'), v('1/5/7/13', 'wl')], g='weiss'),
        F('Drei Portraits oben', [th('2/1/3/9', 'l k'), ts('2/9/3/13', 'r'), b('studio-fenster', '1/1/2/5', '50% 22%'), b('p69', '1/5/2/9', '58% 22%', i=1), b('flasche', '1/9/2/13', '35% 12%', i=2)], zl='minmax(220px,1fr) auto', kl='m3'),
        F('Titel mittig, Satz zwischen zwei Bildern', [th('1/1/2/13', 'm'), ts('2/5/3/9', 'm'), b('studio-fenster', '2/1/3/5', '50% 22%'), b('p69', '2/9/3/13', '58% 24%', i=1)], g='berry', zl='auto minmax(280px,1fr)', kl='m2'),
        F('Berry-Tafel über dem Portrait', [b('weiss-fliege', '1/7/4/13', '50% 24%', kl='hb--x'), t('2/1/3/8', 'l k g-berry')], zl='minmax(44px,1fr) auto minmax(44px,1fr)', kl='tv'),
        F('Schachbrett', [th('1/1/2/9', 'l k'), b('studio-fenster', '1/9/2/13', '50% 22%'), b('flasche', '2/1/3/6', '35% 14%', i=1), ts('2/6/3/13', 'g-blush')], zl='auto minmax(260px,1fr)', fu=G8, kl='m2'),
        F('Bild läuft in Night aus', [t('1/7/7/13', 'r'), b('flasche', '1/1/7/10', '28% 20%'), v('1/1/7/10', 'r')]),
        F('Spalten wie im Magazin', [th('1/4/7/10'), ts('1/10/4/13', 'u eng'), b('studio-fenster', '1/1/7/4'), b('p69', '4/10/7/13', '58% 24%', i=1)], g='weiss', kl='m2'),
        F('Bild, Siegel, Text', [t('1/7/7/13', 'r'), b('p158', '1/1/7/5'), f('berry', '1/5/7/7', mk('siegel', 'hm--g'))]),
        F('Titel mittig, Bild darunter', [th('1/1/2/13', 'm'), ts('2/1/3/5', 'l'), b('studio-fenster', '2/5/3/9', '50% 22%'), f('blush', '2/9/3/13', mk('siegel', 'hm--g'))], g='blush', zl='auto minmax(280px,1fr)'),
        F('Titel, Blush-Band, Bild rechts', [th('1/1/2/8', 'l k'), ts('2/1/3/8', 'l g-blush'), b('studio-fenster', '1/8/3/13')], zl='minmax(0,1fr) auto'),
    ]


# ---------------------------------------------------------------- Leistungen
def leistungen():
    sh = 'service-handschuh'
    return [
        F('Vollbild, Text mittig im Rahmen', [b(sh, ALL, '50% 55%'), v(ALL), r(ALL), t('1/3/7/11', 'm')], kl='ue'),
        F('Bildspalte rechts', [t('1/1/7/10', 'l'), b('teller', '1/10/3/13'), b(sh, '3/10/5/13', '50% 62%', i=1), b('glas', '5/10/7/13', i=2)], g='olive', fu=G8, kl='m3'),
        F('Text oben, Breitbild unten', [th('1/1/2/8', 'l'), ts('1/8/2/13', 'r'), b(sh, '2/1/3/13', '50% 64%')], zl='auto minmax(220px,1fr)'),
        F('Zwei Hochformate links', [t('1/7/7/13', 'r'), b('teller', '1/1/7/4'), b(sh, '1/4/7/7', '50% 55%', i=1)], kl='m2'),
        F('Bild mit Titel, darunter Olive-Band', [th('1/1/2/10', 'l u'), b(sh, '1/1/2/13', '50% 50%'), v('1/1/2/13', 'u'), tl('2/1/3/8', 'l g-olive'), tk('2/8/3/13', 'r g-olive')], zl='minmax(320px,1fr) auto'),
        F('Text im offenen Rahmen', [t('1/1/7/8', 'l'), r('1/1/7/8'), b(sh, '1/8/7/13', '50% 55%')], g='berry'),
        F('Ein grosses, zwei kleine', [t('1/1/7/7', 'l'), b(sh, '1/7/7/10', '50% 55%'), b('teller', '1/10/4/13', i=1), b('glas', '4/10/7/13', i=2)], fu=G8, kl='m3'),
        F('Vollbild schwarzweiss, Text geteilt', [th('1/1/7/8', 'l o'), ts('1/8/7/13', 'r u'), b('einschenken', ALL), v(ALL)], kl='ue'),
        F('Bild über Olive-Feld', [th('1/1/3/8', 'l'), b(sh, '1/8/2/13'), ts('2/8/3/13', 'g-olive eng')], zl='minmax(240px,1fr) auto'),
        F('Titel, Satz, Bild', [th('1/1/7/7', 'l'), ts('1/7/7/10', 'u eng'), b(sh, '1/10/7/13', '50% 55%')], g='berry'),
        F('Triptychon rechts', [t('1/1/7/7', 'l'), b('teller', '2/7/6/9'), b(sh, '2/9/6/11', '50% 55%', i=1), b('glas', '2/11/6/13', i=2)], fu=G8, kl='m3'),
        F('Bild über dem Satz', [thk('1/6/3/13', 'r'), b(sh, '1/1/2/6', '50% 58%'), tl('2/1/3/6', 'l')], g='olive', zl='minmax(240px,1fr) auto'),
        F('Titel und Bild, darunter Blush-Band', [th('1/1/2/8', 'l'), b(sh, '1/8/2/13', '50% 55%'), tl('2/1/3/8', 'l g-blush'), tk('2/8/3/13', 'r g-blush')], zl='minmax(320px,1fr) auto'),
        F('Vollbild mit Blush-Tafel', [t('2/7/3/12', 'g-blush'), b(sh, '1/1/4/13', '30% 55%')], zl='minmax(32px,1fr) auto minmax(32px,1fr)', kl='ue'),
        F('Kleines Bild neben dem Satz', [th('1/1/2/8', 'l k fl'), ts('2/4/3/8', 'eng'), b('teller', '2/1/3/4'), b(sh, '1/8/3/13', '50% 55%', i=1)], zl='auto minmax(260px,1fr)', kl='m2'),
    ]


# ---------------------------------------------------------------- Gebärdensprache
def dgs():
    es = 'einschenken'
    return [
        F('Zeichen auf Berry', [t('1/5/7/13', 'r'), f('berry', '1/1/7/5', mk('dgs', 'hm--g'), 'hfl--m')]),
        F('Getöntes Vollbild, Zeichen rechts', [t('1/1/7/8|3/1/7/13', 'l'), b(es, ALL, kl='hb--berry'), sg('1/8/7/13|1/1/3/13')], g='berry', kl='ue'),
        F('Bild oben mit Zeichen, Text unten', [th('2/1/3/8', 'l', z='m'), ts('2/8/3/13', 'r'), b(es, '1/1/2/13', '40% 42%', kl='hb--berry'), sg('1/1/2/13')], zl='minmax(260px,1fr) auto'),
        F('Zwei Bilder übereinander', [t('1/5/7/13', 'r', z=True), b('p158', '1/1/4/5', '52% 14%'), b(es, '4/1/7/5', i=1)], fu=G8, kl='m2'),
        F('Zeichen über dem Bild', [t('1/1/7/10', 'l'), f('berry', '1/10/3/13', mk('dgs', 'hm--g'), 'hfl--m'), b(es, '3/10/7/13')]),
        F('Säule, Text, Bild', [t('1/3/7/10'), f('berry', '1/1/7/3', mk('dgs', 'hm--g'), 'hfl--m'), b(es, '1/10/7/13')]),
        F('Band unten: Bild, Zeichen, Bild', [th('1/1/2/8', 'l'), ts('1/8/2/13', 'r'), b(es, '2/1/3/5'), f('berry', '2/5/3/9', mk('dgs', 'hm--g'), 'hfl--m'), b('sekt', '2/9/3/13', i=1)], zl='auto minmax(240px,1fr)', kl='m3'),
        F('Titel als Fusszeile', [tks('1/8/2/13', 'r fl', z=True), b(es, '1/1/2/8', '40% 42%'), tt('2/1/3/13', 'l r fl')], zl='minmax(280px,1fr) auto'),
        F('Bild im Rand, Titel unten links', [t('1/1/7/8', 'l u'), b(es, ALL), v(ALL, 'lu'), sg('1/9/4/13', 'hs--k')], g='berry', pd=PD, kl='ue'),
        F('Schachbrett rechts', [th('1/1/7/8', 'l'), ts('4/8/7/11', 'g-blush eng'), b(es, '1/8/4/11'), f('berry', '1/11/4/13', mk('dgs', 'hm--g'), 'hfl--m'), b('sekt', '4/11/7/13', i=1)], kl='m3'),
        F('Bildstreifen als Naht', [t('1/1/7/7', 'l'), b(es, '1/7/7/8', '42% 45%'), f('blush', '1/8/7/13', mk('dgs', 'hm--g'), 'hfl--m')]),
        F('Satz über dem Bild', [th('1/1/3/8', 'l', z=True), ts('1/8/2/13', 'r'), b(es, '2/8/3/13')], g='olive', zl='auto minmax(240px,1fr)'),
        F('Portrait rechts, Zeichen als Wasserzeichen', [t('1/1/7/8', 'l'), z('1/1/7/8', 'dgs'), b('studio', '1/8/7/13')]),
        F('Bildpaar mit Zeichen', [t('1/1/7/7', 'l', z='m'), b(es, '1/7/7/10', kl='hb--berry'), b('sekt', '1/10/7/13', i=1, kl='hb--berry'), sg('2/8/6/12')], kl='m2'),
        F('Nur Schrift auf Blush', [th('1/1/2/13', 'l r', z=True), ts('2/1/3/13', 'l r reihe fl')], g='blush', zl='minmax(0,1fr) auto'),
    ]


# ---------------------------------------------------------------- Partner (nur Kapitel und Titel)
def partner():
    return [
        F('Vollbild, Titel zwischen Doppellinien', [th('1/2/7/12', 'm', lin=True), b('tafel', ALL), v(ALL)], kl='ue'),
        F('Titel oben, drei Bilder unten', [th('1/1/2/13', 'l r'), b('tafel', '2/1/3/5'), b('festtafel', '2/5/3/9', i=1), b('p150', '2/9/3/13', i=2)], zl='auto minmax(280px,1fr)', kl='m3'),
        F('Grosses Bild, Titel auf Berry', [th('1/8/7/13', 'g-berry'), b('tafel', '1/1/7/8')]),
        F('Titel, hohes Bild, kleines Bild im Rand', [th('1/1/7/6', 'l'), b('tafel', '1/6/7/10'), p('p150', 'blush', '2/10/6/13', i=1)], kl='m2'),
        F('Berry-Balken über zwei Bildern', [th('2/1/3/13', 'm g-berry'), b('tafel', '1/1/4/7'), b('festtafel', '1/7/4/13', i=1)], zl='minmax(120px,1fr) auto minmax(120px,1fr)', kl='ue'),
        F('Titel auf der Bildkante', [th('1/1/3/13', 'l'), b('tafel', '2/1/3/13', '50% 62%'), v('2/1/3/13', 'o')], zl='minmax(0,.8fr) minmax(0,1.3fr)'),
        F('Fächer', [th('3/1/7/9', 'l u'), b('kerzen', '1/1/7/3'), b('festtafel', '1/3/7/7', i=1), b('tafel', '1/7/7/13', i=2), v(ALL, 'lu')], kl='ue'),
        F('Titel über kleiner Bildreihe', [th('1/1/2/7', 'l'), b('festtafel', '2/1/3/3'), b('p150', '2/3/3/5', i=1), b('kerzen', '2/5/3/7', i=2), b('tafel', '1/7/3/13', i=3)], zl='auto minmax(200px,1fr)', fu=G8, kl='m2'),
        F('Zwei Bilder, Titel darunter', [th('2/1/3/13', 'm fl'), b('tafel', '1/2/2/7'), b('tafel-kerzen', '1/7/2/12', i=1)], zl='minmax(300px,1fr) auto', pd=PD, fu=FU, kl='m2'),
        F('Sechs Bilder rechts', [th('1/1/7/9', 'l'), b('tafel', '1/9/3/11'), b('festtafel', '1/11/3/13', i=1), b('p150', '3/9/5/11', i=2), b('kerzen', '3/11/5/13', i=3), b('glas', '5/9/7/11', i=4), b('tafel-kerzen', '5/11/7/13', i=5)], fu=G8, kl='m3'),
        F('Titel zwischen zwei Bildern', [th('1/5/7/10', 'g-olive m'), b('tafel', '1/1/7/5'), b('tafel-kerzen', '1/10/7/13', i=1)], kl='m2'),
        F('Bild über dem Titel', [th('2/1/3/8', 'l'), b('tafel', '1/1/2/8', '50% 60%'), f('berry', '1/8/3/13', mk('siegel', 'hm--g'))], zl='minmax(260px,1fr) auto'),
        F('Titel über zwei Bildern', [th('1/5/2/13', 'r'), b('tafel-kerzen', '1/1/3/5'), b('tafel', '2/5/3/9', i=1), b('p150', '2/9/3/13', i=2)], zl='auto minmax(260px,1fr)', fu=G8, kl='m3'),
        F('Bild im Rahmen mittig', [th('1/1/7/6', 'l'), b('tafel-kerzen', '2/7/6/10'), r('1/6/7/11'), f('night', '1/11/7/13', mk('siegel'))]),
        F('Titel zwischen zwei Bändern', [th('2/1/3/13', 'm'), b('tafel', '1/1/2/13', '50% 60%'), b('festtafel', '3/1/4/13', '50% 64%', i=1)], g='berry', zl='minmax(110px,1fr) auto minmax(110px,1fr)', kl='m2'),
    ]


# ---------------------------------------------------------------- Referenzen
def referenzen():
    sh = 'service-handschuh'
    return [
        F('Vollbild, Text unten rechts', [t('1/7/7/13', 'r u'), b(sh, ALL, '50% 45%'), v(ALL, 'ru')], kl='ue'),
        F('Blush, zwei Bilder im Rand versetzt', [t('1/1/7/8', 'l fl'), p('p140', 'berry', '1/8/4/12'), p('p155', 'olive', '4/9/7/13', i=1)], g='blush', pd=PD, fu=FU, kl='m2'),
        F('Vier Bilder als Mittelband', [th('1/1/2/13', 'l r fl'), b('p140', '2/1/3/4'), b('p136', '2/4/3/7', i=1), b('p155', '2/7/3/10', i=2), b(sh, '2/10/3/13', '50% 40%', i=3), ts('3/1/4/13', 'l r fl')], zl='auto minmax(220px,1fr) auto', kl='m2'),
        F('Titel und Bild, darunter Dreierband', [t('1/1/2/9', 'l k fl'), b('p140', '1/9/2/13'), b('p136', '2/1/3/5', i=1), b('p155', '2/5/3/9', i=2), b('tisch', '2/9/3/13', i=3)], zl='auto minmax(220px,1fr)', fu=G8, kl='m2'),
        F('Bildwand mit Berry-Tafel', [b('p140', '1/1/3/5'), b('p136', '1/5/3/9', i=1), b('p155', '1/9/3/13', i=2), b(sh, '3/1/5/5', '50% 40%', i=3), b('tisch', '3/5/5/9', i=4), b('kerze', '3/9/5/13', i=5), t('2/4/4/10', 'm g-berry')], zl='minmax(40px,1fr) auto auto minmax(40px,1fr)', kl='ue'),
        F('Versetzte Bilder mit Farbfeldern', [t('1/4/7/10', 'm'), b('p140', '1/1/4/4'), f('olive', '4/1/7/4', mk('siegel')), f('berry', '1/10/4/13', mk('siegel')), b('p155', '4/10/7/13', i=1)], kl='m2'),
        F('Mittelachse', [th('1/1/2/13', 'm fl'), p('p155', 'berry', '2/3/3/11', '50% 30%'), ts('3/1/4/13', 'm fl')], g='blush', zl='auto minmax(240px,1fr) auto'),
        F('Eins über zwei', [t('1/7/7/13', 'r'), b('p140', '1/1/4/7', '50% 30%'), b('p136', '4/1/7/4', i=1), b('p155', '4/4/7/7', i=2)], fu=G8, kl='m3'),
        F('Bild, Titel, Satz auf Olive', [th('1/4/7/10'), b('p140', '1/1/7/4'), ts('1/10/7/13', 'g-olive u')]),
        F('Riesiger Titel, kleines Bild', [th('1/1/7/10', 'l xl'), p('p140', 'blush', '1/10/4/13'), ts('4/10/7/13', 'u')]),
        F('Bild, Siegel, Bild', [t('1/5/7/13', 'r'), b('p140', '1/1/3/5', '50% 30%'), f('berry', '3/1/5/5', mk('siegel', 'hm--g')), b('p155', '5/1/7/5', '55% 28%', i=1)], kl='m3'),
        F('Drei hängende Bilder', [t('1/1/7/7', 'l'), b('p140', '1/7/5/9'), b('p136', '1/9/7/11', '62% 20%', i=1), b('p155', '1/11/6/13', '68% 22%', i=2)], fu=G8, kl='m3'),
        F('Alles im Rahmen', [t('1/1/7/8', 'l'), b('p140', '2/8/6/10'), b('p155', '2/10/6/12', '68% 22%', i=1), r(ALL)], g='berry', fu=G8, kl='m2'),
        F('Kaskade', [t('1/1/7/7', 'l'), b('p140', '1/7/3/11', '50% 30%'), b('p136', '3/8/5/12', '60% 20%', i=1), b('p155', '5/9/7/13', '55% 26%', i=2)], kl='m3'),
        F('Gross über klein', [t('1/1/7/8', 'l'), b('p140', '1/8/5/13', '50% 30%'), b('p136', '5/8/7/11', '60% 20%', i=1), f('olive', '5/11/7/13', mk('siegel'))], fu=G8, kl='m3'),
    ]


def _knr(*k):
    return '<div class="knr">%s</div>' % ''.join(k)


# Robert 18.12.2026: Startseite 1, Über mich 9, Leistungen 1, Gebärdensprache 4, Partner 13, Referenzen 5 (fest eingebaut, keine Wahl mehr)
GEWAEHLT = {'index.html': 1, 'ueber-mich.html': 9, 'leistungen.html': 1, 'gebaerdensprache.html': 4, 'partner.html': 13, 'referenzen.html': 5}


def hero(bau, hier):
    """Der gewählte Hero einer Seite als fertiger Abschnitt; '' für Seiten ohne Hero."""
    return vorlagen(bau, hier, GEWAEHLT.get(hier))


def vorlagen(bau, hier, nur=None):
    """Die 15 Fassungen einer Seite als <template>; mit nur=N der Abschnitt der Fassung N; '' für Seiten ohne Hero."""
    global B, S
    B = bau
    anfr = lambda: B.kn('Abend anfragen', 'index.html#anfrage', 'kn--voll', ' data-anfrage aria-haspopup="dialog" aria-controls="anfrage-fenster"')
    seiten = {
        'index.html': (index, dict(label='Auftakt', kap='', titel='', satz='', knoepfe='', tq='17cqi')),
        'ueber-mich.html': (ueber, dict(label='Seitenkopf', kap='Über mich', titel='Ich bin Angelina, deine {Gastgeberin}.', tq='17cqi', knoepfe='',
                                        satz='Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben und wertvolle Erfahrungen sammeln. Kulinarik, Weinvielfalt, exklusiver Service.')),
        'leistungen.html': (leistungen, dict(label='Seitenkopf', kap='Leistungen', titel='Ich halte dir den Rücken {frei}.', tq='16cqi',
                                             satz='Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.',
                                             knoepfe=None)),
        'gebaerdensprache.html': (dgs, dict(label='Seitenkopf', kap='Mein Service in DGS', titel='Deutsche Gebärdensprache', tq='11.4cqi',
                                            satz='Als exklusive Gastgeberin ist es mir wichtig, meinen Service auch für gehörlose und schwerhörige Menschen erlebbar zu machen.', knoepfe=None)),
        'partner.html': (partner, dict(label='Seitenkopf', kap='Partner', titel='Partner für private {Events}.', satz='', knoepfe='', tq='19cqi')),
        'referenzen.html': (referenzen, dict(label='Seitenkopf', kap='Referenzen', titel='Was Gastgeber über ihren Abend {sagen}.', tq='16cqi', knoepfe='',
                                             satz='Wörtlich aus Nachrichten, die Angelina nach ihren Einsätzen bekommen hat.')),
    }
    if hier not in seiten: return ''
    fn, S = seiten[hier]
    if hier == 'leistungen.html': S['knoepfe'] = _knr(anfr(), B.kn('Angebot', 'index.html#angebot'))
    if hier == 'gebaerdensprache.html': S['knoepfe'] = _knr(anfr())
    fs = fn()
    assert len(fs) == 15, (hier, len(fs))
    if nur: return fs[nur - 1][1]
    return '\n'.join('<template data-f="%d" data-name="%s">%s</template>' % (i + 1, e(n), h) for i, (n, h) in enumerate(fs))
