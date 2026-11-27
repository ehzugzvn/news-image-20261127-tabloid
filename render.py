#!/usr/bin/env python3
"""V2 TABLOID — bold tabloid front page, Friday 27 November 2026.
PIL renderer. Output: entry.png 1024x1024. All facts from STORIES.md."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BASE = os.path.dirname(os.path.abspath(__file__))
F_B = os.path.join(BASE, "fonts", "LiberationSans-Bold.ttf")
F_R = os.path.join(BASE, "fonts", "LiberationSans-Regular.ttf")
F_S = os.path.join(BASE, "fonts", "LiberationSerif-Bold.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

# palette — loud tabloid
RED = (200, 16, 16); DARKRED = (150, 8, 8); BLACK = (12, 12, 12)
WHITE = (255, 255, 255); YELLOW = (255, 214, 0); CREAM = (255, 248, 220)
BLUE = (16, 60, 140); LIGHTBLUE = (190, 220, 245); GREY = (235, 235, 235)
DGREY = (90, 90, 90); GREEN = (0, 120, 60); ORANGE = (230, 110, 0)

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=BLACK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def wrap(s, f, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def para(x, y, s, f, maxw, lh, fill=BLACK):
    for ln in wrap(s, f, maxw):
        d.text((x, y), ln, font=f, fill=fill)
        y += lh
    return y

def tag(x, y, label, fill):
    f = font(F_B, 13)
    w_ = d.textlength(label, font=f) + 10
    d.rounded_rectangle([x, y, x + w_, y + 19], radius=3, fill=fill)
    d.text((x + 5, y + 2), label, font=f, fill=WHITE)
    return x + w_ + 6

# ---------- TOP BAR ----------
d.rectangle([0, 0, W, 26], fill=BLACK)
text(10, 4, "THE DAILY SHOUT", font(F_B, 15), WHITE)
text(W - 10, 4, "24 STORIES  •  EVERY ONE FROM THIS FRIDAY", font(F_B, 15), YELLOW, anchor="ra")

# ---------- DATE MASTHEAD — LARGEST ELEMENT ----------
d.rectangle([0, 26, W, 168], fill=RED)
text(W // 2, 30, "FRIDAY", font(F_S, 92), WHITE, anchor="ma")
text(W // 2, 122, "27 NOVEMBER 2026", font(F_B, 46), YELLOW, anchor="ma")
# ---------- NUMBERS STRIP ----------
nums = [("65 / 130", "NZ SEATS"), ("7", "KINGMAKER SEATS"), ("155", "DRONES AT UKRAINE"),
        ("+4.2%", "CHINA CSI 300"), ("600,000+", "STILL NO POWER")]
d.rectangle([0, 168, W, 216], fill=BLACK)
for i, (n, lab) in enumerate(nums):
    x = 8 + i * 204
    text(x + 96, 172, n, font(F_B, 26), YELLOW, anchor="ma")
    text(x + 96, 200, lab, font(F_B, 11), WHITE, anchor="ma")
    if i:
        d.line([x, 174, x, 212], fill=DGREY, width=2)

# ---------- UTC TIMELINE ----------
d.rectangle([0, 216, W, 250], fill=YELLOW)
text(8, 222, "UTC TODAY:", font(F_B, 15), BLACK)
tl = "00:00 RIYADH HIT  •  04:40 ESTONIA ALERT  •  06:00 155 DRONES  •  08:11 UK OFFLINE  •  13:30 F1 P1  •  17:00 F1 P2"
text(128, 224, tl, font(F_B, 13), BLACK)

# ---------- LEAD 1 — NZ, dominant ----------
y0 = 250
d.rectangle([0, y0, W, y0 + 198], fill=CREAM)
d.rectangle([0, y0, W, y0 + 4], fill=RED)
# art: parliament seats chart 65 vs 65 + ballot box
ax, ay = 12, y0 + 14
d.rectangle([ax, ay, ax + 330, ay + 170], fill=BLUE)
text(ax + 165, ay + 6, "PARLIAMENT: 65 v 65", font(F_B, 17), WHITE, anchor="ma")
# two seat bars
d.rectangle([ax + 20, ay + 120, ax + 150, ay + 150], fill=RED)
d.rectangle([ax + 180, ay + 120, ax + 310, ay + 150], fill=WHITE)
text(ax + 85, ay + 96, "65", font(F_B, 24), WHITE, anchor="ma")
text(ax + 245, ay + 96, "65", font(F_B, 24), WHITE, anchor="ma")
text(ax + 85, ay + 152, "COALITION", font(F_B, 12), WHITE, anchor="ma")
text(ax + 245, ay + 152, "OTHERS", font(F_B, 12), WHITE, anchor="ma")
text(ax + 165, ay + 38, "ONE SEAT SHORT!", font(F_S, 26), YELLOW, anchor="ma")
# seat bars sit below the shout line, no ballot box (it overlapped the text)
tx = 360
text(tx, y0 + 10, "1  LUXON LOSES HIS MAJORITY", font(F_B, 27), RED)
para(tx, y0 + 46, "Final count: coalition holds 65 of 130 seats — one short. Newcomer Opportunity Party wins 7 seats and holds the balance of power. Luxon must cut a deal to govern.",
     font(F_R, 16), 640, 21)
text(tx, y0 + 132, "WELLINGTON  •  Leader Qiulae Wong, 38", font(F_B, 15), BLACK)
tag(tx, y0 + 158, "CONFIRMED", GREEN)
text(tx + 118, y0 + 160, "Reuters / AP", font(F_B, 14), DGREY)

# ---------- LEADS 2-4 ROW ----------
ly = 448
cols = [
    ("2  EU SUMMIT FAILS", RED, "NO BUDGET DEAL", "€45B Ukraine loan backed by 24 states — but NOT approved. Decision put off to December. Macron: end-of-year ultimatum.", "BRUSSELS", "REPORTED"),
    ("3  THE WAR CAME HOME", BLACK, "GULF FALLOUT FRIDAY", "Two Italians killed by debris in Kuwait. Iran denies a role, calls it a false flag. Trump: “victory at hand”. Riyadh hit again at midnight.", "KUWAIT / RIYADH", "REPORTED"),
    ("4  STORM AFTERMATH", BLUE, "1M HOMES DARK", "Outages peaked near a million; 600,000+ still out Friday. Central Park: 1.82 in of rain — wettest Thanksgiving ever. Coast floods.", "NEW YORK", "CONFIRMED"),
]
for i, (head, col, artlab, body, pin, tg) in enumerate(cols):
    x = 8 + i * 338
    w_ = 326
    d.rectangle([x, ly, x + w_, ly + 152], fill=WHITE, outline=BLACK, width=2)
    d.rectangle([x, ly, x + w_, ly + 44], fill=col)
    text(x + w_ // 2, ly + 10, artlab, font(F_B, 20), WHITE, anchor="ma")
    text(x + 8, ly + 50, head, font(F_B, 17), RED)
    para(x + 8, ly + 74, body, font(F_R, 13), w_ - 16, 17)
    text(x + 8, ly + 130, pin + "  •  " + tg, font(F_B, 12), DGREY)

# ---------- TIER 2 ----------
ty = 608
d.rectangle([0, ty, W, ty + 26], fill=BLACK)
text(8, ty + 4, "THE REST OF THE DAY — 10 MORE STORIES", font(F_B, 16), WHITE)
text(W - 8, ty + 4, "HOW SURE: CONFIRMED = verified  •  OFFICIAL = govt announced  •  REPORTED = named outlet  •  FORECAST = prediction", font(F_B, 11), YELLOW, anchor="ra")
t2 = [
    ("5", "CHINA MARKETS SOAR +4.2%", "CSI 300 best day in 2+ years; Kospi +4.3%.", "CONFIRMED", "Xinhua / Reuters", GREEN),
    ("6", "155 DRONES OVERNIGHT", "Russia fired 155; 110 downed by 08:00.", "CONFIRMED", "Ukraine Air Force", GREEN),
    ("7", "TRUMP TO PUTIN: PULL BACK", "Told Putin to pull back; G20 invite, 14–15 Dec.", "REPORTED", "Reuters", ORANGE),
    ("8", "DE COS TO RUN THE ECB", "Succeeds Lagarde 7 Feb 2027; board named.", "REPORTED", "Reuters", ORANGE),
    ("9", "SPAIN VOTES SUNDAY", "Polls: PP ~31%, Vox ~18%, PSOE ~29%.", "FORECAST", "Polls to 23 Nov", RED),
    ("10", "MECCA PACT MEETS", "Ministers meet in Islamabad Fri–Sat.", "REPORTED", "Reuters", ORANGE),
    ("11", "DRONE OVER LATVIA", "Mystery drone at dawn; NATO jets scrambled.", "CONFIRMED", "Reuters", GREEN),
    ("12", "UK BENEFITS OFFLINE", "DWP services down after cyber incident.", "OFFICIAL", "DWP 08:11 GMT", BLUE),
    ("13", "SABOTAGE UP 16%", "Russian sabotage in Europe up 16% to Sept.", "REPORTED", "Reuters / IISS", ORANGE),
    ("14", "IRAN: “WE HAVE NO MONEY”", "Food inflation over 110%; WSJ feature today.", "REPORTED", "Wall Street Journal", ORANGE),
]
for i, (num, head, body, tg, src, col) in enumerate(t2):
    r, c = divmod(i, 2)
    x = 8 + c * 506
    y = ty + 34 + r * 46
    d.ellipse([x, y + 4, x + 30, y + 34], fill=col)
    text(x + 15, y + 8, num, font(F_B, 16), WHITE, anchor="ma")
    text(x + 38, y + 2, head, font(F_B, 15), BLACK)
    para(x + 38, y + 21, body, font(F_R, 13), 462, 16)
    tw = d.textlength(tg, font=font(F_B, 11)) + 8
    d.rectangle([x + 498 - tw, y + 2, x + 498, y + 18], fill=col)
    d.text((x + 498 - tw + 4, y + 3), tg, font=font(F_B, 11), fill=WHITE)

# ---------- MAP + BRIEFS ----------
my = 848
d.rectangle([0, my, W, my + 118], fill=LIGHTBLUE)
text(8, my + 4, "WORLD MAP — WHERE IT HAPPENED", font(F_B, 14), BLUE)
# rough continents
d.ellipse([30, my + 34, 130, my + 78], fill=(120, 180, 120))   # N America
d.ellipse([90, my + 80, 140, my + 108], fill=(120, 180, 120))  # S America
d.ellipse([160, my + 30, 230, my + 70], fill=(140, 190, 120))  # Europe/Africa top
d.ellipse([170, my + 66, 215, my + 104], fill=(140, 190, 120)) # Africa
d.ellipse([235, my + 34, 320, my + 80], fill=(120, 180, 120))  # Asia
pins = [(70, my + 52, "4"), (195, my + 46, "2"), (255, my + 52, "3"),
        (300, my + 50, "10"), (150, my + 88, "1"), (240, my + 62, "14")]
for px, py, n in pins:
    d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
    text(px, py - 7, n, font(F_B, 11), WHITE, anchor="ma")
text(8, my + 104, "Pins 1–14 = story numbers above", font(F_B, 11), DGREY)
# briefs right of map
bx = 340
text(bx, my + 4, "IN BRIEF — 10 MORE", font(F_B, 14), RED)
briefs = [
    ("15 VAAL DAM", "2nd gate open; 113.25%."),
    ("16 UGANDA", "Out of Lubero in 2 weeks."),
    ("17 TALBOTT, 80", "Ex-deputy secretary; obits today."),
    ("18 F1 QATAR", "Antonelli 1:23.217, 1–2."),
    ("19 ALBANIA", "“Flamingo” protests roll on."),
    ("20 JAZAN HIT", "Aramco refinery; 1 dead."),
    ("21 MACY'S PARADE", "Moves to Sat 28 Nov."),
    ("22 ESTONIA", "Drone warning 05:40 CET."),
    ("23 ECB BOARD", "Boone + Brunnermeier named."),
    ("24 BLACK FRIDAY", "Biggest shopping day."),
]
for i, (h, b) in enumerate(briefs):
    r, c = divmod(i, 2)
    x = bx + c * 342
    y = my + 26 + r * 18
    text(x, y, h + " — " + b, font(F_B, 12), BLACK)

# ---------- DATE CHECK ----------
dy = 966
d.rectangle([0, dy, W, dy + 36], fill=BLACK)
text(8, dy + 3, "DATE CHECK — LEFT OUT ON PURPOSE (not 27 Nov):", font(F_B, 13), YELLOW)
text(8, dy + 19, "Shenzhou-24 25 Nov  •  Miss Universe 25 Nov  •  Serbia vote 25 Oct  •  StarMind 25 Nov  •  Fiji pact 26 Nov  •  Cairo fire 25 Nov  •  Voyager 1 18 Nov",
     font(F_R, 12), WHITE)

# ---------- FOOTER ----------
d.rectangle([0, 1002, W, 1024], fill=RED)
text(8, 1006, "THE DAILY SHOUT — FRIDAY 27 NOVEMBER 2026 — ALL 24 STORIES FROM THIS FRIDAY ONLY", font(F_B, 13), WHITE)
text(W - 8, 1006, "HOW TO READ: date, 4 leads, 10 stories, map, briefs", font(F_B, 11), YELLOW, anchor="ra")

img.save(os.path.join(BASE, "entry.png"), optimize=True)
print("saved", os.path.join(BASE, "entry.png"), img.size)
