#!/usr/bin/env python3
"""Angelina Strelow · Fenster zwischen Stimme und Anfrage · Bildtafel (05.11.2026, Robert: «Das Bild ist unscharf»).
Jede Seite = Kopie der echten Startseite, nur das Bild im Fenster getauscht. 00 = heute. Wechsel mit ← →, man landet am Fenster.
Nur Fotos ohne Schrift, alle grösser als das heutige Tellerbild (1080 px). python3 bau.py → 00.html …
http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fenster-tafel-bild/00.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "index.html").read_text()
assert 'id="fenster-tafel"' in I
P = "../../"

def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s

# (nr, Name fürs Schild, Datei, Lage)
Q = "../../../_quelle/extern/ig/alle/"
F = [(0, "Heute: zwei Teller · 1080 px, unscharf", "bilder/teller.jpg", "50% 40%"),
     (1, "Teller wird serviert, weisse Handschuhe · 1440 px", Q + "3794083591249133025_3794083556335683357.jpg", "50% 50%"),
     (2, "Sekt wird eingeschenkt · 1440 px", Q + "3713243274816409459.jpg", "50% 50%"),
     (3, "Gedeckte Tafel mit Kerzen, grün · 1440 px", Q + "3698274572742205778.jpg", "50% 50%"),
     (4, "Die Tafel mit Tannengrün · 1440 px", "bilder/tafel.jpg", "50% 55%"),
     (5, "Angelina mit Rotwein · 1350 px", Q + "3676656103866101921.jpg", "50% 35%"),
     (6, "Angelina im Kirchenraum · 1350 px", Q + "3867229787563665250.jpg", "50% 30%"),
     (7, "Besteck und Serviette · 1350 px", Q + "3625938603595872762.jpg", "50% 50%"),
     (8, "Glas und Blätter im Licht · 1350 px", Q + "3636142867505021332.jpg", "50% 50%"),
     (9, "Weingläser · 1350 px", Q + "3963096118403398326.jpg", "50% 50%"),
     (10, "Weisse Blüten · 1350 px", Q + "3628891557793728743.jpg", "50% 50%"),
     (11, "Fassade in Köln · 1350 px", Q + "3633946195509183615.jpg", "50% 50%")]
NAMEN = [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")
FE = re.search(r'<section class="fe" id="fenster-tafel".*?</section>', I, re.S)

def seite(nr, name, bild, lage):
    fe = re.sub(r'<img src="bilder/[^"]+"', f'<img src="{bild}"', FE.group(0))
    fe = re.sub(r'width="\d+" height="\d+"', '', fe)
    fe = re.sub(r'object-position:[^"]+"', f'object-position:{lage}"', fe)
    fe = fe.replace('loading="lazy"', 'loading="eager"')
    s = I[:FE.start()] + fe + I[FE.end():]
    s = umbiegen(s)
    s = s.replace("</head>", f'<link rel="stylesheet" href="varianten-nav.css?v={ST}"></head>', 1)
    s = s.replace("</body>", f'<p class="vschild"><b>{nr:02d} / {len(F)-1:02d}</b><span>{html.escape(name)}</span><i>← →</i></p>'
                             f'<script>window.VARIANTEN={json.dumps(NAMEN, ensure_ascii=False)};window.VNR={nr};window.VORD=location.pathname.replace(/[^\\/]*$/,"");'
                             f'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({{id:"fenster-tafel",off:-(innerHeight-document.getElementById("fenster-tafel").offsetHeight)/2}}));</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script>'
                             '<script>setTimeout(function(){var t=document.querySelector("#fenster-tafel .fe__t");function pr(){var r=t.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)t.classList.add("da")}pr();addEventListener("scroll",pr,{passive:true})},1200);</script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)

for nr, name, bild, lage in F:
    seite(nr, name, bild, lage)
print("gebaut:", len(F))
