#!/usr/bin/env python3
"""Draw the news-image-20261204 front page: one image summing up the world
news of Friday 4 December 2026. 31 verified stories, 7 regions.

Renders a 1024x1024 newspaper front page with PIL only, no network, no
external images. Run: python3 draw.py  (writes entry.png next to this file)
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 227)      # warm newsprint
INK = (22, 21, 18)
RED = (143, 29, 29)
BAND = (34, 48, 62)          # region header band
BAND_TEXT = (247, 242, 227)
MUTED = (90, 84, 72)
RULE = (120, 110, 90)
BOX_BG = (255, 253, 245)
GOLD = (146, 110, 20)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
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


def draw_center(draw, y, text, fnt, fill=INK):
    x = (W - draw.textlength(text, font=fnt)) / 2
    draw.text((x, y), text, font=fnt, fill=fill)
    return y + fnt.size + 4


# ---- content: 31 stories verified for 4 Dec 2026 (see NEWS.md) ----
COLUMNS = [
    [("NORTH AMERICA", "4 stories", [
        "US jobs report due today; ~90,000 hires expected",
        "US, Japan finance chiefs hold video call on the yen",
        "Family of Nolan Wells, 18, urges Congress to probe death",
        "Google Ads to pull images by default from Dec 4",
    ]),
     ("EUROPE", "4 stories", [
        "UK asylum rules could cost taxpayers nearly \u00a31bn",
        "German EV sales: pure electrics pass hybrids in Nov.",
        "Torino FC marks 120 years with Italy\u2013S. America video",
        "Germany plans 7-day guarantee for specialist visits",
    ]),
     ("MIDDLE EAST", "1 story", [
        "Eisenkot bloc meets; no new Israeli govt yet, deadline Sun.",
    ]),
     ("ASIA", "11 stories", [
        "India, Bangladesh open 6th Joint Boundary Conference",
        "India, Malaysia hold first export-controls review",
        "Indian Navy guards shipping in W. Arabian Sea",
        "India\u2013US trade talks go on; envoy meets US lawmakers",
        "CAT 2026 answer key released by IIM Indore",
        "Report: China-linked hackers stole KMT chief's notes",
        "HK man jailed 4\u00bd years in Taiwan for beating Yaita Akio",
        "Hualien court to re-verify ballots in magistrate race",
        "Taipei indicts 10 in fundraising case tied to KMT aide",
        "S. Korea fines 15 foreign airlines over hidden fares",
        "Seoul court hears detention case in Samsung tech theft",
    ])],
    [("AFRICA", "2 stories", [
        "Morocco jails 3 men for 48 years over Melilla crossing",
        "Pareto buys R14.3bn of Liberty malls, incl. Sandton City",
    ]),
     ("LATIN AMERICA", "1 story", [
        "Mercosur summit: Lula meets Milei; Milei takes the chair",
    ]),
     ("OCEANIA", "8 stories", [
        "Vanuatu seeks study of deep-sea mining risk to tuna",
        "Vanuatu to lead global deep-sea science assessment",
        "Japan FM to meet Pacific Islands Forum ministers",
        "Tuna body reviews curbs on drifting fish aggregators",
        "Warming seas are redrawing Pacific fisheries map",
        "Toa Samoa leapfrog England to No. 3 in rugby league",
        "Fiji Bulikula players to get $5,000 World Cup reward",
        "Bougainville rejects 15-year self-government proposal",
    ])],
]

HEADLINERS = [
    ("JOBS REPORT DUE", "US November payrolls out today; ~90,000 expected"),
    ("LULA MEETS MILEI", "Mercosur summit in Montevideo; Milei takes chair"),
    ("EISENKOT WAITS", "No new Israeli government yet; deadline Sunday"),
]

NUMBERS = [
    ("~90,000", "US jobs expected in November"),
    ("48", "years in Morocco Melilla sentences"),
    ("4\u00bd", "years for HK man jailed in Taiwan"),
    ("15", "foreign airlines fined in S. Korea"),
    ("120", "years of Torino FC"),
    ("R14.3bn", "Pareto's Liberty malls deal"),
]

TITLE = "Friday 4 December 2026: 31 stories, 7 regions"


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 28  # side margin

    # ---------- masthead ----------
    y = 22
    y = draw_center(d, y, "THE WORLD IN ONE PAGE", font(SERIF, 21), MUTED)
    y += 2
    y = draw_center(d, y, "FRIDAY 4 DECEMBER 2026", font(SERIF, 42))
    y += 1
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 8
    y = draw_center(d, y, "31 STORIES  \u00b7  7 REGIONS", font(SANS_B, 23), RED)
    y += 4

    # ---------- headliner strip: three boxes ----------
    gap = 12
    bw = (W - 2 * mx - 2 * gap) // 3
    bh = 88
    top = y
    for i, (big, small) in enumerate(HEADLINERS):
        x0 = mx + i * (bw + gap)
        x1 = x0 + bw
        d.rectangle([x0, top, x1, top + bh], fill=BOX_BG, outline=RULE, width=1)
        d.rectangle([x0, top, x1, top + 4], fill=RED)
        f_big = font(SANS_B, 21)
        f_small = font(SANS, 15)
        tw = d.textlength(big, font=f_big)
        d.text(((x0 + x1 - tw) / 2, top + 12), big, font=f_big, fill=RED)
        for j, ln in enumerate(wrap(d, small, f_small, bw - 20)):
            d.text((x0 + 10, top + 44 + j * 19), ln, font=f_small, fill=INK)
    y = top + bh + 12
    d.line([(mx, y), (W - mx, y)], fill=RULE, width=2)
    y += 10

    # ---------- body: two columns ----------
    col_w = (W - 2 * mx - 24) // 2
    f_head = font(SANS_B, 16)
    f_story = font(SANS, 14)
    line_h = 21
    head_h = 26
    body_top = y
    col_ys = []
    for ci, sections in enumerate(COLUMNS):
        x0 = mx + ci * (col_w + 24)
        cy = body_top
        for name, count, stories in sections:
            # region header band
            d.rectangle([x0, cy, x0 + col_w, cy + head_h], fill=BAND)
            d.text((x0 + 10, cy + 5), name, font=f_head, fill=BAND_TEXT)
            cw = d.textlength(count, font=font(SANS, 13))
            d.text((x0 + col_w - cw - 10, cy + 7), count,
                   font=font(SANS, 13), fill=(200, 205, 210))
            cy += head_h + 6
            for s in stories:
                lines = wrap(d, s, f_story, col_w - 18)
                d.text((x0 + 2, cy), "\u25aa", font=f_story, fill=RED)
                for ln in lines:
                    d.text((x0 + 18, cy), ln, font=f_story, fill=INK)
                    cy += line_h
                cy += 3
            cy += 8
        col_ys.append(cy)

    # ---------- by the numbers box (fills right column) ----------
    x0 = mx + col_w + 24
    ny = col_ys[1] + 4
    d.rectangle([x0, ny, x0 + col_w, ny + 6], fill=GOLD)
    d.text((x0 + 2, ny + 12), "BY THE NUMBERS", font=font(SANS_B, 17), fill=INK)
    ny += 40
    f_num = font(SANS_B, 17)
    f_lab = font(SANS, 14)
    for num, lab in NUMBERS:
        d.text((x0 + 2, ny), num, font=f_num, fill=RED)
        nw = d.textlength(num, font=f_num)
        d.text((x0 + 12 + nw, ny + 2), lab, font=f_lab, fill=INK)
        ny += 24
    bottom = max(col_ys[0], ny + 6)

    # ---------- the day in one line (full-width strip) ----------
    sy = bottom + 8
    d.rectangle([mx, sy, W - mx, sy + 56], fill=BOX_BG, outline=RULE, width=1)
    d.rectangle([mx, sy, W - mx, sy + 4], fill=RED)
    f_sum = font(SERIF, 15)
    summary = ("The day in one line: America's jobs report lands as Lula and "
               "Milei share a room in Montevideo, Eisenkot's coalition talks "
               "run to the wire, and Vanuatu takes the deep-sea fight to the "
               "world.")
    slines = wrap(d, summary, f_sum, W - 2 * mx - 36)
    for j, ln in enumerate(slines):
        tw = d.textlength(ln, font=f_sum)
        d.text(((W - tw) / 2, sy + 10 + j * 20), ln, font=f_sum, fill=INK)
    bottom = sy + 56

    # ---------- footer ----------
    fy = bottom + 12
    d.line([(mx, fy), (W - mx, fy)], fill=RULE, width=1)
    fy += 8
    f_foot = font(SANS, 13)
    foot = ("All 31 stories happened on, or were first reported on, "
            "4 December 2026.  make.fun \u00b7 news-image-20261204")
    draw_center(d, fy, foot, f_foot, MUTED)

    assert bottom + 40 <= H, f"layout overflow: bottom={bottom}"
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}  {W}x{H}  {os.path.getsize(out)} bytes")


if __name__ == "__main__":
    main()
