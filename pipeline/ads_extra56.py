"""Extra ad layouts, set 56 (added 2026-12-20).

ad_bleachers — carousel on a pale grass-court background with faint white court lines: STADIUM BLEACHERS full of flat
               CARDBOARD CUTOUT spectators on sticks (new illustration type). Business problem: A FOLLOWER COUNT THAT
               LOOKS LIKE A CROWD BUT IS NOT AN AUDIENCE (a followers package bought once, or follow-for-follow). A small
               jewellery studio (fictional, "המחשה") sees full stands, but seen from the side the "fans" are cardboard:
               they do not watch, ask or buy. A relevant organic audience = fewer but real people who care about what the
               studio makes; the route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or
               buy) is shown as five bleacher steps climbing from 1 (bottom) to 5 (top). ForGrow only with the approved
               wording. No numbers, no dashboards, no real brands. Original logo on a navy tile.
"""
from ads_extra28 import tag, label, arrow, bubble
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E6F0E4"
LINE = "#F7FBF6"
SEAT = "#8799DB"
SEAT_D = "#5E6FB8"
CARD = "#D9C3A0"
CARD_D = "#B89B6E"
STALL = "#FFFDF8"


def cutout(cx, by, h, side=False, fallen=False):
    """Flat cardboard spectator on a stick. side=True shows it edge-on (a thin board with a prop stick)."""
    hr = h * .2
    if fallen:
        return (f"<g transform='rotate(-78 {cx:.1f} {by:.1f})'>{cutout(cx, by, h)}</g>")
    if side:
        return (f"<rect x='{cx - 4:.1f}' y='{by - h:.1f}' width='8' height='{h:.1f}' rx='3' fill='{CARD_D}' stroke='{INK}' stroke-width='3'/>"
                f"<line x1='{cx + 2:.1f}' y1='{by - h * .55:.1f}' x2='{cx + h * .32:.1f}' y2='{by:.1f}' stroke='{CARD_D}' stroke-width='6' stroke-linecap='round'/>")
    g = (f"<line x1='{cx:.1f}' y1='{by - h * .5:.1f}' x2='{cx:.1f}' y2='{by:.1f}' stroke='{CARD_D}' stroke-width='7'/>"
         f"<path d='M {cx - h * .28:.1f},{by - h * .18:.1f} Q {cx - h * .28:.1f},{by - h * .62:.1f} {cx:.1f},{by - h * .62:.1f} "
         f"Q {cx + h * .28:.1f},{by - h * .62:.1f} {cx + h * .28:.1f},{by - h * .18:.1f} Z' fill='{CARD}' stroke='{INK}' stroke-width='3.5' stroke-linejoin='round'/>"
         f"<circle cx='{cx:.1f}' cy='{by - h + hr:.1f}' r='{hr:.1f}' fill='{CARD}' stroke='{INK}' stroke-width='3.5'/>"
         f"<path d='M {cx - hr * .45:.1f},{by - h + hr * 1.15:.1f} q {hr * .45:.1f},{hr * .35:.1f} {hr * .9:.1f},0' fill='none' stroke='{INK}' stroke-width='2.5' stroke-linecap='round'/>")
    return g


def fan(cx, by, h, fill, heart_=False, up=False):
    """Real spectator (round, with arms). up=True: one arm raised."""
    hr = h * .2
    g = (f"<path d='M {cx - h * .3:.1f},{by:.1f} Q {cx - h * .3:.1f},{by - h * .6:.1f} {cx:.1f},{by - h * .6:.1f} "
         f"Q {cx + h * .3:.1f},{by - h * .6:.1f} {cx + h * .3:.1f},{by:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
         f"<circle cx='{cx:.1f}' cy='{by - h + hr:.1f}' r='{hr:.1f}' fill='{fill}' stroke='{INK}' stroke-width='4'/>")
    if up:
        g += (f"<path d='M {cx + h * .2:.1f},{by - h * .45:.1f} L {cx + h * .4:.1f},{by - h * .95:.1f}' stroke='{INK}' stroke-width='{h * .1 + 4:.1f}' stroke-linecap='round'/>"
              f"<path d='M {cx + h * .2:.1f},{by - h * .45:.1f} L {cx + h * .4:.1f},{by - h * .95:.1f}' stroke='{fill}' stroke-width='{h * .1:.1f}' stroke-linecap='round'/>")
    if heart_:
        g += heart(cx - h * .05, by - h * 1.2, h / 90, MINT, INK)
    return g


def stands(x0, y0, rows, rw, rh, step=40):
    """Bleachers seen from the front-side: `rows` benches, each `rh` tall, set back by `step`. Returns svg and bench tops."""
    g = ""
    tops = []
    for i in range(rows):
        y = y0 - i * rh
        x = x0 + i * step / 2
        w = rw - i * step
        g += f"<rect x='{x:.1f}' y='{y - 22:.1f}' width='{w:.1f}' height='22' rx='4' fill='{SEAT}' stroke='{INK}' stroke-width='4'/>"
        g += f"<rect x='{x + 6:.1f}' y='{y:.1f}' width='{w - 12:.1f}' height='{rh - 22:.1f}' fill='{SEAT_D}' opacity='.35'/>"
        tops.append((x, y - 22, w))
    g = f"<rect x='{x0 - 6}' y='{y0 + rh - 22:.1f}' width='{rw + 12}' height='14' rx='4' fill='{INK}' opacity='.12'/>" + g
    return g, tops


def stall(cx, by, s=1.0):
    """Small jewellery stall with a mint awning and a ring sign."""
    w, h = 220 * s, 150 * s
    x, y = cx - w / 2, by - h
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{STALL}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>"
    n = 5
    for k in range(n):
        g += (f"<path d='M {x + k * w / n:.1f},{y:.1f} h {w / n:.1f} v {28 * s:.1f} a {w / n / 2:.1f} {w / n / 2:.1f} 0 0 1 {-w / n:.1f} 0 Z' "
              f"fill='{MINT if k % 2 == 0 else '#FFFFFF'}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>")
    g += f"<rect x='{x + 20 * s:.1f}' y='{by - 60 * s:.1f}' width='{w - 40 * s:.1f}' height='{46 * s:.1f}' rx='{6 * s:.1f}' fill='#C9D3E8' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
    rx, ry = cx, y - 46 * s
    g += (f"<circle cx='{rx:.1f}' cy='{ry:.1f}' r='{24 * s:.1f}' fill='none' stroke='{INK}' stroke-width='{8 * s:.1f}'/>"
          f"<circle cx='{rx:.1f}' cy='{ry:.1f}' r='{24 * s:.1f}' fill='none' stroke='#F2C94C' stroke-width='{4 * s:.1f}'/>"
          f"<path d='M {rx - 12 * s:.1f},{ry - 26 * s:.1f} l {12 * s:.1f},{-16 * s:.1f} l {12 * s:.1f},{16 * s:.1f} l {-12 * s:.1f},{10 * s:.1f} Z' "
          f"fill='{MINT_L}' stroke='{INK}' stroke-width='{3 * s:.1f}' stroke-linejoin='round'/>"
          f"<line x1='{rx:.1f}' y1='{y:.1f}' x2='{rx:.1f}' y2='{ry + 24 * s:.1f}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>")
    return g


def fill_row(top, kind, n, h, seed=0):
    x, y, w = top
    g = ""
    for k in range(n):
        cx = x + w * (k + .5) / n
        if kind == "cut":
            g += cutout(cx, y + 4, h)
        elif kind == "side":
            g += cutout(cx, y + 4, h, side=True)
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        s, tops = stands(60, 560, 4, 820, 120)
        g += s
        for i, t in enumerate(tops[::-1]):
            g += fill_row(t, "cut", 7, 110)
        g += stall(470, 840, 1.15)
        g += tag(160, 790, "היציע נראה מלא", "#FFFFFF", GREY_D, 28)
        g += bubble(800, 740, 44)
        return g + "</svg>"
    if k == "far":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        s, tops = stands(60, 560, 4, 820, 120)
        g += s
        for t in tops[::-1]:
            g += fill_row(t, "side", 7, 110)
        g += cutout(250, 680, 110, fallen=True)
        g += tag(470, 730, "מהצד רואים: קרטון", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "near":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        s, tops = stands(210, 470, 2, 520, 120)
        g += s
        (x0, y0, w0), (x1, y1, w1) = tops
        g += fan(x1 + w1 * .25, y1 + 4, 110, MINT_L, True) + fan(x1 + w1 * .72, y1 + 4, 110, MINT, True)
        g += fan(x0 + w0 * .12, y0 + 4, 120, MINT, False, True) + fan(x0 + w0 * .5, y0 + 4, 120, MINT_L) + fan(x0 + w0 * .88, y0 + 4, 120, MINT)
        g += stall(470, 760, 1.1)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='900' viewBox='0 0 {w} 900'>"
        rh = 168
        for i, l in enumerate(labels):
            last = i == n - 1
            y = 860 - i * rh
            bx = 690
            bw = 230
            g += f"<rect x='{bx}' y='{y - 26}' width='{bw}' height='26' rx='5' fill='{SEAT}' stroke='{INK}' stroke-width='4'/>"
            g += f"<rect x='{bx + 8}' y='{y}' width='{bw - 16}' height='{rh - 26 if i else 20}' fill='{SEAT_D}' opacity='.3'/>"
            cy = y - 70
            if not last:
                g += fan(bx + 70, y - 24, 80, MINT if i % 2 == 0 else MINT_L)
            else:
                g += (f"<g opacity='.9'><circle cx='{bx + 70}' cy='{y - 24 - 64}' r='16' fill='none' stroke='{GREY_D}' stroke-width='4' stroke-dasharray='6 5'/>"
                      f"<path d='M {bx + 46},{y - 24} Q {bx + 46},{y - 72} {bx + 70},{y - 72} Q {bx + 94},{y - 72} {bx + 94},{y - 24}' fill='none' stroke='{GREY_D}' stroke-width='4' stroke-dasharray='6 5'/></g>")
            g += f"<circle cx='{bx + 165}' cy='{cy}' r='30' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"7 5\"' if last else ''}/>"
            g += label(bx + 165, cy + 12, str(i + 1), INK, 34)
            tw = len(l) * 38 * .56 + 52
            rx = bx - 30 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<rect x='{rx:.1f}' y='{cy - 34}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, cy + 13, l, SUB if last else INK, 38)
        return g + "</svg>"
    if k == "both":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        s, tops = stands(330, 480, 2, 560, 120)
        g += s
        (x0, y0, w0), (x1, y1, w1) = tops
        g += fan(x1 + w1 * .3, y1 + 4, 110, MINT_L, True) + fan(x1 + w1 * .72, y1 + 4, 110, MINT, True)
        g += fan(x0 + w0 * .12, y0 + 4, 120, MINT) + fan(x0 + w0 * .5, y0 + 4, 120, MINT_L, False, True) + fan(x0 + w0 * .88, y0 + 4, 120, MINT)
        # stack of cardboard cutouts set aside
        for j in range(4):
            g += f"<g transform='translate({-j * 14} {j * 6})'>{cutout(170, 600, 150)}</g>"
        g += label(150, 660, "בלי קניית עוקבים", GREY_D, 28, 800)
        return g + "</svg>"
    return ""


def court(end=False):
    g = (f"<rect x='60' y='60' width='960' height='1230' rx='6' fill='none' stroke='{LINE}' stroke-width='10'/>"
         f"<line x1='60' y1='675' x2='1020' y2='675' stroke='{LINE}' stroke-width='10'/>"
         f"<circle cx='540' cy='675' r='150' fill='none' stroke='{LINE}' stroke-width='10'/>"
         f"<rect x='300' y='60' width='480' height='240' fill='none' stroke='{LINE}' stroke-width='10'/>"
         f"<rect x='300' y='1050' width='480' height='240' fill='none' stroke='{LINE}' stroke-width='10'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_bleachers(spec):
    return frame(spec, scene, court, BG)
