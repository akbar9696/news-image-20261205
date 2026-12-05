#!/usr/bin/env python3
"""Generate the front page of THE WORLD TODAY for Saturday 5 December 2026.

Deterministic: no network, no clock, no randomness. Two runs write
byte-identical PNGs. Output: entry.png, 1024x1024, under 1 MiB.

Every story below was first reported on 5 December 2026 (verified against
at least two sources each). Stories first reported on 4 December or earlier
are listed in the DATE-CHECK strip instead of being used as headlines.
Scheduled events happening on 5 December (a launch, a final) count when
covered on the day. Each story carries its source and a certainty tag:
OFFICIAL = an authority's own word, REPORTED = carried by named outlets,
CLAIM = one side's word, unverified.
"""

import hashlib
import math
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


def icon_rocket(d, cx, cy, s, c):
    """A small launch vehicle, nose up, flame below."""
    u = s / 10.0
    d.polygon([(cx - 1.7 * u, cy - 2.6 * u), (cx + 1.7 * u, cy - 2.6 * u),
               (cx, cy - 5 * u)], fill=c)
    d.rectangle([cx - 1.7 * u, cy - 2.6 * u, cx + 1.7 * u, cy + 2.2 * u],
                fill=c)
    d.polygon([(cx - 1.7 * u, cy + 0.4 * u), (cx - 3.6 * u, cy + 2.8 * u),
               (cx - 1.7 * u, cy + 2.2 * u)], fill=c)
    d.polygon([(cx + 1.7 * u, cy + 0.4 * u), (cx + 3.6 * u, cy + 2.8 * u),
               (cx + 1.7 * u, cy + 2.2 * u)], fill=c)
    d.ellipse([cx - 0.9 * u, cy - 1.6 * u, cx + 0.9 * u, cy + 0.2 * u],
              fill=PAPER)
    d.polygon([(cx - 0.9 * u, cy + 2.2 * u), (cx + 0.9 * u, cy + 2.2 * u),
               (cx, cy + 5 * u)], fill=c)


def icon_missile(d, cx, cy, s, c):
    """A missile climbing, met by an intercept burst at upper right."""
    u = s / 10.0
    bx, by = cx + 2.6 * u, cy - 2.6 * u
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        d.line([bx + 1.0 * u * math.cos(a), by + 1.0 * u * math.sin(a),
                bx + 2.4 * u * math.cos(a), by + 2.4 * u * math.sin(a)],
               fill=c, width=max(1, int(u * 0.7)))
    d.ellipse([bx - 0.7 * u, by - 0.7 * u, bx + 0.7 * u, by + 0.7 * u],
              fill=c)
    mx = cx - 1.6 * u
    d.polygon([(mx - 1.1 * u, cy - 0.6 * u), (mx + 1.1 * u, cy - 0.6 * u),
               (mx, cy - 3.4 * u)], fill=c)
    d.rectangle([mx - 1.1 * u, cy - 0.6 * u, mx + 1.1 * u, cy + 3.2 * u],
                fill=c)
    d.polygon([(mx - 1.1 * u, cy + 1.6 * u), (mx - 2.6 * u, cy + 4.2 * u),
               (mx - 1.1 * u, cy + 3.2 * u)], fill=c)
    d.polygon([(mx + 1.1 * u, cy + 1.6 * u), (mx + 2.6 * u, cy + 4.2 * u),
               (mx + 1.1 * u, cy + 3.2 * u)], fill=c)


ICONS = {
    "crowd": icon_crowd, "justice": icon_justice, "chip": icon_chip,
    "rain": icon_rain, "globe": icon_globe, "plane": icon_plane,
    "flag": icon_flag, "coin": icon_coin, "bars": icon_bars,
    "scale": icon_scale, "shield": icon_shield, "sun": icon_sun,
    "flame": icon_flame, "trophy": icon_trophy, "film": icon_film,
    "flask": icon_flask, "book": icon_book, "rocket": icon_rocket,
    "missile": icon_missile,
}

# ---------------------------------------------------------------- stories
# TOP / TEN: (kicker, headline, why-it-matters, "SOURCE · CERTAINTY", icon)
# REGIONS: (label, one-line story, source)
# All first reported 5 December 2026.

TOP = [
    ("LEBANON",
     "Hezbollah 'Day of Rage' spreads across Lebanon",
     "Fifth day of protests; the PM calls off Qatar trip, roads blocked.",
     "REUTERS \u00b7 REPORTED",
     "crowd"),
    ("UNITED STATES",
     "First US military execution in 65 years set for today",
     "A firing squad at 1 p.m. in Texas ends a 65-year pause.",
     "AP \u00b7 OFFICIAL",
     "justice"),
    ("TECH \u00b7 TRADE",
     "Trump claims TSMC will invest $365bn in the US",
     "The $365bn is the President's claim; the firm gave no detail.",
     "REUTERS \u00b7 CLAIM",
     "chip"),
    ("MIDDLE EAST",
     "Saudi intercepts Houthi missile aimed at Riyadh",
     "Air defences stopped a ballistic missile; no casualties reported.",
     "REUTERS \u00b7 OFFICIAL",
     "missile"),
]

TEN = [
    ("GREECE", "Chinese hacking group blamed for ministry cyberattacks",
     "Blaming Beijing raises the stakes for EU\u2013China ties.",
     "Reuters \u00b7 REPORTED", "chip"),
    ("DIPLOMACY", "Vance meets Gulf envoys to coordinate Iran outreach",
     "Washington lines up Gulf backing before any Iran talks.",
     "AP \u00b7 REPORTED", "globe"),
    ("SYRIA", "Damascus 'will not pay' Assad-era debts to Russia, Iran",
     "A clean break with the old regime's creditors.",
     "Reuters \u00b7 REPORTED", "coin"),
    ("CHINA", "China jails US researcher Min Zin",
     "A detention days before a leaders' summit sends a signal.",
     "AP \u00b7 REPORTED", "bars"),
    ("HONG KONG", "Joshua Wong appeals against 10-year sentence",
     "The appeal keeps Hong Kong's crackdown in the courts.",
     "BBC \u00b7 REPORTED", "scale"),
    ("GERMANY", "Berlin summons Russia's envoy over Kyiv embassy blast",
     "A damaged embassy turns a strike into a diplomatic row.",
     "Reuters \u00b7 OFFICIAL", "flag"),
    ("SPACE", "SpaceX spy satellite launch due tonight",
     "A classified US satellite rides a Falcon 9 at 19:48 UTC.",
     "Reuters \u00b7 OFFICIAL", "rocket"),
    ("EUROPE", "EU prepares shield for ICC amid US sanctions",
     "Brussels moves to protect the court from Washington.",
     "Reuters \u00b7 REPORTED", "shield"),
    ("CLIMATE", "WMO: El Ni\u00f1o may run on into 2027",
     "More heat, floods and drought to plan for.",
     "UN News \u00b7 OFFICIAL", "sun"),
    ("SPORT", "Last SEC title game ever: Georgia v Texas",
     "Title games end as the playoff expands to 24 teams.",
     "NBC Sports \u00b7 OFFICIAL", "trophy"),
]

REGIONS = [
    ("SOUTH ASIA", "Hasina plans return to Bangladesh in early December.",
     "Reuters"),
    ("SOUTH ASIA", "ADB approves $350m for schools in Bangladesh.",
     "Reuters"),
    ("SOUTH ASIA", "Nepal: 2,700 still displaced 3 months after floods.",
     "AP"),
    ("INDIA", "Amarinder Singh rejoins Congress ahead of Punjab polls.",
     "Jagran Josh"),
    ("INDIA", "Mamata apologises to Bengal voters, warns INDIA bloc.",
     "Jagran Josh"),
    ("INDIA", "Kashmir rain and snow end a long dry spell.",
     "Jagran Josh"),
    ("INDIA", "SpiceJet asks to pause flights 5\u201310 December.",
     "Reuters"),
    ("INDIA", "Forex reserves $699.39bn, up $13.16bn on the year.",
     "Reuters"),
    ("INDIA", "Gagan Narang takes over as Olympic Association chief.",
     "NewKerala"),
    ("SPORT", "Mushtaq Ali final: Baroda face Andhra today.",
     "Jagran Josh"),
    ("SPORT", "Stubbs 136, best ODI score by a South African No. 6.",
     "Reuters"),
    ("SPORT", "Suruchi Singh takes bronze at ISSF World Cup Final.",
     "NewKerala"),
    ("CULTURE", "Pattinson named the new James Bond.", "BBC"),
    ("CULTURE", "'Raakh' wins best drama at Asian Academy Creative Awards.",
     "AP"),
    ("SCIENCE", "87 fossil skulls test six models of human evolution.",
     "AP"),
    ("KOREA", "Lee Chang-dong's 'Possible Love' earns 3 Critics' Choice nods.",
     "AP"),
    ("MIGRATION", "Kurds in Turkey face deportation to Iran.", "Reuters"),
    ("TECH", "CBS: Nvidia partner VSTECS linked to Chinese state, military.",
     "BBC"),
    ("FRANCE", "Macron: hire the young, don't blame AI.", "AP"),
    ("ENERGY", "Russian LNG exports up 12.4%.", "Reuters"),
    ("GAMES", "Fortnite's Avengers: Doomsday season launches today.",
     "Beebom"),
]

NUMBERS_LABEL = "BY THE NUMBERS \u2014 "
NUMBERS = ("$365bn TSMC claim \u00b7 $350m ADB schools \u00b7 "
           "2,700 Nepal displaced \u00b7 136 Stubbs runs \u00b7 "
           "65 yrs since last execution")

DATE_CHECK = ("DATE-CHECK \u2014 FIRST REPORTED 4 DECEMBER, SO NOT IN THIS "
              "PAPER: Sarov blast (3 Dec) \u00b7 US jobs \u22126,000 \u00b7 "
              "Nvidia \u22128% \u00b7 Lagarde to WEF \u00b7 Kim home from "
              "China \u00b7 RBI +50bp \u00b7 Chess Game 9 draw \u00b7 "
              "Cheetah cubs born \u00b7 Billie Holiday pardon \u00b7 "
              "Bitcoin below $50,000 \u00b7 Daiso leak 266,080 \u00b7 "
              "Woolworths 14m records \u00b7 Fujitsu 10x AI \u00b7 "
              "Japan $439bn defence plan \u00b7 NY measles 2nd child death "
              "\u00b7 India Biennale opens \u00b7 Cuba leaflets flight "
              "\u00b7 Mercosur rift \u00b7 Papua 62 killed \u00b7 "
              "Icahn below $1bn")

SOURCES = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 NBC Sports \u00b7 "
           "Xinhua \u00b7 Jagran Josh \u00b7 NewKerala \u00b7 Beebom "
           "\u2014 5 Dec 2026. OFFICIAL = authority's word \u00b7 "
           "REPORTED = named outlets \u00b7 CLAIM = one side's word.")


# ---------------------------------------------------------------- layout

def draw_page():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24  # side margin

    # ---- masthead: the day itself is the headline, as on the winning
    # ---- 29 November front page
    name = "THE WORLD TODAY"
    nf = SERIF_B(30)
    d.text(((W - d.textlength(name, font=nf)) / 2, 8), name, font=nf,
           fill=INK)
    day = "Saturday 5 December 2026"
    df = SERIF_B(44)
    d.text(((W - d.textlength(day, font=df)) / 2, 44), day, font=df,
           fill=INK)
    d.line([mx, 98, W - mx, 98], fill=INK, width=2)
    d.line([mx, 102, W - mx, 102], fill=INK, width=1)
    tag = "Every story in this paper was first reported on Saturday 5 December 2026."
    tag_f = SANS(14)
    d.text(((W - d.textlength(tag, font=tag_f)) / 2, 110), tag, font=tag_f,
           fill=GREY)
    count = "35 STORIES \u00b7 6 REGIONS \u00b7 15 FIELDS"
    cf = SANS_B(12)
    d.text(((W - d.textlength(count, font=cf)) / 2, 128), count, font=cf,
           fill=RED)
    d.line([mx, 146, W - mx, 146], fill=INK, width=2)

    # ---- top four stories
    top_y, top_h = 156, 192
    col_w = (W - 2 * mx - 3 * 12) // 4
    for i, (kicker, head, why, src, icon) in enumerate(TOP):
        x0 = mx + i * (col_w + 12)
        d.rectangle([x0, top_y, x0 + col_w, top_y + top_h], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        d.line([x0, top_y, x0 + col_w, top_y], fill=RED, width=4)
        px, py = x0 + 12, top_y + 10
        d.text((px, py), kicker, font=SANS_B(12), fill=RED)
        hf = SANS_B(17)
        lines = wrap(d, head, hf, col_w - 24)[:3]
        text_block(d, px, py + 20, lines, hf, INK, 20)
        # pictogram band
        iy = top_y + 96
        d.rectangle([x0 + 12, iy, x0 + col_w - 12, iy + 44], fill=PAPER,
                    outline=PANEL_LINE, width=1)
        ICONS[icon](d, x0 + col_w // 2, iy + 22, 40, BLUE)
        wf = SANS(11)
        wlines = wrap(d, why, wf, col_w - 24)[:2]
        text_block(d, px, iy + 50, wlines, wf, INK, 14)
        sf = SANS_B(10)
        d.text((px, top_y + 178), src, font=sf, fill=GREY)

    # ---- the day in ten
    sec_y = 360
    d.text((mx, sec_y), "THE DAY IN TEN", font=SANS_B(15), fill=INK)
    d.line([mx + 150, sec_y + 9, W - mx, sec_y + 9], fill=INK, width=1)
    ten_y, row_h = 382, 68
    col2_w = (W - 2 * mx - 16) // 2
    for i, (kicker, head, why, src, icon) in enumerate(TEN):
        col = i % 2
        row = i // 2
        x0 = mx + col * (col2_w + 16)
        y0 = ten_y + row * row_h
        d.rectangle([x0, y0, x0 + col2_w, y0 + row_h - 8], fill=PANEL,
                    outline=PANEL_LINE, width=1)
        # number disc
        cx, cy = x0 + 24, y0 + 30
        d.ellipse([cx - 13, cy - 13, cx + 13, cy + 13], fill=RED)
        num = str(i + 1)
        nf = SANS_B(14)
        d.text((cx - d.textlength(num, font=nf) / 2, cy - 9), num, font=nf,
               fill=(255, 255, 255))
        ICONS[icon](d, x0 + 62, cy, 30, BLUE)
        tx = x0 + 84
        tw = col2_w - 84 - 12
        # kicker left, source + certainty right, on one line
        d.text((tx, y0 + 3), kicker, font=SANS_B(11), fill=RED)
        sf = SANS(10)
        d.text((x0 + col2_w - 12 - d.textlength(src, font=sf), y0 + 4),
               src, font=sf, fill=GREY)
        hf = SANS_B(14)
        hlines = wrap(d, head, hf, tw)[:2]
        text_block(d, tx, y0 + 15, hlines, hf, INK, 15)
        wf = SANS(11)
        wlines = wrap(d, why, wf, tw)[:1]
        text_block(d, tx, y0 + 46, wlines, wf, GREY, 13)

    # ---- regions (two columns) + numbers strip
    reg_y = 734
    d.text((mx, reg_y), "AROUND THE REGIONS", font=SANS_B(15), fill=INK)
    d.line([mx + 200, reg_y + 9, W - mx, reg_y + 9], fill=INK, width=1)
    rf = SANS_B(10)
    lf = SANS(11)
    col_w = 480
    for i, (region, line, src) in enumerate(REGIONS):
        col = i // 11
        row = i % 11
        x0 = mx + col * (col_w + 16)
        ly = reg_y + 26 + row * 13
        label = region + " \u2014 "
        lw = d.textlength(label, font=rf)
        d.text((x0, ly), label, font=rf, fill=RED)
        d.text((x0 + lw, ly), line + " \u00b7 " + src, font=lf, fill=INK)
    # numbers strip: one line under the regions
    nf2 = SANS_B(12)
    lw = d.textlength(NUMBERS_LABEL, font=nf2)
    d.text((mx, 910), NUMBERS_LABEL, font=nf2, fill=RED)
    d.text((mx + lw, 910), NUMBERS, font=SANS(12), fill=INK)

    # ---- date-check strip + footer
    strip_y = 930
    d.rectangle([mx, strip_y, W - mx, strip_y + 62], outline=RED, width=2)
    sf = SANS_B(11)
    slines = wrap(d, DATE_CHECK, sf, W - 2 * mx - 16)
    text_block(d, mx + 8, strip_y + 5, slines[:4], sf, RED, 13)
    ff = SANS(10)
    d.text(((W - d.textlength(SOURCES, font=ff)) / 2, 1000), SOURCES,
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
