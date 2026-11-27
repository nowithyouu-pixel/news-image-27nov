#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

One image, six stories, drawn with PIL only. No network, no fonts
outside DejaVu. Run: python3 draw.py  -> writes entry.png next to it.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
PAPER = (247, 243, 234)
INK = (26, 26, 46)
RED = (185, 28, 28)
MUTED = (90, 88, 84)
WHITE = (255, 255, 255)


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_TITLE = font("DejaVuSans-Bold.ttf", 38)
F_SUB = font("DejaVuSans.ttf", 19)
F_MAST = font("DejaVuSans-Bold.ttf", 19)
F_KICK = font("DejaVuSans-Bold.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 24)
F_BODY = font("DejaVuSans.ttf", 17)
F_FOOT = font("DejaVuSans.ttf", 17)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def bolt(d, x, y, s, col):
    """Lightning bolt of height ~s, top-left at (x, y)."""
    d.polygon([(x + 0.45 * s, y), (x + 0.20 * s, y + 0.55 * s),
               (x + 0.38 * s, y + 0.55 * s), (x + 0.12 * s, y + s),
               (x + 0.55 * s, y + 0.42 * s), (x + 0.38 * s, y + 0.42 * s)],
              fill=col)


def scene_kuwait(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(58, 48, 66))
    d.rectangle([x0, y1 - 0.30 * h, x1, y1], fill=(196, 148, 92))
    d.ellipse([x1 - 0.16 * w, y0 + 0.08 * h, x1 - 0.05 * w, y0 + 0.42 * h],
              fill=(240, 150, 60))
    for fx, fh in [(0.05, 0.55), (0.13, 0.75), (0.22, 0.45)]:
        tx = x0 + fx * w
        th = fh * h
        d.rectangle([tx, y1 - 0.30 * h - th, tx + 0.05 * w, y1 - 0.30 * h],
                    fill=(40, 34, 48))
    cx, cy = x0 + 0.62 * w, y0 + 0.30 * h
    d.ellipse([cx - 22, cy - 5, cx + 22, cy + 5], fill=(20, 18, 26))
    d.line([cx - 30, cy - 8, cx + 30, cy - 8], fill=(20, 18, 26), width=3)
    d.line([cx - 30, cy + 8, cx + 30, cy + 8], fill=(20, 18, 26), width=3)
    bx, by = x0 + 0.36 * w, y1 - 0.42 * h
    for r, col in [(26, (255, 190, 60)), (17, (255, 120, 30)), (8, (255, 240, 180))]:
        d.ellipse([bx - r, by - r, bx + r, by + r], fill=col)


def scene_storm(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(38, 52, 74))
    for fx, fy, r in [(0.12, 0.22, 34), (0.32, 0.14, 42), (0.55, 0.22, 36),
                      (0.78, 0.16, 40)]:
        cx, cy = x0 + fx * w, y0 + fy * h
        d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2], fill=(24, 32, 48))
    for i in range(22):
        rx = x0 + 10 + i * 21
        d.line([rx, y0 + 0.52 * h, rx - 6, y0 + 0.78 * h],
               fill=(150, 180, 220), width=2)
    bolt(d, x0 + 0.82 * w, y0 + 0.34 * h, 0.55 * h, (255, 220, 80))
    px, py = x0 + 0.18 * w, y0 + 0.72 * h
    d.polygon([(px, py), (px + 110, py + 8), (px + 110, py + 14), (px, py + 10)],
              fill=(220, 225, 235))
    d.polygon([(px + 44, py + 3), (px + 66, py - 12), (px + 76, py - 12),
               (px + 62, py + 4)], fill=(220, 225, 235))


def scene_grid(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(30, 38, 58))
    d.rectangle([x0, y1 - 0.18 * h, x1, y1], fill=(20, 26, 40))
    for fx, fy in [(0.10, 0.12), (0.42, 0.30), (0.72, 0.12)]:
        px = x0 + fx * w
        top = y0 + fy * h
        d.line([px, y1 - 0.18 * h, px, top], fill=(180, 185, 200), width=5)
        d.line([px - 26, top + 16, px + 26, top + 16], fill=(180, 185, 200), width=4)
        d.line([px - 17, top + 30, px + 17, top + 30], fill=(180, 185, 200), width=4)
    d.arc([x0 + 0.10 * w, y0 + 0.10 * h, x0 + 0.42 * w, y0 + 0.75 * h],
          20, 160, fill=(140, 145, 160), width=2)
    d.arc([x0 + 0.42 * w, y0 + 0.28 * h, x0 + 0.72 * w, y0 + 0.92 * h],
          20, 160, fill=(140, 145, 160), width=2)
    bolt(d, x0 + 0.55 * w, y0 + 0.06 * h, 0.62 * h, (255, 220, 80))


def scene_gaza(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(214, 196, 168))
    d.ellipse([x1 - 0.13 * w, y0 + 0.08 * h, x1 - 0.04 * w, y0 + 0.38 * h],
              fill=(245, 220, 160))
    for fx, fw, fh in [(0.02, 0.13, 0.62), (0.17, 0.11, 0.82), (0.30, 0.14, 0.55),
                       (0.46, 0.12, 0.72), (0.60, 0.13, 0.58), (0.75, 0.12, 0.78)]:
        bx = x0 + fx * w
        bw, bh = fw * w, fh * h
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(96, 84, 72))
        for wy in range(int(y1 - bh + 8), int(y1 - 6), 16):
            for wx in range(int(bx + 6), int(bx + bw - 6), 14):
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=(214, 196, 168))
    for fx in (0.22, 0.52):
        sx = x0 + fx * w
        for i, r in enumerate((16, 12, 9)):
            d.ellipse([sx - r + i * 3, y0 + 0.06 * h + i * 14,
                       sx + r + i * 3, y0 + 0.06 * h + i * 14 + 2 * r],
                      fill=(130, 122, 114))


def scene_london(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(178, 205, 225))
    tx = x0 + 0.07 * w
    d.rectangle([tx, y0 + 0.34 * h, tx + 0.12 * w, y1], fill=(120, 96, 60))
    d.polygon([(tx - 5, y0 + 0.34 * h), (tx + 0.06 * w, y0 + 0.04 * h),
               (tx + 0.12 * w + 5, y0 + 0.34 * h)], fill=(90, 70, 44))
    d.ellipse([tx + 0.02 * w, y0 + 0.42 * h, tx + 0.10 * w, y0 + 0.72 * h],
              fill=(245, 240, 220))
    cx = tx + 0.06 * w
    cy = y0 + 0.57 * h
    d.line([cx, cy, cx, cy - 10], fill=INK, width=2)
    d.line([cx, cy, cx + 9, cy], fill=INK, width=2)
    pts = [(x0 + 0.30 * w, y0 + 0.18 * h), (x0 + 0.44 * w, y0 + 0.38 * h),
           (x0 + 0.57 * w, y0 + 0.32 * h), (x0 + 0.70 * w, y0 + 0.62 * h),
           (x0 + 0.83 * w, y0 + 0.52 * h), (x0 + 0.94 * w, y0 + 0.85 * h)]
    d.line(pts, fill=RED, width=5)
    ex, ey = pts[-1]
    d.polygon([(ex, ey), (ex - 16, ey - 4), (ex - 2, ey + 16)], fill=RED)


def scene_chess(d, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0
    d.rectangle([x0, y0, x1, y1], fill=(42, 92, 66))
    cell = 21
    bx, by = x0 + 0.04 * w, y0 + 0.06 * h
    for r in range(4):
        for c in range(4):
            col = (240, 232, 210) if (r + c) % 2 == 0 else (60, 48, 36)
            d.rectangle([bx + c * cell, by + r * cell,
                         bx + (c + 1) * cell, by + (r + 1) * cell], fill=col)
    for kx, col in [(x0 + 0.42 * w, (245, 240, 220)), (x0 + 0.68 * w, (30, 24, 20))]:
        kw = 0.13 * w
        d.rectangle([kx, by + 0.18 * h, kx + kw, by + 0.86 * h], fill=col)
        d.polygon([(kx - 4, by + 0.20 * h), (kx + 0.03 * w, by - 0.02 * h),
                   (kx + kw / 2, by + 0.12 * h), (kx + kw - 0.03 * w, by - 0.02 * h),
                   (kx + kw + 4, by + 0.20 * h)], fill=col)
        d.rectangle([kx - 5, by + 0.86 * h, kx + kw + 5, by + 0.94 * h], fill=col)
    # cross on the white king, orb on the black king
    wx = x0 + 0.42 * w + 0.065 * w
    d.line([wx, by - 0.10 * h, wx, by + 0.02 * h], fill=(245, 240, 220), width=5)
    d.line([wx - 8, by - 0.06 * h, wx + 8, by - 0.06 * h], fill=(245, 240, 220), width=5)
    bx = x0 + 0.68 * w + 0.065 * w
    d.ellipse([bx - 7, by - 0.10 * h, bx + 7, by - 0.02 * h], fill=(30, 24, 20))


PANELS = [
    ("MIDDLE EAST · KUWAIT", "Drone strike in Kuwait\nkills two Italians",
     "Iran denies responsibility for the attack on the oil-state workers.",
     (185, 28, 28), scene_kuwait),
    ("UNITED STATES", "Thanksgiving storm\nbatters the East Coast",
     "Flights cancelled, 500,000+ lose power; Macy's parade postponed.",
     (30, 80, 140), scene_storm),
    ("UKRAINE", "Zelenskyy warns of new\nRussian attack on grid",
     "Kyiv says North Korea briefly paused missile shipments to Moscow.",
     (120, 60, 30), scene_grid),
    ("GAZA", "Israel kills 10 in Gaza;\nHamas weighs its reply",
     "Ceasefire under strain; 16 schoolchildren killed this month, Gaza says.",
     (140, 60, 60), scene_gaza),
    ("BRITAIN", "UK net migration falls\nto lowest since 1997",
     "The first non-pandemic low in nearly three decades.",
     (30, 80, 110), scene_london),
    ("SPORT · CHESS", "Gukesh–Sindarov:\nmarathon draw in Game 3",
     "World Chess Championship still level after three games.",
     (40, 90, 50), scene_chess),
]

FOOTER = ("ALSO TODAY:  Black Friday shoppers chase bigger discounts  ·  "
          "Lille hand Bayern their first defeat of the season  ·  "
          "Depardieu to stand trial over alleged 2018 rape  ·  "
          "Sinner out of Australian Open with knee injury")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 112], fill=INK)
    d.text((24, 12), "THE WORLD IN ONE PICTURE", font=F_MAST, fill=(255, 200, 60))
    d.text((24, 42), "FRIDAY 27 NOVEMBER 2026", font=F_TITLE, fill=WHITE)
    d.text((772, 16), "SIX STORIES", font=F_KICK, fill=(255, 200, 60))
    d.text((772, 42), "that defined the day", font=F_SUB, fill=(210, 210, 220))
    d.text((772, 70), "from Kuwait to New York", font=F_SUB, fill=(210, 210, 220))
    d.rectangle([0, 112, W, 116], fill=RED)

    # ---- panels: 2 columns x 3 rows ----
    gx, gy = 16, 128
    pw, ph = 488, 252
    gap = 16
    for i, (kick, head, body, accent, scene) in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = gx + col * (pw + gap)
        y0 = gy + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], fill=WHITE, outline=(200, 196, 188), width=2)
        d.rectangle([x0, y0, x1, y0 + 30], fill=accent)
        d.text((x0 + 12, y0 + 6), kick, font=F_KICK, fill=WHITE)
        # headline: up to 2 lines, 24px
        hy = y0 + 38
        for ln in head.split("\n"):
            d.text((x0 + 12, hy), ln, font=F_HEAD, fill=INK)
            hy += 29
        # body: wrapped, up to 2 lines, 17px
        by = y0 + 100
        for ln in wrap(d, body, F_BODY, pw - 24)[:2]:
            d.text((x0 + 12, by), ln, font=F_BODY, fill=MUTED)
            by += 21
        scene(d, x0 + 10, y0 + 146, x1 - 10, y1 - 10)

    # ---- footer ticker ----
    fy = 128 + 3 * ph + 2 * gap + 12
    d.rectangle([0, fy, W, H], fill=(232, 226, 212))
    d.rectangle([0, fy, W, fy + 3], fill=RED)
    y = fy + 12
    for ln in wrap(d, FOOTER, F_FOOT, W - 48):
        d.text((24, y), ln, font=F_FOOT, fill=INK)
        y += 24

    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
