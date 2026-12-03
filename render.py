#!/usr/bin/env python3
"""Render entry.png: a newspaper front page summing up 3 December 2026.

All six stories were verified against real reporting dated 3 December 2026.
Pure Pillow drawing: solid colours, shapes and text. No external images.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (164, 30, 34)
GREY = (110, 105, 95)
RULE = (60, 55, 48)
BLUE = (38, 84, 124)
GREEN = (46, 110, 62)
GOLD = (198, 148, 42)
SKY = (214, 228, 238)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines fitting `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, width, fill=INK, leading=None):
    """Draw wrapped paragraph; return y just below it."""
    leading = leading or int(fnt.size * 1.35)
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hline(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- scenes
def scene_kyiv(d, x, y, w, h):
    """Burning Kyiv skyline at dusk: dark buildings, smoke, fire glow."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 48, 58))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(30, 28, 34))
    # dusk sky band
    d.rectangle([x, y, x + w, y + 60], fill=(96, 74, 84))
    import random
    rnd = random.Random(7)
    # buildings
    bx = x + 8
    while bx < x + w - 30:
        bw = rnd.randint(28, 52)
        bh = rnd.randint(70, 150)
        d.rectangle([bx, y + h - 46 - bh, bx + bw, y + h - 46],
                    fill=(24, 22, 30))
        for wy in range(y + h - 46 - bh + 8, y + h - 52, 16):
            for wx in range(bx + 5, bx + bw - 6, 12):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 5, wy + 7], fill=(232, 190, 90))
        bx += bw + 6
    # opera house dome
    d.pieslice([x + w // 2 - 26, y + h - 140, x + w // 2 + 26, y + h - 88],
               180, 360, fill=(70, 90, 110))
    d.rectangle([x + w // 2 - 30, y + h - 96, x + w // 2 + 30, y + h - 46],
                fill=(40, 38, 48))
    # fire glow + smoke
    for cx, r, col in [(x + 90, 26, (235, 120, 40)),
                       (x + w - 110, 34, (235, 90, 30)),
                       (x + w // 2, 20, (240, 150, 50))]:
        d.ellipse([cx - r, y + h - 46 - r, cx + r, y + h - 40],
                  fill=col)
    for sx, sy, sr in [(x + 80, y + 40, 22), (x + 120, y + 22, 28),
                       (x + w - 120, y + 34, 26), (x + w - 80, y + 16, 20)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 112, 118))
    d.text((x + 10, y + 8), "KYIV  •  2 DECEMBER, REPORTED 3 DEC",
           font=font(SANS_B, 15), fill=(245, 240, 228))


def scene_sea(d, x, y, w, h):
    """Stormy sea, small boat, life ring."""
    d.rectangle([x, y, x + w, y + h], fill=(58, 104, 138))
    d.rectangle([x, y, x + w, y + 30], fill=(200, 214, 224))
    d.ellipse([x + w - 52, y + 5, x + w - 20, y + 26], fill=(240, 200, 90))
    for i in range(3):
        yy = y + 38 + i * 18
        d.arc([x - 20 + i * 8, yy, x + 70 + i * 8, yy + 16], 0, 180,
              fill=(220, 235, 242), width=3)
        d.arc([x + w // 2 - 10 + i * 6, yy + 4, x + w // 2 + 80 + i * 6, yy + 20],
              0, 180, fill=(220, 235, 242), width=3)
    # boat
    d.polygon([(x + w // 2 - 40, y + h - 34), (x + w // 2 + 40, y + h - 34),
               (x + w // 2 + 26, y + h - 16), (x + w // 2 - 26, y + h - 16)],
              fill=(120, 60, 40))
    d.line([(x + w // 2, y + h - 34), (x + w // 2, y + 8)],
           fill=(60, 40, 30), width=3)
    d.polygon([(x + w // 2, y + 8), (x + w // 2 + 26, y + 26),
               (x + w // 2, y + 26)], fill=(240, 235, 220))
    # life ring
    cx, cy = x + 30, y + h - 26
    d.ellipse([cx - 15, cy - 15, cx + 15, cy + 15], fill=(235, 235, 235))
    d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(58, 104, 138))
    for ang in (45, 135, 225, 315):
        import math
        px, py = cx + 11 * math.cos(math.radians(ang)), cy + 11 * math.sin(math.radians(ang))
        d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(200, 60, 50))


def scene_flags(d, x, y, w, h):
    """Two flags over a hall silhouette: China and North Korea."""
    d.rectangle([x, y, x + w, y + h], fill=(178, 52, 48))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(90, 30, 28))
    # Great Hall silhouette
    d.rectangle([x + 16, y + 44, x + w - 16, y + h - 30], fill=(120, 34, 30))
    for i in range(7):
        cx = x + 36 + i * (w - 72) // 6
        d.rectangle([cx - 4, y + 50, cx + 4, y + h - 30], fill=(240, 210, 140))
    d.polygon([(x + 8, y + 44), (x + w // 2, y + 22),
               (x + w - 8, y + 44)], fill=(150, 44, 40))
    # flag poles + flags
    d.line([(x + 26, y + 6), (x + 26, y + 46)], fill=(240, 230, 210), width=3)
    d.polygon([(x + 26, y + 6), (x + 76, y + 14), (x + 26, y + 24)],
              fill=(220, 30, 30))
    d.line([(x + w - 26, y + 6), (x + w - 26, y + 46)], fill=(240, 230, 210), width=3)
    d.polygon([(x + w - 26, y + 6), (x + w - 76, y + 14), (x + w - 26, y + 24)],
              fill=(30, 60, 160))
    d.ellipse([x + w - 60, y + 12, x + w - 50, y + 22], fill=(255, 255, 255))
    d.text((x + 10, y + h - 26), "BEIJING", font=font(SANS_B, 14),
           fill=(245, 240, 228))


def scene_capitol(d, x, y, w, h):
    """US Capitol dome above a document."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 232, 238))
    d.rectangle([x, y, x + w, y + 22], fill=(38, 84, 124))
    # dome
    cx = x + w // 2
    d.pieslice([cx - 34, y + 24, cx + 34, y + 66], 180, 360, fill=(120, 125, 130))
    d.rectangle([cx - 38, y + 56, cx + 38, y + 64], fill=(105, 110, 115))
    d.rectangle([cx - 48, y + 64, cx + 48, y + 70], fill=(90, 95, 100))
    d.line([(cx, y + 18), (cx, y + 26)], fill=(60, 60, 60), width=3)
    d.ellipse([cx - 3, y + 15, cx + 3, y + 21], fill=(60, 60, 60))
    # document
    d.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 6], fill=(255, 255, 255))
    d.rectangle([x + 14, y + h - 22, x + w - 14, y + h - 6],
                outline=(120, 120, 120), width=1)
    d.line([(x + 22, y + h - 14), (x + w - 22, y + h - 14)],
           fill=(150, 150, 150), width=2)
    d.text((x + 10, y + 4), "WASHINGTON", font=font(SANS_B, 13),
           fill=(245, 240, 228))


def scene_thermo(d, x, y, w, h):
    """Globe and a thermometer past 2 degrees."""
    d.rectangle([x, y, x + w, y + h], fill=(252, 226, 190))
    # globe
    cx, cy = x + w // 2 - 26, y + h // 2 + 4
    d.ellipse([cx - 36, cy - 36, cx + 36, cy + 36], fill=(70, 130, 180))
    d.ellipse([cx - 22, cy - 28, cx + 4, cy - 4], fill=(90, 160, 90))
    d.ellipse([cx - 4, cy + 6, cx + 26, cy + 30], fill=(90, 160, 90))
    # thermometer
    tx = x + w - 44
    d.rounded_rectangle([tx - 8, y + 10, tx + 8, y + h - 34], radius=8,
                        fill=(255, 255, 255), outline=(150, 60, 50), width=2)
    d.rectangle([tx - 3, y + 20, tx + 3, y + h - 44], fill=(200, 60, 50))
    d.ellipse([tx - 14, y + h - 48, tx + 14, y + h - 20], fill=(200, 60, 50))
    d.text((tx - 24, y + h - 18), "+2°C", font=font(SANS_B, 18), fill=(164, 30, 34))
    # sun
    d.ellipse([x + 10, y + 8, x + 34, y + 32], fill=(240, 180, 60))


def scene_bridge(d, x, y, w, h):
    """Green wildlife overpass arching over a highway, with a deer."""
    d.rectangle([x, y, x + w, y + h], fill=(190, 216, 235))
    d.rectangle([x, y + h - 22, x + w, y + h], fill=(70, 70, 70))
    for i in range(6):
        xx = x + 20 + i * (w - 40) // 5
        d.rectangle([xx, y + h - 13, xx + 16, y + h - 9], fill=(240, 220, 90))
    # green arch bridge
    d.pieslice([x + 8, y + 34, x + w - 8, y + h + 20], 180, 360, fill=(96, 160, 80))
    d.pieslice([x + 34, y + 60, x + w - 34, y + h + 20], 180, 360, fill=(190, 216, 235))
    d.arc([x + 8, y + 34, x + w - 8, y + h + 20], 180, 360, fill=(60, 110, 55), width=3)
    # trees on bridge
    for tx in (x + 46, x + w // 2, x + w - 52):
        d.polygon([(tx, y + 44), (tx - 12, y + 68), (tx + 12, y + 68)],
                  fill=(46, 110, 62))
    # deer silhouette on the bridge
    dx, dy = x + w // 2 - 8, y + 62
    d.ellipse([dx, dy, dx + 24, dy + 11], fill=(90, 60, 40))
    d.ellipse([dx + 18, dy - 9, dx + 30, dy + 2], fill=(90, 60, 40))
    d.line([(dx + 22, dy - 7), (dx + 18, dy - 18)], fill=(90, 60, 40), width=3)
    d.line([(dx + 26, dy - 7), (dx + 24, dy - 18)], fill=(90, 60, 40), width=3)
    for lx in (dx + 3, dx + 19):
        d.line([(lx, dy + 9), (lx, dy + 19)], fill=(90, 60, 40), width=3)
    d.text((x + 10, y + 6), "CALIFORNIA", font=font(SANS_B, 14), fill=(40, 60, 40))


# ---------------------------------------------------------------- page
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin
    inner = W - 2 * M

    # ---- masthead
    d.text((W // 2, 34), "THE WORLD", font=font(SERIF, 96),
           fill=INK, anchor="ma")
    hline(d, M, W - M, 128, 3)
    d.text((M, 140), "THURSDAY 3 DECEMBER 2026", font=font(SANS_B, 24),
           fill=RED)
    d.text((W - M, 140), "ONE IMAGE  •  SIX STORIES", font=font(SANS_B, 20),
           fill=GREY, anchor="ra")
    hline(d, M, W - M, 172, 2)

    # ---- lead story
    ly = 190
    d.text((M, ly), "LEAD STORY", font=font(SANS_B, 20), fill=RED)
    hl_font = font(SERIF, 54)
    while d.textlength("KYIV UNDER FIRE", font=hl_font) > 540 and hl_font.size > 30:
        hl_font = font(SERIF, hl_font.size - 2)
    d.text((M, ly + 28), "KYIV UNDER FIRE", font=hl_font, fill=INK)
    y = para(d, M, ly + 100,
             "Russian drones hit the German embassy — 24 killed across Ukraine",
             font(SERIF, 22), 520, leading=28)
    body = ("A Russian drone came down beside the German embassy in Kyiv, "
            "shattering windows and setting cars ablaze by the National "
            "Opera. Eight were killed in the capital, 24 across Ukraine.")
    y = para(d, M, y + 12, body, font(SERIF_R, 20), 520, leading=26)
    d.text((M, y + 10), "Sources: BBC, Reuters — reported 3 December 2026",
           font=font(SANS, 15), fill=GREY)

    # lead illustration, right side
    ix, iy, iw, ih = 600, ly, 388, 300
    scene_kyiv(d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=RULE, width=2)

    # divider under lead
    hline(d, M, W - M, 505, 2)

    # ---- grid of five stories
    stories = [
        ("MIGRATION", "224 DEAD AS BOAT SINKS OFF MAURITANIA",
         "A migrant boat capsized off the Mauritanian coast; at least 224 "
         "people died and dozens are missing, officials said.",
         scene_sea),
        ("ASIA", "XI WELCOMES KIM TO BEIJING",
         "China's president hosted North Korea's leader and pledged stronger "
         "economic and diplomatic ties between the two countries.",
         scene_flags),
        ("UNITED STATES", "EPSTEIN FILES BILL REACHES TRUMP",
         "The Senate passed the Epstein Files Transparency Act II by "
         "unanimous consent. The bill now sits on the president's desk.",
         scene_capitol),
        ("CLIMATE", "NOVEMBER PASSES 2°C ABOVE PRE-INDUSTRIAL",
         "Last month was the first ever more than 2°C above the "
         "pre-industrial level, scientists confirmed.",
         scene_thermo),
        ("ENVIRONMENT", "WORLD'S LARGEST WILDLIFE BRIDGE OPENS",
         "California opened the biggest ecoduct on Earth, a green overpass "
         "letting animals cross a busy highway safely.",
         scene_bridge),
    ]
    gx, gy = M, 520
    gw, gh = 296, 206
    gap = 16
    for i, (kick, head, summ, scene) in enumerate(stories):
        row, col = divmod(i, 3)
        x = gx + col * (gw + gap)
        yy = gy + row * (gh + 8)
        if row == 1:  # second row: two wider cards
            x = gx + (i - 3) * (468 + gap)
            w = 468
        else:
            w = gw
        # illustration
        ih2 = 84
        scene(d, x, yy, w, ih2)
        d.rectangle([x, yy, x + w, yy + ih2], outline=RULE, width=2)
        ty = yy + ih2 + 5
        d.text((x, ty), kick, font=font(SANS_B, 14), fill=RED)
        ty += 18
        ty = para(d, x, ty, head, font(SERIF, 18), w, leading=21)
        ty = para(d, x, ty + 2, summ, font(SERIF_R, 14), w, leading=16)

    # ---- footer
    fy = 966
    hline(d, M, W - M, fy - 12, 2)
    d.text((W // 2, fy), "All six stories reported on Thursday 3 December 2026  •  Sources: BBC · Reuters · AP · The Hindu",
           font=font(SANS, 15), fill=GREY, anchor="ma")

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
