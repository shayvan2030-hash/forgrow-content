"""Extra ad layouts, set 41 (added 2026-12-02).

ad_constellation — carousel on a pale blue star-chart paper background with faint concentric chart circles and
          meridian lines: a star map. Business problem: a niche business (fictional gluten-free bakery) serves a very
          specific audience. General content reaches whoever is around, most of them simply do not need the offer,
          and the few people who do need it are scattered and do not see it, so the owner starts to think the niche
          itself is the problem. A relevant audience means the content reaches the specific people who need it; for them
          a route can start (discover -> follow -> keep seeing -> understand the offer -> maybe reach out), shown as a
          five-star constellation. No promised numbers. Illustration only. Original logo on a navy tile.
"""
import math
import random

from ads_extra28 import label, tag
from ads_extra31 import frame, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E8EDF8"
PAT = "#D2DAEE"
CHART = "#F7F9FE"
RED = "#E2574C"
WOOD = "#C9965F"


def star(cx, cy, r, fill=MINT, stroke=INK, sw=3, op=1, dash=False):
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * .45
        pts.append(f"{cx + rr * math.cos(a):.1f},{cy + rr * math.sin(a):.1f}")
    d = " stroke-dasharray='6 5'" if dash else ""
    return (f"<polygon points='{' '.join(pts)}' fill='{fill}' stroke='{stroke}' stroke-width='{sw}' stroke-linejoin='round' "
            f"opacity='{op}'{d}/>")


def dot(cx, cy, r=6, fill=GREY, op=1):
    return f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='{fill}' stroke='{GREY_D}' stroke-width='2' opacity='{op}'/>"


def field(x0, y0, x1, y1, n, seed, avoid=(), r=(5, 9), op=1):
    """Deterministic scatter of small grey 'stars' (everyone around) inside a box, avoiding given points."""
    rnd = random.Random(seed); g = ""; placed = 0; tries = 0
    while placed < n and tries < n * 40:
        tries += 1
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if any((x - ax) ** 2 + (y - ay) ** 2 < ar ** 2 for ax, ay, ar in avoid):
            continue
        g += dot(x, y, rnd.uniform(*r), GREY, op); placed += 1
    return g


def link(pts, color=MINT_D, w=5, dash_last=False):
    g = ""
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        d = " stroke-dasharray='4 12'" if (dash_last and i == len(pts) - 2) else ""
        g += (f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{color}' stroke-width='{w}' "
              f"stroke-linecap='round'{d}/>")
    return g


def post(cx, cy, s=1.0):
    """A generic post card (rounded square with a simple loaf drawing). Not a real post."""
    w = 74 * s
    return (f"<rect x='{cx - w / 2:.1f}' y='{cy - w / 2:.1f}' width='{w:.1f}' height='{w:.1f}' rx='{12 * s:.1f}' fill='#FFFFFF' "
            f"stroke='{INK}' stroke-width='4'/>"
            f"<path d='M {cx - 22 * s:.1f},{cy + 12 * s:.1f} Q {cx - 24 * s:.1f},{cy - 16 * s:.1f} {cx:.1f},{cy - 16 * s:.1f} "
            f"Q {cx + 24 * s:.1f},{cy - 16 * s:.1f} {cx + 22 * s:.1f},{cy + 12 * s:.1f} Z' fill='{WOOD}' stroke='{INK}' stroke-width='3'/>")


def bakery(cx, by, s=1.0):
    """Small fictional bakery: mint awning and a loaf sign."""
    w, h = 170 * s, 120 * s
    x, y = cx - w / 2, by - h
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
    n = 5
    for k in range(n):
        g += (f"<path d='M {x + k * w / n:.1f},{y:.1f} h {w / n:.1f} v {24 * s:.1f} a {w / n / 2:.1f} {w / n / 2:.1f} 0 0 1 {-w / n:.1f} 0 Z' "
              f"fill='{MINT if k % 2 == 0 else '#FFFFFF'}' stroke='{INK}' stroke-width='3'/>")
    g += f"<rect x='{cx + 14 * s:.1f}' y='{by - 62 * s:.1f}' width='{46 * s:.1f}' height='{62 * s:.1f}' fill='{INK}' stroke='{INK}' stroke-width='3'/>"
    g += (f"<rect x='{x + 16 * s:.1f}' y='{by - 70 * s:.1f}' width='{62 * s:.1f}' height='{44 * s:.1f}' rx='4' fill='{MINT_L}' "
          f"stroke='{INK}' stroke-width='3'/>")
    g += (f"<path d='M {x + 26 * s:.1f},{by - 36 * s:.1f} Q {x + 26 * s:.1f},{by - 60 * s:.1f} {x + 47 * s:.1f},{by - 60 * s:.1f} "
          f"Q {x + 68 * s:.1f},{by - 60 * s:.1f} {x + 68 * s:.1f},{by - 36 * s:.1f} Z' fill='{WOOD}' stroke='{INK}' stroke-width='3'/>")
    return g


def chart(cx, cy, r):
    """Round star-chart plate with faint rings and meridians."""
    g = f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{CHART}' stroke='{INK}' stroke-width='5'/>"
    for k in (.33, .66):
        g += f"<circle cx='{cx}' cy='{cy}' r='{r * k:.1f}' fill='none' stroke='{PAT}' stroke-width='3'/>"
    for k in range(6):
        a = k * math.pi / 6
        g += (f"<line x1='{cx + r * math.cos(a):.1f}' y1='{cy + r * math.sin(a):.1f}' x2='{cx - r * math.cos(a):.1f}' "
              f"y2='{cy - r * math.sin(a):.1f}' stroke='{PAT}' stroke-width='3'/>")
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        cx, cy, r = 470, 380, 360
        g += chart(cx, cy, r)
        mints = [(300, 170), (650, 250), (230, 470), (560, 560), (720, 450)]
        g += f"<clipPath id='cl'><circle cx='{cx}' cy='{cy}' r='{r - 14}'/></clipPath><g clip-path='url(#cl)'>"
        g += field(cx - r, cy - r, cx + r, cy + r, 70, 41, [(x, y, 46) for x, y in mints] + [(470, 380, 90)])
        g += "</g>"
        for x, y in mints:
            g += f"<circle cx='{x}' cy='{y}' r='34' fill='none' stroke='{MINT_D}' stroke-width='3' stroke-dasharray='5 7'/>"
            g += star(x, y, 22)
        g += bakery(470, 430, .9)
        g += tag(470, 780, "מי שצריך אתכם מפוזר בין כולם", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        cx, by = 560, 500
        g += (f"<circle cx='{cx}' cy='{by - 60}' r='215' fill='{GREY}' fill-opacity='.35' stroke='{GREY_D}' stroke-width='4' "
              f"stroke-dasharray='10 10'/>")
        g += field(cx - 190, by - 250, cx + 190, by + 120, 30, 7, [(cx, by - 60, 115)], r=(7, 11))
        g += bakery(cx, by, 1.0)
        g += post(cx - 150, by - 210, .8) + post(cx + 150, by - 190, .7)
        g += tag(cx, by + 185, "רואים, אבל לא צריכים", "#FFFFFF", GREY_D, 28)
        for x, y in ((110, 160), (210, 340), (100, 520)):
            g += f"<circle cx='{x}' cy='{y}' r='34' fill='none' stroke='{MINT_D}' stroke-width='3' stroke-dasharray='5 7'/>"
            g += star(x, y, 24)
        g += tag(210, 50, "צריכים, אבל לא רואים", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        mints = [(-110, -150), (60, -90), (-40, 30), (110, 110), (-90, 170)]
        # right (read first): content goes to whoever is around
        cx, cy = 705, 360
        g += f"<rect x='{cx - 215}' y='{cy - 300}' width='430' height='600' rx='26' fill='{CHART}' stroke='{INK}' stroke-width='5'/>"
        g += field(cx - 190, cy - 270, cx + 190, cy + 270, 46, 3, [(cx + x, cy + y, 36) for x, y in mints], r=(6, 10))
        for x, y in mints:
            g += star(cx + x, cy + y, 18, "#FFFFFF", GREY_D, 3, dash=True)
        g += post(cx, cy - 20, .7)
        for a in range(8):
            t = a * math.pi / 4 + .3
            g += (f"<line x1='{cx + 55 * math.cos(t):.1f}' y1='{cy - 20 + 55 * math.sin(t):.1f}' x2='{cx + 100 * math.cos(t):.1f}' "
                  f"y2='{cy - 20 + 100 * math.sin(t):.1f}' stroke='{GREY_D}' stroke-width='5' stroke-linecap='round' stroke-dasharray='3 10'/>")
        g += tag(cx, 740, "לכל מי שבסביבה", "#FFFFFF", GREY_D, 30)
        # left: content reaches the specific people who need it
        cx = 235
        g += f"<rect x='{cx - 215}' y='{cy - 300}' width='430' height='600' rx='26' fill='{CHART}' stroke='{INK}' stroke-width='5'/>"
        g += field(cx - 190, cy - 270, cx + 190, cy + 270, 46, 3, [(cx + x, cy + y, 36) for x, y in mints], r=(6, 10), op=.45)
        g += link([(cx + x, cy + y) for x, y in mints])
        for x, y in mints:
            g += star(cx + x, cy + y, 22)
        g += tag(cx, 740, "למי שצריך אתכם", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        g += field(20, 20, w - 20, 800, 40, 11, [], r=(4, 7), op=.7)
        pts = [(840, 80), (660, 240), (850, 410), (670, 570), (840, 740)][:n]
        g += link(pts, MINT_D, 6, dash_last=True)
        for i, ((x, y), l) in enumerate(zip(pts, labels)):
            last = i == n - 1
            g += star(x, y, 50, "#FFFFFF" if last else MINT, INK, 4, dash=last)
            g += label(x, y + 13, str(i + 1), INK, 34)
            tw = len(l) * 40 * .56 + 48
            # label pill to the left of each star (RTL reading: star, then text)
            rx = x - 70 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        groups = [[(760, 120), (840, 200), (790, 300), (700, 260)],
                  [(420, 340), (500, 280), (560, 370), (480, 450), (400, 470)],
                  [(110, 150), (200, 110), (250, 210), (160, 280)]]
        av = [(x, y, 40) for gr in groups for x, y in gr] + [(300, 520, 60), (640, 540, 60)]
        g += field(20, 30, w - 20, 610, 55, 23, av, r=(5, 8), op=.8)
        for gr in groups:
            g += link(gr, MINT_D, 4)
            for x, y in gr:
                g += star(x, y, 20)
        g += post(300, 520, .8) + post(640, 540, .8)
        return g + "</svg>"
    return ""


def skychart(end=False):
    g = ""
    cx, cy = 1180, -160
    for r in range(260, 1900, 170):
        g += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='none' stroke='{PAT}' stroke-width='3'/>"
    for k in range(9):
        a = math.pi / 2 + k * math.pi / 16
        g += (f"<line x1='{cx}' y1='{cy}' x2='{cx + 2200 * math.cos(a):.0f}' y2='{cy + 2200 * math.sin(a):.0f}' stroke='{PAT}' "
              f"stroke-width='2'/>")
    rnd = random.Random(5)
    for _ in range(60):
        g += f"<circle cx='{rnd.uniform(0, 1080):.0f}' cy='{rnd.uniform(0, 1350):.0f}' r='{rnd.uniform(1.5, 3.5):.1f}' fill='{PAT}'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_constellation(spec):
    return frame(spec, scene, skychart, BG)
