"""Extra ad layouts, set 47 (added 2026-12-11).

ad_orchard — carousel on a pale cream background with faint scattered leaves: a fruit tree whose fruit ripens slowly.
            Business problem: a long decision cycle. A fictional small kitchen-carpentry workshop: people who are
            interested today are not ready to order; they decide months later, and by then the workshop they saw once
            is no longer in front of them. Fruit on the branch = people who are not ready yet (green), and ripen with
            time (mint). A relevant organic audience = people who chose to follow and keep seeing the business while
            they decide; for them a route can start (discover -> follow -> keep seeing -> understand the offer ->
            maybe reach out or buy), shown as five numbered fruits ripening along a branch. No promised numbers.
            Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FFF4DE"
LEAF_BG = "#EFE0B8"
BARK = "#9A6B43"
LEAF = "#7FC49A"
LEAF_D = "#4E9A6E"
UNRIPE = "#CFE7A6"
WOOD = "#D9A86C"


def fruit(cx, cy, r, fill, dash=False):
    d = " stroke-dasharray='8 7'" if dash else ""
    return (f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='{fill}' stroke='{INK}' stroke-width='4'{d}/>"
            f"<path d='M {cx:.1f},{cy - r:.1f} q 2,-14 8,-18' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
            f"<ellipse cx='{cx + 14:.1f}' cy='{cy - r - 12:.1f}' rx='11' ry='6' fill='{LEAF}' stroke='{INK}' stroke-width='3' "
            f"transform='rotate(-25 {cx + 14:.1f} {cy - r - 12:.1f})'/>"
            f"<circle cx='{cx - r * .35:.1f}' cy='{cy - r * .35:.1f}' r='{r * .18:.1f}' fill='#FFFFFF' opacity='.7'/>")


def tree(cx, by, s=1.0, fruits=(), crown=LEAF):
    """Generic fruit tree. fruits: list of (dx, dy, r, fill) relative to the crown centre."""
    g = f"<g transform='translate({cx:.1f},{by:.1f}) scale({s})'>"
    g += (f"<path d='M -26,0 C -20,-80 -30,-150 -12,-230 L 14,-230 C 26,-150 18,-80 28,0 Z' fill='{BARK}' "
          f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g += f"<path d='M 0,-170 L -60,-240 M 4,-190 L 70,-250' stroke='{BARK}' stroke-width='18' stroke-linecap='round'/>"
    for (x, y, r) in ((-120, -300, 95), (110, -300, 100), (0, -380, 120), (-60, -250, 90), (70, -245, 90)):
        g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{crown}' stroke='{INK}' stroke-width='5'/>"
    # inner fill to hide inner strokes
    for (x, y, r) in ((-120, -300, 89), (110, -300, 94), (0, -380, 114), (-60, -250, 84), (70, -245, 84), (0, -300, 120)):
        g += f"<circle cx='{x}' cy='{y}' r='{r}' fill='{crown}'/>"
    for (x, y, rr, f) in fruits:
        g += fruit(x, y, rr, f)
    return g + "</g>"


def workshop(cx, by, w=300, h=220):
    """Generic small kitchen-carpentry workshop (fictional): gabled roof, open door with a cabinet inside."""
    x = cx - w / 2
    g = f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='8' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    g += (f"<path d='M {x - 20:.1f},{by - h + 6:.1f} L {cx:.1f},{by - h - 80:.1f} L {x + w + 20:.1f},{by - h + 6:.1f} Z' "
          f"fill='{MINT}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    dw = w * .42
    g += f"<rect x='{x + 22:.1f}' y='{by - h + 50:.1f}' width='{dw:.1f}' height='{h - 50:.1f}' rx='6' fill='#FFF0D4' stroke='{INK}' stroke-width='4'/>"
    # cabinet inside the door
    cx2 = x + 22 + dw / 2
    g += f"<rect x='{cx2 - dw * .32:.1f}' y='{by - 92:.1f}' width='{dw * .64:.1f}' height='80' rx='4' fill='{WOOD}' stroke='{INK}' stroke-width='3'/>"
    g += f"<line x1='{cx2:.1f}' y1='{by - 92:.1f}' x2='{cx2:.1f}' y2='{by - 12:.1f}' stroke='{INK}' stroke-width='3'/>"
    g += f"<circle cx='{cx2 - 8:.1f}' cy='{by - 52:.1f}' r='4' fill='{INK}'/><circle cx='{cx2 + 8:.1f}' cy='{by - 52:.1f}' r='4' fill='{INK}'/>"
    # window with a saw-tooth sign
    wx = x + 22 + dw + 22
    ww = x + w - 22 - wx
    g += f"<rect x='{wx:.1f}' y='{by - h + 50:.1f}' width='{ww:.1f}' height='90' rx='6' fill='#E6ECFA' stroke='{INK}' stroke-width='4'/>"
    g += f"<line x1='{wx + ww / 2:.1f}' y1='{by - h + 50:.1f}' x2='{wx + ww / 2:.1f}' y2='{by - h + 140:.1f}' stroke='{INK}' stroke-width='3'/>"
    return g


def ground(y, x0=0, w=940):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='24' rx='12' fill='{LEAF_BG}' stroke='{INK}' stroke-width='4'/>"


def phone_person(cx, by, h, fill, dash=False):
    g = person(cx, by, h, fill, dash=dash)
    g += (f"<rect x='{cx - h * .1:.1f}' y='{by - h * .5:.1f}' width='{h * .2:.1f}' height='{h * .3:.1f}' rx='5' "
          f"fill='{INK}'/><rect x='{cx - h * .07:.1f}' y='{by - h * .47:.1f}' width='{h * .14:.1f}' height='{h * .2:.1f}' rx='3' fill='#E6ECFA'/>")
    return g


GREENS = [(-130, -300, 30), (100, -330, 30), (-20, -420, 30), (40, -250, 28), (-70, -230, 28), (150, -260, 26)]


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='820' viewBox='0 0 {w} 820'>"
        fr = [(x, y, r, UNRIPE) for (x, y, r) in GREENS]
        g += tree(600, 650, 1.05, fr)
        g += ground(650)
        g += phone_person(180, 650, 170, GREY) + phone_person(310, 650, 150, "#FFFFFF")
        g += qbubble(180, 410, 38, GREY_D) + qbubble(310, 430, 34, GREY_D)
        g += tag(470, 740, "מתעניינים היום. מחליטים בעוד חודשים", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += workshop(760, 600, 260, 200)
        g += ground(600)
        # one person saw a post once, then walks away along a long dashed road over months
        g += f"<path d='M 600,560 L 40,560' fill='none' stroke='{GREY_D}' stroke-width='6' stroke-dasharray='3 14' stroke-linecap='round'/>"
        for x, t in ((470, "ראו פוסט"), (300, "חודש"), (130, "עוד חודש")):
            g += f"<line x1='{x}' y1='600' x2='{x}' y2='300' stroke='{BARK}' stroke-width='10' stroke-linecap='round'/>"
            tw = len(t) * 26 * .6 + 34
            g += (f"<rect x='{x - tw / 2:.1f}' y='250' width='{tw:.1f}' height='52' rx='10' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
                  + label(x, 285, t, GREY_D, 26, 800))
        g += person(390, 600, 130, GREY, dash=True)
        g += person(215, 600, 130, GREY, dash=True)
        g += phone_person(60, 600, 140, GREY)
        g += qbubble(60, 400, 36, GREY_D)
        g += tag(470, 700, "כשמחליטים, כבר לא זוכרים מאיפה", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFBF2'/><g clip-path='url(#c{cx})'>")
            if good:
                fr = [(-110, -300, 30, MINT), (90, -320, 30, MINT_L), (-10, -410, 30, MINT), (50, -240, 28, MINT_L), (-70, -230, 28, UNRIPE)]
                g += tree(cx + 10, 600, .78, fr)
                g += phone_person(cx - 140, 600, 120, MINT) + phone_person(cx + 150, 600, 112, MINT_L)
                g += heart(cx - 140, 440, .7, "#FFFFFF", MINT_D) + heart(cx + 150, 450, .7, "#FFFFFF", MINT_D)
            else:
                fr = [(-110, -300, 30, UNRIPE), (90, -320, 30, UNRIPE), (-10, -410, 30, UNRIPE)]
                g += tree(cx + 50, 600, .78, fr)
                g += person(cx - 150, 600, 112, GREY, dash=True)
                g += arrow(cx - 120, 520, cx - 200, 520, GREY_D, 6)
                g += qbubble(cx - 150, 420, 32, GREY_D)
            g += ground(600, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "ראו פעם אחת והמשיכו", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "ממשיכים לראות עד שמוכנים", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        ys = [90 + i * 160 for i in range(n)]
        bx = [830, 860, 870, 860, 830]
        # branch running down the right side
        g += (f"<path d='M 905,20 C 860,200 900,420 880,560 S 840,760 860,830' fill='none' stroke='{BARK}' stroke-width='22' "
              f"stroke-linecap='round'/>")
        cols = [UNRIPE, "#DDEFB2", MINT_L, MINT, MINT]
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += f"<line x1='{bx[i] + 20}' y1='{y - 10}' x2='{bx[i] + 50}' y2='{y - 30}' stroke='{BARK}' stroke-width='8' stroke-linecap='round'/>"
            g += fruit(bx[i], y + 6, 40, cols[i], dash=last)
            g += label(bx[i], y + 18, str(i + 1), INK, 34)
            tw = len(l) * 40 * .56 + 48
            rx = bx[i] - 70 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='660' viewBox='0 0 {w} 660'>"
        fr = [(-120, -300, 30, MINT), (100, -330, 30, MINT_L), (-20, -420, 30, MINT), (40, -250, 28, UNRIPE), (-70, -230, 28, MINT_L)]
        g += tree(250, 590, .88, fr)
        g += workshop(690, 590, 300, 220)
        g += ground(590)
        for x, h, f in ((70, 120, MINT_L), (440, 130, MINT), (900, 110, MINT_L)):
            g += person(x, 590, h, f)
        return g + "</svg>"
    return ""


def leaves(end=False):
    g = ""
    pts = [(45, 440), (1040, 470), (140, 1180), (960, 1140), (520, 1275), (45, 860), (1040, 980), (300, 60), (820, 60)]
    for k, (x, y) in enumerate(pts):
        rot = (k * 47) % 360
        g += (f"<g transform='translate({x},{y}) rotate({rot})'>"
              f"<path d='M 0,-30 C 22,-16 22,16 0,30 C -22,16 -22,-16 0,-30 Z' fill='{LEAF_BG}'/>"
              f"<line x1='0' y1='-26' x2='0' y2='26' stroke='{BG}' stroke-width='3'/></g>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .9}'>{g}</svg>"


def ad_orchard(spec):
    return frame(spec, scene, leaves, BG)
