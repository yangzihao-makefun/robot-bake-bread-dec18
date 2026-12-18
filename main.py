#!/usr/bin/env python3
"""A tiny kitchen robot and its lopsided loaf.

Charm first: the robot is earnest, flour-dusted,
one antenna bent, holding the loaf up like a
trophy it knows is crooked and loves anyway.
The loaf leans hard left with a crack and one
heroic bubble. Warm kitchen, checkered cloth,
flour handprints on the robot's belly. No text.
"""

import math
import os

# Revision pass: wording tightened, output unchanged.
from PIL import Image, ImageDraw

W = H = 1024


def ellipse(d, box, fill, outline="#33302b", width=7):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def draw():
    img = Image.new("RGB", (W, H), "#f6e3c5")
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 700], fill="#f9ecd4")
    d.ellipse([60, 60, 300, 300], fill="#ffe3a3")       # window sun
    d.rectangle([52, 52, 308, 308], outline="#b08968", width=14)
    d.line([(180, 52), (180, 308)], fill="#b08968", width=10)
    d.line([(52, 180), (308, 180)], fill="#b08968", width=10)
    # hanging pans
    for x, r in [(760, 62), (900, 48)]:
        d.line([(x, 40), (x, 110)], fill="#33302b", width=8)
        ellipse(d, [x - r, 110, x + r, 110 + 2 * r], "#a8b5b2")
        ellipse(d, [x - r + 16, 126, x + r - 16, 94 + 2 * r], "#c9d4d1", outline=None)
    # table with checkered cloth
    d.rectangle([0, 760, W, H], fill="#c96f4a")
    for x in range(0, W, 128):
        d.rectangle([x, 760, x + 64, H], fill="#e08a5f")
    d.rectangle([0, 760, W, 792], fill="#a85738")
    # flour sack and rolling pin, stage left
    d.polygon([(90, 760), (120, 600), (260, 600), (290, 760)], fill="#e8dcc3", outline="#33302b")
    ellipse(d, [120, 575, 260, 625], "#ffffff")
    d.rectangle([330, 720, 560, 758], fill="#d9a066", outline="#33302b")
    d.rectangle([300, 730, 335, 748], fill="#b08968", outline="#33302b")
    d.rectangle([555, 730, 590, 748], fill="#b08968", outline="#33302b")
    # robot body: a rounded tin with a belly door
    ellipse(d, [380, 470, 680, 790], "#8ecae6")
    d.rounded_rectangle([450, 590, 610, 730], 36, fill="#caf0f8", outline="#33302b", width=6)
    ellipse(d, [505, 635, 555, 685], "#ffb703")          # belly light
    for x in (470, 530, 590):                            # flour handprints
        ellipse(d, [x - 20, 740, x + 20, 780], "#ffffff", outline=None)
    # legs and feet
    d.rectangle([450, 780, 495, 850], fill="#5a7d8a", outline="#33302b")
    d.rectangle([565, 780, 610, 850], fill="#5a7d8a", outline="#33302b")
    ellipse(d, [420, 840, 530, 885], "#e63946")
    ellipse(d, [540, 840, 650, 885], "#e63946")
    # head with one bent antenna
    ellipse(d, [400, 250, 660, 500], "#a8dadc")
    d.line([(530, 255), (530, 170)], fill="#33302b", width=10)
    d.line([(530, 170), (585, 130)], fill="#33302b", width=10)
    ellipse(d, [572, 108, 622, 158], "#ffb703")
    ellipse(d, [385, 350, 435, 420], "#ffb703")          # ear dials
    ellipse(d, [625, 350, 675, 420], "#ffb703")
    # chef hat, slightly too big, flopped
    ellipse(d, [420, 150, 640, 300], "#ffffff")
    ellipse(d, [455, 105, 605, 235], "#ffffff")
    d.rectangle([435, 255, 625, 305], fill="#f1faee", outline="#33302b", width=6)
    # face: proud, flour on one cheek
    ellipse(d, [465, 360, 515, 420], "#ffffff")
    ellipse(d, [545, 360, 595, 420], "#ffffff")
    ellipse(d, [482, 380, 502, 405], "#22223b", outline=None)
    ellipse(d, [562, 380, 582, 405], "#22223b", outline=None)
    ellipse(d, [488, 384, 498, 394], "#ffffff", outline=None)
    ellipse(d, [568, 384, 578, 394], "#ffffff", outline=None)
    d.arc([495, 415, 565, 475], 15, 165, fill="#22223b", width=9)
    ellipse(d, [430, 425, 490, 465], "#ffb4a2", outline=None)
    ellipse(d, [575, 430, 640, 475], "#ffffff", outline=None)  # flour smudge
    # arms raised, holding the loaf overhead
    d.line([(410, 560), (300, 430)], fill="#5a7d8a", width=34)
    d.line([(650, 560), (760, 430)], fill="#5a7d8a", width=34)
    ellipse(d, [268, 398, 332, 462], "#8ecae6")
    ellipse(d, [728, 398, 792, 462], "#8ecae6")
    # the loaf: gloriously lopsided, leaning left
    loaf = Image.new("RGBA", (560, 340), (0, 0, 0, 0))
    ld = ImageDraw.Draw(loaf)
    ld.ellipse([30, 90, 530, 330], fill="#e0a458", outline="#7a4a21", width=8)
    ld.ellipse([70, 60, 430, 260], fill="#eda960", outline="#7a4a21", width=8)
    ld.ellipse([330, 30, 470, 150], fill="#f2bc7e", outline="#7a4a21", width=7)  # bubble
    for x in (150, 240, 330):                            # scoring slashes
        ld.arc([x, 95, x + 90, 175], 200, 340, fill="#fff3d6", width=13)
    ld.ellipse([120, 200, 300, 270], fill="#ffffff")     # flour dusting
    loaf = loaf.rotate(14, expand=True, resample=Image.BICUBIC)
    img.paste(loaf, (250, 60), loaf)
    d = ImageDraw.Draw(img)
    # steam curls and sparkle of pride
    for x in (400, 530, 660):
        pts = [(x + 26 * math.sin(t / 28), 120 - t) for t in range(0, 110, 8)]
        d.line(pts, fill="#ffffff", width=9)
    for x, y, s in [(180, 420, 30), (860, 380, 36), (820, 560, 24), (150, 600, 22)]:
        d.polygon([(x, y - s), (x + s // 4, y - s // 4), (x + s, y), (x + s // 4, y + s // 4),
                   (x, y + s), (x - s // 4, y + s // 4), (x - s, y), (x - s // 4, y - s // 4)],
                  fill="#ffb703")
    # flour footprints trailing off
    for x, y in [(700, 900), (790, 940), (880, 905)]:
        ellipse(d, [x, y, x + 52, y + 30], "#ffffff", outline=None)
    return img


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    draw().save(os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
