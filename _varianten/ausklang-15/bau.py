#!/usr/bin/env python3
"""Angelina Strelow · Leistungen · Ausklang «Genieße dein Event.» · 15 Fassungen (05.11.2026).
Alle in der Sprache der Seite (Regel feedback-abschnitt-fassungen-in-der-sprache-der-seite): Siegel, Kapitelzeile, grosser Titel,
Satz, die zwei Knöpfe, Fotos von Angelina, Tapete, hell/dunkel/Weinrot. Text unverändert, nur neu gesetzt.
python3 bau.py → 00.html … 15.html · http://localhost:8978/haus/Angelina%20Strelow/website/_varianten/ausklang-15/01.html"""
import json, re, html, time
from pathlib import Path

HIER = Path(__file__).resolve().parent
WEB = HIER.parents[1]
I = (WEB / "leistungen.html").read_text()
AK = re.search(r'<section class="ab dunkel tapete" id="anfrage-kurz">.*?</section>', I, re.S)
assert AK
P = "../../"


def umbiegen(s):
    s = re.sub(r'(src|href)="(bilder/|filme/|stil\.css|bewegung\.js|schriften/)', lambda m: f'{m.group(1)}="{P}{m.group(2)}', s)
    s = s.replace('href="../marke/', f'href="{P}../marke/')
    s = re.sub(r'href="(leistungen|ueber-mich|stimmen|impressum|datenschutz|index)\.html', lambda m: f'href="{P}{m.group(1)}.html', s)
    return s


e = lambda t: html.escape(t, quote=False)
CAL = "https://calendly.com/angelinastrelow/kennenlernen-bei-einem-virtuellen-kaffee"
MAIL = "mailto:Strelowangelina@gmx.de"
IG = "https://www.instagram.com/by.angelina.strelow/"
PF = '<svg viewBox="0 0 16 16" aria-hidden="true"><path d="M4 12 12 4M5.5 4H12v6.5"/></svg>'
A, B_, SATZ = "Genieße dein Event.", "Ich unterstütze dich beim Gastgeben.", "Erzähl mir von deinem Abend. Im Erstgespräch schauen wir gemeinsam, was du abgeben möchtest."


def kw(t): return f'<span class="kw">{e(t)}</span>'
def SG(kl="ko__sg"): return f'<svg class="{kl}" viewBox="0 0 691 956" fill="currentColor" aria-hidden="true"><use href="#siegel"/></svg>'
def WM(kl): return f'<svg class="{kl}" viewBox="0 0 3044 660" fill="currentColor" role="img" aria-label="Angelina Strelow"><use href="#wortmarke"/></svg>'
def KAP(t="Dein Abend"): return f'<p class="kap">{kw(t)}</p>'
def TI(kl=""): return f'<h2 class="t2 {kl}"><span class="z"><span>{e(A)}</span></span><span class="z"><span><em>{e(B_)}</em></span></span></h2>'
def SA(kl=""): return f'<p class="lt2 {kl}" data-t>{e(SATZ)}</p>'
def kn(t, href, kl=""): return f'<a class="kn {kl}" href="{href}"><span>{kw(t)}</span><i>{PF}</i></a>'
def KN(k1="kn--hell", k2="kn--hell", kl=""):
    return f'<div class="knr {kl}">{kn("Abend anfragen", P + "index.html#anfrage", k1)}{kn("Kennenlernen bei einem Kaffee", CAL, k2)}</div>'
def bild(b, alt, kl="", lage="50% 40%", cap=""):
    c = f'<figcaption>{kw(cap)}</figcaption>' if cap else ""
    return f'<figure class="bi {kl}"><img src="{P}{b}" alt="{e(alt)}" loading="eager" decoding="async" style="object-position:{lage}">{c}</figure>'
def KO(kl="", knr="knr--mitte", k1="kn--hell", k2="kn--hell"):
    return f'<header class="ko {kl}">{SG()}{KAP()}{TI()}{SA()}</header>{KN(k1, k2, knr)}'
def LINKS(kl="", k1="kn--hell", k2="kn--hell"):
    """Text linksbündig: Siegel, Kapitel, Titel, Satz, Knöpfe."""
    return f'<div class="Al {kl}">{SG("Al__sg")}{KAP()}{TI()}{SA()}{KN(k1, k2)}</div>'


GEMEIN = """
#anfrage-kurz .ko{margin-bottom:0}
#anfrage-kurz .ko .lt2{margin-left:auto;margin-right:auto}
.Al{display:flex;flex-direction:column;align-items:flex-start}
.Al__sg{width:clamp(44px,3.6vw,56px);height:auto;color:var(--berry);margin-bottom:22px}
.dunkel .Al__sg{color:var(--sand)}
.Al .t2 em{display:block}
.Ag{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(36px,6vw,110px);align-items:center}
.Ag--um{grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr)}
.Ag .bi{aspect-ratio:4/5;width:100%}
.Ag .t2{font-size:clamp(2.6rem,4.6vw,4.9rem)}
.Ahell{background-color:var(--papier);color:var(--tinte)}
.Ahell .kap{color:var(--berry)}.Ahell .t2{color:var(--tinte)}.Ahell .t2 em{color:var(--berry)}.Ahell .ko__sg,.Ahell .Al__sg{color:var(--berry)}
.js .a7__k.da .ko__sg,.js .a13__k.da .ko__sg{opacity:1;transform:none}
.kn--berry{background:linear-gradient(180deg,var(--berry-h),var(--berry) 60%,#3A1823);color:var(--weiss);box-shadow:inset 0 1px 0 rgba(255,255,255,.18),0 14px 24px -14px rgba(18,10,14,.7)}
@media (max-width:900px){.Ag,.Ag--um{grid-template-columns:1fr}.Ag--um .bi{order:2}}
"""

F = []
def V(nr, name, kl, inner, css="", roh=False):
    body = inner if roh else f'<div class="in">{inner}</div>'
    F.append((nr, name, f'<section class="ab {kl} a{nr}" id="anfrage-kurz">{body}</section>', css))


# 1 Hell: dieselbe Mitte auf Papier mit heller Tapete, Weinrot als Akzent
V(1, "Hell", "Ahell tap-h", KO(k1="kn--berry", k2="kn--hell"))

# 2 Weinrot: die Markenfarbe als ganze Fläche, Schrift in Weiss und Sand
V(2, "Weinrot", "dunkel a2f", KO(),
  ".a2f{background:linear-gradient(180deg,#5A2838,var(--berry) 45%,#3A1823)}")

# 3 Text links, Angelina mit den Tellern rechts
V(3, "Bild rechts", "dunkel tapete", f'<div class="Ag">{LINKS()}{bild("bilder/gang.jpg", "Angelina bringt den Gang", "", "50% 30%")}</div>')

# 4 Einschenken links, Text rechts
V(4, "Bild links", "dunkel tapete", f'<div class="Ag Ag--um">{bild("bilder/einschenken.jpg", "Angelina schenkt mit weissen Handschuhen ein", "", "40% 30%")}{LINKS()}</div>')

# 5 Zwei Fotos gestaffelt rechts: Angelina bei den Gästen, das Glas im Kerzenlicht
V(5, "Zwei Bilder gestaffelt", "dunkel tapete", f'<div class="Ag">{LINKS()}<div class="a5__c" data-gruppe>{bild("bilder/p140.jpg", "Angelina bei den Gästen am Tisch", "a5__1", "50% 30%")}{bild("bilder/p132.jpg", "Ein Weinglas im Kerzenlicht", "a5__2", "50% 40%")}</div></div>',
  ".a5__c{position:relative;height:min(52vw,680px)}.a5 .a5__c .bi{position:absolute;aspect-ratio:auto}.a5__1{right:0;top:0;width:72%;height:80%}.a5__2{left:0;bottom:0;width:42%;height:46%;z-index:2}@media (max-width:900px){.a5__c{height:120vw}}")

# 6 Foto als Grund: das Glas im Kerzenlicht über die ganze Fläche, Text in der Mitte
V(6, "Foto als Grund", "dunkel a6f", f'<div class="a6__bi"><img src="{P}bilder/p132.jpg" alt="" loading="eager" decoding="async"></div><div class="in a6__in">{KO()}</div>',
  ".a6f{position:relative;overflow:hidden;padding:clamp(150px,14vw,230px) 0}.a6__bi{position:absolute;inset:0}.a6__bi img{width:100%;height:100%;object-fit:cover;object-position:50% 45%}.a6__bi::after{content:'';position:absolute;inset:0;background:rgba(12,10,11,.72)}.a6__in{position:relative;z-index:1}", roh=True)

# 7 Helle Karte auf dem Foto: Angelina bei den Gästen über die Breite, Karte mittig darauf
V(7, "Karte auf dem Foto", "dunkel tapete", f'<div class="a7__w">{bild("bilder/p140.jpg", "Angelina bei den Gästen am Tisch", "a7__b", "50% 32%")}<div class="a7__k" data-t>{SG()}{KAP()}{TI()}{SA()}{KN("kn--berry", "kn--hell", "knr--mitte")}</div></div>',
  ".a7__w{position:relative;display:flex;flex-direction:column;align-items:center}.a7__b{width:100%;height:min(70vh,640px)}.a7__k{position:relative;z-index:2;width:min(860px,92%);margin-top:clamp(-260px,-18vw,-140px);padding:clamp(34px,4vw,64px);border-radius:var(--r);background:var(--creme);color:var(--tinte);box-shadow:var(--schatten);display:flex;flex-direction:column;align-items:center;text-align:center}.a7__k .ko__sg,.a7__k .kap{color:var(--berry)}.a7__k .t2{color:var(--tinte);font-size:clamp(2.4rem,4.2vw,4.4rem)}.a7__k .t2 em{color:var(--berry)}.a7__k .knr{justify-content:center}")

# 8 Mitte wie heute, darunter drei Bilder des Abends
V(8, "Drei Bilder darunter", "dunkel tapete", f'{KO()}<div class="a8__r" data-gruppe>{bild("bilder/einschenken.jpg", "Einschenken", "", "40% 30%", "Der Empfang")}{bild("bilder/teller.jpg", "Der Gang kommt", "", "50% 50%", "Der Gang")}{bild("bilder/gang.jpg", "Angelina bringt die Teller", "sw", "50% 30%", "Im Hintergrund")}</div>',
  ".a8__r{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(14px,1.8vw,28px);margin-top:clamp(60px,6vw,100px)}.a8__r .bi{aspect-ratio:4/5}@media (max-width:700px){.a8__r{grid-template-columns:1fr}}")

# 9 Titel links, rechts die ersten drei Schritte (Wortlaut der Startseite), Knöpfe darunter
STEPS = [("Das Erstgespräch", "Wir schauen gemeinsam, wie ich dich bei deinem Abend unterstützen kann."), ("Stilvoller Empfang", "Deine Gäste kommen an, ich empfange sie mit dir."), ("Du geniesst den Moment", "Du sitzt mit deinen Gästen am Tisch und führst deine Gespräche.")]
V(9, "Mit den ersten Schritten", "dunkel tapete", f'<div class="a9__g">{LINKS()}<ul class="a9__l" data-gruppe>' + "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in STEPS) + '</ul></div>',
  ".a9__g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(36px,6vw,110px);align-items:center}.a9__l{list-style:none;margin:0;padding:0;border-top:1px solid var(--linie-d)}.a9__l li{display:grid;gap:6px;padding:20px 0;border-bottom:1px solid var(--linie-d)}.a9__l b{font-family:var(--serif);font-weight:400;font-size:clamp(1.4rem,1.9vw,1.9rem);line-height:1.15;color:var(--sand)}.a9__l span{color:color-mix(in srgb,currentColor 80%,transparent)}@media (max-width:900px){.a9__g{grid-template-columns:1fr}}")

# 10 Mitte wie heute, darunter eine Stimme (Wortlaut von der Seite Stimmen)
V(10, "Mit einer Stimme", "dunkel tapete", f'{KO()}<figure class="a10__q" data-t><blockquote>«Super organisiert gestern. Danke nochmal. Ich glaube, ich war selten so entspannt vor dem Event!»</blockquote><figcaption>{kw("Stimme nach einem Event")}</figcaption></figure>',
  ".a10__q{max-width:780px;margin:clamp(60px,6vw,100px) auto 0;padding-top:clamp(36px,3.6vw,54px);border-top:1px solid var(--linie-d);text-align:center}.a10__q blockquote{margin:0;font-family:var(--serif);font-size:clamp(1.5rem,2.2vw,2.2rem);line-height:1.3;color:var(--sand-h)}.a10__q figcaption{margin-top:18px;color:var(--sand)}")

# 11 Titel über die ganze Breite, darunter Satz links und Knöpfe rechts
V(11, "Titel über die Breite", "dunkel tapete", f'<div class="a11">{SG("Al__sg")}{KAP()}{TI("a11__t")}<div class="a11__u">{SA()}{KN()}</div></div>',
  ".a11 .t2{font-size:clamp(3rem,7.4vw,8.4rem);line-height:.98}.a11 .t2 em{display:block}.a11__u{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:flex-end;gap:24px 50px;margin-top:clamp(40px,4vw,64px);padding-top:clamp(30px,3vw,44px);border-top:1px solid var(--linie-d)}.a11__u .lt2{margin-top:0}.a11__u .knr{margin-top:0}")

# 12 Halb und halb wie der Seitenkopf: Text links, Foto läuft rechts bis zum Rand (die Seite endet, wie sie beginnt)
V(12, "Wie der Seitenkopf", "dunkel tapete a12f", f'<div class="a12__t">{LINKS()}</div>{bild("bilder/p140.jpg", "Angelina bei den Gästen am Tisch", "a12__b", "50% 30%")}',
  ".a12f{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);align-items:stretch;padding:0;min-height:min(92vh,880px)}.a12__t{display:flex;align-items:center;padding:clamp(96px,9vw,150px) clamp(30px,4vw,70px) clamp(96px,9vw,150px) max(var(--rand),calc((100vw - var(--max))/2 + var(--rand)))}.a12__b{border-radius:0;height:100%;box-shadow:none}@media (max-width:900px){.a12f{grid-template-columns:1fr}.a12__b{height:90vw}}", roh=True)

# 13 Helle Karte auf der dunklen Tapete, alles darin mittig
V(13, "Helle Karte", "dunkel tapete", f'<div class="a13__k" data-t>{SG()}{KAP()}{TI()}{SA()}{KN("kn--berry", "kn--hell", "knr--mitte")}</div>',
  ".a13__k{max-width:1080px;margin:0 auto;padding:clamp(50px,6vw,100px) clamp(24px,5vw,90px);border-radius:var(--r);background:var(--creme);color:var(--tinte);box-shadow:var(--schatten);display:flex;flex-direction:column;align-items:center;text-align:center}.a13__k .ko__sg,.a13__k .kap{color:var(--berry)}.a13__k .ko__sg{width:clamp(48px,4vw,62px);height:auto;margin-bottom:22px}.a13__k .t2{color:var(--tinte)}.a13__k .t2 em{color:var(--berry)}")

# 14 Porträt links, rechts Text, Knöpfe und die Wortmarke als Unterschrift
V(14, "Porträt mit Unterschrift", "dunkel tapete", f'<div class="Ag Ag--um a14__g">{bild("filme/portraet.jpg", "Angelina Strelow", "a14__b", "50% 25%")}<div class="Al">{KAP()}{TI()}{SA()}{KN()}<div class="a14__u">{WM("a14__w")}</div></div></div>',
  ".a14__g{grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr)}.a14__b{max-height:720px}.a14__u{margin-top:clamp(40px,4vw,60px);padding-top:28px;border-top:1px solid var(--linie-d);width:100%}.a14__w{width:min(300px,70%);height:auto;color:var(--sand-h)}")

# 15 Titel links, rechts die Wege zu Angelina als Zeilen, Knöpfe darunter
ROWS = [("Schreiben", "Strelowangelina@gmx.de", MAIL), ("Kennenlernen", "Virtueller Kaffee", CAL), ("Folgen", "Instagram", IG), ("Einsatzgebiet", "Köln · Bergisch Gladbach · Düsseldorf", None)]
V(15, "Mit Kontaktzeilen", "dunkel tapete", f'<div class="a15__g"><div class="Al">{SG("Al__sg")}{KAP()}{TI()}{SA()}</div><div><dl class="a15__t" data-gruppe>' + "".join(f'<div><dt>{kw(a)}</dt><dd>' + (f'<a href="{h}">{e(b)}</a>' if h else e(b)) + '</dd></div>' for a, b, h in ROWS) + f'</dl>{KN()}</div></div>',
  ".a15__g{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(36px,6vw,110px);align-items:end}.a15__t{margin:0;border-top:1px solid var(--linie-d)}.a15__t>div{display:grid;gap:6px;padding:18px 0;border-bottom:1px solid var(--linie-d)}.a15__t dt{color:var(--sand)}.a15__t dd{margin:0;font-family:var(--serif);font-size:clamp(1.3rem,1.8vw,1.8rem);line-height:1.2}.a15__t a{transition:opacity .3s}.a15__t a:hover{opacity:.7}@media (max-width:900px){.a15__g{grid-template-columns:1fr}}")

NAMEN = [(0, "Heute")] + [(n, name) for n, name, _, _ in F]
ST = time.strftime("%d%H%M")


def seite(nr, name, ak=None, css=""):
    s = I if ak is None else I[:AK.start()] + ak + I[AK.end():]
    s = umbiegen(s)
    s = s.replace("</head>", f'<style>{GEMEIN if ak else ""}{css}</style><link rel="stylesheet" href="../varianten-nav.css?v={ST}"></head>', 1)
    s = s.replace("</body>", f'<p class="vschild"><b>{nr:02d} / {len(F):02d}</b><span>{html.escape(name)}</span><i>← →</i></p>'
                             f'<script>window.VARIANTEN={json.dumps(NAMEN, ensure_ascii=False)};window.VNR={nr};window.VORD=location.pathname.replace(/[^\\/]*$/,"");'
                             'if(!sessionStorage.getItem("vnav-stelle"))sessionStorage.setItem("vnav-stelle",JSON.stringify({id:"anfrage-kurz",off:-60}));</script>'
                             f'<script src="../varianten-nav.js?v={ST}"></script></body>', 1)
    (HIER / f"{nr:02d}.html").write_text(s)


seite(0, "Heute")
for nr, name, ak, css in F:
    seite(nr, name, ak, css)
print("gebaut:", len(F) + 1)
