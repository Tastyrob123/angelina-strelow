#!/usr/bin/env python3
"""Angelina Strelow · Über mich · Fenster zwischen Ausbildung und «Sei selbst Gast» · Bildauswahl (05.11.2026, Robert: «Mach mal bitte ein Fenster zwischen …»).
Jede Seite = Kopie der echten Über-mich-Seite, nur das Bild im Fenster getauscht. 00 = heute. Wechsel mit ← →, man landet am Fenster.
Nur Fotos ohne Schrift, mindestens 1350 px breit. python3 bau.py → 00.html …
http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fenster-ausbildung-bild/00.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "ueber-mich.html").read_text()
assert 'id="fenster-ausbildung"' in I
P = "../../"

def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s

# (nr, Name fürs Schild, Datei, Lage)
Q = "../../../_quelle/extern/ig/alle/"
F = [(0, "Heute: Sekt wird eingeschenkt · 1440 px", "bilder/sekt.jpg", "50% 50%"),
     (1, "Teller wird serviert, weisse Handschuhe · 1440 px", Q + "3794083591249133025_3794083556335683357.jpg", "50% 50%"),
     (2, "Lange Tafel im violetten Licht · 1440 px", Q + "3794083591249133025_3794083556335692406.jpg", "50% 50%"),
     (3, "In der Küche · 1440 px", Q + "3794083591249133025_3794083556352518480.jpg", "50% 45%"),
     (4, "Gedeckte Tafel mit Kerzen, grün · 1440 px · steht schon auf der Startseite", Q + "3698274572742205778.jpg", "50% 50%"),
     (5, "Festliche Tafel im warmen Licht · 1350 px", Q + "3631047955176576695.jpg", "50% 50%"),
     (6, "Besteck und Serviette · 1350 px", Q + "3625938603595872762.jpg", "50% 50%"),
     (7, "Tafel mit Blättern · 1350 px", Q + "3636142867505021332.jpg", "50% 50%"),
     (8, "Weingläser · 1350 px", Q + "3963096118403398326.jpg", "50% 50%"),
     (9, "Angelina in Schwarzweiss · 1350 px", Q + "3803940422293480178.jpg", "50% 30%"),
     (10, "Einschenken, Schwarzweiss · 1350 px", Q + "3828536927146627795.jpg", "50% 40%")]
NAMEN = [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")
FE = re.search(r'<section class="fe" id="fenster-ausbildung".*?</section>', I, re.S)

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
                             f'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({{id:"fenster-ausbildung",off:-(innerHeight-document.getElementById("fenster-ausbildung").offsetHeight)/2}}));</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script>'
                             '<script>setTimeout(function(){var t=document.querySelector("#fenster-ausbildung .fe__t");function pr(){var r=t.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)t.classList.add("da")}pr();addEventListener("scroll",pr,{passive:true})},1200);</script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)

for nr, name, bild, lage in F:
    seite(nr, name, bild, lage)
print("gebaut:", len(F))
