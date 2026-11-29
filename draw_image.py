#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page (1024x1024 PNG).

Offline, deterministic: only Pillow + bundled DejaVu fonts, fixed data,
fixed layout, no randomness, no network. Run: python3 draw_image.py
Writes entry.png next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
RED = (176, 30, 36)
NAVY = (16, 30, 51)
NAVY2 = (24, 46, 78)
BLUE = (29, 78, 137)
GOLD = (201, 162, 39)
GREY = (90, 86, 78)
WHITE = (255, 255, 255)
ORANGE = (232, 122, 34)
LIGHT = (233, 226, 210)

FD = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, text, fnt, color, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def kicker(draw, x, y, label, color=RED):
    draw.text((x, y), label, font=SANS_B(17), fill=color)
    return y + 24


def headline(draw, x, y, text, fnt, color, max_w, leading):
    return text_block(draw, x, y, text, fnt, color, max_w, leading)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.text((512, 18), "THE WORLD TODAY", font=SERIF_B(66), fill=INK, anchor="mt")
d.line([(28, 96), (996, 96)], fill=INK, width=3)
d.text((512, 104), "SATURDAY,  28  NOVEMBER  2026", font=SANS_B(30), fill=RED, anchor="mt")
d.text((512, 140 - 6), "Six stories from one day  •  Ukraine  •  Taiwan  •  Afghanistan  •  Israel  •  USA",
       font=SANS(18), fill=GREY, anchor="mt")

# ---------- lead: Ukraine (dark panel) ----------
LX, LY, LW, LH = 28, 168, 968, 272
d.rectangle([LX, LY, LX + LW, LY + LH], fill=NAVY)
d.rectangle([LX, LY, LX + LW, LY + LH], outline=INK, width=2)
# illustration on the right: night skyline, blast glow, drones
IX = LX + 620
d.rectangle([IX, LY, LX + LW, LY + LH], fill=NAVY2)
for cx, cy, r, col in [(880, 300, 62, (232, 122, 34)), (880, 300, 38, (245, 176, 65)),
                       (880, 300, 18, (255, 224, 130))]:
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
# skyline silhouettes
for bx, bw, bh in [(640, 46, 92), (692, 34, 128), (732, 52, 76), (790, 30, 110),
                   (826, 58, 66), (890, 40, 96), (936, 48, 70)]:
    d.rectangle([bx, LY + LH - bh, bx + bw, LY + LH], fill=(8, 14, 26))
    for wy in range(LY + LH - bh + 12, LY + LH - 10, 18):
        d.rectangle([bx + 8, wy, bx + 16, wy + 8], fill=(245, 176, 65))
# power pylon silhouette
d.line([(700, LY + LH), (700, LY + 96)], fill=(8, 14, 26), width=6)
d.line([(668, LY + 118), (732, LY + 118)], fill=(8, 14, 26), width=5)
d.line([(676, LY + 140), (724, LY + 140)], fill=(8, 14, 26), width=5)
# drones: dots with trails
for dx, dy in [(660, 210), (760, 196), (840, 226), (930, 200), (700, 260)]:
    d.line([(dx - 26, dy + 8), (dx, dy)], fill=(255, 224, 130), width=2)
    d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=(255, 224, 130))
# lead text
tx = LX + 24
y = LY + 18
y = kicker(d, tx, y, "LEAD  —  EUROPE  •  WAR IN UKRAINE", color=(245, 176, 65))
y = headline(d, tx, y + 2, "DRONES RAIN ON UKRAINE'S POWER GRID",
             SANS_B(38), WHITE, 580, 44)
y = text_block(d, tx, y + 6,
               "Russia launched 162 drones overnight. Strikes hit Dnipro, Kyiv and "
               "Kremenchuk; over 600,000 lost power in Dnipropetrovsk.",
               SANS(20), (226, 232, 240), 580, 25)
y = text_block(d, tx, y + 4,
               "Kyiv marked Holodomor Remembrance Day; a woman was killed in the capital.",
               SANS(20), (226, 232, 240), 580, 25)

# ---------- three middle panels ----------
def panel(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=INK, width=2)
    d.rectangle([x, y, x + w, y + 8], fill=RED)

def ballot_icon(x, y):
    d.rectangle([x, y, x + 64, y + 52], outline=INK, width=4, fill=(233, 226, 210))
    d.rectangle([x + 8, y - 8, x + 56, y + 4], outline=INK, width=3, fill=WHITE)
    d.line([(x + 12, y + 26), (x + 28, y + 42), (x + 54, y + 10)], fill=RED, width=6)

def school_icon(x, y):
    d.polygon([(x, y + 22), (x + 34, y), (x + 68, y + 22)], fill=RED, outline=INK)
    d.rectangle([x + 8, y + 22, x + 60, y + 56], outline=INK, width=3, fill=(233, 226, 210))
    d.rectangle([x + 28, y + 34, x + 40, y + 56], fill=INK)
    for sx, sy in [(x + 52, y + 8), (x + 62, y + 2), (x + 58, y + 16)]:
        d.line([(sx, sy), (sx + 8, sy - 6)], fill=ORANGE, width=3)

def flags_icon(x, y):
    d.rectangle([x, y, x + 60, y + 40], fill=WHITE, outline=INK, width=3)
    d.line([(x, y + 13), (x + 60, y + 13)], fill=BLUE, width=6)
    d.line([(x, y + 27), (x + 60, y + 27)], fill=BLUE, width=6)
    d.ellipse([x + 24, y + 14, x + 36, y + 26], outline=BLUE, width=3)
    d.rectangle([x + 8, y + 8, x + 40, y + 44], fill=(29, 78, 137), outline=INK, width=2)
    d.text((x + 24, y + 12), "★", font=SANS_B(22), fill=WHITE, anchor="mm")

panels = [
    (28, 456, 312, 292, "ASIA  •  ELECTION", "TAIWAN VOTES — KMT KEEPS TAIPEI",
     "Chiang Wan-an re-elected in Taipei, 53.7%. The DPP won 10 of 22 areas, taking Taichung.", ballot_icon),
    (356, 456, 312, 292, "ASIA  •  AFGHANISTAN", "BLAST AT SCHOOL IN KUNAR KILLS 10",
     "A mining explosives depot beside a school blew up at 10 a.m. 110 hurt, most of them children.", school_icon),
    (684, 456, 312, 292, "MIDDLE EAST  •  ISRAEL", "NETANYAHU OFFERS ROTATION DEAL",
     "Netanyahu offered to let rival Gadi Eisenkot lead a unity government first, to hold on to power.", flags_icon),
]
for (px, py, pw, ph, kick, head, body, icon) in panels:
    panel(px, py, pw, ph)
    y = py + 22
    y = kicker(d, px + 18, y, kick)
    y = headline(d, px + 18, y + 2, head, SANS_B(26), INK, pw - 36, 30)
    y = text_block(d, px + 18, y + 8, body, SANS(17), (40, 40, 40), pw - 36, 22)
    icon(px + (pw - 68) // 2, py + ph - 64)

# ---------- bottom two panels ----------
def quake_icon(x, y):
    d.rectangle([x, y, x + 84, y + 46], outline=INK, width=3, fill=(233, 226, 210))
    pts = [(x + 4, y + 24), (x + 16, y + 24), (x + 22, y + 8), (x + 30, y + 40),
           (x + 38, y + 14), (x + 46, y + 34), (x + 54, y + 24), (x + 80, y + 24)]
    d.line(pts, fill=RED, width=3, joint="curve")

def bag_icon(x, y):
    d.polygon([(x + 8, y + 12), (x + 56, y + 12), (x + 50, y + 56), (x + 14, y + 56)],
              fill=GOLD, outline=INK)
    d.arc([x + 20, y - 6, x + 44, y + 20], 180, 360, fill=INK, width=4)
    d.text((x + 32, y + 36), "$", font=SANS_B(26), fill=INK, anchor="mm")

bottom = [
    (28, 764, 478, 176, "USA  •  EARTHQUAKE", "MAGNITUDE 5.0 SHAKES LOS ANGELES",
     "A quake off Manhattan Beach at 9:30 a.m., then a 4.5 aftershock. Glass broke at LAX.", quake_icon),
    (518, 764, 478, 176, "USA  •  ECONOMY", "BLACK FRIDAY: $13.1BN ONLINE",
     "US online spending rose 11% to a record $13.1 billion, Adobe said.", bag_icon),
]
for (px, py, pw, ph, kick, head, body, icon) in bottom:
    panel(px, py, pw, ph)
    y = py + 20
    y = kicker(d, px + 18, y, kick)
    y = headline(d, px + 18, y + 2, head, SANS_B(28), INK, pw - 36, 33)
    text_block(d, px + 18, y + 6, body, SANS(19), (40, 40, 40), pw - 36, 25)

# ---------- also-today strip + footer ----------
d.rectangle([28, 952, 996, 1000], fill=INK)
d.text((44, 960), "ALSO ON 28 NOVEMBER:", font=SANS_B(17), fill=(245, 176, 65))
d.text((44, 978), "Macy's 100th Thanksgiving parade marches, two days late  •  Two MSF staff killed in Gaza  •  Spain votes Sunday",
       font=SANS(16), fill=WHITE)
d.text((512, 1004), "Events of Saturday 28 November 2026, as reported that day  •  Sources: Reuters, AP, CNN, BBC",
       font=SANS(13), fill=GREY, anchor="mt")

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, format="PNG", optimize=True)
print("wrote", out, os.path.getsize(out), "bytes")
