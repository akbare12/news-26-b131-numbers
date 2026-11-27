"""Render entry.png for news-26-b131-numbers (layout V127, numbers-only).

V127: masthead on top; right rail (30%) holds the 3 heroes stacked
vertically, full height; left zone (70%) holds DATE CHECK, the 5x2 card
grid, the map, ALSO (37 items, 3 columns), a timeline strip and footer.
Art elements are drawn on their own layer clipped to their art box; the
two labels drawn on art ("100TH", "+1.6%") are registered with their ink
bbox and asserted fully inside their art box (check f). All layout
asserts from the loop are enforced here.
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(size, bold=False):
    return ImageFont.truetype(FB if bold else FR, size)


def tw(s, font):
    return font.getlength(s)


def wrap(s, font, maxw):
    words = s.split(" ")
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(trial, font) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
            while tw(cur, font) > maxw:  # a single overlong word: hard split
                cut = len(cur)
                while cut > 1 and tw(cur[:cut], font) > maxw:
                    cut -= 1
                lines.append(cur[:cut])
                cur = cur[cut:]
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- data
HEROES = [
    dict(num="HERO 1", tag="[C]", city="NEW YORK",
         head="MACY'S 100TH PARADE POSTPONED",
         deck=("Thanksgiving parade delayed to Sat 28 Nov, 08:30 ET - first "
               "weather postponement in its 100-year history."),
         why=("WHY IT MATTERS: America's most iconic Thanksgiving parade "
              "moves to Saturday, and balloon safety rules face a rethink."),
         stat="100TH  |  GUSTS 60 MPH", color=(14, 42, 71), art="balloon"),
    dict(num="HERO 2", tag="[CL]", city="STRAIT OF HORMUZ",
         head="IRGC CLAIMS 2 TANKERS HIT BY MINES",
         deck=("Iran claims two tankers exploded and burned near Khasab; a "
               "supertanker carried over 2M barrels of crude."),
         why=("WHY IT MATTERS: The claim widens the Iran war to the "
              "world's key oil chokepoint; Brent rose to $93.8 a barrel."),
         stat="2M BARRELS  |  BRENT $93.8", color=(110, 20, 20), art="tanker"),
    dict(num="HERO 3", tag="[C]", city="GLOBAL MARKETS",
         head="TRUMP TARIFFS: MARKETS REBOUND",
         deck=("Stocks rebound as the new US tariff salvo looks milder than "
               "feared; duties will not stack on July's."),
         why=("WHY IT MATTERS: A feared global trade shock eases as "
              "investors judge the macro impact likely modest."),
         stat="14 PARTNERS  |  STOXX +1.6%", color=(16, 74, 40), art="chart"),
]

CARDS = [
    ("01", "GAZA", "[C]", "Israel kills Hamas education chief",
     "Abu Nada and wife killed in Deir al-Balah; 9 dead overnight.",
     "9 KILLED  |  3RD NIGHT"),
    ("02", "KYIV", "[C]", "Ballistic strike hits Kyiv mall",
     "Missiles hit a Desnianskyi mall; 7 hurt as 113 drones fly overnight.",
     "7 HURT  |  113 DRONES"),
    ("03", "BOGOR", "[C]", "Bogor mine flood kills 13, 13 missing",
     "Illegal gold mine floods in Bogor; miners trapped 100 m underground.",
     "13 DEAD  |  13 MISSING"),
    ("04", "JERUSALEM", "[C]", "Judge urges bribery charge dropped",
     "Judge urges prosecutors to drop Case 4000, the only bribery charge.",
     "CASE 4000"),
    ("05", "PYONGYANG", "[C]", "Kim tours nuclear plant",
     "Kim visits a nuclear plant, urging wider use of tactical nuclear arms.",
     "TACTICAL ARMS"),
    ("06", "WASHINGTON", "[C]", "FCC clears 1M SpaceX satellites",
     "FCC approves Starmind, first US nod for orbital data centres.",
     "1M SATELLITES"),
    ("07", "LONDON", "[C]", "UK migration falls to 77,000",
     "Net migration falls to its lowest since 1997 outside the pandemic.",
     "77,000  |  RECORD LOW"),
    ("08", "MOSCOW", "[C]", "Russia passes record military budget",
     "Moscow approves a record post-Soviet military budget as war grinds on.",
     "RECORD BUDGET"),
    ("09", "BANGKOK", "[C]", "Bangkok oil depot blast hurts 7",
     "Depot blast injures 7; fire out in about 30 minutes, output halted.",
     "7 HURT  |  FIRE OUT"),
    ("10", "COLOGNE", "[C]", "2 held over German synagogue plot",
     "Iraqi suspects held in Cologne and Heidelberg over a March plot.",
     "2 HELD"),
]

ALSO = [
    "Philadelphia's parade, the oldest in the US, also cancelled [C]",
    "NBC to air the 2025 parade on Thursday morning [C]",
    "NYC high wind warning starts 10:00 Thu [C]",
    "Bears beat Lions 39-35 on Thanksgiving [C]",
    "Eagles edge Cowboys 39-38 [C]",
    "UKMTO: projectile blast 50 nm west of Dubai, crew safe [C]",
    "UKMTO: tanker hit 18 nm east of Khasab, 25 Nov [CL]",
    "Houthis claim Ras Tanura refinery strike, 25 Nov [CL]",
    "Steelers release Aaron Rodgers, 25 Nov [CL]",
    "OPEC+ to meet 29 Nov on 2027 output [C]",
    "Gold $3,572 an ounce, down 0.2% on Thu [C]",
    "Nvidia down 3.91% to $149.30 [C]",
    "Bills beat Chiefs 13-10 [C]",
    "Tariff hearings set for 25 Jan; rollout likely Feb/Mar [C]",
    "Indonesia faces 18% tariff in US salvo [C]",
    "EU faces 15% tariff; Vietnam up to 35% if talks fail [C]",
    "UN rights chief warns of atrocity risk in Gaza [C]",
    "Eisenkot seals first Israeli coalition deal [C]",
    "Merz warns Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to air bases [C]",
    "Norse Atlantic suspends all flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146M over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he declines [C]",
    "Kushner calls Putin 'grandmaster of politics' [C]",
    "Estonia decides to shut its border [C]",
    "Copernicus confirms longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94B [C]",
    "18 wounded in Kryvyi Rih strike [C]",
    "Couple aged 37 and 38 killed in Kharkiv flat [C]",
    "Ukraine drones hit Savasleyka base; 3 MiG-31, 2 Su-34 damaged [C]",
    "Subkhankulovo pump station burns 1,300 km inside Russia [R]",
    "Cargo ship near Odesa reportedly hit [R]",
    "Hernandez de Cos named next ECB president [C]",
    "Musk pledges two SpaceX shares for every US child [C]",
]

DATECHECK = [
    "COP31 failed 22 Nov  |  Shenzhou-24 flew 25 Nov  |  Cairo tanker, 31 dead, 25 Nov  |  Cartagena hostages freed 25 Nov",
    "Australia-Solomon pact 25 Nov  |  UK energy prices +26% announced 25 Nov  |  Huawei convicted 24 Nov",
]

TIMELINE = [
    ("NIGHT", "KYIV STRIKE"),
    ("10:00", "NYC WIND ALERT"),
    ("MORNING", "MARKETS UP"),
    ("NOON", "IRGC CLAIM"),
    ("PM", "UK MIGRATION LOW"),
    ("EVE", "FCC CLEARS SPACEX"),
]

# (number, name, x, y) on the map art; dots sit on land by construction.
PINS = [
    (1, "NEW YORK", 129, 421), (2, "LONDON", 222, 416),
    (3, "KYIV", 244, 423), (4, "MOSCOW", 262, 408),
    (5, "GAZA", 256, 430), (6, "JERUSALEM", 272, 436),
    (7, "HORMUZ", 295, 421), (8, "BANGKOK", 334, 437),
    (9, "BOGOR", 342, 450), (10, "PYONGYANG", 364, 421),
]

INK = (17, 17, 17)
MUT = (68, 68, 68)
NAVY = (14, 42, 71)
SEA = (207, 227, 239)
LAND = (216, 201, 163)

text_boxes = []   # (x0, y0, x1, y1, label)
art_boxes = []    # (x0, y0, x1, y1, label)
art_text = []     # (x0, y0, x1, y1, parent_art_box, label) absolute coords


def reg_text(x0, y0, x1, y1, label):
    text_boxes.append((x0, y0, x1, y1, label))


def reg_art(x0, y0, x1, y1, label):
    art_boxes.append((x0, y0, x1, y1, label))


def reg_art_text(x0, y0, x1, y1, parent, label):
    """Register a text label drawn inside an art layer (ink bbox, absolute
    coords) together with the art box that must fully contain it."""
    art_text.append((x0, y0, x1, y1, parent, label))


def overlap(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

# ---------------------------------------------------------------- art
def art_balloon(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    lay = Image.new("RGB", (w, h), (176, 214, 235))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, h - 26, w, h], fill=(90, 100, 110))          # skyline base
    for bx, bw, bh in [(8, 26, 14), (40, 18, 20), (62, 30, 10), (96, 20, 18),
                       (120, 26, 12), (150, 18, 22), (172, 30, 10),
                       (206, 20, 16), (230, 26, 12), (258, 18, 20)]:
        d.rectangle([bx, h - 26 - bh, bx + bw, h - 26], fill=(70, 80, 92))
    for cx, cy, rx, ry, col in [(52, 42, 26, 32, (198, 52, 52)),
                                (140, 36, 30, 36, (52, 92, 198)),
                                (228, 46, 24, 30, (232, 160, 40))]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)
        d.ellipse([cx - rx + 7, cy - ry + 6, cx + rx - 7, cy + ry - 6],
                  outline=(255, 255, 255), width=2)
        d.line([cx, cy + ry, cx - 6, h - 26], fill=(60, 60, 60), width=2)
        d.line([cx, cy + ry, cx + 6, h - 26], fill=(60, 60, 60), width=2)
    # "100TH" badge: navy chip fully inside the art box (12px clear of the
    # top edge, 6px of the left edge). The old label sat at y=4 with no
    # margin and its ascenders read as sliced at the art-box edge, so it
    # now rides on its own chip with a registered ink bbox (see check f).
    lf = F(13, True)
    d.rectangle([6, 12, 62, 30], fill=(14, 42, 71))
    d.text((10, 15), "100TH", font=lf, fill=(255, 255, 255))
    bb = d.textbbox((10, 15), "100TH", font=lf)
    reg_art_text(x0 + bb[0], y0 + bb[1], x0 + bb[2], y0 + bb[3], box,
                 "hero1 100TH")
    return lay


def art_tanker(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    lay = Image.new("RGB", (w, h), (120, 150, 180))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, w, 52], fill=(196, 205, 214))              # smoke sky
    d.rectangle([0, 58, w, h], fill=(24, 58, 96))                # sea
    for wx in range(0, w, 26):
        d.arc([wx, 62, wx + 26, 74], 0, 180, fill=(150, 185, 215), width=2)
    d.polygon([(18, 58), (262, 58), (250, 84), (30, 84)], fill=(20, 20, 20))
    d.rectangle([196, 34, 236, 58], fill=(40, 40, 40))           # superstructure
    d.rectangle([200, 40, 208, 48], fill=(232, 200, 90))
    d.rectangle([214, 40, 222, 48], fill=(232, 200, 90))
    for fx, fy, fs in [(60, 30, 16), (96, 22, 20), (140, 32, 14), (176, 26, 12)]:
        d.polygon([(fx - fs, 58), (fx, fy), (fx + fs, 58)],
                  fill=(240, 120, 30))
        d.polygon([(fx - fs // 2, 58), (fx, fy + 12), (fx + fs // 2, 58)],
                  fill=(250, 200, 60))
    for mx, my in [(36, 92), (268, 92)]:
        d.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(30, 30, 30),
                  outline=(255, 255, 255), width=1)
        d.line([mx - 9, my, mx + 9, my], fill=(255, 255, 255), width=1)
        d.line([mx, my - 9, mx, my + 9], fill=(255, 255, 255), width=1)
    return lay


def art_chart(box):
    x0, y0, x1, y1 = box
    w, h = x1 - x0, y1 - y0
    lay = Image.new("RGB", (w, h), (226, 240, 228))
    d = ImageDraw.Draw(lay)
    d.rectangle([0, 0, w, h], fill=(226, 240, 228))
    for gy in (24, 48, 72):
        d.line([34, gy, w - 8, gy], fill=(200, 214, 202), width=1)
    pts = [(36, 78), (70, 70), (104, 74), (138, 58), (172, 62),
           (206, 44), (240, 30), (268, 18)]
    d.line(pts, fill=(16, 120, 60), width=4)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(16, 120, 60))
    for bx, bh, col in [(44, 18, (150, 60, 60)), (84, 26, (150, 60, 60)),
                        (124, 22, (150, 60, 60)), (164, 34, (16, 120, 60)),
                        (204, 48, (16, 120, 60)), (244, 62, (16, 120, 60))]:
        d.rectangle([bx, 92 - bh, bx + 22, 92], fill=col)
    d.line([34, 92, w - 8, 92], fill=(60, 60, 60), width=2)
    d.line([34, 8, 34, 92], fill=(60, 60, 60), width=2)
    cf = F(12, True)
    d.text((40, 2), "+1.6%", font=cf, fill=(16, 120, 60))
    bb = d.textbbox((40, 2), "+1.6%", font=cf)
    reg_art_text(x0 + bb[0], y0 + bb[1], x0 + bb[2], y0 + bb[3], box,
                 "hero3 +1.6%")
    return lay


ART = {"balloon": art_balloon, "tanker": art_tanker, "chart": art_chart}


def draw_lines(d, lines, x, y, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---------------------------------------------------------------- sections
def render_masthead(d):
    d.rectangle([0, 0, W, 54], fill=NAVY)
    d.rectangle([0, 54, W, 57], fill=(198, 52, 52))
    title = "THE WORLD IN ONE DAY"
    tf = F(30, True)
    d.text((16, 10), title, font=tf, fill=(255, 255, 255))
    reg_text(16, 10, 16 + tw(title, tf), 46, "masthead title")
    d.text((640, 8), "THURSDAY 26 NOVEMBER 2026", font=F(13, True),
           fill=(255, 255, 255))
    d.text((640, 30), "50 STORIES  |  10 REGIONS  |  V127", font=F(11),
           fill=(190, 205, 220))
    reg_text(640, 8, 1008, 46, "masthead date")


def render_datecheck(d):
    d.rectangle([8, 62, 712, 108], fill=(255, 243, 205),
                outline=(180, 140, 20), width=2)
    hf = F(10, True)
    head = "DATE CHECK - THESE ARE NOT 26 NOVEMBER:"
    d.text((16, 66), head, font=hf, fill=(120, 80, 0))
    reg_text(16, 66, 16 + tw(head, hf), 78, "datecheck header")
    f = F(10)
    y = 80
    for ln in DATECHECK:
        assert tw(ln, f) <= 688, "datecheck line too wide: %s" % ln
        d.text((16, y), ln, font=f, fill=INK)
        reg_text(16, y, 16 + tw(ln, f), y + 12, "datecheck line")
        y += 13
    assert y <= 108, "datecheck overflows box"


def render_cards(d):
    cw, ch, gap = 136, 116, 6
    for i, (num, city, tag, head, deck, stat) in enumerate(CARDS):
        cx = 8 + (i % 5) * (cw + gap)
        cy = 116 + (i // 5) * (ch + 8)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=(255, 255, 255),
                    outline=(180, 180, 180), width=1)
        d.rectangle([cx, cy, cx + cw, cy + 4], fill=NAVY)
        kf = F(9, True)
        kick = "%s %s %s" % (num, city, tag)
        assert tw(kick, kf) <= cw - 12, "card kicker too wide: %s" % kick
        d.text((cx + 6, cy + 8), kick, font=kf, fill=NAVY)
        reg_text(cx + 6, cy + 8, cx + 6 + tw(kick, kf), cy + 20,
                 "card %s kicker" % num)
        hf = F(10, True)
        hlines = wrap(head, hf, cw - 12)
        assert 1 <= len(hlines) <= 2, "card %s headline lines %d" % (num, len(hlines))
        y = draw_lines(d, hlines, cx + 6, cy + 22, hf, INK, 13)
        reg_text(cx + 6, cy + 22, cx + cw - 6, y, "card %s headline" % num)
        df = F(9)
        dlines = wrap(deck, df, cw - 12)
        assert 1 <= len(dlines) <= 3, "card %s deck lines %d: %r" % (num, len(dlines), deck)
        y2 = draw_lines(d, dlines, cx + 6, cy + 50, df, MUT, 11)
        reg_text(cx + 6, cy + 50, cx + cw - 6, y2, "card %s deck" % num)
        assert y2 <= cy + 94, "card %s deck overflows stat band" % num
        sf = F(9, True)
        assert tw(stat, sf) <= cw - 12, "card %s stat too wide" % num
        d.rectangle([cx, cy + 96, cx + cw, cy + ch], fill=(238, 238, 238))
        d.text((cx + 6, cy + 101), stat, font=sf, fill=(150, 30, 30))
        reg_text(cx + 6, cy + 101, cx + 6 + tw(stat, sf), cy + 113,
                 "card %s stat" % num)


def render_map(d, land_mask):
    d.rectangle([8, 364, 712, 504], fill=(255, 255, 255),
                outline=(180, 180, 180), width=1)
    hf = F(11, True)
    head = "WHERE IT HAPPENED - 10 PLACES"
    d.text((16, 370), head, font=hf, fill=NAVY)
    reg_text(16, 370, 16 + tw(head, hf), 384, "map header")
    md = ImageDraw.Draw(land_mask)
    # land blobs (map art region x16-440, y390-500)
    md.ellipse([20, 398, 150, 456], fill=255)
    md.ellipse([150, 446, 205, 496], fill=255)
    md.ellipse([210, 396, 285, 436], fill=255)
    md.ellipse([220, 426, 290, 498], fill=255)
    md.polygon([(280, 398), (430, 398), (430, 456), (330, 464),
                (285, 446), (275, 421)], fill=255)
    md.ellipse([355, 471, 415, 498], fill=255)
    d.rectangle([16, 390, 440, 500], fill=SEA)
    d.ellipse([20, 398, 150, 456], fill=LAND)
    d.ellipse([150, 446, 205, 496], fill=LAND)
    d.ellipse([210, 396, 285, 436], fill=LAND)
    d.ellipse([220, 426, 290, 498], fill=LAND)
    d.polygon([(280, 398), (430, 398), (430, 456), (330, 464),
               (285, 446), (275, 421)], fill=LAND)
    d.ellipse([355, 471, 415, 498], fill=LAND)
    reg_art(16, 390, 440, 500, "map art")
    # dots: numbered, red with white number; legend carries the names.
    nf = F(7, True)
    for num, name, px, py in PINS:
        assert land_mask.getpixel((px, py)) == 255, \
            "pin %d %s off land at (%d,%d)" % (num, name, px, py)
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(198, 52, 52),
                  outline=(255, 255, 255), width=1)
        ns = str(num)
        d.text((px - tw(ns, nf) / 2, py - 5), ns, font=nf,
               fill=(255, 255, 255))
    # legend, two columns of five, right of the map art
    lf = F(9, True)
    d.text((448, 390), "MAP KEY - NUMBERS MATCH THE DOTS", font=F(9, True),
           fill=NAVY)
    reg_text(448, 390, 448 + tw("MAP KEY - NUMBERS MATCH THE DOTS", F(9, True)),
             402, "map legend header")
    for i, (num, name, px, py) in enumerate(PINS):
        lx = 448 + (i // 5) * 128
        ly = 408 + (i % 5) * 19
        lab = "%d %s" % (num, name)
        d.ellipse([lx, ly + 1, lx + 9, ly + 10], fill=(198, 52, 52))
        d.text((lx + 13, ly), lab, font=lf, fill=INK)
        reg_text(lx + 13, ly, lx + 13 + tw(lab, lf), ly + 12,
                 "map legend %d" % num)

def render_also(d):
    hf = F(11, True)
    head = "ALSO IN THE NEWS - 37 MORE STORIES"
    d.text((8, 512), head, font=hf, fill=NAVY)
    reg_text(8, 512, 8 + tw(head, hf), 526, "also header")
    d.line([8, 530, 712, 530], fill=NAVY, width=2)
    assert len(ALSO) == 37, "ALSO must be 37 items, got %d" % len(ALSO)
    af = F(9)
    cols = [ALSO[0:13], ALSO[13:25], ALSO[25:37]]
    base = 0
    for ci, col in enumerate(cols):
        cx = 8 + ci * 236
        for ri, item in enumerate(col):
            assert "[C]" in item or "[R]" in item or "[CL]" in item, \
                "ALSO item missing tag: %r" % item
            lines = wrap("\u2022 " + item, af, 228)
            assert len(lines) <= 2, "ALSO item wraps to %d lines: %r" % (len(lines), item)
            assert "\u2026" not in item, "ALSO item truncated: %r" % item
            y = 536 + ri * 26
            y2 = draw_lines(d, lines, cx, y, af, INK, 11)
            reg_text(cx, y, cx + 228, y2, "also %d" % (base + ri + 1))
            assert y2 <= 536 + ri * 26 + 24, "ALSO row overflow"
        base += len(col)
    assert 536 + 12 * 26 + 22 <= 880, "ALSO bottom over timeline"


def render_timeline(d):
    hf = F(11, True)
    head = "THE DAY IN ORDER"
    d.text((8, 886), head, font=hf, fill=NAVY)
    reg_text(8, 886, 8 + tw(head, hf), 900, "timeline header")
    d.line([40, 916, 700, 916], fill=(150, 150, 150), width=2)
    tf = F(8, True)
    lf = F(8)
    boxes = []
    for i, (tm, lab) in enumerate(TIMELINE):
        full = "%s  %s" % (tm, lab)
        assert len(full) <= 28, "timeline item too long: %r" % full
        nx = 90 + i * 110
        d.ellipse([nx - 4, 912, nx + 4, 920], fill=(198, 52, 52))
        d.text((nx - tw(tm, tf) / 2, 902), tm, font=tf, fill=(150, 30, 30))
        w = tw(lab, lf)
        d.text((nx - w / 2, 924), lab, font=lf, fill=INK)
        reg_text(nx - w / 2, 924, nx + w / 2, 935, "timeline %d" % i)
        boxes.append((nx - w / 2, 924, nx + w / 2, 935))
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            assert not overlap(boxes[i], boxes[j]), \
                "timeline labels %d and %d overlap" % (i, j)
        assert boxes[i][1] > 900, "timeline label hits header"


def render_footer(d):
    f = F(9)
    l1 = ("SOURCES: REUTERS  |  AP  |  BBC  |  CNN  |  NPR  |  UKMTO  |  ONS  |  FCC  |  KCNA  |  "
          "ALL EVENTS 26 NOVEMBER 2026 UNLESS NOTED")
    assert tw(l1, f) <= 1008, "footer line 1 too wide"
    d.text((8, 952), l1, font=f, fill=MUT)
    reg_text(8, 952, 8 + tw(l1, f), 964, "footer sources")
    l2 = "[C] CONFIRMED  |  [R] REPORTED  |  [CL] CLAIM / 25 NOV EVENT"
    d.text((8, 970), l2, font=f, fill=MUT)
    reg_text(8, 970, 8 + tw(l2, f), 982, "footer legend")


def render_heroes(img, d):
    for hi, hero in enumerate(HEROES):
        px = 720
        py = 62 + hi * 308
        pw, ph = 296, 300
        d.rectangle([px, py, px + pw, py + ph], fill=(255, 255, 255),
                    outline=(160, 160, 160), width=1)
        d.rectangle([px, py, px + pw, py + 4], fill=hero["color"])
        ax0, ay0, ax1, ay1 = px + 8, py + 10, px + pw - 8, py + 110
        lay = ART[hero["art"]]((ax0, ay0, ax1, ay1))
        img.paste(lay, (ax0, ay0))
        reg_art(ax0, ay0, ax1, ay1, "hero %d art" % (hi + 1))
        # header row: HERO n + city left, tag badge right
        hf = F(10, True)
        htxt = "%s  |  %s" % (hero["num"], hero["city"])
        hx, hy = px + 8, py + 116
        assert tw(htxt, hf) <= 220, "hero header too wide"
        d.text((hx, hy), htxt, font=hf, fill=hero["color"])
        reg_text(hx, hy, hx + tw(htxt, hf), hy + 13, "hero %d header" % (hi + 1))
        tag = hero["tag"]
        bw = tw(tag, hf) + 10
        bx0 = px + pw - 8 - bw
        assert bx0 - (hx + tw(htxt, hf)) >= 4, "hero tag hits header"
        d.rectangle([bx0, hy - 1, bx0 + bw, hy + 13], fill=hero["color"])
        d.text((bx0 + 5, hy), tag, font=hf, fill=(255, 255, 255))
        reg_text(bx0, hy - 1, bx0 + bw, hy + 13, "hero %d tag" % (hi + 1))
        # headline (max 2 lines), deck, WHY, stat bar
        hdf = F(15, True)
        hlines = wrap(hero["head"], hdf, pw - 16)
        assert 1 <= len(hlines) <= 2, "hero %d headline %d lines" % (hi + 1, len(hlines))
        y = draw_lines(d, hlines, px + 8, py + 134, hdf, INK, 18)
        reg_text(px + 8, py + 134, px + pw - 8, y, "hero %d headline" % (hi + 1))
        df = F(10)
        dlines = wrap(hero["deck"], df, pw - 16)
        assert 1 <= len(dlines) <= 3, "hero %d deck %d lines" % (hi + 1, len(dlines))
        y2 = draw_lines(d, dlines, px + 8, py + 172, df, MUT, 13)
        reg_text(px + 8, py + 172, px + pw - 8, y2, "hero %d deck" % (hi + 1))
        wf = F(10)
        wlines = wrap(hero["why"], wf, pw - 16)
        assert 1 <= len(wlines) <= 3, "hero %d WHY %d lines" % (hi + 1, len(wlines))
        assert hero["why"].endswith("."), "hero %d WHY must end complete" % (hi + 1)
        y3 = draw_lines(d, wlines, px + 8, py + 214, wf, INK, 12)
        reg_text(px + 8, py + 214, px + pw - 8, y3, "hero %d WHY" % (hi + 1))
        assert y2 <= py + 211, "hero %d deck runs into WHY" % (hi + 1)
        assert y3 <= py + 252, "hero %d WHY overflows stat bar" % (hi + 1)
        sf = F(10, True)
        assert tw(hero["stat"], sf) <= pw - 16, "hero %d stat too wide" % (hi + 1)
        d.rectangle([px, py + 264, px + pw, py + ph], fill=hero["color"])
        d.text((px + 8, py + 272), hero["stat"], font=sf, fill=(255, 255, 255))
        reg_text(px + 8, py + 272, px + 8 + tw(hero["stat"], sf), py + 286,
                 "hero %d stat" % (hi + 1))

# ---------------------------------------------------------------- checks
def check_forbidden():
    all_text = " ".join(
        [h["head"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"]
         for h in HEROES]
        + [" ".join(c) for c in CARDS] + ALSO + DATECHECK)
    for bad in ["Bangchak", "third senior", "Third senior", "186", "161",
                "720", "Kyiv's Rih", "Kyiv's rih"]:
        assert bad not in all_text, "forbidden string present: %s" % bad
    assert all_text.count("Ras Tanura") <= 1, "Ras Tanura more than once"
    assert all_text.count("Philadelphia") == 1, "Philadelphia must appear once"
    also_text = " ".join(ALSO)
    for stat in ["$93.8", "60 MPH", "100TH", "14 PARTNERS", "+1.6%", "2M BARRELS"]:
        assert stat not in also_text, "hero stat repeated in ALSO: %s" % stat
    for item in ALSO:
        if "25 Nov" in item:
            assert "[CL]" in item, "25 Nov ALSO item must be [CL]: %r" % item


def check_map_pixels(land_mask):
    # (b1) dot-dot distance, per dot centre
    for i in range(len(PINS)):
        for j in range(i + 1, len(PINS)):
            dx = PINS[i][2] - PINS[j][2]
            dy = PINS[i][3] - PINS[j][3]
            assert math.hypot(dx, dy) >= 12, \
                "pins %d and %d too close" % (PINS[i][0], PINS[j][0])
    # (b2) dot centre vs every ink pixel of every map-legend label,
    # measured per letter: render each legend label alone, collect its
    # ink pixels, and demand a clear gap from every dot centre.
    tmp = Image.new("L", (W, H), 0)
    td = ImageDraw.Draw(tmp)
    lf = F(9, True)
    ink_pts = []
    for i, (num, name, px, py) in enumerate(PINS):
        lx = 448 + (i // 5) * 128
        ly = 408 + (i % 5) * 19
        lab = "%d %s" % (num, name)
        td.text((lx + 13, ly), lab, font=lf, fill=255)
        x0, y0 = lx + 13, ly
        x1, y1 = lx + 13 + int(tw(lab, lf)) + 1, ly + 13
        for yy in range(y0, y1):
            for xx in range(x0, x1):
                if tmp.getpixel((xx, yy)):
                    ink_pts.append((xx, yy))
    assert ink_pts, "no legend ink found"
    for num, name, px, py in PINS:
        dmin = min(math.hypot(px - ix, py - iy) for ix, iy in ink_pts)
        assert dmin > 20, "pin %d %s only %.1fpx from legend ink" % (num, name, dmin)


def render():
    assert 3 + len(CARDS) + len(ALSO) == 50, "must total 50 stories"
    assert len(CARDS) == 10 and len(PINS) == 10, "10 cards / 10 regions"
    check_forbidden()
    img = Image.new("RGB", (W, H), (245, 245, 240))
    d = ImageDraw.Draw(img)
    land_mask = Image.new("L", (W, H), 0)
    render_masthead(d)
    render_datecheck(d)
    render_cards(d)
    render_map(d, land_mask)
    render_also(d)
    render_timeline(d)
    render_footer(d)
    render_heroes(img, d)
    # (a) every text box inside the canvas
    for (x0, y0, x1, y1, lab) in text_boxes:
        assert 0 <= x0 and 0 <= y0 and x1 <= W and y1 <= H, \
            "text box out of canvas: %s" % lab
    # (e) ART VS TEKS: zero intersection between any art box and any text box
    for a in art_boxes:
        for t in text_boxes:
            assert not overlap(a, t), \
                "art %s overlaps text %s" % (a[4], t[4])
    # (f) ART-INTERNAL LABELS: every text drawn on an art layer must lie
    # fully inside its own art box, with >=2px clear of every edge, so no
    # ascender can ever read as sliced at the box edge (b131 "100TH").
    # The ink bbox is measured with textbbox, not the draw origin.
    assert art_text, "no art-internal labels registered"
    for (x0, y0, x1, y1, parent, lab) in art_text:
        assert parent[0] + 2 <= x0 and parent[1] + 2 <= y0 \
            and x1 <= parent[2] - 2 and y1 <= parent[3] - 2, \
            "art label %s escapes its art box: ink (%d,%d)-(%d,%d) vs box %s" \
            % (lab, x0, y0, x1, y1, parent)
    check_map_pixels(land_mask)
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    assert size <= 1048576, "entry.png over 1 MiB: %d" % size
    import hashlib
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    print("entry.png %dx%d %d bytes sha256 %s" % (W, H, size, sha))
    print("stories 50 (3 hero + 10 cards + 37 ALSO), regions 10, layout V127")
    return sha, size


if __name__ == "__main__":
    render()
