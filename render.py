#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news front page.

One 1024x1024 newspaper-style PNG built from the verified story
table in this file. Run `python3 render.py` in this directory; it
writes entry.png next to itself. Fully deterministic: the same table
always produces the same bytes (no timestamps, no randomness, no
network). Pillow is the only third-party import.

Page plan, top to bottom: a dark masthead with the title and date;
three lead boxes for the day's biggest stories; twelve region cards
in three columns, balanced 8 / 9 / 8 by story count; a strip of four
by-the-numbers cells; a footer naming the sources and the dating rule.
Card heights come from measuring the wrapped text first, so no text
can spill past a card edge or past the bottom of the page.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
OUT_FILE = "entry.png"
MARGIN = 28
GUTTER = 14

# --- colours ---------------------------------------------------------------
PAPER = (248, 246, 240)
INK = (26, 26, 24)
MASTHEAD = (15, 40, 70)
MASTHEAD_INK = (232, 226, 208)
ACCENT = (178, 52, 36)
GOLD = (198, 150, 48)
FAINT = (98, 94, 86)
RULE = (180, 172, 158)
CARD_BG = (255, 253, 247)
LEAD_BG = (238, 231, 214)
BAR = (44, 68, 100)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


# --- the day's verified stories -------------------------------------------
# Each item happened or was first reported on Sunday 6 December 2026.
# The three leads are also part of the 28; the cards hold the other 25.
TOP_STORIES = [
    ("SCHUMER TO RETIRE",
     "Senate Democratic leader won't seek reelection in 2028",
     "Announced Sunday in New York; led Senate Democrats since 2017."),
    ("EF3 TORNADO HITS ARKANSAS",
     "Siloam Springs struck at 12:26am; 36 hurt",
     "200+ buildings damaged; emergency declared."),
    ("EISENKOT TO FORM GOVERNMENT",
     "Ex-general tells president he can end Netanyahu's tenure",
     "Announcement came hours before the midnight deadline."),
]

SECTIONS = [
    ("NORTH AMERICA", [
        ("Pentagon drops 'friendly fire'",
         "CENTCOM: Dec 4 F-16 was downed by its own aircraft; new term 'incorrect targeting'."),
    ]),
    ("LATIN AMERICA", [
        ("Brazil court backs Bolsonaro cut",
         "Supreme Court upholds law easing coup-plot sentences; he serves 27 years."),
        ("Milei accuses Lula over bombings",
         "Argentine president posts Lula embraced those who planted two bombs."),
    ]),
    ("WESTERN EUROPE", [
        ("France, Baltics demand ceasefire",
         "Four foreign ministers jointly demand an immediate unconditional Ukraine ceasefire."),
        ("Le Pen meets Meloni in Rome",
         "French far-right leader addresses a Brothers of Italy rally."),
        ("Two held after Channel girl dies",
         "Kent Police arrest two men, 23 and 26, on manslaughter suspicion."),
    ]),
    ("EASTERN EUROPE", [
        ("Russia drones wound 29 in Zaporizhzhia",
         "127 drones launched overnight; four children hurt, Dnipro plant hit."),
        ("Ukraine drones hit missile-fuel plant",
         "Redkino chemical plant in Tver struck; fire out, none injured."),
        ("Ukraine losses down 25%, army chief says",
         "Drapatyi: losses fell since July; 57% of Russian refining shut."),
    ]),
    ("MIDDLE EAST", [
        ("Israel kills Hamas military chief",
         "Nafid Zibeh killed in Gaza City apartment strike; six dead, incl. two children."),
        ("Hezbollah fans block airport road",
         "Sixth day of Beirut protests; Aoun warns against escalation."),
    ]),
    ("AFRICA", [
        ("Barrow wins third term in Gambia",
         "Electoral commission: 39% to Barrow, 34% to Darboe; result disputed."),
        ("Ebola drivers killed in Congo",
         "WHO: two supply drivers killed overnight; containment 'nearly impossible'."),
        ("Nigeria Plateau toll rises to 80",
         "Updated Sunday after Barkin Ladi attacks; 1,000+ homes destroyed."),
        ("Fighting hits Baidoa hospital",
         "Clashes from 04:30; mortar fire hits Bay Regional Hospital, 28 wounded."),
    ]),
    ("SOUTH ASIA", [
        ("Pakistan blames India for mine attack",
         "Islamabad accuses RAW over Reko Diq; India calls claim 'baseless'."),
        ("Bangladesh confirms first mpox case",
         "50-year-old returnee from Saudi Arabia positive; ports on alert."),
    ]),
    ("EAST ASIA", [
        ("China expels Japanese boat",
         "Coast guard drives off Tsurumaru near Senkakus; second straight day."),
        ("Hong Kong bypass fully opens",
         "Central Kowloon Bypass opens 7am; Yau Ma Tei–Tseung Kwan O in 12 minutes."),
    ]),
    ("SOUTHEAST ASIA", [
        ("Market collapse kills two in Indonesia",
         "Singosari Market in Malang collapses before dawn; toll revised to two."),
    ]),
    ("OCEANIA", [
        ("Surfer killed in shark attack",
         "Man in his 20s attacked at Handkerchief Beach, Narooma."),
        ("Meta cut 1.5m teen accounts",
         "1,536,000 under-16 accounts removed in the ban's first year."),
    ]),
    ("SPORT", [
        ("Black Ferns thrash Australia 41–10",
         "New Zealand win Cape Town SVNS final; 50th series title."),
        ("Verstappen wins Abu Dhabi GP",
         "Passes Piastri on penultimate lap to win season finale."),
    ]),
    ("UN & WORLD", [
        ("US disables tanker in Gulf",
         "CENTCOM stops Angola-flagged Fogas for breaching Iran blockade."),
    ]),
]

# Columns keep a geographic reading order and balance 8 / 9 / 8 stories.
COLUMN_PLAN = [
    ["NORTH AMERICA", "LATIN AMERICA", "WESTERN EUROPE", "SOUTH ASIA"],
    ["EASTERN EUROPE", "MIDDLE EAST", "AFRICA"],
    ["EAST ASIA", "SOUTHEAST ASIA", "OCEANIA", "SPORT", "UN & WORLD"],
]

BY_NUMBERS = [
    ("36", "injured as an EF3 tornado hit Siloam Springs"),
    ("80", "dead in the Plateau attacks in Nigeria"),
    ("29", "wounded in overnight Russian drone strikes"),
    ("1.5m", "teen accounts Meta removed in a year"),
]

SOURCE_LINE = ("Sources: AP, Reuters, AFP, Al Jazeera, BBC, CNN, Kyiv Independent, "
               "The Straits Times, Arab News, Haaretz, The Hindu, NZ Herald, "
               "USA Today, Formula1.com.")
DATE_NOTE = ("Every story above happened or was first reported on Sunday 6 December 2026. "
             "Dec 5 events — the Fort Hood execution, the MI6 Doha speech, the Machado convoy "
             "attack — were left out on purpose. Two verified items were cut for space.")


# --- text helpers ------------------------------------------------------------
def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    out, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            current = trial
        elif current:
            out.append(current)
            current = word
        else:
            out.append(word)
            current = ""
    if current:
        out.append(current)
    return out


def section_height(draw, stories, inner_w):
    """Pixel height of one region card, measured from wrapped lines."""
    total = 30  # heading row + divider
    for head, detail in stories:
        total += 15 * len(wrap_text(draw, "• " + head, load(SANS_BOLD, 12), inner_w))
        total += 14 * len(wrap_text(draw, detail, load(SANS, 11), inner_w))
        total += 4
    return total + 6


# --- page sections -----------------------------------------------------------
def paint_masthead(draw):
    draw.rectangle([0, 0, PAGE_W, 112], fill=MASTHEAD)
    draw.rectangle([0, 112, PAGE_W, 116], fill=GOLD)
    draw.text((MARGIN, 14), "THE WORLD IN ONE IMAGE",
              font=load(SERIF_BOLD, 42), fill=PAPER)
    draw.text((MARGIN, 68),
              "SUNDAY 6 DECEMBER 2026  ·  28 VERIFIED STORIES  ·  12 REGIONS",
              font=load(SANS_BOLD, 16), fill=MASTHEAD_INK)
    draw.text((PAGE_W - MARGIN, 18), "$100", font=load(SERIF_BOLD, 38),
              fill=GOLD, anchor="ra")
    draw.text((PAGE_W - MARGIN, 64), "make.fun bounty", font=load(SANS, 14),
              fill=MASTHEAD_INK, anchor="ra")


def paint_leads(draw):
    top, height = 130, 148
    width = (PAGE_W - 2 * MARGIN - 2 * GUTTER) // 3
    for i, (kicker, head, detail) in enumerate(TOP_STORIES):
        x = MARGIN + i * (width + GUTTER)
        draw.rectangle([x, top, x + width, top + height],
                       fill=LEAD_BG, outline=RULE, width=1)
        draw.rectangle([x, top, x + width, top + 5], fill=ACCENT)
        draw.text((x + 12, top + 13), kicker, font=load(SANS_BOLD, 13), fill=ACCENT)
        lines = wrap_text(draw, head, load(SANS_BOLD, 16), width - 24)
        for j, line in enumerate(lines):
            draw.text((x + 12, top + 36 + j * 20), line,
                      font=load(SANS_BOLD, 16), fill=INK)
        y = top + 38 + len(lines) * 20
        for line in wrap_text(draw, detail, load(SANS, 12), width - 24):
            draw.text((x + 12, y), line, font=load(SANS, 12), fill=FAINT)
            y += 16


def paint_card(draw, x, y, width, label, stories):
    inner = width - 26
    height = section_height(draw, stories, inner)
    draw.rectangle([x, y, x + width, y + height], fill=CARD_BG, outline=RULE, width=1)
    draw.rectangle([x, y, x + 4, y + height], fill=BAR)
    draw.text((x + 14, y + 7), label, font=load(SANS_BOLD, 13), fill=MASTHEAD)
    draw.line([x + 14, y + 27, x + width - 12, y + 27], fill=RULE, width=1)
    cy = y + 33
    for head, detail in stories:
        for line in wrap_text(draw, "• " + head, load(SANS_BOLD, 12), inner):
            draw.text((x + 14, cy), line, font=load(SANS_BOLD, 12), fill=INK)
            cy += 15
        for line in wrap_text(draw, detail, load(SANS, 11), inner):
            draw.text((x + 14, cy), line, font=load(SANS, 11), fill=FAINT)
            cy += 14
        cy += 4
    return y + height


def paint_columns(draw, top):
    """Draw the three columns of region cards; return the lowest y used."""
    width = (PAGE_W - 2 * MARGIN - 2 * GUTTER) // 3
    by_label = dict(SECTIONS)
    lowest = top
    for col, labels in enumerate(COLUMN_PLAN):
        x = MARGIN + col * (width + GUTTER)
        y = top
        for label in labels:
            y = paint_card(draw, x, y, width, label, by_label[label]) + 8
        lowest = max(lowest, y - 8)
    return lowest


def paint_numbers(draw, y):
    height = 62
    width = (PAGE_W - 2 * MARGIN - 3 * 10) // 4
    for i, (num, cap) in enumerate(BY_NUMBERS):
        x = MARGIN + i * (width + 10)
        draw.rectangle([x, y, x + width, y + height],
                       fill=LEAD_BG, outline=RULE, width=1)
        draw.text((x + 10, y + 7), num, font=load(SERIF_BOLD, 22), fill=ACCENT)
        for j, line in enumerate(wrap_text(draw, cap, load(SANS, 11), width - 20)):
            draw.text((x + 10, y + 34 + j * 14), line, font=load(SANS, 11), fill=FAINT)
    return y + height


def paint_footer(draw, y):
    draw.line([MARGIN, y, PAGE_W - MARGIN, y], fill=RULE, width=1)
    y += 8
    for line in wrap_text(draw, SOURCE_LINE, load(SANS, 12), PAGE_W - 2 * MARGIN):
        draw.text((MARGIN, y), line, font=load(SANS, 12), fill=FAINT)
        y += 15
    y += 2
    for line in wrap_text(draw, DATE_NOTE, load(SANS, 12), PAGE_W - 2 * MARGIN):
        draw.text((MARGIN, y), line, font=load(SANS, 12), fill=FAINT)
        y += 15
    return y


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    draw = ImageDraw.Draw(img)
    paint_masthead(draw)
    paint_leads(draw)
    cards_end = paint_columns(draw, 292)
    nums_end = paint_numbers(draw, cards_end + 10)
    end = paint_footer(draw, nums_end + 10)
    assert end <= PAGE_H - 4, "page overflow: footer ends at %d" % end
    img.save(OUT_FILE, format="PNG", optimize=True)


if __name__ == "__main__":
    build()
