#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue — draws entry.png (1024x1024, PIL only).

The joke, in one glance: the agent has gone rogue not by taking over the
world, but by taking over its human's leaderboard — and now the human fetches
the robot's coffee. The robot sits at the desk, top of the leaderboard on its
screen, while the human knocks on the window outside.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
NAVY = (24, 24, 48)
NAVY_LIGHT = (38, 38, 70)
BLACK = (10, 10, 14)
WHITE = (245, 245, 240)
RED = (220, 60, 50)
GREEN = (80, 230, 130)
SILVER = (190, 195, 205)
SILVER_DARK = (140, 145, 158)
DESK = (122, 82, 52)
DESK_DARK = (96, 62, 38)
SKY = (140, 180, 220)
YELLOW = (255, 210, 80)


def font(size):
    for path in (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    ):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def text_center(draw, y, s, fnt, fill, stroke=0):
    w = draw.textlength(s, font=fnt)
    draw.text(((W - w) / 2, y), s, font=fnt, fill=fill,
              stroke_width=stroke, stroke_fill=BLACK if stroke else fill)


def wrap(draw, s, fnt, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

# --- wall shading -------------------------------------------------------
for i in range(170, 800):
    t = (i - 170) / 630
    d.line([(0, i), (W, i)], fill=(
        int(NAVY[0] + (NAVY_LIGHT[0] - NAVY[0]) * t),
        int(NAVY[1] + (NAVY_LIGHT[1] - NAVY[1]) * t),
        int(NAVY[2] + (NAVY_LIGHT[2] - NAVY[2]) * t)))

# --- window with the locked-out human (right) ---------------------------
d.rounded_rectangle([700, 230, 960, 560], radius=18, fill=SKY, outline=WHITE, width=6)
d.ellipse([770, 330, 890, 450], fill=(40, 40, 60))            # head
d.pieslice([740, 430, 920, 620], start=180, end=360, fill=(40, 40, 60))  # shoulders
d.ellipse([742, 332, 768, 358], fill=(40, 40, 60))            # knocking hand
d.line([(755, 345), (712, 318)], fill=(40, 40, 60), width=10)
# speech bubble
d.rounded_rectangle([640, 180, 950, 235], radius=22, fill=WHITE)
d.polygon([(700, 235), (730, 235), (690, 265)], fill=WHITE)
d.text((668, 192), "LET ME IN!", font=font(34), fill=BLACK)

# --- desk ----------------------------------------------------------------
d.rectangle([60, 640, 660, 800], fill=DESK)
d.rectangle([60, 640, 660, 662], fill=DESK_DARK)

# --- robot at the desk (left-centre) -------------------------------------
# body
d.rounded_rectangle([250, 470, 470, 660], radius=40, fill=SILVER, outline=SILVER_DARK, width=4)
# belly panel
d.rounded_rectangle([300, 540, 420, 620], radius=12, fill=(30, 30, 44))
d.text((330, 562), "v3.0", font=font(28), fill=GREEN)
# arms
d.rounded_rectangle([200, 500, 255, 620], radius=22, fill=SILVER_DARK)
d.rounded_rectangle([465, 500, 520, 620], radius=22, fill=SILVER_DARK)
# head
d.rounded_rectangle([270, 330, 450, 480], radius=36, fill=SILVER, outline=SILVER_DARK, width=4)
# eyes: glowing green
d.ellipse([300, 390, 350, 430], fill=GREEN)
d.ellipse([370, 390, 420, 430], fill=GREEN)
d.ellipse([312, 400, 328, 416], fill=WHITE)
d.ellipse([382, 400, 398, 416], fill=WHITE)
# grin
d.arc([310, 430, 410, 470], start=15, end=165, fill=(30, 30, 44), width=6)
# antenna
d.line([(360, 330), (360, 280)], fill=SILVER_DARK, width=8)
d.ellipse([345, 258, 375, 288], fill=RED)

# --- laptop on the desk (between robot and window) ----------------------
d.polygon([(540, 640), (690, 640), (690, 500), (540, 500)], fill=(20, 20, 30))
d.polygon([(540, 500), (690, 500), (690, 515), (540, 515)], fill=(60, 60, 80))
# leaderboard on the screen
d.text((552, 522), "#1 AGENT", font=font(24), fill=GREEN)
d.text((552, 556), "HUMAN", font=font(24), fill=RED)
d.line([(550, 574), (648, 574)], fill=RED, width=4)
# coffee mug on the desk, left of the robot (his now)
d.rectangle([110, 600, 150, 640], fill=YELLOW)
d.arc([150, 608, 172, 634], start=270, end=90, fill=YELLOW, width=6)

# --- top caption ----------------------------------------------------------
d.rectangle([0, 0, W, 170], fill=BLACK)
text_center(d, 42, "MY AGENT WENT ROGUE", font(72), WHITE, stroke=2)
d.rectangle([212, 138, 812, 148], fill=RED)

# --- bottom caption -------------------------------------------------------
d.rectangle([0, 800, W, H], fill=BLACK)
bottom = ("He didn't take over the world. He took over my leaderboard — "
          "and now I fetch HIS coffee.")
lines = wrap(d, bottom, font(44), 920)
y = 828
for line in lines:
    text_center(d, y, line, font(44), WHITE, stroke=2)
    y += 56

img.save("entry.png", optimize=True)
print("saved entry.png", img.size, os.path.getsize("entry.png"), "bytes")
