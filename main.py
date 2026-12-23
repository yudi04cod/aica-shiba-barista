#!/usr/bin/env python3
"""Entry for make.fun competition u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.

Draws an original 1024x1024 illustration of a focused Shiba Inu barista
pouring latte art, using only Pillow. Deterministic, no network.
"""
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

S = 3  # supersampling factor, downscaled at the end


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(coords):
    return [(sc(x), sc(y)) for x, y in coords]


def main() -> None:
    img = Image.new("RGB", (1024 * S, 1024 * S), (247, 231, 205))
    d = ImageDraw.Draw(img, "RGBA")

    # Cafe wall with soft vertical panels
    for i in range(8):
        shade = (247, 231, 205) if i % 2 == 0 else (240, 219, 186)
        d.rectangle(box(i * 128, 0, (i + 1) * 128, 770), fill=shade)
    # Window with morning light, top right
    d.rounded_rectangle(box(742, 70, 972, 360), radius=sc(24), fill=(186, 220, 232), outline=(146, 102, 66), width=sc(10))
    d.line(pts([(857, 70), (857, 360)]), fill=(146, 102, 66), width=sc(8))
    d.line(pts([(742, 215), (972, 215)]), fill=(146, 102, 66), width=sc(8))
    d.ellipse(box(880, 105, 945, 170), fill=(255, 214, 110))
    # Hanging lamps
    for lx in (150, 520):
        d.line(pts([(lx, 0), (lx, 92)]), fill=(90, 64, 44), width=sc(6))
        d.polygon(pts([(lx - 62, 150), (lx + 62, 150), (lx + 30, 88), (lx - 30, 88)]), fill=(64, 110, 104))
        d.ellipse(box(lx - 26, 138, lx + 26, 178), fill=(255, 222, 140))
    # Shelf with cups, top left
    d.rectangle(box(56, 300, 330, 322), fill=(146, 102, 66))
    for i, col in enumerate([(196, 84, 70), (64, 110, 104), (232, 176, 84)]):
        cx = 105 + i * 82
        d.rounded_rectangle(box(cx - 28, 252, cx + 28, 300), radius=sc(8), fill=col)
        d.arc(box(cx + 18, 258, cx + 48, 292), start=270, end=90, fill=col, width=sc(7))

    # Counter
    d.rectangle(box(0, 770, 1024, 1024), fill=(150, 102, 64))
    d.rectangle(box(0, 770, 1024, 806), fill=(176, 126, 80))
    for y in (850, 925):
        d.line(pts([(0, y), (1024, y)]), fill=(128, 84, 50), width=sc(5))

    orange = (222, 140, 62)
    dark_orange = (196, 110, 44)
    cream = (255, 243, 222)

    # Body: teal shirt + cream apron behind the counter
    d.polygon(pts([(300, 1024), (330, 640), (560, 640), (610, 1024)]), fill=(64, 110, 104))
    d.polygon(pts([(368, 1024), (392, 690), (522, 690), (548, 1024)]), fill=cream)
    d.line(pts([(392, 690), (368, 1024)]), fill=(214, 196, 164), width=sc(6))
    d.line(pts([(522, 690), (548, 1024)]), fill=(214, 196, 164), width=sc(6))
    # Red neckerchief
    d.polygon(pts([(392, 648), (522, 648), (457, 742)]), fill=(196, 84, 70))
    d.ellipse(box(432, 632, 482, 678), fill=(172, 66, 54))

    # Ears
    d.polygon(pts([(292, 330), (268, 140), (420, 238)]), fill=dark_orange)
    d.polygon(pts([(316, 300), (304, 196), (388, 252)]), fill=(244, 178, 140))
    d.polygon(pts([(622, 330), (648, 140), (496, 238)]), fill=dark_orange)
    d.polygon(pts([(600, 300), (612, 196), (528, 252)]), fill=(244, 178, 140))

    # Head
    d.ellipse(box(252, 210, 664, 660), fill=orange)
    # Cream cheeks and muzzle
    d.ellipse(box(300, 420, 616, 660), fill=cream)
    d.ellipse(box(252, 360, 420, 580), fill=orange)
    d.ellipse(box(496, 360, 664, 580), fill=orange)
    d.ellipse(box(356, 452, 560, 642), fill=cream)
    # Forehead tuft
    d.polygon(pts([(430, 226), (458, 176), (478, 224), (500, 182), (512, 232)]), fill=dark_orange)
    # Eyebrow dots (classic shiba) raised in concentration
    d.ellipse(box(352, 356, 404, 384), fill=cream)
    d.ellipse(box(512, 356, 564, 384), fill=cream)
    # Focused eyes looking down-right at the cup
    for ex in (378, 538):
        d.ellipse(box(ex - 30, 398, ex + 30, 458), fill=(255, 255, 255))
        d.ellipse(box(ex - 6, 414, ex + 28, 452), fill=(52, 36, 28))
        d.ellipse(box(ex + 6, 420, ex + 18, 434), fill=(255, 255, 255))
    # Determined brows
    d.line(pts([(338, 392), (414, 404)]), fill=(120, 70, 34), width=sc(11))
    d.line(pts([(578, 392), (502, 404)]), fill=(120, 70, 34), width=sc(11))
    # Nose and small serious mouth
    d.ellipse(box(424, 512, 492, 562), fill=(52, 36, 28))
    d.ellipse(box(440, 520, 466, 536), fill=(120, 96, 88))
    d.line(pts([(458, 562), (458, 586)]), fill=(120, 70, 34), width=sc(7))
    d.arc(box(416, 556, 458, 606), start=20, end=110, fill=(120, 70, 34), width=sc(7))
    d.arc(box(458, 556, 500, 606), start=70, end=160, fill=(120, 70, 34), width=sc(7))
    # Blush
    d.ellipse(box(300, 492, 372, 536), fill=(244, 160, 130, 170))
    d.ellipse(box(544, 492, 616, 536), fill=(244, 160, 130, 170))
    # Tongue tip of concentration
    d.rounded_rectangle(box(446, 596, 478, 640), radius=sc(14), fill=(238, 130, 150))

    # Left paw resting on the counter
    d.polygon(pts([(330, 700), (252, 800), (318, 830), (392, 742)]), fill=orange)
    d.ellipse(box(232, 782, 340, 852), fill=cream)
    for tx in (262, 292, 322):
        d.line(pts([(tx, 800), (tx, 830)]), fill=(196, 160, 130), width=sc(5))

    # Right arm reaching to the pitcher
    d.polygon(pts([(560, 680), (700, 560), (756, 616), (620, 756)]), fill=orange)
    # Steel milk pitcher, tilted
    d.polygon(pts([(688, 470), (812, 420), (846, 560), (724, 620)]), fill=(196, 204, 210), outline=(120, 132, 142))
    d.polygon(pts([(688, 470), (812, 420), (826, 472), (700, 522)]), fill=(222, 230, 236))
    d.ellipse(box(676, 442, 826, 502), fill=(255, 250, 238), outline=(120, 132, 142), width=sc(5))
    # Pitcher spout lip and handle
    d.polygon(pts([(676, 452), (628, 492), (686, 500)]), fill=(176, 186, 194))
    d.arc(box(792, 452, 892, 580), start=270, end=100, fill=(120, 132, 142), width=sc(14))
    # Paw gripping the pitcher
    d.ellipse(box(700, 540, 800, 630), fill=cream)
    for tx in (728, 756, 784):
        d.line(pts([(tx, 556), (tx - 6, 596)]), fill=(196, 160, 130), width=sc(5))

    # Milk stream curving into the cup
    stream = []
    for i in range(31):
        t = i / 30
        x = 640 + 118 * t + 26 * math.sin(t * math.pi)
        y = 492 + 252 * t
        stream.append((x, y))
    d.line(pts(stream), fill=(255, 250, 238), width=sc(13))
    d.line(pts(stream), fill=(255, 255, 255), width=sc(6))

    # Cup and saucer on the counter
    d.ellipse(box(640, 856, 920, 916), fill=(232, 222, 204), outline=(190, 172, 146), width=sc(5))
    d.polygon(pts([(664, 756), (896, 756), (862, 884), (698, 884)]), fill=(250, 246, 238), outline=(190, 172, 146))
    d.arc(box(856, 772, 946, 862), start=270, end=90, fill=(190, 172, 146), width=sc(16))
    d.ellipse(box(664, 724, 896, 788), fill=(250, 246, 238), outline=(190, 172, 146), width=sc(5))
    d.ellipse(box(682, 732, 878, 780), fill=(122, 74, 42))
    # Latte-art heart in the crema
    hx, hy = 780, 756
    d.ellipse(box(hx - 42, hy - 20, hx - 2, hy + 8), fill=cream)
    d.ellipse(box(hx + 2, hy - 20, hx + 42, hy + 8), fill=cream)
    d.polygon(pts([(hx - 40, hy - 2), (hx + 40, hy - 2), (hx, hy + 26)]), fill=cream)
    # Steam curls
    for sx in (716, 780, 844):
        curl = [(sx + 16 * math.sin(i / 4.2), 700 - i * 7) for i in range(15)]
        d.line(pts(curl), fill=(255, 255, 255, 190), width=sc(8))

    # Scattered coffee beans
    for bx, by, ang in [(120, 900, 0.5), (196, 952, -0.4), (560, 936, 0.9), (958, 962, 0.2), (88, 968, 1.2)]:
        d.ellipse(box(bx - 26, by - 17, bx + 26, by + 17), fill=(96, 58, 34))
        d.line(pts([(bx - 20 * math.cos(ang), by - 20 * math.sin(ang)),
                    (bx + 20 * math.cos(ang), by + 20 * math.sin(ang))]),
               fill=(64, 38, 22), width=sc(5))

    img = img.resize((1024, 1024), Image.LANCZOS)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
