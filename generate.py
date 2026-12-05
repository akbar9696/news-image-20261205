#!/usr/bin/env python3
"""Generate the front page of THE WORLD TODAY for Saturday 5 December 2026.

Deterministic: no network, no clock, no randomness. Two runs write
byte-identical PNGs. Output: entry.png, 1024x1024, under 1 MiB.

Every story below was first reported on 5 December 2026 (verified against
at least two sources each). Stories first reported on 4 December or earlier
are listed in the DATE-CHECK strip instead of being used as headlines.
"""

import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 229)
INK = (25, 23, 19)
RED = (158, 27, 27)
BLUE = (29, 78, 121)
GREEN = (46, 107, 52)
GOLD = (146, 104, 12)
GREY = (107, 101, 90)
PANEL = (255, 253, 246)
PANEL_LINE = (201, 193, 172)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


# ---------------------------------------------------------------- icons
# Flat pictograms drawn from primitives. Each draws inside a square
# centred on (cx, cy) with side `s`. One accent colour, no photographs.

def icon_crowd(d, cx, cy, s, c):
    u = s / 10.0
    for dx in (-3.2, 0, 3.2):
        d.ellipse([cx + dx * u - 1.3 * u, cy - 4.2 * u,
                   cx + dx * u + 1.3 * u, cy - 1.6 * u], fill=c)
        d.polygon([(cx + dx * u - 2.2 * u, cy + 4.5 * u),
                   (cx + dx * u + 2.2 * u, cy + 4.5 * u),
                   (cx + dx * u + 1.5 * u, cy - 1.0 * u),
                   (cx + dx * u - 1.5 * u, cy - 1.0 * u)], fill=c)


def icon_justice(d, cx, cy, s, c):
    u = s / 10.0
    d.line([cx, cy - 4.5 * u, cx, cy + 4.5 * u], fill=c, width=max(2, int(u)))
    d.line([cx - 4 * u, cy - 3 * u, cx + 4 * u, cy - 3 * u], fill=c,
           width=max(2, int(u)))
    for dx in (-4, 4):
        d.line([cx + dx * u, cy - 3 * u, cx + dx * u, cy - 0.6 * u], fill=c,
               width=max(1, int(u * 0.6)))
        d.polygon([(cx + dx * u - 2 * u, cy - 0.6 * u),
                   (cx + dx * u + 2 * u, cy - 0.6 * u),
                   (cx + dx * u, cy + 2.2 * u)], outline=c,
                  width=max(1, int(u * 0.5)))
    d.rectangle([cx - 4.5 * u, cy + 4.5 * u, cx + 4.5 * u, cy + 5 * u], fill=c)
    d.ellipse([cx - 1.2 * u, cy - 5 * u, cx + 1.2 * u, cy - 2.8 * u], fill=c)


def icon_chip(d, cx, cy, s, c):
    u = s / 10.0
    d.rectangle([cx - 3 * u, cy - 3 * u, cx + 3 * u, cy + 3 * u],
                outline=c, width=max(2, int(u)))
    d.rectangle([cx - 1.4 * u, cy - 1.4 * u, cx + 1.4 * u, cy + 1.4 * u],
                fill=c)
    for i in (-2, 0, 2):
        d.line([cx + i * u, cy - 4.6 * u, cx + i * u, cy - 3 * u], fill=c,
               width=max(1, int(u * 0.7)))
        d.line([cx + i * u, cy + 3 * u, cx + i * u, cy + 4.6 * u], fill=c,
               width=max(1, int(u * 0.7)))
        d.line([cx - 4.6 * u, cy + i * u, cx - 3 * u, cy + i * u], fill=c,
               width=max(1, int(u * 0.7)))
        d.line([cx + 3 * u, cy + i * u, cx + 4.6 * u, cy + i * u], fill=c,
               width=max(1, int(u * 0.7)))


def icon_rain(d, cx, cy, s, c):
    u = s / 10.0
    d.ellipse([cx - 4 * u, cy - 3.4 * u, cx - 0.4 * u, cy + 0.2 * u], fill=c)
    d.ellipse([cx - 1.6 * u, cy - 4.4 * u, cx + 2.4 * u, cy - 0.4 * u], fill=c)
    d.ellipse([cx + 0.8 * u, cy - 3.2 * u, cx + 4.2 * u, cy + 0.2 * u], fill=c)
    d.rectangle([cx - 3.4 * u, cy - 0.6 * u, cx + 3.6 * u, cy + 0.6 * u],
                fill=c)
    for dx in (-3, -1, 1, 3):
        d.line([cx + dx * u, cy + 2 * u, cx + (dx - 0.7) * u, cy + 4.4 * u],
               fill=c, width=max(1, int(u * 0.7)))


def icon_globe(d, cx, cy, s, c):
    u = s / 10.0
    d.ellipse([cx - 4.5 * u, cy - 4.5 * u, cx + 4.5 * u, cy + 4.5 * u],
              outline=c, width=max(2, int(u)))
    d.ellipse([cx - 1.8 * u, cy - 4.5 * u, cx + 1.8 * u, cy + 4.5 * u],
              outline=c, width=max(1, int(u * 0.6)))
    d.line([cx - 4.5 * u, cy, cx + 4.5 * u, cy], fill=c,
           width=max(1, int(u * 0.6)))
    d.arc([cx - 4.5 * u, cy - 2.2 * u, cx + 4.5 * u, cy + 2.2 * u], 200, 340,
          fill=c, width=max(1, int(u * 0.6)))
    d.arc([cx - 4.5 * u, cy - 2.2 * u, cx + 4.5 * u, cy + 2.2 * u], 20, 160,
          fill=c, width=max(1, int(u * 0.6)))


def icon_plane(d, cx, cy, s, c):
    u = s / 10.0
    d.polygon([(cx - 5 * u, cy + 1 * u), (cx + 4.5 * u, cy - 1.5 * u),
               (cx + 5 * u, cy - 0.5 * u), (cx - 1 * u, cy + 2.5 * u)],
              fill=c)
    d.polygon([(cx - 1.5 * u, cy - 4.5 * u), (cx + 0.5 * u, cy - 0.5 * u),
               (cx - 0.5 * u, cy + 0.5 * u)], fill=c)
    d.polygon([(cx - 2.5 * u, cy + 3.5 * u), (cx - 0.5 * u, cy + 1 * u),
               (cx - 1.5 * u, cy + 4.5 * u)], fill=c)


def icon_flag(d, cx, cy, s, c):
    u = s / 10.0
    d.line([cx - 3 * u, cy - 4.5 * u, cx - 3 * u, cy + 4.5 * u], fill=c,
           width=max(2, int(u)))
    d.polygon([(cx - 3 * u, cy - 4.5 * u), (cx + 4.5 * u, cy - 2.8 * u),
               (cx - 3 * u, cy - 1 * u)], fill=c)


def icon_coin(d, cx, cy, s, c):
    u = s / 10.0
    d.ellipse([cx - 4.5 * u, cy - 4.5 * u, cx + 4.5 * u, cy + 4.5 * u],
              outline=c, width=max(2, int(u)))
    d.ellipse([cx - 3.4 * u, cy - 3.4 * u, cx + 3.4 * u, cy + 3.4 * u],
              outline=c, width=max(1, int(u * 0.5)))
    d.text((cx - 1.5 * u, cy - 3.4 * u), "$", font=SANS_B(int(6.4 * u)),
           fill=c)


def icon_bars(d, cx, cy, s, c):
    u = s / 10.0
    for dx in (-3.6, -1.2, 1.2, 3.6):
        d.line([cx + dx * u, cy - 4.5 * u, cx + dx * u, cy + 4.5 * u],
               fill=c, width=max(2, int(u)))
    d.line([cx - 5 * u, cy - 4.5 * u, cx + 5 * u, cy - 4.5 * u], fill=c,
           width=max(2, int(u)))
    d.line([cx - 5 * u, cy + 4.5 * u, cx + 5 * u, cy + 4.5 * u], fill=c,
           width=max(2, int(u)))


def icon_scale(d, cx, cy, s, c):
    u = s / 10.0
    d.line([cx - 4.5 * u, cy - 2 * u, cx + 4.5 * u, cy - 2 * u], fill=c,
           width=max(2, int(u)))
    d.polygon([(cx, cy - 4.5 * u), (cx - 2.2 * u, cy - 1 * u),
               (cx + 2.2 * u, cy - 1 * u)], fill=c)
    d.line([cx, cy - 1 * u, cx, cy + 4.5 * u], fill=c,
           width=max(2, int(u)))
    d.rectangle([cx - 4 * u, cy + 4.5 * u, cx + 4 * u, cy + 5 * u], fill=c)


def icon_shield(d, cx, cy, s, c):
    u = s / 10.0
    d.polygon([(cx - 4 * u, cy - 4 * u), (cx + 4 * u, cy - 4 * u),
               (cx + 4 * u, cy + 0.5 * u), (cx, cy + 5 * u),
               (cx - 4 * u, cy + 0.5 * u)], outline=c,
              width=max(2, int(u)))
    d.line([cx - 1.8 * u, cy, cx, cy + 1.8 * u], fill=c,
           width=max(2, int(u)))
    d.line([cx, cy + 1.8 * u, cx + 2.2 * u, cy - 2.2 * u], fill=c,
           width=max(2, int(u)))


def icon_sun(d, cx, cy, s, c):
    u = s / 10.0
    d.ellipse([cx - 2.4 * u, cy - 2.4 * u, cx + 2.4 * u, cy + 2.4 * u],
              fill=c)
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 3.4 * u, 4.8 * u
        a = math.radians(ang)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy + r2 * math.sin(a)], fill=c,
               width=max(1, int(u * 0.7)))


def icon_flame(d, cx, cy, s, c):
    u = s / 10.0
    d.polygon([(cx, cy - 5 * u), (cx + 2.6 * u, cy - 1 * u),
               (cx + 4 * u, cy + 1.5 * u), (cx + 2 * u, cy + 4.5 * u),
               (cx - 2 * u, cy + 4.5 * u), (cx - 4 * u, cy + 1.5 * u),
               (cx - 2.6 * u, cy - 1 * u)], fill=c)
    d.ellipse([cx - 1.4 * u, cy + 0.6 * u, cx + 1.4 * u, cy + 3.4 * u],
              fill=PAPER)


def icon_trophy(d, cx, cy, s, c):
    u = s / 10.0
    d.polygon([(cx - 2.6 * u, cy - 4.5 * u), (cx + 2.6 * u, cy - 4.5 * u),
               (cx + 2 * u, cy + 0.5 * u), (cx - 2 * u, cy + 0.5 * u)],
              fill=c)
    d.arc([cx - 4.4 * u, cy - 4.2 * u, cx - 1.6 * u, cy - 0.6 * u], 90, 270,
          fill=c, width=max(1, int(u * 0.7)))
    d.arc([cx + 1.6 * u, cy - 4.2 * u, cx + 4.4 * u, cy - 0.6 * u], 270, 90,
          fill=c, width=max(1, int(u * 0.7)))
    d.line([cx, cy + 0.5 * u, cx, cy + 3 * u], fill=c, width=max(2, int(u)))
    d.rectangle([cx - 2.6 * u, cy + 3 * u, cx + 2.6 * u, cy + 4.5 * u],
                fill=c)


def icon_film(d, cx, cy, s, c):
    u = s / 10.0
    d.rectangle([cx - 4.5 * u, cy - 3.4 * u, cx + 4.5 * u, cy + 3.4 * u],
                outline=c, width=max(2, int(u)))
    for dx in (-3.4, 3.4):
        for dy in (-2, 0, 2):
            d.rectangle([cx + dx * u - 0.5 * u, cy + dy * u - 0.7 * u,
                         cx + dx * u + 0.5 * u, cy + dy * u + 0.7 * u],
                        fill=c)
    d.polygon([(cx - 1 * u, cy - 1.8 * u), (cx - 1 * u, cy + 1.8 * u),
               (cx + 2 * u, cy)], fill=c)


def icon_flask(d, cx, cy, s, c):
    u = s / 10.0
    d.rectangle([cx - 1.2 * u, cy - 4.5 * u, cx + 1.2 * u, cy - 1 * u],
                fill=c)
    d.polygon([(cx - 1.2 * u, cy - 1 * u), (cx + 1.2 * u, cy - 1 * u),
               (cx + 4 * u, cy + 4.5 * u), (cx - 4 * u, cy + 4.5 * u)],
              outline=c, width=max(2, int(u)))
    d.line([cx - 2.6 * u, cy + 2.2 * u, cx + 2.6 * u, cy + 2.2 * u], fill=c,
           width=max(1, int(u * 0.7)))


def icon_book(d, cx, cy, s, c):
    u = s / 10.0
    d.polygon([(cx - 4.5 * u, cy - 3.5 * u), (cx, cy - 2 * u),
               (cx + 4.5 * u, cy - 3.5 * u), (cx + 4.5 * u, cy + 3.5 * u),
               (cx, cy + 5 * u), (cx - 4.5 * u, cy + 3.5 * u)], outline=c,
              width=max(1, int(u * 0.7)))
    d.line([cx, cy - 2 * u, cx, cy + 5 * u], fill=c,
           width=max(1, int(u * 0.7)))


ICONS = {
    "crowd": icon_crowd, "justice": icon_justice, "chip": icon_chip,
    "rain": icon_rain, "globe": icon_globe, "plane": icon_plane,
    "flag": icon_flag, "coin": icon_coin, "bars": icon_bars,
    "scale": icon_scale, "shield": icon_shield, "sun": icon_sun,
    "flame": icon_flame, "trophy": icon_trophy, "film": icon_film,
    "flask": icon_flask, "book": icon_book,
}

# ---------------------------------------------------------------- stories
# (kicker, headline, caption, icon) — all first reported 5 December 2026.

TOP = [
    ("LEBANON",
     "Hezbollah 'Day of Rage' spreads across Lebanon",
     "PM calls off Qatar trip as protests enter a fifth day; Beirut roads blocked.",
     "crowd"),
    ("UNITED STATES",
     "First US military execution in 65 years set for today",
     "Firing squad due at 1 p.m. in Texas after the Supreme Court refused to stop it.",
     "justice"),
    ("TECH · TRADE",
     "Trump claims TSMC will invest $365bn in the US",
     "President puts the chipmaker's planned US spending at $365bn; no detail given.",
     "chip"),
]

TEN = [
    ("GREECE", "Chinese hacking group blamed for ministry cyberattacks",
     "Athens blames a known Beijing-linked group.", "chip"),
    ("DIPLOMACY", "Vance meets Gulf envoys to coordinate Iran outreach",
     "US vice-president talks with Qatari and Emirati officials.", "globe"),
    ("SYRIA", "Damascus 'will not pay' Assad-era debts to Russia, Iran",
     "Finance minister disowns old loans from the former ruler.", "coin"),
    ("CHINA", "China jails US researcher Min Zin",
     "American scholar jailed days before a leaders' summit.", "bars"),
    ("HONG KONG", "Joshua Wong appeals against 10-year sentence",
     "Pro-democracy activist challenges his jail term.", "scale"),
    ("GERMANY", "Berlin summons Russia's envoy over Kyiv embassy blast",
     "German mission in Kyiv was damaged in Russian strikes.", "flag"),
    ("FRANCE", "Macron: hire the young, don't blame AI",
     "President urges firms not to cut youth hiring over AI.", "crowd"),
    ("EUROPE", "EU prepares shield for ICC amid US sanctions",
     "Brussels plans steps to shield the court from the US.", "shield"),
    ("CLIMATE", "WMO: El Ni\u00f1o may run on into 2027",
     "Powerful event raises risks of heat, floods, drought.", "sun"),
    ("ENERGY", "Russian LNG exports up 12.4%",
     "Arctic project drives growth in gas shipments.", "flame"),
]

REGIONS = [
    ("SOUTH ASIA", "Hasina plans return to Bangladesh in early December."),
    ("SOUTH ASIA", "ADB approves $350m for schools in Bangladesh."),
    ("INDIA", "Amarinder Singh rejoins Congress ahead of Punjab polls."),
    ("INDIA", "Mamata apologises to Bengal voters, warns INDIA bloc."),
    ("INDIA", "Kashmir rain and snow end a long dry spell."),
    ("SPORT", "Mushtaq Ali final: Baroda face Andhra today."),
    ("SPORT", "Stubbs hits 136, best ODI score by a South African No. 6."),
    ("SPORT", "Suruchi Singh takes bronze at ISSF World Cup Final."),
    ("CULTURE", "Pattinson named the new James Bond."),
    ("CULTURE", "'Raakh' wins best drama at Asian Academy Creative Awards."),
    ("SCIENCE", "87 fossil skulls test six models of human evolution."),
    ("KOREA", "Lee Chang-dong's 'Possible Love' earns 3 Critics' Choice nods."),
]

NUMBERS = [
    ("$365bn", "TSMC US investment, as claimed by Trump"),
    ("$350m", "ADB package for Bangladesh schools"),
    ("2,700", "people still displaced by Nepal floods"),
    ("136", "Stubbs ODI runs, a South African No. 6 record"),
    ("65 yrs", "since the last US military execution"),
]

DATE_CHECK = ("NOT 5 DECEMBER, SO NOT IN THIS PAPER: Sarov blast (3\u20134 Dec) \u00b7 "
              "US jobs \u22126,000 (4 Dec) \u00b7 Nvidia \u22128% (4 Dec) \u00b7 "
              "Lagarde to WEF (4 Dec) \u00b7 Kim home from China (4 Dec) \u00b7 "
              "RBI +50bp (4 Dec) \u00b7 Chess Game 9 draw (4 Dec) \u00b7 "
              "Cheetah cubs born (4 Dec) \u00b7 Billie Holiday pardon (4 Dec)")

SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 UN News \u00b7 BBC \u00b7 Xinhua \u00b7 "
           "Jagran Josh \u00b7 NewKerala \u2014 5 Dec 2026 editions. "
           "Drawn by hand in Python. No photographs.")


# ---------------------------------------------------------------- layout

def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24  # side margin

    # ---- masthead
    title = "THE WORLD TODAY"
    tf = SERIF_B(54)
    tw = d.textlength(title, font=tf)
    d.text(((W - tw) / 2, 14), title, font=tf, fill=INK)
    d.line([mx, 82, W - mx, 82], fill=INK, width=2)
    d.line([mx, 86, W - mx, 86], fill=INK, width=1)
    date_f = SANS_B(21)
    d.text((mx, 94), "SATURDAY", font=date_f, fill=RED)
    dt = "5 DECEMBER 2026"
    d.text(((W - d.textlength(dt, font=date_f)) / 2, 94), dt, font=date_f,
           fill=INK)
    ed = "WORLD EDITION"
    d.text((W - mx - d.textlength(ed, font=date_f), 94), ed, font=date_f,
           fill=INK)
    tag = "Every story in this paper was first reported on Saturday 5 December 2026."
    tag_f = SANS(14)
    d.text(((W - d.textlength(tag, font=tag_f)) / 2, 124), tag, font=tag_f,
           fill=GREY)
    d.line([mx, 146, W - mx, 146], fill=INK, width=2)

    # ---- top three stories
    top_y, top_h = 156, 196
    col_w = (W - 2 * mx - 2 * 16) // 3
    for i, (kicker, head, cap, icon) in enumerate(TOP):
        x0 = mx + i * (col_w + 16)
        d.rectangle([x0, top_y, x0 + col_w, top_y + top_h], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        d.line([x0, top_y, x0 + col_w, top_y], fill=RED, width=4)
        px, py = x0 + 12, top_y + 10
        d.text((px, py), kicker, font=SANS_B(12), fill=RED)
        hf = SANS_B(18)
        lines = wrap(d, head, hf, col_w - 24)[:2]
        y = text_block(d, px, py + 20, lines, hf, INK, 22)
        # pictogram band
        iy = top_y + 96
        d.rectangle([x0 + 12, iy, x0 + col_w - 12, iy + 52], fill=PAPER,
                    outline=PANEL_LINE, width=1)
        ICONS[icon](d, x0 + col_w // 2, iy + 26, 46, BLUE)
        cf = SANS(12)
        clines = wrap(d, cap, cf, col_w - 24)[:3]
        text_block(d, px, iy + 58, clines, cf, INK, 15)

    # ---- the day in ten
    sec_y = 366
    d.text((mx, sec_y), "THE DAY IN TEN", font=SANS_B(15), fill=INK)
    d.line([mx + 150, sec_y + 9, W - mx, sec_y + 9], fill=INK, width=1)
    ten_y, row_h = 388, 72
    col2_w = (W - 2 * mx - 16) // 2
    for i, (kicker, head, cap, icon) in enumerate(TEN):
        col = i % 2
        row = i // 2
        x0 = mx + col * (col2_w + 16)
        y0 = ten_y + row * row_h
        d.rectangle([x0, y0, x0 + col2_w, y0 + row_h - 8], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        # number disc
        cx, cy = x0 + 24, y0 + (row_h - 8) // 2
        d.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=RED)
        num = str(i + 1)
        nf = SANS_B(14)
        d.text((cx - d.textlength(num, font=nf) / 2, cy - 9), num, font=nf,
               fill=(255, 255, 255))
        ICONS[icon](d, x0 + 66, cy, 34, BLUE)
        tx = x0 + 92
        tw = col2_w - 92 - 12
        # kicker on its own line, then headline (max 2 lines), then 1-line caption
        d.text((tx, y0 + 5), kicker, font=SANS_B(11), fill=RED)
        hf = SANS_B(14)
        hlines = wrap(d, head, hf, tw)[:2]
        y_cap = text_block(d, tx, y0 + 19, hlines, hf, INK, 15)
        cf = SANS(12)
        clines = wrap(d, cap, cf, tw)[:1]
        text_block(d, tx, y_cap, clines, cf, GREY, 14)

    # ---- regions + numbers
    reg_y = 754
    d.text((mx, reg_y), "AROUND THE REGIONS", font=SANS_B(15), fill=INK)
    d.line([mx + 200, reg_y + 9, 640, reg_y + 9], fill=INK, width=1)
    num_title = "BY THE NUMBERS"
    d.text((664, reg_y), num_title, font=SANS_B(15), fill=INK)
    d.line([664 + d.textlength(num_title, font=SANS_B(15)) + 8, reg_y + 9,
            W - mx, reg_y + 9], fill=INK, width=1)
    ly = reg_y + 26
    rf = SANS_B(11)
    lf = SANS(12)
    for region, line in REGIONS:
        label = region + " \u2014 "
        lw = d.textlength(label, font=rf)
        d.text((mx, ly), label, font=rf, fill=RED)
        d.text((mx + lw, ly), line, font=lf, fill=INK)
        ly += 13
    # numbers panel
    ny = reg_y + 26
    nf = SANS_B(15)
    vf = SANS(11)
    d.rectangle([664, ny - 4, W - mx, ny - 4 + len(NUMBERS) * 29],
                outline=PANEL_LINE, width=1)
    for i, (num, what) in enumerate(NUMBERS):
        yy = ny + i * 29
        d.text((672, yy), num, font=nf, fill=BLUE)
        nw = d.textlength(num, font=nf)
        vlines = wrap(d, what, vf, (W - mx - 8) - (672 + nw + 8))[:1]
        text_block(d, 672 + nw + 8, yy + 2, vlines, vf, INK, 13)
        if i < len(NUMBERS) - 1:
            d.line([672, yy + 22, W - mx - 8, yy + 22], fill=PANEL_LINE,
                   width=1)

    # ---- date-check strip + footer
    strip_y = 942
    d.rectangle([mx, strip_y, W - mx, strip_y + 38], outline=RED, width=2)
    sf = SANS_B(11)
    slines = wrap(d, "DATE-CHECK \u2014 " + DATE_CHECK, sf, W - 2 * mx - 16)
    text_block(d, mx + 8, strip_y + 5, slines[:2], sf, RED, 13)
    ff = SANS(11)
    d.text(((W - d.textlength(SOURCES, font=ff)) / 2, 990), SOURCES,
           font=ff, fill=GREY)
    return img


def main():
    img = draw_page()
    img.save(OUT, format="PNG", optimize=True)
    data = open(OUT, "rb").read()
    print("wrote", OUT, len(data), "bytes")
    print("sha256", hashlib.sha256(data).hexdigest())
    assert len(data) <= 1024 * 1024, "entry.png over 1 MiB"
    assert img.size == (1024, 1024), "wrong size"


if __name__ == "__main__":
    main()
