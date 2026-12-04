#!/usr/bin/env python3
"""Build-time generator for news-image-20261204.

Draws a 1024x1024 newspaper front page with Pillow: masthead,
headline block, two regional columns holding all 31 numbered
headlines, an at-a-glance box and a footer. Writes entry.png
next to this file. Not used at runtime.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 28
COL_GAP = 22
BG = (250, 247, 240)
INK = (18, 18, 18)
ACCENT = (165, 28, 28)
RULE = (18, 18, 18)
GREY = (92, 88, 80)
BOX_BG = (238, 232, 218)

FONT_REG = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
FONT_FALLBACK = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_FALLBACK_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    candidates = [FONT_BOLD, FONT_FALLBACK_BOLD] if bold else [FONT_REG, FONT_FALLBACK]
    for path in candidates:
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# (region, [(number, headline), ...]) in reading order.
LEFT_REGIONS = [
    ("NORTH AMERICA", [
        (1, "US jobs report due 8:30am ET: +86k-92k expected, jobless 4.1%, Fed hike eyed Dec 9"),
        (2, "Bessent-Katayama video call on the yen; markets watch for joint intervention signal"),
        (3, "Nolan Wells, 18: family urges Congress probe after grand jury declines charges"),
        (4, "Google Ads: Performance Max now pulls landing-page images by default from today"),
    ]),
    ("EUROPE", [
        (5, "UK Refugee Council: new asylum rules could cost taxpayers nearly \u00a31bn over 10 years"),
        (6, "Germany Nov autos: pure EVs overtake hybrids, petrol registrations fall - KBA"),
        (7, "Torino FC at 120: anniversary film links Italy and South America with Genoa museum"),
        (8, "Germany: health minister plans specialist appointments guaranteed within 7 days"),
    ]),
    ("MIDDLE EAST", [
        (9, "Eisenkot camp meets in Tel Aviv, no coalition announced; UTJ draft talks fail, mandate ends Sun Dec 6"),
    ]),
    ("ASIA", [
        (10, "India-Bangladesh hold 6th joint border conference in New Delhi"),
        (11, "India-Malaysia hold first export-control peer review in New Delhi, UN backing"),
        (12, "Indian Navy deploys warships to escort merchants in western Arabian Sea - Op Urja Suraksha"),
        (13, "India-US trade talks continue in New Delhi; Ambassador Kwatra meets US lawmakers"),
        (14, "CAT 2026 provisional answer key and response sheets out from IIM Indore"),
        (15, "Apiiro: China-linked hackers stole KMT chair speech 5 days before April Xi meeting; intrusions persist"),
        (16, "Hong Kong man jailed 4.5 years in Taichung for July attack on Yaita Akio; HK$100k backing alleged"),
        (17, "Hualien court to recount votes after losing county candidate alleges counting violations"),
        (18, "Taipei indicts 10, incl. ex-aide to KMT lawmaker Hsu Chiao-hsin, over NT$140m+ illegal fundraising"),
        (19, "South Korea penalises 15 foreign airlines for not disclosing full ticket prices"),
        (20, "Seoul court: detention hearing for lawyer accused of stealing SEMES chip tech from Samsung unit"),
    ]),
]

RIGHT_REGIONS = [
    ("AFRICA", [
        (21, "Morocco: Nador court jails 3 for a combined 48 years over Melilla mass border crossing"),
        (22, "Pareto buys Liberty property arm for R14.3bn, incl. Sandton City and Nelson Mandela Square"),
    ]),
    ("LATIN AMERICA", [
        (23, "69th MERCOSUR summit, Montevideo: Lula and Milei share stage first time after rift; Milei takes rotating chair Fri"),
    ]),
    ("OCEANIA", [
        (24, "Vanuatu seeks scientific assessment of deep-sea mining risks to Pacific tuna fisheries"),
        (25, "After UN bid stalls, Vanuatu to lead global deep-sea science assessment"),
        (26, "Japan foreign minister meets Pacific Islands Forum ministers in Suva on Friday"),
        (27, "Western & Central Pacific fisheries body weighs tighter controls on drifting FADs"),
        (28, "Tuna commission hears climate change is redrawing the Pacific fisheries map"),
        (29, "Toa Samoa pass England to world No.3 in rugby league; Fiji Bulikula climb from 12th"),
        (30, "Fiji Bulikula players to receive $5,000 World Cup bonuses"),
        (31, "Bougainville rejects 15-year autonomy offer, calls final position non-negotiable"),
    ]),
]

GLANCE_LINES = [
    "86k-92k  expected US November payroll gain",
    "4.1%  US unemployment rate, seen unchanged",
    "Dec 9  Fed meeting - markets expect a hike",
    "Dec 6  Eisenkot coalition mandate expires",
    "R14.3bn  Pareto deal for Liberty property arm",
    "48 yrs  combined Melilla sentences in Nador",
    "NT$140m+  Taipei fundraising case, 10 indicted",
    "No.3  Toa Samoa's new world rugby league rank",
]


def draw_column(draw, regions, x, y, width, item_font, head_font, lh=15):
    """Draw regions in one column; return y after the last item."""
    num_font = font(12, bold=True)
    for region, items in regions:
        # Region header: accent bar + name
        draw.rectangle([x, y + 1, x + 5, y + 17], fill=ACCENT)
        draw.text((x + 11, y), region, font=head_font, fill=ACCENT)
        y += 23
        draw.line([x, y - 3, x + width, y - 3], fill=GREY, width=1)
        for number, headline in items:
            prefix = f"{number}."
            prefix_w = draw.textlength(prefix + " ", font=num_font)
            body_lines = wrap(draw, headline, item_font, width - prefix_w)
            draw.text((x, y), prefix, font=num_font, fill=ACCENT)
            for i, line in enumerate(body_lines):
                draw.text((x + prefix_w, y + i * lh), line, font=item_font, fill=INK)
            y += len(body_lines) * lh + 3
        y += 6
    return y


def measure_column(draw, regions, width, item_font, lh=15):
    total = 0
    for _region, items in regions:
        total += 23 + 6
        for number, headline in items:
            prefix_w = draw.textlength(f"{number}. ", font=font(12, bold=True))
            total += len(wrap(draw, headline, item_font, width - prefix_w)) * lh + 3
    return total


def build():
    img = Image.new("RGB", (W, H), BG)
    draw = ImageDraw.Draw(img)
    inner_w = W - 2 * MARGIN

    # --- Top thin bar ---
    draw.rectangle([0, 0, W, 30], fill=INK)
    bar_font = font(14, bold=True)
    draw.text((MARGIN, 7), "THE WORLD IN ONE PAGE", font=bar_font, fill=(250, 247, 240))
    right = "31 STORIES  \u00b7  7 REGIONS  \u00b7  ONE PAGE"
    rw = draw.textlength(right, font=bar_font)
    draw.text((W - MARGIN - rw, 7), right, font=bar_font, fill=(250, 247, 240))

    y = 40
    # --- Masthead ---
    mast = font(46, bold=True)
    title = "FRIDAY 4 DECEMBER 2026"
    tw = draw.textlength(title, font=mast)
    draw.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 56
    sub_font = font(15)
    sub = "31 stories, 7 regions - the day's world news on a single front page"
    sw = draw.textlength(sub, font=sub_font)
    draw.text(((W - sw) / 2, y), sub, font=sub_font, fill=GREY)
    y += 26
    draw.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=3)
    y += 8

    # --- Headline block ---
    head_font = font(25, bold=True)
    headlines = [
        "US jobs report due today",
        "Lula meets Milei in Montevideo",
        "Eisenkot's coalition still unsigned",
    ]
    for i, hl in enumerate(headlines):
        draw.text((MARGIN, y), hl, font=head_font, fill=INK if i != 1 else ACCENT)
        y += 31
    draw.line([MARGIN, y + 1, W - MARGIN, y + 1], fill=RULE, width=1)
    y += 11

    body_top = y
    body_bottom = H - 36  # footer sits below this
    col_w = (inner_w - COL_GAP) // 2
    left_x = MARGIN
    right_x = MARGIN + col_w + COL_GAP

    # Auto-fit: shrink item type until the taller (left) column fits.
    item_size, lh = 13, 16
    while item_size > 10:
        cand = font(item_size)
        if body_top + measure_column(draw, LEFT_REGIONS, col_w, cand, lh) <= body_bottom:
            break
        item_size -= 1
        lh -= 1
    item_font = font(item_size)
    region_font = font(14, bold=True)
    print(f"item_size={item_size} lh={lh} left_h={measure_column(draw, LEFT_REGIONS, col_w, item_font, lh)}")

    # Vertical rule between the two columns (newspaper column divider).
    mid_x = MARGIN + col_w + COL_GAP // 2
    draw.line([mid_x, body_top, mid_x, body_bottom - 6], fill=(198, 192, 178), width=1)

    left_end = draw_column(draw, LEFT_REGIONS, left_x, body_top, col_w, item_font, region_font, lh)
    right_end = draw_column(draw, RIGHT_REGIONS, right_x, body_top, col_w, item_font, region_font, lh)

    # --- At-a-glance box fills the shorter right column ---
    box_top = right_end + 4
    if box_top + 120 < body_bottom:
        draw.rectangle([right_x, box_top, right_x + col_w, body_bottom - 6],
                       fill=BOX_BG, outline=INK, width=1)
        draw.text((right_x + 12, box_top + 8), "AT A GLANCE - THE DAY IN NUMBERS",
                  font=font(14, bold=True), fill=ACCENT)
        gy = box_top + 36
        glance_font = font(13)
        for line in GLANCE_LINES:
            if gy + 17 > body_bottom - 10:
                break
            draw.text((right_x + 12, gy), line, font=glance_font, fill=INK)
            gy += 22

    assert left_end <= body_bottom, f"left column overflows: {left_end} > {body_bottom}"
    assert right_end <= body_bottom, f"right column overflows: {right_end} > {body_bottom}"

    # --- Footer ---
    draw.line([MARGIN, H - 30, W - MARGIN, H - 30], fill=RULE, width=2)
    foot_font = font(12)
    foot = "Friday 4 December 2026  \u00b7  31 stories  \u00b7  7 regions  \u00b7  Full fact list: NEWS.md"
    fw = draw.textlength(foot, font=foot_font)
    draw.text(((W - fw) / 2, H - 24), foot, font=foot_font, fill=GREY)

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} left_end={left_end} right_end={right_end} body_bottom={body_bottom}")


if __name__ == "__main__":
    build()
