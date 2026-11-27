#!/usr/bin/env python3
"""1200x630 og.png — The Gilded Sparrow share card. Brand artwork only."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1200, 630
INK, PAPER, GOLD = (38, 34, 28), (250, 245, 234), (201, 154, 58)
GOLD2, GOLD3, CLAY, TEAL = (228, 197, 107), (138, 99, 23), (192, 86, 60), (62, 107, 92)

def F(size, serif=False):
    cands = (["/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf", "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"] if serif
             else ["/System/Library/Fonts/Supplemental/Arial Bold.ttf", "/Library/Fonts/Arial Bold.ttf"])
    for c in cands:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except OSError:
                pass
    return ImageFont.load_default()

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
# left panel
d.rectangle((0, 0, 470, H), fill=INK)
# gold leaf edges
d.rectangle((0, 0, 12, H), fill=GOLD)
d.rectangle((458, 0, 470, H), fill=GOLD3)
# gold specks scattered on cream side
for x, y, r, c in [(700,88,5,GOLD),(905,60,4,TEAL),(1150,60,4,CLAY),(1130,590,6,GOLD2),
                   (1050,540,5,GOLD),(560,75,3,CLAY),(1150,330,4,GOLD2),(1155,430,4,TEAL)]:
    d.ellipse((x-r, y-r, x+r, y+r), fill=c)

# --- sparrow emblem on dark panel (scaled from the 100-unit SVG geometry)
ox, oy, S = 60, 60, 3.4
def P(pts, fill):
    d.polygon([(ox + x*S, oy + y*S) for x, y in pts], fill=fill)
d.ellipse((ox, oy, ox+100*S, oy+100*S), fill=(30, 26, 21))
P([(32,52),(12,40),(18,52),(10,58),(32,62)], GOLD)
P([(30,58),(28,44),(40,34),(54,34),(66,34),(72,42),(72,50),(72,60),(62,68),(50,68),(40,68),(32,64)], GOLD2)
d.ellipse((ox+53*S, oy+31*S, ox+75*S, oy+53*S), fill=GOLD2)  # head
P([(74,38),(86,43),(74,48)], GOLD)
d.ellipse((ox+62.8*S, oy+39.8*S, ox+67.2*S, oy+44.2*S), fill=INK)
P([(38,50),(50,42),(62,50),(54,58),(42,56)], GOLD3)
# brush + paint on panel
bx, by = 80, 430
d.line((bx, by+120, bx+130, by), fill=GOLD2, width=10)
d.polygon([(bx+130, by-8), (bx+175, by-32), (bx+188, by-8), (bx+158, by+14)], fill=GOLD)
d.ellipse((bx+235, by-45, bx+265, by-15), fill=CLAY)
d.ellipse((bx+290, by+8, bx+308, by+26), fill=TEAL)

# text on cream
def sc(text, font, xy, fill, anchor="la", ls=None):
    d.text(xy, text, font=font, fill=fill, anchor=anchor, letterspacing=ls)

MAXW = 1140 - 512
def fit(text, start, serif=False):
    sz = start
    while d.textlength(text, font=F(sz, serif)) > MAXW:
        sz -= 1
    return F(sz, serif)

k = F(27)
sc("NEW BRAUNFELS · TEXAS — ART STUDIO", k, (512, 118), CLAY, ls=4)
t1 = F(86, serif=True)
sc("The Gilded", t1, (508, 152), INK)
sc("Sparrow", t1, (508, 254), GOLD3)
d.rectangle((512, 366, 1140, 371), fill=GOLD)
sc("Walk-in art for kids & adults", fit("Walk-in art for kids & adults", 34), (512, 392), INK)
sc("Premade kits — make them here or take them home", fit("Premade kits — make them here or take them home", 29), (512, 440), (90, 82, 66))
sc("974 W San Antonio St · (830) 481-6446", F(27), (512, 540), (60, 54, 44))

out = os.path.join(HERE, "public", "og.png")
img.save(out, "PNG")
print("og.png", os.path.getsize(out), "bytes")
