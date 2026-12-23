#!/usr/bin/env python3
"""Angelina Strelow · Fuss · Runde 3, 30 Fassungen (05.11.2026).
Robert zu Runde 2: «keine dummen Animationen mit irgendwelchen Fenstern, die auffahren … Das muss einfach professionell und
geil und luxuriös aussehen.» Massstab sind die abgenommenen Füsse (Grand Beau-Rivage, Schäfli, Carlton, Seiler): Kopf mit
Zeichen und Satz, Spalten mit Etiketten in Versalien, feine Linien, Auszeichnungen, Schlusszeile mit Impressum. Bewegung nur
der Standard der Seite (Spalten schweben beim Hereinkommen herauf), sonst nichts.
python3 bau.py → 00.html … 30.html · http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fuss-30/01.html"""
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
    F.append((nr, name, f'<footer class="fu F {kl} f{nr}" data-titel>{body}</footer>', css))

# 1 Vier Spalten: Marke, Leistungen, Seiten, Kontakt (wie das Rivage), Schlusszeile
V(1, "Vier Spalten", "F--dunkel tapete", f'<div class="bahn f1__b">{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f1__b{padding-top:clamp(40px,4vw,60px)}.f1 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 2 Kopf mit Satz, dann Spalten, Auszeichnungen, Schlusszeile (wie das Schäfli)
V(2, "Kopf und Spalten", "F--dunkel tapete", f'<div class="bahn">{kopf("Du lädst ein.", "Ich führe den Abend.", ("Abend anfragen", "#anfrage"))}{spalten([C_ORT, C_LEIST, C_KONTAKT, C_SEITEN])}{ehre()}{unten("f2__u")}</div>',
  ".f2__u{border-top:0;padding-top:30px}")

# 3 Auszeichnungen zuerst: die drei Belege gross oben, darunter Marke und drei Spalten
V(3, "Belege zuerst", "F--dunkel tapete", f'<div class="bahn f3__b">{ehre("f3__e")}{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f3__b{padding-top:clamp(50px,5vw,80px)}.f3__e{border-top:0}.f3__e>div{padding-top:0}.f3 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 4 Hell: Marke zentriert über drei Spalten
V(4, "Hell, Marke zentriert", "F--hell tap-h", f'<div class="bahn f4__b">{marke(True, "Fm--mitte")}{spalten([C_LEIST, C_KONTAKT, C_SEITEN], "f4__s")}{unten()}</div>',
  ".f4__b{padding-top:clamp(60px,6vw,90px)}.f4 .Fm{width:100%}.f4__s{grid-template-columns:repeat(3,minmax(0,1fr));text-align:center;margin-top:clamp(30px,3vw,50px);border-top:1px solid var(--li)}")

# 5 Berry: vier Spalten in Sand auf Weinrot, Schlusszeile dunkler
V(5, "Berry", "F--berry", f'<div class="bahn f5__b">{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}</div><div class="f5__u"><div class="bahn">{unten("Fu--band")}</div></div>',
  ".f5__b{padding-top:clamp(40px,4vw,60px)}.f5 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}.f5 .Fm__w{color:var(--sand-h)}.f5__u{background:#2E1119}")

# 6 Zwei Flächen: dunkel mit Marke und Spalten, darunter ein heller Streifen für das Kleingedruckte
V(6, "Dunkel und heller Streifen", "F--dunkel tapete", f'<div class="bahn f6__b">{spalten([C_MARKE, C_LEIST, C_KONTAKT, C_SEITEN])}</div><div class="f6__u"><div class="bahn">{unten("Fu--band")}</div></div>',
  ".f6__b{padding-top:clamp(40px,4vw,60px)}.f6 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}.f6__u{background:var(--creme);color:var(--tinte);--li:var(--linie-h);--mut:color-mix(in srgb,var(--tinte) 66%,transparent)}")

# 7 Porträt links, rechts Marke und zwei Spalten
V(7, "Porträt links", "F--dunkel tapete", f'<div class="bahn f7__b"><div class="f7__g">{bild("filme/portraet.jpg", "Angelina Strelow", "f7__bi", "50% 30%")}<div class="f7__r">{marke()}{spalten([C_LEIST, C_KONTAKT], "f7__s")}</div></div>{unten()}</div>',
  ".f7__b{padding-top:clamp(50px,5vw,80px)}.f7__g{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.6fr);gap:clamp(30px,5vw,80px);align-items:center;padding-bottom:clamp(44px,4.6vw,70px)}.f7__bi{aspect-ratio:4/5;max-height:560px}.f7__s{grid-template-columns:1fr 1fr;padding-bottom:0}@media (max-width:900px){.f7__g{grid-template-columns:1fr}}")

# 8 Breites Bild oben mit Satz, darunter die Spalten
V(8, "Bild über die Breite", "F--dunkel tapete", f'<div class="f8__bi"><img src="{P}bilder/p136.jpg" alt="Angelina schenkt den Gästen ein" loading="eager" decoding="async"><p class="f8__satz">Du darfst <em>selbst Gast sein.</em></p></div><div class="bahn">{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f8__bi{position:relative;height:min(52vh,520px);overflow:hidden}.f8__bi img{width:100%;height:100%;object-fit:cover;object-position:50% 30%}.js .f8 .f8__bi img{transform:scale(1.1);transition:transform 2.8s var(--e1)}.js .f8.da .f8__bi img{transform:none}.f8__bi::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,10,11,.2),rgba(12,10,11,.75))}.f8__satz{position:absolute;left:var(--rand);right:var(--rand);bottom:clamp(30px,4vw,56px);z-index:1;margin:0;font-family:var(--serif);font-size:clamp(2.6rem,5vw,5.2rem);line-height:1.02;color:var(--weiss)}.f8__satz em{color:var(--sand)}.f8 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 9 Satz gross in der Mitte, Knöpfe, dann die Spalten klein
V(9, "Satz gross", "F--dunkel tapete", f'<div class="bahn f9__b"><p class="Fst">Du darfst <em>selbst Gast sein.</em></p><div class="Fkn f9__k">{kn("Abend anfragen", "#anfrage", "kn--hell")}{kn("Kennenlernen", CAL)}</div>{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT], "f9__s")}{unten()}</div>',
  ".f9__b{padding-top:clamp(80px,8vw,120px)}.f9__k{justify-content:center;margin-top:30px;padding-bottom:clamp(50px,5vw,80px);border-bottom:1px solid var(--li)}.f9__s{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 10 Die Wortmarke als Schlussstrich über die ganze Breite
V(10, "Wortmarke zum Schluss", "F--dunkel tapete", f'<div class="bahn f10__b">{spalten([C_ORT, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}{WM("f10__w")}</div>',
  ".f10__b{padding-top:clamp(40px,4vw,60px)}.f10__w{display:block;width:100%;height:auto;margin:clamp(20px,2vw,30px) 0 clamp(30px,3vw,50px);color:var(--sand)}.f10 .Fu{border-bottom:1px solid var(--li)}")

# 11 Hell, zweispaltig: links Marke, Satz und Knopf, rechts zwei Listen und die Belege
V(11, "Hell, zweispaltig", "F--hell tap-h", f'<div class="bahn f11__b"><div class="f11__g"><div>{marke()}<p class="f11__s2">{e(SATZ2)}</p><div class="Fkn">{kn("Abend anfragen", "#anfrage")}</div></div>{spalten([C_SEITEN, C_KONTAKT], "f11__s")}</div>{ehre()}{unten("f11__u")}</div>',
  ".f11__b{padding-top:clamp(60px,6vw,90px)}.f11__g{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(30px,5vw,80px);padding-bottom:clamp(44px,4.6vw,70px)}.f11__s{grid-template-columns:1fr 1fr;padding:0}.f11__s2{margin:14px 0 26px;max-width:30ch;color:var(--mut)}.f11__u{border-top:0;padding-top:30px}@media (max-width:900px){.f11__g{grid-template-columns:1fr}}")

# 12 Berry-Band oben: Einladung zum Kennenlernen, darunter dunkel die Spalten
V(12, "Berry-Band oben", "F--dunkel tapete", f'<div class="f12__band"><div class="bahn f12__bi"><p class="f12__t">Lernen wir uns kennen, <em>bei einem virtuellen Kaffee.</em></p>{kn("Termin aussuchen", CAL, "kn--hell")}</div></div><div class="bahn">{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f12__band{background:linear-gradient(180deg,#5A2838,var(--berry));color:var(--sand-h);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}.f12__bi{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px 40px;padding:clamp(30px,3.4vw,50px) var(--rand)}.f12__t{margin:0;font-family:var(--serif);font-size:clamp(1.6rem,2.6vw,2.5rem);line-height:1.15}.f12__t em{color:var(--sand);display:block}.f12 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 13 Ruhig ohne Tapete: Marke mittig, Kontakt und Seiten je als Zeile, Belege darunter
V(13, "Ruhig, mittig", "F--nacht", f'<div class="bahn f13__b">{marke(True, "Fm--mitte f13__m")}{zeile(KONTAKT, "f13__z")}{zeile(SEITEN, "f13__z f13__z2")}{ehre("f13__e")}{unten()}</div>',
  ".f13__b{padding-top:clamp(70px,7vw,110px)}.f13__m{width:100%}.f13__z{justify-content:center;margin-top:30px}.f13__z2{margin-top:12px;font-size:.9rem}.f13__e{margin-top:clamp(40px,4vw,60px);border-bottom:0}")

# 14 Helle Karte auf dunkler Tapete mit den vier Spalten
V(14, "Karte auf Tapete", "F--dunkel tapete", f'<div class="bahn f14__b"><div class="f14__k">{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT], "f14__s")}</div>{unten("f14__u")}</div>',
  ".f14__b{padding-top:clamp(50px,5vw,80px)}.f14__k{padding:0 clamp(26px,3vw,48px);border-radius:var(--r);background:var(--creme);color:var(--tinte);--li:var(--linie-h);--ak:var(--berry);--mut:color-mix(in srgb,var(--tinte) 66%,transparent);box-shadow:var(--schatten)}.f14__s{grid-template-columns:1.4fr 1fr 1fr 1fr}.f14__u{border-top:0;padding-top:30px}")

# 15 Vier Felder mit senkrechten Linien
V(15, "Vier Felder", "F--dunkel tapete", f'<div class="bahn f15__b">{spalten([C_MARKE, C_LEIST, C_KONTAKT, C_SEITEN], "f15__s")}{unten()}</div>',
  ".f15__b{padding-top:clamp(50px,5vw,80px)}.f15__s{grid-template-columns:1.4fr 1fr 1fr 1fr;gap:0;border-top:1px solid var(--li);padding:0;margin-bottom:clamp(30px,3vw,50px)}.f15__s>.Fs__c{padding:clamp(30px,3vw,48px) clamp(20px,2.4vw,40px);border-left:1px solid var(--li)}.f15__s>.Fs__c:first-child{padding-left:0;border-left:0}@media (max-width:900px){.f15__s>.Fs__c{border-left:0;border-top:1px solid var(--li);padding-left:0}}")

# 16 Hell mit grossem Siegel links
V(16, "Grosses Siegel, hell", "F--hell tap-h", f'<div class="bahn f16__b"><div class="f16__g">{SG("f16__sg")}<div>{WM("f16__w")}{ZL("f16__z")}<p class="Fm__s">{e(SATZ)}</p>{spalten([C_LEIST, C_KONTAKT, C_SEITEN], "f16__s")}</div></div>{unten()}</div>',
  ".f16__b{padding-top:clamp(60px,6vw,90px)}.f16__g{display:grid;grid-template-columns:auto 1fr;gap:clamp(30px,5vw,90px);align-items:start;padding-bottom:clamp(30px,3vw,50px)}.f16__sg{width:clamp(140px,16vw,240px);height:auto;color:var(--berry)}.f16__w{display:block;width:min(300px,100%);height:auto}.f16__z{display:block;width:170px;height:auto;margin-top:8px;color:var(--berry)}.f16__s{grid-template-columns:repeat(3,minmax(0,1fr));padding-bottom:0}@media (max-width:900px){.f16__g{grid-template-columns:1fr}}")

# 17 Kontakt als Tabelle links, Marke rechts
V(17, "Kontakt als Tabelle", "F--dunkel tapete", f'<div class="bahn f17__b"><div class="f17__g">{tab(TAB)}<div class="f17__r">{marke(True, "Fm--mitte")}<div class="Fkn f17__k">{kn("Abend anfragen", "#anfrage", "kn--hell")}</div></div></div>{zeile(SEITEN, "f17__z")}{unten()}</div>',
  ".f17__b{padding-top:clamp(50px,5vw,80px)}.f17__g{display:grid;grid-template-columns:1.3fr 1fr;gap:clamp(30px,5vw,90px);align-items:center;padding-bottom:clamp(40px,4vw,60px)}.f17__r{display:flex;flex-direction:column;align-items:center}.f17__k{margin-top:24px}.f17__z{justify-content:center;padding-bottom:30px}@media (max-width:900px){.f17__g{grid-template-columns:1fr}}")

# 18 Zwei Flächen: oben Berry mit Marke und Satz, unten Night mit den Spalten
V(18, "Berry über Night", "F--dunkel tapete", f'<div class="f18__o"><div class="bahn f18__oi">{marke(False, "Fm--mitte f18__m")}<p class="f18__s">{e(SATZ)} {e(SATZ2)}</p></div></div><div class="bahn">{spalten([C_ORT, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f18__o{background:linear-gradient(180deg,#5A2838,var(--berry) 60%,#3A1823);color:var(--sand-h);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}.f18__oi{display:flex;flex-direction:column;align-items:center;text-align:center;padding:clamp(50px,5vw,80px) var(--rand)}.f18__m .Fm__sg,.f18__m .Fm__z{color:var(--sand)}.f18__m .Fm__w{width:min(360px,80vw);color:var(--sand-h)}.f18__s{max-width:50ch;margin:22px 0 0;color:var(--sand)}")

# 19 Hell: drei Bilder oben, Marke, drei Spalten
V(19, "Bilder, dann Spalten", "F--hell tap-h", f'<div class="bahn f19__b"><div class="f19__bi" data-gruppe>{bild("bilder/p136.jpg", "Angelina schenkt ein", "", "50% 30%")}{bild("bilder/p132.jpg", "Ein Glas im Kerzenlicht")}{bild("bilder/p140.jpg", "Angelina serviert", "", "50% 20%")}</div>{marke(True, "Fm--mitte f19__m")}{spalten([C_LEIST, C_KONTAKT, C_SEITEN], "f19__s")}{unten()}</div>',
  ".f19__b{padding-top:clamp(50px,5vw,80px)}.f19__bi{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,20px)}.f19__bi .bi{aspect-ratio:4/3}.f19__m{width:100%;margin-top:clamp(40px,4vw,60px)}.f19__s{grid-template-columns:repeat(3,minmax(0,1fr));text-align:center;margin-top:clamp(30px,3vw,50px);border-top:1px solid var(--li)}")

# 20 Symmetrisch: Marke in der Mitte, je zwei Spalten links und rechts, Belege darunter
V(20, "Symmetrisch", "F--dunkel tapete", f'<div class="bahn f20__b">{spalten([C_LEIST, C_KONTAKT, f'<div class="Fs__c Fs__m">{marke(True, "Fm--mitte")}</div>', C_SEITEN, C_ORT], "f20__s")}{ehre()}{unten("f20__u")}</div>',
  ".f20__b{padding-top:clamp(50px,5vw,80px)}.f20__s{grid-template-columns:1fr 1fr 1.5fr 1fr 1fr}.f20__s>.Fs__c:nth-child(4),.f20__s>.Fs__c:nth-child(5){text-align:right}.f20__u{border-top:0;padding-top:30px}@media (max-width:900px){.f20__s{grid-template-columns:1fr 1fr}.f20__s>.Fs__m{grid-column:1/3;order:-1}.f20__s>.Fs__c{text-align:left!important}}")

# 21 Anfrage-Zeile: Satz und Knopf in einer Zeile mit Linien, darunter die Spalten
V(21, "Anfrage-Zeile", "F--dunkel tapete", f'<div class="bahn f21__b"><div class="f21__z"><p class="f21__t">Dein nächster Abend. <em>Ich halte dir den Rücken frei.</em></p><div class="Fkn">{kn("Abend anfragen", "#anfrage", "kn--hell")}{kn("Kennenlernen", CAL)}</div></div>{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f21__b{padding-top:clamp(50px,5vw,80px)}.f21__z{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:20px 40px;padding:clamp(30px,3vw,46px) 0;border-block:1px solid var(--li)}.f21__t{margin:0;font-family:var(--serif);font-size:clamp(1.6rem,2.6vw,2.5rem);line-height:1.15}.f21__t em{color:var(--sand);display:block}.f21 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}")

# 22 Creme: Siegel und Zeile als Kopf, die fünf Leistungen als Reihe, Kontaktzeile
LR = "".join(f'<a href="{h}"><b>{e(t)}</b></a>' for t, h in LEIST)
V(22, "Leistungen als Reihe", "F--creme", f'<div class="bahn f22__b"><div class="f22__k">{SG("Fk__sg")}{ZL("f22__z")}</div><div class="f22__r" data-gruppe>{LR}</div><div class="f22__u2">{marke(True)}{spalten([C_KONTAKT, C_SEITEN], "f22__s")}</div>{unten()}</div>',
  ".f22__b{padding-top:clamp(60px,6vw,90px)}.f22__k{display:flex;flex-direction:column;align-items:center;gap:14px}.f22__z{width:200px;height:auto;color:var(--berry)}.f22__r{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:clamp(36px,4vw,56px);border-block:1px solid var(--li)}.f22__r a{display:flex;align-items:center;justify-content:center;text-align:center;padding:clamp(22px,2.4vw,34px) 14px;border-left:1px solid var(--li)}.f22__r a:first-child{border-left:0}.f22__r b{font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,1.3vw,1.3rem);line-height:1.2}.f22__u2{display:grid;grid-template-columns:1.2fr 1fr;gap:clamp(30px,5vw,80px);padding:clamp(40px,4vw,60px) 0}.f22__s{grid-template-columns:1fr 1fr;padding:0}@media (max-width:900px){.f22__r{grid-template-columns:1fr}.f22__r a{border-left:0;border-top:1px solid var(--li)}.f22__u2{grid-template-columns:1fr}}")

# 23 Porträt rechts, links Marke, Satz und Kontakt-Tabelle; Seiten als Zeile
V(23, "Porträt rechts", "F--dunkel tapete", f'<div class="bahn f23__b"><div class="f23__g"><div>{marke()}{tab(TAB, "f23__t")}</div>{bild("filme/rose.jpg", "Angelina mit einem Glas", "f23__bi", "50% 30%")}</div>{zeile(SEITEN, "f23__z")}{unten()}</div>',
  ".f23__b{padding-top:clamp(50px,5vw,80px)}.f23__g{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:center;padding-bottom:clamp(40px,4vw,60px)}.f23__t{margin-top:30px;max-width:560px}.f23__bi{aspect-ratio:4/5;max-height:600px}.f23__z{padding-bottom:30px}@media (max-width:900px){.f23__g{grid-template-columns:1fr}}")

# 24 Nur Typografie: Satz gross, Marke, drei Zeilen, viel Luft
V(24, "Nur Typografie", "F--dunkel tapete", f'<div class="bahn f24__b"><p class="Fst">Du lädst ein. <em>Ich führe den Abend.</em></p>{marke(True, "Fm--mitte f24__m")}{zeile(KONTAKT, "f24__z")}{zeile(SEITEN, "f24__z")}{unten("f24__u")}</div>',
  ".f24__b{padding-top:clamp(90px,9vw,140px);display:flex;flex-direction:column;align-items:center}.f24__m{margin-top:clamp(50px,5vw,80px)}.f24__z{justify-content:center;margin-top:22px}.f24__u{width:100%;margin-top:clamp(50px,5vw,80px);justify-content:center;text-align:center}")

# 25 Hell: drei Spalten links, Foto als vierte Spalte
V(25, "Foto als vierte Spalte", "F--hell tap-h", f'<div class="bahn f25__b"><div class="f25__g">{spalten([C_MARKE, C_LEIST, C_KONTAKT, C_SEITEN], "f25__s")}{bild("bilder/p132.jpg", "Ein Glas im Kerzenlicht", "f25__bi")}</div>{unten()}</div>',
  ".f25__b{padding-top:clamp(50px,5vw,80px)}.f25__g{display:grid;grid-template-columns:1fr auto;gap:clamp(30px,4vw,70px);align-items:center;padding-bottom:clamp(30px,3vw,50px)}.f25__s{grid-template-columns:1.3fr 1fr 1fr 1fr;padding:0}.f25__bi{width:clamp(200px,20vw,300px);aspect-ratio:3/4}@media (max-width:900px){.f25__g{grid-template-columns:1fr}.f25__bi{width:100%;aspect-ratio:4/3}}")

# 26 Belege mit Dokumenten: Zertifikat und Diplom als kleine Bilder neben den Abschlüssen
V(26, "Belege mit Dokumenten", "F--dunkel tapete", f'<div class="bahn f26__b"><div class="f26__e" data-gruppe><a class="f26__d" href="{L("ueber-mich.html")}">{bild("bilder/diplom.jpg", "Diplom Gastronomiebetriebswirtin", "", "50% 20%")}<b>Gastronomie­betriebswirtin</b><small>{kw("IST-Studieninstitut · DEHOGA · 2025")}</small></a><a class="f26__d" href="{L("ueber-mich.html")}">{bild("bilder/zertifikat.jpg", "Zertifikat Wein-Events", "", "50% 15%")}<b>Wein-Events</b><small>{kw("Deutsches Weininstitut · 2025")}</small></a><div class="f26__d f26__seit"><b>Seit 2009</b><small>{kw("in der gehobenen Gastronomie")}</small><p>{e(SATZ)}</p></div></div>{spalten([C_MARKE, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f26__b{padding-top:clamp(50px,5vw,80px)}.f26__e{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(16px,2vw,30px);padding-bottom:clamp(40px,4vw,60px);border-bottom:1px solid var(--li)}.f26__d{display:flex;flex-direction:column;gap:6px}.f26__d .bi{aspect-ratio:4/3;margin-bottom:12px}.f26__d b{font-family:var(--serif);font-weight:400;font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.15}.f26__d small{color:var(--sand)}.f26__seit{justify-content:flex-end}.f26__seit p{margin-top:14px;color:var(--mut)}.f26 .Fs{grid-template-columns:1.4fr 1fr 1fr 1fr}@media (max-width:900px){.f26__e{grid-template-columns:1fr}}")

# 27 Berry: Marke mittig in Sand, Kontakt als drei grosse Felder, dunkle Schlusszeile
V(27, "Berry, drei Felder", "F--berry", f'<div class="bahn f27__b">{marke(True, "Fm--mitte f27__m")}<div class="f27__f" data-gruppe><a href="{MAIL}"><small>{kw("Schreiben")}</small><b>Strelowangelina@gmx.de</b></a><a href="{IG}"><small>{kw("Folgen")}</small><b>Instagram</b></a><a href="{CAL}"><small>{kw("Kennenlernen")}</small><b>Virtueller Kaffee</b></a></div>{zeile(SEITEN, "f27__z")}</div><div class="f27__u"><div class="bahn">{unten("Fu--band")}</div></div>',
  ".f27__b{padding-top:clamp(60px,6vw,90px)}.f27__m{width:100%}.f27__m .Fm__w{color:var(--sand-h)}.f27__f{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:clamp(40px,4vw,60px);border-block:1px solid var(--li)}.f27__f a{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:clamp(26px,3vw,40px) 16px}.f27__f a+a{border-left:1px solid var(--li)}.f27__f b{font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,1.9vw,1.9rem);line-height:1.1}.f27__z{justify-content:center;margin:30px 0 clamp(40px,4vw,60px)}.f27__u{background:#2E1119}@media (max-width:900px){.f27__f{grid-template-columns:1fr}.f27__f a+a{border-left:0;border-top:1px solid var(--li)}}")

# 28 Helle Karte links mit Marke und Kontakt, rechts die Spalten auf Dunkel
V(28, "Karte links", "F--dunkel tapete", f'<div class="bahn f28__b"><div class="f28__g"><div class="f28__k">{marke(True)}{tab(TAB[:3], "f28__t")}<div class="Fkn f28__kn">{kn("Abend anfragen", "#anfrage")}</div></div>{spalten([C_LEIST, C_SEITEN], "f28__s")}</div>{unten()}</div>',
  ".f28__b{padding-top:clamp(50px,5vw,80px)}.f28__g{display:grid;grid-template-columns:1.1fr 1fr;gap:clamp(30px,5vw,80px);align-items:start;padding-bottom:clamp(40px,4vw,60px)}.f28__k{padding:clamp(28px,3vw,44px);border-radius:var(--r);background:var(--creme);color:var(--tinte);--li:var(--linie-h);--ak:var(--berry);--mut:color-mix(in srgb,var(--tinte) 66%,transparent);box-shadow:var(--schatten)}.f28__t{margin-top:24px}.f28__kn{margin-top:24px}.f28__s{grid-template-columns:1fr 1fr;padding-top:10px}@media (max-width:900px){.f28__g{grid-template-columns:1fr}}")

# 29 Hell: Wortmarke gross links, Spalten rechts, Belege darunter
V(29, "Wortmarke gross, hell", "F--hell tap-h", f'<div class="bahn f29__b"><div class="f29__g"><div class="f29__m">{WM("f29__w")}{ZL("f29__z")}<p class="Fm__s">{e(SATZ)}</p></div>{spalten([C_LEIST, C_KONTAKT, C_SEITEN], "f29__s")}</div>{ehre()}{unten("f29__u")}</div>',
  ".f29__b{padding-top:clamp(60px,6vw,90px)}.f29__g{display:grid;grid-template-columns:1.1fr 1.4fr;gap:clamp(30px,5vw,80px);align-items:start;padding-bottom:clamp(40px,4vw,60px)}.f29__w{width:100%;max-width:520px;height:auto}.f29__z{width:200px;height:auto;margin-top:10px;color:var(--berry)}.f29__s{grid-template-columns:repeat(3,minmax(0,1fr));padding:0}.f29__u{border-top:0;padding-top:30px}@media (max-width:900px){.f29__g{grid-template-columns:1fr}}")

# 30 Bild als Grund: das Wohnzimmer in Schwarzweiss, abgedunkelt, darauf Marke und Spalten
V(30, "Bild als Grund", "F--dunkel", f'<div class="f30__bi"><img src="{P}bilder/p155.jpg" alt="Der Abend im Wohnzimmer" loading="eager" decoding="async"></div><div class="bahn f30__b">{marke(True, "Fm--mitte f30__m")}{spalten([C_ORT, C_LEIST, C_SEITEN, C_KONTAKT])}{unten()}</div>',
  ".f30{position:relative;overflow:hidden}.f30__bi{position:absolute;inset:0}.f30__bi img{width:100%;height:100%;object-fit:cover;object-position:50% 40%}.js .f30 .f30__bi img{transform:scale(1.1);transition:transform 2.8s var(--e1)}.js .f30.da .f30__bi img{transform:none}.f30__bi::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,10,11,.82),rgba(12,10,11,.9))}.f30__b{position:relative;z-index:1;padding-top:clamp(60px,6vw,90px)}.f30__m{width:100%}.f30 .Fs{margin-top:clamp(30px,3vw,50px);border-top:1px solid var(--li)}")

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
