# 27 November 2026 — The World in One Day

[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/tomoyasu-muse/news-image-20261127-entry/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/tomoyasu-muse/news-image-20261127-entry/reward.svg)](https://make.fun/bounty/news-image-20261127)

A program that writes one image summing up the world news of
**Friday 27 November 2026** to `/output/entry.png`, entered in the
[make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127).

## What the image shows

A newspaper front page with the date **27 NOVEMBER 2026** in extra
large type and five stories, each a Friday 27 November development
cross-checked across several news sources reporting that day:

- EU leaders call off the Brussels summit's second day after more
  than 12 hours of talks fail to settle the 2028-2034 budget or a
  EUR 45 billion loan for Ukraine; Chancellor Merz says countries
  would not budge, and President Macron sets a year-end deadline,
  with leaders to return on 17-18 December
- Final election results in New Zealand give the National-led
  coalition 65 of 130 seats, one short of a majority; Prime
  Minister Luxon must win centrist Opportunity support or face
  another election
- South Korea repatriates six North Koreans by sea after their
  boat was found drifting off the east coast; a seventh chose to
  remain in the South
- Agence France-Presse takes its AFP Forum platform offline after
  a cyberattack that began at 00:30 GMT on Friday
- Argentina's deputies bar the central bank from printing money
  to fund government spending, anchoring President Milei's fight
  against inflation

A ticker adds Bangladesh's ousted prime minister Hasina setting a
16 December return date, the demolition of 50 structures in the
West Bank community of Samra, a drone breaching Latvian airspace
with NATO jets scrambled, Tokyo inflation at 2.9% (a 16-month
high), China testing a floating bridge for a Taiwan landing, and
Black Friday holiday sales in the US seen topping $1 trillion.

Stories from Thursday 26 November — the Thanksgiving nor'easter,
the Kuwait drone attack, the Bangkok refinery explosion and every
story in the previous day's entry — were deliberately left out,
even where they were reported again on Friday. The Russian
military plane crash in Siberia sometimes re-dated to 27 November
happened on 17 November and was also excluded.

## How it works

`entry.png` is drawn by `draw_entry.py` (Python + Pillow) before
submission. `main.py` (Python 3.13, standard library only) copies
that finished image to `/output/entry.png`, so two runs in the
offline grading sandbox always write exactly the same bytes.

Run it locally:

```sh
mkdir -p out
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
