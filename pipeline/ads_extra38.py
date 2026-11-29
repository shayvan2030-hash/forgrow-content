"""Extra ad layouts, set 38 (added 2026-11-29).

ad_chalkboard — carousel on pale sand basket-weave pavement outside a café: a wooden A-frame chalkboard sign whose
          menu changed. Business problem: the business evolved (fictional home patisserie that moved from birthday cakes
          to hosting platters for events), but most followers came for the old offer, so new content keeps reaching
          people who needed what the business used to sell. A relevant audience for today's offer can start a route
          (discover -> follow -> keep seeing -> understand the offer -> maybe reach out), shown as a chalk menu.
          Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import label, person, tag
from ads_extra31 import frame, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#EFE6D6"
PAVER = "#E2D5BE"
PAVER_L = "#F5EEE1"
WOOD = "#B9824E"
WOOD_D = "#8E5D33"
SLATE = "#2F3D3A"
CHALK = "#F4F1E8"
PINK = "#F2A7B8"


def aframe(cx, by, w, h, lines, title=None):
    """Wooden A-frame chalkboard standing on `by`. lines = [(text, colour, struck, size)] drawn top to bottom."""
    x, y = cx - w / 2, by - h
    g = ""
    # back legs + spreader
    g += f"<path d='M {x + 16:.1f},{y + 30:.1f} L {x - 34:.1f},{by:.1f}' stroke='{WOOD_D}' stroke-width='16' stroke-linecap='round'/>"
    g += f"<path d='M {x + w - 16:.1f},{y + 30:.1f} L {x + w + 34:.1f},{by:.1f}' stroke='{WOOD_D}' stroke-width='16' stroke-linecap='round'/>"
    g += f"<line x1='{x - 14:.1f}' y1='{by - h * .3:.1f}' x2='{x + w + 14:.1f}' y2='{by - h * .3:.1f}' stroke='{WOOD_D}' stroke-width='8'/>"
    # front frame
    g += f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h - 40:.1f}' rx='14' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
    g += f"<rect x='{x + 22:.1f}' y='{y + 22:.1f}' width='{w - 44:.1f}' height='{h - 84:.1f}' rx='6' fill='{SLATE}' stroke='{INK}' stroke-width='4'/>"
    # chalk smudges
    for dx, dy, rx in ((.28, .3, .16), (.7, .62, .2), (.42, .8, .14)):
        g += f"<ellipse cx='{x + w * dx:.1f}' cy='{y + h * dy:.1f}' rx='{w * rx:.1f}' ry='{h * .04:.1f}' fill='{CHALK}' opacity='.035'/>"
    # feet
    g += f"<rect x='{x + 6:.1f}' y='{by - 40:.1f}' width='26' height='40' rx='6' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{x + w - 32:.1f}' y='{by - 40:.1f}' width='26' height='40' rx='6' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
    ty = y + 22 + 30
    if title:
        ts = title[1] if len(title) > 1 else 40
        ty += ts
        g += label(cx, ty, title[0], CHALK, ts)
        g += (f"<path d='M {cx - w * .3:.1f},{ty + 18:.1f} q {w * .15:.1f},10 {w * .3:.1f},0 t {w * .3:.1f},0' fill='none' "
              f"stroke='{CHALK}' stroke-width='3' opacity='.7'/>")
        ty += 30
    for txt, col, struck, fs in lines:
        ty += fs * 1.55
        g += label(cx, ty, txt, col, fs, 800)
        if struck:
            lw = len(txt) * fs * .5
            g += (f"<path d='M {cx - lw / 2 - 10:.1f},{ty - fs * .28:.1f} L {cx + lw / 2 + 10:.1f},{ty - fs * .42:.1f}' "
                  f"stroke='{CHALK}' stroke-width='5' stroke-linecap='round'/>")
    return g


def cake(cx, by, s=1.0, grey=False):
    """Small birthday cake icon (the old offer)."""
    c1, c2 = (GREY, GREY_D) if grey else (PINK, "#D9798F")
    w, h = 90 * s, 56 * s
    g = f"<rect x='{cx - w / 2:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='10' fill='{c1}' stroke='{INK}' stroke-width='4'/>"
    g += f"<path d='M {cx - w / 2:.1f},{by - h * .62:.1f} q {w * .125:.1f},{14 * s:.1f} {w * .25:.1f},0 t {w * .25:.1f},0 t {w * .25:.1f},0 t {w * .25:.1f},0' fill='none' stroke='#FFFFFF' stroke-width='5'/>"
    g += f"<rect x='{cx - 5 * s:.1f}' y='{by - h - 30 * s:.1f}' width='{10 * s:.1f}' height='{30 * s:.1f}' rx='3' fill='{c2}' stroke='{INK}' stroke-width='3'/>"
    g += f"<path d='M {cx:.1f},{by - h - 52 * s:.1f} q {9 * s:.1f},{12 * s:.1f} 0,{20 * s:.1f} q {-9 * s:.1f},{-8 * s:.1f} 0,{-20 * s:.1f} Z' fill='{'#C9CBD6' if grey else '#FFC94D'}' stroke='{INK}' stroke-width='2.5'/>"
    return g


def platter(cx, by, s=1.0):
    """Hosting platter icon (today's offer)."""
    w = 150 * s
    g = f"<ellipse cx='{cx:.1f}' cy='{by - 12 * s:.1f}' rx='{w / 2:.1f}' ry='{18 * s:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
    for dx, col, r in ((-.28, MINT, 15), (-.08, "#FFC94D", 13), (.12, PINK, 15), (.3, MINT_L, 12), (.02, MINT, 10)):
        g += f"<circle cx='{cx + w * dx:.1f}' cy='{by - 26 * s - (8 * s if dx == .02 else 0):.1f}' r='{r * s:.1f}' fill='{col}' stroke='{INK}' stroke-width='3'/>"
    return g


def thought(cx, cy, r, inner, grey=True):
    col = GREY_D if grey else MINT_D
    g = f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='#FFFFFF' stroke='{col}' stroke-width='4'/>"
    g += f"<circle cx='{cx + r * .55:.1f}' cy='{cy + r * 1.15:.1f}' r='{r * .16:.1f}' fill='#FFFFFF' stroke='{col}' stroke-width='3'/>"
    return g + inner


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += aframe(560, 740, 520, 680,
                    [("עוגות יום הולדת", CHALK, True, 40), ("עוגות קומות לילדים", CHALK, True, 36),
                     ("חדש:", MINT, False, 36), ("מגשי אירוח", MINT, False, 50), ("לאירועים", MINT, False, 50)],
                    title=("התפריט שלנו", 44))
        g += tag(140, 230, "התפריט השתנה", "#FFFFFF", MINT_D, 32)
        g += f"<path d='M 140,262 Q 160,330 250,350' fill='none' stroke='{MINT_D}' stroke-width='4' stroke-dasharray='4 10' stroke-linecap='round'/>"
        return g + "</svg>"
    if k == "old":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += aframe(700, 680, 360, 470,
                    [("מגשי אירוח", MINT, False, 40), ("לאירועים", MINT, False, 40)], title=("היום אצלנו", 36))
        g += platter(700, 560, 1.2)
        for x in (90, 230, 370):
            g += person(x, 670, 160, GREY, op=.85, dash=True)
        g += thought(230, 260, 66, cake(230, 292, .8, grey=True))
        g += tag(230, 120, "באו בשביל העוגות", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        g += f"<line x1='470' y1='20' x2='470' y2='700' stroke='{INK}' stroke-width='3' stroke-dasharray='12 12' opacity='.3'/>"
        # right (read first): reaches the old audience
        g += tag(705, 60, "מגיע לקהל של פעם", "#FFFFFF", GREY_D, 30)
        g += platter(705, 215, 1.3)
        for x in (610, 705, 800):
            g += person(x, 470, 130, GREY, op=.8, dash=True)
        g += thought(800, 290, 40, label(800, 304, "?", GREY_D, 44))
        g += label(705, 560, "רואים את הפוסט", INK, 32) + label(705, 606, "וממשיכים לגלול", SUB, 28)
        # left: reaches people who need today's offer
        g += tag(235, 60, "מגיע למי שצריך את זה היום", "#FFFFFF", MINT_D, 28)
        g += platter(235, 215, 1.3)
        for x, h, f in ((140, 140, MINT), (235, 125, MINT_L), (330, 140, MINT)):
            g += person(x, 470, h, f)
        g += label(235, 560, "מתעכבים על הפוסט", MINT_D, 32) + label(235, 606, "ויכולים להמשיך להכיר", SUB, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels); rows = ""
        for i, l in enumerate(labels):
            last = i == n - 1
            rows += (f"<div style='display:flex;align-items:center;gap:24px;padding:13px 0;border-bottom:3px {'none' if last else 'dashed'} rgba(244,241,232,.25)'>"
                     f"<span style='flex:none;width:62px;height:62px;border-radius:50%;background:{'transparent' if last else MINT};"
                     f"border:3.5px {'dashed' if last else 'solid'} {CHALK};display:flex;align-items:center;justify-content:center;font-size:32px;font-weight:900;color:{CHALK if last else INK}'>{i + 1}</span>"
                     f"<span style='font-size:42px;font-weight:900;color:{'#C9D3CF' if last else CHALK}'>{l}</span></div>")
        return (f"<div style='width:820px;background:{WOOD};border:5px solid {INK};border-radius:22px;padding:22px;"
                f"box-shadow:14px 16px 0 rgba(16,27,79,.14)'>"
                f"<div style='background:{SLATE};border:4px solid {INK};border-radius:8px;padding:26px 48px 20px'>"
                f"<div style='text-align:center;font-size:42px;font-weight:900;color:{CHALK};border-bottom:4px solid {MINT};padding-bottom:12px;margin-bottom:4px'>"
                f"המסלול של קהל רלוונטי</div>{rows}</div></div>")
    if k == "one":
        g = f"<svg width='{w}' height='620' viewBox='0 0 {w} 620'>"
        g += aframe(470, 600, 380, 470,
                    [("מה שאתם", MINT, False, 44), ("מציעים היום", MINT, False, 44)], title=("פתוח", 40))
        g += platter(470, 480, 1.25)
        for x, h, f in ((95, 180, MINT), (200, 130, MINT_L), (845, 185, MINT), (740, 135, MINT_L)):
            g += person(x, 600, h, f)
        return g + "</svg>"
    return ""


def pavers(end=False):
    """Pale sand basket-weave pavement."""
    t = 120; g = ""
    for r in range(1350 // t + 1):
        for c in range(1080 // t + 1):
            x, y = c * t, r * t
            if (r + c) % 2 == 0:
                g += (f"<rect x='{x + 3}' y='{y + 3}' width='{t - 6}' height='{t / 2 - 5:.0f}' rx='6' fill='{PAVER_L}' stroke='{PAVER}' stroke-width='3'/>"
                      f"<rect x='{x + 3}' y='{y + t / 2 + 2:.0f}' width='{t - 6}' height='{t / 2 - 5:.0f}' rx='6' fill='{PAVER_L}' stroke='{PAVER}' stroke-width='3'/>")
            else:
                g += (f"<rect x='{x + 3}' y='{y + 3}' width='{t / 2 - 5:.0f}' height='{t - 6}' rx='6' fill='{PAVER_L}' stroke='{PAVER}' stroke-width='3'/>"
                      f"<rect x='{x + t / 2 + 2:.0f}' y='{y + 3}' width='{t / 2 - 5:.0f}' height='{t - 6}' rx='6' fill='{PAVER_L}' stroke='{PAVER}' stroke-width='3'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .85}'>{g}</svg>"


def ad_chalkboard(spec):
    return frame(spec, scene, pavers, BG)
