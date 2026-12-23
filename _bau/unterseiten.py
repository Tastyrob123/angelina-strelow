#!/usr/bin/env python3
"""Angelina Strelow · Unterseiten · 17.12.2026, Neubau nach ihrem Brandbooklet. Wird von bau.py aufgerufen (Helfer, Leiste, Fuss von dort).
Seiten nach der Navigation des Web-Entwurfs (Booklet Seite 46): Über mich · Leistungen · Gebärdensprache · Partner · Referenzen.
Alle Sätze aus dem Booklet oder aus Angelinas Beiträgen (Wortlaut, ohne Emojis, gekürzt nur mit «…»); was nicht belegt ist, steht nicht da
oder ist als offen markiert (Impressum, Datenschutz)."""
import html, os

e = html.escape


def seitenkopf(B, kap, titel, satz, bild, alt, farbe, lage='50% 35%', knoepfe='', zeichen=''):
    """Erster Bildschirm: Titel gross links auf Night, rechts das Foto im Farbrand (Booklet Seite 37)."""
    z = B.sv(zeichen, 'sk__sg', '') if zeichen else ''
    kl = 't1 t1--lang' if max(len(w) for w in titel.replace('{', '').replace('}', '').split()) > 12 else 't1'
    return f'''<section class="sk" aria-label="Seitenkopf" data-wahl="Hero">
  <div class="sk__t">{B.kap(kap)}<h1 class="{kl}">{B.T(titel)}</h1>{('<p class="lt2">%s</p>' % e(satz)) if satz else ''}{knoepfe}</div>
  <div class="sk__b sk__b--{farbe}"><figure class="bi{' sk__dunkel' if zeichen else ''}">{B.img(bild, alt, lage, True)}</figure>{z}</div>
</section>'''


def seite(B, titel, beschreibung, hier, inhalt):
    return B.SEITE(titel + ' · Angelina Strelow · Exklusive Gastgeberin · Köln', beschreibung, hier, inhalt)


# ---------------------------------------------------------------- Über mich
def ueber_mich(B):
    eigen = [('Ordnung', 'Ich mag keine Unordnung und schätze es, wenn alles seinen Platz hat. Das hilft mir, den Kopf frei zu behalten. Ich liebe Struktur in meinem Alltag, weil sie mir Klarheit und Balance gibt.'),
             ('Neugier', 'Neugier treibt mich an, ich liebe es, Neues zu lernen und neue Erfahrungen zu sammeln. Herausforderungen sehe ich als Chance, an denen ich wachsen kann.'),
             ('Kleine Momente', 'Ich liebe kleine Momente im Leben: ein Spaziergang in der Natur, ein Lachen mit Lieblingsmenschen oder einfach ein Glas Wein in toller Atmosphäre.')]
    inhalt = seitenkopf(B, 'Über mich', 'Ich bin Angelina, deine {Gastgeberin}.',
                        'Seit 2009 durfte ich in der gehobenen Gastronomie viele besondere Begegnungen erleben und wertvolle Erfahrungen sammeln. Kulinarik, Weinvielfalt, exklusiver Service.',
                        'studio-fenster.jpg', 'Angelina am Fenster, weißes Hemd mit Fliege', 'blush', '50% 25%')
    inhalt += f'''
<section class="ab"><div class="in z2">
  <div data-r>{B.kap('So hat alles angefangen')}<h2 class="t2">{B.T('Mein Traum ist echte {Gastfreundschaft}.')}</h2>
    <p class="lt2" style="margin-top:clamp(20px,2vw,30px)">Mein Traum ist es, meine Leidenschaft für echte Gastfreundschaft und mein Herz für echte Gastgeberkunst zu leben, Momente zu schaffen, in denen Menschen wirklich zusammenkommen.</p>
    <p class="lt2">Jeder Schritt, den ich gehe, bringt mich näher daran, diesen Moment auch für dich möglich zu machen: stressfrei, entspannt und voller Verbundenheit.</p></div>
  <div class="z2__b">{B.pp('p89.jpg', 'Angelina im Sessel, Schwarzweiß', 'olive', '60% 60%', 'sw-b', 0)}{B.pp('gang-sw.jpg', 'Angelina geht durch den Raum, Schwarzweiß', 'berry', '50% 40%', 'sw-b', 1)}</div>
</div></section>

<section class="ab berry" id="eigen">{B.sv('siegel', 'wz')}<div class="in">
  <header class="ko ko--mitte" data-r>{B.kap('Was mich ausmacht')}<h2 class="t2">{B.T('Ordnung, Neugier und kleine {Momente}.')}</h2></header>
  <ol class="sc sc--3">{''.join('<li data-r style="--i:%d"><span class="sc__n">%02d</span><div class="sc__k"><b>%s</b><span>«%s»</span></div></li>' % (i, i + 1, e(a), e(b)) for i, (a, b) in enumerate(eigen))}</ol>
</div></section>

<section class="ab hell" id="ausbildung"><div class="in z2">
  <div data-r>{B.kap('Ausbildung')}<h2 class="t2">{B.T('Gelernt, geprüft, {weitergebildet}.')}</h2>
    <p class="lt2" style="margin-top:clamp(20px,2vw,30px)">Seit 2009 in der gehobenen Gastronomie.</p>
    <ul class="anl" style="grid-template-columns:minmax(0,1fr)"><li>Professionelles Eventmanagement – Special Edition Wein-Events · Deutsches Weininstitut mit AdCoach · Dezember 2025</li><li>Gastronomiebetriebswirtin (IST) · IST-Studieninstitut mit DEHOGA · Januar 2025</li><li>Assistant Sommelier – WSET Level 2 Award in Wines · Mai 2023</li><li>Deutsche Gebärdensprache · DGS-Level 3</li></ul></div>
  <div class="ur">
    <div class="ur__s">{B.pp('diplom.jpg', 'Diplom Gastronomiebetriebswirtin (IST)', 'blush', '50% 30%', '', 0)}</div>
    <div class="ur__s">{B.pp('zertifikat.jpg', 'Zertifikat Professionelles Eventmanagement, Wein-Events', 'olive', '50% 30%', '', 1)}</div>
    <div class="ur__s">{B.pp('wset.jpg', 'Zertifikat WSET Level 2 Award in Wines', 'berry', '50% 30%', '', 2)}</div>
  </div>
</div></section>
{B.band('Das Handwerk', 'Entlastung · Zeit · Gastfreundschaft', 'fe-karaffe.jpg', 'Wein wird mit weißen Handschuhen aus der Karaffe eingeschenkt', '50% 50%', 'l')}
{B.schluss('Sei selbst Gast. Ich begleite den {Abend}.', 'Erlebe, wie dein Abend oder Anlass wirklich stressfrei sein kann. Du darfst einfach selbst Gast sein.', 'olive')}'''
    return seite(B, 'Über mich', 'Angelina Strelow, seit 2009 in der gehobenen Gastronomie, Gastronomiebetriebswirtin (IST), exklusive Gastgeberin in Köln.', 'ueber-mich.html', inhalt)


# ---------------------------------------------------------------- Leistungen
def leistungen(B):
    karten = [('empfang.jpg', 'Empfang deiner Gäste', 'Vom Sektempfang an.', '50% 45%', 'olive', ''),
              ('p152.jpg', 'Gästebetreuung', 'Deine Gäste sind bestens versorgt.', '50% 35%', 'berry', 'sw-b'),
              ('hintergrund.jpg', 'Koordination des Ablaufs', 'Im Hintergrund halte ich die Abläufe zusammen.', '45% 40%', 'blush', ''),
              ('tisch.jpg', 'Wein und Service am Tisch', 'Der Wein wird nachgeschenkt. Der nächste Gang kommt.', '50% 40%', 'olive', ''),
              ('kerze.jpg', 'Die Details im Hintergrund', 'Mit Liebe zum Detail.', '50% 40%', 'berry', '')]
    inhalt = seitenkopf(B, 'Leistungen', 'Ich halte dir den Rücken {frei}.',
                        'Als exklusive Gastgeberin begleite ich dich auf deinem privaten Event und übernehme genau die Bereiche der Gastgeberrolle, bei denen du Unterstützung möchtest.',
                        'service-handschuh.jpg', 'Mit weißem Handschuh wird der Teller serviert', 'olive', '50% 62%',
                        '<div class="knr">%s%s</div>' % (B.kn('Abend anfragen', 'index.html#anfrage', 'kn--voll', ' data-anfrage aria-haspopup="dialog" aria-controls="anfrage-fenster"'), B.kn('Angebot', 'index.html#angebot')))
    zeilen = ''.join(f'''<li class="zl__z" id="l{i + 1}">{B.pp(b, t, f, l, sw, i)}<div class="zl__t" data-r style="--i:{i}"><span class="zl__n">{i + 1:02d}</span><h3 class="t3">{e(t)}</h3><p>{e(s)}</p></div></li>'''
                     for i, (b, t, s, l, f, sw) in enumerate(karten))
    inhalt += f'''
<section class="ab" id="bereiche"><div class="in">
  <header class="ko ko--mitte" data-r>{B.kap('Die Gastgeberrolle')}<h2 class="t2">{B.T('Was ich für dich {übernehme}.')}</h2></header>
  <ol class="zl">{zeilen}</ol>
</div></section>

<section class="ab blush"><div class="in z2">
  <div data-r>{B.kap('Private Einladungen')}<h2 class="t2 t2--eng">{B.T('Für ganz unterschiedliche private {Anlässe}.')}</h2>
    <p class="lt2" style="margin-top:clamp(20px,2vw,30px)">Ich übernehme die Gastgeberrolle für individuelle private Einladungen und persönliche Anlässe, auch für solche, die hier nicht stehen. Begleitet habe ich schon ein Gänseessen im Dezember in den eigenen vier Wänden, eine Hochzeit und eine Ladeneröffnung.</p>
    <ul class="anl anl--k">{''.join('<li>%s</li>' % e(a) for a in B.ANLAESSE)}</ul></div>
  <div class="z2__b">{B.pp('p136.jpg', 'Angelina schenkt am Tisch ein', 'berry', '50% 40%', '', 0)}{B.pp('p150.jpg', 'Die gedeckte Tafel', 'olive', '50% 50%', '', 1)}</div>
</div></section>

<section class="ab berry"><div class="in"><div class="kd">
  {B.RA()}
  <div class="kd__t" data-r>{B.kap('Du bestimmst')}<h2 class="t2">{B.T('Du bleibst {Gastgeber}.')}</h2></div>
  <figure class="bi kd__b" data-r="b">{B.img('raum.jpg', 'Angelina zwischen Tafel und Fenster', '50% 25%')}</figure>
  <div class="kd__x" data-r style="--i:2"><p>Du bleibst Gastgeber und bestimmst, wie dein Abend gestaltet wird.</p>
    <p class="kd__d">Ich ergänze dich individuell nach deinen Wünschen und Bedürfnissen.</p>
    <div class="knr">{B.kn('Erstgespräch vereinbaren', B.KAFFEE)}</div></div>
</div></div></section>
{B.schluss('Genieße dein Event. Ich unterstütze dich beim {Gastgeben}.', 'Erzähl mir von deinem Abend. Im Erstgespräch schauen wir gemeinsam, was du abgeben möchtest.', 'olive')}'''
    return seite(B, 'Leistungen', 'Empfang, Gästebetreuung, Ablauf, Wein und Service: Angelina Strelow übernimmt die Teile der Gastgeberrolle, die du abgeben möchtest.', 'leistungen.html', inhalt)


# ---------------------------------------------------------------- Gebärdensprache
def gebaerdensprache(B):
    # Kopf-Satz und der Satz im Rahmen: Angelinas Beitrag vom 23.02.2025 (Wortlaut). Tafel darunter: Booklet Seite 47 (Wortlaut).
    inhalt = seitenkopf(B, 'Mein Service in DGS', 'Deutsche Gebärdensprache',
                        'Als exklusive Gastgeberin ist es mir wichtig, meinen Service auch für gehörlose und schwerhörige Menschen erlebbar zu machen.',
                        'p156.jpg', 'Sekt wird mit weißem Handschuh eingeschenkt', 'berry', '50% 40%',
                        '<div class="knr">%s</div>' % B.kn('Abend anfragen', 'index.html#anfrage', 'kn--voll', ' data-anfrage aria-haspopup="dialog" aria-controls="anfrage-fenster"'), 'dgs')
    inhalt += f'''
<section class="ab hell">{B.sv('siegel', 'wz')}<div class="in"><div class="dg">
  <div class="dg__b" data-r><figure class="bi">{B.img('handschuh.jpg', 'Weiße Handschuhe, eine Flasche', '50% 45%')}</figure>{B.sv('haende', 'dg__z', 'Zwei Hände')}</div>
  <div class="dg__k" data-r style="--i:1"><span class="ra ra--zu" aria-hidden="true"><i></i><i></i></span>
    <h2 class="t2">Echte Begegnung</h2>
    <div style="margin-top:clamp(20px,2vw,30px)">{''.join('<p class="lt2">%s</p>' % e(p) for p in B.DGS)}</div>
    <span class="hz">{e(B.DGS_SCHMUCK)}</span></div>
</div></div></section>

<section class="ab"><div class="in"><div class="gr">
  <span class="ra ra--zu" aria-hidden="true" data-r><i></i><i></i></span>
  {B.sv('dgs', 'gr__sg', 'Zeichen für Deutsche Gebärdensprache')}
  <p class="bt__q" data-r>«Deshalb lerne ich kontinuierlich DGS, um mich sicher und authentisch ausdrücken zu können und echte Verbindung zu schaffen.»</p>
  {B.kw('Angelina Strelow')}
  <div class="knr knr--mitte" style="margin-top:8px">{B.kn('Instagram', B.INSTA)}</div>
</div></div></section>
{B.schluss('Dein Abend. Mein {Service}.', B.ANFRAGE_SATZ, 'olive')}'''
    return seite(B, 'Deutsche Gebärdensprache', 'Angelina Strelow bietet ihren Service als exklusive Gastgeberin auch in Deutscher Gebärdensprache (DGS) an.', 'gebaerdensprache.html', inhalt)


# ---------------------------------------------------------------- Partner
def partner(B):
    # Angelinas Beitrag vom 17.11.2025 (Wortlaut).
    inhalt = seitenkopf(B, 'Partner', 'Partner für private {Events}.', '', 'tafel.jpg', 'Die lange gedeckte Tafel', 'olive', '50% 55%')
    inhalt += f'''
<section class="ab berry"><div class="in"><div class="pt">
  <span class="ra ra--zu" aria-hidden="true" data-r><i></i><i></i></span>
  <div class="pt__n" data-r>{B.kap('Musik')}<h2 class="t2">Frank Muschik</h2>{B.kw('MUSHÝK Veranstaltungen · Musiker und Veranstalter')}</div>
  <div data-r style="--i:1"><p class="lt2">Frank Muschik, Musiker und Veranstalter mit über 30 Jahren Bühnenerfahrung, macht jedes Event zu einem unvergesslichen Erlebnis. Ob Bands, Ensembles, DJs oder besondere Entertainment-Acts - er findet für jede Veranstaltung den perfekten, künstlerisch festlichen Rahmen.</p>
    <p class="lt2">«Ich freue mich sehr, ihn als Partner für private Events an meiner Seite zu wissen.»</p>
    <div class="knr">{B.kn('www.MUSHÝK.com', 'http://www.mushyk.com/')}</div></div>
</div></div></section>
{B.schluss('Dein Abend. Mein {Service}.', B.ANFRAGE_SATZ, 'olive')}'''
    return seite(B, 'Partner', 'Partner von Angelina Strelow für private Events: Frank Muschik, MUSHÝK Veranstaltungen.', 'partner.html', inhalt)


# ---------------------------------------------------------------- Referenzen
def referenzen(B):
    st = [('Hochzeit', 'Ohne dass wir überhaupt darum bitten {mussten}.', 'Angelina hat an unserem Hochzeitstag einen unglaublichen Job gemacht … Sie war stets aufmerksam, aber nie aufdringlich, immer zur richtigen Zeit am richtigen Ort und hat sich um alles gekümmert, ohne dass wir überhaupt darum bitten mussten.',
           'festtafel.jpg', 'Festtafel mit Kerzen', '50% 50%', 'blush', ''),
          ('Eröffnung', 'Mit Liebe zum Detail denkt sie einfach an {alles}.', 'Bei meiner damaligen Laden-Neueröffnung hat sie sich reibungslos um meine Gäste gekümmert … Mit Liebe zum Detail denkt sie einfach an alles.',
           'empfang.jpg', 'Sektempfang', '50% 40%', 'olive', ''),
          ('Privater Abend', 'Alles lief von {alleine}.', 'Fachlich kompetent, unterstützt unaufdringlich, natürliche Freundlichkeit, alles lief von alleine.',
           'handschuh.jpg', 'Flasche im weißen Handschuh', '50% 40%', 'berry', 'sw-b'),
          ('Event', 'Ich war selten so {entspannt} vor dem Event!', 'Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!',
           'gang.jpg', 'Angelina geht durch den Raum', '50% 40%', 'blush', 'sw-b'),
          ('Gast', 'Unfassbarer {Profi}.', 'Diese Frau hat mich beeindruckt, weil ich sehen und spüren konnte, wie sie ihre Vision, ihre Berufung echt verkörpert. Unfassbarer Profi.',
           'p152.jpg', 'Angelina mit Flasche am Tisch', '50% 35%', 'olive', 'sw-b')]
    inhalt = seitenkopf(B, 'Referenzen', 'Was Gastgeber über ihren Abend {sagen}.', 'Wörtlich aus Nachrichten, die Angelina nach ihren Einsätzen bekommen hat.',
                        'p140.jpg', 'Angelina bei den Gästen am Tisch', 'blush', '50% 35%')
    zeilen = ''.join(f'''<article class="rf__z">{B.pp(b, alt, f, lage, sw, 0)}<div data-r style="--i:1">{B.kap(a)}<h2 class="t2">{B.T(t)}</h2><p class="lt2 rf__q">«{e(z)}»</p></div></article>'''
                     for a, t, z, b, alt, lage, f, sw in st)
    stationen = ['Sektempfang', 'Flying Buffet', 'Sitzordnung mit Memory-Spiel', 'Dreigängemenü', 'Abgestimmte Weine']
    inhalt += f'''
<section class="ab" id="stimmen"><div class="in"><div class="rf">{zeilen}</div></div></section>

<section class="ab berry" id="abend">{B.sv('siegel', 'wz')}<div class="in">
  <header class="ko ko--mitte" data-r>{B.kap('Ein Abend · Dezember 2025')}<h2 class="t2">{B.T('Stell dir vor, du darfst einfach {Gast} sein.')}</h2>
    <p class="lt2">Klaus und Tanja haben mir ihr Vertrauen geschenkt, und ich durfte ihren Abend in ihren eigenen vier Wänden begleiten. Vom Sektempfang über ein Flying Buffet bis zur Sitzordnung mit Memory-Spiel. Das Dreigängemenü, liebevoll von Klaus selbst zubereitet, hatte das Gänseessen als zentrales Thema und wurde begleitet von abgestimmten Weinen.</p></header>
  <ol class="sc sc--5">{''.join('<li data-r style="--i:%d"><span class="sc__n">%02d</span><div class="sc__k"><b>%s</b></div></li>' % (i, i + 1, e(t)) for i, t in enumerate(stationen))}</ol>
</div></section>
{B.schluss('Dein Abend. Mein {Service}.', 'Lass mich auch deinen Abend begleiten, damit du präsent sein und jeden Moment genießen kannst.', 'olive')}'''
    return seite(B, 'Referenzen', 'Was Gastgeber nach ihrem Abend mit Angelina Strelow schreiben: Hochzeit, Eröffnung, private Abende.', 'referenzen.html', inhalt)


# ---------------------------------------------------------------- Rechtliches
def recht(B, titel, satz, punkte, datei):
    inhalt = f'''<section class="ab hell rt"><div class="in rt__in">
  {B.kap('Rechtliches')}<h1 class="t2">{e(titel)}</h1>
  <p class="lt2" style="margin-top:clamp(20px,2vw,30px)" data-r>{e(satz)}</p>
  <div class="rt__o" data-r><b>Offen</b><ul>{''.join('<li>%s</li>' % e(p) for p in punkte)}</ul></div>
  <dl class="rt__d" data-r style="--i:1"><div><dt>{B.kw('Name')}</dt><dd>Angelina Strelow</dd></div><div><dt>{B.kw('Tätigkeit')}</dt><dd>Exklusive Gastgeberin, private Gastgeberunterstützung</dd></div><div><dt>{B.kw('E-Mail')}</dt><dd><a href="mailto:{B.MAIL}">{B.MAIL}</a></dd></div><div><dt>{B.kw('Ort')}</dt><dd>Köln</dd></div></dl>
</div></section>'''
    return seite(B, titel, titel + ' · Angelina Strelow', datei, inhalt)


WEITER = '''<!doctype html>
<html lang="de"><head><meta charset="utf-8"><title>Referenzen · Angelina Strelow</title><meta name="robots" content="noindex">
<meta http-equiv="refresh" content="0; url=referenzen.html"><link rel="canonical" href="referenzen.html"></head>
<body><p><a href="referenzen.html">Referenzen</a></p></body></html>
'''


def alle(B):
    W = B.W
    seiten = {
        'ueber-mich.html': ueber_mich(B),
        'leistungen.html': leistungen(B),
        'gebaerdensprache.html': gebaerdensprache(B),
        'partner.html': partner(B),
        'referenzen.html': referenzen(B),
        'impressum.html': recht(B, 'Impressum', 'Angaben nach § 5 Digitale-Dienste-Gesetz. Die vollständigen Angaben liefert Angelina vor dem Online-Gehen.',
                                ['Ladungsfähige Anschrift', 'Telefonnummer', 'Umsatzsteuer-Identifikationsnummer, falls vorhanden', 'Verantwortlich für den Inhalt'], 'impressum.html'),
        'datenschutz.html': recht(B, 'Datenschutz', 'Die Datenschutzerklärung wird vor dem Online-Gehen mit Angelinas Angaben und dem Anbieter der Seite erstellt.',
                                  ['Verantwortliche Stelle mit Anschrift', 'Anbieter der Website (Hosting)', 'Umgang mit Anfragen per Formular und E-Mail', 'Eingebundene Dienste (Calendly, Instagram-Links)'], 'datenschutz.html'),
    }
    for n, h in seiten.items():
        open(os.path.join(W, n), 'w').write(B.vorladen(h))
    open(os.path.join(W, 'stimmen.html'), 'w').write(WEITER)   # alte Adresse der Stimmen führt auf «Referenzen»
