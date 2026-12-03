"""Extra ad layouts, set 43 (added 2026-12-03).

ad_pinata — carousel on a soft blush background with scattered party confetti: a piñata at a party.
            Business problem: a giveaway brought many new followers (fictional neighbourhood café), but most came
            for the prize; once it was handed out they moved on, because they do not need the business, and the
            owner starts to think "the content doesn't work". A relevant audience comes for what the business does;
            for them a route can start (discover -> follow -> keep seeing -> understand the offer -> maybe reach
            out or buy), shown as five numbered wrapped candies on a party garland. No promised numbers.
            Illustration only. Original logo on a navy tile.
"""
import math
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, heart, qbubble, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FBE6E2"
CONF = ["#F7B9A9", "#C5CBEE", "#B5F1DF", "#F6D58E"]
PINK = "#F49AB0"
YEL = "#F6D58E"
LAV = "#C5CBEE"
ORANGE = "#F7A76C"
FLOOR = "#F4D9CF"
WOOD = "#B9824E"
CUP = "#FFFFFF"


def candy(cx, cy, s=1.0, fill=YEL, num=None, dash=False, rot=0):
    d = " stroke-dasharray='9 7'" if dash else ""
    g = f"<g transform='translate({cx:.1f} {cy:.1f}) rotate({rot})'>"
    g += (f"<path d='M {-38 * s:.1f},0 L {-68 * s:.1f},{-26 * s:.1f} L {-68 * s:.1f},{26 * s:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>"
          f"<path d='M {38 * s:.1f},0 L {68 * s:.1f},{-26 * s:.1f} L {68 * s:.1f},{26 * s:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>"
          f"<ellipse rx='{44 * s:.1f}' ry='{36 * s:.1f}' fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>")
    if num:
        g += label(0, 13 * s, num, INK, 38 * s)
    else:
        g += f"<path d='M {-18 * s:.1f},{-20 * s:.1f} Q 0,{-2 * s:.1f} {18 * s:.1f},{-20 * s:.1f}' fill='none' stroke='#FFFFFF' stroke-width='{5 * s:.1f}' stroke-linecap='round' opacity='.8'/>"
    return g + "</g>"


def pinata(cx, cy, r=80, broken=False):
    """Generic star piñata: round body with five cones and paper tassels."""
    g = ""
    if not broken:
        g += f"<line x1='{cx}' y1='0' x2='{cx}' y2='{cy - r}' stroke='{INK}' stroke-width='4'/>"
    cols = [PINK, YEL, LAV, MINT_L, ORANGE]
    for k in range(5):
        a = math.radians(-90 + k * 72 + (25 if broken else 0))
        if broken and k in (1, 3):
            continue
        bx1, by1 = cx + math.cos(a - .38) * r * .9, cy + math.sin(a - .38) * r * .9
        bx2, by2 = cx + math.cos(a + .38) * r * .9, cy + math.sin(a + .38) * r * .9
        tx, ty = cx + math.cos(a) * r * 1.85, cy + math.sin(a) * r * 1.85
        g += f"<path d='M {bx1:.1f},{by1:.1f} L {tx:.1f},{ty:.1f} L {bx2:.1f},{by2:.1f} Z' fill='{cols[k]}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
        for j in range(3):
            g += (f"<line x1='{tx:.1f}' y1='{ty:.1f}' x2='{tx + math.cos(a + (j - 1) * .5) * 34:.1f}' y2='{ty + math.sin(a + (j - 1) * .5) * 34:.1f}' "
                  f"stroke='{cols[(k + 2) % 5]}' stroke-width='6' stroke-linecap='round'/>")
    if broken:
        pass
    else:
        g += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{PINK}' stroke='{INK}' stroke-width='5'/>"
        for k in range(3):
            yy = cy - r * .5 + k * r * .5
            hw = math.sqrt(max(r * r - (yy - cy) ** 2, 0)) - 6
            g += f"<line x1='{cx - hw:.1f}' y1='{yy:.1f}' x2='{cx + hw:.1f}' y2='{yy:.1f}' stroke='#FFFFFF' stroke-width='6' stroke-dasharray='10 8' opacity='.85'/>"
    return g


def shells(cx, by, r=60):
    """Empty, cracked piñata halves lying on the floor after the party."""
    g = ""
    for dx, rot in ((-r * 1.15, -18), (r * 1.15, 22)):
        x = cx + dx
        g += (f"<g transform='rotate({rot} {x:.1f} {by:.1f})'><path d='M {x - r:.1f},{by - r * .55:.1f} A {r:.1f} {r:.1f} 0 0 0 {x + r:.1f},{by - r * .55:.1f} "
              f"L {x + r * .55:.1f},{by - r * .75:.1f} L {x + r * .15:.1f},{by - r * .5:.1f} L {x - r * .3:.1f},{by - r * .8:.1f} Z' "
              f"fill='{PINK}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
              f"<line x1='{x - r * .8:.1f}' y1='{by - r * .2:.1f}' x2='{x + r * .8:.1f}' y2='{by - r * .2:.1f}' stroke='#FFFFFF' stroke-width='6' stroke-dasharray='10 8' opacity='.85'/></g>")
    for x, c, rot in ((cx - r * 2.6, YEL, -100), (cx + r * 2.7, LAV, 95)):
        g += (f"<path transform='rotate({rot} {x:.1f} {by - 14:.1f})' d='M {x - 16:.1f},{by - 14:.1f} L {x:.1f},{by - 70:.1f} L {x + 16:.1f},{by - 14:.1f} Z' "
              f"fill='{c}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g


def guest(cx, by, h=130, fill=GREY, arms=False, bag=False, dash=False, op=1):
    g = person(cx, by, h, fill, op=op, dash=dash)
    if arms:
        sh = by - h * .48
        g += (f"<line x1='{cx - h * .22:.1f}' y1='{sh:.1f}' x2='{cx - h * .42:.1f}' y2='{sh - h * .4:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{op}'/>"
              f"<line x1='{cx + h * .22:.1f}' y1='{sh:.1f}' x2='{cx + h * .42:.1f}' y2='{sh - h * .4:.1f}' stroke='{INK}' stroke-width='6' stroke-linecap='round' opacity='{op}'/>")
    if bag:
        bx, byy = cx + h * .32, by - h * .28
        g += (f"<g opacity='{op}'><path d='M {bx - 18:.1f},{byy:.1f} L {bx + 18:.1f},{byy:.1f} L {bx + 22:.1f},{byy + 40:.1f} L {bx - 22:.1f},{byy + 40:.1f} Z' "
              f"fill='{YEL}' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>"
              f"<path d='M {bx - 9:.1f},{byy:.1f} Q {bx:.1f},{byy - 18:.1f} {bx + 9:.1f},{byy:.1f}' fill='none' stroke='{INK}' stroke-width='3'/></g>")
    return g


def cafe(cx, by, w=300, sign=True):
    """Generic café counter with an awning and a coffee-cup sign (fictional business)."""
    x = cx - w / 2
    g = f"<rect x='{x:.1f}' y='{by - 120:.1f}' width='{w:.1f}' height='120' rx='10' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
    g += f"<rect x='{x - 10:.1f}' y='{by - 136:.1f}' width='{w + 20:.1f}' height='22' rx='8' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    n = 6; sw = (w + 20) / n
    for k in range(n):
        g += (f"<path d='M {x - 10 + k * sw:.1f},{by - 330:.1f} L {x - 10 + (k + 1) * sw:.1f},{by - 330:.1f} L {x - 10 + (k + 1) * sw:.1f},{by - 290:.1f} "
              f"Q {x - 10 + (k + .5) * sw:.1f},{by - 262:.1f} {x - 10 + k * sw:.1f},{by - 290:.1f} Z' fill='{MINT if k % 2 else '#FFFFFF'}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    for px in (x + 6, x + w - 20):
        g += f"<rect x='{px:.1f}' y='{by - 290:.1f}' width='14' height='156' fill='{INK}'/>"
    if sign:
        g += cup(cx, by - 200, 1.0)
    return g


def cup(cx, cy, s=1.0):
    return (f"<path d='M {cx - 30 * s:.1f},{cy - 24 * s:.1f} L {cx + 30 * s:.1f},{cy - 24 * s:.1f} L {cx + 24 * s:.1f},{cy + 28 * s:.1f} "
            f"L {cx - 24 * s:.1f},{cy + 28 * s:.1f} Z' fill='{CUP}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<path d='M {cx + 28 * s:.1f},{cy - 12 * s:.1f} Q {cx + 50 * s:.1f},{cy - 8 * s:.1f} {cx + 26 * s:.1f},{cy + 14 * s:.1f}' fill='none' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M {cx - 8 * s:.1f},{cy - 34 * s:.1f} q -8,-10 0,-20 M {cx + 8 * s:.1f},{cy - 34 * s:.1f} q -8,-10 0,-20' fill='none' stroke='{MINT_D}' stroke-width='4' stroke-linecap='round'/>")


def floor(y, w=940):
    return f"<rect x='0' y='{y}' width='{w}' height='60' rx='14' fill='{FLOOR}' stroke='{INK}' stroke-width='4'/>"


def bunting(x1, x2, y, sag=40, n=8):
    g = f"<path d='M {x1},{y} Q {(x1 + x2) / 2},{y + sag * 2} {x2},{y}' fill='none' stroke='{INK}' stroke-width='3'/>"
    cols = [PINK, YEL, LAV, MINT_L]
    for k in range(n):
        t = (k + .5) / n
        px = (1 - t) ** 2 * x1 + 2 * (1 - t) * t * (x1 + x2) / 2 + t * t * x2
        py = (1 - t) ** 2 * y + 2 * (1 - t) * t * (y + sag * 2) + t * t * y
        g += f"<path d='M {px - 20:.1f},{py:.1f} L {px + 20:.1f},{py:.1f} L {px:.1f},{py + 40:.1f} Z' fill='{cols[k % 4]}' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/>"
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        g += pinata(470, 200, 78)
        g += floor(640)
        for i, (x, h) in enumerate(((150, 130), (270, 150), (390, 135), (560, 150), (680, 130), (800, 145))):
            g += guest(x, 640, h, GREY if i % 2 else LAV, arms=True)
        for x, y in ((250, 420), (690, 400), (120, 470), (820, 470)):
            g += heart(x, y, 1.0, PINK, INK)
        g += tag(470, 760, "כולם כאן בשביל הממתקים", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += cafe(470, 400, 260, sign=True)
        g += qbubble(680, 160, 40, GREY_D)
        g += floor(560)
        g += shells(470, 560, 46)
        for x, rot in ((420, -20), (530, 25)):
            g += candy(x, 520, .4, MINT_L, rot=rot)
        for x, h in ((110, 120), (220, 135), (720, 135), (830, 120)):
            g += guest(x, 560, h, GREY, bag=True, dash=True, op=.75)
        g += arrow(250, 360, 90, 360, GREY_D) + arrow(690, 360, 850, 360, GREY_D)
        g += tag(470, 690, "קיבלו את הפרס, והמשיכו הלאה", "#FFFFFF", GREY_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='60' width='430' height='600' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='60' width='430' height='600' rx='26' fill='#FFF7F4'/>"
                  f"<g clip-path='url(#c{cx})'>")
            g += f"<rect x='{x0}' y='570' width='430' height='100' fill='{FLOOR}'/>"
            g += f"<line x1='{x0}' y1='570' x2='{x0 + 430}' y2='570' stroke='{INK}' stroke-width='4'/>"
            if good:
                g += cafe(cx, 570, 230)
                g += guest(cx - 150, 570, 110, MINT) + guest(cx + 150, 570, 104, MINT_L)
                g += cup(cx - 95, 470, .55) + cup(cx + 105, 478, .55)
            else:
                g += pinata(cx, 210, 54)
                g += guest(cx - 140, 570, 104, GREY, bag=True, dash=True, op=.75) + guest(cx + 140, 570, 104, GREY, bag=True, dash=True, op=.75)
                g += arrow(cx - 70, 460, cx - 190, 460, GREY_D, 5) + arrow(cx + 70, 460, cx + 190, 460, GREY_D, 5)
                g += candy(cx, 540, .45, YEL)
            g += "</g>"
            g += f"<rect x='{x0}' y='60' width='430' height='600' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 740, "באו בשביל הפרס", "#FFFFFF", GREY_D, 30)
        g += tag(235, 740, "באו בשביל העסק", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        xs = 830
        ys = [80 + i * 160 for i in range(n)]
        g += f"<path d='M {xs},{ys[0] - 70} L {xs},{ys[-1]}' stroke='{INK}' stroke-width='4' stroke-dasharray='2 12' stroke-linecap='round'/>"
        cols = [YEL, LAV, MINT_L, PINK, "#FFFFFF"]
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += candy(xs, y, .95, cols[i] if not last else "#FFFFFF", num=str(i + 1), dash=last)
            tw = len(l) * 40 * .56 + 48
            rx = xs - 92 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        g += bunting(30, 910, 40, 30, 10)
        g += floor(560)
        g += cafe(470, 560, 300)
        for x, h, f in ((120, 140, MINT), (230, 126, MINT_L), (710, 132, MINT), (820, 142, MINT_L)):
            g += guest(x, 560, h, f)
        g += cup(170, 380, .6) + cup(765, 380, .6)
        return g + "</svg>"
    return ""


def confetti(end=False):
    g = ""
    for k in range(70):
        x = (k * 157) % 1080
        y = (k * 263 + (k // 7) * 41) % 1350
        c = CONF[k % 4]
        if not end and 90 < y < 420 and 40 < x < 1040:
            continue
        if k % 3 == 0:
            g += f"<circle cx='{x}' cy='{y}' r='7' fill='{c}'/>"
        else:
            g += f"<rect x='{x}' y='{y}' width='18' height='8' rx='3' fill='{c}' transform='rotate({(k * 37) % 180} {x} {y})'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.55 if end else .8}'>{g}</svg>"


def ad_pinata(spec):
    return frame(spec, scene, confetti, BG)
