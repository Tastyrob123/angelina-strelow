#!/usr/bin/env python3
"""Angelina Strelow · Fuss · 15 Fassungen (05.11.2026, Robert: «Gib mir 15 alternative Visualisierungsmöglichkeiten für den footer»).
Jede Fassung = Kopie der echten Startseite, nur der Fuss getauscht. 00 = heute. Wechsel mit ← →, man landet unten am Fuss.
python3 bau.py  →  00.html … 15.html   ·   http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fuss-15/01.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "index.html").read_text()
assert len(I) > 10000
FU = re.search(r'<footer class="fu tap-h">.*?</footer>', I, re.S)
P = "../../"

# Pfade der Startseite auf den Unterordner umbiegen
def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s

MAIL = "mailto:Strelowangelina@gmx.de"
IG = "https://www.instagram.com/by.angelina.strelow/"
CAL = "https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee"
SATZ = "Private Gastgeberin für kleine Abende in Köln und Umgebung."
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
KONTAKT = [("Strelowangelina@gmx.de", MAIL), ("Instagram", IG), ("Kennenlernen", CAL)]
SEITEN = [("Leistungen", P + "leistungen.html"), ("Über mich", P + "ueber-mich.html"), ("Stimmen", P + "stimmen.html"), ("Impressum", P + "impressum.html"), ("Datenschutz", P + "datenschutz.html")]
RECHT = [("Impressum", P + "impressum.html"), ("Datenschutz", P + "datenschutz.html")]
NAV = [("Leistungen", P + "leistungen.html"), ("Der Abend", P + "index.html#abend"), ("Über mich", P + "ueber-mich.html"), ("Stimmen", P + "stimmen.html")]

def e(t): return html.escape(t)
def kw(t): return f'<span class="kw">{e(t)}</span>'
def sym(n, kl, vb, label=""):
    a = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg class="{kl}" viewBox="{vb}" fill="currentColor"{a}><use href="#{n}"/></svg>'
def SG(kl): return sym("siegel", kl, "0 0 691 956")
def WM(kl): return sym("wortmarke", kl, "0 0 3044 660", "Angelina Strelow")
def ZL(kl): return sym("zeile", kl, "0 0 2004 274", "Exklusive Gastgeberin")
def FL(kl): return sym("fliege", kl, "0 0 427 1083")
def kn(t, href, kl=""): return f'<a class="kn {kl}" href="{href}"><span>{kw(t)}</span><i>{PF}</i></a>'
def zeile(links, kl=""): return f'<p class="fz {kl}">' + "<span>·</span>".join(f'<a href="{h}">{e(t)}</a>' for t, h in links) + "</p>"
def bild(b, alt, kl="", lage="50% 50%"):
    return f'<figure class="bi {kl}"><img src="{P}{b}" alt="{e(alt)}" loading="lazy" decoding="async" style="object-position:{lage}"></figure>'
def tab(rows, kl=""):
    return f'<dl class="ft {kl}">' + "".join(f'<div><dt>{kw(a)}</dt><dd><a href="{h}">{e(b)}</a></dd></div>' for a, b, h in rows) + "</dl>"

KT = [("Schreiben", "Strelowangelina@gmx.de", MAIL), ("Folgen", "@by.angelina.strelow", IG), ("Kennenlernen", "Virtueller Kaffee, 20 Minuten", CAL)]
GEMEIN = """
.fz{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;color:color-mix(in srgb,currentColor 78%,transparent)}
.fz a{border-bottom:1px solid var(--linie-h)}.dunkel .fz a{border-bottom-color:var(--linie-d)}
.fz--klein{font-size:.86rem}
.ft{display:grid;gap:0}.ft>div{display:flex;flex-direction:column;gap:4px;padding:14px 0;border-top:1px solid var(--linie-h)}.ft>div:last-child{border-bottom:1px solid var(--linie-h)}
.dunkel .ft>div{border-color:var(--linie-d)}
.ft dt{color:var(--berry)}.dunkel .ft dt{color:var(--sand)}
.ft dd a{font-family:var(--serif);font-size:clamp(1.15rem,1.5vw,1.5rem);line-height:1.2}
.fu{text-align:left}
.fu.tapete{background-color:var(--night);color:var(--weiss)}
"""

F = []

# 1 Die Einladungskarte: dunkle Tapete, darauf eine breite helle Karte wie die Karte im Abschnitt «Kaum sitzt du», links die Marke, rechts die Wege
F.append((1, "Einladungskarte", f'''<footer class="fu f1 tapete dunkel"><div class="in">
  <div class="f1__k" data-gruppe>
    <div class="f1__m">{SG("f1__sg")}{WM("f1__w")}{ZL("f1__z")}<p class="f1__s">{e(SATZ)}</p>{kn("Abend anfragen", "#anfrage")}</div>
    <div class="f1__r">{tab(KT)}<nav class="f1__n">{"".join(f'<a href="{h}">{e(t)}</a>' for t, h in NAV)}</nav></div>
  </div>
  {zeile(RECHT, "fz--klein f1__u")}
</div></footer>''', """
.f1{padding:clamp(70px,7vw,120px) 0 clamp(36px,4vw,60px)}
.f1__k{display:grid;grid-template-columns:1.05fr 1fr;gap:clamp(34px,5vw,90px);padding:clamp(34px,4vw,64px);border-radius:var(--r);background:var(--creme);color:var(--tinte);box-shadow:var(--schatten)}
.f1__sg{width:52px;height:auto;color:var(--berry)}.f1__w{width:min(360px,80%);height:auto;margin-top:20px}.f1__z{width:190px;height:auto;margin-top:10px;color:var(--berry)}
.f1__s{margin-top:24px;max-width:36ch;color:color-mix(in srgb,var(--tinte) 76%,transparent)}.f1__m .kn{margin-top:26px}
.f1__r{display:flex;flex-direction:column;justify-content:space-between;gap:30px}.f1__r .ft dt,.f1__r .ft>div{color:var(--berry);border-color:var(--linie-h)}
.f1__n{display:flex;flex-wrap:wrap;gap:8px 22px;font-size:.92rem}.f1__n a{border-bottom:1px solid var(--linie-h)}
.f1__u{margin-top:28px;color:var(--sand)}
@media (max-width:900px){.f1__k{grid-template-columns:1fr}}
"""))

# 2 Der letzte Satz: dunkle Bühne, ihr Satz gross wie ein Kapitelkopf, darunter die Knöpfe, ganz unten die feine Zeile
F.append((2, "Letzter Satz", f'''<footer class="fu f2 tapete dunkel"><div class="in f2__in">
  <div class="f2__o" data-gruppe>
    {SG("f2__sg")}<p class="kap">{kw("Du lädst ein.")}</p>
    <h2 class="f2__t"><span class="z"><span>Ich führe</span></span><span class="z"><span><em>deinen Abend.</em></span></span></h2>
    <div class="knr knr--mitte">{kn("Abend anfragen", "#anfrage", "kn--hell")}{kn("Kennenlernen", CAL)}</div>
  </div>
  <div class="f2__u">{WM("f2__w")}{zeile(KONTAKT)}{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.f2{padding:clamp(90px,9vw,150px) 0 clamp(40px,4vw,60px)}
.f2__o{display:flex;flex-direction:column;align-items:center;text-align:center}
.f2__sg{width:clamp(48px,4vw,62px);height:auto;color:var(--sand);margin-bottom:22px}
.f2__t{font-family:var(--serif);font-weight:400;font-size:clamp(3rem,6vw,6.4rem);line-height:1.02;margin-top:16px;color:var(--weiss)}.f2__t em{color:var(--sand);display:block}
.f2__u{display:flex;flex-direction:column;align-items:center;gap:14px;margin-top:clamp(70px,8vw,120px);padding-top:34px;border-top:1px solid var(--linie-d)}
.f2__w{width:200px;height:auto;color:var(--sand);margin-bottom:8px}
"""))

# 3 Das Porträt bleibt: links ihr Schwarzweiss-Porträt mit dem Glas, rechts Marke und die Wege als Tabelle
F.append((3, "Porträt bleibt", f'''<footer class="fu f3 tap-h"><div class="in f3__in" data-gruppe>
  {bild("filme/portraet.jpg", "Angelina Strelow im Smoking, ein Glas in der Hand", "f3__b", "50% 30%")}
  <div class="f3__t">{SG("f3__sg")}{WM("f3__w")}{ZL("f3__z")}<p class="f3__s">{e(SATZ)}</p>{tab(KT)}<nav class="f3__n">{"".join(f'<a href="{h}">{e(t)}</a>' for t, h in NAV + RECHT)}</nav></div>
</div></footer>''', """
.f3{padding:clamp(80px,8vw,130px) 0}
.f3__in{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);gap:clamp(30px,5vw,90px);align-items:center}
.f3__b{aspect-ratio:4/5;max-height:640px}
.f3__sg{width:52px;height:auto;color:var(--berry)}.f3__w{width:min(380px,80%);height:auto;margin-top:22px}.f3__z{width:200px;height:auto;margin-top:10px;color:var(--berry)}
.f3__s{margin-top:24px;max-width:40ch;color:color-mix(in srgb,var(--tinte) 76%,transparent)}.f3__t .ft{margin-top:30px;max-width:520px}
.f3__n{display:flex;flex-wrap:wrap;gap:8px 22px;margin-top:28px;font-size:.92rem}.f3__n a{border-bottom:1px solid var(--linie-h)}
@media (max-width:900px){.f3__in{grid-template-columns:1fr}.f3__b{max-height:520px}}
"""))

# 4 Berry: eine Fläche in ihrem Weinrot, die Wortmarke gross in Sand, sonst nur die Zeilen
F.append((4, "Berry", f'''<footer class="fu f4 dunkel"><div class="in f4__in" data-gruppe>
  {SG("f4__sg")}{WM("f4__w")}{ZL("f4__z")}
  <div class="f4__u"><p class="f4__s">{e(SATZ)}</p>{zeile(KONTAKT)}{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.f4{background:linear-gradient(180deg,#5A2838,var(--berry) 55%,#3A1823);color:var(--sand);padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px);box-shadow:inset 0 1px 0 rgba(255,255,255,.12)}
.f4__in{display:flex;flex-direction:column;align-items:center;text-align:center}
.f4__sg{width:56px;height:auto;color:var(--sand)}.f4__w{width:min(1000px,88%);height:auto;margin-top:30px;color:var(--sand-h)}.f4__z{width:min(300px,50%);height:auto;margin-top:18px;color:var(--sand)}
.f4__u{display:flex;flex-direction:column;align-items:center;gap:12px;width:100%;margin-top:clamp(50px,6vw,90px);padding-top:30px;border-top:1px solid rgba(225,207,197,.28)}
.f4__s{color:var(--sand-h)}.f4 .fz{color:var(--sand)}.f4 .fz a{border-bottom-color:rgba(225,207,197,.4)}
"""))

# 5 Drei Bilder mit Schildern: die drei Wege als grosse Fotos, jedes mit dem feinen Schild wie die Bildzeilen der Seite
F.append((5, "Drei Bilder", f'''<footer class="fu f5 tap-h"><div class="in">
  <header class="ko">{SG("ko__sg")}<p class="kap">{kw("Bleib in Verbindung")}</p><h2 class="t2"><span class="z"><span>Drei Wege</span></span><span class="z"><span><em>zu mir.</em></span></span></h2></header>
  <div class="f5__g" data-gruppe>
    <a class="bi f5__b" href="{MAIL}"><img src="{P}bilder/p132.jpg" alt="Ein Glas im Kerzenlicht" loading="lazy" decoding="async"><figcaption>{kw("Schreib mir · Strelowangelina@gmx.de")}</figcaption></a>
    <a class="bi f5__b" href="{IG}"><img src="{P}filme/wein.jpg" alt="Fliege und weisser Handschuh" loading="lazy" decoding="async" style="object-position:50% 35%"><figcaption>{kw("Instagram · by.angelina.strelow")}</figcaption></a>
    <a class="bi f5__b" href="{CAL}"><img src="{P}bilder/p140.jpg" alt="Angelina serviert am Tisch" loading="lazy" decoding="async" style="object-position:50% 20%"><figcaption>{kw("Kennenlernen · Virtueller Kaffee")}</figcaption></a>
  </div>
  <div class="f5__u">{WM("f5__w")}{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.f5{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.f5__g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,20px)}
.f5__b{display:block;aspect-ratio:4/5;max-height:560px;width:100%}
.f5__b figcaption{left:50%;transform:translateX(-50%);white-space:nowrap;bottom:18px}
.f5__u{display:flex;flex-direction:column;align-items:center;gap:16px;margin-top:clamp(50px,5vw,80px)}
.f5__w{width:220px;height:auto}
@media (max-width:900px){.f5__g{grid-template-columns:1fr}.f5__b{aspect-ratio:4/3}}
"""))

# 6 Die Tafel: dunkel, drei Felder mit feinen Linien wie die Belege unter «Über mich», die Wege gross in Della Respira
F.append((6, "Tafel in drei Feldern", f'''<footer class="fu f6 tapete dunkel"><div class="in f6__in">
  <div class="f6__m" data-gruppe>{SG("f6__sg")}{WM("f6__w")}{ZL("f6__z")}</div>
  <div class="f6__t" data-gruppe>
    <a href="{MAIL}"><small>{kw("Schreiben")}</small><b>Strelowangelina@gmx.de</b></a>
    <a href="{IG}"><small>{kw("Folgen")}</small><b>Instagram</b></a>
    <a href="{CAL}"><small>{kw("Kennenlernen")}</small><b>Virtueller Kaffee</b></a>
  </div>
  <div class="f6__u"><p class="f6__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.f6{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.f6__m{display:flex;flex-direction:column;align-items:center;text-align:center}
.f6__sg{width:52px;height:auto;color:var(--sand)}.f6__w{width:min(420px,80%);height:auto;margin-top:22px;color:var(--weiss)}.f6__z{width:200px;height:auto;margin-top:10px;color:var(--sand)}
.f6__t{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));margin-top:clamp(50px,5vw,80px);border-block:1px solid var(--linie-d)}
.f6__t a{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding:clamp(30px,3vw,44px) 16px;transition:background-color .4s}
.f6__t a+a{border-left:1px solid var(--linie-d)}.f6__t a:hover{background:rgba(225,207,197,.06)}
.f6__t small{color:var(--sand)}.f6__t b{font-family:var(--serif);font-weight:400;font-size:clamp(1.3rem,2vw,2rem);line-height:1.1;color:var(--weiss)}
.f6__u{display:flex;flex-direction:column;align-items:center;gap:12px;margin-top:clamp(40px,4vw,60px);text-align:center}.f6__s{color:var(--sand)}
@media (max-width:900px){.f6__t{grid-template-columns:1fr}.f6__t a+a{border-left:0;border-top:1px solid var(--linie-d)}}
"""))

# 7 Karte in der Bildwand: wie die Ablauf-Karte, Fuge in Berry, links und rechts Fotos vom Abend, in der Mitte die Marke
F.append((7, "Karte in der Bildwand", f'''<footer class="fu f7 tapete dunkel"><div class="in">
  <div class="mw f7__mw" data-gruppe>
    {bild("bilder/p136.jpg", "Angelina schenkt am Tisch ein", "mw__1", "50% 30%")}{bild("bilder/p132.jpg", "Ein Glas im Kerzenlicht", "mw__2")}
    <div class="mw__k f7__k">{SG("mw__sg")}{WM("f7__w")}{ZL("f7__z")}<p class="f7__s">{e(SATZ)}</p>{tab(KT)}{kn("Abend anfragen", "#anfrage")}</div>
    {bild("bilder/p140.jpg", "Angelina serviert", "mw__3", "50% 20%")}{bild("bilder/p155.jpg", "Der Abend im Wohnzimmer", "mw__4")}
  </div>
  {zeile(SEITEN, "fz--klein f7__u")}
</div></footer>''', """
.f7{padding:clamp(70px,7vw,120px) 0 clamp(36px,4vw,60px)}
.f7__k{justify-content:center}.f7__w{width:min(320px,86%);height:auto;margin-top:20px}.f7__z{width:180px;height:auto;margin-top:10px;color:var(--berry)}
.f7__s{margin-top:22px;max-width:30ch;color:color-mix(in srgb,var(--tinte) 76%,transparent)}
.f7__k .ft{width:100%;margin-top:24px;text-align:left}.f7__k .ft>div{align-items:flex-start}.f7__k .kn{margin-top:26px}
.f7__u{margin-top:30px;color:var(--sand)}
@media (max-width:900px){.f7__mw{grid-template-columns:1fr 1fr;grid-template-rows:auto}.f7__mw .mw__k{grid-column:1/3;grid-row:1}.f7__mw .mw__1,.f7__mw .mw__2,.f7__mw .mw__3,.f7__mw .mw__4{grid-column:auto;grid-row:auto}.f7__mw .bi{min-height:50vw}}
"""))

# 8 Zwei Hälften: links Night mit der Marke, rechts Papier mit den Seiten als grosse Zeilen mit Pfeil-Knauf
F.append((8, "Zwei Hälften", f'''<footer class="fu f8"><div class="f8__in">
  <div class="f8__l tapete dunkel"><div data-gruppe>{SG("f8__sg")}{WM("f8__w")}{ZL("f8__z")}<p class="f8__s">{e(SATZ)}</p>{zeile(KONTAKT, "f8__k")}</div></div>
  <div class="f8__r tap-h"><nav class="f8__n" data-gruppe>{"".join(f'<a href="{h}"><span>{e(t)}</span><i>{PF}</i></a>' for t, h in NAV + [("Kennenlernen", CAL)])}</nav>{zeile(RECHT, "fz--klein f8__u")}</div>
</div></footer>''', """
.f8{padding:0}
.f8__in{display:grid;grid-template-columns:1fr 1fr}
.f8__l,.f8__r{padding:clamp(70px,7vw,120px) var(--rand);display:flex;flex-direction:column;justify-content:center}
.f8__l>div{display:flex;flex-direction:column;align-items:flex-start;max-width:520px;margin-left:auto;padding-right:clamp(20px,4vw,80px)}
.f8__sg{width:52px;height:auto;color:var(--sand)}.f8__w{width:min(360px,90%);height:auto;margin-top:22px;color:var(--weiss)}.f8__z{width:190px;height:auto;margin-top:10px;color:var(--sand)}
.f8__s{margin-top:24px;color:var(--sand)}.f8__k{justify-content:flex-start;margin-top:16px;color:var(--sand)}
.f8__n{display:flex;flex-direction:column;max-width:520px;width:100%;margin-right:auto;padding-left:clamp(20px,4vw,80px)}
.f8__n a{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:16px 0;border-bottom:1px solid var(--linie-h);font-family:var(--serif);font-size:clamp(1.4rem,2vw,2rem);line-height:1.1}
.f8__n a:first-child{border-top:1px solid var(--linie-h)}
.f8__n i{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;flex:none;background:linear-gradient(180deg,var(--berry-h),var(--berry));color:var(--sand);box-shadow:inset 0 1px 0 rgba(255,255,255,.2),0 8px 16px -8px rgba(73,32,45,.8);transition:transform .5s var(--e1)}
.f8__n svg{width:13px;height:13px;stroke:currentColor;fill:none;stroke-width:1.4}.f8__n a:hover i{transform:translateX(4px)}
.f8__u{justify-content:flex-start;max-width:520px;margin:26px auto 0 0;padding-left:clamp(20px,4vw,80px)}
@media (max-width:900px){.f8__in{grid-template-columns:1fr}.f8__l>div,.f8__n,.f8__u{margin:0;padding:0;max-width:none}.f8__u{margin-top:26px}}
"""))

# 9 Kaffee zuerst: ein Kapitelkopf als Einladung zum Kennenlernen, darunter eine schmale Fusszeile
F.append((9, "Kaffee zuerst", f'''<footer class="fu f9 tap-h"><div class="in">
  <div class="f9__o" data-gruppe>
    {SG("f9__sg")}<p class="kap">{kw("Kennenlernen")}</p>
    <h2 class="f9__t"><span class="z"><span>Erst ein Kaffee,</span></span><span class="z"><span><em>dann dein Abend.</em></span></span></h2>
    <p class="f9__s">Zwanzig Minuten am Bildschirm: du erzählst von deinen Gästen, ich erzähle, wie ich deinen Abend führe.</p>
    {kn("Termin aussuchen", CAL)}
  </div>
  <div class="f9__u">{WM("f9__w")}<p class="f9__s2">{e(SATZ)}</p>{zeile(KONTAKT + SEITEN, "fz--klein f9__l")}</div>
</div></footer>''', """
.f9{padding:clamp(90px,9vw,150px) 0 clamp(36px,4vw,56px)}
.f9__o{display:flex;flex-direction:column;align-items:center;text-align:center}
.f9__sg{width:clamp(48px,4vw,62px);height:auto;color:var(--berry);margin-bottom:22px}
.f9__t{font-family:var(--serif);font-weight:400;font-size:clamp(2.8rem,5.4vw,5.6rem);line-height:1.02;margin-top:14px}.f9__t em{color:var(--berry);display:block}
.f9__s{max-width:52ch;margin-top:20px;font-size:clamp(1rem,1.15vw,1.12rem);line-height:1.75;color:color-mix(in srgb,var(--tinte) 80%,transparent)}.f9__o .kn{margin-top:30px}
.f9__u{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:24px;margin-top:clamp(70px,8vw,120px);padding-top:26px;border-top:1px solid var(--linie-h)}
.f9__w{width:150px;height:auto}.f9__s2{font-size:.9rem;color:color-mix(in srgb,var(--tinte) 66%,transparent)}.f9__l{justify-content:flex-end}
@media (max-width:900px){.f9__u{grid-template-columns:1fr;justify-items:center;text-align:center}.f9__l{justify-content:center}}
"""))

# 10 Die Fliege: ihr Zeichen gross in der Mitte, links die Wege zu ihr, rechts die Seiten
F.append((10, "Fliege in der Mitte", f'''<footer class="fu f10 tap-h"><div class="in f10__in" data-gruppe>
  <div class="f10__l"><p class="kap">{kw("Zu mir")}</p>{tab(KT, "f10__t")}</div>
  <div class="f10__m">{FL("f10__f")}{WM("f10__w")}{ZL("f10__z")}<p class="f10__s">{e(SATZ)}</p></div>
  <div class="f10__r"><p class="kap">{kw("Seiten")}</p><nav class="f10__n">{"".join(f'<a href="{h}">{e(t)}</a>' for t, h in NAV + RECHT)}</nav></div>
</div></footer>''', """
.f10{padding:clamp(80px,8vw,130px) 0}
.f10__in{display:grid;grid-template-columns:1fr auto 1fr;gap:clamp(30px,5vw,90px);align-items:center}
.f10__m{display:flex;flex-direction:column;align-items:center;text-align:center}
.f10__f{width:auto;height:clamp(160px,18vw,260px);color:var(--berry)}.f10__w{width:min(320px,80vw);height:auto;margin-top:26px}.f10__z{width:180px;height:auto;margin-top:10px;color:var(--berry)}
.f10__s{margin-top:22px;max-width:30ch;color:color-mix(in srgb,var(--tinte) 76%,transparent)}
.f10__t{margin-top:14px}.f10__r{text-align:right}
.f10__n{display:flex;flex-direction:column;align-items:flex-end;margin-top:14px}.f10__n a{padding:12px 0;border-top:1px solid var(--linie-h);width:100%;font-family:var(--serif);font-size:clamp(1.15rem,1.5vw,1.5rem);line-height:1.2}.f10__n a:last-child{border-bottom:1px solid var(--linie-h)}
@media (max-width:900px){.f10__in{grid-template-columns:1fr}.f10__r{text-align:left}.f10__n{align-items:flex-start}}
"""))

# 11 Nachschenken: ihre eigene Bewegung, das stehende Bild steigt beim Hereinkommen von unten herauf wie Wein ins Glas
F.append((11, "Nachschenken", f'''<footer class="fu f11 tapete dunkel"><div class="in f11__in" data-gruppe>
  <div class="f11__b"><figure class="bi f11__bi"><img src="{P}bilder/p132.jpg" alt="Ein Glas im Kerzenlicht" loading="lazy" decoding="async"></figure></div>
  <div class="f11__t">{SG("f11__sg")}{WM("f11__w")}{ZL("f11__z")}<p class="f11__s">{e(SATZ)}</p>{tab(KT)}<div class="knr">{kn("Abend anfragen", "#anfrage", "kn--hell")}</div>{zeile(SEITEN, "fz--klein f11__u")}</div>
</div></footer>''', """
.f11{padding:clamp(80px,8vw,130px) 0}
.f11__in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(30px,5vw,90px);align-items:center}
.f11__b{position:relative;overflow:hidden;border-radius:var(--r);aspect-ratio:4/5;max-height:620px;box-shadow:var(--schatten);background:var(--nacht2)}
.f11__bi{position:absolute;inset:0;box-shadow:none;border-radius:0}
.js .f11__in .f11__bi img{transform:translateY(100%);transition:transform 2.4s var(--e1) .2s}.js .f11__in.da .f11__bi img{transform:none}
.f11__sg{width:52px;height:auto;color:var(--sand)}.f11__w{width:min(380px,80%);height:auto;margin-top:22px;color:var(--weiss)}.f11__z{width:200px;height:auto;margin-top:10px;color:var(--sand)}
.f11__s{margin-top:24px;max-width:40ch;color:var(--sand)}.f11__t .ft{margin-top:28px;max-width:520px}.f11__t .ft dd a{color:var(--weiss)}
.f11__u{justify-content:flex-start;margin-top:30px;color:var(--sand)}
@media (max-width:900px){.f11__in{grid-template-columns:1fr}.f11__b{aspect-ratio:4/3}}
"""))

# 12 Die Leiste: wie die Anfrage-Leiste unter dem Auftakt, alle Wege in einer hellen Pille mit dem Knopf am Ende
F.append((12, "Leiste wie oben", f'''<footer class="fu f12 tap-h"><div class="in f12__in" data-gruppe>
  {SG("f12__sg")}{WM("f12__w")}{ZL("f12__z")}
  <div class="f12__l">
    <a href="{MAIL}"><small>{kw("Schreiben")}</small><b>Strelowangelina@gmx.de</b></a>
    <a href="{IG}"><small>{kw("Folgen")}</small><b>@by.angelina.strelow</b></a>
    <a href="{CAL}"><small>{kw("Kennenlernen")}</small><b>Virtueller Kaffee</b></a>
    {kn("Abend anfragen", "#anfrage")}
  </div>
  <p class="f12__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}
</div></footer>''', """
.f12{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.f12__in{display:flex;flex-direction:column;align-items:center;text-align:center}
.f12__sg{width:56px;height:auto;color:var(--berry)}.f12__w{width:min(320px,70vw);height:auto;margin-top:22px}.f12__z{width:180px;height:auto;margin-top:12px;color:var(--berry)}
.f12__l{display:grid;grid-template-columns:1.2fr 1fr 1fr auto;align-items:center;width:min(960px,100%);margin-top:clamp(36px,4vw,56px);padding:8px 8px 8px 0;border-radius:999px;background:var(--creme);box-shadow:0 30px 50px -24px rgba(18,10,14,.6),inset 0 0 0 1px var(--linie-h);text-align:left}
.f12__l a:not(.kn){display:flex;flex-direction:column;gap:2px;padding:6px 24px;border-right:1px solid var(--linie-h)}
.f12__l a:nth-child(3){border-right:0}.f12__l small{color:var(--berry)}.f12__l small .kw{font-size:.56rem}.f12__l b{font-weight:500;font-size:.98rem}
.f12__l .kn{margin-left:6px}
.f12__s{margin-top:34px;color:color-mix(in srgb,var(--tinte) 76%,transparent)}.f12 .fz{margin-top:8px}
@media (max-width:900px){.f12__l{grid-template-columns:1fr;border-radius:18px;padding:8px}.f12__l a:not(.kn){border-right:0;border-bottom:1px solid var(--linie-h);padding:10px 14px}.f12__l .kn{margin:8px auto 0}}
"""))

# 13 Bild als Grund: das Foto vom Abend als ganze Fläche, die Marke hell darauf, die Mitte dunkelt wie beim Fenster
F.append((13, "Bild als Grund", f'''<footer class="fu f13 dunkel" data-titel>
  <img class="f13__b" src="{P}bilder/p155.jpg" alt="Der Abend im Wohnzimmer" loading="lazy" decoding="async">
  <div class="in f13__in" data-gruppe>{SG("f13__sg")}{WM("f13__w")}{ZL("f13__z")}<p class="f13__s">{e(SATZ)}</p>{zeile(KONTAKT)}{zeile(SEITEN, "fz--klein")}</div>
</footer>''', """
.f13{position:relative;overflow:hidden;min-height:min(80vh,760px);display:grid;place-items:center;padding:clamp(90px,9vw,150px) 0;background:var(--night)}
.f13__b{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 40%}
.js .f13 .f13__b{transform:scale(1.1);transition:transform 2.8s var(--e1)}.js .f13.da .f13__b{transform:none}
.f13__in{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;text-align:center;color:var(--weiss)}
.f13__in::before{content:'';position:absolute;left:50%;top:50%;width:min(1100px,96vw);height:140%;transform:translate(-50%,-50%);background:radial-gradient(closest-side,rgba(12,10,11,.82),rgba(12,10,11,.5) 60%,transparent);z-index:-1}
.f13__sg{width:56px;height:auto;color:var(--sand)}.f13__w{width:min(420px,80vw);height:auto;margin-top:22px;color:var(--weiss)}.f13__z{width:200px;height:auto;margin-top:12px;color:var(--sand)}
.f13__s{margin-top:28px;color:var(--sand)}.f13 .fz{margin-top:10px;color:var(--sand)}.f13 .fz a{border-bottom-color:rgba(225,207,197,.4)}
"""))

# 14 Infozeile zum Schluss: der heutige Fuss, enger gefasst, darunter das Berry-Band wie unter dem Auftakt mit ihren Wegen
LB = "".join(f'<div class="iz__h"><span>{e(t)}</span><i></i></div>' for t in ["Strelowangelina@gmx.de", "Instagram · by.angelina.strelow", "Kennenlernen bei einem virtuellen Kaffee", "Köln und Umgebung", "Exklusive Gastgeberin"])
F.append((14, "Infozeile zum Schluss", f'''<footer class="fu f14 tap-h">
  <div class="in f14__in" data-gruppe>{SG("f14__sg")}{WM("f14__w")}{ZL("f14__z")}<p class="f14__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}</div>
  <div class="iz f14__iz" data-laufband><div class="iz__z">{LB}{LB}</div></div>
</footer>''', """
.f14{padding:clamp(80px,8vw,130px) 0 0}
.f14__in{display:flex;flex-direction:column;align-items:center;text-align:center;padding-bottom:clamp(60px,6vw,90px)}
.f14__sg{width:56px;height:auto;color:var(--berry)}.f14__w{width:min(300px,70vw);height:auto;margin-top:22px}.f14__z{width:180px;height:auto;margin-top:12px;color:var(--berry)}
.f14__s{margin-top:28px;color:color-mix(in srgb,var(--tinte) 76%,transparent)}.f14 .fz{margin-top:10px}
.f14__iz{padding:18px 0}.f14__iz .iz__h span{font-size:.7rem}
"""))

# 15 Visitenkarte: eine kleine helle Karte auf der dunklen Tapete, wie ihre Karte auf dem Tisch
F.append((15, "Visitenkarte", f'''<footer class="fu f15 tapete dunkel"><div class="in f15__in" data-gruppe>
  <div class="f15__k">{SG("f15__sg")}{WM("f15__w")}{ZL("f15__z")}<p class="f15__l"><a href="{MAIL}">Strelowangelina@gmx.de</a><span>·</span><a href="{IG}">Instagram</a><span>·</span><span>Köln</span></p></div>
  <p class="f15__s">{e(SATZ)}</p>
  <div class="knr knr--mitte">{kn("Kennenlernen", CAL, "kn--hell")}</div>
  {zeile(SEITEN, "fz--klein")}
</div></footer>''', """
.f15{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.f15__in{display:flex;flex-direction:column;align-items:center;text-align:center}
.f15__k{display:flex;flex-direction:column;align-items:center;justify-content:center;width:min(560px,100%);aspect-ratio:1.65;padding:30px;border-radius:14px;background:var(--creme) url(../../../marke/zeichen/tapete-hell-a.svg) 50% 0/224px auto;color:var(--tinte);box-shadow:0 60px 90px -40px rgba(0,0,0,.85),0 20px 40px -20px rgba(0,0,0,.5),inset 0 1px 0 #fff}
.f15__sg{width:40px;height:auto;color:var(--berry)}.f15__w{width:min(280px,70%);height:auto;margin-top:16px}.f15__z{width:150px;height:auto;margin-top:8px;color:var(--berry)}
.f15__l{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin-top:22px;padding-top:14px;border-top:1px solid var(--linie-h);width:70%;font-size:.86rem}
.f15__s{margin-top:34px;color:var(--sand)}.f15 .knr{margin-top:20px}.f15 .fz{margin-top:26px;color:var(--sand)}
@media (max-width:600px){.f15__k{aspect-ratio:auto}}
"""))

NAMEN = [(0, "Heute")] + [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")


def seite(nr, name, fu=None, css=""):
    if fu: fu = fu.replace('loading="lazy"', 'loading="eager"')
    s = I if fu is None else I[:FU.start()] + fu + I[FU.end():]
    s = umbiegen(s)
    s = s.replace("</head>", f'<style>{GEMEIN if fu else ""}{css}</style><link rel="stylesheet" href="varianten-nav.css?v={ST}"></head>', 1)
    s = s.replace("</body>", f'<p class="vschild"><b>{nr:02d} / {len(F):02d}</b><span>{html.escape(name)}</span><i>← →</i></p>'
                             f'<script>window.VARIANTEN={json.dumps(NAMEN, ensure_ascii=False)};window.VNR={nr};window.VORD=location.pathname.replace(/\\/[^\\/]*$/,"");'
                             f'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({{y:document.documentElement.scrollHeight}}));</script>'
                             f'<script src="varianten-nav.js?v={ST}"></script>'
                             '<script>setTimeout(function(){var f=document.querySelector("footer.fu");function pr(){if(f.getBoundingClientRect().top<innerHeight)[].forEach.call(f.querySelectorAll("[data-gruppe],[data-t],[data-titel]"),function(g){g.classList.add("da")})}pr();addEventListener("scroll",pr,{passive:true})},3000);</script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)


seite(0, "Heute")
for nr, name, fu, css in F:
    seite(nr, name, fu, css)
print("gebaut:", len(F) + 1)
