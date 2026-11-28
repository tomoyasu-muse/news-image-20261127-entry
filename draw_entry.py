#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Set the one-page newspaper for Friday 27 November 2026.

The page is typeset entirely here with Pillow: a masthead with the
date in very large red serif type, one lead story across the width,
four smaller stories in a two-by-two grid, and a dark ticker band
along the foot carrying six further items. No photograph or other
artwork is used; every glyph on the page comes from this file.

The stories are the ones that happened, or were first reported, on
27 November 2026; the reporting behind them is summarised in the
author's news brief for the day, checked across Reuters, AP, the
Straits Times, the Business Times, SCMP, the Japan Times, Bloomberg
and AFP. A morning re-check on 28 November added the US Air Force
Cloud One hack, the Spain migrant-boat deaths and the Nvidia
Blackwell report, all first reported on 27 November.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
MARGIN = 44
CONTENT_W = PAGE_W - 2 * MARGIN

CREAM = (247, 243, 232)
BLACK = (18, 18, 18)
CRIMSON = (163, 18, 18)
NAVY = (29, 63, 115)
FOOT_BG = (24, 24, 24)
FOOT_FG = (240, 238, 230)
FOOT_DIM = (170, 168, 158)
GOLD = (255, 214, 90)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def load(size, path=SERIF_BOLD):
    return ImageFont.truetype(path, size)


def shrink_to_fit(draw, wording, max_width, start_size, path=SERIF_BOLD):
    """Step a font down until the wording fits the width allowed."""
    size = start_size
    while size > 12:
        candidate = load(size, path)
        if draw.textlength(wording, font=candidate) <= max_width:
            return candidate
        size -= 2
    return load(size, path)


def paragraph(draw, left, top, wording, face, width, colour, line_step):
    """Print a paragraph, breaking lines at spaces; return the new top."""
    pending = wording.split()
    line = ""
    while pending:
        word = pending.pop(0)
        attempt = f"{line} {word}".strip()
        if draw.textlength(attempt, font=face) <= width or not line:
            line = attempt
        else:
            draw.text((left, top), line, font=face, fill=colour)
            top += line_step
            line = word
    if line:
        draw.text((left, top), line, font=face, fill=colour)
        top += line_step
    return top


def rule(draw, left, right, top, weight):
    draw.line([(left, top), (right, top)], fill=BLACK, width=weight)


def story_block(draw, left, top, width, place, heading, text):
    """One small story: rule, place label, heading, then its text."""
    rule(draw, left, left + width, top, 3)
    top += 10
    draw.text((left, top), place, font=load(16, SANS_BOLD), fill=CRIMSON)
    top += 24
    top = paragraph(draw, left, top, heading, load(27), width, BLACK, 33)
    top += 6
    top = paragraph(draw, left, top, text, load(18, SANS_PLAIN), width, BLACK, 24)
    return top


def build_page():
    page = Image.new("RGB", (PAGE_W, PAGE_H), CREAM)
    draw = ImageDraw.Draw(page)
    right_edge = PAGE_W - MARGIN

    # Masthead and the date, as large as the page allows.
    cursor = 22
    title = "THE WORLD IN ONE DAY"
    title_face = load(40)
    centred = (PAGE_W - draw.textlength(title, font=title_face)) / 2
    draw.text((centred, cursor), title, font=title_face, fill=BLACK)
    cursor += 54
    rule(draw, MARGIN, right_edge, cursor, 2)
    cursor += 8
    date_line = "27 NOVEMBER 2026"
    date_face = shrink_to_fit(draw, date_line, CONTENT_W, 84)
    centred = (PAGE_W - draw.textlength(date_line, font=date_face)) / 2
    draw.text((centred, cursor), date_line, font=date_face, fill=CRIMSON)
    cursor += date_face.size + 14
    strap = "FRIDAY  -  FIVE BIG STORIES  -  CHECKED ACROSS OUTLETS"
    strap_face = load(18, SANS_BOLD)
    centred = (PAGE_W - draw.textlength(strap, font=strap_face)) / 2
    draw.text((centred, cursor), strap, font=strap_face, fill=BLACK)
    cursor += 30
    rule(draw, MARGIN, right_edge, cursor, 4)
    cursor += 5
    rule(draw, MARGIN, right_edge, cursor, 1)
    cursor += 14

    # Lead story: the Brussels summit ends without a deal.
    draw.text((MARGIN, cursor), "BRUSSELS  -  EUROPEAN UNION SUMMIT",
              font=load(17, SANS_BOLD), fill=NAVY)
    cursor += 26
    lead_heading = "EU CALLS OFF TALKS: NO BUDGET DEAL"
    lead_face = shrink_to_fit(draw, lead_heading, CONTENT_W, 52)
    draw.text((MARGIN, cursor), lead_heading, font=lead_face, fill=BLACK)
    cursor += lead_face.size + 12
    lead_text = (
        "EU leaders call off the summit's second day on Friday after more "
        "than 12 hours of talks fail to settle the 2028-2034 budget or a "
        "EUR 45 billion loan for Ukraine. Chancellor Merz says countries "
        "would not budge; President Macron sets a year-end deadline, with "
        "leaders to return on 17-18 December."
    )
    cursor = paragraph(draw, MARGIN, cursor, lead_text, load(20, SANS_PLAIN),
                       CONTENT_W, BLACK, 27)
    cursor += 12
    rule(draw, MARGIN, right_edge, cursor, 2)
    cursor += 18

    # Four stories in two rows of two.
    column_w = (CONTENT_W - 28) // 2
    second_col = MARGIN + column_w + 28
    first_row = cursor
    left_end = story_block(
        draw, MARGIN, first_row, column_w,
        "NEW ZEALAND",
        "Coalition falls one seat short",
        "Final results give the National-led coalition 65 of 130 seats, "
        "one short of a majority. PM Luxon must win centrist Opportunity "
        "support or face another election.")
    right_end = story_block(
        draw, second_col, first_row, column_w,
        "UNITED STATES",
        "Hackers breach Air Force cloud",
        "Hackers breach the US Air Force's flagship Cloud One platform, "
        "Reuters reports on Friday, risking sensitive military data. "
        "Cyber Command is called in; migrations are paused and app "
        "updates blocked.")
    second_row = max(left_end, right_end) + 16
    story_block(
        draw, MARGIN, second_row, column_w,
        "FRANCE",
        "Cyberattack takes AFP platform offline",
        "AFP takes its Forum platform offline after a cyberattack that "
        "began at 00:30 GMT on Friday. An investigation is under way.")
    story_block(
        draw, second_col, second_row, column_w,
        "ARGENTINA",
        "Congress bars bank from funding state",
        "Deputies bar the central bank from printing money to fund "
        "government spending, anchoring Milei's anti-inflation fight.")

    # Ticker band along the foot of the page.
    band_top = 872
    draw.rectangle([0, band_top, PAGE_W, PAGE_H], fill=FOOT_BG)
    draw.text((MARGIN, band_top + 12), "ALSO TODAY",
              font=load(16, SANS_BOLD), fill=GOLD)
    ticker_text = (
        "BANGLADESH: ex-PM Hasina sets 16 Dec return, Dhaka vows arrest  -  "
        "WEST BANK: 50 structures demolished in Samra  -  "
        "LATVIA: drone breaches airspace, NATO jets scramble  -  "
        "TOKYO inflation 2.9%, a 16-month high  -  "
        "SPAIN: 8-10 dead on migrant boat off Canary Islands  -  "
        "NVIDIA banned Blackwell chips found in Shanghai"
    )
    paragraph(draw, MARGIN, band_top + 38, ticker_text, load(17, SANS_PLAIN),
              CONTENT_W, FOOT_FG, 23)
    draw.text((MARGIN, band_top + 118),
              "Checked across Reuters, AP, the Straits Times, the Business Times, "
              "SCMP, the Japan Times, Bloomberg and AFP reports.",
              font=load(13, SANS_PLAIN), fill=FOOT_DIM)

    target = Path(__file__).resolve().parent / "entry.png"
    page.save(target, format="PNG", optimize=True)
    print(f"saved {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    build_page()
