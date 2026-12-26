#!/usr/bin/env python3
"""Hintergründe für den Mac Studio (J.A.R.V.I.S.-Rechner): die Hoenle-Hintergründe aus 01_Mac_Lockscreen,
ergänzt um das Zeichen von J.A.R.V.I.S. (Ring, Skala, Segmente aus hoenle-jarvis/logo/AppIcon.icon).

    python3 05_Mac_Jarvis/erzeugen.py            alle Entwürfe neu erzeugen (5120 × 2880) + Uebersicht.jpg

Die Bilder sind Ausgaben dieses Skripts – nicht von Hand nachbessern. Braucht Pillow und rsvg-convert (Homebrew).
Die Perle sitzt in den Vorlagen A/C bei (2565, 1128), Radius 688, in B bei (3232, 1095), Radius 713 (ausgemessen).
"""
import math, random, subprocess, tempfile
from pathlib import Path
from PIL import Image

HIER = Path(__file__).resolve().parent
ASSETS = HIER.parent
VORLAGEN = ASSETS / "01_Mac_Lockscreen"
LOGOS = ASSETS / "png rgb"
B, H = 5120, 2880
NAVY, SILBER = "#102441", "#888B8D"

HELL = {"ring": NAVY, "skala": SILBER, "segment": NAVY, "segment_deckung": 0.86, "licht": "#35BDEB", "akzent": "#F5A52A",
        "schrift": NAVY, "leise": SILBER, "schein": False}
LUFTIG = dict(HELL, segment="#6E86A6", segment_deckung=0.55)
DUNKEL = {"ring": "#5FD8FF", "skala": "#5FD8FF", "segment": "#7FE3FF", "segment_deckung": 0.80, "licht": "#BFF1FF", "akzent": "#FFB648",
          "schrift": "#EAF7FF", "leise": "#9FB4CC", "schein": True}


def punkt(cx, cy, r, grad):
    w = math.radians(grad)
    return cx + r * math.cos(w), cy + r * math.sin(w)


def bogen(cx, cy, r, von, bis):
    """Kreisbogen im Uhrzeigersinn, Winkel in Grad ab 3 Uhr."""
    x1, y1 = punkt(cx, cy, r, von); x2, y2 = punkt(cx, cy, r, bis)
    return "M%.1f,%.1f A%.1f,%.1f 0 %d 1 %.1f,%.1f" % (x1, y1, r, r, 1 if (bis - von) % 360 > 180 else 0, x2, y2)


def zeichen(cx, cy, R, f, segmente=(0.538, 0.753)):
    """Das Jarvis-Zeichen ohne Kern: Ring mit Skala, Lichtbogen (12–3 Uhr), Akzentbogen (6–8 Uhr), zehn Segmente.
    Verhältnisse wie im App-Symbol (Ring 372, Skala 350/334/318, Segmente 200–280 von 1024)."""
    t = []
    ri, ro = segmente[0] * R, segmente[1] * R
    for k in range(10):
        m = -72 + 36 * k
        t.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" opacity="%.2f"/>'
                 % (bogen(cx, cy, (ri + ro) / 2, m - 14, m + 14), f["segment"], ro - ri, f["segment_deckung"]))
    t.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="%s" stroke-width="%.1f"/>' % (cx, cy, R, f["ring"], R * 0.027))
    striche = []
    for i in range(60):
        a, b = punkt(cx, cy, 0.941 * R, i * 6), punkt(cx, cy, (0.855 if i % 5 == 0 else 0.898) * R, i * 6)
        striche.append("M%.1f,%.1f L%.1f,%.1f" % (a + b))
    t.append('<path d="%s" stroke="%s" stroke-width="%.1f" stroke-linecap="round" fill="none" opacity="0.85"/>' % (" ".join(striche), f["skala"], R * 0.016))
    t.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (bogen(cx, cy, R, -90, 0), f["licht"], R * 0.059))
    t.append('<path d="%s" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>' % (bogen(cx, cy, R, 90, 158.3), f["akzent"], R * 0.038))
    kern = "\n".join(t)
    if f["schein"]:   # weiches Leuchten darunter, wie das Symbol auf dunklem Grund
        return '<g filter="url(#schein)" opacity="0.75">%s</g>\n%s' % (kern, kern)
    return kern


def schrift(x, y, text, groesse, farbe, sperrung, anker="middle", fett=False, deckung=1.0):
    return ('<text x="%.1f" y="%.1f" font-family="Arial" font-size="%d" letter-spacing="%d" text-anchor="%s" fill="%s"%s opacity="%.2f">%s</text>'
            % (x, y, groesse, sperrung, anker, farbe, ' font-weight="bold"' if fett else "", deckung, text))


def ebene(inhalt, schein_radius=14):
    """SVG-Ebene (durchsichtig) über rsvg-convert zu einem RGBA-Bild in voller Größe."""
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d"><defs>'
           '<filter id="schein" x="-20%%" y="-20%%" width="140%%" height="140%%"><feGaussianBlur stdDeviation="%d"/></filter>'
           '<filter id="weich" x="-50%%" y="-50%%" width="200%%" height="200%%"><feGaussianBlur stdDeviation="60"/></filter>'
           '</defs>%s</svg>' % (B, H, B, H, schein_radius, inhalt))
    with tempfile.TemporaryDirectory() as d:
        q, z = Path(d) / "e.svg", Path(d) / "e.png"
        q.write_text(svg, encoding="utf-8")
        subprocess.run(["rsvg-convert", "-o", str(z), str(q)], check=True)
        return Image.open(z).convert("RGBA").copy()


def vorlage(name):
    return Image.open(VORLAGEN / ("Hoenle_Mac_%s.png" % name)).convert("RGBA")


def logo(name, hoehe, hell_auf_dunkel=False):
    """Logo aus „png rgb“ auf die Höhe des sichtbaren Teils skaliert. Für dunklen Grund: Schrift hell, Perle bleibt."""
    im = Image.open(LOGOS / ("Hoenle_medical_%s_rgb.png" % name)).convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    if hell_auf_dunkel:
        grenze = int(im.height * 0.90)          # die Perle steht links und ist etwa so breit wie das Logo hoch
        teil = im.crop((grenze, 0, im.width, im.height))
        hellbild = Image.new("RGBA", teil.size, (234, 240, 247, 255)); hellbild.putalpha(teil.getchannel("A"))
        im.paste(hellbild, (grenze, 0))
    f = hoehe / im.height
    return im.resize((round(im.width * f), hoehe), Image.LANCZOS)


def perle(radius):
    """Die Perle allein (ohne Schatten), als Kern des Zeichens."""
    im = Image.open(LOGOS / "Hoenle_medical_pearl_rgb.png").convert("RGBA")
    im = im.crop(im.getchannel("A").point(lambda v: 255 if v > 20 else 0).getbbox())
    im = im.crop((0, 0, im.width, im.width))    # oben das Quadrat der Kugel, darunter liegt der Schatten
    return im.resize((2 * radius, 2 * radius), Image.LANCZOS)


def unterzeile(bild, f, y, dunkel):
    """Unten mittig: Hoenle-Logo | J.A.R.V.I.S. – zwei Marken, eine Zeile."""
    lg = logo("payoff_left", 230, hell_auf_dunkel=dunkel)
    breite_text, luecke = 900, 110
    x0 = (B - (lg.width + 2 * luecke + breite_text)) // 2
    if not dunkel:   # das Netz der Vorlage läuft hier durch: unter der Zeile beruhigen
        bild.alpha_composite(ebene('<ellipse cx="%d" cy="%d" rx="1250" ry="210" fill="#eff0f1" filter="url(#weich)" opacity="0.95"/>' % (B // 2, y + 115)))
    bild.alpha_composite(lg, (x0, y))
    xs = x0 + lg.width + luecke
    xt = xs + luecke
    bild.alpha_composite(ebene(
        '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3" opacity="0.7"/>' % (xs, y + 10, xs, y + 200, f["leise"])
        + schrift(xt, y + 112, "J.A.R.V.I.S.", 118, f["schrift"], 38, anker="start")
        + schrift(xt + 4, y + 186, "MAC STUDIO", 44, f["leise"], 26, anker="start")))


def entwurf_1():
    """Hell: die große Perle als Kern, das Jarvis-Zeichen als Ring darum."""
    b = vorlage("C_Hell_Perle_zentral"); P = 688
    b.alpha_composite(ebene(zeichen(2565, 1128, 1.45 * P, LUFTIG, segmente=(1.13 / 1.45, 1.24 / 1.45))))
    unterzeile(b, HELL, 2360, False)
    return b


def entwurf_2():
    """Dunkel: dasselbe leuchtend – am nächsten am Jarvis-Symbol."""
    b = vorlage("A_Dunkel_Perle_zentral"); P = 688
    b.alpha_composite(ebene(zeichen(2565, 1128, 1.42 * P, DUNKEL, segmente=(1.08 / 1.42, 1.20 / 1.42)), 18))
    unterzeile(b, DUNKEL, 2360, True)
    return b


def entwurf_3():
    """Hell, zurückhaltend: das heutige Bild, darunter klein das Jarvis-Signet."""
    b = vorlage("D_Hell_Logo_klein")
    y = 1730
    b.alpha_composite(ebene(
        '<ellipse cx="2560" cy="%d" rx="620" ry="150" fill="#f3f4f5" filter="url(#weich)"/>' % y
        + '<line x1="2260" y1="%d" x2="2860" y2="%d" stroke="%s" stroke-width="3" opacity="0.6"/>' % (y - 120, y - 120, SILBER)
        + zeichen(2230, y, 64, HELL)
        + '<circle cx="2230" cy="%d" r="24" fill="%s"/>' % (y, NAVY)
        + schrift(2350, y + 30, "J.A.R.V.I.S.", 84, NAVY, 30, anker="start")))
    return b


def entwurf_4():
    """Hell: das vollständige Jarvis-Zeichen mit der Hoenle-Perle als Kern, Logo unten."""
    b = vorlage("E_Hell_Logo_unten"); cx, cy, R = 2560, 1040, 640
    b.alpha_composite(ebene('<circle cx="%d" cy="%d" r="%d" fill="#f3f4f5" filter="url(#weich)" opacity="0.92"/>' % (cx, cy, R + 90)
                            + zeichen(cx, cy, R, HELL)))
    k = perle(round(0.43 * R))
    b.alpha_composite(k, (cx - k.width // 2, cy - k.height // 2))
    b.alpha_composite(ebene('<ellipse cx="%d" cy="%d" rx="620" ry="110" fill="#f1f2f3" filter="url(#weich)" opacity="0.95"/>' % (cx, cy + R + 160)
                            + schrift(cx, cy + R + 190, "J.A.R.V.I.S.", 96, NAVY, 44)))
    return b


def entwurf_5():
    """Dunkel: Perle rechts im Ring, links viel Ruhe für Fenster und der Name."""
    b = vorlage("B_Dunkel_Perle_rechts"); P = 713
    b.alpha_composite(ebene(zeichen(3232, 1095, 1.42 * P, DUNKEL, segmente=(1.08 / 1.42, 1.20 / 1.42)), 18))
    b.alpha_composite(ebene(schrift(420, 1180, "J.A.R.V.I.S.", 150, DUNKEL["schrift"], 52, anker="start")
                            + '<line x1="426" y1="1260" x2="1040" y2="1260" stroke="#FFB648" stroke-width="6" stroke-linecap="round"/>'
                            + schrift(424, 1360, "HOENLE MEDICAL · MAC STUDIO", 50, DUNKEL["leise"], 22, anker="start")))
    return b


def grund(dunkel, frei=(), saat=7, dichte=230):
    """Eigener Hintergrund für Fassungen, zu denen es keine Vorlage gibt: Verlauf und Netz im Stil des Hoenle-Sets.
    frei: Kreise (cx, cy, r), in denen kein Netz liegt. Gleiche Saat = gleiches Netz."""
    z = random.Random(saat)
    punkte = []
    while len(punkte) < dichte:
        x, y = z.uniform(250, B - 250), z.uniform(180, H - 330)
        # zur Mitte hin dichter, am Rand dünn – wie in den Vorlagen
        if z.random() > 1.25 - math.hypot((x - B / 2) / (B / 2), (y - H / 2) / (H / 2)) and z.random() > 0.25:
            continue
        if any(math.hypot(x - cx, y - cy) < rr for cx, cy, rr in frei) or any(math.hypot(x - a, y - b) < 95 for a, b in punkte):
            continue
        punkte.append((x, y))
    linien = set()
    for i, (x, y) in enumerate(punkte):
        nah = sorted(range(len(punkte)), key=lambda j: math.hypot(punkte[j][0] - x, punkte[j][1] - y))[1:z.choice((2, 3, 3, 4))]
        for j in nah:
            a, b_ = punkte[j]
            if math.hypot(a - x, b_ - y) < 430 and not any(
                    math.hypot((x + a) / 2 - cx, (y + b_) / 2 - cy) < rr for cx, cy, rr in frei):
                linien.add((min(i, j), max(i, j)))
    farbe, hof = ("#9fb4cc", "#9fb4cc") if dunkel else ("#6f7c90", "#6f7c90")
    t = ['<g stroke="%s" stroke-width="2.4" opacity="%.2f">' % (farbe, 0.30 if dunkel else 0.28)]
    t += ['<line x1="%.0f" y1="%.0f" x2="%.0f" y2="%.0f"/>' % (punkte[i] + punkte[j]) for i, j in sorted(linien)]
    t.append('</g><g fill="%s">' % farbe)
    for x, y in punkte:
        rr = z.choice((7, 9, 9, 11, 14))
        t.append('<circle cx="%.0f" cy="%.0f" r="%d" opacity="%.2f"/>' % (x, y, rr, z.uniform(0.45, 0.9)))
        if z.random() < 0.09:
            t.append('<circle cx="%.0f" cy="%.0f" r="%d" fill="none" stroke="%s" stroke-width="2.4" opacity="0.6"/>' % (x, y, rr + 16, hof))
    t.append('</g>')
    verlauf = (('<radialGradient id="bg" cx="0.5" cy="0.4" r="0.75"><stop offset="0" stop-color="#16345f"/>'
                '<stop offset="0.6" stop-color="#0e2445"/><stop offset="1" stop-color="#071226"/></radialGradient>') if dunkel else
               ('<radialGradient id="bg" cx="0.5" cy="0.4" r="0.75"><stop offset="0" stop-color="#f7f7f8"/>'
                '<stop offset="1" stop-color="#e9eaec"/></radialGradient>'))
    return ebene('<defs>%s</defs><rect width="%d" height="%d" fill="url(#bg)"/>%s' % (verlauf, B, H, "".join(t)))


def kern(bild, cx, cy, radius):
    k = perle(radius)
    bild.alpha_composite(k, (round(cx - k.width / 2), round(cy - k.height / 2)))


def entwurf_6():
    """Dunkel: das vollständige Zeichen leuchtend, die Perle als Kern, Logo hell darunter."""
    cx, cy, R = 2560, 1080, 660
    b = grund(True, frei=[(cx, cy, R + 130), (cx, 2360, 620)], saat=11)
    b.alpha_composite(ebene(zeichen(cx, cy, R, DUNKEL), 18))
    kern(b, cx, cy, round(0.43 * R))
    lg = logo("payoff_left", 250, hell_auf_dunkel=True)
    b.alpha_composite(lg, ((B - lg.width) // 2, 2230))
    b.alpha_composite(ebene(schrift(cx, cy + R + 200, "J.A.R.V.I.S.", 96, DUNKEL["schrift"], 44)))
    return b


def entwurf_7():
    """Hell: Perle im Ring rechts, links das Logo groß und der Name – das helle Gegenstück zu Nr. 5."""
    cx, cy, P = 3560, 1300, 560
    b = grund(False, frei=[(cx, cy, 1.45 * P + 60), (1330, 1300, 1050)], saat=23)
    b.alpha_composite(ebene(zeichen(cx, cy, 1.45 * P, LUFTIG, segmente=(1.13 / 1.45, 1.24 / 1.45))))
    kern(b, cx, cy, P)
    lg = logo("payoff_left", 430)
    b.alpha_composite(lg, (480, 960))
    b.alpha_composite(ebene('<line x1="490" y1="1500" x2="1250" y2="1500" stroke="%s" stroke-width="4" opacity="0.7"/>' % SILBER
                            + schrift(486, 1640, "J.A.R.V.I.S.", 120, NAVY, 46, anker="start")
                            + schrift(490, 1730, "MAC STUDIO", 48, SILBER, 28, anker="start")))
    return b


def entwurf_8():
    """Dunkel, ruhig: nur ein feiner großer Ring im Hintergrund, in der Mitte beide Namen."""
    cx, cy = 2560, 1300
    b = grund(True, frei=[(cx, cy, 900)], saat=31, dichte=170)
    leise = dict(DUNKEL, schein=False, segment_deckung=0.10)
    b.alpha_composite(ebene('<g opacity="0.38">%s</g>' % zeichen(cx, cy, 1180, leise, segmente=(0.80, 0.86))))
    lg = logo("payoff_left", 300, hell_auf_dunkel=True)
    b.alpha_composite(lg, ((B - lg.width) // 2, cy - 330))
    b.alpha_composite(ebene('<line x1="2260" y1="%d" x2="2860" y2="%d" stroke="#FFB648" stroke-width="5" stroke-linecap="round"/>' % (cy + 80, cy + 80)
                            + schrift(cx, cy + 250, "J.A.R.V.I.S.", 130, DUNKEL["schrift"], 60)
                            + schrift(cx, cy + 340, "MAC STUDIO", 46, DUNKEL["leise"], 30)))
    return b


def entwurf_9():
    """Hell: das Zeichen sehr groß und rechts angeschnitten, die Perle als Kern, links das Logo."""
    cx, cy, R = 4150, 1440, 1500
    b = grund(False, frei=[(cx, cy, R + 80), (1150, 1440, 900)], saat=42, dichte=150)
    b.alpha_composite(ebene(zeichen(cx, cy, R, LUFTIG)))
    kern(b, cx, cy, round(0.43 * R))
    lg = logo("payoff_left", 360)
    b.alpha_composite(lg, (420, 1180))
    b.alpha_composite(ebene(schrift(430, 1730, "J.A.R.V.I.S.", 104, NAVY, 44, anker="start")))
    return b


ENTWUERFE = [("Jarvis_Studio_1_Hell_Perle_im_Ring", entwurf_1), ("Jarvis_Studio_2_Dunkel_Perle_im_Ring", entwurf_2),
             ("Jarvis_Studio_3_Hell_Logo_mit_Signet", entwurf_3), ("Jarvis_Studio_4_Hell_Zeichen_mit_Perle", entwurf_4),
             ("Jarvis_Studio_5_Dunkel_Perle_rechts", entwurf_5), ("Jarvis_Studio_6_Dunkel_Zeichen_mit_Perle", entwurf_6),
             ("Jarvis_Studio_7_Hell_Perle_rechts", entwurf_7), ("Jarvis_Studio_8_Dunkel_ruhig", entwurf_8),
             ("Jarvis_Studio_9_Hell_Zeichen_angeschnitten", entwurf_9)]

if __name__ == "__main__":
    klein = []
    for name, fn in ENTWUERFE:
        bild = fn().convert("RGB")
        bild.save(HIER / (name + ".png"), optimize=True)
        klein.append(bild.resize((1280, 720), Image.LANCZOS))
        print("erzeugt:", name)
    bogen_ = Image.new("RGB", (1280 * 3 + 40, 720 * 3 + 40), "white")
    for i, k in enumerate(klein):
        bogen_.paste(k, (10 + (i % 3) * 1290, 10 + (i // 3) * 730))
    bogen_.save(HIER / "Uebersicht.jpg", quality=88)
    # Die Liste holt das Verteilskript (hoenle-intune, MAC-Wallpaper-Jarvis.sh) – so braucht eine neue Fassung dort keine Änderung
    (HIER / "dateien.txt").write_text("".join(name + ".png\n" for name, _ in ENTWUERFE), encoding="utf-8")
