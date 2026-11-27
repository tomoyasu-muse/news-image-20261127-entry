#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Draw the newspaper-style entry image for 27 November 2026.

Every word on the page is set by this program with Pillow; no photo,
no scanned page and no downloaded artwork is used. The page is a
single front page: masthead, one lead story, four panels and a
ticker strip along the bottom.

Stories were checked on 27 November 2026 (JST) across several
outlets; see news-brief-20261127-verified.md in the work notes.
Only stories that happened or were first reported on Friday
27 November 2026 are used.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
RED = (163, 18, 18)
BLUE = (29, 63, 115)
BAND = (24, 24, 24)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for word in para.split():
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill, leading):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def hrule(draw, x0, x1, y, width=2):
    draw.line([(x0, y), (x1, y)], fill=INK, width=width)


def fit_font(draw, path, text, start, max_w):
    size = start
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 2
    return font(path, size)


def panel(draw, x, y, w, kicker, headline, body):
    hrule(draw, x, x + w, y, width=3)
    y += 10
    draw.text((x, y), kicker, font=font(SANS_BOLD, 16), fill=RED)
    y += 24
    y = draw_wrapped(draw, x, y, headline, font(SERIF, 27), w, INK, 33)
    y += 6
    y = draw_wrapped(draw, x, y, body, font(SANS, 18), w, INK, 24)
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 44
    right = W - mx
    cw = right - mx

    # ---- Masthead -------------------------------------------------
    y = 22
    name = "THE WORLD IN ONE DAY"
    nf = font(SERIF, 40)
    d.text(((W - d.textlength(name, font=nf)) / 2, y), name, font=nf, fill=INK)
    y += 54
    hrule(d, mx, right, y, width=2)
    y += 8
    date = "27 NOVEMBER 2026"
    df = fit_font(d, SERIF, date, 84, cw)
    d.text(((W - d.textlength(date, font=df)) / 2, y), date, font=df, fill=RED)
    y += df.size + 14
    sub = "FRIDAY  -  FIVE BIG STORIES  -  CHECKED ACROSS OUTLETS"
    sf = font(SANS_BOLD, 18)
    d.text(((W - d.textlength(sub, font=sf)) / 2, y), sub, font=sf, fill=INK)
    y += 30
    hrule(d, mx, right, y, width=4)
    y += 5
    hrule(d, mx, right, y, width=1)
    y += 14

    # ---- Lead story: EU summit ends with no deal ------------------
    d.text((mx, y), "BRUSSELS  -  EUROPEAN UNION SUMMIT", font=font(SANS_BOLD, 17), fill=BLUE)
    y += 26
    lead_head = "EU CALLS OFF TALKS: NO BUDGET DEAL"
    hf = fit_font(d, SERIF, lead_head, 52, cw)
    d.text((mx, y), lead_head, font=hf, fill=INK)
    y += hf.size + 12
    lead_body = (
        "EU leaders call off the summit's second day on Friday after more "
        "than 12 hours of talks fail to settle the 2028-2034 budget or a "
        "EUR 45 billion loan for Ukraine. Chancellor Merz says countries "
        "would not budge; President Macron sets a year-end deadline, with "
        "leaders to return on 17-18 December."
    )
    y = draw_wrapped(d, mx, y, lead_body, font(SANS, 20), cw, INK, 27)
    y += 12
    hrule(d, mx, right, y, width=2)
    y += 18

    # ---- Four panels, two by two ----------------------------------
    col_w = (cw - 28) // 2
    col2_x = mx + col_w + 28
    row1 = y
    end1 = panel(d, mx, row1, col_w,
                 "NEW ZEALAND",
                 "Coalition falls one seat short",
                 "Final results give the National-led coalition 65 of "
                 "130 seats, one short of a majority. PM Luxon must win "
                 "centrist Opportunity support or face another election.")
    end2 = panel(d, col2_x, row1, col_w,
                 "KOREA",
                 "Six North Koreans sent home by sea",
                 "South Korea repatriates six North Koreans on Friday "
                 "after their boat was found drifting off the east "
                 "coast. A seventh chose to remain, Seoul says.")
    row2 = max(end1, end2) + 16
    panel(d, mx, row2, col_w,
          "FRANCE",
          "Cyberattack takes AFP platform offline",
          "AFP takes its Forum platform offline after a cyberattack "
          "that began at 00:30 GMT on Friday. An investigation is "
          "under way.")
    panel(d, col2_x, row2, col_w,
          "ARGENTINA",
          "Congress bars bank from funding state",
          "Deputies bar the central bank from printing money to fund "
          "government spending, anchoring Milei's anti-inflation "
          "fight.")

    # ---- Ticker ----------------------------------------------------
    band_y = 872
    d.rectangle([0, band_y, W, H], fill=BAND)
    d.text((mx, band_y + 12), "ALSO TODAY", font=font(SANS_BOLD, 16), fill=(255, 214, 90))
    ticker = (
        "BANGLADESH: ex-PM Hasina sets 16 Dec return, Dhaka vows arrest  -  "
        "WEST BANK: 50 structures demolished in Samra  -  "
        "LATVIA: drone breaches airspace, NATO jets scramble  -  "
        "TOKYO inflation 2.9%, a 16-month high  -  "
        "CHINA tests floating bridge for a Taiwan landing  -  "
        "BLACK FRIDAY: US holiday sales seen topping $1tn"
    )
    ty = band_y + 38
    ty = draw_wrapped(d, mx, ty, ticker, font(SANS, 17), cw, (240, 238, 230), 23)
    d.text((mx, band_y + 118), "Checked across Reuters, AP, the Straits Times, the Business Times, "
           "SCMP, the Japan Times and AFP reports.", font=font(SANS, 13), fill=(170, 168, 158))

    out = Path(__file__).resolve().parent / "entry.png"
    img.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
