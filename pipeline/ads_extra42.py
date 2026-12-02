"""Extra ad layouts, set 42 (added 2026-12-02).

ad_park — carousel on a fresh grass-green background with faint curving footpath lines: a neighbourhood park.
          Business problem: the business serves a specific age group (fictional Pilates studio for ages 60+), but the
          content mostly reaches young people at the other end of the park (skate ramp), who enjoy it and do not need
          it, while people in the right age group, who also scroll on their phones on the bench, barely see it, and the
          owner starts to think "they are not on Instagram". A relevant audience means the content reaches the people in
          the age group and need the business serves; for them a route can start
          (discover -> follow -> keep seeing -> understand the offer -> maybe reach out), shown as five numbered
          stepping stones on a park path. No promised numbers. Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label
from ads_extra31 import frame, heart, qbubble, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E3F0DA"
PAT = "#CFE3C2"
PATH = "#F3E6CC"
WOOD = "#B9824E"
LAV = "#C5CBEE"
PEACH = "#F6C9A8"
HAIR = "#B8BCC9"
TREE = "#7FBF7A"
TREE_D = "#4E9A5A"
STONE = "#E9E4DA"
RAMP = "#9FA9C9"


def post(cx, cy, s=1.0, op=1):
    """Generic post card (rounded square with a simple figure-on-mat drawing). Not a real post."""
    w = 74 * s
    return (f"<g opacity='{op}'><rect x='{cx - w / 2:.1f}' y='{cy - w / 2:.1f}' width='{w:.1f}' height='{w:.1f}' rx='{12 * s:.1f}' "
            f"fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{cx - 26 * s:.1f}' y='{cy + 12 * s:.1f}' width='{52 * s:.1f}' height='{8 * s:.1f}' rx='3' fill='{MINT}' stroke='{INK}' stroke-width='2'/>"
            f"<circle cx='{cx - 12 * s:.1f}' cy='{cy - 14 * s:.1f}' r='{7 * s:.1f}' fill='{INK}'/>"
            f"<path d='M {cx - 12 * s:.1f},{cy - 6 * s:.1f} L {cx + 2 * s:.1f},{cy + 10 * s:.1f} L {cx + 20 * s:.1f},{cy + 10 * s:.1f}' "
            f"fill='none' stroke='{INK}' stroke-width='{5 * s:.1f}' stroke-linecap='round' stroke-linejoin='round'/></g>")


def young(cx, by, h=130, fill=LAV, hearts=True, s=1.0):
    """Young person with a cap; optional hearts (enjoys the content)."""
    g = person(cx, by, h, fill)
    hr = h * .19; hy = by - h + hr
    g += (f"<path d='M {cx - hr:.1f},{hy - 2:.1f} A {hr:.1f} {hr:.1f} 0 0 1 {cx + hr:.1f},{hy - 2:.1f} Z' fill='{INK}'/>"
          f"<rect x='{cx - hr - 16:.1f}' y='{hy - 6:.1f}' width='{hr + 16:.1f}' height='8' rx='4' fill='{INK}'/>")
    if hearts:
        g += heart(cx - h * .35, by - h - 18, .9, "#F49AB0", INK) + heart(cx + h * .3, by - h - 46, .7, "#FFFFFF", INK)
    return g


def elder(cx, by, h=130, fill=PEACH, phone=True, seated=False):
    """Person in their sixties: grey hair, glasses, holding a phone. Seated variant sits on a bench."""
    g = person(cx, by, h, fill)
    hr = h * .19; hy = by - h + hr
    g += (f"<path d='M {cx - hr - 2:.1f},{hy + 4:.1f} A {hr + 2:.1f} {hr + 2:.1f} 0 0 1 {cx + hr + 2:.1f},{hy + 4:.1f} "
          f"Q {cx:.1f},{hy - hr * .35:.1f} {cx - hr - 2:.1f},{hy + 4:.1f} Z' fill='{HAIR}' stroke='{INK}' stroke-width='3'/>")
    g += (f"<circle cx='{cx - hr * .4:.1f}' cy='{hy + hr * .2:.1f}' r='{hr * .28:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>"
          f"<circle cx='{cx + hr * .4:.1f}' cy='{hy + hr * .2:.1f}' r='{hr * .28:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>"
          f"<line x1='{cx - hr * .12:.1f}' y1='{hy + hr * .2:.1f}' x2='{cx + hr * .12:.1f}' y2='{hy + hr * .2:.1f}' stroke='{INK}' stroke-width='3'/>")
    if phone:
        px, py = cx - h * .2, by - h * .38
        g += (f"<rect x='{px - 12:.1f}' y='{py - 20:.1f}' width='24' height='40' rx='5' fill='{INK}'/>"
              f"<rect x='{px - 8:.1f}' y='{py - 15:.1f}' width='16' height='28' rx='2' fill='{MINT_L}'/>")
    return g


def bench(cx, by, w=300):
    x = cx - w / 2
    g = ""
    for lx in (x + 20, x + w - 34):
        g += f"<rect x='{lx:.1f}' y='{by - 44:.1f}' width='14' height='44' fill='{INK}'/>"
    g += f"<rect x='{x:.1f}' y='{by - 56:.1f}' width='{w:.1f}' height='16' rx='4' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
    return g


def bench_back(cx, by, w=300):
    x = cx - w / 2
    return (f"<rect x='{x + 6:.1f}' y='{by - 130:.1f}' width='{w - 12:.1f}' height='16' rx='4' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{x + 6:.1f}' y='{by - 100:.1f}' width='{w - 12:.1f}' height='16' rx='4' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>")


def ramp(cx, by, w=300, h=150):
    x = cx - w / 2
    return (f"<path d='M {x:.1f},{by:.1f} L {x + w:.1f},{by:.1f} L {x + w:.1f},{by - h:.1f} Q {x + w * .35:.1f},{by - h * .05:.1f} "
            f"{x:.1f},{by:.1f} Z' fill='{RAMP}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
            f"<line x1='{x + w:.1f}' y1='{by - h:.1f}' x2='{x + w + 10:.1f}' y2='{by - h:.1f}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")


def tree(cx, by, s=1.0):
    return (f"<rect x='{cx - 9 * s:.1f}' y='{by - 70 * s:.1f}' width='{18 * s:.1f}' height='{70 * s:.1f}' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='{cx:.1f}' cy='{by - 110 * s:.1f}' r='{58 * s:.1f}' fill='{TREE}' stroke='{INK}' stroke-width='4'/>"
            f"<circle cx='{cx - 22 * s:.1f}' cy='{by - 122 * s:.1f}' r='{16 * s:.1f}' fill='{TREE_D}' opacity='.5'/>")


def ground(y, w=940):
    return f"<path d='M 0,{y} Q {w / 2},{y - 26} {w},{y} L {w},{y + 60} L 0,{y + 60} Z' fill='{PATH}' stroke='{INK}' stroke-width='4'/>"


def flight(x1, y1, x2, y2, color=MINT_D):
    mx, my = (x1 + x2) / 2, min(y1, y2) - 80
    return (f"<path d='M {x1},{y1} Q {mx},{my} {x2},{y2}' fill='none' stroke='{color}' stroke-width='6' stroke-dasharray='4 14' "
            f"stroke-linecap='round'/>")


def slot(cx, cy, w=70):
    return (f"<rect x='{cx - w / 2:.1f}' y='{cy - w / 2:.1f}' width='{w:.1f}' height='{w:.1f}' rx='10' fill='none' stroke='{GREY_D}' "
            f"stroke-width='3' stroke-dasharray='9 8'/>")


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        g += tree(470, 600, 1.1)
        g += ground(640)
        # right (read first): skate ramp, young people, posts land here
        g += ramp(760, 640, 300, 170)
        g += young(700, 640, 140) + young(830, 640, 120, hearts=True)
        g += flight(560, 230, 690, 440) + flight(700, 180, 820, 470)
        g += post(560, 230, .9) + post(700, 180, .8)
        # left: the bench with people in the right age group
        g += bench_back(200, 640) + elder(150, 600, 150, seated=True) + elder(260, 600, 140, MINT_L) + bench(200, 640)
        g += qbubble(205, 360, 38, GREY_D)
        g += tag(470, 760, "התוכן נוחת בצד השני של הפארק", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        g += ground(560)
        g += ramp(740, 560, 280, 150)
        g += young(680, 560, 130) + young(810, 560, 115)
        g += flight(560, 230, 680, 410) + flight(700, 180, 810, 430)
        g += post(560, 230, .8) + post(700, 180, .7)
        g += bench_back(210, 560) + elder(160, 520, 140) + elder(265, 520, 130, MINT_L) + bench(210, 560)
        g += slot(210, 260, 70)
        g += tag(720, 660, "נהנים, לא צריכים", "#FFFFFF", GREY_D, 28)
        g += tag(210, 660, "בגיל שלכם, ולא רואים", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='60' width='430' height='600' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='60' width='430' height='600' rx='26' fill='{BG}'/>"
                  f"<g clip-path='url(#c{cx})'>")
            g += f"<rect x='{x0}' y='560' width='430' height='100' fill='{PATH}'/>"
            g += f"<line x1='{x0}' y1='560' x2='{x0 + 430}' y2='560' stroke='{INK}' stroke-width='4'/>"
            g += ramp(cx + 120, 560, 150, 100) + young(cx + 150, 560, 90, hearts=not good)
            g += bench_back(cx - 80, 560, 200)
            g += elder(cx - 120, 530, 110, MINT if good else PEACH) + elder(cx - 40, 530, 100, MINT if good else MINT_L)
            g += bench(cx - 80, 560, 200)
            if good:
                g += flight(cx + 30, 170, cx - 80, 300) + post(cx + 50, 160, .75) + post(cx - 80, 330, .7)
            else:
                g += flight(cx - 30, 170, cx + 140, 380, GREY_D) + post(cx - 50, 160, .75) + qbubble(cx - 80, 340, 30, GREY_D)
            g += "</g>"
            g += f"<rect x='{x0}' y='60' width='430' height='600' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 740, "לכל מי שבסביבה", "#FFFFFF", GREY_D, 30)
        g += tag(235, 740, "למי שבגיל ובצורך", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        pts = [(830, 90), (660, 250), (830, 410), (680, 570), (840, 740)][:n]
        p = f"M {pts[0][0]},{pts[0][1]}" + "".join(
            f" Q {(a[0] + b[0]) / 2 + (60 if i % 2 else -60):.0f},{(a[1] + b[1]) / 2:.0f} {b[0]},{b[1]}" for i, (a, b) in enumerate(zip(pts, pts[1:])))
        g += f"<path d='{p}' fill='none' stroke='{PATH}' stroke-width='90' stroke-linecap='round'/>"
        g += f"<path d='{p}' fill='none' stroke='{PAT}' stroke-width='4' stroke-dasharray='2 16' stroke-linecap='round'/>"
        for i, ((x, y), l) in enumerate(zip(pts, labels)):
            last = i == n - 1
            g += (f"<ellipse cx='{x}' cy='{y}' rx='58' ry='46' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='5'"
                  f"{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(x, y + 13, str(i + 1), INK, 38)
            tw = len(l) * 40 * .56 + 48
            rx = x - 78 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        g += tree(90, 560, .8) + tree(850, 560, .8)
        g += ground(560)
        for cx in (300, 640):
            g += bench_back(cx, 560, 260) + elder(cx - 60, 520, 120, MINT) + elder(cx + 55, 520, 112, MINT_L) + bench(cx, 560, 260)
        g += elder(470, 560, 130, MINT)
        g += post(300, 200, .8) + post(640, 210, .8) + post(470, 300, .7)
        return g + "</svg>"
    return ""


def paths(end=False):
    g = ""
    for k in range(6):
        y = 120 + k * 240
        g += (f"<path d='M -40,{y} C 260,{y - 90} 520,{y + 110} 1120,{y - 20}' fill='none' stroke='{PAT}' stroke-width='10' "
              f"stroke-dasharray='2 26' stroke-linecap='round'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_park(spec):
    return frame(spec, scene, paths, BG)
