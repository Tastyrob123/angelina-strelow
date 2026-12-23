#!/usr/bin/env python3
"""Angelina Strelow · Fuss · Runde 4, 15 Fassungen (05.11.2026, 18:30).
Ausgang ist der eingebaute Fuss (hell, Marke mittig, zwei Linkzeilen). Alle Fassungen bleiben in dieser Sprache.
(Runde 3:
Robert zu Runde 2: «keine dummen Animationen mit irgendwelchen Fenstern, die auffahren … Das muss einfach professionell und
geil und luxuriös aussehen.» Massstab sind die abgenommenen Füsse (Grand Beau-Rivage, Schäfli, Carlton, Seiler): Kopf mit
Zeichen und Satz, Spalten mit Etiketten in Versalien, feine Linien, Auszeichnungen, Schlusszeile mit Impressum. Bewegung nur
der Standard der Seite (Spalten schweben beim Hereinkommen herauf), sonst nichts.
python3 bau.py → 00.html … 30.html · http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fuss-15c/01.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "index.html").read_text()
assert len(I) > 10000
FU = re.search(r'<footer class="fu tap-h">.*?</footer>', I, re.S)
P = "../../"

def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s

MAIL = "mailto:Strelowangelina@gmx.de"
IG = "https://www.instagram.com/by.angelina.strelow/"
FB = "https://www.facebook.com/profile.php?id=61584479897199"
CAL = "https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee"
SATZ = "Private Gastgeberin für kleine Abende in Köln und Umgebung."
SATZ2 = "Du bleibst Gastgeber, ich halte dir den Rücken frei."
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
L = lambda n: P + n
KONTAKT = [("Strelowangelina@gmx.de", MAIL), ("Instagram", IG), ("Facebook", FB), ("Kennenlernen · Calendly", CAL)]
SEITEN = [("Leistungen", L("leistungen.html")), ("Der Abend", L("index.html#abend")), ("Über mich", L("ueber-mich.html")), ("Stimmen", L("stimmen.html")), ("Abend anfragen", "#anfrage")]
LEIST = [("Das Erstgespräch", CAL), ("Stilvoller Empfang", L("leistungen.html")), ("Du geniesst den Moment", L("leistungen.html")), ("Begleitung", L("leistungen.html")), ("Was bleibt", L("leistungen.html"))]
ORT = ["Köln", "Bergisch Gladbach · Frechen", "Düsseldorf"]
RECHT = [("Impressum", L("impressum.html")), ("Datenschutz", L("datenschutz.html"))]
EHRE = [("Gastronomie­betriebswirtin", "IST-Studieninstitut · DEHOGA · 2025"), ("Wein-Events", "Deutsches Weininstitut · 2025"), ("Seit 2009", "in der gehobenen Gastronomie")]

def e(t): return html.escape(t, quote=False)
def kw(t): return f'<span class="kw">{e(t)}</span>'
def sym(n, kl, vb, label=""):
    a = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg class="{kl}" viewBox="{vb}" fill="currentColor"{a}><use href="#{n}"/></svg>'
def SG(kl="Fm__sg"): return sym("siegel", kl, "0 0 691 956")
def WM(kl="Fm__w"): return sym("wortmarke", kl, "0 0 3044 660", "Angelina Strelow")
def ZL(kl="Fm__z"): return sym("zeile", kl, "0 0 2004 274", "Exklusive Gastgeberin")
def kn(t, href, kl=""): return f'<a class="kn {kl}" href="{href}"><span>{kw(t)}</span><i>{PF}</i></a>'
def li(items): return "<ul>" + "".join(f'<li><a href="{h}">{e(t)}</a></li>' for t, h in items) + "</ul>"
def sp(label, inner): return f'<div class="Fs__c"><h4>{kw(label)}</h4>{inner}</div>'
def ort(): return "<p class='Fs__p'>" + "<br>".join(e(o) for o in ORT) + "</p>"
def marke(satz=True, kl=""):
    return f'<div class="Fm {kl}">{SG()}{WM()}{ZL()}' + (f'<p class="Fm__s">{e(SATZ)}</p>' if satz else "") + "</div>"
def spalten(cols, kl=""):
    return f'<div class="Fs {kl}" data-gruppe>' + "".join(cols) + "</div>"
def ehre(kl=""):
    return f'<div class="Fe {kl}" data-gruppe>' + "".join(f'<div><b>{t}</b><small>{kw(s)}</small></div>' for t, s in EHRE) + "</div>"
def unten(kl="", mitte=True):
    m = f'<span>{" · ".join(e(o) for o in ["Köln", "Bergisch Gladbach", "Düsseldorf"])}</span>' if mitte else ""
    return (f'<div class="Fu {kl}"><span>© 2026 Angelina Strelow · Exklusive Gastgeberin</span>{m}'
            f'<span>{" · ".join(f"<a href=\"{h}\">{e(t)}</a>" for t, h in RECHT)} · <i>Designstudie von Tasty Studios</i></span></div>')
def kopf(satz_a, satz_b, knopf=None, kl=""):
    k = kn(*knopf) if knopf else ""
    return f'<div class="Fk {kl}">{SG("Fk__sg")}<p class="Fk__satz">{e(satz_a)} <em>{e(satz_b)}</em></p>{k}</div>'
def tab(rows, kl=""):
    return f'<dl class="Ft {kl}">' + "".join(f'<div><dt>{kw(a)}</dt><dd>' + (f'<a href="{h}">{e(b)}</a>' if h else e(b)) + '</dd></div>' for a, b, h in rows) + "</dl>"
def img(b, alt, lage="50% 50%"): return f'<img src="{P}{b}" alt="{e(alt)}" loading="eager" decoding="async" style="object-position:{lage}">'
def bild(b, alt, kl="", lage="50% 50%"): return f'<figure class="bi {kl}">{img(b, alt, lage)}</figure>'
def zeile(links, kl=""): return f'<p class="Fz {kl}">' + "<span>·</span>".join(f'<a href="{h}">{e(t)}</a>' for t, h in links) + "</p>"

C_LEIST = sp("Leistungen", li(LEIST))
C_SEITEN = sp("Seiten", li(SEITEN))
C_KONTAKT = sp("Kontakt", li(KONTAKT))
C_ORT = sp("Einsatzgebiet", ort())
C_MARKE = f'<div class="Fs__c Fs__m">{marke()}</div>'
TAB = [("Schreiben", "Strelowangelina@gmx.de", MAIL), ("Folgen", "Instagram · Facebook", IG), ("Kennenlernen", "Virtueller Kaffee, 20 Minuten", CAL), ("Einsatzgebiet", "Köln · Bergisch Gladbach · Düsseldorf", None)]

GEMEIN = """
.fu.F{padding:0;text-align:left;font-size:16px;line-height:1.6}
.F .bahn{max-width:var(--max);margin:0 auto;padding:0 var(--rand)}
.F--dunkel{background-color:var(--night);color:var(--weiss);--li:var(--linie-d);--ak:var(--sand);--mut:color-mix(in srgb,var(--sand) 72%,transparent)}
.F--nacht{background-color:var(--nacht2);color:var(--weiss);--li:var(--linie-d);--ak:var(--sand);--mut:color-mix(in srgb,var(--sand) 72%,transparent)}
.F--berry{background:linear-gradient(180deg,#5A2838,var(--berry) 45%,#3A1823);color:var(--sand-h);--li:rgba(225,207,197,.3);--ak:var(--sand-h);--mut:var(--sand)}
.F--hell{background-color:var(--papier);color:var(--tinte);--li:var(--linie-h);--ak:var(--berry);--mut:color-mix(in srgb,var(--tinte) 66%,transparent)}
.F--creme{background-color:var(--creme);color:var(--tinte);--li:var(--linie-h);--ak:var(--berry);--mut:color-mix(in srgb,var(--tinte) 66%,transparent)}
.F a{transition:opacity .3s}.F a:hover{opacity:.7}
.Fk{display:grid;grid-template-columns:auto 1fr auto;gap:clamp(20px,3vw,50px);align-items:center;padding:clamp(60px,6vw,90px) 0 clamp(34px,4vw,54px);border-bottom:1px solid var(--li)}
.Fk__sg{width:clamp(48px,4vw,60px);height:auto;color:var(--ak)}
.Fk__satz{font-family:var(--serif);font-size:clamp(1.8rem,3vw,2.9rem);line-height:1.12}.Fk__satz em{color:var(--ak);display:block}
.Fs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px clamp(24px,3vw,50px);padding:clamp(44px,4.6vw,70px) 0}
.Fs h4{margin:0 0 16px;color:var(--ak)}.Fs ul{list-style:none;margin:0;padding:0;display:grid;gap:9px}.Fs li a{font-size:1rem}
.Fs__p{color:var(--mut)}
.Fm{display:flex;flex-direction:column;align-items:flex-start}
.Fm__sg{width:50px;height:auto;color:var(--ak)}.Fm__w{width:min(260px,100%);height:auto;margin-top:18px}.Fm__z{width:150px;height:auto;margin-top:8px;color:var(--ak)}
.Fm__s{margin-top:18px;max-width:30ch;color:var(--mut)}
.Fm--mitte{align-items:center;text-align:center}
.Fe{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-block:1px solid var(--li)}
.Fe>div{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:clamp(24px,2.6vw,36px) 16px}
.Fe>div+div{border-left:1px solid var(--li)}
.Fe b{font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,1.9vw,1.9rem);line-height:1.1}.Fe small{color:var(--ak)}
.Fu{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px 24px;padding:22px 0 30px;border-top:1px solid var(--li);font-size:.78rem;letter-spacing:.05em;color:var(--mut)}
.Fu i{font-style:normal;opacity:.7}.Fu a{border-bottom:1px solid var(--li)}
.Fu--band{border-top:0;padding:0}.Fu--band>span{padding:18px 0}
.Ft{display:grid;margin:0}.Ft>div{display:flex;flex-direction:column;gap:4px;padding:16px 0;border-top:1px solid var(--li)}.Ft>div:last-child{border-bottom:1px solid var(--li)}
.Ft dt{color:var(--ak)}.Ft dd{margin:0;font-family:var(--serif);font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.2}
.Fst{font-family:var(--serif);font-weight:400;font-size:clamp(2.6rem,5vw,5.4rem);line-height:1.02;text-align:center;margin:0}.Fst em{color:var(--ak);display:block}
.Fz{display:flex;flex-wrap:wrap;gap:10px 14px;margin:0;color:var(--mut)}.Fz a{border-bottom:1px solid var(--li)}
.Fkn{display:flex;flex-wrap:wrap;gap:12px}
.js .F .bi img{transform:scale(1.14);transition:transform 2.6s var(--e1) .2s}.js .F.da .bi img{transform:none}
@media (max-width:900px){.Fs{grid-template-columns:1fr 1fr}.Fk{grid-template-columns:1fr}.Fe{grid-template-columns:1fr}.Fe>div+div{border-left:0;border-top:1px solid var(--li)}}
@media (max-width:600px){.Fs{grid-template-columns:1fr}}
"""

F = []
def V(nr, name, kl, body, css=""):
    body = body.replace(' data-gruppe', '').replace('decoding="async"', 'decoding="sync"')
    F.append((nr, name, f'<footer class="fu F {kl} f{nr}" data-titel>{body}</footer>', css))

KH = [("Strelowangelina@gmx.de", MAIL), ("Instagram", IG), ("Kennenlernen", CAL)]
SH = [("Leistungen", L("leistungen.html")), ("Über mich", L("ueber-mich.html")), ("Stimmen", L("stimmen.html")), ("Impressum", L("impressum.html")), ("Datenschutz", L("datenschutz.html"))]
SH4 = SH[:3]

def block(kl="", links=True, mitte="", seiten=SH):
    lz = (zeile(KH, "Fh__l") + zeile(seiten, "Fh__l Fh__r")) if links else ""
    return f'<div class="Fh {kl}">{SG("Fh__sg")}{WM("Fh__w")}{ZL("Fh__z")}<p class="Fh__s">{e(SATZ)}</p>{mitte}{lz}</div>'
def schluss(kl=""):
    return f'<div class="Fx {kl}"><div class="bahn Fx__in">{zeile(SH, "Fx__z")}<span>© 2026 Angelina Strelow · Exklusive Gastgeberin</span></div></div>'

GEMEIN += """
.fu.F{font-size:inherit;line-height:inherit}
.F .Fpad{padding-top:clamp(80px,8vw,120px);padding-bottom:clamp(80px,8vw,120px)}
.Fh{display:flex;flex-direction:column;align-items:center;text-align:center}
.Fh__sg{width:58px;height:auto;color:var(--ak)}.Fh__w{width:min(300px,70vw);height:auto;margin-top:22px}.Fh__z{width:180px;height:auto;margin-top:12px;color:var(--ak)}
.Fh__s{margin:28px 0 0;color:var(--mut)}
.Fh__l{justify-content:center;margin-top:8px}.Fh__r{margin-top:18px;font-size:.86rem}
.Fh--links{align-items:flex-start;text-align:left}.Fh--links .Fh__l{justify-content:flex-start}
.Fx{background-color:var(--night);color:var(--sand);--li:var(--linie-d);--mut:var(--sand)}
.F .Fx__in{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px 30px;padding-top:22px;padding-bottom:22px;font-size:.82rem;letter-spacing:.04em}
.Fx__z{font-size:.82rem}
"""

# 1 Dunkel: derselbe Fuss auf der dunklen Tapete
V(1, "Dunkel", "F--dunkel tapete", f'<div class="bahn Fpad">{block()}</div>', ".f1{border-top:1px solid var(--linie-d)}.f1 .Fh__w{color:var(--weiss)}")

# 2 Berry: derselbe Fuss auf Weinrot, Wortmarke in Sand
V(2, "Berry", "F--berry", f'<div class="bahn Fpad">{block()}</div>', ".f2 .Fh__w{color:var(--sand-h)}.f2 .Fh__sg,.f2 .Fh__z{color:var(--sand)}")

# 3 Mit Knöpfen: unter dem Satz die beiden Knöpfe der Seite
V(3, "Mit Knöpfen", "F--hell tap-h", f'<div class="bahn Fpad">{block(mitte=f"<div class=\"Fkn f3__k\">{kn('Abend anfragen', '#anfrage')}{kn('Kennenlernen', CAL, 'kn--hell')}</div>")}</div>',
  ".f3__k{justify-content:center;margin:30px 0 26px}")

# 4 Wortmarke gross: gleiche Anordnung, Marke doppelt so gross
V(4, "Marke gross", "F--hell tap-h", f'<div class="bahn Fpad">{block()}</div>',
  ".f4 .Fh__sg{width:clamp(70px,7vw,100px)}.f4 .Fh__w{width:min(760px,86vw);margin-top:32px}.f4 .Fh__z{width:min(320px,60vw);margin-top:18px}.f4 .Fh__s{margin-top:40px;font-size:1.15rem}")

# 5 Zwei Hälften: links die Marke, rechts Kontakt und Seiten als zwei Listen
V(5, "Zwei Hälften", "F--hell tap-h", f'<div class="bahn Fpad"><div class="f5__g">{block("Fh--links", links=False)}{spalten([sp("Kontakt", li(KH)), sp("Seiten", li(SH))], "f5__s")}</div></div>',
  ".f5__g{display:grid;grid-template-columns:1fr 1fr;gap:clamp(30px,5vw,90px);align-items:center}.f5__s{grid-template-columns:1fr 1fr;padding:0 0 0 clamp(30px,5vw,90px);border-left:1px solid var(--li)}@media (max-width:900px){.f5__g{grid-template-columns:1fr}.f5__s{padding:30px 0 0;border-left:0;border-top:1px solid var(--li)}}")

# 6 Mit Bild: das Raumbild links, der Fuss rechts
V(6, "Mit Bild", "F--hell tap-h", f'<div class="bahn Fpad"><div class="f6__g">{bild("bilder/raum.jpg", "Angelina zwischen Tafel und Fenster", "f6__bi", "50% 40%")}{block()}</div></div>',
  ".f6__g{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(30px,5vw,90px);align-items:center}.f6__bi{aspect-ratio:4/5;max-height:560px}@media (max-width:900px){.f6__g{grid-template-columns:1fr}.f6__bi{max-height:none}}")

# 7 Drei Bilder darüber
V(7, "Drei Bilder darüber", "F--hell tap-h", f'<div class="bahn Fpad"><div class="f7__bi">{bild("bilder/p136.jpg", "Angelina schenkt ein", "", "50% 30%")}{bild("bilder/handschuh.jpg", "Weisser Handschuh")}{bild("bilder/p140.jpg", "Angelina serviert", "", "50% 20%")}</div>{block("f7__h")}</div>',
  ".f7__bi{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.6vw,24px);max-width:980px;margin:0 auto}.f7__bi .bi{aspect-ratio:4/5}.f7__h{margin-top:clamp(50px,5vw,80px)}")

# 8 Mit Abschlüssen: die drei Belege zwischen Satz und Links
V(8, "Mit Abschlüssen", "F--hell tap-h", f'<div class="bahn Fpad">{block(links=False)}{ehre("f8__e")}<div class="Fh">{zeile(KH, "Fh__l")}{zeile(SH, "Fh__l Fh__r")}</div></div>',
  ".f8__e{margin:clamp(40px,4vw,60px) auto clamp(30px,3vw,44px);max-width:1100px}")

# 9 Helle Karte auf der Tapete
V(9, "Helle Karte", "F--hell tap-h", f'<div class="bahn Fpad"><div class="f9__k">{block()}</div></div>',
  ".f9__k{max-width:820px;margin:0 auto;padding:clamp(50px,5vw,80px) clamp(24px,4vw,70px);border-radius:var(--r);background:var(--creme);box-shadow:var(--schatten)}")

# 10 Dunkle Karte auf der hellen Tapete
V(10, "Dunkle Karte", "F--hell tap-h", f'<div class="bahn Fpad"><div class="f10__k">{block()}</div></div>',
  ".f10__k{max-width:820px;margin:0 auto;padding:clamp(50px,5vw,80px) clamp(24px,4vw,70px);border-radius:var(--r);background-color:var(--night);background-image:url(../../../marke/zeichen/tapete-dunkel-a.svg);background-size:224px auto;color:var(--weiss);--li:var(--linie-d);--ak:var(--sand);--mut:color-mix(in srgb,var(--sand) 80%,transparent);box-shadow:var(--schatten)}")

# 11 Mit Berry-Zeile: oben der Fuss mit Kontakt, unten ein weinrotes Band mit den Seiten
V(11, "Berry-Zeile unten", "F--hell tap-h", f'<div class="bahn Fpad f11__b">{block(seiten=[])}</div>{schluss("f11__x")}',
  ".f11__b .Fh__r{display:none}.f11__x{background:linear-gradient(180deg,#5A2838,var(--berry));color:var(--sand-h);--li:rgba(225,207,197,.3);--mut:var(--sand);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}")

# 12 Grosses Siegel im Grund
V(12, "Siegel im Grund", "F--hell tap-h", f'<div class="f12__sg">{SG("f12__g")}</div><div class="bahn Fpad f12__b">{block()}</div>',
  ".f12{position:relative;overflow:hidden}.f12__sg{position:absolute;inset:0;display:grid;place-items:center;pointer-events:none}.f12__g{height:118%;width:auto;color:var(--berry);opacity:.07}.f12__b{position:relative;z-index:1}")

# 13 Ihr Satz als Titel über der Marke
V(13, "Ihr Satz oben", "F--hell tap-h", f'<div class="bahn Fpad"><p class="Fst f13__t">Du lädst ein. <em>Ich führe den Abend.</em></p>{block("f13__h")}</div>',
  ".f13__h{margin-top:clamp(50px,5vw,80px);padding-top:clamp(50px,5vw,80px);border-top:1px solid var(--li);max-width:900px;margin-left:auto;margin-right:auto}")

# 14 Drei Felder: Schreiben, Folgen, Kennenlernen mit feinen Linien
FELD = f'<div class="f14__f"><a href="{MAIL}"><small>{kw("Schreiben")}</small><b>Strelowangelina@gmx.de</b></a><a href="{IG}"><small>{kw("Folgen")}</small><b>Instagram</b></a><a href="{CAL}"><small>{kw("Kennenlernen")}</small><b>Virtueller Kaffee</b></a></div>'
V(14, "Drei Felder", "F--hell tap-h", f'<div class="bahn Fpad">{block(links=False)}{FELD}<div class="Fh">{zeile(SH, "Fh__l Fh__r")}</div></div>',
  ".f14__f{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));max-width:1100px;margin:clamp(40px,4vw,60px) auto 10px;border-block:1px solid var(--li)}.f14__f a{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:clamp(24px,2.6vw,36px) 16px}.f14__f a+a{border-left:1px solid var(--li)}.f14__f small{color:var(--ak)}.f14__f b{font-family:var(--serif);font-weight:400;font-size:clamp(1.25rem,1.8vw,1.8rem);line-height:1.1}@media (max-width:900px){.f14__f{grid-template-columns:1fr}.f14__f a+a{border-left:0;border-top:1px solid var(--li)}}")

# 15 Hell über Night: der Fuss hell, darunter eine schmale dunkle Schlusszeile
V(15, "Dunkle Schlusszeile", "F--hell tap-h", f'<div class="bahn Fpad f15__b">{block(seiten=[])}</div>{schluss("tapete")}',
  ".f15__b .Fh__r{display:none}")


NAMEN = [(0, "Heute")] + [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")


def seite(nr, name, fu=None, css=""):
    s = I if fu is None else I[:FU.start()] + fu + I[FU.end():]
    s = umbiegen(s)
    s = s.replace("</head>", f'<style>{GEMEIN if fu else ""}{css}</style><link rel="stylesheet" href="varianten-nav.css?v={ST}"></head>', 1)
    s = s.replace("</body>", f'<p class="vschild"><b>{nr:02d} / {len(F):02d}</b><span>{html.escape(name)}</span><i>← →</i></p>'
                             f'<script>window.VARIANTEN={json.dumps(NAMEN, ensure_ascii=False)};window.VNR={nr};window.VORD=location.pathname.replace(/\\/[^\\/]*$/,"");'
                             f'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({{y:document.documentElement.scrollHeight}}));</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script>'
                             '<script>setTimeout(function(){var f=document.querySelector("footer.fu");function pr(){if(f.getBoundingClientRect().top<innerHeight)[].forEach.call([f].concat([].slice.call(f.querySelectorAll("[data-gruppe],[data-t],[data-titel]"))),function(g){g.classList.add("da")})}pr();addEventListener("scroll",pr,{passive:true})},2700);</script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)


seite(0, "Heute")
for nr, name, fu, css in F:
    seite(nr, name, fu, css)
print("gebaut:", len(F) + 1)
