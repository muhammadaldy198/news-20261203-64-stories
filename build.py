#!/usr/bin/env python3
"""Render the 3 December 2026 one-page world news broadsheet (1024x1024)."""
from PIL import Image, ImageDraw, ImageFont
import math, os

W = H = 1024
PAPER = (247, 243, 232); INK = (24, 28, 38); NAVY = (13, 34, 64)
RED = (178, 34, 34); ORANGE = (214, 96, 24); TEAL = (0, 105, 110)
GREEN = (22, 122, 62); BLUE = (28, 82, 160); GOLD = (176, 124, 22)
GREY = (92, 96, 104); LINE = (176, 170, 156); CARD = (255, 253, 247)
F = "/usr/share/fonts/truetype/"
def font(name, size):
    paths = {
        "serif": F + "liberation/LiberationSerif-Bold.ttf",
        "serif_i": F + "liberation/LiberationSerif-Italic.ttf",
        "sans": F + "liberation/LiberationSans-Regular.ttf",
        "sans_b": F + "liberation/LiberationSans-Bold.ttf",
        "cond": F + "noto/NotoSans-Condensed.ttf",
        "cond_b": F + "noto/NotoSans-CondensedBold.ttf",
    }
    return ImageFont.truetype(paths[name], size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, fnt, fill=INK, anchor="la"):
    d.text((x, y), s, font=fnt, fill=fill, anchor=anchor)
def width(s, fnt):
    return d.textlength(s, font=fnt)
def wrap(s, fnt, maxw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if width(trial, fnt) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def block(x, y, s, fnt, maxw, leading, fill=INK, max_lines=9):
    for i, ln in enumerate(wrap(s, fnt, maxw)[:max_lines]):
        text(x, y + i * leading, ln, fnt, fill)
    return y + min(len(wrap(s, fnt, maxw)), max_lines) * leading
def badge(x, y, label, color, align_right=False):
    fnt = font("cond_b", 10); tw = width(label, fnt) + 12
    if align_right: x -= tw
    d.rounded_rectangle([x, y, x + tw, y + 15], 3, fill=color)
    text(x + tw / 2, y + 2, label, fnt, (255, 255, 255), "ma")
    return tw
def pin(x, y, n, color=RED, r=11):
    d.ellipse([x - r, y - r, x + r, y + r], fill=color, outline=(255, 255, 255), width=2)
    text(x, y - 7, str(n), font("sans_b", 11 if n < 10 else 9), (255, 255, 255), "ma")
def chip(x, y, label, color=RED):
    fnt = font("cond_b", 11); tw = width(label, fnt) + 14
    d.rounded_rectangle([x - tw, y, x, y + 17], 3, fill=color)
    text(x - tw / 2, y + 2, label, fnt, (255, 255, 255), "ma")

# ---------- scenes (all drawn in code, no photographs) ----------
def scene(kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(222, 231, 238))
    if kind == "mall":
        d.rectangle([x, y + h - 14, x + w, y + h], fill=(120, 116, 108))
        d.rectangle([x + 14, y + 20, x + w - 62, y + h - 14], fill=(232, 236, 240), outline=GREY)
        for r in range(2):
            for i in range(6):
                d.rectangle([x + 28 + i * 38, y + 32 + r * 16, x + 52 + i * 38, y + 42 + r * 16], fill=(90, 130, 165))
        d.polygon([(x + w - 105, y + 24), (x + w - 55, y + 8), (x + w - 38, y + 30), (x + w - 80, y + 38)], fill=(70, 70, 74))
        for i, c in enumerate([(230, 90, 20), (245, 150, 30), (200, 50, 20)]):
            d.polygon([(x + w - 92 + i * 16, y + 40), (x + w - 78 + i * 16, y + 14 - i * 3), (x + w - 64 + i * 16, y + 40)], fill=c)
        text(x + 34, y + 24, "OASIS", font("cond_b", 11), NAVY)
        d.rectangle([x + 26, y + h - 22, x + 58, y + h - 13], fill=RED)
        d.ellipse([x + 38, y + h - 16, x + 48, y + h - 6], fill=INK); d.ellipse([x + 62, y + h - 16, x + 72, y + h - 6], fill=INK)
    elif kind == "heat":
        d.rectangle([x, y, x + w, y + h], fill=(24, 38, 74))
        vals = [0.25, 0.32, 0.38, 0.45, 0.52, 0.58, 0.66, 0.74, 0.84, 0.97]
        bw = (w - 70) / len(vals)
        for i, v in enumerate(vals):
            bh = v * (h - 22); c = (240, 120, 50) if i < 8 else (225, 55, 40)
            d.rectangle([x + 14 + i * bw, y + h - 12 - bh, x + 14 + (i + 1) * bw - 3, y + h - 12], fill=c)
        yy = y + h - 12 - 0.82 * (h - 22)
        for xx in range(int(x + 10), int(x + w - 58), 10):
            d.line([xx, yy, xx + 6, yy], fill=(255, 210, 90), width=2)
        text(x + 38, yy - 15, "2C LINE", font("cond_b", 10), (255, 210, 90))
        d.ellipse([x + w - 42, y + h - 30, x + w - 24, y + h - 12], fill=(225, 55, 40))
        d.rectangle([x + w - 37, y + 12, x + w - 29, y + h - 24], fill=(225, 55, 40))
    elif kind == "seats":
        d.rectangle([x + 16, y + h - 18, x + w - 150, y + h - 12], fill=(150, 120, 80))
        d.polygon([(x + 30, y + h - 18), (x + 78, y + 18), (x + 126, y + h - 18)], fill=(222, 205, 170), outline=GREY)
        for i in range(4): d.rectangle([x + 48 + i * 20, y + 34, x + 56 + i * 20, y + h - 18], fill=(180, 155, 105))
        cx, cy = x + w - 78, y + h - 10
        cols = [RED, ORANGE, GOLD, GREEN, TEAL, BLUE, (110, 70, 160)]
        for row in range(4):
            r = 26 + row * 13; n = 9 + row * 4
            for i in range(n):
                a = math.pi * (i / (n - 1))
                px, py = cx - r * math.cos(a), cy - r * math.sin(a) * 0.82
                d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=cols[(i + row) % len(cols)])
    elif kind == "tower":
        d.rectangle([x, y, x + w, y + h], fill=(30, 42, 72))
        d.rectangle([x + w * 0.42, y + 10, x + w * 0.62, y + h], fill=(150, 165, 185))
        for r in range(4):
            for c in range(3): d.rectangle([x + w * 0.45 + c * 12, y + 16 + r * 11, x + w * 0.45 + c * 12 + 7, y + 22 + r * 11], fill=(255, 214, 120))
        d.line([x + 12, y + 8, x + w * 0.5, y + 22], fill=(255, 170, 70), width=3)
        d.ellipse([x + w * 0.48, y + 16, x + w * 0.58, y + 30], fill=(245, 130, 40))
        for i in range(7): d.ellipse([x + w * 0.55 + i * 9, y + 12 + (i % 3) * 7, x + w * 0.55 + i * 9 + 5, y + 17 + (i % 3) * 7], fill=(255, 190, 90))
    elif kind == "train":
        d.rectangle([x, y + h - 12, x + w, y + h], fill=(105, 100, 92))
        d.rectangle([x + 12, y + 16, x + w - 12, y + h - 14], fill=(34, 92, 62), outline=INK)
        d.rectangle([x + 12, y + 16, x + w - 12, y + 24], fill=RED)
        for i in range(6): d.rectangle([x + 24 + i * 28, y + 28, x + 42 + i * 28, y + 38], fill=(210, 228, 238))
        d.ellipse([x + w / 2 - 10, y + 4, x + w / 2 + 10, y + 20], fill=(255, 255, 255), outline=RED)
        text(x + w / 2, y + 6, "*", font("sans_b", 13), RED, "ma")
    elif kind == "flood":
        for i, (px, ph) in enumerate([(0, 34), (55, 46), (115, 38), (165, 30)]):
            d.polygon([(x + px, y + h - 12), (x + px + 42, y + h - 12 - ph), (x + px + 84, y + h - 12)], fill=(105, 125, 140))
            d.polygon([(x + px + 32, y + h - 12 - ph + 12), (x + px + 42, y + h - 12 - ph), (x + px + 52, y + h - 12 - ph + 12)], fill=(255, 255, 255))
        d.rectangle([x, y + h - 13, x + w, y + h], fill=(58, 118, 170))
        for i in range(8): d.arc([x + 8 + i * 24, y + h - 16, x + 28 + i * 24, y + h - 6], 180, 360, fill=(190, 225, 250), width=2)
    elif kind == "tents":
        d.rectangle([x, y, x + w, y + h], fill=(198, 214, 226))
        for i in range(14):
            xx = x + 10 + (i % 7) * 27; yy = y + 8 + (i // 7) * 18
            d.line([xx, yy, xx - 4, yy + 9], fill=(70, 110, 160), width=2)
        for i in range(4):
            tx = x + 14 + i * 46
            d.polygon([(tx, y + h - 10), (tx + 20, y + h - 30), (tx + 40, y + h - 10)], fill=(238, 238, 232), outline=GREY)
        d.rectangle([x, y + h - 11, x + w, y + h], fill=(70, 125, 175))
    elif kind == "flag":
        d.rectangle([x + 18, y + h - 16, x + w - 18, y + h - 10], fill=(150, 120, 80))
        for i in range(5): d.rectangle([x + 34 + i * 32, y + 24, x + 42 + i * 32, y + h - 16], fill=(205, 190, 160))
        d.polygon([(x + 22, y + 24), (x + w / 2, y + 8), (x + w - 22, y + 24)], fill=(190, 165, 120))
        for i, c in enumerate([GREEN, GOLD, RED]):
            d.rectangle([x + w / 2 - 27, y + 26 + i * 7, x + w / 2 + 27, y + 33 + i * 7], fill=c)
        d.ellipse([x + w / 2 - 7, y + 29, x + w / 2 + 7, y + 43], fill=BLUE)
    elif kind == "jobs":
        vals = [0.85, 0.78, 0.8, 0.7, 0.66, 0.6, 0.55, 0.46, 0.38]
        bw = (w - 36) / len(vals)
        for i, v in enumerate(vals):
            bh = v * (h - 18)
            d.rectangle([x + 14 + i * bw, y + h - 10 - bh, x + 14 + (i + 1) * bw - 4, y + h - 10], fill=GREEN if i < 8 else RED)
        d.line([x + 12, y + 8, x + w - 18, y + h - 24], fill=RED, width=2)
    elif kind == "visa":
        d.rectangle([x, y, x + w, y + h], fill=(24, 48, 110))
        cx, cy = x + 52, y + h / 2
        for i in range(12):
            a = 2 * math.pi * i / 12; px, py = cx + 30 * math.cos(a), cy + 20 * math.sin(a)
            text(px, py - 7, "*", font("sans_b", 14), (255, 205, 60), "ma")
        d.rounded_rectangle([x + 105, y + 10, x + w - 18, y + h - 10], 4, fill=(245, 242, 235))
        d.ellipse([x + 128, y + 14, x + 162, y + h - 14], outline=RED, width=4)
        d.line([x + 132, y + h - 18, x + 158, y + 18], fill=RED, width=4)
    elif kind == "chip":
        d.rectangle([x, y, x + w, y + h], fill=(18, 52, 44))
        d.rounded_rectangle([x + w / 2 - 34, y + 9, x + w / 2 + 34, y + h - 9], 5, fill=(24, 90, 66), outline=(120, 220, 170), width=2)
        text(x + w / 2, y + h / 2 - 13, "AI", font("sans_b", 24), (220, 255, 235), "ma")
        for i in range(6):
            xx = x + w / 2 - 28 + i * 11
            d.line([xx, y + 9, xx, y + 2], fill=(120, 220, 170), width=2)
            d.line([xx, y + h - 9, xx, y + h - 2], fill=(120, 220, 170), width=2)
    elif kind == "nuclear":
        d.rectangle([x, y, x + w, y + h], fill=(238, 226, 205))
        cx = x + w * 0.38
        d.polygon([(cx - 26, y + h - 8), (cx, y + 6), (cx + 26, y + h - 8), (cx + 10, y + h - 8), (cx, y + 26), (cx - 10, y + h - 8)], fill=(96, 78, 66))
        d.line([cx - 18, y + h - 22, cx + 18, y + h - 22], fill=(96, 78, 66), width=3)
        ax, ay = x + w * 0.72, y + h / 2
        for ang in (0, 60, 120):
            d.ellipse([ax - 30, ay - 11, ax + 30, ay + 11], outline=BLUE, width=2)
        d.ellipse([ax - 5, ay - 5, ax + 5, ay + 5], fill=RED)
    elif kind == "space":
        d.rectangle([x, y, x + w, y + h], fill=(10, 18, 44))
        for i in range(26):
            px = x + (i * 37) % int(w); py = y + (i * 19) % int(h)
            d.ellipse([px, py, px + 2, py + 2], fill=(255, 255, 255))
        d.ellipse([x + 18, y + h - 34, x + 92, y + h + 26], fill=(58, 118, 190))
        d.arc([x + 8, y + 8, x + w - 30, y + h + 18], 300, 80, fill=(150, 200, 240), width=2)
        sx, sy = x + w - 62, y + 18
        d.rectangle([sx - 26, sy + 6, sx - 8, sy + 16], fill=(70, 110, 190))
        d.rectangle([sx + 8, sy + 6, sx + 26, sy + 16], fill=(70, 110, 190))
        d.ellipse([sx - 8, sy, sx + 8, sy + 22], fill=(225, 228, 232), outline=GREY)

# ---------- story data: 12 drawn + map, then 51 briefs = 64 stories ----------
# (scene, kicker, headline, body, why, source, status, chip)
HERO = [
 ("mall", "UKRAINE - WAR - KYIV", "Russian strike hits Kyiv mall, killing five",
  "Daytime drone hit Obolon's Oasis mall after an all-clear; 31+ hurt, metro shut.",
  "Third straight day of daylight strikes on the capital.", "AP - Kyiv Post", "CONFIRMED", "5 KILLED"),
 ("heat", "GLOBAL - CLIMATE", "November first month past 2C of warming",
  "Preliminary Copernicus data: November 2.05C above pre-industrial, a monthly record.",
  "One month is not the Paris average; the margin keeps shrinking.", "AFP - Copernicus", "OFFICIAL", "+2.05C"),
 ("seats", "INDIA - PARLIAMENT - NEW DELHI", "India votes to grow lower house to 850 seats",
  "Upper house passed it 177-65; Lok Sabha may rise 543 to 850, a third for women.",
  "State legislatures must still ratify the redrawn map.", "BBC - The Hindu", "CONFIRMED", "177-65"),
]
SMALL = [
 ("tower", "SAUDI - WAR - RIYADH", "Houthi missile debris hits Riyadh tower",
  "Debris from an intercepted missile fell at 01:59, hurting four.", "AFP - Saudi Civil Defence", "OFFICIAL", "4 HURT"),
 ("train", "CHINA - NORTH KOREA", "Kim Jong Un wraps three-day China visit",
  "Tours Tianjin port and a factory, then boards his armoured train.", "AP - Yonhap", "CONFIRMED", "VISIT ENDS"),
 ("flood", "NEPAL - DISASTER", "Nepal declares 3,915 flood missing dead",
  "3,292 Nepalis, 623 foreigners from August floods; families can claim aid.", "AP - CNN", "OFFICIAL", "3,915 DEAD"),
 ("tents", "GAZA - HUMANITARIAN", "Winter storm floods 67 Gaza tent camps",
  "Rain hit 4,902 displaced families; a boy of five drowned.", "Anadolu - Reuters", "REPORTED", "4,902 FAMILIES"),
 ("flag", "ETHIOPIA - POLITICS - ADDIS ABABA", "Ethiopia votes to turn presidential",
  "Both houses back executive presidency; Abiy set for April 2027.", "Reuters - AP", "CONFIRMED", "NEW SYSTEM"),
 ("jobs", "US - ECONOMY - WASHINGTON", "US jobless claims fall to lowest since 1969",
  "Weekly filings fell to 181,000 in a tight labour market.", "US Labor Dept", "OFFICIAL", "181,000"),
 ("visa", "EUROPE - DIPLOMACY - BRUSSELS", "EU ministers agree to curb Russian visas",
  "Eight-step plan cuts non-essential Russian travel to a minimum.", "EU Council", "OFFICIAL", "8 STEPS"),
 ("chip", "US - TECH - WASHINGTON", "US Senate questions Nvidia chief on chips",
  "Huang vows probe into China chip diversion; warns bans aid rivals.", "US Senate - AP", "OFFICIAL", "CHIP PROBE"),
 ("nuclear", "EUROPE - DEFENCE - PARIS", "Denmark joins France nuclear deterrence",
  "Frederiksen signs pact with Macron; no warheads hosted.", "Reuters", "CONFIRMED", "NUCLEAR PACT"),
 ("space", "SPACE - SCIENCE", "NASA Europa Clipper completes Earth flyby",
  "Passed 3,200 km off Africa at 20:14 UTC, bound for Jupiter.", "NASA", "OFFICIAL", "20:14 UTC"),
]
BRIEFS = [
 ("Serbia", "arrests two Russians in $294m crypto case", "Reuters", 2),
 ("Global", "WMO: El Nino strongest on record since 1950", "WMO", 1),
 ("Markets", "Bitcoin plunges 14% at worst, near $50,800", "Bloomberg", 0),
 ("Seoul", "Kim Keon Hee five-year jail term made final", "AP", 0),
 ("DR Congo", "rebels force 1,725 to flee to Burundi", "IRC", 2),
 ("Brazil", "Congress enacts sweeping security law", "Wash. Post", 0),
 ("Australia", "M5.3 quake shakes Mackay coast", "Geosci. Aust.", 1),
 ("Venezuela", "Gonzalez flies home from exile", "AP", 0),
 ("Saudi base", "Syria navy chief among 4 officers killed", "Reports", 2),
 ("Papua", "mob violence kills at least 17 people", "AP", 2),
 ("Pakistan", "roadside bomb kills four in northwest", "Reports", 2),
 ("Washington", "Trump clears Syria for US military aid", "Guardian", 0),
 ("Gaza force", "500 troops could deploy within 60 days", "AP", 0),
 ("Israel", "Eisenkot bloc gains six lawmakers", "Anadolu", 0),
 ("Lebanon", "Hezbollah supporters clash in Beirut", "Guardian", 0),
 ("Iran", "mine alleged at Hormuz; US doubts claim", "CBS", 3),
 ("Haiti", "forces retake Carrefour power plant", "Wash. Post", 0),
 ("EU-Meta", "Commission faults Meta over AI scam ads", "EU Comm.", 1),
 ("Markets", "Nasdaq +0.3%, Dow -0.2% at close", "Nasdaq", 1),
 ("Japan", "yen breaches 161 per dollar; FX talks held", "Treasury", 1),
 ("Oil", "Brent falls 2.5% to $92.94 on US supply", "Rigzone", 0),
 ("Chess", "Game 8 drawn; Sindarov leads 5-3", "FIDE", 1),
 ("Argentina", "BHP, Lundin OK $8.7bn copper mine", "BHP", 1),
 ("Malaysia", "court acquits ex-PM Muhyiddin of sedition", "The Star", 0),
 ("Sudan", "19m acutely hungry, UN warns", "UN", 1),
 ("Yemen", "drone kills four children in Lahij tent", "Al Jazeera", 2),
 ("Tatarstan", "Ukraine drones hit Taneco refinery", "Kyiv Indep.", 2),
 ("Russia", "claims 918 Ukrainian drones downed", "Claim", 3),
 ("Berlin", "Germany summons Russian envoy", "Reuters", 0),
 ("Vatican", "panel: many nuns, friars abused", "Guardian", 0),
 ("US policy", "Trump signs permitting overhaul", "Guardian", 0),
 ("Paris", "Le Pen vows to revoke Palestine move", "Reports", 2),
 ("Lugano", "OSCE ministers meet, split on Ukraine", "Reuters", 0),
 ("Belgrade", "two Russians held in crypto-laundering raid", "Reports", 2),
 ("Plesetsk", "Soyuz lofts Russia's Rassvet satellites", "TASS", 1),
 ("Jerusalem", "Bennett MPs split to court Eisenkot", "Al Jazeera", 0),
 ("Tel Aviv", "Flydubai flights to Israel resume", "Reports", 2),
 ("Khartoum", "Sudan hails UAE exit from the Quad", "allAfrica", 0),
 ("Pretoria", "Ramaphosa: coalition fate up to DA", "News24", 0),
 ("Dhaka", "Hasina to return; arrest warned", "TBS News", 2),
 ("Sylhet", "mall fire kills one, injures about 15", "Daily Star", 2),
 ("UNESCO", "N. Korea taekwondo on heritage list", "AFP", 1),
 ("Jakarta", "Prabowo claims $200bn rare-earth find", "Reports", 3),
 ("Sydney", "record December heat passes 41C", "Reports", 2),
 ("Canberra", "ASIO warns of copycat threat at Hanukkah", "ABC", 1),
 ("Mexico", "four mayors held in extortion sweep", "Bloomberg", 0),
 ("Ottawa", "Canada will miss 2030 climate target", "CBC", 1),
 ("IUCN", "Arabian oryx recover on Red List", "IUCN", 1),
 ("Ohio", "recount starts after 2,567 ballots missed", "AP", 1),
 ("Bahamas", "Tiger Woods back with a 77", "Reuters", 0),
 ("Lima", "7,000-year-old Chancay burials unearthed", "AFP", 0),
]
STATUS = [("CONFIRMED", GREEN), ("OFFICIAL", BLUE), ("REPORTED", ORANGE), ("CLAIM", (130, 70, 160))]

# ---------- masthead ----------
d.rectangle([0, 0, W, 25], fill=NAVY)
text(14, 5, "THE WORLD IN ONE DAY", font("cond_b", 13), (255, 214, 120))
text(1010, 5, "64 DATED STORIES - 14 REGIONS - 13 DRAWN SCENES + MAP - SOURCED - TIMES UTC",
     font("cond_b", 12), (255, 255, 255), "ra")
text(14, 29, "Thursday 3 December 2026", font("serif", 51), NAVY)
text(16, 86, "Kyiv mall strike kills five - November past 2C - India backs 850-seat house - Ethiopia turns presidential",
     font("serif_i", 15), RED)
# mini pinned map, masthead right
mx, my, mw, mh = 742, 30, 268, 76
d.rounded_rectangle([mx, my, mx + mw, my + mh], 4, fill=(228, 236, 240), outline=LINE)
text(mx + 8, my + 4, "WHERE IT HAPPENED", font("cond_b", 10), NAVY)
text(mx + mw - 8, my + 4, "PINS 1-13", font("cond_b", 10), GREY, "ra")
# dotted continents (rough lon/lat blobs)
blobs = [(28,34,52,20),(48,54,26,18),(118,26,44,16),(128,44,34,24),(168,24,58,18),
         (190,46,30,16),(224,52,30,14),(150,62,18,10)]
for bx, by, bw2, bh2 in blobs:
    for gx in range(0, bw2, 6):
        for gy in range(0, bh2, 6):
            if ((gx - bw2/2)/(bw2/2))**2 + ((gy - bh2/2)/(bh2/2))**2 < 0.92:
                d.ellipse([mx+bx+gx, my+by+gy, mx+bx+gx+3, my+by+gy+3], fill=(150, 175, 150))
pins = [(138,28),(128,62),(198,44),(158,44),(218,34),(202,40),(146,48),(136,58),(52,34),(124,30),(42,38),(120,32),(240,66)]
for i, (px, py) in enumerate(pins, 1):
    d.ellipse([mx+px-7, my+py-7, mx+px+7, my+py+7], fill=RED, outline=(255,255,255), width=1)
    text(mx+px, my+py-5, str(i), font("sans_b", 8), (255,255,255), "ma")

# numbers strip
ny = 108
d.line([14, ny, 1010, ny], fill=RED, width=2)
nums = [("5", "killed in Kyiv strikes Thu"), ("+2.05C", "November above pre-industrial"),
        ("550>850", "India seat cap backed 177-65"), ("181,000", "US jobless filings, 1969 low"),
        ("4,902", "Gaza families hit by flooding"), ("3,915", "Nepal missing declared dead")]
text(14, ny + 6, "THURSDAY", font("cond_b", 12), RED); text(14, ny + 20, "IN NUMBERS", font("cond_b", 12), RED)
for i, (big, small) in enumerate(nums):
    x = 108 + i * 152
    text(x, ny + 3, big, font("serif", 27), NAVY)
    block(x, ny + 34, small, font("cond", 11), 142, 12, GREY, 2)
    if i: d.line([x - 10, ny + 6, x - 10, ny + 46], fill=LINE)
# timeline strip
ty = 160
d.rectangle([14, ty, 1010, ty + 19], fill=NAVY)
text(22, ty + 3, "THURSDAY IN UTC", font("cond_b", 11), (255, 214, 120))
tl = "01:59 Riyadh debris   -   02:21 Mackay quake   -   morning Kyiv mall hit   -   India vote 177-65   -   15:00 Huang at Senate   -   20:14 Clipper flyby"
text(512, ty + 3, tl, font("cond_b", 12), (255, 255, 255), "ma")

def card(x, y, w, h, n, data, hero=False):
    d.rounded_rectangle([x, y, x + w, y + h], 5, fill=CARD, outline=LINE, width=1)
    sh = 68 if hero else 48
    scene(data[0], x + 1, y + 1, w - 2, sh)
    pin(x + 16, y + 16, n)
    chip(x + w - 8, y + 7, data[-1], RED if n in (1, 4, 6) else NAVY)
    yy = y + sh + 5
    text(x + 9, yy, data[1], font("cond_b", 11), RED); yy += 15
    hf = font("serif", 19 if hero else 15)
    yy = block(x + 9, yy, data[2], hf, w - 18, 20 if hero else 17, INK, 2 if hero else 3)
    bf = font("cond", 12 if hero else 11.5)
    yy = block(x + 9, yy + 1, data[3], bf, w - 18, 13, (52, 56, 66), 3 if hero else 3)
    if hero:
        yy = block(x + 9, yy + 1, "WHY IT MATTERS: " + data[4], font("cond", 11.5), w - 18, 12, GREY, 2)
        src, st = data[5], data[6]
    else:
        src, st = data[4], data[5]
    text(x + 9, y + h - 17, "3 Dec - " + src, font("cond", 10.5), GREY)
    col = dict(STATUS)[st]
    badge(x + w - 9, y + h - 18, st, col, align_right=True)

hy, hh = 185, 200
for i, data in enumerate(HERO):
    card(14 + i * 335, hy, 328, hh, i + 1, data, hero=True)
sy, sh2 = 391, 154
for r in range(2):
    for c in range(5):
        idx = r * 5 + c
        if idx >= len(SMALL): break
        card(14 + c * 201, sy + r * (sh2 + 6), 195, sh2, 4 + idx, SMALL[idx])

# briefs
by = 711
d.rectangle([14, by, 1010, by + 20], fill=NAVY)
text(22, by + 3, "ALSO ON THURSDAY 3 DECEMBER", font("cond_b", 12), (255, 255, 255))
text(1002, by + 3, "51 MORE STORIES - EACH SOURCED - SQUARE = HOW SURE", font("cond_b", 11), (255, 214, 120), "ra")
cols, rows = 3, 17
colw = 996 / cols
for i, (place, what, src, st) in enumerate(BRIEFS):
    col, row = divmod(i, rows)
    x = 14 + col * colw; y = by + 24 + row * 12.6
    text(x + 2, y, str(14 + i), font("cond_b", 11), RED)
    d.rectangle([x + 24, y + 3, x + 31, y + 10], fill=STATUS[st][1])
    label = place + ": " + what
    fnt = font("cond", 11.5)
    while width(label, fnt) > colw - 52 - width(src.upper(), font('cond_b', 8.5)) and len(label) > 10:
        label = label[:-2]
    text(x + 35, y, label, fnt, INK)
    text(x + colw - 12, y + 1, src.upper(), font("cond_b", 8.5), GREY, "ra")

# date check + footer
dy = 954
d.rounded_rectangle([14, dy, 1010, dy + 30], 4, fill=(253, 238, 226), outline=ORANGE, width=1)
text(22, dy + 3, "DATE CHECK - NOT 3 DEC:", font("cond_b", 11.5), RED)
text(172, dy + 3, "29 Nov Spain vote - 30 Nov Duterte trial - 1 Dec Buffett dies, Mauritania boat, Estonia crossings shut - 2 Dec Kyiv 24 dead, MLB lockout",
     font("cond", 11.5), INK)
text(22, dy + 17, "Excluded above; November 2.05C is a monthly figure released 3 Dec. Every numbered story happened or first broke Thu 3 Dec 2026 (any time zone).",
     font("cond", 11), GREY)
fy = 990
for i, (label, col) in enumerate(STATUS):
    badge(14 + i * 150, fy, label, col)
    note = ["2+ outlets", "agency / data", "one outlet / tally", "unverified"][i]
    text(14 + i * 150 + width(label, font("cond_b", 10)) + 18, fy + 2, note, font("cond", 10.5), GREY)
text(1010, fy + 2, "Scenes are drawings, not photographs.", font("cond", 10.5), GREY, "ra")

os.makedirs(os.path.dirname(os.path.abspath(__file__)), exist_ok=True)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, os.path.getsize(out), "stories", 13 + len(BRIEFS))
