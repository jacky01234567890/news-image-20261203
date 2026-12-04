#!/usr/bin/env python3
"""Draw the front page for Thursday 3 December 2026.

A single 1024x1024 newspaper front page: masthead with the date, one lead
story with a drawn illustration, four secondary stories, and eight briefs.
Everything is drawn with Pillow primitives -- no external images, no random
numbers -- so the output is byte-identical on every run.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
SEA = (38, 84, 124)
SEA_DARK = (24, 58, 90)
SKY = (214, 228, 238)
FLAME = (232, 116, 30)
FLAME_DARK = (205, 60, 20)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = "DejaVuSerif-Bold.ttf"
SERIF_REG = "DejaVuSerif.ttf"
SANS = "DejaVuSans-Bold.ttf"
SANS_REG = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, color, max_width, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x, y, w, width=2, color=RULE):
    draw.line([(x, y), (x + w, y)], fill=color, width=width)


def kicker(draw, x, y, text, size=17):
    f = font(SANS, size)
    draw.text((x, y), text.upper(), font=f, fill=RED)
    return y + size + 8


# ---------------------------------------------------------------- icons

def draw_flames(draw, cx, base, scale=1.0):
    """A small stylised flame cluster, centred on cx, sitting on base."""
    pts = [
        (cx - 52 * scale, base),
        (cx - 46 * scale, base - 34 * scale),
        (cx - 28 * scale, base - 22 * scale),
        (cx - 30 * scale, base - 52 * scale),
        (cx - 12 * scale, base - 30 * scale),
        (cx - 4 * scale, base - 66 * scale),
        (cx + 8 * scale, base - 34 * scale),
        (cx + 22 * scale, base - 56 * scale),
        (cx + 24 * scale, base - 26 * scale),
        (cx + 44 * scale, base - 40 * scale),
        (cx + 50 * scale, base),
    ]
    draw.polygon(pts, fill=FLAME)
    inner = [
        (cx - 26 * scale, base),
        (cx - 20 * scale, base - 22 * scale),
        (cx - 8 * scale, base - 12 * scale),
        (cx - 4 * scale, base - 34 * scale),
        (cx + 10 * scale, base - 16 * scale),
        (cx + 22 * scale, base - 28 * scale),
        (cx + 24 * scale, base),
    ]
    draw.polygon(inner, fill=FLAME_DARK)


def draw_tanker_scene(draw, box):
    """Lead illustration: a tanker ablaze in a strait, a mine below."""
    x0, y0, x1, y1 = box
    h = y1 - y0
    sea_y = y0 + int(h * 0.52)
    draw.rectangle(box, fill=SKY)
    # sun and haze
    draw.ellipse([x1 - 100, y0 + 12, x1 - 44, y0 + 68], fill=(240, 214, 150))
    # distant shore
    draw.polygon(
        [(x0, sea_y - 14), (x0 + 180, sea_y - 28), (x0 + 360, sea_y - 14),
         (x0 + 560, sea_y - 30), (x1, sea_y - 14), (x1, sea_y + 4), (x0, sea_y + 4)],
        fill=(150, 168, 150),
    )
    # sea
    draw.rectangle([x0, sea_y, x1, y1], fill=SEA)
    for wx in range(x0 + 30, x1 - 20, 90):
        draw.arc([wx, sea_y + 12, wx + 56, sea_y + 26], 0, 180, fill=(150, 190, 220), width=2)
        draw.arc([wx + 20, sea_y + 42, wx + 76, sea_y + 56], 0, 180, fill=(120, 170, 205), width=2)
    # tanker hull
    hx0, hy = x0 + 90, sea_y
    draw.polygon(
        [(hx0, hy), (hx0 + 620, hy), (hx0 + 660, hy + 30),
         (hx0 + 620, hy + 46), (hx0 + 40, hy + 46), (hx0, hy + 26)],
        fill=(52, 52, 52),
    )
    draw.rectangle([hx0 + 30, hy + 46, hx0 + 640, hy + 51], fill=RED)
    # deck, funnel, bridge
    draw.rectangle([hx0 + 60, hy - 22, hx0 + 420, hy], fill=(120, 116, 108))
    draw.rectangle([hx0 + 470, hy - 44, hx0 + 520, hy], fill=(240, 240, 235))
    draw.rectangle([hx0 + 478, hy - 38, hx0 + 512, hy - 26], fill=(70, 110, 150))
    draw.rectangle([hx0 + 540, hy - 30, hx0 + 580, hy], fill=(200, 60, 40))
    draw.rectangle([hx0 + 540, hy - 30, hx0 + 580, hy - 23], fill=(30, 30, 30))
    # fire and smoke over the bow deck (kept inside the scene box)
    draw_flames(draw, hx0 + 250, hy - 16, 0.8)
    draw_flames(draw, hx0 + 330, hy - 16, 0.6)
    for i, (sx, sy, r) in enumerate([(hx0 + 225, hy - 48, 13), (hx0 + 268, hy - 58, 15),
                                     (hx0 + 315, hy - 50, 12), (hx0 + 292, hy - 64, 10)]):
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(96, 96, 96))
    # sea mine, lower right
    mx, my = x1 - 120, y1 - 52
    draw.ellipse([mx - 24, my - 24, mx + 24, my + 24], fill=(24, 24, 24))
    for ang in range(0, 360, 45):
        import math
        dx = math.cos(math.radians(ang)) * 28
        dy = math.sin(math.radians(ang)) * 28
        draw.line([(mx + dx * 0.7, my + dy * 0.7), (mx + dx, my + dy)],
                  fill=(24, 24, 24), width=4)
    draw.text((mx - 104, my - 8), "SEA MINE", font=font(SANS, 14), fill=(220, 220, 220))
    # caption
    draw.rectangle([x0, y1 - 26, x1, y1], fill=(18, 18, 18))
    draw.text((x0 + 12, y1 - 21),
              "A tanker burns in the eastern Strait of Hormuz after striking a mine.",
              font=font(SANS_REG, 14), fill=(245, 243, 234))


def draw_shop_icon(draw, cx, top, w=120, h=64):
    """Damaged shopping centre: block, broken roofline, smoke."""
    x0 = cx - w // 2
    for sx, sy, r in [(cx - 34, top + 2, 9), (cx - 14, top - 6, 12), (cx + 8, top + 0, 8)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 120))
    draw.rectangle([x0, top + 22, x0 + w, top + h], fill=(168, 152, 128))
    draw.polygon([(x0, top + 22), (x0 + 30, top + 6), (x0 + 52, top + 18),
                  (x0 + 78, top + 10), (x0 + w, top + 22)], fill=(120, 104, 84))
    for i in range(4):
        draw.rectangle([x0 + 10 + i * 28, top + 34, x0 + 28 + i * 28, top + 52],
                       fill=(70, 90, 110))


def draw_bitcoin_icon(draw, cx, top):
    """Bitcoin disc with a falling arrow."""
    draw.ellipse([cx - 34, top, cx + 34, top + 68], fill=(240, 168, 40))
    draw.ellipse([cx - 34, top, cx + 34, top + 68], outline=(150, 96, 10), width=3)
    draw.text((cx - 17, top + 12), "B", font=font(SANS, 44), fill=(255, 255, 255))
    draw.line([(cx + 44, top + 6), (cx + 44, top + 52)], fill=RED, width=5)
    draw.polygon([(cx + 32, top + 40), (cx + 56, top + 40), (cx + 44, top + 62)], fill=RED)


def draw_missile_icon(draw, cx, top):
    """A missile streaking down, with a burst below."""
    draw.polygon([(cx - 10, top + 44), (cx, top), (cx + 10, top + 44),
                  (cx + 5, top + 40), (cx - 5, top + 40)], fill=(90, 90, 90))
    draw.polygon([(cx - 16, top + 40), (cx - 8, top + 52), (cx - 4, top + 40)], fill=RED)
    draw.polygon([(cx + 16, top + 40), (cx + 8, top + 52), (cx + 4, top + 40)], fill=RED)
    for dx, dy, r in [(-14, 62, 7), (0, 68, 9), (14, 62, 7)]:
        draw.ellipse([cx + dx - r, top + dy - r, cx + dx + r, top + dy + r], fill=FLAME)


def draw_wave_icon(draw, cx, top):
    """Flood waves over rooftops."""
    draw.polygon([(cx - 58, top + 44), (cx - 30, top + 18), (cx - 2, top + 44)], fill=(120, 90, 70))
    draw.polygon([(cx + 2, top + 44), (cx + 30, top + 18), (cx + 58, top + 44)], fill=(140, 108, 84))
    for wy in (top + 48, top + 60):
        draw.arc([cx - 58, wy, cx - 6, wy + 18], 180, 360, fill=SEA, width=4)
        draw.arc([cx + 6, wy, cx + 58, wy + 18], 180, 360, fill=SEA, width=4)


# ---------------------------------------------------------------- page

def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 40  # side margin
    cw = W - 2 * mx  # content width

    # ---- masthead
    rule(d, mx, 22, cw, 4)
    title = "THE WORLD IN ONE DAY"
    tf = font(SERIF, 56)
    d.text(((W - d.textlength(title, font=tf)) / 2, 30), title, font=tf, fill=INK)
    rule(d, mx, 98, cw, 2)
    date_f = font(SERIF, 27)
    date = "Thursday 3 December 2026"
    d.text(((W - d.textlength(date, font=date_f)) / 2, 104), date, font=date_f, fill=RED)
    sub_f = font(SANS_REG, 16)
    sub = "One day's world news — every story below happened or was first reported on this day"
    d.text(((W - d.textlength(sub, font=sub_f)) / 2, 140), sub, font=sub_f, fill=GREY)
    rule(d, mx, 168, cw, 2)

    # ---- lead story
    y = 182
    y = kicker(d, mx, y, "The lead — Strait of Hormuz")
    hf = font(SERIF, 42)
    y = para(d, mx, y, "Tanker explodes on a mine in the Strait of Hormuz",
             hf, INK, cw, leading=48)
    y += 4
    deck = ("Iran's Revolutionary Guards say an oil tanker exploded and caught fire after "
            "hitting a sea mine while leaving the strait by a route Tehran calls "
            "unauthorised. The ship was not named.")
    y = para(d, mx, y, deck, font(SERIF_REG, 19), INK, cw, leading=24)
    y += 8
    draw_tanker_scene(d, (mx, y, mx + cw, y + 132))
    y += 132 + 12
    rule(d, mx, y, cw, 2)
    y += 10

    # ---- secondaries: four columns
    sec_y = y
    col_w = (cw - 3 * 18) // 4
    secondaries = [
        ("Kyiv hit again", draw_shop_icon,
         "Russian strike on a shopping centre kills at least four",
         "A Russian strike hit the Oasis centre in Obolon on Thursday morning, the mayor "
         "says. Drones killed at least six more around the capital."),
        ("Markets", draw_bitcoin_icon,
         "Bitcoin plunges 14% in a day",
         "Bitcoin fell below $51,000, its worst day since the FTX collapse, after US "
         "agencies urged rapid encryption upgrades."),
        ("Saudi Arabia", draw_missile_icon,
         "Houthi strike kills Syria's navy chief",
         "A Houthi strike in Saudi Arabia killed Syria's navy commander and three other "
         "officers. Missile debris injured four in Riyadh."),
        ("Nepal", draw_wave_icon,
         "Nearly 4,000 flood missing declared dead",
         "Nepal says 3,915 people missing since August's floods are now confirmed dead, "
         "clearing the way for death certificates."),
    ]
    sec_bottom = sec_y
    for i, (kick, icon, head, body) in enumerate(secondaries):
        x = mx + i * (col_w + 18)
        yy = sec_y
        yy = kicker(d, x, yy, kick, size=14)
        icon(d, x + col_w // 2, yy + 8)
        yy += 70
        yy = para(d, x, yy, head, font(SERIF, 19), INK, col_w, leading=22)
        yy += 4
        yy = para(d, x, yy, body, font(SANS_REG, 13), INK, col_w, leading=17)
        sec_bottom = max(sec_bottom, yy)
        if i < 3:
            d.line([(x + col_w + 9, sec_y), (x + col_w + 9, sec_bottom)], fill=(200, 194, 182), width=1)
    y = sec_bottom + 10
    rule(d, mx, y, cw, 2)
    y += 8

    # ---- briefs
    bf = font(SANS, 17)
    d.text((mx, y), "IN BRIEF", font=bf, fill=INK)
    d.text((mx + 112, y + 2), "— more of Thursday's news, in short",
           font=font(SANS_REG, 14), fill=GREY)
    y += 24
    briefs = [
        ("Israel:", "Gadi Eisenkot is back on track to unseat Netanyahu as allied lawmakers break ranks."),
        ("India:", "The Rajya Sabha passes bills to expand the legislature and redraw the electoral map."),
        ("Washington:", "Nvidia chief Jensen Huang testifies to the Senate Banking Committee, pressed on China."),
        ("France:", "Météo-France says 2026 was France's hottest year on record, averaging 15°C."),
        ("Climate:", "Preliminary Copernicus data put November about 2.05°C above pre-industrial levels — a record."),
        ("Britain:", "The government plans to ban hospitals, schools and councils from paying hacker ransoms."),
        ("Europe:", "Germany summons Russia's ambassador; Denmark and France sign a nuclear deterrence pact."),
        ("Gaza:", "The US-led stabilisation force could deploy up to 500 troops within 60 days, from Rafah."),
    ]
    bcol_w = (cw - 30) // 2
    row_h = 42
    for i, (lead, text) in enumerate(briefs):
        col = i % 2
        row = i // 2
        x = mx + col * (bcol_w + 30)
        yy = y + row * row_h
        d.text((x, yy), "▪", font=font(SANS, 14), fill=RED)
        tx = x + 16
        lf = font(SANS, 14)
        lw = d.textlength(lead, font=lf)
        d.text((tx, yy), lead, font=lf, fill=INK)
        # wrap the rest of the line after the lead-in
        rest = wrap(d, text, font(SANS_REG, 14), bcol_w - 16 - lw)
        if rest:
            d.text((tx + lw + 4, yy), rest[0], font=font(SANS_REG, 14), fill=INK)
            yy2 = yy + 18
            for line in rest[1:]:
                d.text((tx, yy2), line, font=font(SANS_REG, 14), fill=INK)
                yy2 += 18
    y += 4 * row_h + 2

    # ---- footer
    rule(d, mx, y, cw, 2)
    foot = "All stories above happened or were first reported on Thursday 3 December 2026."
    ff = font(SANS_REG, 14)
    d.text(((W - d.textlength(foot, font=ff)) / 2, y + 8), foot, font=ff, fill=GREY)

    return img


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
    img = build()
    img.save(out, format="PNG", optimize=True)
    print("wrote", os.path.abspath(out))


if __name__ == "__main__":
    main()
