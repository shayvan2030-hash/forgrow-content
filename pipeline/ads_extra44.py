"""Extra ad layouts, set 44 (added 2026-12-08).

ad_streetlamp — carousel on a pale evening-periwinkle background with faint sparkles: a coin-operated street lamp.
            Business problem: the business only gets seen while a paid boost is running (fictional neighbourhood
            flower shop). While coins go in, the lamp lights the shop window and people walk by; when the budget
            ends, the light goes off and the street empties, and every new campaign starts again from zero.
            A relevant organic audience = people who followed because the business is relevant to them; they can
            keep seeing its content between campaigns, and for them a route can start (discover -> follow ->
            keep seeing -> understand the offer -> maybe reach out or buy), shown as five numbered paper lanterns
            on a string. Paid promotion is not presented as bad; no promised numbers. Illustration only.
            Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E3E6F7"
SPARK = "#8799DB"
YEL = "#F8D66D"
YEL_L = "#FCEFB8"
LAV = "#C5CBEE"
STONE = "#CDD1E6"
POST = "#33407F"
PINK = "#F49AB0"
GLASS = "#F4F6FD"


def coin(cx, cy, r=22):
    return (f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r}' fill='{YEL}' stroke='{INK}' stroke-width='4'/>"
            + label(cx, cy + r * .4, "₪", INK, r * 1.15))


def lamp(cx, by, on=True, h=560, arm=1):
    """Generic street lamp with a coin box on the post. arm=1 -> lantern hangs to the left of the post."""
    top = by - h
    lx = cx - 120 * arm
    g = ""
    if on:
        g += (f"<path d='M {lx - 34:.1f},{top + 92:.1f} L {lx + 34:.1f},{top + 92:.1f} L {lx + 190:.1f},{by:.1f} "
              f"L {lx - 190:.1f},{by:.1f} Z' fill='{YEL}' opacity='.38'/>")
        g += f"<ellipse cx='{lx:.1f}' cy='{by:.1f}' rx='200' ry='22' fill='{YEL}' opacity='.55'/>"
    g += f"<rect x='{cx - 9}' y='{top:.1f}' width='18' height='{h:.1f}' rx='6' fill='{POST}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{cx - 26}' y='{by - 26:.1f}' width='52' height='26' rx='6' fill='{POST}' stroke='{INK}' stroke-width='4'/>"
    g += (f"<path d='M {cx:.1f},{top + 10:.1f} Q {cx:.1f},{top - 30:.1f} {(cx + lx) / 2:.1f},{top - 30:.1f} L {lx:.1f},{top - 30:.1f} "
          f"L {lx:.1f},{top + 6:.1f}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
    head = YEL if on else GREY
    g += (f"<path d='M {lx - 40:.1f},{top + 18:.1f} L {lx + 40:.1f},{top + 18:.1f} L {lx + 28:.1f},{top + 92:.1f} L {lx - 28:.1f},{top + 92:.1f} Z' "
          f"fill='{head}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g += (f"<path d='M {lx - 50:.1f},{top + 20:.1f} L {lx:.1f},{top + 2:.1f} L {lx + 50:.1f},{top + 20:.1f} Z' fill='{POST}' stroke='{INK}' "
          f"stroke-width='4' stroke-linejoin='round'/>")
    if on:
        for a, (dx, dy) in enumerate(((-70, 40), (70, 40), (-58, 90), (58, 90))):
            sx = 1 if dx > 0 else -1
            g += (f"<line x1='{lx + dx:.1f}' y1='{top + dy:.1f}' x2='{lx + dx + sx * 26:.1f}' y2='{top + dy + (6 if a > 1 else -4):.1f}' "
                  f"stroke='{YEL}' stroke-width='7' stroke-linecap='round'/>")
    # coin box on the post
    bx, byy = cx, by - 230
    g += f"<rect x='{bx - 42}' y='{byy - 60:.1f}' width='84' height='120' rx='12' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    g += f"<rect x='{bx - 22}' y='{byy - 38:.1f}' width='44' height='9' rx='4' fill='{INK}'/>"
    g += label(bx, byy + 34, "₪", MINT_D if on else GREY_D, 46)
    return g


def shop(cx, by, w=300, lit=True, sign=True):
    """Generic neighbourhood flower shop (fictional): striped awning, window with flowers, door."""
    x = cx - w / 2
    h = 250
    g = f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    n = 6; sw = (w + 24) / n
    for k in range(n):
        g += (f"<path d='M {x - 12 + k * sw:.1f},{by - h - 10:.1f} h {sw:.1f} v 40 a {sw / 2:.1f} {sw / 2:.1f} 0 0 1 {-sw:.1f} 0 Z' "
              f"fill='{MINT if k % 2 else '#FFFFFF'}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    if sign:
        g += f"<rect x='{cx - 70:.1f}' y='{by - h - 72:.1f}' width='140' height='54' rx='12' fill='{POST}' stroke='{INK}' stroke-width='4'/>"
        g += flower(cx - 34, by - h - 45, .5) + flower(cx, by - h - 45, .5, YEL) + flower(cx + 34, by - h - 45, .5)
    wx, ww = x + 24, w * .55
    g += (f"<rect x='{wx:.1f}' y='{by - h + 70:.1f}' width='{ww:.1f}' height='{h - 120:.1f}' rx='6' "
          f"fill='{YEL_L if lit else GLASS}' stroke='{INK}' stroke-width='4'/>")
    for k in range(3):
        fx = wx + ww * (k + .5) / 3
        g += f"<line x1='{fx:.1f}' y1='{by - 60:.1f}' x2='{fx:.1f}' y2='{by - 112:.1f}' stroke='{MINT_D}' stroke-width='4'/>"
        g += flower(fx, by - 118, .7, PINK if k != 1 else YEL)
        g += f"<path d='M {fx - 18:.1f},{by - 72:.1f} L {fx + 18:.1f},{by - 72:.1f} L {fx + 13:.1f},{by - 52:.1f} L {fx - 13:.1f},{by - 52:.1f} Z' fill='{LAV}' stroke='{INK}' stroke-width='3'/>"
    dx = x + w - 24 - w * .24
    g += f"<rect x='{dx:.1f}' y='{by - 150:.1f}' width='{w * .24:.1f}' height='150' rx='4' fill='{POST}' stroke='{INK}' stroke-width='4'/>"
    g += f"<circle cx='{dx + 12:.1f}' cy='{by - 74:.1f}' r='5' fill='{YEL}'/>"
    return g


def flower(cx, cy, s=1.0, fill=PINK):
    g = ""
    for ox, oy in ((0, -14), (13, -4), (8, 12), (-8, 12), (-13, -4)):
        g += f"<circle cx='{cx + ox * s:.1f}' cy='{cy + oy * s:.1f}' r='{10 * s:.1f}' fill='{fill}' stroke='{INK}' stroke-width='{2.5 if s < .8 else 3}'/>"
    return g + f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{7 * s:.1f}' fill='{YEL if fill != YEL else '#FFFFFF'}' stroke='{INK}' stroke-width='2.5'/>"


def street(y, x0=0, w=940):
    g = f"<rect x='{x0}' y='{y}' width='{w}' height='70' rx='14' fill='{STONE}' stroke='{INK}' stroke-width='4'/>"
    for r in range(2):
        for k in range(int(w / 70) + 1):
            sx = x0 + 14 + k * 70 + (35 if r else 0)
            if sx + 46 < x0 + w:
                g += f"<rect x='{sx}' y='{y + 12 + r * 26}' width='46' height='16' rx='7' fill='#FFFFFF' opacity='.55'/>"
    return g


def lantern(cx, cy, s=1.0, fill=YEL, num=None, dash=False):
    d = " stroke-dasharray='9 7'" if dash else ""
    g = f"<line x1='{cx}' y1='{cy - 62 * s:.1f}' x2='{cx}' y2='{cy - 44 * s:.1f}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{cx - 20 * s:.1f}' y='{cy - 50 * s:.1f}' width='{40 * s:.1f}' height='12' rx='4' fill='{POST}'/>"
    g += f"<ellipse cx='{cx}' cy='{cy}' rx='{50 * s:.1f}' ry='{42 * s:.1f}' fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>"
    for k in (-1, 1):
        g += f"<path d='M {cx + k * 24 * s:.1f},{cy - 38 * s:.1f} Q {cx + k * 40 * s:.1f},{cy:.1f} {cx + k * 24 * s:.1f},{cy + 38 * s:.1f}' fill='none' stroke='{INK}' stroke-width='2.5' opacity='.35'/>"
    g += f"<rect x='{cx - 20 * s:.1f}' y='{cy + 38 * s:.1f}' width='{40 * s:.1f}' height='12' rx='4' fill='{POST}'/>"
    if num:
        g += label(cx, cy + 14 * s, num, INK, 40 * s)
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        g += lamp(700, 690, on=True, h=600)
        g += shop(330, 690, 330, lit=True)
        g += coin(812, 368, 24)
        g += arrow(812, 405, 760, 440, MINT_D, 5, dash=False)
        g += street(690)
        for x, h, f in ((90, 130, LAV), (530, 140, GREY), (620, 124, LAV), (860, 136, GREY)):
            g += person(x, 690, h, f)
        g += tag(470, 805, "כל עוד משלמים, הרחוב מואר", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        g += lamp(700, 620, on=False, h=540)
        g += shop(330, 620, 330, lit=False)
        g += qbubble(170, 250, 38, GREY_D)
        g += street(620)
        for x, h in ((70, 120), (880, 124)):
            g += person(x, 620, h, GREY, op=.7, dash=True)
        g += arrow(110, 520, 10, 520, GREY_D, 5) + arrow(840, 520, 932, 520, GREY_D, 5)
        g += tag(470, 735, "התקציב נגמר, והאור כבה", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#F6F7FD'/><g clip-path='url(#c{cx})'>")
            if good:
                g += shop(cx + 40, 590, 240, lit=True)
                g += person(cx - 150, 590, 118, MINT) + person(cx - 75, 590, 104, MINT_L)
                g += f"<circle cx='{cx - 112}' cy='{378}' r='30' fill='#FFFFFF' stroke='{MINT_D}' stroke-width='4'/>"
                g += f"<path d='M {cx - 126},{378} l 10,11 l 20,-22' fill='none' stroke='{MINT_D}' stroke-width='6' stroke-linecap='round' stroke-linejoin='round'/>"
            else:
                g += lamp(cx + 120, 590, on=True, h=460)
                g += person(cx - 20, 590, 110, GREY) + person(cx - 130, 590, 100, LAV)
                g += arrow(cx - 60, 430, cx - 200, 430, GREY_D, 5)
            g += street(590, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "רואים כל עוד יש קמפיין", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "עקבו כי זה רלוונטי להם", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        xs = 830
        ys = [100 + i * 160 for i in range(n)]
        g += f"<path d='M {xs},{ys[0] - 90} L {xs},{ys[-1]}' stroke='{INK}' stroke-width='4' stroke-dasharray='2 12' stroke-linecap='round'/>"
        cols = [YEL, LAV, MINT_L, PINK, "#FFFFFF"]
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += lantern(xs, y, .95, cols[i], num=str(i + 1), dash=last)
            tw = len(l) * 40 * .56 + 48
            rx = xs - 92 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        g += shop(470, 560, 330, lit=True)
        g += street(560)
        for x, h, f in ((110, 140, MINT), (215, 124, MINT_L), (730, 130, MINT), (835, 142, MINT_L)):
            g += person(x, 560, h, f)
        return g + "</svg>"
    return ""


def sparkles(end=False):
    g = ""
    for k in range(46):
        x = (k * 211 + 37) % 1080
        y = (k * 317 + (k // 5) * 53) % 1350
        if not end and 90 < y < 430 and 40 < x < 1040:
            continue
        s = 7 + (k % 3) * 4
        g += (f"<path d='M {x},{y - s} Q {x},{y} {x + s},{y} Q {x},{y} {x},{y + s} Q {x},{y} {x - s},{y} Q {x},{y} {x},{y - s} Z' "
              f"fill='{SPARK if k % 4 else YEL}'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.45 if end else .6}'>{g}</svg>"


def ad_streetlamp(spec):
    return frame(spec, scene, sparkles, BG)
