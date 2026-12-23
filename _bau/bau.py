#!/usr/bin/env python3
"""Angelina Strelow · Website · Startseite · 17.12.2026, Neubau nach ihrem Brandbooklet (erhalten 17.12.2026).
Robert 17.12.2026: «alles für diese Angelina updaten und die Website neu entwerfen auf der Grundlage … perfekt adaptierst».
Aufbau nach dem Web-Entwurf des Booklets (Seite 46 und 47): Auftakt mit Foto, offenem Doppelrahmen und Hauptlogo, darunter die
Berry-Leiste mit Über mich · Leistungen · Gebärdensprache · Partner · Referenzen, dann «Finde dein passendes Angebot» mit zwei
Karten und der Abschnitt zur Deutschen Gebärdensprache. Elemente von Seite 30 bis 44 (Rahmen, Doppellinien, Farbrand, Siegel als
Wasserzeichen, Zahlen über Linienkästen). Sätze nur aus dem Booklet und aus Angelinas Beiträgen; was nur als Blindtext im Booklet
steht (Beschreibung der zwei Premium-Services), bleibt weg.   python3 bau.py   → ../index.html und alle Unterseiten"""
import html, os, re, sys
from PIL import Image

H = os.path.dirname(os.path.abspath(__file__))
W = os.path.dirname(H)
sys.path.insert(0, os.path.join(W, '..', 'marke', '_bau'))
import bau as MB  # noqa: E402

e = html.escape
def SYM_FUER(h):
    """Nur die Zeichen, die die Seite wirklich zeigt (hält jede Seite leicht)."""
    n = sorted(set(re.findall(r'<use href="#(\w+)"', h)))
    return ''.join('<symbol id="%s" viewBox="%s">%s</symbol>' % (k, MB.Z[k]['vb'], MB.Z[k]['g']) for k in n if k in MB.Z)
MAIL = 'Strelowangelina@gmx.de'
KAFFEE = 'https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee'
INSTA = 'https://www.instagram.com/by.angelina.strelow/'


def sv(n, kl='', label=''): return MB.sv(n, kl, label)
def kw(t): return '<span class="kw">%s</span>' % e(t)
def kap(t): return '<p class="kw kap">%s</p>' % e(t)
def T(t): return re.sub(r'\{([^}]+)\}', r'<em class="sw">\1</em>', e(t))   # {Wort} = Schmuckschrift, ein Wort je Überschrift (Booklet Seite 29)
def kn(t, href, kl='', extra=''): return '<a class="kn %s" href="%s"%s>%s</a>' % (kl, href, extra, kw(t))
def RA(kl=''): return '<span class="ra %s" aria-hidden="true" data-r><i></i><i></i></span>' % kl


def img(b, alt, lage='50% 50%', erst=False):
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    a = ' loading="eager" decoding="sync" fetchpriority="high"' if erst else ' loading="lazy" decoding="async"'
    m = os.path.join(W, 'bilder', 'm', b)
    if erst and os.path.exists(m):
        a = ' srcset="bilder/m/%s 720w, bilder/%s %dw" sizes="(max-width:900px) 100vw, 50vw"' % (b, b, w) + a
    return '<img src="bilder/%s" alt="%s" width="%d" height="%d"%s style="object-position:%s">' % (b, e(alt), w, h, a, lage)


def vorladen(h):
    """Fotos des ersten Bildschirms am Handy schon im Kopf anfordern (langsame Leitung: sonst erscheint die Seite vor ihren Fotos)."""
    v = ''.join('<link rel="preload" as="image" href="bilder/m/%s" imagesrcset="%s" imagesizes="%s" fetchpriority="high" media="(max-width:900px)">\n' % (m.group(1), m.group(2), m.group(3))
                for m in list(re.finditer(r'<img src="bilder/([^"]+)"[^>]*? srcset="([^"]+)" sizes="([^"]+)" loading="eager"[^>]*fetchpriority="high"', h))[:1])
    return h.replace('</head>', v + '</head>', 1) if v else h


def bild(b, alt, lage='50% 50%', kl='', i=0):
    return '<figure class="bi %s" data-r="bild" style="--i:%d">%s</figure>' % (kl, i, img(b, alt, lage))


def pp(b, alt, farbe, lage='50% 50%', kl='', i=0, zeile=''):
    """Bild mit Farbrand (Booklet Seite 37): farbe = olive, berry oder blush."""
    return '<figure class="pp pp--%s" data-r style="--i:%d"><div class="bi %s" data-r="bild">%s</div>%s</figure>' % (farbe, i, kl, img(b, alt, lage), zeile)


NAV = [('ueber-mich.html', 'Über mich'), ('leistungen.html', 'Leistungen'), ('gebaerdensprache.html', 'Gebärdensprache'),
       ('partner.html', 'Partner'), ('referenzen.html', 'Referenzen')]


def LEISTE(hier=''):
    k = ''.join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == hier else '', kw(t)) for h, t in NAV)
    fen = ' data-anfrage aria-haspopup="dialog" aria-controls="anfrage-fenster"'
    return f'''<header class="lt" data-lt>
  <a class="lt__m" href="index.html" aria-label="Angelina Strelow, Startseite">{sv('fliege', 'lt__sg')}{sv('wortmarke', 'lt__w')}</a>
  <nav class="lt__k" id="menue" aria-label="Seite">{k}{kn('Abend anfragen', 'index.html#anfrage', 'lt__ka', fen)}</nav>
  {kn('Abend anfragen', 'index.html#anfrage', 'lt__a', fen)}
  <button class="lt__mk" type="button" data-menue-knopf aria-expanded="false" aria-controls="menue">{kw('Menü')}</button>
</header>'''


ANFRAGE_SATZ = 'Du planst einen Abend? Erzähl mir davon.'   # Angelina 19.12.2026
KENNENLERNEN = 'Lass uns kennenlernen'   # Angelina 19.12.2026, statt «Kennenlernen bei einem Kaffee»
# Angelina 19.12.2026: «Private Einladungen», Beispiele, keine abschliessende Auswahl (Weinprobe und Individuelle Anlässe aus ihrem Beispielbild)
ANLAESSE = ['Private Dinner', 'Geburtstagsfeiern', 'Feiern zu Hause', 'Jubiläen', 'Empfänge', 'Besondere Feierlichkeiten', 'Vernissagen', 'Trauerfeiern', 'Weinproben', 'Individuelle Anlässe']


def FORMULAR(kl):
    """Eine Quelle für den Abschnitt «Anfrage» und das Anfrage-Fenster der Leiste."""
    return f'''<form class="{kl}" action="mailto:{MAIL}" method="post" enctype="text/plain">
    <label>{kw('Anlass')}<select name="Anlass"><option value="" selected>Private Einladung wählen</option>{''.join('<option>%s</option>' % e(a) for a in ANLAESSE)}</select></label>
    <div class="af__2"><label>{kw('Datum')}<input name="Datum" type="date"></label><label>{kw('Gäste')}<input name="Gaeste" type="number" min="1" max="15" placeholder="bis 15"></label></div>
    <label>{kw('Ort')}<input name="Ort" placeholder="Köln"></label>
    <div class="af__2"><label>{kw('Name')}<input name="Name" autocomplete="name"></label><label>{kw('E-Mail')}<input name="Mail" type="email" autocomplete="email"></label></div>
    <label>{kw('Was möchtest du abgeben?')}<textarea name="Wunsch" rows="3" placeholder="Empfang, Wein, Service, den ganzen Ablauf"></textarea></label>
    <button class="kn" type="submit">{kw('Anfrage senden')}</button>
  </form>'''


def FENSTER():
    x = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3.5 3.5 12.5 12.5M12.5 3.5 3.5 12.5"/></svg>'
    return f'''<div class="afe" id="anfrage-fenster" role="dialog" aria-modal="true" aria-labelledby="afe-t" hidden>
  <div class="afe__grund" data-zu></div>
  <div class="afe__rahmen" data-zu><div class="afe__karte" tabindex="-1">
    <button class="afe__x" type="button" data-zu aria-label="Schliessen">{x}</button>
    <div class="afe__t"><span class="ra ra--zu" aria-hidden="true"><i></i><i></i></span>{sv('siegel', 'afe__sg')}{kap('Anfrage')}<h2 class="t2 afe__titel" id="afe-t">{T('Du darfst selbst {Gast} sein.')}</h2>
      <p class="lt2">{ANFRAGE_SATZ}</p></div>
    {FORMULAR('afe__f')}
  </div></div>
</div>'''


def FUSS():
    return f'''<footer class="fu"><div class="in">
  <span class="dl" aria-hidden="true"></span>
  <div data-r>{sv('ganz', 'fu__logo', 'Angelina Strelow · Exklusive Gastgeberin')}</div>
  <p class="fu__s" data-r>Ich freue mich auf dich.</p>
  <p class="fu__l" data-r style="--i:1"><a href="mailto:{MAIL}">{kw(MAIL)}</a><a href="{KAFFEE}">{kw(KENNENLERNEN)}</a><a href="{INSTA}">{kw('Instagram')}</a></p>
  <span class="dl dl--u" aria-hidden="true"></span>
</div><div class="fu__band"><div class="in fu__bi">
  <p class="fu__r">{''.join('<a href="%s">%s</a>' % (h, kw(t)) for h, t in NAV + [('impressum.html', 'Impressum'), ('datenschutz.html', 'Datenschutz')])}</p>
  {kw('© 2026 Angelina Strelow · Exklusive Gastgeberin · Köln')}
</div></div></footer>'''


def SEITE(titel, beschreibung, hier, inhalt, vor_leiste=''):
    v = lambda d: int(os.path.getmtime(os.path.join(W, d)))
    import heros
    HERO = heros.hero(sys.modules[__name__], hier)   # der von Robert gewählte Hero (18.12.2026) ersetzt Auftakt bzw. Seitenkopf
    if HERO:
        alt = re.compile(r'<section class="(?:at|sk)"[^>]*data-wahl="Hero">.*?</section>', re.S)
        assert len(alt.findall(vor_leiste + inhalt)) == 1, hier
        vor_leiste, inhalt = alt.sub(lambda m: HERO, vor_leiste), alt.sub(lambda m: HERO, inhalt)
    WAHL = ''
    WAHL_CSS = '<link rel="stylesheet" href="hero.css?v=%d">\n' % v('hero.css') if HERO else ''
    WAHL_JS = ''
    SYM = SYM_FUER(vor_leiste + LEISTE(hier) + inhalt + FUSS() + FENSTER() + WAHL)
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(titel)}</title>
<meta name="description" content="{e(beschreibung)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#48202d">
<link rel="icon" href="../marke/zeichen/icon.svg" type="image/svg+xml">
<link rel="preload" href="schriften/TenorSans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schriften/Raleway-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="schriften/LuxuriousScript.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="stil.css?v={v('stil.css')}">
<link rel="stylesheet" href="auswahl.css?v={v('auswahl.css')}">
{WAHL_CSS}<script>document.documentElement.classList.add('js','wartet');setTimeout(function(){{var h=document.documentElement;h.classList.remove('wartet');if(!window.__bewegung)h.classList.remove('js')}},2600)</script>
</head>
<body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>{SYM}</defs></svg>
{vor_leiste}
{LEISTE(hier)}
<main id="oben">
{inhalt}
</main>
{FUSS()}
{FENSTER()}
{WAHL}
{WAHL_JS}<script src="bewegung.js?v={v('bewegung.js')}"></script>
<script src="auswahl.js?v={v('auswahl.js')}"></script>
<script src="anfrage-fenster.js?v={v('anfrage-fenster.js')}"></script>
<script src="besuch.js" defer></script>
</body>
</html>
'''


ABLAUF = [('Das Erstgespräch', 'Wir schauen gemeinsam, wie ich dich bei deinem Abend unterstützen kann.'),
          ('Stilvoller Empfang', 'Deine Gäste kommen an, ich empfange sie mit dir.'),
          ('Du genießt den Moment', 'Du sitzt mit deinen Gästen am Tisch und führst deine Gespräche.'),
          ('Begleitung', 'Im Hintergrund halte ich die Abläufe zusammen, vorausschauend und diskret.'),
          ('Was bleibt', 'Ein Abend voller Zeit für das, was wirklich zählt.')]

# Booklet Seite 47, Wortlaut
ANGEBOT = ['Du möchtest deinen besonderen Anlass zu einem unvergesslichen Erlebnis machen — und das ganz entspannt in deinen eigenen vier Wänden? Als Gastgeberin mit Leidenschaft und Blick fürs Detail unterstütze ich dich dabei, genau diesen Abend wahr werden zu lassen: stilvoll, exklusiv und vollkommen stressfrei.',
           'Ob private Dinner, besondere Feiern oder persönliche Genussmomente — ich bin an deiner Seite und gestalte deinen Anlass mit Herz, Erfahrung und individueller Betreuung.']
DGS = ['Mit viel Feingefühl, Persönlichkeit und Liebe zum Detail begleite ich Sie durch Ihr Erlebnis. Als exklusive Gastgeberin stehe ich Ihnen zur Seite – aufmerksam, diskret und individuell.',
       'Besonders am Herzen liegt mir dabei echte Begegnung. Deshalb biete ich meinen Service auch in Deutscher Gebärdensprache (DGS) an – für Momente, in denen Verständigung selbstverständlich sein darf.']
DGS_SCHMUCK = 'Feingefühl & Wertschätzung'


# Qualifikationen, Angelina 19.12.2026 (Wortlaut, ihre Reihenfolge; WSET nach ihrem Zertifikat vom 24.05.2023)
BELEGE = [('Professionelles Eventmanagement', 'Special Edition Wein-Events · Deutsches Weininstitut'), ('Gastronomie\u00adbetriebswirtin (IST)', 'IST-Studieninstitut · DEHOGA'),
          ('Seit 2009', 'in der gehobenen Gastronomie tätig'), ('Assistant Sommelier', 'WSET Level 2 Award in Wines'), ('Deutsche Gebärdensprache', 'DGS-Level 3')]


def band(satz, zeile, b, alt, lage='50% 50%', pos='l'):
    """Ein Satz von Angelina (19.12.2026) als Fenster: ihr Foto im Breitformat, offener Doppelrahmen (Booklet), Satz im Bild.
    Am Handy das Foto im Hochformat (bilder/m/<name>-h.jpg), der Satz unten. pos: l = links, m = Mitte."""
    w, h = Image.open(os.path.join(W, 'bilder', b)).size
    n = b.rsplit('.', 1)[0]
    z = '<span class="fe2__z">%s</span>' % e(zeile) if zeile else ''
    return f'''<section class="ab fe2" aria-label="{e(satz)}"><div class="in">
  <figure class="fe2__f fe2--{pos}">
    <picture><source media="(max-width:700px)" srcset="bilder/m/{n}-h.jpg"><img src="bilder/{b}" srcset="bilder/m/{b} 900w, bilder/{b} {w}w" sizes="(max-width:1300px) 100vw, 1240px" alt="{e(alt)}" width="{w}" height="{h}" loading="lazy" decoding="async" style="object-position:{lage}"></picture>
    <span class="ra ra--2" aria-hidden="true"><i></i><i></i></span>
    <figcaption class="fe2__t" data-r><p>{e(satz)}</p>{z}{sv('siegel', 'fe2__sg', '')}</figcaption>
  </figure>
</div></section>'''


def schluss(titel, satz, farbe='olive'):
    return f'''<section class="ab {farbe} sb" id="anfrage-kurz">{sv('siegel', 'wz')}<div class="in" data-r>
  {kap('Dein Abend')}<h2 class="t2">{T(titel)}</h2><p class="lt2">{e(satz)}</p>
  <div class="knr knr--mitte">{kn('Abend anfragen', 'index.html#anfrage', 'kn--voll', ' data-anfrage aria-haspopup="dialog" aria-controls="anfrage-fenster"')}{kn(KENNENLERNEN, KAFFEE)}</div>
</div></section>'''


def seite():
    auftakt = f'''<section class="at" aria-label="Auftakt" data-wahl="Hero">
  <div class="at__b">{img('kerzen.jpg', 'Kerzen auf der Tafel', '50% 55%', True)}{img('festtafel.jpg', 'Festlich gedeckte Tafel mit Kerzen', '50% 45%', True)}{img('tafel-rotwein.jpg', 'Gedeckte Tafel mit Rotwein und Kerze', '50% 50%', True)}</div>
  <div class="at__v"></div>
  <span class="ra ra--2" aria-hidden="true"><i></i><i></i></span>
  <h1 class="at__m">{sv('ganz', 'at__logo', 'Angelina Strelow · Exklusive Gastgeberin')}</h1>
</section>'''

    def karte(b, alt, lage, name, i):
        return f'''<article class="ak" data-r style="--i:{i}">
      <figure class="bi ak__b">{img(b, alt, lage)}<div class="ak__p"><h3 class="t3">{e(name)}</h3>{kn('mehr erfahren', 'leistungen.html')}</div></figure>
      {kn('zum Service in Deutscher Gebärdensprache', 'gebaerdensprache.html', 'kn--breit')}
    </article>'''
    angebot = f'''<section class="ab" id="angebot"><div class="in">
  <div class="ko2"><div data-r><p class="ze">Private Gastgeberkultur, neu gedacht.</p>{kap('Dein Event. Exklusiver Service.')}<h2 class="t2">Finde dein passendes Angebot</h2></div>
    <div data-r style="--i:1">{''.join('<p class="lt2">%s</p>' % e(p) for p in ANGEBOT)}</div></div>
  <div class="an2">
    {karte('raum.jpg', 'Angelina zwischen gedeckter Tafel und Fenster', '50% 22%', 'Premium Service Maison', 0)}
    {karte('tafel-kerzen.jpg', 'Gedeckte Tafel mit Kerzen und Gläsern', '50% 40%', 'Premium Service Digital', 1)}
  </div>
</div></section>'''

    kennst = f'''<section class="ab berry" id="kennst"><div class="in"><div class="kd">
  {RA()}
  <div class="kd__t" data-r><h2 class="t2">{T('Du möchtest Gäste einladen, aber deinen eigenen {Abend} auch genießen?')}</h2></div>
  <figure class="bi kd__b sw-b" data-r="b">{img('einschenken.jpg', 'Einschenken mit weißem Handschuh', '45% 40%')}</figure>
  <div class="kd__x" data-r style="--i:2"><p class="kd__d">Dann bist du hier genau richtig.</p>
    <p>Als exklusive Gastgeberin ermögliche ich es dir, bei deinen Gästen zu sein, statt im Ablauf, indem ich dich individuell und nach deinen Wünschen in deiner Gastgeberrolle unterstütze und die Aufgaben übernehme, die dich davon abhalten, deinen Abend mit deinen Gästen bewusst zu erleben und gemeinsam zu genießen.</p>
    <p>So hast du mehr Zeit für das, was wirklich zählt: Zeit mit deinen Lieblingsmenschen. Denn Zeit ist das Wertvollste, was wir haben.</p>
    <div class="knr">{kn('Leistungen', 'leistungen.html')}</div></div>
</div></div></section>'''

    momente = [('hintergrund.jpg', 'Angelina öffnet eine Flasche beim Empfang', '45% 35%', 'olive', 'Der Empfang', 'Sektempfang. Deine Gäste kommen an.'),
               ('p150.jpg', 'Die gedeckte Tafel', '50% 50%', 'berry', 'Die Tafel', 'Flying Buffet, dann die Sitzordnung als Memory-Spiel.'),
               ('p136.jpg', 'Angelina schenkt am Tisch nach', '50% 35%', 'blush', 'Der Wein', 'Begleitet von abgestimmten Weinen.')]
    abend = f'''<section class="ab" id="abend"><div class="in">
  <div class="ko2"><div data-r>{kap('Abendessen im Freundeskreis sind zurück.')}<h2 class="t2">{T('Dein Abend. Mein {Service}.')}</h2></div>
    <div data-r style="--i:1"><p class="lt2">Vom Sektempfang über ein Flying Buffet bis zum Drei-Gänge-Menü von dir selbst zubereitet oder vom Caterer deiner Wahl, begleitet von passenden Weinen und meiner Gastgeberunterstützung.</p>
    <p class="lt2">Du genießt den Abend mit deinen Gästen – ganz ohne Stress in den eigenen vier Wänden.</p></div></div>
  <div class="p3">{''.join(pp(b, alt, f, lage, '', i, '<figcaption><b>%s</b><span>%s</span></figcaption>' % (e(n), e(s))) for i, (b, alt, lage, f, n, s) in enumerate(momente))}</div>
  <div class="knr knr--mitte">{kn('Referenzen', 'referenzen.html')}{kn('Deinen Abend anfragen', '#anfrage')}</div>
</div></section>'''

    # Angelinas Sätze (19.12.2026), als Band zwischen den Abschnitten
    band_ruecken = band('Du bleibst gastgebend. Ich halte dir den Rücken frei.', '', 'fe-gaeste.jpg', 'Angelina schenkt einer Gästin am Tisch ein', '50% 50%', 'l')
    band_tisch = band('Der Tisch ist gedeckt.', 'Gemeinsam essen, lachen, gute Gespräche führen und den Abend genießen.', 'fe-tafel.jpg', 'Gedeckte Tafel mit Servietten, Gläsern, Karaffe und Kerze', '50% 50%', 'm')

    # Booklet Seite 33, Wortlaut
    olive = f'''<section class="zo olive" aria-label="Genuss und Exklusivität"><div class="in">
  <p data-r>Gönn dir einen Moment voller <b>Genuss &amp; Exklusivität</b> – ein Erlebnis, das alle Sinne berührt.</p>
  {sv('sekundaer', 'zo__w', 'Angelina Strelow · Exklusive Gastgeberin')}
</div></section>'''

    ablauf = f'''<section class="ab" id="ablauf">{sv('siegel', 'wz')}<div class="in">
  <header class="ko ko--mitte" data-r>{kap('Fünf Schritte')}<h2 class="t2">{T('Bis zu deinem {Abend}.')}</h2></header>
  <ol class="sc sc--5">{''.join('<li data-r style="--i:%d"><span class="sc__n">%02d</span><div class="sc__k"><b>%s</b><span>%s</span></div></li>' % (i, i + 1, e(a), e(b)) for i, (a, b) in enumerate(ABLAUF))}</ol>
  <div class="knr knr--mitte">{kn('Erstgespräch vereinbaren', KAFFEE)}{kn('Gastgeber\u00adunterstützung anfragen', '#anfrage')}</div>
</div></section>'''

    dgs = f'''<section class="ab hell" id="gebaerdensprache">{sv('siegel', 'wz')}<div class="in"><div class="dg">
  <div class="dg__b" data-r><figure class="bi">{img('handschuh.jpg', 'Weisse Handschuhe, eine Flasche', '50% 45%')}</figure>{sv('dgs', 'dg__z', 'Zwei Hände, das Zeichen für die Deutsche Gebärdensprache')}</div>
  <div class="dg__k" data-r style="--i:1"><span class="ra ra--zu" aria-hidden="true"><i></i><i></i></span>
    <h2 class="t2">Deutsche Gebärdensprache</h2>
    <div style="margin-top:clamp(20px,2vw,30px)">{''.join('<p class="lt2">%s</p>' % e(p) for p in DGS)}</div>
    <span class="hz">{e(DGS_SCHMUCK)}</span>
    <div class="knr">{kn('mehr erfahren', 'gebaerdensprache.html')}</div></div>
</div></div></section>'''

    # Booklet Seite 39 und 40: halb Bild, halb Blush mit Siegel; Satz und Schmuckzeile im Wortlaut
    angelina = f'''<section class="hf blush" id="angelina">
  <figure class="bi hf__b" data-r="bild">{img('rotwein.jpg', 'Angelina mit einem Glas Rotwein', '50% 20%')}</figure>
  <div class="hf__t">{sv('siegel', 'hf__sg')}<div data-r>{kap('Seit 2009 in der gehobenen Gastronomie')}<h2 class="t2">{T('Kulinarik, {Wein}, exklusiver Service.')}</h2>
    <p class="lt2" style="margin-top:clamp(20px,2vw,30px)">Ich bin Angelina, deine persönliche Gastgeberin. Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben.</p>
    <p class="lt2">Als exklusive Gastgeberin sorge ich dafür, dass du dich ganz auf das Zusammensein mit deinen Liebsten konzentrieren kannst.</p>
    <span class="hz">Es ist dein Event - genieße es.</span>
    <div class="knr">{kn('Über mich', 'ueber-mich.html')}</div></div></div>
</section>'''

    # Booklet Seite 30: drei Spalten zwischen Doppellinien
    belege = BELEGE
    drei = f'''<section class="d3" aria-label="Ausbildung"><div class="in"><span class="dl" aria-hidden="true"></span>
  <div class="d3__g d3__g--5">{''.join('<div data-r style="--i:%d"><b>%s</b>%s</div>' % (i, e(a), kw(b)) for i, (a, b) in enumerate(belege))}</div>
  <span class="dl dl--u" aria-hidden="true"></span></div></section>'''

    # Booklet Seite 32: Bildtafel mit versetztem Rahmen auf Berry
    stimme = f'''<section class="ab berry" id="stimme"><div class="in"><div class="bt">
  <span class="ra ra--zu" aria-hidden="true" data-r><i></i><i></i></span>
  <div class="bt__p"><figure class="bi">{img('kerze.jpg', 'Angelina zündet die Kerzen auf der Tafel an', '50% 40%')}</figure>
    <div class="bt__x" data-r>{sv('siegel', 'bt__sg')}<blockquote class="bt__q">«Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit.»</blockquote>
      {kw('Gastgeber nach ihrem Abend · Mai 2026')}{kn('Referenzen', 'referenzen.html')}</div></div>
</div></div></section>'''

    anfrage = f'''<section class="ab" id="anfrage"><div class="in af__in">
  <div class="af__t" data-r>{kap('Anfrage')}<h2 class="t2">{T('Du darfst selbst {Gast} sein.')}</h2>
    <p class="lt2">{ANFRAGE_SATZ}</p>
    <div class="knr">{kn(KENNENLERNEN, KAFFEE)}</div>
    <dl class="af__kt"><div><dt>{kw('E-Mail')}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div><div><dt>{kw('Instagram')}</dt><dd><a href="{INSTA}" target="_blank" rel="noopener">@{INSTA.rstrip('/').split('/')[-1]}</a></dd></div><div><dt>{kw('Ort')}</dt><dd>Köln</dd></div></dl></div>
  <div data-r style="--i:1">{FORMULAR('af__f')}</div>
</div></section>'''

    inhalt = '\n'.join([angebot, kennst, band_ruecken, abend, olive, ablauf, dgs, angelina, drei, stimme, band_tisch, anfrage])
    return SEITE('Angelina Strelow · Exklusive Gastgeberin · Köln',
                 'Private Gastgeberunterstützung für besondere Anlässe in deinen eigenen vier Wänden, in Köln und Umgebung. Auch in Deutscher Gebärdensprache.',
                 'index.html', inhalt, auftakt)


if __name__ == '__main__':
    open(os.path.join(W, 'index.html'), 'w').write(vorladen(seite()))
    import unterseiten
    unterseiten.alle(sys.modules[__name__])
    print('fertig')
