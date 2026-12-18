"""Extra ad layouts, set 54 (added 2026-12-18).

ad_skyline — carousel on a pale sage background with a faint grid of small window squares: a STREET SEEN FROM THE SIDE
             (new illustration type: a row of homes on one side, office towers with window grids on the other, a small
             plant shop with a mint awning in between). Business problem: a business that sells to OTHER BUSINESSES
             (B2B). A small office-plants business (fictional, "המחשה") gets hearts from home plant lovers who enjoy the
             photos and maybe buy one pot, while the office managers and owners who order for a whole workplace barely
             see it. A relevant organic audience = the people who actually order for a business; the route (discover ->
             follow -> keep seeing -> understand the offer -> maybe reach out or order) is shown as five floors of an
             office tower with a mint elevator. ForGrow only with the approved wording. No numbers, no dashboards, no
             real brands. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow, bubble
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E7EFE4"
GRID = "#D3E0CF"
WALL = "#FFFDF8"
ROOF = "#D98C6B"
GLASS = "#C9D3E8"
DARK = "#AEB4C6"
POT = "#C9784F"
LEAF = "#2FAE7E"
OLD = "#C9CCD8"


def floor(y, w, x0=0):
    return (f"<rect x='{x0}' y='{y}' width='{w}' height='160' fill='#CFC6B4'/>"
            f"<line x1='{x0}' y1='{y}' x2='{x0 + w}' y2='{y}' stroke='{INK}' stroke-width='4'/>"
            + "".join(f"<line x1='{x0 + 20 + k * 70}' y1='{y + 40}' x2='{x0 + 50 + k * 70}' y2='{y + 40}' stroke='#FFFFFF' "
                      f"stroke-width='5' opacity='.7'/>" for k in range(int(w / 70))))


def plant(cx, by, s=1.0, leaf=LEAF, pot=POT):
    g = ""
    for ang, ln in ((-38, 1.0), (-12, 1.2), (14, 1.15), (40, .95)):
        g += (f"<g transform='translate({cx:.1f} {by - 44 * s:.1f}) rotate({ang})'>"
              f"<path d='M 0,0 C {-22 * s * ln:.1f},{-30 * s * ln:.1f} {-16 * s * ln:.1f},{-70 * s * ln:.1f} 0,{-82 * s * ln:.1f} "
              f"C {16 * s * ln:.1f},{-70 * s * ln:.1f} {22 * s * ln:.1f},{-30 * s * ln:.1f} 0,0 Z' fill='{leaf}' stroke='{INK}' "
              f"stroke-width='{3.5 * s:.1f}' stroke-linejoin='round'/>"
              f"<line x1='0' y1='0' x2='0' y2='{-70 * s * ln:.1f}' stroke='{INK}' stroke-width='{2 * s:.1f}' opacity='.5'/></g>")
    g += (f"<path d='M {cx - 30 * s:.1f},{by - 48 * s:.1f} L {cx + 30 * s:.1f},{by - 48 * s:.1f} L {cx + 22 * s:.1f},{by:.1f} "
          f"L {cx - 22 * s:.1f},{by:.1f} Z' fill='{pot}' stroke='{INK}' stroke-width='{4 * s:.1f}' stroke-linejoin='round'/>"
          f"<rect x='{cx - 34 * s:.1f}' y='{by - 56 * s:.1f}' width='{68 * s:.1f}' height='{14 * s:.1f}' rx='{4 * s:.1f}' "
          f"fill='{pot}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>")
    return g


def house(cx, by, w=150, h=120, dash=False, op=1):
    d = " stroke-dasharray='8 6'" if dash else ""
    x = cx - w / 2
    g = f"<g opacity='{op}'>"
    g += (f"<path d='M {x - 12:.1f},{by - h:.1f} L {cx:.1f},{by - h - w * .48:.1f} L {x + w + 12:.1f},{by - h:.1f} Z' "
          f"fill='{ROOF if not dash else OLD}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>")
    g += f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{WALL}' stroke='{INK}' stroke-width='4'{d}/>"
    g += f"<rect x='{cx - 18:.1f}' y='{by - 62:.1f}' width='36' height='62' fill='{GREY_D}' stroke='{INK}' stroke-width='3'/>"
    for wx in (x + 16, x + w - 50):
        g += f"<rect x='{wx:.1f}' y='{by - h + 22:.1f}' width='34' height='30' fill='{GLASS}' stroke='{INK}' stroke-width='3'/>"
    return g + "</g>"


def tower(cx, by, w=230, floors=6, cols=3, lit=(), litc=MINT_L, plants=False, dark=DARK, fh=78):
    x = cx - w / 2
    h = floors * fh + 30
    g = f"<rect x='{x + 10:.1f}' y='{by - h + 12:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{INK}' opacity='.12'/>"
    g += f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' fill='#F3F1EC' stroke='{INK}' stroke-width='5'/>"
    g += f"<rect x='{x - 8:.1f}' y='{by - h - 14:.1f}' width='{w + 16:.1f}' height='18' fill='{GREY_D}' stroke='{INK}' stroke-width='4'/>"
    ww = (w - 20 - (cols - 1) * 12) / cols
    for f in range(floors):
        fy = by - (f + 1) * fh
        for c in range(cols):
            wx = x + 10 + c * (ww + 12)
            on = (f, c) in lit or f in lit
            g += (f"<rect x='{wx:.1f}' y='{fy + 6:.1f}' width='{ww:.1f}' height='{fh - 22:.1f}' rx='4' "
                  f"fill='{litc if on else dark}' stroke='{INK}' stroke-width='3'/>")
            if on and plants:
                g += plant(wx + ww / 2, fy + fh - 18, .42)
    g += f"<rect x='{cx - 26:.1f}' y='{by - 30:.1f}' width='52' height='30' fill='{GREY_D}' stroke='{INK}' stroke-width='3'/>"
    return g


def nursery(cx, by, s=1.0):
    """Small plant shop with a mint awning."""
    w, h = 190 * s, 150 * s
    x, y = cx - w / 2, by - h
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{WALL}' stroke='{INK}' stroke-width='4'/>"
    n = 6
    for k in range(n):
        g += (f"<path d='M {x + k * w / n:.1f},{y:.1f} h {w / n:.1f} v {26 * s:.1f} a {w / n / 2:.1f} {w / n / 2:.1f} 0 0 1 {-w / n:.1f} 0 Z' "
              f"fill='{MINT if k % 2 == 0 else '#FFFFFF'}' stroke='{INK}' stroke-width='3'/>")
    g += f"<rect x='{x + 14 * s:.1f}' y='{by - 78 * s:.1f}' width='{58 * s:.1f}' height='{78 * s:.1f}' fill='{INK}' stroke='{INK}' stroke-width='3'/>"
    g += f"<rect x='{x + 90 * s:.1f}' y='{y + 50 * s:.1f}' width='{84 * s:.1f}' height='{56 * s:.1f}' fill='{GLASS}' stroke='{INK}' stroke-width='3'/>"
    g += plant(x + 132 * s, y + 104 * s, .45 * s)
    g += plant(x + w + 34 * s, by, .75 * s)
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        g += floor(740, w)
        g += house(110, 740, 150, 120) + house(290, 740, 140, 110)
        for x, y, s in ((90, 470, .8), (200, 420, 1.0), (300, 480, .75)):
            g += heart(x, y, s, "#FFFFFF", GREY_D)
        g += tower(790, 740, 230, 7, 3)
        g += bubble(790, 110, 46)
        g += nursery(470, 740, 1.1)
        g += tag(195, 330, "אוהבי צמחים בבית", "#FFFFFF", GREY_D, 28)
        g += tag(760, 830, "מי שמזמין למשרד?", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "houses":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += floor(610, w)
        for cx in (90, 250, 410):
            g += house(cx, 610, 140, 112)
        for x, by in ((40, 665), (170, 665), (330, 665), (460, 665)):
            g += plant(x, by, .36)
        for x, y, s in ((70, 260, .8), (170, 200, 1.0), (270, 270, .85), (360, 190, .9), (450, 260, .75), (230, 120, .7)):
            g += heart(x, y, s, "#FFFFFF", GREY_D)
        g += tower(760, 610, 240, 6, 3, fh=80)
        for x in (700, 820):
            g += bubble(x, 60, 34)
        g += tag(250, 728, "נהנים, אולי עציץ אחד", "#FFFFFF", GREY_D, 27)
        g += tag(760, 728, "המשרד לא רואה", "#FFFFFF", GREY_D, 27)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFDFB'/><g clip-path='url(#c{cx})'>")
            g += floor(600, 430, x0)
            if good:
                g += tower(cx, 600, 230, 6, 3, lit=(0, 1, 2, 3, 4, 5), plants=True, fh=76)
                g += person(cx - 160, 600, 92, MINT)
                g += person(cx + 165, 600, 92, MINT_L)
            else:
                g += house(cx - 100, 600, 150, 120) + house(cx + 100, 600, 150, 120)
                for x, y, s in ((cx - 130, 300, .8), (cx, 240, 1.0), (cx + 120, 310, .8), (cx - 50, 380, .65), (cx + 60, 150, .7)):
                    g += heart(x, y, s, "#FFFFFF", GREY_D)
            g += "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "לבבות מהבית", "#FFFFFF", GREY_D, 28)
        g += tag(235, 760, "מי שמחליט לעסק", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        fh = 128
        by = 820
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        g += floor(by, w)
        tx = 790
        g += tower(tx, by, 200, n, 2, lit=tuple(range(n - 1)), fh=fh)
        sx = tx + 120
        g += f"<rect x='{sx - 22}' y='{by - n * fh - 30}' width='44' height='{n * fh + 30}' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
        g += (f"<rect x='{sx - 16}' y='{by - 3 * fh - 64}' width='32' height='58' rx='5' fill='{MINT}' stroke='{INK}' stroke-width='4'/>"
              + arrow(sx, by - 3 * fh - 80, sx, by - 4 * fh + 10, MINT_D, 6, dash=False))
        for i, l in enumerate(labels):
            last = i == n - 1
            fy = by - (i + 1) * fh + fh / 2 - 6
            g += (f"<circle cx='{tx - 150}' cy='{fy:.1f}' r='30' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'"
                  f"{' stroke-dasharray=\"7 5\"' if last else ''}/>")
            g += label(tx - 150, fy + 12, str(i + 1), INK, 34)
            tw = len(l) * 38 * .56 + 48
            rx = tx - 200 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<rect x='{rx:.1f}' y='{fy - 33:.1f}' width='{tw:.1f}' height='66' rx='33' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, fy + 13, l, SUB if last else INK, 38)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += floor(600, w)
        g += tower(300, 600, 260, 6, 3, lit=(0, 1, 2, 3, 4, 5), plants=True, fh=80)
        g += nursery(660, 600, .95)
        for x, f in ((560, MINT), (860, MINT_L)):
            g += person(x, 600, 96, f)
        g += heart(800, 300, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def windows(end=False):
    g = ""
    for row in range(14):
        for col in range(12):
            x = 20 + col * 92
            y = 20 + row * 100
            g += f"<rect x='{x}' y='{y}' width='30' height='38' rx='3' fill='none' stroke='{GRID}' stroke-width='3'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.55 if end else 1}'>{g}</svg>"


def ad_skyline(spec):
    return frame(spec, scene, windows, BG)
