"""Extra ad layouts, set 48 (added 2026-12-12).

ad_giftbox — carousel on a soft peach wrapping-paper background with faint white sparkles: a wrapped gift box.
            Business problem: launching something new. A fictional neighbourhood patisserie starts baking workshops,
            announces them, and the announcement reaches mostly people who were never looking for this (they pass by,
            the box stays closed). A relevant organic audience = people the new offer actually fits, who chose to
            follow and keep seeing the business, so they see the new thing, understand it and may open it; for them a
            route can start (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy),
            shown as five numbered gift tags hanging from one ribbon. No promised numbers. Illustration only.
            Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FCE8DC"
SPARK = "#FFFFFF"
WRAP = "#8799DB"      # periwinkle wrapping paper (logo palette)
WRAP_D = "#6F82C9"
RIBBON = MINT
TABLE = "#E7C9A9"
TABLE_D = "#C9A27C"


def gift(cx, by, w, h, wrap=WRAP, ribbon=RIBBON, open_=False, dash=False, tagtxt=None, tagfs=26):
    """Generic wrapped gift box. by = bottom y. open_: lid lifted, glow inside."""
    d = " stroke-dasharray='10 8'" if dash else ""
    x = cx - w / 2
    lid_h = h * .2
    g = ""
    if open_:
        # glow rays out of the open box
        for k in range(-2, 3):
            g += (f"<line x1='{cx + k * w * .14:.1f}' y1='{by - h - 6:.1f}' x2='{cx + k * w * .26:.1f}' y2='{by - h - h * .5:.1f}' "
                  f"stroke='{MINT}' stroke-width='8' stroke-linecap='round' opacity='.75'/>")
    # body
    g += f"<rect x='{x:.1f}' y='{by - h + lid_h:.1f}' width='{w:.1f}' height='{h - lid_h:.1f}' rx='8' fill='{wrap}' stroke='{INK}' stroke-width='5'{d}/>"
    # polka dots on paper
    for i in range(3):
        for j in range(2):
            px = x + w * (.2 + .3 * i)
            py = by - h + lid_h + (h - lid_h) * (.3 + .4 * j)
            if abs(px - cx) > w * .1:
                g += f"<circle cx='{px:.1f}' cy='{py:.1f}' r='{w * .03:.1f}' fill='#FFFFFF' opacity='.35'/>"
    g += f"<rect x='{cx - w * .07:.1f}' y='{by - h + lid_h:.1f}' width='{w * .14:.1f}' height='{h - lid_h:.1f}' fill='{ribbon}' stroke='{INK}' stroke-width='4'/>"
    # lid
    if open_:
        g += (f"<g transform='rotate(-18 {x - 10:.1f} {by - h + lid_h:.1f})'>"
              f"<rect x='{x - 14:.1f}' y='{by - h - 30:.1f}' width='{w + 28:.1f}' height='{lid_h:.1f}' rx='8' fill='{wrap}' stroke='{INK}' stroke-width='5'/>"
              f"<rect x='{cx - w * .07:.1f}' y='{by - h - 30:.1f}' width='{w * .14:.1f}' height='{lid_h:.1f}' fill='{ribbon}' stroke='{INK}' stroke-width='4'/></g>")
    else:
        g += f"<rect x='{x - 14:.1f}' y='{by - h:.1f}' width='{w + 28:.1f}' height='{lid_h:.1f}' rx='8' fill='{wrap}' stroke='{INK}' stroke-width='5'{d}/>"
        g += f"<rect x='{cx - w * .07:.1f}' y='{by - h:.1f}' width='{w * .14:.1f}' height='{lid_h:.1f}' fill='{ribbon}' stroke='{INK}' stroke-width='4'/>"
        # bow
        bw = w * .22
        top = by - h
        g += (f"<path d='M {cx:.1f},{top:.1f} C {cx - bw * 1.2:.1f},{top - bw * 1.1:.1f} {cx - bw * 1.6:.1f},{top - bw * .1:.1f} {cx:.1f},{top:.1f} Z' "
              f"fill='{ribbon}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
              f"<path d='M {cx:.1f},{top:.1f} C {cx + bw * 1.2:.1f},{top - bw * 1.1:.1f} {cx + bw * 1.6:.1f},{top - bw * .1:.1f} {cx:.1f},{top:.1f} Z' "
              f"fill='{ribbon}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
              f"<circle cx='{cx:.1f}' cy='{top - 4:.1f}' r='{w * .045 + 4:.1f}' fill='{ribbon}' stroke='{INK}' stroke-width='4'/>")
    if tagtxt:
        tw = len(tagtxt) * tagfs * .6 + 70
        tx = x + w + 30
        ty = by - h + lid_h + 40
        hx, hy = tx + 22, ty + tagfs * .95
        g += (f"<path d='M {x + w - 4:.1f},{by - h + lid_h + 18:.1f} Q {x + w + 20:.1f},{by - h + lid_h + 10:.1f} {hx:.1f},{hy:.1f}' "
              f"fill='none' stroke='{INK}' stroke-width='3'/>")
        g += (f"<g transform='rotate(8 {hx:.1f} {hy:.1f})'><rect x='{tx:.1f}' y='{ty:.1f}' width='{tw:.1f}' height='{tagfs * 1.9:.1f}' rx='10' "
              f"fill='#FFFFFF' stroke='{INK}' stroke-width='4'/><circle cx='{hx:.1f}' cy='{hy:.1f}' r='6' fill='{BG}' stroke='{INK}' stroke-width='3'/>"
              + label(tx + 40 + (tw - 40) / 2, ty + tagfs * 1.3, tagtxt, INK, tagfs, 900) + "</g>")
    return g


def table(x0, y, w):
    return (f"<rect x='{x0}' y='{y}' width='{w}' height='26' rx='8' fill='{TABLE}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{x0 + 40}' y='{y + 26}' width='18' height='70' fill='{TABLE_D}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{x0 + w - 58}' y='{y + 26}' width='18' height='70' fill='{TABLE_D}' stroke='{INK}' stroke-width='4'/>")


def baker(cx, by, h):
    """Fictional business owner in a chef's hat (mint)."""
    g = person(cx, by, h, MINT)
    hr = h * .19
    top = by - h
    g += (f"<path d='M {cx - hr * .9:.1f},{top + hr * .25:.1f} C {cx - hr * 1.3:.1f},{top - hr * .9:.1f} {cx - hr * .2:.1f},{top - hr * 1.3:.1f} {cx:.1f},{top - hr * .7:.1f} "
          f"C {cx + hr * .2:.1f},{top - hr * 1.3:.1f} {cx + hr * 1.3:.1f},{top - hr * .9:.1f} {cx + hr * .9:.1f},{top + hr * .25:.1f} Z' "
          f"fill='#FFFFFF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g


def floor(y, x0=0, w=940):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='18' rx='9' fill='#F2D2BF' stroke='{INK}' stroke-width='4'/>"


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        g += floor(660)
        g += table(250, 500, 420)
        g += gift(420, 500, 290, 300, tagtxt="חדש: סדנאות", tagfs=28)
        g += baker(110, 660, 210)
        g += arrow(200, 450, 250, 420, MINT_D, 6)
        g += tag(470, 750, "השקה חדשה. ועוד לא ברור למי היא תגיע", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += floor(600)
        g += baker(840, 600, 170)
        g += gift(690, 600, 160, 140)
        # passers-by who were not looking for this: walk on, look away
        for x, h in ((470, 140), (300, 130), (120, 145)):
            g += person(x, 600, h, GREY, dash=True)
            g += arrow(x - 30, 600 - h * .45, x - 110, 600 - h * .45, GREY_D, 6)
        g += qbubble(470, 400, 34, GREY_D) + qbubble(120, 395, 34, GREY_D)
        g += tag(470, 700, "ראו את ההכרזה. זה לא מה שחיפשו", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFF7F1'/><g clip-path='url(#c{cx})'>")
            if good:
                g += gift(cx, 600, 170, 150, open_=True)
                g += person(cx - 150, 600, 130, MINT) + person(cx + 150, 600, 122, MINT_L)
                g += heart(cx - 150, 410, .8, "#FFFFFF", MINT_D) + heart(cx + 150, 420, .8, "#FFFFFF", MINT_D)
                g += heart(cx, 250, .8, "#FFFFFF", MINT_D)
            else:
                g += gift(cx + 40, 600, 170, 150, wrap="#C7CBDA", ribbon="#E5E7EE")
                g += person(cx - 140, 600, 125, GREY, dash=True)
                g += arrow(cx - 110, 540, cx - 200, 540, GREY_D, 6)
                g += qbubble(cx - 140, 420, 32, GREY_D)
            g += floor(600, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "עברו ליד הקופסה", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "מתאים להם, אז פותחים", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        ys = [100 + i * 160 for i in range(n)]
        # one ribbon running down the right side, tags hang from it
        g += (f"<path d='M 880,10 C 930,160 840,300 890,430 S 850,700 890,830' fill='none' stroke='{RIBBON}' stroke-width='22' "
              f"stroke-linecap='round'/>"
              f"<path d='M 880,10 C 930,160 840,300 890,430 S 850,700 890,830' fill='none' stroke='{INK}' stroke-width='3' opacity='.35'/>")
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='10 8'" if last else ""
            tx = 760
            g += f"<line x1='{tx + 50}' y1='{y - 30}' x2='{884}' y2='{y - 52}' stroke='{INK}' stroke-width='3'/>"
            # numbered gift tag
            g += (f"<path d='M {tx},{y - 40} L {tx + 70},{y - 40} L {tx + 96},{y} L {tx + 70},{y + 40} L {tx},{y + 40} Z' "
                  f"fill='{MINT if not last else '#FFFFFF'}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>"
                  f"<circle cx='{tx + 74}' cy='{y}' r='7' fill='{BG}' stroke='{INK}' stroke-width='3'/>")
            g += label(tx + 34, y + 13, str(i + 1), INK, 38)
            tw = len(l) * 40 * .56 + 48
            rx = tx - 26 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='660' viewBox='0 0 {w} 660'>"
        g += floor(590)
        g += table(290, 440, 360)
        g += gift(470, 440, 200, 170, open_=True)
        for x, h, f in ((90, 130, MINT_L), (220, 140, MINT), (720, 140, MINT), (860, 125, MINT_L)):
            g += person(x, 590, h, f)
        g += heart(220, 400, .8, "#FFFFFF", MINT_D) + heart(720, 400, .8, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def sparkles(end=False):
    g = ""
    pts = [(50, 450), (1035, 480), (130, 1185), (965, 1150), (530, 1280), (50, 880), (1035, 990), (300, 70), (820, 70)]
    for k, (x, y) in enumerate(pts):
        s = 1 + (k % 3) * .3
        g += (f"<path transform='translate({x},{y}) scale({s})' d='M 0,-22 C 4,-6 6,-4 22,0 C 6,4 4,6 0,22 C -4,6 -6,4 -22,0 C -6,-4 -4,-6 0,-22 Z' "
              f"fill='{SPARK}'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else .95}'>{g}</svg>"


def ad_giftbox(spec):
    return frame(spec, scene, sparkles, BG)
