"""Extra ad layouts, set 53 (added 2026-12-17).

ad_barrel — carousel on a soft powder-rose background with a faint scalloped lace-edge pattern: a wooden RAIN BARREL
            (new illustration type: staves, metal hoops, water level, a tap at the bottom with drops leaving, rain
            clouds, a gutter funnel). Business problem: a one-time-purchase business. A small bridal-dress studio
            (fictional, "המחשה") — every customer needs it once; after the wedding she is happy and supportive but does
            not need it again, so an audience made of past customers and their guests slowly "drains". The business
            needs a steady flow of NEW relevant people who are just starting to plan — a relevant organic audience from
            which a route can start (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or
            buy), shown as five numbered drops falling into the barrel. ForGrow only with the approved wording. No
            numbers, no dashboards, no real brands. Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FBEDEE"
LACE = "#F0D2D6"
WOOD = "#C98F5E"
WOOD_D = "#A8703F"
HOOP = "#6E7390"
WATER = MINT_L
OLD = "#C9CCD8"

_uid = [0]


def drop(cx, cy, s=1.0, fill=MINT, dash=False):
    d = " stroke-dasharray='6 5'" if dash else ""
    return (f"<path d='M {cx:.1f},{cy - 30 * s:.1f} C {cx + 6 * s:.1f},{cy - 16 * s:.1f} {cx + 20 * s:.1f},{cy - 4 * s:.1f} "
            f"{cx + 20 * s:.1f},{cy + 8 * s:.1f} A {20 * s:.1f} {20 * s:.1f} 0 0 1 {cx - 20 * s:.1f},{cy + 8 * s:.1f} "
            f"C {cx - 20 * s:.1f},{cy - 4 * s:.1f} {cx - 6 * s:.1f},{cy - 16 * s:.1f} {cx:.1f},{cy - 30 * s:.1f} Z' "
            f"fill='{fill}' stroke='{INK}' stroke-width='{3.5 * s:.1f}' stroke-linejoin='round'{d}/>")


def barrel(cx, by, w=300, h=380, level=.5, water=WATER, tap=True, out_drops=0, out_fill=OLD, txt=None):
    """Wooden rain barrel standing on y=by, water filled to `level` (0..1), tap at the lower right."""
    _uid[0] += 1
    cid = f"br{_uid[0]}"
    top = by - h
    hw = w / 2
    bulge = w * .07
    body = (f"M {cx - hw:.1f},{top:.1f} C {cx - hw - bulge:.1f},{top + h * .33:.1f} {cx - hw - bulge:.1f},{top + h * .67:.1f} "
            f"{cx - hw:.1f},{by:.1f} L {cx + hw:.1f},{by:.1f} C {cx + hw + bulge:.1f},{top + h * .67:.1f} "
            f"{cx + hw + bulge:.1f},{top + h * .33:.1f} {cx + hw:.1f},{top:.1f} Z")
    g = f"<clipPath id='{cid}'><path d='{body}'/></clipPath>"
    g += f"<path d='{body}' fill='{WOOD}'/>"
    g += f"<g clip-path='url(#{cid})'>"
    wy = by - h * level
    if level > 0:
        g += f"<rect x='{cx - hw - bulge:.1f}' y='{wy:.1f}' width='{w + 2 * bulge:.1f}' height='{by - wy:.1f}' fill='{water}' opacity='.9'/>"
        g += (f"<path d='M {cx - hw - bulge:.1f},{wy:.1f} q {w * .12:.1f},-14 {w * .25:.1f},0 t {w * .25:.1f},0 t {w * .25:.1f},0 "
              f"t {w * .25:.1f},0 t {w * .25:.1f},0' fill='none' stroke='{INK}' stroke-width='3' opacity='.35'/>")
    for k in range(1, 6):
        x = cx - hw + w * k / 6
        g += f"<line x1='{x:.1f}' y1='{top:.1f}' x2='{x:.1f}' y2='{by:.1f}' stroke='{WOOD_D}' stroke-width='3' opacity='.55'/>"
    g += "</g>"
    g += f"<path d='{body}' fill='none' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
    for fy in (.2, .8):
        y = top + h * fy
        g += (f"<line x1='{cx - hw - bulge * .55:.1f}' y1='{y:.1f}' x2='{cx + hw + bulge * .55:.1f}' y2='{y:.1f}' stroke='{HOOP}' "
              f"stroke-width='14'/><line x1='{cx - hw - bulge * .55:.1f}' y1='{y - 7:.1f}' x2='{cx + hw + bulge * .55:.1f}' "
              f"y2='{y - 7:.1f}' stroke='{INK}' stroke-width='2.5' opacity='.6'/>")
    g += (f"<ellipse cx='{cx:.1f}' cy='{top:.1f}' rx='{hw:.1f}' ry='{w * .07:.1f}' fill='{WOOD_D}' stroke='{INK}' stroke-width='5'/>"
          f"<ellipse cx='{cx:.1f}' cy='{top + 3:.1f}' rx='{hw * .82:.1f}' ry='{w * .05:.1f}' fill='{water if level > .97 else '#5B3A22'}' opacity='.9'/>")
    if tap:
        ty = by - h * .14
        tx = cx + hw + bulge * .7
        g += (f"<rect x='{tx - 6:.1f}' y='{ty - 12:.1f}' width='46' height='24' rx='6' fill='{HOOP}' stroke='{INK}' stroke-width='4'/>"
              f"<rect x='{tx + 26:.1f}' y='{ty + 4:.1f}' width='16' height='22' rx='4' fill='{HOOP}' stroke='{INK}' stroke-width='4'/>"
              f"<rect x='{tx + 12:.1f}' y='{ty - 30:.1f}' width='12' height='20' rx='3' fill='{INK}'/>")
        for i in range(out_drops):
            g += drop(tx + 34 + i * 30, ty + 52 + i * 50, .8, out_fill, dash=True)
    if txt:
        g += tag(cx, top + h * .5, txt, "#FFFFFF", INK, 30)
    return g


def cloud(cx, cy, s=1.0, fill="#FFFFFF", dash=False):
    d = " stroke-dasharray='10 8'" if dash else ""
    p = (f"M {cx - 110 * s:.1f},{cy + 30 * s:.1f} a {40 * s:.1f} {40 * s:.1f} 0 0 1 {20 * s:.1f},{-74 * s:.1f} "
         f"a {55 * s:.1f} {55 * s:.1f} 0 0 1 {100 * s:.1f},{-26 * s:.1f} a {45 * s:.1f} {45 * s:.1f} 0 0 1 {80 * s:.1f},{40 * s:.1f} "
         f"a {32 * s:.1f} {32 * s:.1f} 0 0 1 {20 * s:.1f},{60 * s:.1f} Z")
    return f"<path d='{p}' fill='{fill}' stroke='{INK}' stroke-width='{5 * s:.1f}' stroke-linejoin='round'{d}/>"


def floor(y, w, x0=0):
    return (f"<rect x='{x0}' y='{y}' width='{w}' height='140' fill='#EED9C9'/>"
            f"<line x1='{x0}' y1='{y}' x2='{x0 + w}' y2='{y}' stroke='{INK}' stroke-width='4'/>")


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        g += floor(760, w)
        g += barrel(400, 760, 330, 420, .3, out_drops=2)
        g += label(400, 250, "?", GREY_D, 120)
        g += arrow(250, 180, 350, 260, GREY_D, 6)
        g += arrow(560, 180, 450, 260, GREY_D, 6)
        g += tag(150, 140, "מי הבאה?", "#FFFFFF", MINT_D, 30)
        g += tag(760, 140, "מי הבאה?", "#FFFFFF", MINT_D, 30)
        g += tag(780, 835, "כבר התחתנו", "#FFFFFF", GREY_D, 28)
        return g + "</svg>"
    if k == "drain":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += floor(620, w)
        g += barrel(340, 620, 300, 360, .16, water=OLD, out_drops=2)
        for x, y, s in ((200, 120, .9), (340, 60, 1.1), (480, 130, .85), (280, 200, .7), (420, 205, .75)):
            g += heart(x, y, s, "#FFFFFF", GREY_D)
        for x, by in ((770, 470), (860, 510)):
            g += person(x, by, 86, GREY, dash=True)
        g += tag(735, 732, "מפרגנות, לא צריכות שוב", "#FFFFFF", GREY_D, 28)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFDFB'/><g clip-path='url(#c{cx})'>")
            g += floor(600, 430, x0)
            if good:
                g += cloud(cx + 10, 150, .9, "#FFFFFF")
                g += (f"<path d='M {cx - 70},250 L {cx + 70},250 L {cx + 22},330 L {cx + 22},380 L {cx - 22},380 L {cx - 22},330 Z' "
                      f"fill='{HOOP}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
                for x, y in ((cx - 40, 200), (cx + 40, 215), (cx, 235)):
                    g += drop(x, y, .7, MINT)
                g += drop(cx, 410, .7, MINT)
                g += barrel(cx, 600, 200, 160, .55, tap=False)
            else:
                g += cloud(cx + 10, 150, .9, OLD, dash=True)
                for x, y in ((cx - 170, 330), (cx - 90, 420), (cx + 120, 380), (cx + 180, 470), (cx - 150, 520), (cx + 60, 300)):
                    g += drop(x, y, .7, GREY, dash=True)
                g += barrel(cx, 600, 200, 160, .1, water=OLD, tap=False)
            g += "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "חשיפה לכולם, נופל לצדדים", "#FFFFFF", GREY_D, 27)
        g += tag(235, 760, "מי שמתחילים לתכנן", "#FFFFFF", MINT_D, 28)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        ys = [50 + i * 130 for i in range(n)]
        g += f"<line x1='862' y1='60' x2='862' y2='640' stroke='{INK}' stroke-width='5' stroke-dasharray='2 12' stroke-linecap='round'/>"
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += drop(862, y + 6, 1.7, "#FFFFFF" if last else MINT, dash=last)
            g += label(862, y + 30, str(i + 1), INK, 36)
            tw = len(l) * 40 * .56 + 48
            rx = 800 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<rect x='{rx:.1f}' y='{y - 28:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 20, l, SUB if last else INK, 40)
        g += barrel(862, 800, 110, 120, .6, tap=False)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += floor(600, w)
        g += cloud(300, 90, .8, "#FFFFFF")
        for x, y in ((270, 170), (330, 200)):
            g += drop(x, y, .6, MINT)
        g += barrel(300, 600, 250, 300, .7, tap=False)
        for x, by, f in ((560, 600, MINT), (660, 600, MINT_L), (760, 600, MINT), (860, 600, MINT_L)):
            g += person(x, by, 96, f)
        g += heart(720, 360, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def lace(end=False):
    g = ""
    for row in range(8):
        y = 60 + row * 180
        off = 45 if row % 2 else 0
        for col in range(13):
            x = -20 + off + col * 90
            g += (f"<path d='M {x},{y} a 45 45 0 0 0 90,0' fill='none' stroke='{LACE}' stroke-width='4'/>"
                  f"<circle cx='{x + 45}' cy='{y + 22}' r='5' fill='{LACE}'/>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.55 if end else 1}'>{g}</svg>"


def ad_barrel(spec):
    return frame(spec, scene, lace, BG)
