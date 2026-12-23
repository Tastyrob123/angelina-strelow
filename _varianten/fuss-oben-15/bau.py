#!/usr/bin/env python3
"""Angelina Strelow · Fuss · oben etwas dazu · 15 Fassungen (05.11.2026, Robert: «beim Footer irgendwie noch was oben sein.
Jetzt kein dieses Band oder so, sondern irgendwas anderes noch»).
Der eingebaute Fuss bleibt wie er ist, jede Fassung setzt nur oben etwas davor. Alles in der Sprache der Seite: Siegel, Kapitelzeile,
Della Respira, Fotos mit runden Ecken und Schatten, helle Karte, Knöpfe, Tapete. Texte nur aus der Seite (belegt), nichts erfunden.
00 = heute. Wechsel mit ← →, man landet am Fuss.
python3 bau.py → 00.html … 15.html · http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fuss-oben-15/00.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "index.html").read_text()
FU = re.search(r'<footer class="fu tap-h">.*?</footer>', I, re.S)
assert FU
SG = re.search(r'<svg class="fu__sg".*?</svg>', FU.group(0), re.S).group(0)
P = "../../"
Q = P + "../_quelle/extern/ig/alle/"
IG = "https://www.instagram.com/by.angelina.strelow/"
MAIL = "mailto:Strelowangelina@gmx.de"
CAL = "https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee"
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'


def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/').replace('url(../marke/', f'url({P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s


def e(t): return html.escape(t, quote=False)
def kw(t): return f'<span class="kw">{e(t)}</span>'
def kap(t, kl=""): return f'<p class="kap {kl}">{kw(t)}</p>'
def sg(kl): return SG.replace('class="fu__sg"', f'class="{kl}"')
def kn(t, href, kl=""): return f'<a class="kn {kl}" href="{href}"><span>{kw(t)}</span><i>{PF}</i></a>'
def img(src, alt, lage="50% 50%"): return f'<img src="{src}" alt="{e(alt)}" loading="eager" decoding="async" style="object-position:{lage}">'
def bild(src, alt, lage="50% 50%", kl="", zeile=""):
    z = f'<figcaption>{kw(zeile)}</figcaption>' if zeile else ""
    return f'<figure class="bi {kl}">{img(src, alt, lage)}{z}</figure>'
def titel(a, b, kl="t2"): return f'<h2 class="{kl}" data-titel><span class="z"><span>{e(a)}</span></span><span class="z"><span><em>{e(b)}</em></span></span></h2>'


B = P + "bilder/"
FLASCHE = (B + "flasche.jpg", "Angelina mit einer Flasche Sekt", "50% 25%")
TAFEL = (B + "tafel.jpg", "Gedeckte Tafel mit Tannengrün", "50% 55%")
SW = (B + "p89.jpg", "Angelina auf einem Stuhl, Schwarzweiss", "60% 60%")
KIRCHE = (Q + "3867229787563665250.jpg", "Angelina lächelt im Kirchenraum", "50% 30%")
ROT = (Q + "3676656103866101921.jpg", "Angelina mit einem Glas Rotwein", "50% 35%")
GLAS = (Q + "3636142867505021332.jpg", "Glas und Blätter im Licht", "50% 50%")
BESTECK = (Q + "3625938603595872762.jpg", "Besteck und Serviette", "50% 50%")
BLUETE = (Q + "3628891557793728743.jpg", "Weisse Blüten", "50% 50%")
GLAESER = (Q + "3963096118403398326.jpg", "Weingläser", "50% 50%")
GRUEN = (Q + "3698274572742205778.jpg", "Tafel mit Kerzen", "50% 50%")
SERVIERT = (Q + "3794083591249133025_3794083556335683357.jpg", "Ein Teller wird serviert", "50% 50%")

# Belegte Sätze von der Seite (Meta-Beschreibung, Angelinas Satz im Abschnitt «Über mich», Titel)
S_EINLADEN = ("Du lädst ein.", "Ich begleite den Abend.")
S_LIEBE = "Ich liebe, was ich tue, und freue mich darauf, besondere Momente mit Professionalität, Herzlichkeit und Liebe zum Detail mitzugestalten."
S_DEIN = ("Dein Abend.", "Mein Service.")

GEMEIN = """
.Fo{position:relative;z-index:2;max-width:var(--max);margin:0 auto;padding:clamp(80px,8vw,120px) var(--rand) 0;text-align:center}
.Fo + .fu__in{padding-top:clamp(56px,5vw,80px)}
.Fo .t2{margin-left:auto;margin-right:auto}
.Fo__lin{display:block;width:min(420px,60%);height:1px;margin:clamp(44px,4vw,64px) auto 0;background:var(--linie-h)}
"""

V = []
def fassung(name, oben, css=""):
    V.append((name, oben, css))


# 01 Grosser Satz, fein darunter eine Linie
fassung("Grosser Satz «Du lädst ein. Ich begleite den Abend.»",
        f'<div class="Fo">{kap("Köln und Umgebung")}{titel(*S_EINLADEN)}<span class="Fo__lin"></span></div>')

# 02 Drei Fotos in einer Reihe
fassung("Drei Fotos in einer Reihe",
        f'<div class="Fo"><div class="Fo3" data-gruppe>{bild(*FLASCHE)}{bild(*TAFEL)}{bild(*SW)}</div><span class="Fo__lin"></span></div>',
        ".Fo3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,1.6vw,26px)}.Fo3 .bi{aspect-ratio:4/5}"
        "@media(max-width:700px){.Fo3{grid-template-columns:1fr 1fr}.Fo3 .bi:last-child{display:none}}")

# 03 Porträt im Oval wie das Siegel, darunter Angelinas Satz
fassung("Porträt im Oval, darunter ihr Satz",
        f'<div class="Fo"><div data-gruppe><figure class="Fov">{img(*FLASCHE)}</figure></div><p class="Fov__s" data-t>«{e(S_LIEBE)}»</p>'
        f'<p class="Fov__n">{kw("Angelina Strelow")}</p><span class="Fo__lin"></span></div>',
        ".Fov{width:clamp(180px,16vw,240px);aspect-ratio:691/956;margin:0 auto;border-radius:50%;overflow:hidden;box-shadow:var(--schatten);outline:1px solid var(--berry);outline-offset:8px}"
        ".Fov img{width:100%;height:100%;object-fit:cover}"
        ".Fov__s{max-width:34ch;margin:clamp(34px,3vw,46px) auto 0;font-family:var(--serif);font-size:clamp(1.3rem,1.9vw,1.9rem);line-height:1.35}"
        ".Fov__n{margin-top:18px;color:var(--berry)}")

# 04 Bild | Satz | Bild
fassung("Bild, Satz, Bild",
        f'<div class="Fo"><div class="Fbs" data-gruppe>{bild(*SERVIERT)}<div>{kap("Seit 2009 in der gehobenen Gastronomie")}{titel(*S_DEIN)}</div>{bild(*GLAS)}</div><span class="Fo__lin"></span></div>',
        ".Fbs{display:grid;grid-template-columns:1fr 1.5fr 1fr;gap:clamp(20px,3vw,50px);align-items:center}.Fbs .bi{aspect-ratio:4/5}"
        "@media(max-width:800px){.Fbs{grid-template-columns:1fr 1fr}.Fbs>div{grid-column:1/-1;order:-1}}")

# 05 Drei helle Karten, ragen in die Anfrage hinein
fassung("Drei Karten, ragen in die Anfrage hinein",
        f'<div class="Fo Fo--hoch"><div class="Fk3" data-gruppe>'
        f'<a class="Fk3__k" href="{MAIL}">{kap("Schreiben")}<b>Strelowangelina@gmx.de</b></a>'
        f'<a class="Fk3__k" href="{CAL}">{kap("Kennenlernen")}<b>Bei einem virtuellen Kaffee</b></a>'
        f'<a class="Fk3__k" href="{IG}">{kap("Folgen")}<b>Instagram</b></a></div></div>',
        ".Fo--hoch{padding-top:0;margin-top:calc(-1*clamp(60px,6vw,90px))}"
        ".Fk3{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,1.6vw,26px)}"
        ".Fk3__k{display:block;padding:clamp(28px,3vw,44px) 20px;border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten);transition:transform .5s var(--e1)}"
        ".Fk3__k:hover{transform:translateY(-4px)}.Fk3__k b{display:block;margin-top:12px;font-family:var(--serif);font-weight:400;font-size:clamp(1.15rem,1.5vw,1.5rem)}"
        "@media(max-width:800px){.Fk3{grid-template-columns:1fr}}")

# 06 Ein breites Foto, ragt in die Anfrage hinein
fassung("Breites Foto, ragt in die Anfrage hinein",
        f'<div class="Fo Fo--hoch">{bild(*GRUEN, kl="Fbr")}</div>',
        ".Fo--hoch{padding-top:0;margin-top:calc(-1*clamp(90px,9vw,150px))}.Fbr{aspect-ratio:16/7}"
        "@media(max-width:700px){.Fbr{aspect-ratio:4/3}}")

# 07 Unterschrift
fassung("Ihre Zeile mit Unterschrift «Angelina»",
        f'<div class="Fo"><p class="Fu7" data-t>«Ich liebe, was ich tue.»</p><p class="Fu7__n">Angelina</p><span class="Fo__lin"></span></div>',
        ".Fu7{font-family:var(--serif);font-size:clamp(2rem,3.6vw,3.6rem);line-height:1.1}"
        ".Fu7__n{margin-top:14px;font-family:var(--serif);font-style:italic;font-size:clamp(2.4rem,4.4vw,4.4rem);line-height:1;color:var(--berry);transform:rotate(-4deg)}")

# 08 Instagram-Reihe
fassung("Fünf Fotos von Instagram",
        f'<div class="Fo">{kap("Auf Instagram · by.angelina.strelow")}<a class="Fig" href="{IG}" data-gruppe>'
        + "".join(bild(*x) for x in (GRUEN, GLAS, BESTECK, BLUETE, GLAESER)) + '</a><span class="Fo__lin"></span></div>',
        ".Fig{display:grid;grid-template-columns:repeat(5,1fr);gap:clamp(10px,1.2vw,18px);margin-top:26px}.Fig .bi{aspect-ratio:1;transition:transform .5s var(--e1)}"
        ".Fig .bi:hover{transform:translateY(-4px)}@media(max-width:700px){.Fig{grid-template-columns:repeat(3,1fr)}.Fig .bi:nth-child(n+4){display:none}}")

# 09 Zwei Knöpfe unter einem Satz
fassung("Satz mit zwei Knöpfen",
        f'<div class="Fo">{titel(*S_DEIN)}<div class="knr knr--mitte">{kn("Abend anfragen", "#anfrage")}{kn("Kennenlernen bei einem Kaffee", CAL)}</div><span class="Fo__lin"></span></div>',
        ".Fo .knr{justify-content:center}")

# 10 Rundes Porträt links, Satz rechts
fassung("Porträt links, Satz rechts",
        f'<div class="Fo"><div class="Fpl" data-gruppe>{bild(*FLASCHE, kl="Fpl__b")}<div class="Fpl__t">{kap("Deine persönliche Gastgeberin")}'
        f'<p class="Fpl__s">«{e(S_LIEBE)}»</p></div></div><span class="Fo__lin"></span></div>',
        ".Fpl{display:grid;grid-template-columns:auto 1fr;gap:clamp(28px,4vw,70px);align-items:center;max-width:1000px;margin:0 auto;text-align:left}"
        ".Fpl__b{width:clamp(160px,15vw,220px);aspect-ratio:1;border-radius:50%}"
        ".Fpl__s{margin-top:14px;font-family:var(--serif);font-size:clamp(1.3rem,2vw,2rem);line-height:1.3}"
        "@media(max-width:700px){.Fpl{grid-template-columns:1fr;text-align:center}.Fpl__b{margin:0 auto}}")

# 11 Zwei Fotos mit Bildzeilen
fassung("Zwei Fotos mit Bildzeilen",
        f'<div class="Fo"><div class="F2b" data-gruppe>{bild(*SERVIERT, zeile="Der Teller")}{bild(*TAFEL, zeile="Die Tafel")}</div><span class="Fo__lin"></span></div>',
        ".F2b{display:grid;grid-template-columns:1fr 1fr;gap:clamp(14px,1.6vw,26px);max-width:1100px;margin:0 auto}.F2b .bi{aspect-ratio:16/11}")

# 12 Kapitelkopf mit Siegel, wie oben auf der Seite
fassung("Kapitelkopf mit Siegel",
        f'<div class="Fo">{sg("Fko__sg")}{kap("Köln · Bergisch Gladbach · Düsseldorf")}{titel(*S_EINLADEN)}<span class="Fo__lin"></span></div>',
        ".Fko__sg{width:46px;height:auto;color:var(--berry);margin:0 auto 18px;display:block}")

# 13 Helle Karte mit Foto daneben
fassung("Helle Karte mit Foto",
        f'<div class="Fo"><div class="Fkf" data-gruppe>{bild(*FLASCHE, kl="Fkf__b")}<div class="Fkf__k">{kap("Anfrage")}'
        f'<p class="Fkf__s">{e(S_EINLADEN[0])} <em>{e(S_EINLADEN[1])}</em></p><div class="knr">{kn("Abend anfragen", "#anfrage")}</div></div></div></div>',
        ".Fkf{display:grid;grid-template-columns:1fr 1.3fr;gap:0;max-width:1100px;margin:0 auto;border-radius:var(--r);overflow:hidden;box-shadow:var(--schatten);background:var(--creme);text-align:left}"
        ".Fkf__b{border-radius:0;box-shadow:none;aspect-ratio:4/5}.Fkf__k{display:flex;flex-direction:column;justify-content:center;padding:clamp(30px,4vw,70px)}"
        ".Fkf__s{margin-top:14px;font-family:var(--serif);font-size:clamp(1.8rem,3vw,3rem);line-height:1.1}.Fkf__s em{display:block;color:var(--berry)}"
        "@media(max-width:700px){.Fkf{grid-template-columns:1fr}.Fkf__b{aspect-ratio:16/10}}")

# 14 Drei Fotos gestaffelt um das Siegel
fassung("Drei Fotos gestaffelt",
        f'<div class="Fo"><div class="Fst" data-gruppe>{bild(*GLAESER, kl="Fst__a")}{bild(*FLASCHE, kl="Fst__b")}{bild(*BLUETE, kl="Fst__c")}</div><span class="Fo__lin"></span></div>',
        ".Fst{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:clamp(14px,1.6vw,26px);align-items:end;max-width:1100px;margin:0 auto}"
        ".Fst .bi{aspect-ratio:4/5}.Fst__a,.Fst__c{margin-bottom:clamp(30px,4vw,60px)}")

# 15 Satz links, Foto rechts, ragt in die Anfrage
fassung("Satz links, Foto ragt in die Anfrage",
        f'<div class="Fo Fo--hoch"><div class="Fsl" data-gruppe><div class="Fsl__t">{kap("Seit 2009 in der gehobenen Gastronomie")}{titel(*S_DEIN)}</div>{bild(*SW, kl="Fsl__b")}</div></div>',
        ".Fo--hoch{padding-top:0;margin-top:calc(-1*clamp(80px,8vw,130px))}.Fsl{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,4vw,70px);align-items:end;text-align:left}"
        ".Fsl__t{padding-bottom:10px}.Fsl .t2{margin-left:0}.Fsl__b{aspect-ratio:4/3}"
        "@media(max-width:700px){.Fsl{grid-template-columns:1fr}}")

NAMEN = [(0, "Heute")] + [(i + 1, v[0]) for i, v in enumerate(V)]
ST = time.strftime("%d%H%M")


def seite(nr, name, oben, css):
    fu = FU.group(0)
    if oben:
        fu = fu.replace('<footer class="fu tap-h">', f'<footer class="fu tap-h" style="display:flow-root">{oben}', 1)
    s = I[:FU.start()] + fu + I[FU.end():]
    s = umbiegen(s)
    s = s.replace("</head>", f'<link rel="stylesheet" href="varianten-nav.css?v={ST}"><style>{GEMEIN}{css}</style></head>', 1)
    s = s.replace("</body>", f'<p class="vschild"><b>{nr:02d} / {len(V):02d}</b><span>{html.escape(name)}</span><i>← →</i></p>'
                             f'<script>window.VARIANTEN={json.dumps(NAMEN, ensure_ascii=False)};window.VNR={nr};window.VORD=location.pathname.replace(/[^\\/]*$/,"");'
                             f'if(!sessionStorage.getItem("vnav-stelle")){{var a=document.getElementById("anfrage");sessionStorage.setItem("vnav-stelle",JSON.stringify({{id:"anfrage",off:a.offsetHeight-innerHeight*0.3}}))}}</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)


seite(0, "Heute", "", "")
for i, (name, oben, css) in enumerate(V):
    seite(i + 1, name, oben, css)
print("gebaut:", len(V) + 1)
