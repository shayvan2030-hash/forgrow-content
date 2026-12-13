"""Extra ad layouts, set 49 (added 2026-12-13).

ad_roadworks — carousel on a pale warm pavement background with faint dashed lane markings: road works in front of a shop.
            Business problem: a business that depends on passing foot traffic. A fictional neighbourhood spice shop is open as
            usual, but road works block the pavement, people take a detour and fewer walk past the window. When the only way
            to be seen is to be walked past, every closed street, rainy week or detour shows up. A relevant organic audience =
            people who chose to follow the business and keep seeing it on Instagram, wherever they walk; for them a route can
            start (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy), shown as five numbered
            traffic cones. No promised numbers. Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#EFEAE1"
LANE = "#FFFFFF"
ORANGE = "#F28C38"
ORANGE_D = "#C9661C"
WALL = "#F7E7CF"
SPICE = ("#E2574C", "#F2B33D", "#8B5A2B", "#6BA34A")


def barrier(cx, by, w=260, h=150, grey=False):
    """Generic striped A-frame works barrier."""
    o = "#C7CBDA" if grey else ORANGE
    x = cx - w / 2
    g = (f"<line x1='{x + 24:.1f}' y1='{by - h + 20:.1f}' x2='{x + 6:.1f}' y2='{by:.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
         f"<line x1='{x + w - 24:.1f}' y1='{by - h + 20:.1f}' x2='{x + w - 6:.1f}' y2='{by:.1f}' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")
    for k, yy in enumerate((by - h, by - h * .55)):
        bh = h * .26
        g += f"<clipPath id='bc{cx:.0f}{by:.0f}{k}'><rect x='{x:.1f}' y='{yy:.1f}' width='{w:.1f}' height='{bh:.1f}' rx='6'/></clipPath>"
        g += f"<rect x='{x:.1f}' y='{yy:.1f}' width='{w:.1f}' height='{bh:.1f}' rx='6' fill='#FFFFFF'/>"
        g += f"<g clip-path='url(#bc{cx:.0f}{by:.0f}{k})'>"
        for s in range(-2, int(w / 40) + 3):
            sx = x + s * 40
            g += f"<path d='M {sx:.1f},{yy + bh:.1f} l 20,0 l {bh:.1f},{-bh:.1f} l -20,0 Z' fill='{o}'/>"
        g += "</g>"
        g += f"<rect x='{x:.1f}' y='{yy:.1f}' width='{w:.1f}' height='{bh:.1f}' rx='6' fill='none' stroke='{INK}' stroke-width='4'/>"
    return g


def cone(cx, by, h=120, num=None, fill=ORANGE, dash=False, fs=None):
    d = " stroke-dasharray='9 7'" if dash else ""
    w = h * .72
    top = by - h * .88
    g = (f"<rect x='{cx - w * .7:.1f}' y='{by - h * .12:.1f}' width='{w * 1.4:.1f}' height='{h * .12:.1f}' rx='5' fill='{fill}' "
         f"stroke='{INK}' stroke-width='4'{d}/>"
         f"<path d='M {cx - w / 2:.1f},{by - h * .12:.1f} L {cx - w * .12:.1f},{top:.1f} Q {cx:.1f},{top - 8:.1f} {cx + w * .12:.1f},{top:.1f} "
         f"L {cx + w / 2:.1f},{by - h * .12:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>")
    if num:
        f = fs or h * .26
        r = h * .2
        cy = by - h * .36
        g += f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>"
        g += label(cx, cy + f * .36, num, INK, f)
        return g
    sy = by - h * .5
    g += (f"<path d='M {cx - w * .34:.1f},{sy + h * .1:.1f} L {cx - w * .25:.1f},{sy - h * .06:.1f} L {cx + w * .25:.1f},{sy - h * .06:.1f} "
          f"L {cx + w * .34:.1f},{sy + h * .1:.1f} Z' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>")
    return g


def worksign(cx, by, txt="עבודות ברחוב", h=280):
    w = len(txt) * 28 * .58 + 50
    g = f"<rect x='{cx - 6}' y='{by - h}' width='12' height='{h}' fill='#8A8FA8' stroke='{INK}' stroke-width='3'/>"
    g += (f"<rect x='{cx - w / 2:.1f}' y='{by - h - 20:.1f}' width='{w:.1f}' height='70' rx='12' fill='{ORANGE}' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='{cx - w / 2 + 8:.1f}' y='{by - h - 12:.1f}' width='{w - 16:.1f}' height='54' rx='8' fill='none' stroke='#FFFFFF' stroke-width='3'/>")
    g += label(cx, by - h + 25, txt, INK, 28)
    return g


def shop(cx, by, s=1.0, dim=False, floors=0):
    """Shop drawn at base size 320x270 (plus apartment floors above), scaled around its bottom centre."""
    g = f"<g transform='translate({cx:.1f} {by:.1f}) scale({s}) translate({-cx:.1f} {-by:.1f})'>"
    w = 320
    for f in range(floors):
        fy = by - 270 - (f + 1) * 120
        g += f"<rect x='{cx - w / 2 + 10:.1f}' y='{fy:.1f}' width='{w - 20:.1f}' height='120' fill='#E9D6BC' stroke='{INK}' stroke-width='5'/>"
        for j in range(3):
            wx = cx - w / 2 + 40 + j * 90
            g += (f"<rect x='{wx:.1f}' y='{fy + 26:.1f}' width='60' height='70' rx='6' fill='#C5CBEE' stroke='{INK}' stroke-width='4'/>"
                  f"<line x1='{wx + 30:.1f}' y1='{fy + 26:.1f}' x2='{wx + 30:.1f}' y2='{fy + 96:.1f}' stroke='{INK}' stroke-width='3'/>"
                  f"<rect x='{wx - 6:.1f}' y='{fy + 92:.1f}' width='72' height='10' rx='3' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>")
    g += _shop(cx, by)
    g += "</g>"
    if dim:
        hh = (270 + floors * 120) * s
        g += f"<rect x='{cx - w * s / 2:.1f}' y='{by - hh:.1f}' width='{w * s:.1f}' height='{hh:.1f}' fill='{BG}' opacity='.35'/>"
    return g


def _shop(cx, by, w=320, h=270):
    """Fictional neighbourhood spice shop: mint awning, jars in the window, open door."""
    x, y = cx - w / 2, by - h
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{WALL}' stroke='{INK}' stroke-width='5'/>"
    # sign board
    g += f"<rect x='{x + 20:.1f}' y='{y + 14:.1f}' width='{w - 40:.1f}' height='44' rx='8' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
    g += label(cx, y + 47, "תבלינים", INK, 28)
    # awning
    n = 6
    ay = y + 70
    for k in range(n):
        g += (f"<path d='M {x + k * w / n:.1f},{ay:.1f} h {w / n:.1f} v 30 a {w / n / 2:.1f} {w / n / 2:.1f} 0 0 1 {-w / n:.1f} 0 Z' "
              f"fill='{MINT if k % 2 == 0 else '#FFFFFF'}' stroke='{INK}' stroke-width='3'/>")
    # window with jars (left), door (right)
    wx, wy, ww, wh = x + 22, ay + 66, w * .52, h - 160
    g += f"<rect x='{wx:.1f}' y='{wy:.1f}' width='{ww:.1f}' height='{wh:.1f}' rx='6' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
    jw = ww / 4
    for j in range(4):
        jx = wx + 8 + j * (ww - 16) / 4
        g += (f"<rect x='{jx + 3:.1f}' y='{wy + wh - 52:.1f}' width='{jw - 14:.1f}' height='44' rx='6' fill='{SPICE[j]}' stroke='{INK}' stroke-width='3'/>"
              f"<rect x='{jx + 1:.1f}' y='{wy + wh - 60:.1f}' width='{jw - 10:.1f}' height='10' rx='3' fill='{INK}'/>")
    dx = x + w - 22 - w * .28
    g += f"<rect x='{dx:.1f}' y='{wy:.1f}' width='{w * .28:.1f}' height='{by - wy:.1f}' rx='4' fill='#14246A' stroke='{INK}' stroke-width='4'/>"
    g += (f"<rect x='{dx + 8:.1f}' y='{wy + 14:.1f}' width='{w * .28 - 16:.1f}' height='34' rx='6' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>"
          + label(dx + w * .14, wy + 40, "פתוח", MINT_D, 22))
    return g


def phone(cx, cy, w=210, h=330):
    """Plain phone outline with a tiny drawing of the shop on screen (no UI, no numbers)."""
    x, y = cx - w / 2, cy - h / 2
    g = (f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='30' fill='{INK}'/>"
         f"<rect x='{x + 12:.1f}' y='{y + 30:.1f}' width='{w - 24:.1f}' height='{h - 60:.1f}' rx='14' fill='#FFFFFF'/>")
    g += f"<g transform='translate({cx:.1f} {cy + 10:.1f}) scale(.48) translate({-cx:.1f} {-(cy + 10):.1f})'>"
    g += shop(cx, cy + 150, .94)
    g += "</g>"
    return g


def pavement(y, x0=0, w=940):
    return (f"<rect x='{x0}' y='{y}' width='{w}' height='22' rx='6' fill='#D9D2C5' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{x0}' y='{y + 22}' width='{w}' height='60' fill='#8E92A6' opacity='.35'/>")


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        g += pavement(660)
        g += shop(730, 660, 1.08, floors=2)
        g += worksign(150, 660, h=360)
        g += barrier(390, 660, 280, 160)
        g += cone(560, 660, 100) + cone(225, 660, 90)
        g += tag(470, 770, "החנות פתוחה. הדרך אליה חסומה", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += pavement(600)
        g += shop(820, 600, .68, dim=True, floors=2)
        g += barrier(560, 600, 250, 160)
        # detour: passers-by turn away before reaching the window
        g += (f"<path d='M 650,420 C 610,200 430,170 370,330' fill='none' stroke='{GREY_D}' stroke-width='6' stroke-dasharray='4 12' "
              f"stroke-linecap='round'/>")
        g += arrow(385, 300, 360, 360, GREY_D, 6)
        g += tag(520, 170, "מעקף", "#FFFFFF", GREY_D, 30)
        for x, h in ((330, 160), (190, 150), (60, 165)):
            g += person(x, 600, h, GREY, dash=True)
        g += arrow(290, 510, 225, 510, GREY_D, 6) + arrow(150, 505, 85, 505, GREY_D, 6, True)
        g += qbubble(190, 385, 32, GREY_D)
        g += tag(470, 700, "הולכים מסביב, ולא עוברים ליד החלון", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFBF5'/><g clip-path='url(#c{cx})'>")
            if good:
                g += phone(cx, 320, 200, 320)
                for px, h, f in ((cx - 150, 125, MINT), (cx + 150, 118, MINT_L), (cx - 60, 105, MINT_L), (cx + 70, 112, MINT)):
                    g += person(px, 600, h, f)
                g += heart(cx - 150, 430, .8, "#FFFFFF", MINT_D) + heart(cx + 150, 440, .8, "#FFFFFF", MINT_D)
            else:
                g += shop(cx + 112, 600, .56, dim=True, floors=1)
                g += barrier(cx - 36, 600, 160, 115)
                g += person(cx - 158, 600, 115, GREY, dash=True)
                g += qbubble(cx - 158, 440, 30, GREY_D)
            g += pavement(600, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "רק מי שעובר ברחוב", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "עוקבים ממשיכים לראות", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        ys = [130 + i * 160 for i in range(n)]
        # dashed lane line running down the right side, a numbered cone at each step
        g += f"<line x1='842' y1='0' x2='842' y2='840' stroke='#FFFFFF' stroke-width='16' stroke-dasharray='40 30'/>"
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='10 8'" if last else ""
            g += cone(842, y + 62, 140, str(i + 1), fill=ORANGE if not last else "#FFFFFF", dash=last, fs=36)
            tw = len(l) * 40 * .56 + 48
            rx = 842 - 80 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='660' viewBox='0 0 {w} 660'>"
        g += pavement(590)
        g += shop(470, 590, 1.0, floors=2)
        # cones stacked aside, path open
        g += cone(860, 590, 80) + cone(860, 545, 80)
        for x, h, f in ((90, 130, MINT_L), (220, 140, MINT), (730, 140, MINT)):
            g += person(x, 590, h, f)
        g += heart(220, 400, .8, "#FFFFFF", MINT_D) + heart(730, 400, .8, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def lanes(end=False):
    g = ""
    for x in (60, 1020):
        g += f"<line x1='{x}' y1='0' x2='{x}' y2='1350' stroke='{LANE}' stroke-width='14' stroke-dasharray='60 50'/>"
    for k in range(-4, 40):
        g += f"<line x1='{k * 60}' y1='1350' x2='{k * 60 + 300}' y2='1050' stroke='#E4DED3' stroke-width='4'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .9}'>{g}</svg>"


def ad_roadworks(spec):
    return frame(spec, scene, lanes, BG)
