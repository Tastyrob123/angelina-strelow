#!/usr/bin/env python3
"""Angelina Strelow · Anfrage-Abschnitt in 15 Fassungen (Robert 05.11.2026: «15 alternative Visualisierungsmöglichkeiten für den Abschnitt»).
Jede Fassung ist eine eigene Art, den Abschnitt zu erleben, nicht dieselbe Karte anders gestellt: eigener Aufbau und eigener Moment.
Getauscht wird nur <section id="anfrage"> der echten Startseite ../../index.html; alles andere bleibt Pixel für Pixel.
Fotos nur solche, die auf der Startseite nicht stehen (p89, p132, p136, p140, p155). Stil in v.css (.vNN), Verhalten in v.js.
00 = heutiger Stand. Wechsel mit ← →, man bleibt beim Abschnitt.   python3 bau.py → 00.html … 15.html"""
import html, os, re

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.normpath(os.path.join(H, '..', '..'))
e = html.escape
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
CAL = 'https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee'
MAIL = 'mailto:Strelowangelina@gmx.de'
SATZ = 'Erzähl mir von deinem Abend. Oder lass uns erst bei einem virtuellen Kaffee kennenlernen.'


def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t): return '<p class="kap">%s</p>' % kw(t)
def titel(a='Du darfst', b='selbst Gast sein.', kl='t2'):
    return '<h2 class="%s"><span class="z"><span>%s</span></span><span class="z"><span><em>%s</em></span></span></h2>' % (kl, e(a), e(b))
def kn(t, href, kl=''): return '<a class="kn %s" href="%s"><span>%s</span><i>%s</i></a>' % (kl, href, kw(t), PF)
def knb(t, kl='', typ='submit'): return '<button class="kn %s" type="%s"><span>%s</span><i>%s</i></button>' % (kl, typ, kw(t), PF)
def sv(kl): return '<svg class="%s" viewBox="0 0 691 956" fill="currentColor" aria-hidden="true"><use href="#siegel"/></svg>' % kl
def bild(b, alt, lage='50% 50%', kl=''):
    return '<img class="%s" src="../../bilder/%s" alt="%s" loading="lazy" decoding="async" style="object-position:%s">' % (kl, b, e(alt), lage)
def form(inhalt, kl='', extra=''):
    return '<form class="%s" action="%s" method="post" enctype="text/plain" %s>%s</form>' % (kl, MAIL, extra, inhalt)


# Felder: uf = Unterstrich auf Dunkel, kf = Karten-Feld auf Creme
def f(name, label, kl='uf', typ='text', ph='', extra=''):
    return '<label class="%s"><span>%s</span><input name="%s" type="%s"%s%s></label>' % (
        kl, kw(label), name, typ, (' placeholder="%s"' % e(ph)) if ph else '', (' ' + extra) if extra else '')
def ta(label='Was möchtest du abgeben?', kl='uf', rows=3, ph='Empfang, Wein, Service, den ganzen Ablauf'):
    return '<label class="%s"><span>%s</span><textarea name="Wunsch" rows="%d" placeholder="%s"></textarea></label>' % (kl, kw(label), rows, e(ph))
ANLASS = lambda kl='uf': f('Anlass', 'Anlass', kl, ph='Geburtstag, Dinner, Jubiläum')
DATUM = lambda kl='uf': f('Datum', 'Datum', kl, 'date')
GAESTE = lambda kl='uf': f('Gaeste', 'Gäste', kl, 'number', '10', 'min="2"')
ORT = lambda kl='uf': f('Ort', 'Ort', kl, ph='Köln')
NAME = lambda kl='uf': f('Name', 'Name', kl, extra='autocomplete="name"')
EMAIL = lambda kl='uf': f('Mail', 'E-Mail', kl, 'email', extra='autocomplete="email"')


def SEK(nr, inhalt, kl='ab dunkel tapete'):
    return '<section class="%s va v%02d" id="anfrage">%s</section>' % (kl, nr, inhalt)


# ------------------------------------------------------------------ 01 Der Satz
def f01():
    """Der Satz: das Formular ist ein einziger Satz in grosser Serife, die Angaben stehen als Lücken darin; die Zeilen rollen aus dem Schlitz,
    die Unterstriche ziehen sich, jede Lücke wächst beim Schreiben mit"""
    def l(name, ph, typ='text', extra='', nach=''):
        return '<span class="v01__w"><span class="v01__i"><input name="%s" type="%s" placeholder="%s" %s></span>%s</span>' % (name, typ, e(ph), extra, nach)
    satz = ('<p class="v01__z"><span class="z"><span>Ich lade ein zu %s</span></span></p>'
            '<p class="v01__z"><span class="z"><span>am %s für %s Gäste in %s</span></span></p>'
            '<p class="v01__z"><span class="z"><span>Abgeben möchte ich %s</span></span></p>'
            '<p class="v01__z"><span class="z"><span>Ich heisse %s du erreichst mich unter %s</span></span></p>') % (
        l('Anlass', 'einem Geburtstag'), l('Datum', '', 'date'), l('Gaeste', '10', 'number', 'min="2"'), l('Ort', 'Köln', nach='.'),
        l('Wunsch', 'den Wein und den Service', nach='.'), l('Name', 'deinen Namen', nach=','), l('Mail', 'deine E-Mail', 'email', nach='.'))
    return SEK(1, '<div class="in">%s<p class="v01__t">Du darfst <em>selbst Gast sein.</em></p>%s%s</div>' % (
        kap('Anfrage · ein Satz genügt'),
        form('<div class="v01__s" data-v>%s</div><div class="knr">%s%s</div>' % (satz, knb('Anfrage senden'), kn('Lieber erst ein Kaffee', CAL, 'kn--hell')), 'v01__f'),
        ''))


# ------------------------------------------------------------------ 02 Eine Frage nach der anderen
def f02():
    """Eine Frage nach der anderen: eine breite helle Karte stellt sechs Fragen, immer nur eine im Blick; die nächste gleitet von rechts herein,
    eine feine Linie über der Karte zeigt, wie weit du bist"""
    fragen = [('Was feierst du?', f('Anlass', 'Anlass', 'kf', ph='Geburtstag, Dinner, Jubiläum')),
              ('Wann soll es sein?', '<div class="v02__2">%s%s</div>' % (f('Datum', 'Datum', 'kf', 'date'), f('Gaeste', 'Wie viele Gäste?', 'kf', 'number', '10', 'min="2"'))),
              ('Wo findet dein Abend statt?', f('Ort', 'Ort', 'kf', ph='Köln')),
              ('Was möchtest du abgeben?', ta('Zum Beispiel', 'kf', 3)),
              ('Wie heisst du?', f('Name', 'Name', 'kf', extra='autocomplete="name"')),
              ('Wie erreiche ich dich?', f('Mail', 'E-Mail', 'kf', 'email', extra='autocomplete="email"'))]
    schritte = ''.join('<fieldset class="v02__s%s" style="--i:%d"><p class="kap">%s</p><h3 class="v02__q">%s</h3>%s</fieldset>' % (
        ' ist' if i == 0 else '', i, kw('Frage %d von %d' % (i + 1, len(fragen))), e(q), feld) for i, (q, feld) in enumerate(fragen))
    karte = ('<div class="v02__lauf"><i class="v02__bar" style="--n:%d"></i></div><div class="v02__b">%s</div>'
             '<div class="v02__kn"><button type="button" class="v02__zur" data-zur>%s</button>%s%s</div>') % (
        len(fragen), schritte, kw('Zurück'), knb('Weiter', 'v02__wtr', 'button'), knb('Anfrage senden', 'v02__send'))
    return SEK(2, '<div class="in v02__in"><header class="v02__k">%s%s<p class="lt2" data-t>%s</p></header>%s<p class="v02__alt"><a href="%s">%s</a></p></div>' % (
        kap('Anfrage'), titel(), e(SATZ), form(karte, 'v02__f', 'data-v data-schritte'), CAL, kw('oder erst bei einem Kaffee kennenlernen →')))


# ------------------------------------------------------------------ 03 Zwei Türen
def f03():
    """Zwei Türen: zwei hohe Karten nebeneinander, links der Kaffee mit ihrem Porträt, rechts die Anfrage; beide schweben nacheinander herauf,
    das Porträt setzt sich ins Bild"""
    links = ('<article class="v03__t v03__kaffee"><figure class="v03__b">%s</figure><div class="v03__u">%s<h3 class="v03__h">Ein Kaffee,<em>virtuell.</em></h3>'
             '<p>Zwanzig Minuten, in denen wir schauen, ob es passt. Ohne Verpflichtung.</p><div class="knr">%s</div></div></article>') % (
        bild('p89.jpg', 'Angelina Strelow, Porträt', '50% 60%'), kap('Erst kennenlernen'), kn('Termin wählen', CAL))
    rechts = '<article class="v03__t v03__an">%s</article>' % form(
        '%s<h3 class="v03__h">Dein Abend,<em>in Kürze.</em></h3>%s<div class="v03__2">%s%s</div>%s<div class="v03__2">%s%s</div>%s%s' % (
            kap('Direkt anfragen'), ANLASS('kf'), DATUM('kf'), GAESTE('kf'), ORT('kf'), NAME('kf'), EMAIL('kf'), ta(kl='kf', rows=2), knb('Anfrage senden')), 'v03__f')
    return SEK(3, '<div class="in"><header class="ko">%s%s%s</header><div class="v03__2k" data-gruppe>%s%s</div></div>' % (sv('ko__sg'), kap('Anfrage'), titel(), links, rechts))


# ------------------------------------------------------------------ 04 Die Tafelzeile
def f04():
    """Die Tafelzeile: die Angaben stehen nebeneinander in einer Zeile wie Gedecke an einer Tafel, getrennt durch feine Linien in Sand;
    die Linien ziehen sich von links, dann schweben die Felder herauf"""
    z1 = ''.join('<div class="v04__g">%s</div>' % x for x in (ANLASS(), DATUM(), GAESTE(), ORT()))
    z2 = ''.join('<div class="v04__g">%s</div>' % x for x in (NAME(), EMAIL())) + '<div class="v04__g v04__w">%s</div>' % f('Wunsch', 'Was möchtest du abgeben?', 'uf', ph='Empfang, Wein, Service, den ganzen Ablauf')
    return SEK(4, '<div class="in"><div class="v04__k"><div>%s%s</div><p class="lt2" data-t>%s</p></div>%s</div>' % (
        kap('Anfrage'), titel(), e(SATZ),
        form('<div class="v04__z" data-v><i class="lin"></i>%s<i class="lin"></i>%s<i class="lin"></i></div><div class="knr">%s%s</div>' % (
            '<div class="v04__r">%s</div>' % z1, '<div class="v04__r v04__r2">%s</div>' % z2, knb('Anfrage senden'), kn('Kennenlernen bei einem Kaffee', CAL, 'kn--hell')), 'v04__f')))


# ------------------------------------------------------------------ 05 Auf dem Foto
def f05():
    """Auf dem Foto: der Abschnitt ist ein einziges grosses Schwarzweiss-Bild des Abends, darauf liegt die helle Karte in der Mitte;
    das Bild setzt sich beim Hereinkommen ins Bild, die Karte schwebt herauf"""
    karte = form('%s%s<p class="lt2" data-t>%s</p><div class="v05__2">%s%s</div><div class="v05__2">%s%s</div><div class="v05__2">%s%s</div>%s<div class="knr">%s%s</div>' % (
        kap('Anfrage'), titel(), e(SATZ), ANLASS('kf'), ORT('kf'), DATUM('kf'), GAESTE('kf'), NAME('kf'), EMAIL('kf'), ta(kl='kf', rows=2),
        knb('Anfrage senden'), kn('Erst ein Kaffee', CAL, 'kn--hell')), 'v05__k', 'data-v')
    return SEK(5, '<div class="v05__b" data-v>%s</div><div class="in v05__in">%s</div>' % (bild('p155.jpg', 'Angelina trägt die Teller durch den Raum', '50% 40%'), karte), 'va-foto')


# ------------------------------------------------------------------ 06 Das Blatt
def f06():
    """Das Blatt: helle Fläche, in der Mitte ein schmales weisses Blatt mit Linien wie ein Schreibblock, Siegel oben, Ort und Datum als Kopfzeile;
    das Blatt steigt herauf, die Linien zeichnen sich nacheinander"""
    zeilen = ''.join('<div class="v06__l">%s</div>' % x for x in (ANLASS('uf uf--h'), DATUM('uf uf--h'), GAESTE('uf uf--h'), ORT('uf uf--h'), NAME('uf uf--h'), EMAIL('uf uf--h'),
                                                                 f('Wunsch', 'Was möchtest du abgeben?', 'uf uf--h', ph='Empfang, Wein, Service, den ganzen Ablauf')))
    blatt = form('%s<p class="v06__o">%s</p>%s%s<div class="knr knr--mitte">%s</div>' % (sv('v06__sg'), kw('Köln · dein Abend'), '<h3 class="v06__t">Du darfst <em>selbst Gast sein.</em></h3>', zeilen, knb('Anfrage senden')), 'v06__bl', 'data-v')
    return SEK(6, '<div class="in v06__in"><header class="ko">%s%s<p class="lt2" data-t>%s</p></header>%s<p class="v02__alt"><a href="%s">%s</a></p></div>' % (
        kap('Anfrage'), titel(), e(SATZ), blatt, CAL, kw('oder erst bei einem Kaffee kennenlernen →')), 'ab hell tap-h')


# ------------------------------------------------------------------ 07 Die grossen Angaben
def f07():
    """Die grossen Angaben: Anlass, Datum und Gäste stehen riesig in Serife über die ganze Breite, als wären sie der Titel; die kleinen Angaben folgen in einer Zeile;
    beim Schreiben pulsiert die Angabe einmal"""
    gross = ''.join('<label class="v07__g" style="--k:%d"><span>%s</span><input name="%s" type="%s"%s></label>' % (i, kw(l), n, t, p) for i, (n, l, t, p) in enumerate(
        [('Anlass', 'Anlass', 'text', ' placeholder="Geburtstag"'), ('Datum', 'Datum', 'date', ''), ('Gaeste', 'Gäste', 'number', ' placeholder="10" min="2"')]))
    klein = '<div class="v07__r">%s%s%s%s</div>' % (ORT(), NAME(), EMAIL(), f('Wunsch', 'Was möchtest du abgeben?', 'uf', ph='Empfang, Wein, Service'))
    return SEK(7, '<div class="in">%s%s%s</div>' % (kap('Anfrage'), titel(),
                                                     form('<div class="v07__gg" data-v>%s</div>%s<div class="knr">%s%s</div>' % (gross, klein, knb('Anfrage senden'), kn('Erst ein Kaffee', CAL, 'kn--hell')), 'v07__f', 'data-v')))


# ------------------------------------------------------------------ 08 Der Tag
def f08():
    """Der Tag: links ein grosser Kalender mit Serifen-Zahlen, du wählst den Abend; rechts der Titel und die wenigen Angaben dazu;
    die Wochen schweben Reihe für Reihe herauf, der gewählte Tag bekommt einen Kreis in Berry"""
    kal = ('<div class="v08__kal" data-v data-kalender><header class="v08__kh"><button type="button" class="v08__pf" data-m="-1" aria-label="Voriger Monat">←</button>'
           '<h3 class="v08__mon" data-monat></h3><button type="button" class="v08__pf" data-m="1" aria-label="Nächster Monat">→</button></header>'
           '<div class="v08__wt">%s</div><div class="v08__tage" data-tage></div></div>') % ''.join('<span>%s</span>' % kw(t) for t in ('Mo', 'Di', 'Mi', 'Do', 'Fr', 'Sa', 'So'))
    rechts = form('<input type="hidden" name="Datum" data-datum><p class="v08__gew" data-gewaehlt>%s</p><div class="v08__2">%s%s</div><div class="v08__2">%s%s</div>%s%s<div class="knr">%s</div>' % (
        kw('Noch kein Tag gewählt'), ANLASS(), GAESTE(), ORT(), NAME(), EMAIL(), f('Wunsch', 'Was möchtest du abgeben?', 'uf', ph='Empfang, Wein, Service'), knb('Anfrage senden')), 'v08__f', 'data-gruppe')
    return SEK(8, '<div class="in v08__in">%s<div class="v08__t">%s%s<p class="lt2" data-t>Wähle den Tag deines Abends. Alles Weitere besprechen wir.</p>%s<p class="v02__alt"><a href="%s">%s</a></p></div></div>' % (
        kal, kap('Anfrage'), titel(), rechts, CAL, kw('oder erst bei einem Kaffee kennenlernen →')))


# ------------------------------------------------------------------ 09 Ohne Karte
def f09():
    """Ohne Karte: der Titel steht riesig über die ganze Breite, darunter liegen die Angaben offen auf der Nacht, nur ein Strich in Sand unter jeder;
    die Striche wachsen nacheinander von links"""
    li = '<div class="v09__sp">%s%s%s%s</div>' % (ANLASS(), DATUM(), GAESTE(), ORT())
    re_ = '<div class="v09__sp">%s%s%s</div>' % (NAME(), EMAIL(), ta(rows=3))
    return SEK(9, '<div class="in">%s%s%s</div>' % (
        kap('Anfrage'), titel(kl='t2 v09__t'),
        form('<div class="v09__2" data-v>%s%s</div><div class="v09__u"><div class="knr">%s</div><a class="v09__x" href="%s">%s</a></div>' % (li, re_, knb('Anfrage senden'), CAL, kw('Lieber erst ein Kaffee →')), 'v09__f')))


# ------------------------------------------------------------------ 10 Der Kaffee zuerst
def f10():
    """Der Kaffee zuerst: das Kennenlernen führt, gross mit Foto; wer direkt anfragen will, schiebt den Text zur Seite, das Formular gleitet an dieselbe Stelle,
    nichts springt, nichts verschiebt sich"""
    text = ('<div class="v10__p v10__text">%s%s<p class="lt2" data-t>%s</p><div class="knr">%s</div>'
            '<button type="button" class="v10__auf" data-zeig>%s</button></div>') % (kap('Anfrage'), titel(), e(SATZ), kn('Kennenlernen bei einem Kaffee', CAL), kw('Oder direkt anfragen →'))
    fo = '<div class="v10__p v10__form">%s</div>' % form('%s<div class="v10__2">%s%s</div><div class="v10__2">%s%s</div><div class="v10__2">%s%s</div>%s<div class="knr">%s</div><button type="button" class="v10__auf" data-zurueck>%s</button>' % (
        kap('Direkt anfragen'), ANLASS(), ORT(), DATUM(), GAESTE(), NAME(), EMAIL(), f('Wunsch', 'Was möchtest du abgeben?', 'uf', ph='Empfang, Wein, Service'), knb('Anfrage senden'), kw('← Zurück zum Kaffee')), 'v10__f')
    return SEK(10, '<div class="in v10__in"><figure class="bi v10__b" data-v>%s</figure><div class="v10__buehne" data-buehne>%s%s</div></div>' % (
        bild('p140.jpg', 'Angelina bringt den Gang an den Tisch', '50% 30%'), text, fo))


# ------------------------------------------------------------------ 11 Was du abgibst
def f11():
    """Was du abgibst: vier grosse Wörter in Serife, die du anklickst wie Sätze auf einer Tafel; der Strich darunter wächst, das Wort wird hell;
    Datum und Name folgen klein in einer Zeile"""
    worte = ''.join('<button type="button" class="v11__o" data-wort="%s" style="--k:%d"><span class="z"><span>%s</span></span><i class="lin"></i></button>' % (e(w), i, e(w)) for i, w in enumerate(
        ('Den Empfang', 'Den Wein', 'Den Service am Tisch', 'Den ganzen Abend')))
    return SEK(11, '<div class="in">%s%s<p class="lt2" data-t>Was möchtest du abgeben? Wähle, dann sag mir wann.</p>%s</div>' % (
        kap('Anfrage'), titel(),
        form('<input type="hidden" name="Wunsch" data-wunsch><div class="v11__w" data-v data-worte>%s</div><div class="v11__r">%s%s%s%s</div><div class="v11__r v11__r2">%s%s<div class="v11__kn">%s</div></div><p class="v02__alt v02__alt--l"><a href="%s">%s</a></p>' % (
            worte, ANLASS(), DATUM(), GAESTE(), ORT(), NAME(), EMAIL(), knb('Anfrage senden'), CAL, kw('oder erst bei einem Kaffee kennenlernen →')), 'v11__f')))


# ------------------------------------------------------------------ 12 Halb Bild, halb Nacht
def f12():
    """Halb Bild, halb Nacht: die linke Hälfte ist bis zum Rand ihr Foto beim Nachschenken, die rechte Hälfte Nacht mit Titel und Angaben;
    das Bild schiebt sich von links herein, die Angaben kommen von rechts"""
    fo = form('<div class="v12__2">%s%s</div>%s%s<div class="v12__2">%s%s</div>%s<div class="knr">%s</div><a class="v09__x" href="%s">%s</a>' % (
        ANLASS(), DATUM(), GAESTE(), ORT(), NAME(), EMAIL(), f('Wunsch', 'Was möchtest du abgeben?', 'uf', ph='Empfang, Wein, Service, den ganzen Ablauf'), knb('Anfrage senden'), CAL, kw('Lieber erst ein Kaffee →')), 'v12__f', 'data-v')
    return SEK(12, '<div class="v12__b" data-v>%s</div><div class="v12__t"><div class="v12__i">%s%s<p class="lt2" data-t>%s</p>%s</div></div>' % (
        bild('p136.jpg', 'Angelina schenkt nach', '50% 35%'), kap('Anfrage'), titel(), e(SATZ), fo), 'dunkel va-halb tapete')


# ------------------------------------------------------------------ 13 Die dunkle Karte
def f13():
    """Die dunkle Karte: helle Fläche, Kopf zentriert mit Siegel, darunter eine breite Karte in Nacht mit drei Spalten;
    die Karte schwebt herauf, die Spalten folgen gestaffelt"""
    sp = ('<div class="v13__sp">%s%s%s</div><div class="v13__sp">%s%s%s</div><div class="v13__sp v13__sp3">%s</div>') % (
        ANLASS(), DATUM(), GAESTE(), ORT(), NAME(), EMAIL(), ta(rows=7))
    return SEK(13, '<div class="in"><header class="ko">%s%s%s<p class="lt2" data-t>%s</p></header>%s</div>' % (
        sv('ko__sg'), kap('Anfrage'), titel(), e(SATZ),
        form('<div class="v13__3" data-gruppe>%s</div><div class="v13__u"><div class="knr">%s%s</div></div>' % (sp, knb('Anfrage senden', 'kn--hell'), kn('Erst ein Kaffee', CAL)), 'v13__k', 'data-v')), 'ab hell tap-h')


# ------------------------------------------------------------------ 14 Die Nachricht
def f14():
    """Die Nachricht: ein Weinglas im Kerzenlicht über die ganze Breite, darunter kein Formular mit Feldern, sondern ein einziges grosses Feld in Serife,
    in dem du mir von deinem Abend schreibst; nur Name und E-Mail dazu"""
    fo = form('<input type="hidden" name="Anlass"><input type="hidden" name="Datum"><label class="v14__n"><span>%s</span><textarea name="Wunsch" rows="7" placeholder="Ein Geburtstag am 12. Dezember, zehn Gäste bei uns in Köln. Den Wein und den Service möchte ich abgeben, kochen will ich selbst."></textarea></label><div class="v14__r">%s%s%s</div>' % (
        kw('Erzähl mir von deinem Abend'), NAME('kf'), EMAIL('kf'), knb('Anfrage senden')), 'v14__f', 'data-v')
    return SEK(14, '<div class="v14__b" data-v>%s</div><div class="in v14__in"><div class="v14__t">%s%s<p class="lt2" data-t>Keine Felder. Schreib mir, wie der Abend werden soll, in deinen Worten.</p><div class="knr">%s</div></div>%s</div>' % (
        bild('p132.jpg', 'Ein Weinglas im Kerzenlicht', '50% 60%'), kap('Anfrage'), titel(), kn('Oder erst ein Kaffee', CAL, 'kn--hell'), fo), 'ab dunkel tapete va-nachricht')


# ------------------------------------------------------------------ 15 Das Fenster
def f15():
    """Das Fenster: der Abschnitt ist nur der Satz, riesig und mittig, mit zwei Knöpfen; wer anfragt, bekommt das Formular als Fenster auf der Seite,
    das von unten heraufsteigt, die Seite bleibt dahinter stehen"""
    fen = ('<div class="v15__fen" data-fenster hidden><div class="v15__hint" data-zu></div>%s</div>') % form(
        '<button type="button" class="v15__x" data-zu aria-label="Schliessen">×</button>%s%s<h3 class="v15__ft">Dein Abend.</h3><div class="v15__2">%s%s</div><div class="v15__2">%s%s</div><div class="v15__2">%s%s</div>%s<div class="knr">%s</div>' % (
            sv('v15__sg'), kap('Anfrage'), ANLASS('kf'), ORT('kf'), DATUM('kf'), GAESTE('kf'), NAME('kf'), EMAIL('kf'), ta(kl='kf', rows=2), knb('Anfrage senden')), 'v15__f')
    return SEK(15, '<div class="in v15__in">%s%s%s<p class="lt2 v15__s" data-t>%s</p><div class="knr knr--mitte">%s%s</div></div>%s' % (
        sv('v15__sgk'), kap('Anfrage'), titel(kl='t2 v15__t'), e(SATZ), knb('Abend anfragen', '', 'button').replace('class="kn ', 'data-fenster-auf class="kn '), kn('Kennenlernen bei einem Kaffee', CAL, 'kn--hell'), fen))


FASSUNGEN = [(0, 'Heute', None), (1, 'Der Satz', f01), (2, 'Eine Frage nach der anderen', f02), (3, 'Zwei Türen', f03), (4, 'Die Tafelzeile', f04),
             (5, 'Auf dem Foto', f05), (6, 'Das Blatt', f06), (7, 'Die grossen Angaben', f07), (8, 'Der Tag', f08), (9, 'Ohne Karte', f09),
             (10, 'Der Kaffee zuerst', f10), (11, 'Was du abgibst', f11), (12, 'Halb Bild, halb Nacht', f12), (13, 'Die dunkle Karte', f13),
             (14, 'Die Nachricht', f14), (15, 'Das Fenster', f15)]


def pfade(h):
    h = h.replace('"../marke/', '"../../../marke/')
    return re.sub(r'(src|href)="(?!(?:https?:|#|mailto:|data:|\.\./))', r'\1="../../', h)


def bau():
    quelle = open(os.path.join(W, 'index.html'), encoding='utf-8').read()
    m = re.search(r'<section class="ab dunkel tapete af" id="anfrage">.*?</section>\n(?=</main>)', quelle, re.S)
    assert m, 'Anfrage-Abschnitt nicht gefunden'
    liste = ','.join('[%d,%s]' % (n, repr(name)) for n, name, _ in FASSUNGEN)
    cv = int(os.path.getmtime(os.path.join(H, 'v.css'))); jv = int(os.path.getmtime(os.path.join(H, 'v.js')))
    for n, name, fn in FASSUNGEN:
        h = quelle if fn is None else quelle[:m.start()] + fn() + '\n' + quelle[m.end():]
        h = pfade(h)
        h = h.replace('</head>', '<link rel="stylesheet" href="v.css?v=%d">\n</head>' % cv)
        schild = '<p class="vschild" aria-hidden="true"><b>%02d / %d</b><span>%s</span><i>← →</i></p>' % (n, len(FASSUNGEN) - 1, e(name))
        h = h.replace('</body>', '%s\n<script>window.VARIANTEN=[%s];window.VNR=%d</script>\n<script src="v.js?v=%d"></script>\n</body>' % (schild, liste, n, jv))
        open(os.path.join(H, '%02d.html' % n), 'w', encoding='utf-8').write(h)
    print('fertig: %d Fassungen' % len(FASSUNGEN))


if __name__ == '__main__':
    bau()
