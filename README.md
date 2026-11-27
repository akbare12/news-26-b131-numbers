# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b131-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b131-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of **Thursday 26 November 2026**:
50 stories across 10 regions. Three heroes lead the day — the Macy's
100th Thanksgiving Parade postponed for the first time ever by weather,
the IRGC claim that two tankers were hit by mines in the Strait of
Hormuz, and global markets rebounding after the new US tariff salvo
looked milder than feared. Ten cards cover Gaza, Kyiv, Bogor, Jerusalem,
Pyongyang, Washington, London, Moscow, Bangkok and Cologne; a map keys
all ten places; 37 more stories fill ALSO IN THE NEWS; a timeline puts
the day in order; and a DATE CHECK names seven stories that are
deliberately left out because they happened on earlier days.

Layout V127: the three heroes stack in a full-height rail on the right,
while the left zone holds the DATE CHECK, the 5x2 card grid, the map,
ALSO in three columns, and the timeline strip. Every story carries a
literal tag — [C] confirmed, [R] reported, [CL] claim or 25 Nov event —
and no art element ever overlaps any text: art is drawn on its own layer
clipped to its box, and all text lives in separate boxes.

## How it is built

`gen.py` (Pillow) renders `entry.png` at build time. `main.py` is
stdlib-only on purpose — the grader runs with the standard library only —
and copies `entry.png` to `MAKEFUN_OUTPUT_DIR/entry.png`.

## Verification

- entry.png: 1024x1024, 182157 bytes,
  sha256 `a8656d7f313f80313e588da2ac87256b8a55fde561bd497ec6e385b479f4ef21`
- 50 stories (3 heroes + 10 cards + 37 ALSO), 10 regions
- stdlib-venv simulation: exit 0, output sha256 matches the committed file
- Deterministic: two renders produce byte-identical entry.png
- Render asserts: hero decks fit in full with WHY IT MATTERS complete,
  map dots sit on land with numbered legend labels checked pixel by
  pixel, timeline items fit without overlap, and art-vs-text
  intersection is zero everywhere
