"""Draws the entry image: a cat who definitely didn't touch the sofa.

Pure PIL vector-style illustration, 1024x1024, no text anywhere.
The sofa is shredded with stuffing bursting out; the cat sits in front
of it with huge innocent eyes, one paw raised, stuffing on its head
and claws full of fluff.
"""

import math
import random

from PIL import Image, ImageDraw

S = 1024
img = Image.new("RGB", (S, S), (238, 226, 205))
d = ImageDraw.Draw(img, "RGBA")
random.seed(7)

# ---------- room ----------
d.rectangle([0, 0, S, 700], fill=(243, 231, 210))            # wall
for x in range(0, S, 128):                                   # wallpaper stripes
    d.rectangle([x, 0, x + 60, 700], fill=(238, 222, 196))
d.rectangle([0, 700, S, S], fill=(176, 128, 92))             # floor
for y in range(712, S, 52):
    d.line([0, y, S, y], fill=(156, 110, 76), width=4)
d.ellipse([120, 800, 904, 990], fill=(198, 84, 76))          # rug
d.ellipse([170, 828, 854, 962], fill=(214, 110, 100))
d.ellipse([240, 852, 784, 938], fill=(198, 84, 76))
# picture frame, knocked crooked
d.polygon([(700, 70), (920, 110), (895, 270), (678, 232)], fill=(120, 82, 50))
d.polygon([(722, 96), (896, 128), (876, 244), (702, 214)], fill=(170, 205, 225))
d.ellipse([790, 130, 845, 185], fill=(250, 214, 110))        # sun in picture

# ---------- sofa ----------
SOFA = (88, 120, 140)       # teal
SOFA_D = (66, 96, 114)
SOFA_L = (112, 148, 168)
# backrest
d.rounded_rectangle([130, 330, 894, 640], 60, fill=SOFA)
d.rounded_rectangle([130, 330, 894, 420], 60, fill=SOFA_L)
# seat cushions
for i, x0 in enumerate((205, 425, 645)):
    d.rounded_rectangle([x0, 560, x0 + 205, 700], 34, fill=SOFA_L if i != 1 else SOFA)
# arms
d.rounded_rectangle([96, 440, 232, 740], 55, fill=SOFA_D)
d.rounded_rectangle([792, 440, 928, 740], 55, fill=SOFA_D)
d.rounded_rectangle([96, 440, 232, 520], 55, fill=SOFA)
d.rounded_rectangle([792, 440, 928, 520], 55, fill=SOFA)
# base + legs
d.rounded_rectangle([150, 680, 874, 770], 30, fill=SOFA_D)
for x in (185, 800):
    d.rectangle([x, 762, x + 34, 812], fill=(96, 64, 40))

# ---------- the damage ----------
FLUFF = (252, 248, 238)
def fluff(cx, cy, r):
    for _ in range(14):
        a = random.uniform(0, 6.28)
        rr = random.uniform(0, r)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.7
        fr = random.uniform(r * 0.28, r * 0.5)
        d.ellipse([x - fr, y - fr, x + fr, y + fr], fill=FLUFF)
    d.ellipse([cx - r * .45, cy - r * .35, cx + r * .45, cy + r * .35], fill=(255, 253, 247))

# big rip in the middle cushion, stuffing bursting out
d.polygon([(235, 585), (330, 562), (385, 628), (318, 692), (228, 662), (212, 618)],
          fill=(52, 70, 84))
fluff(300, 622, 80)
# rip on the backrest
d.polygon([(300, 400), (385, 385), (415, 455), (335, 490), (288, 448)], fill=(52, 70, 84))
fluff(350, 438, 55)
# shredded armrest
for i in range(6):
    x = 118 + i * 17
    d.line([x, 470 + (i % 3) * 22, x + 26, 560 + (i % 2) * 30], fill=(52, 70, 84), width=9)
fluff(165, 540, 42)
# long scratch marks across the right cushion
for i in range(4):
    d.line([660 + i * 8, 585 + i * 26, 825 - i * 6, 610 + i * 26], fill=(52, 70, 84), width=8)
# stuffing scattered on floor and rug
for cx, cy, r in [(250, 830, 40), (770, 855, 48), (640, 905, 34), (350, 915, 30), (880, 790, 30)]:
    fluff(cx, cy, r)
# a spring poking out of the seat
pts = []
for i in range(40):
    t = i / 39
    pts.append((712 + 40 * t + 13 * math.sin(t * 22), 610 - 110 * t))
d.line(pts, fill=(90, 90, 100), width=7)

# ---------- the cat (innocent, obviously) ----------
CAT = (244, 164, 92)        # ginger
CAT_D = (214, 128, 62)
CREAM = (255, 240, 220)
cx, cy = 512, 800
# tail curling around, tip twitching up
d.arc([cx - 215, cy - 60, cx + 215, cy + 150], 15, 175, fill=CAT_D, width=44)
d.ellipse([cx + 168, cy - 108, cx + 232, cy - 30], fill=CAT)
d.ellipse([cx + 186, cy - 108, cx + 232, cy - 62], fill=CAT_D)
# body
d.ellipse([cx - 150, cy - 170, cx + 150, cy + 130], fill=CAT)
d.ellipse([cx - 88, cy - 60, cx + 88, cy + 128], fill=CREAM)     # belly
for i in range(4):                                                # back stripes
    d.arc([cx - 150 + i * 12, cy - 170 + i * 26, cx + 150 - i * 12, cy + 60],
          200, 340, fill=CAT_D, width=13)
# front legs + paws (one paw raised, mid-"who, me?")
d.rounded_rectangle([cx - 118, cy + 40, cx - 52, cy + 140], 30, fill=CAT)
d.ellipse([cx - 130, cy + 118, cx - 40, cy + 162], fill=CREAM)
d.rounded_rectangle([cx + 96, cy - 150, cx + 158, cy + 30], 30, fill=CAT)   # raised leg
d.ellipse([cx + 88, cy - 205, cx + 168, cy - 128], fill=CREAM)              # raised paw
for i in range(3):                                                          # toe beans
    d.ellipse([cx + 104 + i * 22, cy - 196, cx + 122 + i * 22, cy - 174], fill=(240, 150, 160))
d.ellipse([cx + 114, cy - 172, cx + 146, cy - 144], fill=(240, 150, 160))
fluff(cx + 128, cy - 215, 26)                                               # fluff on the paw
# head
hy = cy - 250
d.polygon([(cx - 128, hy - 60), (cx - 148, hy - 190), (cx - 38, hy - 118)], fill=CAT)   # ears
d.polygon([(cx + 128, hy - 60), (cx + 148, hy - 190), (cx + 38, hy - 118)], fill=CAT)
d.polygon([(cx - 118, hy - 82), (cx - 130, hy - 168), (cx - 58, hy - 112)], fill=(246, 178, 178))
d.polygon([(cx + 118, hy - 82), (cx + 130, hy - 168), (cx + 58, hy - 112)], fill=(246, 178, 178))
d.ellipse([cx - 150, hy - 130, cx + 150, hy + 130], fill=CAT)
for i in range(3):                                                # forehead stripes
    x = cx - 44 + i * 44
    d.line([x, hy - 128, x, hy - 82], fill=CAT_D, width=13)
d.ellipse([cx - 92, hy + 18, cx + 92, hy + 128], fill=CREAM)      # muzzle
# huge innocent eyes, looking up and away
for ex in (cx - 62, cx + 62):
    d.ellipse([ex - 40, hy - 58, ex + 40, hy + 42], fill=(255, 255, 255))
    d.ellipse([ex - 27, hy - 50, ex + 27, hy + 34], fill=(74, 140, 84))
    d.ellipse([ex - 15, hy - 44, ex + 15, hy + 28], fill=(24, 30, 26))
    d.ellipse([ex - 4, hy - 40, ex + 14, hy - 20], fill=(255, 255, 255))
    d.ellipse([ex - 16, hy + 6, ex - 4, hy + 20], fill=(255, 255, 255))
    d.arc([ex - 42, hy - 66, ex + 42, hy + 30], 180, 360, fill=CAT_D, width=7)  # raised brows
# nose + tiny "o" mouth of pure innocence
d.polygon([(cx - 15, hy + 52), (cx + 15, hy + 52), (cx, hy + 72)], fill=(232, 120, 140))
d.ellipse([cx - 13, hy + 82, cx + 13, hy + 112], outline=(150, 84, 60), width=6)
# whiskers
for sgn in (-1, 1):
    for i, dy in enumerate((-14, 4, 22)):
        d.line([cx + sgn * 70, hy + 62 + dy // 2, cx + sgn * 185, hy + 48 + dy],
               fill=(255, 255, 255), width=5)
# blush + the damning tuft of stuffing on its head
d.ellipse([cx - 140, hy + 30, cx - 84, hy + 66], fill=(246, 170, 150, 160))
d.ellipse([cx + 84, hy + 30, cx + 140, hy + 66], fill=(246, 170, 150, 160))
fluff(cx + 30, hy - 138, 34)
fluff(cx - 150, cy + 120, 30)

img.save("entry.png")
print("wrote entry.png", img.size)
