"""Extra ad layouts, set 56 (added 2026-12-20).

ad_doorframe — carousel on a pale lavender-mist wallpaper background with faint vertical pinstripes and tiny music notes:
               a DOORFRAME HEIGHT CHART (new illustration type: wooden door frame with pencil height marks that climb
               over the years, children who grew tall and walk out of the door). Business problem: AN AUDIENCE THAT
               GREW OUT OF THE BUSINESS. A small music school for children (fictional, "המחשה") has had its account for
               years; most followers joined when their kids started lessons, the kids grew up, the parents still send a
               heart but no longer need lessons, and the young families who start now do not know the school. A relevant
               organic audience = parents whose children are starting now; the route (discover -> follow -> keep seeing ->
               understand the offer -> maybe reach out or sign up) is shown as five height marks on a measuring strip,
               climbing from 1 at the bottom to 5 at the top. ForGrow only with the approved wording. No numbers, no
               dashboards, no real brands. Original logo on a navy tile.
"""
from ads_extra28 import tag, label, arrow, bubble
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#ECE8F4"
STRIPE = "#DFD9EC"
NOTE = "#D2CAE4"
WOOD = "#C99366"
WOOD_D = "#9C6A42"
ROOM = "#FFF4DE"
FLOOR = "#E3CBA6"


def note(x, y, s=1.0, col=INK, op=1):
    """Eighth note (generic music symbol)."""
    return (f"<g opacity='{op}'><ellipse cx='{x:.1f}' cy='{y:.1f}' rx='{11 * s:.1f}' ry='{8 * s:.1f}' transform='rotate(-20 {x:.1f} {y:.1f})' fill='{col}'/>"
            f"<line x1='{x + 9 * s:.1f}' y1='{y - 2 * s:.1f}' x2='{x + 9 * s:.1f}' y2='{y - 40 * s:.1f}' stroke='{col}' stroke-width='{4 * s:.1f}'/>"
            f"<path d='M {x + 9 * s:.1f},{y - 40 * s:.1f} q {14 * s:.1f},{8 * s:.1f} {12 * s:.1f},{24 * s:.1f}' fill='none' stroke='{col}' stroke-width='{4 * s:.1f}' stroke-linecap='round'/></g>")


def figure(cx, by, h, fill, dash=False, op=1, bag=False):
    """Slim standing figure (head, rounded torso, two legs). Tall = grown-up kid, short = child."""
    d = " stroke-dasharray='7 6'" if dash else ""
    hr = h * .115
    tw = h * .36
    ty = by - h + 2 * hr + h * .02
    lh = h * .4
    g = f"<g opacity='{op}'>"
    for lx in (cx - tw * .22, cx + tw * .22):
        g += (f"<rect x='{lx - h * .05:.1f}' y='{by - lh:.1f}' width='{h * .1:.1f}' height='{lh:.1f}' rx='{h * .04:.1f}' "
              f"fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>")
    if bag:
        g += (f"<rect x='{cx - tw * .78:.1f}' y='{ty + h * .04:.1f}' width='{tw * .4:.1f}' height='{h * .26:.1f}' rx='{h * .04:.1f}' "
              f"fill='{GREY}' stroke='{INK}' stroke-width='4'/>")
    g += (f"<path d='M {cx - tw / 2:.1f},{by - lh + h * .04:.1f} L {cx - tw / 2:.1f},{ty + tw * .4:.1f} "
          f"Q {cx - tw / 2:.1f},{ty:.1f} {cx:.1f},{ty:.1f} Q {cx + tw / 2:.1f},{ty:.1f} {cx + tw / 2:.1f},{ty + tw * .4:.1f} "
          f"L {cx + tw / 2:.1f},{by - lh + h * .04:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>")
    g += f"<circle cx='{cx:.1f}' cy='{by - h + hr:.1f}' r='{hr:.1f}' fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>"
    return g + "</g>"


def doorframe(x, top, w, h, open_door=True):
    """Wooden door frame; the opening shows a warm room. Returns svg and the jamb x (right jamb, where marks go)."""
    t = 34
    g = f"<rect x='{x + 10}' y='{top + 12}' width='{w}' height='{h}' fill='{INK}' opacity='.1'/>"
    g += f"<rect x='{x}' y='{top}' width='{w}' height='{h}' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
    ix, iw = x + t, w - 2 * t
    g += f"<rect x='{ix}' y='{top + t}' width='{iw}' height='{h - t}' fill='{ROOM}' stroke='{INK}' stroke-width='4'/>"
    g += f"<path d='M {ix},{top + h} L {ix + iw},{top + h} L {ix + iw},{top + h - 60} L {ix},{top + h - 60} Z' fill='{FLOOR}'/>"
    if open_door:
        g += (f"<path d='M {ix},{top + t} L {ix + iw * .32},{top + t + 40} L {ix + iw * .32},{top + h - 18} L {ix},{top + h} Z' "
              f"fill='#F7F3EC' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
              f"<circle cx='{ix + iw * .27:.1f}' cy='{top + h * .56:.1f}' r='7' fill='{INK}'/>")
    return g


def marks(jx, top, items, lw=70):
    """Pencil height marks on the right jamb. items: (y, text, state) with state 'old' (grey) / 'new' (mint) / 'empty'."""
    g = ""
    for y, txt, st in items:
        col = {"old": GREY_D, "new": MINT_D, "empty": GREY_D}[st]
        d = " stroke-dasharray='8 6'" if st == "empty" else ""
        g += f"<line x1='{jx - 4}' y1='{y}' x2='{jx + lw}' y2='{y}' stroke='{col}' stroke-width='6' stroke-linecap='round'{d}/>"
        if txt:
            fill = MINT_L if st == "new" else "#FFFFFF"
            g += tag(jx + lw + 20 + (len(txt) * 26 * .55 + 40) / 2, y + 2, txt, fill, col if st != "new" else INK, 26,
                     INK if st == "new" else None)
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        fx, ft, fw, fh = 230, 40, 360, 800
        g += doorframe(fx, ft, fw, fh)
        jx = fx + fw - 17
        g += marks(jx, ft, [(250, "גדלו איתכם", "old"), (330, "", "old"), (410, "", "old"), (490, "", "old"),
                            (660, "ומי מתחיל עכשיו?", "empty")])
        # grown-up kid (head at the top mark) walking out of the frame, grey hearts
        g += figure(130, 840, 580, "#FFFFFF")
        g += heart(130, 200, 1.4, "#FFFFFF", GREY_D) + heart(40, 330, 1.1, "#FFFFFF", GREY_D)
        g += bubble(410, 660, 42)
        g += note(870, 450, 1.4, MINT_D)
        return g + "</svg>"
    if k == "far":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        fx, ft, fw, fh = 420, 20, 330, 720
        g += doorframe(fx, ft, fw, fh)
        jx = fx + fw - 17
        g += marks(jx, ft, [(200, "", "old"), (260, "", "old"), (320, "", "old")], 50)
        # grown-up kids leaving to the left with grey hearts
        for x, h in ((300, 560), (130, 540)):
            g += figure(x, 740, h, "#FFFFFF")
        g += heart(300, 130, 1.3, "#FFFFFF", GREY_D) + heart(130, 150, 1.2, "#FFFFFF", GREY_D)
        g += arrow(250, 60, 90, 60, GREY_D, 6)
        # empty low spot inside the frame: no new kids
        g += figure(610, 740, 250, "none", dash=True)
        g += bubble(610, 410, 40)
        return g + "</svg>"
    if k == "near":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        fx, ft, fw, fh = 250, 20, 360, 740
        g += doorframe(fx, ft, fw, fh)
        jx = fx + fw - 17
        g += marks(jx, ft, [(200, "", "old"), (260, "", "old"), (510, "מתחילים עכשיו", "new")])
        # parent outside, two small kids inside the frame next to the new mark
        g += figure(130, 760, 540, MINT_L)
        g += figure(390, 760, 260, MINT) + figure(510, 760, 230, MINT_L)
        g += heart(130, 170, 1.4, MINT, INK) + heart(450, 440, 1.2, MINT, INK)
        g += note(860, 420, 1.3, MINT_D) + note(820, 640, 1.2, MINT_D)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='900' viewBox='0 0 {w} 900'>"
        sx = 800
        g += f"<rect x='{sx - 40}' y='20' width='80' height='860' rx='10' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
        for t in range(0, 840, 42):
            ln = 34 if t % 84 == 0 else 20
            g += f"<line x1='{sx - 40}' y1='{40 + t}' x2='{sx - 40 + ln}' y2='{40 + t}' stroke='{WOOD_D}' stroke-width='3'/>"
        rh = 168
        for i, l in enumerate(labels):
            last = i == n - 1
            cy = 800 - i * rh
            g += f"<line x1='{sx - 70}' y1='{cy}' x2='{sx + 60}' y2='{cy}' stroke='{MINT_D if not last else GREY_D}' stroke-width='7' stroke-linecap='round'{' stroke-dasharray=\"10 8\"' if last else ''}/>"
            g += f"<circle cx='{sx + 80}' cy='{cy}' r='30' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"7 5\"' if last else ''}/>"
            g += label(sx + 80, cy + 12, str(i + 1), INK, 34)
            tw = len(l) * 38 * .56 + 52
            rx = sx - 100 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<rect x='{rx:.1f}' y='{cy - 34}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, cy + 13, l, SUB if last else INK, 38)
        return g + "</svg>"
    if k == "both":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        fx, ft, fw, fh = 120, 20, 330, 680
        g += doorframe(fx, ft, fw, fh)
        jx = fx + fw - 17
        g += marks(jx, ft, [(180, "מי שגדל איתכם", "old"), (240, "", "old"), (470, "מי שמתחיל עכשיו", "new")])
        g += figure(300, 700, 240, MINT) + figure(400, 700, 210, MINT_L)
        g += heart(350, 400, 1.3, MINT, INK)
        g += note(820, 640, 1.3, MINT_D)
        return g + "</svg>"
    return ""


def wallpaper(end=False):
    g = ""
    for k in range(14):
        x = 40 + k * 80
        g += f"<line x1='{x}' y1='0' x2='{x}' y2='1350' stroke='{STRIPE}' stroke-width='6'/>"
    for row in range(7):
        for col in range(7):
            x = 80 + col * 160 + (80 if row % 2 else 0)
            y = 110 + row * 190
            g += note(x, y, .9, NOTE)
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_doorframe(spec):
    return frame(spec, scene, wallpaper, BG)
