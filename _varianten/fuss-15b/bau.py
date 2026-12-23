#!/usr/bin/env python3
"""Angelina Strelow · Fuss · Runde 2, 15 Fassungen (05.11.2026, Robert zur ersten Runde: «Alle kacke gib mir nochmal neue»).
Die erste Runde waren Anordnungen von Marke und Zeilen. Jetzt ist jeder Fuss ein Gegenstand aus Angelinas Welt mit eigener
Bewegung beim Hereinkommen (nur transform/opacity, nach der Uhr, nie ans Scrollen gekoppelt): Garderobe, Tür, Umschlag,
Nachschenken, Gedeck, Prost, Gästebuch, Kerze, Stufen, Feed, Gast sein, Raute, drei Sätze, Tablett, Licht aus.
python3 bau.py → 00.html … 15.html · http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/fuss-15b/01.html"""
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
CAL = "https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee"
SATZ = "Private Gastgeberin für kleine Abende in Köln und Umgebung."
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
KONTAKT = [("Strelowangelina@gmx.de", MAIL), ("Instagram", IG), ("Kennenlernen", CAL)]
SEITEN = [("Leistungen", P + "leistungen.html"), ("Über mich", P + "ueber-mich.html"), ("Stimmen", P + "stimmen.html"), ("Impressum", P + "impressum.html"), ("Datenschutz", P + "datenschutz.html")]
KT = [("Schreiben", "Strelowangelina@gmx.de", MAIL), ("Folgen", "@by.angelina.strelow", IG), ("Kennenlernen", "Virtueller Kaffee", CAL)]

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
def img(b, alt, lage="50% 50%"): return f'<img src="{P}{b}" alt="{e(alt)}" loading="eager" decoding="async" style="object-position:{lage}">'
def titel(a, b, kl="gt"): return f'<h2 class="{kl}"><span class="z"><span>{e(a)}</span></span><span class="z"><span><em>{e(b)}</em></span></span></h2>'
def wege(kl=""):
    return f'<div class="gw {kl}">' + "".join(f'<a href="{h}"><small>{kw(a)}</small><b>{e(b)}</b></a>' for a, b, h in KT) + "</div>"

def bew(root, items, dur="1.8s"):
    """items: (selector, transform am Anfang, Verzögerung[, Dauer]) → kommt beim Hereinkommen an seinen Platz."""
    css = ""
    for it in items:
        sel, frm, dl = it[0], it[1], it[2]
        d = it[3] if len(it) > 3 else dur
        css += f".js .{root} {sel}{{transform:{frm};transition:transform {d} var(--e1) {dl}}}.js .{root}.da {sel}{{transform:none}}\n"
    return css

GEMEIN = """
.fu{text-align:left}
.fu.tapete{background-color:var(--night);color:var(--weiss)}
.fz{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;color:color-mix(in srgb,currentColor 78%,transparent)}
.fz a{border-bottom:1px solid var(--linie-h)}.dunkel .fz a{border-bottom-color:var(--linie-d)}
.fz--klein{font-size:.86rem}
.gt{font-family:var(--serif);font-weight:400;font-size:clamp(2.8rem,5.6vw,6rem);line-height:1.02;color:var(--tinte)}
.gt em{color:var(--berry);display:block}.dunkel .gt{color:var(--weiss)}.dunkel .gt em{color:var(--sand)}
.gw{display:flex;flex-wrap:wrap;gap:clamp(20px,3vw,48px)}
.gw a{display:flex;flex-direction:column;gap:4px}.gw small{color:var(--berry)}.dunkel .gw small{color:var(--sand)}
.gw b{font-family:var(--serif);font-weight:400;font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.2}
.gu{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px 30px;margin-top:clamp(50px,5vw,80px);padding-top:24px;border-top:1px solid var(--linie-h)}
.dunkel .gu{border-top-color:var(--linie-d)}
.gu .wm{width:150px;height:auto}
.js .fu .bi img{transform:scale(1.14);transition:transform 2.6s var(--e1) .2s}.js .fu.da .bi img{transform:none}
.js .fu [data-op]{opacity:0;transition:opacity 1.4s var(--e1) var(--v,0s)}.js .fu.da [data-op]{opacity:1}
"""

F = []

# 1 Die Garderobe: an der Leiste hängen drei Anhänger an Haken, sie pendeln beim Hereinkommen ein
F.append((1, "Die Garderobe", f'''<footer class="fu g1 tap-h" data-titel><div class="in">
  {titel("Bis zum", "nächsten Abend.")}
  <div class="g1__st"></div>
  <div class="g1__h">{"".join(f'<a class="g1__a" href="{h}" style="--i:{i}"><i></i><span class="g1__tag"><small>{kw(a)}</small><b>{e(b)}</b></span></a>' for i, (a, b, h) in enumerate(KT))}</div>
  <div class="gu">{WM("wm")}<p class="g1__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g1{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g1__st{height:16px;margin-top:clamp(40px,4vw,64px);border-radius:8px;background:linear-gradient(180deg,var(--berry-h),var(--berry) 60%,#3A1823);box-shadow:inset 0 1px 0 rgba(255,255,255,.22),0 14px 24px -14px rgba(73,32,45,.8)}
.g1__h{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));justify-items:center;padding:0 5%}
.g1__a{position:relative;display:flex;flex-direction:column;align-items:center;transform-origin:50% 0}
.g1__a i{display:block;width:2px;height:clamp(60px,7vw,110px);background:var(--tinte);opacity:.7}
.g1__a i::before{content:'';position:absolute;left:50%;top:-14px;width:14px;height:14px;margin-left:-7px;border-radius:50%;background:linear-gradient(180deg,#fff,var(--sand));box-shadow:0 2px 6px rgba(0,0,0,.3)}
.g1__tag{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;min-width:min(300px,28vw);padding:28px 26px 24px;border-radius:12px;background:var(--creme);color:var(--tinte);text-align:center;box-shadow:var(--schatten)}
.g1__tag::before{content:'';position:absolute;top:10px;left:50%;width:10px;height:10px;margin-left:-5px;border-radius:50%;background:var(--papier);box-shadow:inset 0 1px 2px rgba(0,0,0,.3)}
.g1__tag small{margin-top:8px;color:var(--berry)}.g1__tag b{font-family:var(--serif);font-weight:400;font-size:clamp(1.1rem,1.4vw,1.4rem);line-height:1.2}
.g1__s{color:color-mix(in srgb,var(--tinte) 70%,transparent);font-size:.95rem}
@media (max-width:900px){.g1__h{grid-template-columns:1fr;gap:30px}.g1__a i{height:40px}}
""" + bew("g1", [(".g1__a", "rotate(-16deg)", "calc(var(--i) * 160ms + .2s)", "2.4s")]).replace("var(--e1)", "cubic-bezier(.34,1.4,.64,1)")))

# 2 Die Tür geht auf: zwei helle Flügel mit Knauf öffnen sich, dahinter wartet sie mit Marke und Wegen
F.append((2, "Die Tür geht auf", f'''<footer class="fu g2 tapete dunkel" data-titel><div class="in"><div class="g2__r">
  <div class="g2__hinter">{SG("g2__sg")}{WM("g2__w")}{ZL("g2__z")}<p class="g2__s">{e(SATZ)}</p>{wege("g2__wege")}{zeile(SEITEN, "fz--klein")}</div>
  <div class="g2__fl g2__l"><i></i></div><div class="g2__fl g2__re"><i></i></div>
</div></div></footer>''', """
.g2{padding:clamp(60px,6vw,100px) 0}
.g2__r{position:relative;overflow:hidden;min-height:min(78vh,720px);border-radius:var(--r);background:var(--nacht2) url(../../../marke/zeichen/tapete-dunkel-a.svg) 50% 0/224px auto;box-shadow:var(--schatten)}
.g2__hinter{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:40px}
.g2__sg{width:56px;height:auto;color:var(--sand)}.g2__w{width:min(440px,76%);height:auto;margin-top:22px;color:var(--weiss)}.g2__z{width:210px;height:auto;margin-top:12px;color:var(--sand)}
.g2__s{margin-top:26px;color:var(--sand)}.g2__wege{justify-content:center;margin-top:30px;text-align:center}.g2__wege a{align-items:center}.g2 .fz{margin-top:30px;color:var(--sand)}
.g2__fl{position:absolute;top:0;bottom:0;width:50%;background:linear-gradient(90deg,var(--creme),var(--papier));box-shadow:0 0 60px rgba(0,0,0,.5)}
.g2__l{left:0;border-right:1px solid rgba(73,32,45,.25)}.g2__re{right:0}
.g2__fl i{position:absolute;top:50%;width:30px;height:30px;margin-top:-15px;border-radius:50%;background:linear-gradient(180deg,var(--berry-h),var(--berry));box-shadow:inset 0 1px 0 rgba(255,255,255,.25),0 6px 12px -6px rgba(0,0,0,.7)}
.g2__l i{right:28px}.g2__re i{left:28px}
""" + bew("g2", [(".g2__l", "translateX(0)", "0s"), (".g2__re", "translateX(0)", "0s")]).replace(".js .g2.da .g2__l{transform:none}", ".js .g2.da .g2__l{transform:translateX(-101%)}").replace(".js .g2.da .g2__re{transform:none}", ".js .g2.da .g2__re{transform:translateX(101%)}").replace("1.8s var(--e1) 0s", "2.6s var(--e1) .5s")))

# 3 Der Umschlag: «Du lädst ein.» — aus dem Umschlag gleitet ihre Karte mit Siegel und Wegen heraus
F.append((3, "Der Umschlag", f'''<footer class="fu g3 tapete dunkel" data-titel><div class="in g3__in">
  <div class="g3__t">{titel("Du lädst ein.", "Ich führe den Abend.")}<p class="g3__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein g3__l")}</div>
  <div class="g3__um"><i class="g3__klappe"></i><div class="g3__k">{SG("g3__sg")}{WM("g3__w")}{ZL("g3__z")}{wege("g3__wege")}</div><i class="g3__front"></i></div>
</div></footer>''', """
.g3{padding:clamp(80px,8vw,130px) 0}
.g3__in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}
.g3__s{margin-top:24px;max-width:36ch;color:var(--sand)}.g3__l{justify-content:flex-start;margin-top:30px;color:var(--sand)}
.g3__um{position:relative;height:clamp(420px,32vw,520px)}
.g3__klappe{position:absolute;left:0;right:0;bottom:36%;height:34%;background:var(--sand);clip-path:polygon(0 100%,100% 100%,50% 0);z-index:0;opacity:.9}
.g3__front{position:absolute;left:0;right:0;bottom:0;height:46%;border-radius:0 0 14px 14px;background:linear-gradient(180deg,var(--sand-h),var(--sand));z-index:2;box-shadow:0 40px 60px -30px rgba(0,0,0,.8)}
.g3__front::before{content:'';position:absolute;inset:0;background:linear-gradient(170deg,transparent 48%,rgba(73,32,45,.08) 49%,transparent 50%),linear-gradient(-170deg,transparent 48%,rgba(73,32,45,.08) 49%,transparent 50%)}
.g3__k{position:absolute;left:6%;right:6%;bottom:8%;z-index:1;display:flex;flex-direction:column;align-items:center;text-align:center;padding:clamp(26px,3vw,44px) 24px;border-radius:12px;background:var(--creme) url(../../../marke/zeichen/tapete-hell-a.svg) 50% 0/224px auto;color:var(--tinte);box-shadow:0 30px 50px -30px rgba(0,0,0,.7)}
.g3__sg{width:44px;height:auto;color:var(--berry)}.g3__w{width:min(300px,80%);height:auto;margin-top:16px}.g3__z{width:160px;height:auto;margin-top:8px;color:var(--berry)}
.g3__wege{justify-content:center;gap:18px 30px;margin-top:22px}.g3__wege a{align-items:center}.g3__wege small{color:var(--berry)}.g3__wege b{font-size:clamp(1rem,1.1vw,1.15rem)}
@media (max-width:900px){.g3__in{grid-template-columns:1fr}}
""" + bew("g3", [(".g3__k", "translateY(0)", "0s")]).replace(".js .g3.da .g3__k{transform:none}", ".js .g3.da .g3__k{transform:translateY(-52%)}").replace("1.8s var(--e1) 0s", "2.4s var(--e1) .6s")))

# 4 Nachschenken: die Fläche in Weinrot steigt von unten wie Wein ins Glas und hält knapp unter der Zeile
F.append((4, "Nachschenken", f'''<footer class="fu g4 tapete dunkel" data-titel>
  <div class="in g4__in">
    <div class="g4__o">{titel("Der Abend", "klingt aus.")}<p class="g4__s">{e(SATZ)}</p></div>
    <div class="g4__u"><div class="g4__wein"></div><div data-op style="--v:1.6s">{WM("g4__w")}</div><div data-op style="--v:1.8s">{wege("g4__wege")}</div><div data-op style="--v:2s">{zeile(SEITEN, "fz--klein")}</div></div>
  </div>
</footer>''', """
.g4{position:relative;overflow:hidden;padding:clamp(90px,9vw,150px) 0 0}
.g4__o{display:flex;flex-direction:column;align-items:center;text-align:center;padding-bottom:clamp(70px,9vh,120px)}.g4__o .gt em{display:inline}.g4__s{margin-top:20px;color:var(--sand)}
.g4__u{position:relative;display:flex;flex-direction:column;align-items:center;gap:26px;padding:clamp(60px,7vh,90px) 0 clamp(40px,4vw,60px);text-align:center;color:var(--sand)}
.g4__wein{position:absolute;left:50%;top:0;width:100vw;height:calc(100% + 300px);margin-left:-50vw;background:linear-gradient(180deg,#5A2838,var(--berry) 40%,#3A1823);transform-origin:50% 100%;box-shadow:inset 0 2px 0 rgba(255,255,255,.25)}
.g4__u>*{position:relative;z-index:1}
.g4__w{width:220px;height:auto;color:var(--sand-h)}.g4__wege{justify-content:center}.g4__wege a{align-items:center}.g4__wege small{color:var(--sand-h)}.g4 .fz{color:var(--sand)}.g4 .fz a{border-bottom-color:rgba(225,207,197,.4)}
""" + bew("g4", [(".g4__wein", "scaleY(0)", ".3s", "2.6s")])))

# 5 Das Gedeck: der Teller in der Mitte trägt die Marke, links und rechts liegen die Wege wie das Besteck
F.append((5, "Das Gedeck", f'''<footer class="fu g5 tap-h" data-titel><div class="in">
  <div class="g5__o">{titel("Dein Platz", "ist gedeckt.")}</div>
  <div class="g5__g">
    <div class="g5__li">{"".join(f'<a href="{h}"><small>{kw(a)}</small><b>{e(b)}</b></a>' for a, b, h in KT)}</div>
    <div class="g5__t">{SG("g5__sg")}{WM("g5__w")}{ZL("g5__z")}</div>
    <div class="g5__re">{"".join(f'<a href="{h}">{e(t)}</a>' for t, h in SEITEN)}</div>
  </div>
  <p class="g5__s">{e(SATZ)}</p>
</div></footer>''', """
.g5{padding:clamp(80px,8vw,130px) 0}
.g5__o{display:flex;flex-direction:column;align-items:center;text-align:center}.g5__o .gt em{display:inline}
.g5__g{display:grid;grid-template-columns:1fr auto 1fr;gap:clamp(24px,4vw,70px);align-items:center;margin-top:clamp(40px,4vw,70px)}
.g5__t{width:clamp(300px,32vw,460px);aspect-ratio:1;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:12%;background:var(--creme);box-shadow:var(--schatten),inset 0 0 0 14px var(--papier),inset 0 0 0 15px var(--linie-h)}
.g5__sg{width:44px;height:auto;color:var(--berry)}.g5__w{width:72%;height:auto;margin-top:16px}.g5__z{width:46%;height:auto;margin-top:8px;color:var(--berry)}
.g5__li{display:flex;flex-direction:column;align-items:flex-end;gap:18px;text-align:right}.g5__li a{display:flex;flex-direction:column;gap:3px}.g5__li small{color:var(--berry)}.g5__li b{font-family:var(--serif);font-weight:400;font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.2}
.g5__re{display:flex;flex-direction:column;gap:10px}.g5__re a{font-family:var(--serif);font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.2}
.g5__s{margin-top:clamp(40px,4vw,60px);text-align:center;color:color-mix(in srgb,var(--tinte) 70%,transparent)}
@media (max-width:900px){.g5__g{grid-template-columns:1fr;justify-items:center}.g5__li{align-items:center;text-align:center}.g5__re{align-items:center}}
""" + bew("g5", [(".g5__t", "scale(1.12)", ".2s", "2.2s"), (".g5__li", "translateX(-50px)", ".6s"), (".g5__re", "translateX(50px)", ".6s")])))

# 6 Prost: zwei hohe Gläser neigen sich beim Hereinkommen zueinander und stossen an
F.append((6, "Prost", f'''<footer class="fu g6 tapete dunkel" data-titel><div class="in g6__in">
  {titel("Auf deinen", "Abend.")}
  <div class="g6__gl"><figure class="bi g6__a">{img("bilder/p132.jpg", "Ein Glas im Kerzenlicht")}</figure><figure class="bi g6__b">{img("filme/rose.jpg", "Angelina mit einem Glas", "50% 30%")}</figure></div>
  <div class="g6__u">{WM("g6__w")}{wege("g6__wege")}{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g6{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g6__in{display:flex;flex-direction:column;align-items:center;text-align:center}.g6 .gt em{display:inline}
.g6__gl{display:flex;justify-content:center;align-items:flex-end;gap:0;margin-top:clamp(40px,4vw,70px);height:clamp(380px,40vw,560px)}
.g6__gl .bi{width:clamp(220px,23vw,330px);height:100%;box-shadow:0 40px 60px -30px rgba(0,0,0,.9)}
.g6__a{transform-origin:100% 100%;z-index:1}.g6__b{transform-origin:0 100%}
.js .g6.da .g6__a{transform:rotate(-7deg)}.js .g6.da .g6__b{transform:rotate(7deg)}
.g6__u{display:flex;flex-direction:column;align-items:center;gap:26px;margin-top:clamp(50px,5vw,80px)}
.g6__w{width:220px;height:auto;color:var(--sand)}.g6__wege{justify-content:center}.g6__wege a{align-items:center}.g6 .fz{color:var(--sand)}
""" + bew("g6", [(".g6__a", "rotate(-24deg) translateX(-40px)", ".2s", "2.4s"), (".g6__b", "rotate(24deg) translateX(40px)", ".2s", "2.4s")]).replace(".js .g6.da .g6__a{transform:none}", "").replace(".js .g6.da .g6__b{transform:none}", "")))

# 7 Das Gästebuch: ein aufgeschlagenes Buch, links die Stimme eines Gastgebers, rechts ihre Seite mit den Wegen; die rechte Seite klappt auf
F.append((7, "Das Gästebuch", f'''<footer class="fu g7 tapete dunkel" data-titel><div class="in">
  <div class="g7__o"><p class="kap">{kw("Aus dem Gästebuch")}</p></div>
  <div class="g7__b">
    <div class="g7__s g7__sl"><p class="g7__q">«Fachlich kompetent, unterstützt unaufdringlich, <em>natürliche Freundlichkeit.»</em></p><p class="g7__von">{kw("Gastgeber nach ihrem Abend · Mai 2026")}</p></div>
    <div class="g7__s g7__sr">{SG("g7__sg")}{WM("g7__w")}{ZL("g7__z")}{wege("g7__wege")}</div>
  </div>
  <div class="gu"><p class="g7__satz">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g7{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g7__o{display:flex;justify-content:center}.g7__o .kap{color:var(--sand)}
.g7__b{display:grid;grid-template-columns:1fr 1fr;margin-top:clamp(30px,3vw,50px);perspective:1800px}
.g7__s{min-height:clamp(380px,34vw,520px);padding:clamp(34px,4vw,64px);background:var(--creme);color:var(--tinte);display:flex;flex-direction:column;justify-content:center}
.g7__sl{border-radius:14px 2px 2px 14px;background:linear-gradient(90deg,var(--creme) 88%,#E6DCD6);box-shadow:0 40px 60px -30px rgba(0,0,0,.9)}
.g7__sr{border-radius:2px 14px 14px 2px;background:linear-gradient(90deg,#E6DCD6,var(--creme) 12%) ,var(--creme);transform-origin:0 50%;align-items:center;text-align:center;box-shadow:0 40px 60px -30px rgba(0,0,0,.9)}
.g7__q{font-family:var(--serif);font-size:clamp(1.8rem,2.8vw,3rem);line-height:1.15}.g7__q em{color:var(--berry)}
.g7__von{margin-top:22px;color:var(--berry)}
.g7__sg{width:48px;height:auto;color:var(--berry)}.g7__w{width:min(320px,80%);height:auto;margin-top:18px}.g7__z{width:170px;height:auto;margin-top:8px;color:var(--berry)}
.g7__wege{justify-content:center;margin-top:28px}.g7__wege a{align-items:center}.g7__wege small{color:var(--berry)}
.g7__satz{color:var(--sand);font-size:.95rem}.g7 .fz{color:var(--sand)}
@media (max-width:900px){.g7__b{grid-template-columns:1fr}.g7__sl,.g7__sr{border-radius:14px}}
""" + bew("g7", [(".g7__sr", "rotateY(-70deg)", ".4s", "2.4s")])))

# 8 Die Kerze im Dunkeln: ein hohes Bild in der Mitte mit warmem Licht dahinter, es steigt wie Wein ins Glas; die Wege links, die Seiten rechts
F.append((8, "Die Kerze im Dunkeln", f'''<footer class="fu g8 tapete dunkel" data-titel><div class="in">
  <div class="g8__o">{titel("Bis die letzte", "Kerze brennt.")}</div>
  <div class="g8__g">
    <div class="g8__li">{"".join(f'<a href="{h}"><small>{kw(a)}</small><b>{e(b)}</b></a>' for a, b, h in KT)}</div>
    <div class="g8__k"><i></i><div class="g8__r"><figure class="bi g8__bi">{img("bilder/p132.jpg", "Ein Glas im Kerzenlicht")}</figure></div></div>
    <div class="g8__re">{WM("g8__w")}<p class="g8__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein g8__z")}</div>
  </div>
</div></footer>''', """
.g8{padding:clamp(80px,8vw,130px) 0}
.g8__o{display:flex;flex-direction:column;align-items:center;text-align:center}.g8 .gt em{display:inline}
.g8__g{display:grid;grid-template-columns:1fr auto 1fr;gap:clamp(24px,4vw,70px);align-items:center;margin-top:clamp(40px,4vw,70px)}
.g8__k{position:relative;width:clamp(260px,26vw,380px)}
.g8__k i{position:absolute;left:50%;top:50%;width:190%;height:150%;transform:translate(-50%,-50%);background:radial-gradient(closest-side,rgba(225,160,90,.28),rgba(225,160,90,.08) 55%,transparent);pointer-events:none}
.g8__r{position:relative;overflow:hidden;border-radius:var(--r);aspect-ratio:3/4;box-shadow:0 50px 80px -40px rgba(0,0,0,.9);background:var(--nacht2)}
.g8__bi{position:absolute;inset:0;border-radius:0;box-shadow:none}
.g8__li{display:flex;flex-direction:column;align-items:flex-end;gap:18px;text-align:right}.g8__li a{display:flex;flex-direction:column;gap:3px}.g8__li small{color:var(--sand)}.g8__li b{font-family:var(--serif);font-weight:400;font-size:clamp(1.2rem,1.6vw,1.6rem);line-height:1.2}
.g8__re{display:flex;flex-direction:column;align-items:flex-start;gap:16px}.g8__w{width:min(260px,100%);height:auto;color:var(--sand)}.g8__s{color:var(--sand)}.g8__z{justify-content:flex-start;color:var(--sand)}
@media (max-width:900px){.g8__g{grid-template-columns:1fr;justify-items:center}.g8__li{align-items:center;text-align:center}.g8__re{align-items:center;text-align:center}.g8__z{justify-content:center}}
""" + bew("g8", [(".g8__bi img", "translateY(100%)", ".3s", "2.6s"), (".g8__li", "translateX(-40px)", "1s"), (".g8__re", "translateX(40px)", "1s")])))

# 9 Drei Stufen: Schreiben, Kennenlernen, dein Abend — drei Platten, jede eine Stufe höher, sie heben sich nacheinander
F.append((9, "Drei Stufen", f'''<footer class="fu g9 tap-h" data-titel><div class="in">
  <div class="g9__o">{titel("So fängt", "dein Abend an.")}</div>
  <div class="g9__st">
    <a class="g9__p g9__1" href="{MAIL}" style="--i:0"><small>{kw("1 · Schreiben")}</small><b>Eine Nachricht genügt.</b><span>Strelowangelina@gmx.de</span><i>{PF}</i></a>
    <a class="g9__p g9__2" href="{CAL}" style="--i:1"><small>{kw("2 · Kennenlernen")}</small><b>Ein virtueller Kaffee.</b><span>Zwanzig Minuten, dein Wunsch, meine Fragen.</span><i>{PF}</i></a>
    <a class="g9__p g9__3" href="#anfrage" style="--i:2"><figure class="bi g9__bi">{img("bilder/p140.jpg", "Angelina serviert am Tisch", "50% 20%")}</figure><small>{kw("3 · Dein Abend")}</small><b>Du bleibst sitzen.</b><span>Ich führe den Abend.</span><i>{PF}</i></a>
  </div>
  <div class="gu">{WM("wm")}<a href="{IG}" class="g9__ig">Instagram · by.angelina.strelow</a>{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g9{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g9__o{display:flex;flex-direction:column;align-items:center;text-align:center}.g9 .gt em{display:inline}
.g9__st{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,20px);align-items:end;margin-top:clamp(40px,4vw,70px)}
.g9__p{position:relative;display:flex;flex-direction:column;gap:8px;padding:clamp(26px,3vw,40px);border-radius:var(--r);background:var(--creme);color:var(--tinte);box-shadow:var(--schatten);overflow:hidden}
.g9__1{min-height:240px}.g9__2{min-height:320px}.g9__3{min-height:420px;justify-content:flex-end;color:var(--weiss);background:var(--nacht2)}
.g9__p small{color:var(--berry)}.g9__3 small{color:var(--sand)}
.g9__p b{font-family:var(--serif);font-weight:400;font-size:clamp(1.5rem,2.2vw,2.3rem);line-height:1.1}.g9__p span{color:color-mix(in srgb,currentColor 72%,transparent)}
.g9__p i{position:absolute;right:18px;top:18px;width:38px;height:38px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(180deg,var(--berry-h),var(--berry));color:var(--sand);box-shadow:inset 0 1px 0 rgba(255,255,255,.2)}
.g9__p i svg{width:13px;height:13px;stroke:currentColor;fill:none;stroke-width:1.4}
.g9__bi{position:absolute;inset:0;border-radius:0;box-shadow:none}.g9__bi::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,transparent 35%,rgba(12,10,11,.85))}
.g9__3 small,.g9__3 b,.g9__3 span,.g9__3 i{position:relative;z-index:1}
.g9__ig{border-bottom:1px solid var(--linie-h)}
@media (max-width:900px){.g9__st{grid-template-columns:1fr}.g9__1,.g9__2{min-height:0}}
""" + bew("g9", [(".g9__p", "translateY(80px)", "calc(var(--i) * 220ms + .2s)", "2s")])))

# 10 Ihr Feed: eine Reihe ihrer Bilder reiht sich ein wie auf Instagram, der Name gross darüber
F.append((10, "Ihr Feed", f'''<footer class="fu g10 tap-h" data-titel><div class="in">
  <div class="g10__o"><p class="kap">{kw("Instagram")}</p>{titel("@by.angelina", ".strelow")}</div>
  <div class="g10__k">{"".join(f'<a class="bi g10__b" href="{IG}" style="--i:{i}">{img(b, a, l)}</a>' for i, (b, a, l) in enumerate([("bilder/p136.jpg", "Angelina schenkt ein", "50% 30%"), ("bilder/p132.jpg", "Glas im Kerzenlicht", "50% 50%"), ("bilder/p140.jpg", "Angelina serviert", "50% 20%"), ("bilder/p155.jpg", "Der Abend im Wohnzimmer", "50% 50%"), ("filme/portraet.jpg", "Angelina im Smoking", "50% 30%")]))}</div>
  <div class="gu">{WM("wm")}{wege("g10__wege")}{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g10{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g10__o{display:flex;flex-direction:column;align-items:center;text-align:center}.g10 .gt{font-family:var(--sans);font-weight:500;letter-spacing:.02em;font-size:clamp(2.2rem,4.6vw,4.8rem)}.g10 .gt em{display:inline;color:var(--berry)}
.g10__k{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:clamp(8px,1vw,14px);margin-top:clamp(36px,4vw,60px)}
.g10__b{display:block;aspect-ratio:1}
.g10__wege{gap:18px 28px}.g10__wege b{font-size:1.05rem}
@media (max-width:900px){.g10__k{grid-template-columns:repeat(2,1fr)}}
""" + bew("g10", [(".g10__b", "translateX(70px)", "calc(var(--i) * 110ms + .2s)", "1.8s")])))

# 11 Du darfst selbst Gast sein: ihr Bild über die ganze Breite, der Satz gross darauf, die helle Platte mit den Wegen hebt sich an der unteren Kante
F.append((11, "Selbst Gast sein", f'''<footer class="fu g11 dunkel" data-titel>
  <div class="g11__b"><img class="g11__img" src="{P}bilder/p136.jpg" alt="Angelina schenkt den Gästen ein" loading="eager" decoding="async"></div>
  <div class="in g11__in">
    <div class="g11__o">{titel("Du darfst", "selbst Gast sein.")}</div>
    <div class="g11__pl">{WM("g11__w")}{wege("g11__wege")}{zeile(SEITEN, "fz--klein")}</div>
  </div>
</footer>''', """
.g11{position:relative;overflow:hidden;min-height:min(92vh,860px);display:flex;align-items:flex-end;padding:clamp(100px,12vh,160px) 0 0;background:var(--night)}
.g11__b{position:absolute;inset:0}.g11__img{width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.g11__b::after{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(12,10,11,.55),rgba(12,10,11,.15) 45%,rgba(12,10,11,.6))}
.g11__in{position:relative;z-index:1;width:100%}
.g11__o{padding-bottom:clamp(40px,6vh,80px)}.g11 .gt{font-size:clamp(3.2rem,7vw,7.6rem);color:var(--weiss)}.g11 .gt em{color:var(--sand)}
.g11__pl{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 40px;padding:clamp(26px,3vw,40px) clamp(26px,3vw,48px);border-radius:var(--r) var(--r) 0 0;background:var(--creme);color:var(--tinte);box-shadow:0 -30px 60px -30px rgba(0,0,0,.7)}
.g11__w{width:200px;height:auto}.g11__wege{gap:18px 30px}.g11__wege small{color:var(--berry)}.g11__wege b{font-size:1.1rem}.g11 .fz{width:100%;justify-content:flex-start;color:var(--tinte)}
""" + bew("g11", [(".g11__img", "scale(1.12)", "0s", "3s"), (".g11__pl", "translateY(110%)", ".4s", "2.2s")])))

# 12 Die Raute: ihr Zeichen aus der Fliege, die Fliege in der Mitte, die vier Wege an den vier Spitzen
F.append((12, "Die Raute", f'''<footer class="fu g12 tap-h" data-titel><div class="in g12__in">
  <div class="g12__r"><i class="g12__li"></i>
    <div class="g12__m">{FL("g12__f")}</div>
    <div class="g12__p g12__o">{WM("g12__w")}{ZL("g12__z")}</div>
    <div class="g12__p g12__l"><a href="{MAIL}"><small>{kw("Schreiben")}</small><b>Strelowangelina@gmx.de</b></a></div>
    <div class="g12__p g12__re"><a href="{IG}"><small>{kw("Folgen")}</small><b>@by.angelina.strelow</b></a></div>
    <div class="g12__p g12__u">{kn("Kennenlernen", CAL)}</div>
  </div>
  <p class="g12__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}
</div></footer>''', """
.g12{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px)}
.g12__in{display:flex;flex-direction:column;align-items:center;text-align:center}
.g12__r{position:relative;width:min(900px,100%);height:clamp(480px,46vw,640px);display:grid;place-items:center}
.g12__li{position:absolute;left:50%;top:50%;width:clamp(300px,30vw,420px);height:clamp(300px,30vw,420px);margin:calc(clamp(300px,30vw,420px) / -2) 0 0 calc(clamp(300px,30vw,420px) / -2);border:1px solid rgba(73,32,45,.55);transform:rotate(45deg)}
.g12__m{position:relative;z-index:1}.g12__f{height:clamp(170px,17vw,240px);width:auto;color:var(--berry)}
.g12__p{position:absolute;display:flex;flex-direction:column;align-items:center;gap:4px}
.g12__p a{display:flex;flex-direction:column;align-items:center;gap:4px}.g12__p small{color:var(--berry)}.g12__p b{font-family:var(--serif);font-weight:400;font-size:clamp(1.15rem,1.5vw,1.5rem);line-height:1.2}
.g12__o{top:0;left:50%;transform:translateX(-50%)}.g12__w{width:min(300px,60vw);height:auto}.g12__z{width:160px;height:auto;margin-top:8px;color:var(--berry)}
.g12__l{left:0;top:50%;transform:translateY(-50%)}.g12__re{right:0;top:50%;transform:translateY(-50%)}.g12__u{bottom:0;left:50%;transform:translateX(-50%)}
.g12__s{margin-top:clamp(30px,3vw,50px);color:color-mix(in srgb,var(--tinte) 70%,transparent)}.g12 .fz{margin-top:10px}
@media (max-width:900px){.g12__r{height:auto;display:flex;flex-direction:column;gap:26px;padding:20px 0}.g12__p{position:static;transform:none}.g12__li{display:none}}
""" + bew("g12", [(".g12__li", "rotate(45deg) scale(.7)", ".1s", "2.2s"), (".g12__m", "scale(.6)", ".1s", "2.2s"), (".g12__o", "translate(-50%,60px)", ".5s"), (".g12__l", "translate(70px,-50%)", ".5s"), (".g12__re", "translate(-70px,-50%)", ".5s"), (".g12__u", "translate(-50%,-60px)", ".5s")]).replace(".js .g12.da .g12__li{transform:none}", ".js .g12.da .g12__li{transform:rotate(45deg)}").replace(".js .g12.da .g12__o{transform:none}", ".js .g12.da .g12__o{transform:translateX(-50%)}").replace(".js .g12.da .g12__l{transform:none}", ".js .g12.da .g12__l{transform:translateY(-50%)}").replace(".js .g12.da .g12__re{transform:none}", ".js .g12.da .g12__re{transform:translateY(-50%)}").replace(".js .g12.da .g12__u{transform:none}", ".js .g12.da .g12__u{transform:translateX(-50%)}")))

# 13 Drei Sätze: ihre drei Sätze riesig untereinander, jeder rollt aus dem Schlitz; rechts unten die Wege
F.append((13, "Drei Sätze", f'''<footer class="fu g13 tapete dunkel" data-titel><div class="in g13__in">
  <h2 class="g13__t"><span class="z"><span>Du lädst ein.</span></span><span class="z"><span class="g13__b">Ich führe den Abend.</span></span><span class="z"><span class="g13__c">Du darfst selbst Gast sein.</span></span></h2>
  <div class="g13__r">{WM("g13__w")}<p class="g13__s">{e(SATZ)}</p>{wege("g13__wege")}{zeile(SEITEN, "fz--klein g13__z")}</div>
</div></footer>''', """
.g13{padding:clamp(90px,9vw,150px) 0 clamp(40px,4vw,60px)}
.g13__in{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:clamp(30px,5vw,90px);align-items:end}
.g13__t{font-family:var(--serif);font-weight:400;font-size:clamp(2.8rem,6.4vw,7rem);line-height:1.02;color:var(--weiss)}
.g13__b{color:var(--sand)}.g13__c{color:color-mix(in srgb,var(--sand) 55%,transparent)}
.g13__r{display:flex;flex-direction:column;align-items:flex-start;gap:20px}
.g13__w{width:min(260px,100%);height:auto;color:var(--sand)}.g13__s{color:var(--sand)}.g13__wege{flex-direction:column;gap:14px}.g13__z{justify-content:flex-start;color:var(--sand)}
@media (max-width:900px){.g13__in{grid-template-columns:1fr}}
"""))

# 14 Das Tablett: «Darf ich dir etwas bringen?» — ein Tablett mit Rand kommt von rechts herein, darauf drei Knöpfe wie drei Gläser
F.append((14, "Das Tablett", f'''<footer class="fu g14 tap-h" data-titel><div class="in">
  <div class="g14__o">{SG("g14__sg")}{titel("Darf ich dir", "etwas bringen?")}</div>
  <div class="g14__tb"><div class="g14__gl">{kn("Schreib mir", MAIL)}{kn("Instagram", IG, "kn--hell")}{kn("Kennenlernen", CAL)}</div></div>
  <div class="gu">{WM("wm")}<p class="g14__s">{e(SATZ)}</p>{zeile(SEITEN, "fz--klein")}</div>
</div></footer>''', """
.g14{padding:clamp(80px,8vw,130px) 0 clamp(40px,4vw,60px);overflow:hidden}
.g14__o{display:flex;flex-direction:column;align-items:center;text-align:center}.g14__sg{width:52px;height:auto;color:var(--berry);margin-bottom:20px}.g14 .gt em{display:inline}
.g14__tb{margin:clamp(40px,4vw,70px) auto 0;width:min(900px,100%);padding:clamp(22px,2.6vw,36px);border-radius:999px;background:var(--creme);box-shadow:var(--schatten),inset 0 0 0 8px var(--papier),inset 0 0 0 9px rgba(73,32,45,.35)}
.g14__gl{display:flex;justify-content:center;flex-wrap:wrap;gap:clamp(14px,2vw,30px)}
.g14__s{color:color-mix(in srgb,var(--tinte) 70%,transparent);font-size:.95rem}
@media (max-width:900px){.g14__tb{border-radius:40px}}
""" + bew("g14", [(".g14__tb", "translateX(70vw)", ".3s", "2.6s"), (".g14__gl .kn", "translateY(14px)", "1.6s", "1.2s")])))

# 15 Das Licht geht aus: der helle Fuss wird von oben her dunkel wie ein Raum, in dem man das Licht dimmt; was bleibt, ist ihr Zeichen im warmen Schein
F.append((15, "Das Licht geht aus", f'''<footer class="fu g15 tap-h" data-titel>
  <div class="g15__dk"></div>
  <div class="in g15__in">
    <div class="g15__sch"></div>
    <div class="g15__m" data-op style="--v:1.4s">{SG("g15__sg")}{titel("Gute Nacht,", "Köln.")}{WM("g15__w")}<p class="g15__s">{e(SATZ)}</p>{wege("g15__wege")}{zeile(SEITEN, "fz--klein")}</div>
  </div>
</footer>''', """
.g15{position:relative;overflow:hidden;padding:clamp(90px,9vw,150px) 0 clamp(40px,4vw,60px);color:var(--weiss)}
.g15__dk{position:absolute;inset:0;background:var(--night) url(../../../marke/zeichen/tapete-dunkel-a.svg) 50% 0/224px auto;transform-origin:50% 0}
.g15__in{position:relative;z-index:1}
.g15__sch{position:absolute;left:50%;top:0;width:min(900px,120vw);height:60%;transform:translateX(-50%);background:radial-gradient(closest-side,rgba(225,160,90,.26),rgba(225,160,90,.06) 60%,transparent);pointer-events:none}
.g15__m{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center}
.g15__sg{width:60px;height:auto;color:var(--sand)}.g15 .gt{margin-top:20px;color:var(--weiss)}.g15 .gt em{display:inline;color:var(--sand)}
.g15__w{width:220px;height:auto;margin-top:clamp(30px,3vw,50px);color:var(--sand)}.g15__s{margin-top:18px;color:var(--sand)}
.g15__wege{justify-content:center;margin-top:26px}.g15__wege a{align-items:center}.g15__wege small{color:var(--sand)}.g15 .fz{margin-top:26px;color:var(--sand)}
""" + bew("g15", [(".g15__dk", "scaleY(0)", "0s", "2.6s")])))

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
