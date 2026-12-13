"""Extra ad layouts, set 49 (added 2026-12-13).

ad_feeder — carousel on a pale winter-sky background with soft bokeh circles: a garden bird feeder.
            Business problem: a niche offer. A fictional gluten-free bakery makes something that fits a very specific
            group of people, but its posts are scattered to everyone (crumbs thrown across a square): many stop for a
            moment, enjoy the picture and fly on, while the people who look for exactly this are spread out and may never
            see it. A relevant organic audience = the ones the offer is made for, who find the feeder, come back and keep
            seeing the business; for them a route can start (discover -> follow -> keep seeing -> understand the offer ->
            maybe reach out or buy), shown as five numbered birdhouses on a tree trunk. Birds are a metaphor for people;
            no promised numbers. Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#E4ECF6"
BOKEH = "#FFFFFF"
WOOD = "#B9875A"
WOOD_D = "#8E6440"
ROOF = "#E2574C"
SEED = "#E9C46A"
GRASS = "#CFE3C4"
PERI = "#8799DB"


def bird(cx, cy, s=1.0, fill=GREY, face=1, fly=False, dash=False, op=1):
    """Small round songbird. face=1 looks right, -1 looks left. fly: wings raised."""
    d = " stroke-dasharray='6 5'" if dash else ""
    st = f"stroke='{INK}' stroke-width='{3.5 / s:.2f}' stroke-linejoin='round'"
    g = f"<g opacity='{op}' transform='translate({cx:.1f} {cy:.1f}) scale({s * face:.3f} {s:.3f})'>"
    # tail
    g += f"<path d='M -30,4 L -58,-12 L -54,14 Z' fill='{fill}' {st}{d}/>"
    # body + head
    g += f"<ellipse cx='0' cy='6' rx='34' ry='26' fill='{fill}' {st}{d}/>"
    g += f"<circle cx='26' cy='-18' r='18' fill='{fill}' {st}{d}/>"
    g += f"<path d='M 42,-22 L 58,-16 L 42,-10 Z' fill='{SEED}' {st}/>"
    g += f"<circle cx='31' cy='-21' r='3.6' fill='{INK}'/>"
    if fly:
        g += f"<path d='M -6,0 C -10,-40 -34,-56 -46,-50 C -30,-34 -24,-16 -16,2 Z' fill='{fill}' {st}{d}/>"
    else:
        g += f"<path d='M -18,0 C -6,-8 14,-4 18,10 C 6,20 -10,18 -18,0 Z' fill='{fill}' {st}{d}/>"
        g += (f"<line x1='-4' y1='30' x2='-6' y2='44' stroke='{INK}' stroke-width='{4 / s:.2f}' stroke-linecap='round'/>"
              f"<line x1='10' y1='30' x2='12' y2='44' stroke='{INK}' stroke-width='{4 / s:.2f}' stroke-linecap='round'/>")
    return g + "</g>"


def feeder(cx, top, w=230, txt=None, seeds=True, hang=80):
    """Generic wooden hanging bird feeder: string, gabled roof, seed hopper, perch tray."""
    g = f"<line x1='{cx}' y1='{top - hang}' x2='{cx}' y2='{top}' stroke='{INK}' stroke-width='4'/>"
    rh = w * .3
    g += (f"<path d='M {cx - w / 2 - 20:.1f},{top + rh:.1f} L {cx:.1f},{top:.1f} L {cx + w / 2 + 20:.1f},{top + rh:.1f} Z' "
          f"fill='{ROOF}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    bh = w * .62
    by = top + rh
    g += f"<rect x='{cx - w / 2 + 14:.1f}' y='{by:.1f}' width='{w - 28:.1f}' height='{bh:.1f}' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    if seeds:
        sh = bh * .55
        g += f"<rect x='{cx - w / 2 + 20:.1f}' y='{by + bh - sh:.1f}' width='{w - 40:.1f}' height='{sh - 6:.1f}' fill='{SEED}'/>"
        for i in range(9):
            for j in range(3):
                px = cx - w / 2 + 32 + i * (w - 64) / 8
                py = by + bh - sh + 12 + j * sh * .3
                g += f"<ellipse cx='{px:.1f}' cy='{py:.1f}' rx='5' ry='3.5' fill='{WOOD_D}' opacity='.55'/>"
    g += f"<rect x='{cx - w / 2 - 10:.1f}' y='{by + bh:.1f}' width='{w + 20:.1f}' height='22' rx='6' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
    if txt:
        fs = 28
        tw = len(txt) * fs * .58 + 34
        g += (f"<rect x='{cx - tw / 2:.1f}' y='{by + 12:.1f}' width='{tw:.1f}' height='{fs * 1.5:.1f}' rx='8' fill='{MINT}' "
              f"stroke='{INK}' stroke-width='4'/>" + label(cx, by + 12 + fs * 1.08, txt, INK, fs))
    return g


def branch(y, x0=-20, x1=960):
    return (f"<path d='M {x0},{y + 18} C {x0 + 260},{y - 10} {x1 - 300},{y + 26} {x1},{y}' fill='none' stroke='{WOOD_D}' stroke-width='26' "
            f"stroke-linecap='round'/>"
            f"<path d='M {x0},{y + 18} C {x0 + 260},{y - 10} {x1 - 300},{y + 26} {x1},{y}' fill='none' stroke='{INK}' stroke-width='3' opacity='.3'/>")


def ground(y, x0=0, w=940):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='26' rx='13' fill='{GRASS}' stroke='{INK}' stroke-width='4'/>"


def crumbs(x0, x1, y, n=14):
    g = ""
    for k in range(n):
        x = x0 + (x1 - x0) * k / max(1, n - 1) + (k % 3) * 9
        g += f"<ellipse cx='{x:.1f}' cy='{y - (k % 2) * 6:.1f}' rx='7' ry='4' fill='{SEED}' stroke='{INK}' stroke-width='2'/>"
    return g


def baker(cx, by, h):
    """Fictional business owner in a chef's hat (mint)."""
    g = person(cx, by, h, MINT)
    hr = h * .19
    top = by - h
    g += (f"<path d='M {cx - hr * .9:.1f},{top + hr * .25:.1f} C {cx - hr * 1.3:.1f},{top - hr * .9:.1f} {cx - hr * .2:.1f},{top - hr * 1.3:.1f} {cx:.1f},{top - hr * .7:.1f} "
          f"C {cx + hr * .2:.1f},{top - hr * 1.3:.1f} {cx + hr * 1.3:.1f},{top - hr * .9:.1f} {cx + hr * .9:.1f},{top + hr * .25:.1f} Z' "
          f"fill='#FFFFFF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        g += branch(90)
        g += feeder(560, 190, 250, "ללא גלוטן", hang=105)
        # many birds fly past without stopping
        for x, y, s in ((200, 250, .9), (330, 160, .75), (120, 420, .8), (880, 330, .7), (800, 210, .7)):
            g += bird(x, y, s, GREY, face=-1, fly=True, dash=True)
        g += arrow(250, 330, 150, 340, GREY_D, 6)
        g += ground(700)
        g += baker(820, 700, 200)
        g += tag(470, 790, "מתאים לאנשים מסוימים מאוד", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        g += ground(600)
        g += baker(840, 600, 170)
        # crumbs thrown to everyone: arc of crumbs across the square
        g += (f"<path d='M 790,450 C 640,250 360,260 120,560' fill='none' stroke='{GREY_D}' stroke-width='5' stroke-dasharray='4 12' "
              f"stroke-linecap='round'/>")
        g += crumbs(90, 640, 596)
        for x, s in ((560, .85), (420, .8), (290, .9), (160, .8)):
            g += bird(x, 556, s, GREY, face=-1, dash=True)
        for x, y in ((380, 300), (220, 230)):
            g += bird(x, y, .75, GREY, face=-1, fly=True, dash=True, op=.8)
        g += arrow(330, 290, 250, 260, GREY_D, 6)
        g += qbubble(500, 420, 32, GREY_D)
        g += tag(470, 700, "עצרו לרגע. לא חיפשו בדיוק את זה", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#F7FAFE'/><g clip-path='url(#c{cx})'>")
            if good:
                g += f"<line x1='{x0}' y1='96' x2='{x0 + 430}' y2='92' stroke='{WOOD_D}' stroke-width='22' stroke-linecap='round'/>"
                g += feeder(cx, 170, 200, hang=78)
                g += bird(cx - 92, 322, .66, MINT, face=-1) + bird(cx + 92, 322, .66, MINT_L, face=1)
                g += bird(cx + 150, 250, .7, MINT, face=-1, fly=True)
                g += heart(cx - 120, 520, .8, "#FFFFFF", MINT_D) + heart(cx + 120, 520, .8, "#FFFFFF", MINT_D)
                g += bird(cx - 40, 570, .6, MINT_L, face=1)
            else:
                g += crumbs(x0 + 30, x0 + 400, 596, 12)
                for x, y in ((cx - 120, 220), (cx + 110, 170), (cx + 130, 390)):
                    g += bird(x, y, .7, GREY, face=-1, fly=True, dash=True)
                g += bird(cx + 60, 556, .7, GREY, face=-1, dash=True)
                g += arrow(cx - 40, 470, cx - 150, 470, GREY_D, 6)
                g += qbubble(cx + 20, 300, 30, GREY_D)
            g += ground(600, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "פיזור לכולם", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "מי שזה בדיוק בשבילו", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        ys = [110 + i * 160 for i in range(n)]
        # tree trunk on the right, a numbered birdhouse at each step
        g += f"<rect x='880' y='0' width='50' height='860' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='10 8'" if last else ""
            hx = 820
            fill = MINT if not last else "#FFFFFF"
            g += f"<line x1='{hx + 40}' y1='{y + 10}' x2='884' y2='{y + 10}' stroke='{INK}' stroke-width='6'/>"
            g += (f"<path d='M {hx - 52},{y - 22} L {hx},{y - 66} L {hx + 52},{y - 22} Z' fill='{ROOF if not last else '#FFFFFF'}' "
                  f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'{d}/>"
                  f"<rect x='{hx - 40}' y='{y - 22}' width='80' height='80' rx='6' fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>"
                  f"<circle cx='{hx}' cy='{y + 14}' r='24' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>")
            g += label(hx, y + 27, str(i + 1), INK, 36)
            tw = len(l) * 40 * .56 + 48
            rx = hx - 70 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 22:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 26, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='680' viewBox='0 0 {w} 680'>"
        g += branch(40)
        g += feeder(470, 130, 240, "ללא גלוטן", hang=80)
        g += bird(350, 316, .8, MINT, face=-1) + bird(590, 316, .8, MINT_L, face=1)
        g += bird(180, 260, .75, MINT, face=1, fly=True) + bird(780, 230, .7, MINT_L, face=-1, fly=True)
        g += ground(620)
        g += baker(110, 620, 170)
        g += heart(470, 520, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def bokeh(end=False):
    g = ""
    pts = [(60, 420, 46), (1030, 520, 60), (120, 1180, 54), (980, 1180, 40), (560, 1300, 36), (40, 860, 30), (1050, 900, 34),
           (300, 1230, 30), (800, 1280, 42)]
    for x, y, r in pts:
        g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{BOKEH}'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .85}'>{g}</svg>"


def ad_feeder(spec):
    return frame(spec, scene, bokeh, BG)
