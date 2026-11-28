#!/usr/bin/env python3
"""Generate entry.png: a newspaper-style poster summing up world news of
Saturday, 28 November 2026. Pure PIL shapes/text - no photos of real people.
Deterministic: same input -> same bytes (no randomness, no timestamps).
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = Path(__file__).with_name("entry.png")

CREAM = (246, 241, 230)
INK = (24, 26, 32)
NAVY = (16, 34, 64)
RED = (190, 30, 45)
GOLD = (212, 160, 32)
TEAL = (0, 128, 128)
PURPLE = (94, 60, 160)
GREEN = (34, 139, 34)
GRAY = (90, 92, 100)
WHITE = (255, 255, 255)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = f"{FONT_DIR}/DejaVuSerif-Bold.ttf"
SANS_B = f"{FONT_DIR}/DejaVuSans-Bold.ttf"
SANS = f"{FONT_DIR}/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def icon_blast(d, x, y, s, c):
    # explosion burst: star polygon + core
    import math
    cx, cy = x + s // 2, y + s // 2
    pts = []
    for i in range(16):
        r = s * 0.48 if i % 2 == 0 else s * 0.22
        a = math.pi * i / 8
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=c)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)

def icon_ballot(d, x, y, s, c):
    # ballot box with check
    d.rectangle([x + 6, y + s * 0.35, x + s - 6, y + s - 6], outline=c, width=5)
    d.rectangle([x + s * 0.3, y + 4, x + s * 0.7, y + s * 0.35], outline=c, width=4)
    d.line([x + s * 0.28, y + s * 0.62, x + s * 0.46, y + s * 0.78, x + s * 0.76, y + s * 0.48], fill=c, width=6)

def icon_drone(d, x, y, s, c):
    # quadcopter: X arms + rotors + body
    cx, cy = x + s // 2, y + s // 2
    for dx, dy in [(-1, -1), (1, -1), (-1, 1), (1, 1)]:
        ex, ey = cx + dx * s * 0.36, cy + dy * s * 0.30
        d.line([cx, cy, ex, ey], fill=c, width=4)
        d.ellipse([ex - 11, ey - 5, ex + 11, ey + 5], outline=c, width=3)
    d.ellipse([cx - 13, cy - 10, cx + 13, cy + 10], fill=c)

def icon_island(d, x, y, s, c):
    # island blob + plane triangle
    d.ellipse([x + 8, y + s * 0.35, x + s * 0.62, y + s - 8], fill=c)
    d.polygon([(x + s * 0.55, y + 6), (x + s - 4, y + s * 0.28), (x + s * 0.62, y + s * 0.34)], fill=RED)

def icon_chart(d, x, y, s, c):
    # rising bar chart + euro-ish arc
    base = y + s - 8
    for i, h in enumerate([0.3, 0.5, 0.72, 0.95]):
        bx = x + 6 + i * (s - 12) // 4
        d.rectangle([bx, base - s * h, bx + (s - 12) // 4 - 5, base], fill=c)

def icon_gavel(d, x, y, s, c):
    # scales of justice: pole, beam, two pans
    cx = x + s // 2
    d.line([cx, y + 6, cx, y + s - 10], fill=c, width=5)
    d.line([x + 6, y + 12, x + s - 6, y + 12], fill=c, width=5)
    for px in (x + 10, x + s - 10):
        d.line([px, y + 12, px - 9, y + s * 0.5], fill=c, width=3)
        d.line([px, y + 12, px + 9, y + s * 0.5], fill=c, width=3)
        d.chord([px - 13, y + s * 0.42, px + 13, y + s * 0.66], 0, 180, fill=c)
    d.line([cx - 14, y + s - 8, cx + 14, y + s - 8], fill=c, width=6)

STORIES = [
    ("DISASTER · AFGHANISTAN", RED, icon_blast,
     "Blast beside school kills 7 students",
     "Explosion at a mining-explosives depot next to a middle school in Asadabad, Kunar, injures nearly 100 people."),
    ("POLITICS · AUSTRALIA", NAVY, icon_ballot,
     "Victoria: Labor falls after 12 years",
     "Conservatives win a landslide. Jess Wilson to become premier as Ben Carroll concedes."),
    ("CONFLICT · UKRAINE WAR", PURPLE, icon_drone,
     "1,246 drones downed in one night?",
     "Russia claims a record drone interception; Kyiv proposes a Black Sea ceasefire for food exports."),
    ("ASIA · TAIWAN", TEAL, icon_island,
     "Taiwan votes under China's shadow",
     "Local elections in 22 cities & counties plus a nuclear referendum, as 33 warplanes and 8 warships circle the island."),
    ("ECONOMY · GERMANY", GREEN, icon_chart,
     "Record €556B budget passed",
     "Bundestag approves the 2027 budget 317–260, with €210.4B in new borrowing — 2nd-highest since WWII."),
    ("JUSTICE · KENYA", GOLD, icon_gavel,
     "Cult leader guilty over 123 deaths",
     "Paul Mackenzie convicted of manslaughter of followers he told to fast to death in Shakahola forest."),
]

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

# Masthead
d.rectangle([0, 0, W, 150], fill=NAVY)
d.text((W // 2, 30), "T H E   W O R L D   T O D A Y", font=font(SANS_B, 26), fill=GOLD, anchor="mm")
d.text((W // 2, 88), "28 NOVEMBER 2026", font=font(SERIF_B, 62), fill=WHITE, anchor="mm")
d.text((W // 2, 130), "Saturday · Six headlines that shaped the day", font=font(SANS, 22), fill=(200, 210, 230), anchor="mm")
d.rectangle([0, 150, W, 158], fill=RED)

# Cards: 2 cols x 3 rows
margin, gap = 28, 18
top = 178
card_w = (W - 2 * margin - gap) // 2
card_h = (H - top - 64 - 2 * gap) // 3
f_kicker, f_head, f_body = font(SANS_B, 17), font(SERIF_B, 27), font(SANS, 19)

for i, (kicker, color, icon, head, body) in enumerate(STORIES):
    cx = margin + (i % 2) * (card_w + gap)
    cy = top + (i // 2) * (card_h + gap)
    d.rounded_rectangle([cx, cy, cx + card_w, cy + card_h], radius=14, fill=WHITE, outline=(205, 198, 182), width=2)
    d.rectangle([cx, cy, cx + 10, cy + card_h], fill=color)
    icon(d, cx + card_w - 86, cy + 16, 66, color)
    d.text((cx + 24, cy + 16), kicker, font=f_kicker, fill=color)
    y = cy + 46
    for line in wrap(d, head, f_head, card_w - 120):
        d.text((cx + 24, y), line, font=f_head, fill=INK)
        y += 33
    y += 4
    for line in wrap(d, body, f_body, card_w - 48)[:4]:
        d.text((cx + 24, y), line, font=f_body, fill=GRAY)
        y += 25

# Footer
d.rectangle([0, H - 44, W, H], fill=INK)
d.text((W // 2, H - 22), "Sources: AP · Reuters · RFE/RL — reported 28 Nov 2026  ·  news-image-20261128",
       font=font(SANS, 17), fill=(220, 220, 220), anchor="mm")

img.save(OUT, format="PNG", optimize=True)
print(f"wrote {OUT} {img.size} {OUT.stat().st_size} bytes")
