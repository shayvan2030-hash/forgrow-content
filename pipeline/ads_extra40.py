"""Extra ad layouts, set 40 (added 2026-11-30).

ad_dollhouse — carousel on a warm sand background with a faint pattern of little roof lines: a two-storey house cut
          open like a dollhouse. Business problem: the person who enjoys the content is not the person who decides and
          pays. A tutoring centre (fictional) makes videos that students love and like, but the parents, who choose,
          compare and register, rarely see them. A relevant audience includes the people who actually decide; for them
          the content can start a route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out),
          shown as house-shaped cards. No promised numbers. Illustration only. Original logo on a navy tile.
"""
from ads_extra28 import label, person, tag
from ads_extra31 import frame, heart, qbubble, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#F3EAD9"
PAT = "#E5D6BB"
WALL = "#FFF9EF"
LIT = "#FFF1C2"
DIM = "#E4E0D8"
ROOF = "#E58467"
ROOF_D = "#B9573E"
WOOD = "#B9824E"
LAV = "#C5CBEE"
SUN = "#FFC94D"


def post(cx, cy, s=1.0, col=MINT, op=1):
    """A generic video-post card (rounded square with a play triangle). Not a real post."""
    w = 74 * s
    return (f"<g opacity='{op}'><rect x='{cx - w / 2:.1f}' y='{cy - w / 2:.1f}' width='{w:.1f}' height='{w:.1f}' rx='{12 * s:.1f}' "
            f"fill='{col}' stroke='{INK}' stroke-width='4'/>"
            f"<path d='M {cx - 11 * s:.1f},{cy - 15 * s:.1f} L {cx + 16 * s:.1f},{cy:.1f} L {cx - 11 * s:.1f},{cy + 15 * s:.1f} Z' "
            f"fill='#FFFFFF' stroke='{INK}' stroke-width='3' stroke-linejoin='round'/></g>")


def house(cx, by, w, h, top=LIT, bot=DIM, roof=ROOF):
    """Cut-open two-storey house; returns (svg, top_floor_y, bottom_floor_y). Floors are the y of each room's floor."""
    x0, y0, mid = cx - w / 2, by - h, by - h / 2
    rh = h * .32
    g = (f"<path d='M {x0 - 34:.1f},{y0 + 4:.1f} L {cx:.1f},{y0 - rh:.1f} L {x0 + w + 34:.1f},{y0 + 4:.1f} Z' fill='{roof}' "
         f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g += (f"<rect x='{x0 + w * .68:.1f}' y='{y0 - rh * .78:.1f}' width='{w * .09:.1f}' height='{rh * .5:.1f}' fill='{ROOF_D}' "
          f"stroke='{INK}' stroke-width='4'/>")
    g += f"<rect x='{x0:.1f}' y='{y0:.1f}' width='{w:.1f}' height='{h / 2:.1f}' fill='{top}' stroke='{INK}' stroke-width='5'/>"
    g += f"<rect x='{x0:.1f}' y='{mid:.1f}' width='{w:.1f}' height='{h / 2:.1f}' fill='{bot}' stroke='{INK}' stroke-width='5'/>"
    for fy in (mid, by):
        g += f"<rect x='{x0:.1f}' y='{fy - 12:.1f}' width='{w:.1f}' height='12' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
    return g, mid - 12, by - 12


def lamp(x, y0, lit=True, s=1.0):
    g = f"<line x1='{x:.1f}' y1='{y0:.1f}' x2='{x:.1f}' y2='{y0 + 40 * s:.1f}' stroke='{INK}' stroke-width='4'/>"
    g += (f"<path d='M {x - 28 * s:.1f},{y0 + 66 * s:.1f} L {x - 14 * s:.1f},{y0 + 40 * s:.1f} L {x + 14 * s:.1f},{y0 + 40 * s:.1f} "
          f"L {x + 28 * s:.1f},{y0 + 66 * s:.1f} Z' fill='{SUN if lit else GREY}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g


def student(cx, floor, s=1.0, fill=LAV, hearts=True):
    """Student on a beanie bag holding a phone, hearts rising (they enjoy the content)."""
    h = 150 * s
    g = (f"<ellipse cx='{cx:.1f}' cy='{floor - 22 * s:.1f}' rx='{78 * s:.1f}' ry='{30 * s:.1f}' fill='{SUN}' stroke='{INK}' stroke-width='4'/>")
    g += person(cx, floor - 30 * s, h, fill)
    px, py = cx - 34 * s, floor - 30 * s - h * .6
    g += (f"<rect x='{px - 15 * s:.1f}' y='{py - 26 * s:.1f}' width='{30 * s:.1f}' height='{50 * s:.1f}' rx='{6 * s:.1f}' "
          f"fill='{INK}' stroke='{INK}' stroke-width='3'/>"
          f"<rect x='{px - 10 * s:.1f}' y='{py - 20 * s:.1f}' width='{20 * s:.1f}' height='{36 * s:.1f}' rx='3' fill='{MINT_L}'/>")
    if hearts:
        for dx, dy, hs, f in ((-70, -h - 20, 1.3, "#F49AB0"), (-10, -h - 70, 1.0, "#FFFFFF"), (-110, -h - 95, .9, "#F49AB0")):
            g += heart(cx + dx * s, floor + dy * s, hs * s, f, INK)
    return g


def parent(cx, floor, s=1.0, fill=GREY, laptop=GREY):
    """Parent at a desk with a laptop: the one who chooses, compares and registers."""
    h = 160 * s
    g = person(cx + 10 * s, floor - 40 * s, h, fill)
    dx0, dw, dy = cx - 120 * s, 170 * s, floor - 92 * s
    g += f"<rect x='{dx0:.1f}' y='{dy:.1f}' width='{dw:.1f}' height='{14 * s:.1f}' rx='4' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
    for lx in (dx0 + 12 * s, dx0 + dw - 22 * s):
        g += f"<rect x='{lx:.1f}' y='{dy + 14 * s:.1f}' width='{10 * s:.1f}' height='{floor - dy - 14 * s:.1f}' fill='{WOOD}' stroke='{INK}' stroke-width='3'/>"
    lx, ly = dx0 + 30 * s, dy
    g += (f"<path d='M {lx:.1f},{ly:.1f} L {lx + 80 * s:.1f},{ly:.1f} L {lx + 92 * s:.1f},{ly - 62 * s:.1f} L {lx + 12 * s:.1f},{ly - 62 * s:.1f} Z' "
          f"fill='{laptop}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>")
    return g


def slot(cx, cy, w, h):
    return (f"<rect x='{cx - w / 2:.1f}' y='{cy - h / 2:.1f}' width='{w:.1f}' height='{h:.1f}' rx='10' fill='none' stroke='{GREY_D}' "
            f"stroke-width='3' stroke-dasharray='9 8'/>")


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        hs, tf, bf = house(520, 790, 620, 520)
        g += hs
        g += lamp(340, 282)
        g += student(620, tf, 1.15)
        g += parent(560, bf, 1.1)
        g += qbubble(380, bf - 200, 36, GREY_D)
        for x, y, s in ((110, 380, 1.0), (90, 500, .8)):
            g += post(x, y, s)
        g += (f"<path d='M 150,440 C 230,430 330,415 440,430' fill='none' stroke='{MINT_D}' stroke-width='6' stroke-dasharray='4 14' "
              f"stroke-linecap='round'/>")
        g += tag(470, 26, "התוכן מגיע לחדר אחד בבית", "#FFFFFF", SUB, 30)
        return g + "</svg>"
    if k == "same":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        hs, tf, bf = house(470, 700, 620, 520)
        g += hs
        g += student(600, tf, 1.05)
        g += parent(520, bf, 1.0)
        g += post(290, tf - 175, .9)
        g += post(380, tf - 120, .7)
        g += tag(330, tf - 48, "נהנים מהתוכן", "#FFFFFF", MINT_D, 28)
        g += tag(280, bf - 48, "בוחרים ונרשמים", "#FFFFFF", GREY_D, 28)
        g += slot(330, bf - 160, 74, 74)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        # right (read first): content reaches only the student room
        hs, tf, bf = house(705, 640, 380, 440, LIT, DIM)
        g += hs + student(760, tf, .72, hearts=False) + parent(720, bf, .7)
        g += post(640, tf - 120, .65)
        g += slot(640, bf - 110, 48, 48)
        g += tag(705, 720, "רק מי שנהנה", "#FFFFFF", GREY_D, 28)
        # left: content reaches the decider too
        hs, tf, bf = house(235, 640, 380, 440, LIT, LIT)
        g += hs + student(290, tf, .72, hearts=False) + parent(250, bf, .7, fill=MINT, laptop=MINT_L)
        g += post(170, tf - 120, .65) + post(170, bf - 110, .65)
        g += tag(235, 720, "גם מי שמחליט", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels); rows = ""
        for i, l in enumerate(labels):
            last = i == n - 1
            rows += (f"<div style='display:flex;align-items:center;gap:22px;background:#FFFFFF;"
                     f"border:4px {'dashed' if last else 'solid'} {INK};border-radius:14px;padding:12px 26px;margin-top:20px;"
                     f"box-shadow:8px 8px 0 rgba(16,27,79,.12)'>"
                     f"<span style='flex:none;position:relative;width:66px;height:62px;display:flex;align-items:flex-end;justify-content:center'>"
                     f"<span style='position:absolute;inset:0;clip-path:polygon(50% 0,100% 42%,100% 100%,0 100%,0 42%);"
                     f"background:{INK}'></span>"
                     f"<span style='position:absolute;inset:4px;clip-path:polygon(50% 0,100% 42%,100% 100%,0 100%,0 42%);"
                     f"background:{'#FFFFFF' if last else MINT}'></span>"
                     f"<span style='position:relative;font-size:30px;font-weight:900;color:{INK};line-height:1;padding-bottom:6px'>{i + 1}</span></span>"
                     f"<span style='font-size:40px;font-weight:900;color:{SUB if last else INK}'>{l}</span></div>")
        return f"<div style='width:760px;display:flex;flex-direction:column'>{rows}</div>"
    if k == "one":
        g = f"<svg width='{w}' height='640' viewBox='0 0 {w} 640'>"
        for cx, sc_ in ((790, .8), (470, .9), (150, .8)):
            hw, hh = 260 * sc_ / .8, 330 * sc_ / .8
            hs, tf, bf = house(cx, 620, hw, hh, LIT, LIT)
            g += hs
            g += person(cx + 40 * sc_, tf, 110 * sc_, LAV)
            g += person(cx - 40 * sc_, bf, 120 * sc_, MINT)
        g += post(310, 140, .8) + post(630, 150, .8)
        return g + "</svg>"
    return ""


def roofs(end=False):
    g = ""
    for r in range(10):
        for c in range(7):
            x = c * 170 + (85 if r % 2 else 0) - 40
            y = 60 + r * 140
            g += f"<path d='M {x},{y + 26} L {x + 34},{y} L {x + 68},{y + 26}' fill='none' stroke='{PAT}' stroke-width='5' stroke-linejoin='round'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_dollhouse(spec):
    return frame(spec, scene, roofs, BG)
