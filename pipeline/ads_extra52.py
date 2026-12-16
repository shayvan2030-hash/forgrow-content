"""Extra ad layouts, set 52 (added 2026-12-16).

ad_balloons — carousel on a pale lemon-cream background with faint dotted wind swirls: hot-air balloons over a small
             neighbourhood (new illustration type: balloon envelopes with gores, baskets, ropes, a hand pump, rooftops).
             Business problem: competing with a big chain / a competitor with a much bigger budget. A neighbourhood
             bicycle shop (fictional, "המחשה") sees a big chain everywhere and tries to match it by being "bigger":
             posts for everyone, giveaways, promotion to the whole city — a budget fight it cannot win. A small business
             does not need the whole city; it needs the right people: a relevant organic audience close to what it
             offers, from which a route can start (discover -> follow -> keep seeing -> understand the offer -> maybe
             reach out or buy), shown as five numbered flags on a balloon's tether rope. ForGrow is shown only with the
             approved wording. No numbers, no dashboards, no real brands. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FBF5DC"
SWIRL = "#E9DDAE"
BIG = "#B9BDCC"
BIG_S = "#A1A6B8"
WICKER = "#B9875A"
GROUND = "#D7E6CC"
ROOF = "#E58E6B"
WALL = "#FFFFFF"

_uid = [0]


def balloon(cx, cy, r, main=MINT, alt="#FFFFFF", dash=False, op=1.0, basket=True, txt=None, fs=None):
    """Hot-air balloon: envelope centred at cx,cy (radius r), neck below, ropes and a wicker basket."""
    _uid[0] += 1
    cid = f"bl{_uid[0]}"
    d = " stroke-dasharray='12 9'" if dash else ""
    sw = max(3, min(6, r * .045))
    ny = cy + r * 1.25
    env = (f"M {cx - r * .2:.1f},{ny:.1f} C {cx - r * .62:.1f},{cy + r * .9:.1f} {cx - r:.1f},{cy + r * .5:.1f} {cx - r:.1f},{cy:.1f} "
           f"A {r:.1f} {r:.1f} 0 0 1 {cx + r:.1f},{cy:.1f} C {cx + r:.1f},{cy + r * .5:.1f} {cx + r * .62:.1f},{cy + r * .9:.1f} "
           f"{cx + r * .2:.1f},{ny:.1f} Z")
    g = f"<g opacity='{op}'><clipPath id='{cid}'><path d='{env}'/></clipPath>"
    g += f"<path d='{env}' fill='{main}'/>"
    if not dash:
        g += (f"<g clip-path='url(#{cid})'>"
              f"<ellipse cx='{cx:.1f}' cy='{cy + r * .15:.1f}' rx='{r * .62:.1f}' ry='{r * 1.3:.1f}' fill='{alt}'/>"
              f"<ellipse cx='{cx:.1f}' cy='{cy + r * .15:.1f}' rx='{r * .3:.1f}' ry='{r * 1.3:.1f}' fill='{main}'/>"
              f"<rect x='{cx - r:.1f}' y='{cy + r * .78:.1f}' width='{2 * r:.1f}' height='{r * .14:.1f}' fill='{INK}' opacity='.18'/></g>")
    g += f"<path d='{env}' fill='none' stroke='{INK}' stroke-width='{sw:.1f}' stroke-linejoin='round'{d}/>"
    if basket:
        by = ny + r * .42
        bw, bh = r * .46, r * .3
        for sx in (-1, 1):
            g += (f"<line x1='{cx + sx * r * .2:.1f}' y1='{ny:.1f}' x2='{cx + sx * bw / 2:.1f}' y2='{by:.1f}' stroke='{INK}' "
                  f"stroke-width='{sw * .7:.1f}'{d}/>")
        g += (f"<rect x='{cx - bw / 2:.1f}' y='{by:.1f}' width='{bw:.1f}' height='{bh:.1f}' rx='{bh * .18:.1f}' fill='{WICKER}' "
              f"stroke='{INK}' stroke-width='{sw:.1f}'{d}/>"
              f"<line x1='{cx - bw / 2:.1f}' y1='{by + bh * .38:.1f}' x2='{cx + bw / 2:.1f}' y2='{by + bh * .38:.1f}' stroke='{INK}' "
              f"stroke-width='{sw * .5:.1f}' opacity='.5'/>")
    if txt:
        f = fs or r * .3
        w = len(txt) * f * .58 + 36
        g += (f"<rect x='{cx - w / 2:.1f}' y='{cy - f * .95:.1f}' width='{w:.1f}' height='{f * 1.6:.1f}' rx='{f * .8:.1f}' "
              f"fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>" + label(cx, cy + f * .33, txt, INK if not dash else GREY_D, f))
    return g + "</g>"


def house(cx, by, w=110, h=80, roof=ROOF):
    x = cx - w / 2
    return (f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{WALL}' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M {x - 10:.1f},{by - h:.1f} L {cx:.1f},{by - h - w * .45:.1f} L {x + w + 10:.1f},{by - h:.1f} Z' fill='{roof}' "
            f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
            f"<rect x='{cx - w * .14:.1f}' y='{by - h * .55:.1f}' width='{w * .28:.1f}' height='{h * .55:.1f}' fill='{GREY}' stroke='{INK}' stroke-width='3'/>")


def ground(y, w, x0=0, h=140):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='{h}' fill='{GROUND}'/><line x1='{x0}' y1='{y}' x2='{x0 + w}' y2='{y}' stroke='{INK}' stroke-width='4'/>"


def pump(cx, by, s=1.0):
    """Hand air pump with a hose (the 'inflate to look bigger' attempt)."""
    g = f"<g transform='translate({cx:.1f} {by:.1f}) scale({s:.2f})'>"
    g += (f"<rect x='-60' y='-14' width='120' height='22' rx='8' fill='{INK}'/>"
          f"<rect x='-22' y='-200' width='44' height='190' rx='12' fill='#E2574C' stroke='{INK}' stroke-width='5'/>"
          f"<line x1='0' y1='-200' x2='0' y2='-260' stroke='{INK}' stroke-width='8'/>"
          f"<rect x='-56' y='-276' width='112' height='24' rx='12' fill='{INK}'/>")
    return g + "</g>"


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        g += ground(740, w)
        for x in (90, 250, 690, 850):
            g += house(x, 800, 100, 70)
        g += balloon(560, 250, 230, BIG, "#D6D9E3", txt="רשת גדולה", fs=48)
        g += balloon(170, 440, 82, MINT, "#FFFFFF")
        g += tag(205, 640, "חנות אופניים שכונתית", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        g += ground(700, w)
        g += balloon(330, 300, 250, "none", dash=True, basket=False)
        g += balloon(330, 330, 90, MINT, "#FFFFFF")
        g += label(330, 175, "?", GREY_D, 90)
        g += pump(780, 700, .95)
        g += (f"<path d='M 760,470 C 700,600 440,600 376,494' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/>")
        for x, by in ((70, 640), (590, 650), (880, 330)):
            g += person(x, by, 80, GREY, dash=True)
        g += arrow(110, 600, 40, 520, GREY_D, 5)
        g += arrow(905, 290, 930, 200, GREY_D, 5)
        g += tag(330, 770, "עוד פרסום לכולם, עוד תקציב", "#FFFFFF", GREY_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFDF4'/><g clip-path='url(#c{cx})'>")
            g += ground(560, 430, x0, 140)
            if good:
                g += house(cx - 120, 620, 90, 60) + house(cx + 130, 620, 90, 60)
                g += balloon(cx, 250, 90, MINT, "#FFFFFF")
                for x, by, f in ((cx - 130, 540, MINT), (cx - 45, 550, MINT_L), (cx + 45, 550, MINT),
                                 (cx + 130, 540, MINT_L)):
                    g += person(x, by, 72, f)
                g += heart(cx + 150, 150, .8, "#FFFFFF", MINT_D)
            else:
                g += balloon(cx, 175, 150, BIG, "#D6D9E3", basket=False)
                for x, by in ((cx - 140, 600), (cx + 150, 620)):
                    g += person(x, by, 56, GREY, dash=True)
                g += arrow(cx - 120, 520, cx - 190, 470, GREY_D, 5)
                g += arrow(cx + 170, 540, cx + 210, 470, GREY_D, 5)
                for x in (cx - 40, cx + 50):
                    g += house(x, 650, 70, 46, "#C9CCD8")
            g += "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "נראים מרחוק, לכולם", "#FFFFFF", GREY_D, 28)
        g += tag(235, 760, "קרובים לקהל הנכון", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        ys = [230 + i * 150 for i in range(n)]
        g += balloon(870, 62, 58, MINT, "#FFFFFF", basket=False)
        g += f"<line x1='870' y1='135' x2='870' y2='860' stroke='{INK}' stroke-width='6' stroke-dasharray='2 10' stroke-linecap='round'/>"
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<circle cx='870' cy='{y}' r='36' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='5'{d}/>"
                  + label(870, y + 13, str(i + 1), INK, 38))
            tw = len(l) * 40 * .56 + 48
            rx = 808 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += ground(560, w)
        for x in (90, 860):
            g += house(x, 620, 100, 66)
        g += balloon(330, 190, 120, MINT, "#FFFFFF")
        for x, by, f in ((520, 560, MINT), (620, 560, MINT_L), (720, 560, MINT), (420, 560, MINT_L), (230, 560, MINT)):
            g += person(x, by, 84, f)
        g += heart(700, 280, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def swirls(end=False):
    g = ""
    for row in range(6):
        for col in range(4):
            x = 60 + col * 280 + (140 if row % 2 else 0)
            y = 90 + row * 230
            g += (f"<path d='M {x},{y} C {x + 50},{y - 40} {x + 110},{y - 30} {x + 120},{y + 10} C {x + 128},{y + 44} "
                  f"{x + 84},{y + 52} {x + 70},{y + 26}' fill='none' stroke='{SWIRL}' stroke-width='5' stroke-dasharray='2 12' "
                  f"stroke-linecap='round'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_balloons(spec):
    return frame(spec, scene, swirls, BG)
