#!/usr/bin/env python3
"""Angelina Strelow · Fenster vor dem Ablauf · Bildtafel (05.11.2026, Robert: «wenn wir haben, vielleicht ein anderes, schöneres Bild»).
Jede Seite = Kopie der echten Startseite, nur das Bild im Fenster getauscht. 00 = heute. Wechsel mit ← →, man landet am Fenster.
Nur Bilder ohne Menschen (auch keine Hände). python3 bau.py → 00.html …
http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fenster-bild/00.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "index.html").read_text()
assert 'id="fenster"' in I
P = "../../"

def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s

# (nr, Name fürs Schild, Datei, Lage)
Q = "../../../_quelle/extern/ig/alle/"
F = [(0, "Heute: die Tafel", "bilder/tafel.jpg", "50% 55%"),
     (1, "Kerzen (steht auch im Auftakt)", "bilder/kerzen.jpg", "50% 50%"),
     (2, "Glas (ähnlich dem Glas im Willkommen)", "bilder/p132.jpg", "50% 45%"),
     (3, "Gedeckter Tisch, Schwarzweiss", Q + "3625283381118899064_3625283372352924192.jpg", "50% 45%"),
     (4, "Besteck und Serviette, Schwarzweiss", Q + "3625938603595872762.jpg", "50% 50%"),
     (5, "Weisse Blüten", Q + "3628891557793728743.jpg", "50% 50%"),
     (6, "Festtafel mit Kerzen", Q + "3631047955176576695.jpg", "50% 50%"),
     (7, "Fassade in Köln", Q + "3633946195509183615.jpg", "50% 50%"),
     (8, "Tisch mit Zweig im Licht", Q + "3636142867505021332.jpg", "50% 50%"),
     (9, "Tisch am Fenster", Q + "3686871534312733749_3686871525471108515.jpg", "50% 50%"),
     (10, "Tafel mit Kerzen, grün", Q + "3698274572742205778.jpg", "50% 50%"),
     (11, "Weingläser", Q + "3963096118403398326.jpg", "50% 50%")]
NAMEN = [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")
FE = re.search(r'<section class="fe" id="fenster".*?</section>', I, re.S)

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
                             f'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({{id:"fenster",off:-(innerHeight-document.getElementById("fenster").offsetHeight)/2}}));</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script>'
                             '<script>setTimeout(function(){var t=document.querySelector("#fenster .fe__t");function pr(){var r=t.getBoundingClientRect();if(r.top<innerHeight&&r.bottom>0)t.classList.add("da")}pr();addEventListener("scroll",pr,{passive:true})},1200);</script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)

for nr, name, bild, lage in F:
    seite(nr, name, bild, lage)
print("gebaut:", len(F))
