#!/usr/bin/env python3
"""
Hoenle Medical - Hero fuer Reisekosten (Portal und Mails)
Standard 00-standards.md, Abschnitt 3:
1800x600 | Horizont bei y=360 | 4x-Supersampling | keine Schlagschatten
flache Silhouetten Navy #102441 / Ebene 2 #163258 | Akzent Silber #888B8D

Motiv: links der Kabinenkoffer mit Rillen und UV-Schutzbrille am Griff,
daneben idromed mit Wanne, obenauf der kleine UV-Kamm, der noch leuchtet.
In der Mitte Karte, Beleg und Muenzen, rechts oben das Flugzeug.
Objekte stehen auf der Horizontlinie, keine Perspektive.

Aufruf: python3 hero_travel.py [Zieldatei]
"""
import math
import sys
from PIL import Image, ImageDraw

S = 4
W, H = 1800, 600
HORIZON = 360

NAVY   = (16, 36, 65)
NAVY2  = (22, 50, 88)
SILVER = (136, 139, 141)
SILVER2 = (166, 169, 171)
BG_TOP = (235, 235, 235)
LINE   = (195, 195, 195)
GND_A  = (210, 210, 210)
GND_B  = (212, 212, 212)
STADT  = (221, 221, 221)
PAPIER = (250, 250, 250)

img = Image.new("RGB", (W * S, H * S), BG_TOP)
d = ImageDraw.Draw(img)

# ---------- Helfer ----------
def rr(box, r, fill):
    d.rounded_rectangle([box[0]*S, box[1]*S, box[2]*S, box[3]*S], radius=int(r*S), fill=fill)

def rect(box, fill):
    d.rectangle([box[0]*S, box[1]*S, box[2]*S, box[3]*S], fill=fill)

def circ(cx, cy, r, fill):
    d.ellipse([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S], fill=fill)

def ring(cx, cy, r, w, fill, start=0, end=360):
    d.arc([(cx-r)*S, (cy-r)*S, (cx+r)*S, (cy+r)*S],
          start=start, end=end, fill=fill, width=int(w*S))

def poly(pts, fill):
    d.polygon([(x*S, y*S) for x, y in pts], fill=fill)

def euro(cx, cy, sc, fill, w=9):
    """Eurozeichen als Silhouette: offener Bogen und zwei Querbalken."""
    r = 34 * sc
    ring(cx + 6*sc, cy, r, w*sc, fill, start=40, end=320)
    for dy in (-11*sc, 11*sc):
        rr((cx - 34*sc, cy + dy - w*sc/2, cx + 20*sc, cy + dy + w*sc/2), w*sc/2, fill)

def haus(x, b, h):
    """Blasses Gebaeude im Hintergrund, Fenster als Raster."""
    rr((x, HORIZON - h, x + b, HORIZON + 4), 5, STADT)
    spalten = max(2, int((b - 14) // 17))
    luft = (b - spalten * 9) / (spalten + 1)
    y = HORIZON - h + 14
    while y < HORIZON - 16:
        for i in range(spalten):
            fx = x + luft + i * (9 + luft)
            rr((fx, y, fx + 9, y + 11), 2, BG_TOP)
        y += 22

# ---------- Stadt im Hintergrund (vor dem Untergrund, der schneidet sie ab) ----------
for x, b, h in ((70, 66, 78), (146, 62, 112), (218, 50, 66),
                (1418, 68, 86), (1494, 70, 116), (1572, 54, 80), (1634, 60, 104), (1702, 48, 76)):
    haus(x, b, h)

# ---------- Untergrund ----------
for y in range(HORIZON * S, H * S):
    t = (y - HORIZON * S) / max(1, (H - HORIZON) * S)
    c = tuple(int(GND_A[i] + (GND_B[i] - GND_A[i]) * t) for i in range(3))
    d.line([(0, y), (W * S, y)], fill=c)
d.rectangle([0, HORIZON * S - S, W * S, HORIZON * S + S], fill=LINE)

# ==========================================================
# LINKS - Kabinenkoffer mit Rillen, daneben idromed und UV-Kamm
# ==========================================================
# idromed: Wanne am Boden, Steuergeraet daneben, Kabel als Bogen
rr((296, 340, 392, HORIZON), 8, NAVY2)                     # Wanne
rr((288, 334, 400, 345), 5.5, NAVY)                        # Wannenrand
ring(378, 336, 34, 4, SILVER, start=180, end=360)          # Kabel
ix0, ix1, iy0 = 404, 524, 286
rr((ix0, iy0, ix1, HORIZON), 10, NAVY)                     # Steuergeraet
rr((ix0 + 14, iy0 + 14, ix0 + 72, iy0 + 44), 5, BG_TOP)    # Anzeige
circ(ix1 - 24, iy0 + 29, 11, SILVER)                       # Drehknopf
rr((ix0 + 14, iy0 + 54, ix1 - 14, iy0 + 61), 3.5, NAVY2)

# UV-Kamm steht auf dem Steuergeraet und leuchtet noch
kx = 466
rr((kx - 10, 236, kx + 10, iy0 + 4), 6, NAVY2)             # Griff
rr((kx - 27, 172, kx + 27, 246), 11, NAVY)                 # Kopf
rr((kx - 16, 184, kx + 16, 224), 6, BG_TOP)                # Lichtfenster
for i in range(6):                                         # Zinken
    zy = 180 + i * 10
    rr((kx - 46, zy, kx - 23, zy + 5), 2.5, SILVER)
ring(kx, 172, 24, 4, SILVER, start=205, end=335)           # Abstrahlung
ring(kx, 172, 40, 4, SILVER, start=215, end=325)

# Kabinenkoffer: Teleskopgriff, Rillen, Gurt, Rollen
sx0, sx1, sy0 = 548, 714, 160
sm = (sx0 + sx1) / 2
for gx in (sm - 36, sm + 30):                              # Griffstangen
    rect((gx, 112, gx + 6, sy0 + 6), SILVER)
rr((sm - 50, 98, sm + 50, 116), 9, NAVY)                   # Griff
# UV-Schutzbrille haengt am Griff
for lx in (sm - 15, sm + 15):
    rect((lx - 1.5, 114, lx + 1.5, 126), SILVER2)
    circ(lx, 138, 14, SILVER)
    circ(lx, 138, 9, NAVY2)
rr((sm - 22, 148, sm + 22, sy0 + 6), 5, NAVY2)             # Tragegriff
rr((sx0 + 12, HORIZON - 16, sx0 + 40, HORIZON), 6, NAVY2)  # Rollen
rr((sx1 - 40, HORIZON - 16, sx1 - 12, HORIZON), 6, NAVY2)
rr((sx0, sy0, sx1, HORIZON - 10), 20, NAVY)                # Schale
for i in range(8):                                         # Rillen
    gx = sx0 + 20 + i * 17.3
    rr((gx, sy0 + 20, gx + 5, HORIZON - 30), 2.5, NAVY2)
rect((sx0, 240, sx1, 258), SILVER)                         # Gurt
rr((sm - 16, 234, sm + 16, 264), 5, SILVER2)               # Schnalle
rr((sm - 8, 242, sm + 8, 256), 3, NAVY)
for ly in (196, 296):                                      # Schloesser an der Kante
    rr((sx1 - 6, ly, sx1 + 5, ly + 20), 3, SILVER)

# Kofferanhaenger mit Eurozeichen
ax = sx1 + 14
d.line([(sm + 46)*S, 108*S, (ax + 26)*S, 150*S], fill=SILVER, width=int(3.5*S))
rr((ax, 146, ax + 52, 214), 8, SILVER)
circ(ax + 26, 158, 4.5, BG_TOP)
euro(ax + 26, 188, 0.38, BG_TOP, w=9)

# ==========================================================
# MITTE - Karte, Beleg, Muenzen
# ==========================================================
# Karte, hochkant an den Beleg gelehnt gedacht, aber gerade gezeichnet
cx0, cy0, cx1 = 790, 222, 990
rr((cx0, cy0, cx1, HORIZON), 14, NAVY2)
rr((cx0 + 22, cy0 + 26, cx0 + 66, cy0 + 60), 6, SILVER)    # Chip
for i in range(3):                                         # kontaktlos
    ring(cx0 + 92 + i * 4, cy0 + 43, 8 + i * 8, 3.5, BG_TOP, start=-50, end=50)
for g in range(4):                                         # Kartennummer
    for p in range(4):
        circ(cx0 + 26 + g * 40 + p * 8.5, cy0 + 92, 3, BG_TOP)
rr((cx0 + 22, cy0 + 110, cx0 + 110, cy0 + 119), 4.5, SILVER)

# Beleg davor, oben abgerissen
px0, px1, py0 = 968, 1088, 160
rect((px0 - 2, py0 + 8, px1 + 2, HORIZON), LINE)           # Kante gegen den hellen Grund
zacken = [(px0, HORIZON), (px0, py0 + 10)]
n = 8
for i in range(n):
    zx = px0 + (px1 - px0) * i / n
    zacken += [(zx + (px1 - px0) / n / 2, py0), (zx + (px1 - px0) / n, py0 + 10)]
zacken += [(px1, HORIZON)]
poly(zacken, PAPIER)
rr((px0 + 16, py0 + 30, px1 - 16, py0 + 42), 6, NAVY)      # Kopf
for i in range(5):                                         # Positionen
    y = py0 + 62 + i * 19
    b = 52 if i % 2 == 0 else 38
    rr((px0 + 16, y, px0 + 16 + b, y + 7), 3.5, SILVER2)
    rr((px1 - 38, y, px1 - 16, y + 7), 3.5, SILVER2)
rect((px0 + 16, py0 + 160, px1 - 16, py0 + 162), SILVER)   # Summenstrich
rr((px0 + 16, py0 + 172, px0 + 52, py0 + 183), 5.5, NAVY)
euro(px1 - 30, py0 + 178, 0.30, NAVY, w=10)

# Muenzen, drei Stapel
def stapel(x, anzahl, b=64):
    for i in range(anzahl):
        y = HORIZON - (i + 1) * 13
        rr((x, y, x + b, y + 11), 5.5, SILVER if i % 2 == 0 else SILVER2)

stapel(1118, 6)
stapel(1190, 4)
stapel(1262, 2)

# ==========================================================
# RECHTS OBEN - das Flugzeug mit Flugbahn
# ==========================================================
fx, fy = 1392, 150                                         # Rumpfmitte
# Flugbahn: Punkte von der Tasche bis ans Heck
x_a, x_b = 792, fx - 150
for i in range(22):
    t = i / 21
    x = x_a + (x_b - x_a) * t
    y = 196 - 86 * math.sin(math.pi * (0.12 + 0.62 * t))
    circ(x, y, 3.4, SILVER2)

poly([(fx - 112, fy - 6), (fx - 140, fy - 58), (fx - 104, fy - 58), (fx - 62, fy - 14)], NAVY)   # Seitenleitwerk
rr((fx - 122, fy - 19, fx + 122, fy + 19), 19, NAVY)                                             # Rumpf
poly([(fx - 104, fy - 4), (fx - 138, fy + 9), (fx - 110, fy + 9), (fx - 76, fy - 4)], NAVY2)   # Hoehenleitwerk
poly([(fx + 8, fy + 6), (fx - 52, fy + 70), (fx - 14, fy + 70), (fx + 64, fy + 6)], NAVY2)       # Tragflaeche
rr((fx - 6, fy + 30, fx + 34, fy + 46), 8, NAVY)                                                 # Triebwerk
for i in range(7):                                                                               # Fenster
    circ(fx - 62 + i * 21, fy - 4, 5, BG_TOP)
rr((fx + 90, fy - 10, fx + 108, fy - 1), 4, BG_TOP)                        # Cockpit

# ---------- Ausgabe ----------
ziel = sys.argv[1] if len(sys.argv) > 1 else "hero_travel_v5.png"
out = img.resize((W, H), Image.LANCZOS)
out.save(ziel, "PNG", optimize=True)
print("ok", out.size, ziel)

# ---------- Kontrollausschnitt ----------
# Das Portal zeigt den Hero mit object-fit:cover in 240 px Hoehe bei
# rund 1060 px Breite. Sichtbar ist dann nur das mittlere Band.
sicht_h = int(600 * (240 / (1060 * 600 / 1800)))
oben = (600 - sicht_h) // 2
out.crop((0, oben, W, oben + sicht_h)).save(ziel.replace(".png", "_ausschnitt.png"), "PNG")
print("sichtbares Band: y", oben, "bis", oben + sicht_h)
