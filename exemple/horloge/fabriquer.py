# modele.html -> index.html : dessine les SVG et pose les espaces insécables. python3 fabriquer.py
import re
from math import pi, cos, sin, radians, atan2, degrees, sqrt
P = lambda x, y: f"{x:.1f} {y:.1f}"
pol = lambda r, a, cx=0, cy=0: (cx + r*cos(radians(a)), cy + r*sin(radians(a)))

def roue(R, n, rais=5, moyeu=.2, jante=.8, dent=None):
    """roue centrée en 0,0 : n dents, évidée entre ses rais"""
    h = dent or 2*pi*R/n*.42; d = []
    for i in range(n):
        a, p = 360/n*i, 360/n
        for r, k in ((R-h, 0), (R-h, .24), (R+h*.55, .38), (R+h*.55, .62), (R-h, .76)): d.append(P(*pol(r, a+p*k)))
    o = "M" + "L".join(d) + "Z"
    ri, re_ = R*moyeu, R*jante
    for i in range(rais):
        a0, a1 = 360/rais*i, 360/rais*(i+1); g = lambda r, w=R*.045: degrees(w/r)
        A, B, C, D = pol(ri, a0+g(ri)), pol(re_, a0+g(re_)), pol(re_, a1-g(re_)), pol(ri, a1-g(ri))
        o += f"M{P(*A)}L{P(*B)}A{re_:.1f} {re_:.1f} 0 0 1 {P(*C)}L{P(*D)}A{ri:.1f} {ri:.1f} 0 0 0 {P(*A)}Z"
    return o

def mobile(cx, cy, tour, corps, ident=""):
    return f'<g transform="translate({cx:.1f} {cy:.1f})"><g class="m tourne" style="--t:{tour:.1f}deg"{ident}>{corps}</g></g>'

def mouvement():
    # train réel : chaque roue engrène le pignon de la suivante, mêmes pas, sens alternés
    train = [("barillet", 350, 335, 185, 92, None, 0)]
    pig = [28, 23, 19, 15]; R = [138, 106, 84, 50]; ang = [38, -38, 28, 72]; noms = ["centre", "moyenne", "seconde", "échappement"]
    x, y, Rp = 350, 335, 185
    for n, r, RR, a in zip(noms, pig, R, ang):
        x, y = pol(Rp+r, a, x, y); train.append((n, x, y, RR, round(RR/185*92), r, 0)); Rp = RR
    o = '<svg class="mouvement" viewBox="0 0 1000 1000" aria-hidden="true">'
    o += '<circle cx="500" cy="500" r="499" fill="#9aa6ad"/><circle cx="500" cy="500" r="462" fill="#6f7c84"/><circle cx="500" cy="500" r="452" fill="#c98f2b"/>'
    o += "".join(f'<path d="M{P(*pol(452, a, 500, 500))}L{P(*pol(440, a, 500, 500))}" stroke="#8f6114" stroke-width="2"/>' for a in range(0, 360, 6))
    tour, ponts, prec = 3.2, "", None
    for i, (n, x, y, RR, N, r, _) in enumerate(train):
        if i: tour = -tour * prec[0] / prec[1]
        corps = ""
        if i == 0:
            corps = f'<path d="{roue(RR, N, 1, .01, .02)}" fill="#eec063" stroke="#94650f" stroke-width="2"/><circle r="{RR*.84:.0f}" fill="none" stroke="#a8741c" stroke-width="3"/><circle r="{RR*.3:.0f}" fill="#c98f2b"/>'
            corps += "".join(f'<path d="M{P(*pol(RR*.36, a))}L{P(*pol(RR*.78, a+22))}" stroke="#d3a03c" stroke-width="3"/>' for a in range(0, 360, 12))
        else:
            np = max(7, round(r/RR*N)); 
            corps = f'<path fill-rule="evenodd" d="{roue(RR, N if i < 4 else 15, 5 if i < 4 else 4, .24, .8, None if i < 4 else 11)}" fill="{["", "#ffdf94", "#e8b954", "#ffdf94", "#dfe5e8"][i]}" stroke="#94650f" stroke-width="2"/><path d="{roue(r, 10, 1, .01, .02, 5)}" fill="#e9eef0"/>'
        suiv = pig[i] if i < 4 else 1
        prec = (RR, suiv)
        o += mobile(x, y, tour, corps)
        if 0 < i < 5:   # pont en doigt : du rubis au bord de la platine
            a = degrees(atan2(y-500, x-500)); a = {1: 100, 2: -100, 3: -62, 4: -12}[i]
            fx, fy = pol(405, a, 500, 500); w = {1: 58, 2: 54, 3: 50, 4: 46}[i]
            ponts += f'<path d="M{P(x, y)}L{P(fx, fy)}" stroke="#7f8b92" stroke-width="{w+6}" stroke-linecap="round"/><path d="M{P(x, y)}L{P(fx, fy)}" stroke="#dfe5e8" stroke-width="{w}" stroke-linecap="round"/>'
            ponts += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w*.33:.1f}" fill="#f0cb72"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{w*.22:.1f}" fill="#b0103f"/><circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="#10262b"/>'
            ponts += f'<g transform="translate({P(fx, fy)}) rotate({a*3:.0f})"><circle r="{w*.34:.1f}" fill="#1d4aa0"/><path d="M{-w*.3:.1f} 0H{w*.3:.1f}" stroke="#0b1c44" stroke-width="5"/></g>'
    o += ponts
    # balancier et spiral
    bx, by, B = 668, 700, 168
    o += f'<circle cx="{bx}" cy="{by}" r="{B+20}" fill="#a87420"/>'
    b = f'<circle r="{B-9}" fill="none" stroke="#f0cb72" stroke-width="18"/><path d="M{-B+12} 0H{B-12}" stroke="#f0cb72" stroke-width="16"/>'
    b += "".join(f'<circle cx="{pol(B+5, a)[0]:.1f}" cy="{pol(B+5, a)[1]:.1f}" r="7.5" fill="#ffe7a8"/>' for a in range(15, 360, 30))
    o += f'<g transform="translate({bx} {by})"><g class="m bat">{b}</g>'
    sp = [pol(16+a/360*11.5, a) for a in range(0, 360*8, 12)]
    o += f'<path d="M{"L".join(P(*q) for q in sp)}" fill="none" stroke="#1d4aa0" stroke-width="3"/></g>'
    fx, fy = pol(410, 72, 500, 500)
    o += f'<path d="M{bx} {by}L{P(fx, fy)}" stroke="#7f8b92" stroke-width="66" stroke-linecap="round"/><path d="M{bx} {by}L{P(fx, fy)}" stroke="#dfe5e8" stroke-width="60" stroke-linecap="round"/><circle cx="{bx}" cy="{by}" r="22" fill="#f0cb72"/><circle cx="{bx}" cy="{by}" r="14" fill="#b0103f"/><circle cx="{bx}" cy="{by}" r="3.5" fill="#10262b"/>'
    o += f'<g transform="translate({P(fx, fy)}) rotate(24)"><circle r="20" fill="#1d4aa0"/><path d="M-17 0H17" stroke="#0b1c44" stroke-width="5"/></g>'
    o += '<circle cx="262" cy="715" r="122" fill="#8f6114"/><circle cx="262" cy="715" r="116" fill="#f0cb72"/>'   # chaton du bouton rubis
    return o + '</svg>'

def fond():
    # dos guilloché : 48 ellipses tournées, cartouche, inscription d'époque
    o = '<svg class="dos" viewBox="0 0 1000 1000" aria-hidden="true"><circle cx="500" cy="500" r="499" fill="#8b979e"/><circle cx="500" cy="500" r="488" fill="#d3dade"/><circle cx="500" cy="500" r="452" fill="none" stroke="#8b979e" stroke-width="3"/>'
    o += '<g fill="none" stroke="#a3afb6" stroke-width="2.2">' + "".join(f'<ellipse cx="500" cy="500" rx="372" ry="215" transform="rotate({i*180/36:.1f} 500 500)"/>' for i in range(36)) + '</g>'
    o += '<circle cx="500" cy="500" r="213" fill="#d3dade" stroke="#8b979e" stroke-width="3"/><circle cx="500" cy="500" r="198" fill="none" stroke="#8b979e" stroke-width="1.5"/>'
    o += '<path id="arc" d="M88 500A412 412 0 0 1 912 500" fill="none"/><text class="grave"><textPath href="#arc" startOffset="50%" text-anchor="middle">Échappement à cylindre</textPath></text><path id="arc2" d="M64 500A436 436 0 0 0 936 500" fill="none"/><text class="grave"><textPath href="#arc2" startOffset="50%" text-anchor="middle">Huit trous en rubis</textPath></text>'
    o += '<text class="mono" x="500" y="556" text-anchor="middle">L.M.</text>'
    return o + '</svg>'

def aiguilles(cx, cy, r, h, m, sec=False):
    ah, am = (h % 12 + m/60)*30, m*6
    return f'<g transform="translate({cx} {cy})"><g class="aig heures" style="--r:{ah:.0f}deg"><path d="M0 {r*.12:.1f}V{-r*.5:.1f}" stroke-width="{r*.1:.1f}"/></g><g class="aig minutes" style="--r:{am}deg"><path d="M0 {r*.12:.1f}V{-r*.8:.1f}" stroke-width="{r*.065:.1f}"/></g><circle r="{r*.085:.1f}" fill="#1d3f8f"/></g>'
def cadran(cx, cy, r):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fbfcfb"/>'
    for i in range(60):
        g = i % 5 == 0; a, b = pol(r*.92, i*6, cx, cy), pol(r*(.74 if g else .86), i*6, cx, cy)
        o += f'<path d="M{P(*a)}L{P(*b)}" stroke="#10262b" stroke-width="{r*.045 if g else r*.014:.2f}"/>'
    return o
def objets():
    v = lambda w, h, c, k: f'<svg class="{k}" viewBox="0 0 {w} {h}" aria-hidden="true">{c}</svg>'
    d = {}
    d["BRACELET"] = v(150, 380, '<path d="M43 0h64l6 118H37zM37 262h76l-7 118H44z" fill="#7a3f22"/><path d="M52 8v104M98 8v104M52 268v104M98 268v104" stroke="#c98f5a" stroke-width="2" stroke-dasharray="7 5"/><path d="M30 112h16v24H30zM104 112h16v24h-16zM30 244h16v24H30zM104 244h16v24h-16z" fill="#8b979e"/><rect x="138" y="180" width="12" height="20" fill="#8b979e"/><circle cx="75" cy="190" r="67" fill="#8b979e"/>' + cadran(75, 190, 58) + aiguilles(75, 190, 58, 4, 12), "o-bracelet")
    d["GOUSSET"] = v(230, 330, '<circle cx="115" cy="34" r="27" fill="none" stroke="#a87420" stroke-width="9"/><rect x="101" y="56" width="28" height="26" fill="#c98f2b"/><circle cx="115" cy="205" r="115" fill="#a87420"/><circle cx="115" cy="205" r="106" fill="#dca63a"/>' + cadran(115, 205, 94) + '<circle cx="115" cy="256" r="21" fill="#fbfcfb" stroke="#10262b" stroke-width="1.6"/><path d="M115 256v-15" stroke="#1d3f8f" stroke-width="2"/>' + aiguilles(115, 205, 94, 8, 47), "o-gousset")
    d["PENDULE"] = v(330, 430, '<path d="M0 398h330v32H0zM22 366h286v32H22z" fill="#10262b"/><path d="M48 366V150C48 60 110 22 165 22s117 38 117 128v216z" fill="#17383f"/><path d="M34 140h28v226H34zM268 140h28v226h-28z" fill="#c98f2b"/><path d="M28 124h40v18H28zM262 124h40v18h-40z" fill="#dca63a"/><circle cx="165" cy="14" r="14" fill="#dca63a"/><circle cx="165" cy="158" r="92" fill="#dca63a"/>' + cadran(165, 158, 82) + '<rect x="112" y="268" width="106" height="98" fill="#081619"/><path d="M165 268v52" stroke="#dca63a" stroke-width="4"/><circle cx="165" cy="328" r="22" fill="#dca63a"/>' + aiguilles(165, 158, 82, 1, 33), "o-pendule")
    d["COMTOISE"] = v(230, 960, '<path d="M8 40C40 40 70 0 115 0s75 40 107 40v26H8z" fill="#5b2e19"/><path d="M20 66h190v196H20z" fill="#7a3f22"/><path d="M6 262h218v22H6z" fill="#5b2e19"/><path d="M34 284h162c0 70 18 110 18 190s-18 160-18 270H34c0-110-18-190-18-270s18-120 18-190z" fill="#7a3f22"/><path d="M6 744h218v24H6z" fill="#5b2e19"/><path d="M16 768h198v160H16z" fill="#7a3f22"/><path d="M4 928h222v32H4z" fill="#5b2e19"/><circle cx="115" cy="164" r="86" fill="#dca63a"/>' + cadran(115, 164, 76) + '<path d="M62 330h106c0 54 14 90 14 144s-14 108-14 200H62c0-92-14-146-14-200s14-90 14-144z" fill="#2a120a"/><path d="M115 330v170M84 330v230M146 330v190" stroke="#dca63a" stroke-width="5"/><path d="M72 560h24v74H72zM134 520h24v74h-24z" fill="#8b979e"/><circle cx="115" cy="514" r="46" fill="#dca63a" stroke="#a87420" stroke-width="4"/>' + aiguilles(115, 164, 76, 10, 22), "o-comtoise")
    return d

t = open("modele.html", encoding="utf8").read()
for k, val in {"MOUVEMENT": mouvement(), "DOS": fond(), **objets()}.items(): t = t.replace("{{" + k + "}}", val)
def fr(m):   # Commissioner (fontsource) n'a pas U+202F : espace insécable simple partout
    s = m.group(0)
    s = re.sub(r" ([;:!?»€])", "\u00a0\\1", s).replace("« ", "«\u00a0")
    return re.sub(r"(\d) (?=(minutes|jours|mois|ans|km|h)\b)", "\\1\u00a0", re.sub(r"(\d) h (\d)", "\\1\u00a0h\u00a0\\2", s))
tete, corps = t.split("<body>")
corps = re.sub(r"(?<=>)[^<>]+(?=<)", fr, corps)
open("index.html", "w", encoding="utf8").write(tete + "<body>" + corps)
