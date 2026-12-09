"""Extra ad layouts, set 45 (added 2026-12-09).

ad_vending — carousel on a pale sea-glass background with faint retro diagonal stripes: a vending machine.
            Business problem: on an ordering / listing platform the business is one more slot among dozens of
            look-alike options (fictional home kitchen / catering). People scroll the rows, compare price tags and
            pick the cheapest; nobody there knows who stands behind the product.
            A relevant organic audience = people who follow the business because it is relevant to them, keep
            seeing its content and get to know it beyond the price tag; for them a route can start
            (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy), shown as five
            numbered vending-machine buttons. Platforms are not presented as bad; no promised numbers.
            Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#D9ECE8"
STRIPE = "#C6E0DB"
BODY = "#E96F5B"      # machine body (warm coral)
BODY_D = "#C2523F"
GLASS = "#F4FAF9"
YEL = "#F8D66D"
LAV = "#C5CBEE"
POT = "#8799DB"


def item(cx, by, mine=False, price="₪39", s=1.0, dim=False):
    """Generic takeaway box on a shelf (fictional), with a small price tag beneath."""
    w, h = 74 * s, 70 * s
    fill = MINT if mine else GREY
    op = .55 if dim else 1
    g = f"<g opacity='{op}'>"
    g += (f"<path d='M {cx - w / 2:.1f},{by - h:.1f} L {cx + w / 2:.1f},{by - h:.1f} L {cx + w / 2 - 8 * s:.1f},{by:.1f} "
          f"L {cx - w / 2 + 8 * s:.1f},{by:.1f} Z' fill='{fill}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    g += (f"<path d='M {cx - w / 2 - 6 * s:.1f},{by - h:.1f} L {cx + w / 2 + 6 * s:.1f},{by - h:.1f} L {cx + w / 2 - 4 * s:.1f},{by - h - 16 * s:.1f} "
          f"L {cx - w / 2 + 4 * s:.1f},{by - h - 16 * s:.1f} Z' fill='#FFFFFF' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    if mine:
        g += heart(cx, by - h / 2, .75, "#FFFFFF", INK)
    g += "</g>"
    if price:
        g += (f"<rect x='{cx - 36 * s:.1f}' y='{by + 8:.1f}' width='{72 * s:.1f}' height='{30 * s:.1f}' rx='6' fill='#FFFFFF' "
              f"stroke='{INK}' stroke-width='3' opacity='{op}'/>" + label(cx, by + 8 + 23 * s, price, INK, 22 * s, 800))
    return g


def machine(cx, by, w=520, h=700, mine_slot=(1, 2), prices=None, dim_others=False, cheapest=None):
    """Generic vending machine: coral body, glass front with 4 shelves x 4 slots, keypad column, pickup tray."""
    x, y = cx - w / 2, by - h
    gw = w * .72
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='28' fill='{BODY}' stroke='{INK}' stroke-width='6'/>"
    g += f"<rect x='{x + 22:.1f}' y='{y + 22:.1f}' width='{w - 44:.1f}' height='44' rx='12' fill='{BODY_D}' stroke='{INK}' stroke-width='4'/>"
    for k in range(5):
        g += f"<circle cx='{x + 60 + k * (w - 120) / 4:.1f}' cy='{y + 44:.1f}' r='7' fill='{YEL}'/>"
    gx, gy, gh = x + 24, y + 88, h - 250
    g += f"<rect x='{gx:.1f}' y='{gy:.1f}' width='{gw:.1f}' height='{gh:.1f}' rx='14' fill='{GLASS}' stroke='{INK}' stroke-width='5'/>"
    rows, cols = 4, 4
    pitch = gh / rows
    sc = .82 if prices else min(.82, (pitch - 22) / 86)
    for r in range(rows):
        sy = gy + (r + 1) * pitch - (46 if prices else 8)
        g += f"<line x1='{gx + 10:.1f}' y1='{sy:.1f}' x2='{gx + gw - 10:.1f}' y2='{sy:.1f}' stroke='{INK}' stroke-width='4'/>"
        for c in range(cols):
            ix = gx + (c + .5) * gw / cols
            mine = (r, c) == tuple(mine_slot) if mine_slot else False
            p = prices[(r * cols + c) % len(prices)] if prices else None
            g += item(ix, sy, mine, p, sc, dim=dim_others and not mine)
            if cheapest and (r, c) == tuple(cheapest):
                g += f"<ellipse cx='{ix:.1f}' cy='{sy - 12:.1f}' rx='46' ry='60' fill='none' stroke='{GREY_D}' stroke-width='6'/>"
    g += f"<path d='M {gx + 30:.1f},{gy + 14:.1f} L {gx + 90:.1f},{gy + 14:.1f} L {gx + 20:.1f},{gy + 120:.1f} Z' fill='#FFFFFF' opacity='.5'/>"
    # keypad column
    kx = gx + gw + 18
    kw = x + w - 22 - kx
    g += f"<rect x='{kx:.1f}' y='{gy:.1f}' width='{kw:.1f}' height='{gh:.1f}' rx='12' fill='{BODY_D}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{kx + 12:.1f}' y='{gy + 14:.1f}' width='{kw - 24:.1f}' height='40' rx='6' fill='{INK}'/>"
    for r in range(4):
        for c in range(2):
            bx = kx + kw * (.3 + c * .4)
            g += f"<circle cx='{bx:.1f}' cy='{gy + 96 + r * 52:.1f}' r='16' fill='#FFFFFF' stroke='{INK}' stroke-width='3'/>"
    g += f"<rect x='{kx + kw / 2 - 8:.1f}' y='{gy + 320:.1f}' width='16' height='44' rx='6' fill='{INK}'/>"
    # pickup tray
    ty = gy + gh + 30
    g += f"<rect x='{gx:.1f}' y='{ty:.1f}' width='{gw:.1f}' height='90' rx='12' fill='{INK}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{gx + 16:.1f}' y='{ty + 14:.1f}' width='{gw - 32:.1f}' height='34' rx='8' fill='{BODY_D}'/>"
    return g


def button(cx, cy, r, num, fill, dash=False):
    d = " stroke-dasharray='10 8'" if dash else ""
    return (f"<circle cx='{cx}' cy='{cy + 7}' r='{r}' fill='{INK}'/>"
            f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{fill}' stroke='{INK}' stroke-width='5'{d}/>"
            + label(cx, cy + r * .36, num, INK, r))


def kitchen(cx, by, w=320):
    """Generic small home-kitchen storefront (fictional): window with a pot and a mint awning."""
    x = cx - w / 2; h = 230
    g = f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='10' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    g += (f"<path d='M {x - 16:.1f},{by - h + 4:.1f} L {x + w + 16:.1f},{by - h + 4:.1f} L {x + w:.1f},{by - h - 50:.1f} "
          f"L {x:.1f},{by - h - 50:.1f} Z' fill='{MINT}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    wx, ww = x + 26, w - 52
    g += f"<rect x='{wx:.1f}' y='{by - h + 34:.1f}' width='{ww:.1f}' height='120' rx='8' fill='#FFF4D6' stroke='{INK}' stroke-width='4'/>"
    pc = cx
    g += f"<path d='M {pc - 50:.1f},{by - 120:.1f} L {pc + 50:.1f},{by - 120:.1f} L {pc + 42:.1f},{by - 76:.1f} L {pc - 42:.1f},{by - 76:.1f} Z' fill='{POT}' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{pc - 58:.1f}' y='{by - 130:.1f}' width='116' height='12' rx='6' fill='{INK}'/>"
    for k in (-20, 0, 20):
        g += (f"<path d='M {pc + k:.1f},{by - 140:.1f} q -10,-14 0,-26 q 10,-12 0,-24' fill='none' stroke='{GREY_D}' "
              f"stroke-width='4' stroke-linecap='round'/>")
    g += f"<rect x='{x:.1f}' y='{by - 50:.1f}' width='{w:.1f}' height='50' fill='{LAV}' stroke='{INK}' stroke-width='4'/>"
    return g


def floor(y, x0=0, w=940):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='26' rx='13' fill='{STRIPE}' stroke='{INK}' stroke-width='4'/>"


PR = ["₪39", "₪42", "₪38", "₪45", "₪41", "₪36", "₪44", "₪40"]


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        g += machine(470, 720, 540, 700, mine_slot=(1, 2), prices=PR)
        g += floor(720)
        g += arrow(860, 270, 760, 300, MINT_D, 6, dash=False)
        g += tag(860, 230, "אתם", "#FFFFFF", MINT_D, 32)
        g += tag(470, 800, "עוד משבצת בין עשרות אפשרויות", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "price":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        g += machine(560, 690, 500, 660, mine_slot=(1, 2), prices=PR, dim_others=False, cheapest=(3, 1))
        g += floor(690)
        g += person(150, 690, 200, GREY)
        g += qbubble(150, 400, 44, GREY_D)
        g += arrow(215, 478, 412, 470, GREY_D, 6)
        g += tag(470, 750, "בוחרים לפי מחיר, לא לפי מי שמאחוריו", "#FFFFFF", GREY_D, 29)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#F6FBFA'/><g clip-path='url(#c{cx})'>")
            if good:
                g += kitchen(cx + 50, 590, 250)
                g += person(cx - 140, 590, 120, MINT) + person(cx - 66, 590, 104, MINT_L)
                g += heart(cx - 104, 380, 1.3, MINT_L, MINT_D)
            else:
                g += machine(cx + 45, 590, 250, 500, mine_slot=None, prices=None)
                g += person(cx - 130, 590, 112, GREY)
                g += qbubble(cx - 130, 410, 32, GREY_D)
            g += floor(590, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "משווים מחיר ועוברים הלאה", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "עוקבים כי זה רלוונטי להם", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        px, pw = 620, 300
        g += f"<rect x='{px}' y='10' width='{pw}' height='800' rx='30' fill='{BODY}' stroke='{INK}' stroke-width='6'/>"
        ys = [100 + i * 156 for i in range(n)]
        cols = [YEL, LAV, MINT_L, "#F49AB0", "#FFFFFF"]
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += button(px + pw / 2, y, 52, str(i + 1), cols[i], dash=last)
            tw = len(l) * 40 * .56 + 48
            rx = px - 40 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
            g += f"<line x1='{px - 40}' y1='{y}' x2='{px + pw / 2 - 56}' y2='{y}' stroke='{INK}' stroke-width='4' stroke-dasharray='2 10' stroke-linecap='round'/>"
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        g += kitchen(470, 560, 340)
        g += floor(560)
        for x, h, f in ((110, 140, MINT), (215, 124, MINT_L), (730, 130, MINT), (835, 142, MINT_L)):
            g += person(x, 560, h, f)
        return g + "</svg>"
    return ""


def stripes(end=False):
    g = ""
    for k in range(-14, 30):
        x = k * 90
        g += f"<line x1='{x}' y1='1350' x2='{x + 1350}' y2='0' stroke='{STRIPE}' stroke-width='22'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.45 if end else .6}'>{g}</svg>"


def ad_vending(spec):
    return frame(spec, scene, stripes, BG)
