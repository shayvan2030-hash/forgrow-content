"""Extra ad layouts, set 58 (added 2026-12-22).

ad_wardrobe — carousel on a pale aqua background with a faint pattern of clothes hangers: an overflowing / tidy
              WARDROBE (new illustration type). Business problem: A SERVICE PEOPLE DON'T KNOW EXISTS, so nobody
              searches for it. A small home-organising service (fictional, "המחשה"): people live with a bursting closet
              and assume that is just how it is. A relevant organic audience = people who have the need and can meet the
              solution in the content; the route (discover -> follow -> keep seeing -> understand the offer -> maybe
              reach out or buy) is shown as five numbered drawers, read from top to bottom.
              ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands.
              Original logo on a navy tile (frame from ads_extra31).
"""
from ads_extra28 import label, bubble, person
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#DDF0F3"
HANG = "#B9DCE2"
WOOD = "#D9AE78"
WOOD_D = "#B98A52"
INSIDE = "#7A5630"
BACK = "#F3E3CB"
PERI = "#8799DB"
LAV = "#C5CBEE"
CORAL = "#EE8B78"
SUN = "#F3C969"
WHITE = "#FFFFFF"


def shirt(cx, cy, s=1.0, col=MINT, rot=0):
    """T-shirt, collar at the top, centred on (cx, cy); about 120 x 110 at s=1."""
    return (f"<path transform='translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s:.2f})' "
            f"d='M -18,-50 Q 0,-34 18,-50 L 40,-44 L 64,-12 L 42,4 L 34,-6 L 34,56 L -34,56 L -34,-6 L -42,4 L -64,-12 L -40,-44 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{4 / s:.1f}' stroke-linejoin='round'/>")


def sock(cx, cy, s=1.0, col=CORAL, rot=0):
    return (f"<path transform='translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s:.2f})' "
            f"d='M -14,-40 L 14,-40 L 14,8 Q 16,16 30,20 Q 46,26 40,40 L 0,40 Q -16,38 -14,20 Z' "
            f"fill='{col}' stroke='{INK}' stroke-width='{4 / s:.1f}' stroke-linejoin='round'/>"
            f"<path transform='translate({cx:.1f} {cy:.1f}) rotate({rot}) scale({s:.2f})' d='M -14,-26 L 14,-26' stroke='{INK}' stroke-width='{4 / s:.1f}'/>")


def hung(cx, y, s=1.0, col=MINT):
    """Shirt on a hanger; rail at height y."""
    return (f"<path d='M {cx:.1f},{y + 26 * s:.1f} L {cx:.1f},{y + 8 * s:.1f} Q {cx + 12 * s:.1f},{y - 4 * s:.1f} {cx:.1f},{y - 8 * s:.1f}' "
            f"fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>" + shirt(cx, y + 74 * s, s, col))


def folded(cx, by, w, cols):
    g = ""
    for k, c in enumerate(cols):
        g += (f"<rect x='{cx - w / 2:.1f}' y='{by - (k + 1) * 24:.1f}' width='{w}' height='24' rx='10' fill='{c}' stroke='{INK}' stroke-width='4'/>")
    return g


def wardrobe(cx, by, w=380, h=560, tidy=False):
    """Open wardrobe seen from the front, doors folded out to both sides."""
    x, y = cx - w / 2, by - h
    d = w * .27
    g = (f"<rect x='{x + 14}' y='{by - 6}' width='30' height='26' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
         f"<rect x='{x + w - 44}' y='{by - 6}' width='30' height='26' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>")
    for sg, x0 in ((-1, x), (1, x + w)):
        g += (f"<path d='M {x0:.1f},{y:.1f} L {x0 + sg * d:.1f},{y + 34:.1f} L {x0 + sg * d:.1f},{by + 26:.1f} L {x0:.1f},{by - 4:.1f} Z' "
              f"fill='{WOOD}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
              f"<circle cx='{x0 + sg * (d - 20):.1f}' cy='{by - h / 2 + 14:.1f}' r='8' fill='{MINT if tidy else BACK}' stroke='{INK}' stroke-width='4'/>")
    g += (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{WOOD}' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='{x - 16}' y='{y - 24}' width='{w + 32}' height='28' rx='8' fill='{WOOD_D}' stroke='{INK}' stroke-width='5'/>"
          f"<rect x='{x + 18}' y='{y + 20}' width='{w - 36}' height='{h - 38}' fill='{BACK if tidy else INSIDE}' stroke='{INK}' stroke-width='4'/>")
    s1 = y + h * .52
    s2 = y + h * .77
    for sy in (s1, s2):
        g += f"<rect x='{x + 18}' y='{sy:.1f}' width='{w - 36}' height='16' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
    g += f"<line x1='{x + 18}' y1='{y + 56}' x2='{x + w - 18}' y2='{y + 56}' stroke='{INK if tidy else LAV}' stroke-width='8'/>"
    k = w / 380
    if tidy:
        for i, c in enumerate((MINT, PERI, WHITE, MINT_L)):
            g += hung(x + w * (.2 + .2 * i), y + 56, .78 * k + .1, c)
        for i, cs in enumerate(((LAV, MINT, WHITE), (MINT_L, PERI, MINT))):
            g += folded(x + w * (.3 + .4 * i), s2, w * .3, cs)
        for i, c in enumerate((WHITE, MINT_L)):
            bx = x + w * (.3 + .4 * i)
            g += (f"<rect x='{bx - w * .16:.1f}' y='{by - 18 - 76 * k:.1f}' width='{w * .32:.1f}' height='{76 * k:.1f}' rx='6' fill='{c}' stroke='{INK}' stroke-width='4'/>"
                  f"<rect x='{bx - 20:.1f}' y='{by - 18 - 50 * k:.1f}' width='40' height='14' rx='7' fill='{WOOD}' stroke='{INK}' stroke-width='3'/>")
    else:
        it = ((.24, .22, 18, CORAL), (.5, .2, -14, PERI), (.76, .24, 24, SUN), (.36, .33, -38, LAV), (.65, .36, 40, WHITE),
              (.22, .44, 70, SUN), (.5, .45, 8, CORAL), (.78, .47, -62, PERI),
              (.27, .66, 100, PERI), (.52, .68, -24, SUN), (.77, .69, 60, CORAL), (.42, .72, 160, WHITE),
              (.26, .89, 30, LAV), (.52, .91, -70, CORAL), (.76, .9, 14, PERI))
        for fx, fy, r, c in it:
            g += shirt(x + w * fx, y + h * fy, .98 * k, c, r)
    return g


def spill(cx, by):
    """Clothes that fell out in front of the wardrobe."""
    return (shirt(cx - 190, by - 34, 1.05, SUN, 78) + shirt(cx - 60, by - 30, 1.1, CORAL, -96) + shirt(cx + 90, by - 32, 1.05, LAV, 84)
            + shirt(cx + 10, by - 66, 1.0, PERI, 160) + sock(cx + 215, by - 34, .9, CORAL, 14) + sock(cx - 290, by - 34, .8, MINT, -60))


def floor(y, w=940):
    return f"<rect x='0' y='{y}' width='{w}' height='12' rx='6' fill='{HANG}'/>"


def searchbar(cx, cy, w, txt="", col=SUB):
    """Generic empty search field: magnifier on the right (RTL)."""
    x = cx + w / 2 - 52
    g = (f"<rect x='{cx - w / 2}' y='{cy - 44}' width='{w}' height='88' rx='44' fill='{WHITE}' stroke='{INK}' stroke-width='5'/>"
         f"<circle cx='{x}' cy='{cy - 4}' r='17' fill='none' stroke='{INK}' stroke-width='6'/>"
         f"<line x1='{x - 12}' y1='{cy + 9}' x2='{x - 26}' y2='{cy + 24}' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>")
    return g + label(cx - 24, cy + 13, txt, col, 36, 700)


def cloud(cx, cy, rx, ry, tail):
    g = "".join(f"<circle cx='{tx}' cy='{ty}' r='{r}' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>" for tx, ty, r in tail)
    return g + f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='{WHITE}' stroke='{INK}' stroke-width='5'/>"


def handset(cx, cy, w=250, h=430):
    """Generic smartphone showing one picture (a tidy wardrobe) and a heart. No app interface."""
    return (f"<rect x='{cx - w / 2}' y='{cy - h / 2}' width='{w}' height='{h}' rx='34' fill='{INK}'/>"
            f"<rect x='{cx - w / 2 + 14}' y='{cy - h / 2 + 14}' width='{w - 28}' height='{h - 28}' rx='22' fill='{WHITE}'/>"
            f"<rect x='{cx - w / 2 + 14}' y='{cy - h / 2 + 50}' width='{w - 28}' height='{h - 150}' fill='{MINT_L}'/>"
            f"<g transform='translate({cx} {cy + h / 2 - 150}) scale(.56)'>{wardrobe(0, 0, 330, 540, True)}</g>"
            + heart(cx + w / 2 - 50, cy + h / 2 - 52, 1.1, MINT, INK)
            + f"<rect x='{cx - w / 2 + 36}' y='{cy + h / 2 - 68}' width='100' height='14' rx='7' fill='{LAV}'/>")


def bulb(cx, cy, s=1.0):
    g = f"<g transform='translate({cx} {cy}) scale({s})' stroke='{INK}' stroke-width='4' stroke-linecap='round'>"
    g += ("<path d='M -16,28 Q -16,16 -26,4 A 32 32 0 1 1 26,4 Q 16,16 16,28 Z' fill='#F3C969'/>"
          "<rect x='-14' y='28' width='28' height='14' rx='4' fill='#FFFFFF'/>")
    for x1, y1, x2, y2 in ((0, -60, 0, -76), (-44, -40, -56, -50), (44, -40, 56, -50), (-54, -6, -70, -6), (54, -6, 70, -6)):
        g += f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}'/>"
    return g + "</g>"


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>" + floor(770)
        g += wardrobe(520, 740, 440, 650) + spill(520, 738)
        g += bubble(110, 150, 62, MINT_D)
        return g + "</svg>"
    if k == "resigned":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>" + floor(740)
        g += wardrobe(690, 716, 290, 470) + shirt(610, 684, .9, SUN, 80) + shirt(740, 684, .9, CORAL, -96)
        g += person(260, 740, 260, GREY)
        g += cloud(235, 330, 200, 84, ((262, 456, 9), (254, 432, 14)))
        g += label(235, 345, "ככה זה, לא?", INK, 44)
        g += searchbar(470, 80, 760, "לא מחפשים. כי לא יודעים מה.")
        return g + "</svg>"
    if k == "meet":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>" + floor(740)
        g += handset(700, 430, 330, 580)
        g += person(150, 740, 220, MINT_L) + person(360, 740, 260, MINT)
        g += cloud(280, 250, 240, 104, ((352, 446, 9), (340, 408, 15)))
        g += label(280, 266, "אה, יש דבר כזה!", INK, 42)
        g += bulb(280, 92, 1.1)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        g += (f"<rect x='90' y='826' width='44' height='44' fill='{WOOD_D}' stroke='{INK}' stroke-width='5'/>"
              f"<rect x='806' y='826' width='44' height='44' fill='{WOOD_D}' stroke='{INK}' stroke-width='5'/>"
              f"<rect x='60' y='30' width='820' height='806' rx='10' fill='{WOOD}' stroke='{INK}' stroke-width='6'/>"
              f"<rect x='40' y='6' width='860' height='34' rx='10' fill='{WOOD_D}' stroke='{INK}' stroke-width='6'/>")
        for i, l in enumerate(labels):
            last = i == n - 1
            y = 60 + i * 154
            d = " stroke-dasharray='12 9'" if last else ""
            g += f"<rect x='86' y='{y}' width='768' height='136' rx='10' fill='{BACK if last else WHITE}' stroke='{INK}' stroke-width='5'{d}/>"
            g += f"<circle cx='776' cy='{y + 68}' r='40' fill='{WHITE if last else MINT}' stroke='{INK}' stroke-width='5'{d}/>"
            g += label(776, y + 83, str(i + 1), INK, 42)
            g += (f"<text x='706' y='{y + 84}' font-family='Heebo' font-weight='900' font-size='46' text-anchor='start' "
                  f"fill='{SUB if last else INK}' direction='rtl'>{l}</text>")
            g += f"<rect x='116' y='{y + 58}' width='64' height='20' rx='10' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
        return g + "</svg>"
    if k == "both":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>" + floor(680)
        g += wardrobe(660, 656, 330, 520, True)
        g += person(110, 680, 190, MINT_L) + person(250, 680, 230, MINT) + person(385, 680, 180, MINT_L)
        g += heart(250, 395, 1.5, MINT, INK)
        return g + "</svg>"
    return ""


def hangers(end=False):
    g = ""
    for r in range(10):
        for c in range(8):
            x = 60 + c * 150 + (75 if r % 2 else 0)
            y = 60 + r * 142
            if (300 < y < 1100) if end else y < 400:   # keep the text area clean
                continue
            g += (f"<path d='M {x},{y} q 12,-8 6,-18 q -10,-10 -16,2 M {x},{y} L {x - 38},{y + 26} L {x + 38},{y + 26} Z' "
                  f"fill='none' stroke='{HANG}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .6}'>{g}</svg>"


def ad_wardrobe(spec):
    return frame(spec, scene, hangers, BG)
