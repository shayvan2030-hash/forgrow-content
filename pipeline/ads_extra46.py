"""Extra ad layouts, set 46 (added 2026-12-10).

ad_boomerang — carousel on a warm apricot background with faint scattered paw prints: boomerangs.
            Business problem: satisfied customers who do not come back. A fictional neighbourhood dog-grooming shop
            (needed every few weeks): customers leave happy, then weeks pass with nothing of the business in front of
            them, and the next booking goes to whoever they saw last. Grey boomerangs fly off and never return.
            A relevant organic audience = people who follow the business because it is relevant to them and keep
            seeing its content between visits; for them a route can start
            (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy), shown as five
            numbered boomerang markers on a returning dashed arc. A mint boomerang curves back to the shop.
            No promised numbers. Illustration only. Original logo on a navy tile.
"""
import math
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FCE6D3"
PAW = "#F3CDAE"
WOOD = "#E0A45E"
LAV = "#C5CBEE"
POT = "#8799DB"


def boomerang(cx, cy, s=1.0, rot=0, fill=GREY, dash=False):
    """Simple V-shaped boomerang drawn as a thick outlined curve."""
    d = "M -60,22 Q -4,-44 60,22"
    da = " stroke-dasharray='14 12'" if dash else ""
    return (f"<g transform='translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({s})'>"
            f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='30' stroke-linecap='round'{da}/>"
            f"<path d='{d}' fill='none' stroke='{fill}' stroke-width='20' stroke-linecap='round'/></g>")


def trail(d, color=GREY_D, w=6):
    return (f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{w}' stroke-linecap='round' "
            f"stroke-dasharray='3 14'/>")


def dog(cx, by, s=1.0, fill="#FFFFFF"):
    """Generic small dog silhouette (fictional), facing left."""
    g = f"<g transform='translate({cx:.1f},{by:.1f}) scale({s})'>"
    g += f"<path d='M 46,-48 q 30,-14 28,-40' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>"
    for x in (-30, -12, 22, 40):
        g += f"<rect x='{x - 6}' y='-30' width='13' height='30' rx='6' fill='{fill}' stroke='{INK}' stroke-width='4'/>"
    g += f"<ellipse cx='5' cy='-46' rx='52' ry='26' fill='{fill}' stroke='{INK}' stroke-width='4'/>"
    g += f"<circle cx='-44' cy='-80' r='26' fill='{fill}' stroke='{INK}' stroke-width='4'/>"
    g += f"<ellipse cx='-66' cy='-74' rx='14' ry='8' fill='{fill}' stroke='{INK}' stroke-width='4'/>"
    g += f"<circle cx='-79' cy='-75' r='5' fill='{INK}'/>"
    g += f"<ellipse cx='-30' cy='-84' rx='10' ry='20' fill='{WOOD}' stroke='{INK}' stroke-width='4' transform='rotate(-20 -30 -84)'/>"
    g += f"<circle cx='-50' cy='-86' r='4' fill='{INK}'/>"
    return g + "</g>"


def shop(cx, by, w=320, h=250):
    """Generic neighbourhood dog-grooming shop (fictional): mint awning, window with a dog."""
    x = cx - w / 2
    g = f"<rect x='{x:.1f}' y='{by - h:.1f}' width='{w:.1f}' height='{h:.1f}' rx='10' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
    g += (f"<path d='M {x - 16:.1f},{by - h + 4:.1f} L {x + w + 16:.1f},{by - h + 4:.1f} L {x + w:.1f},{by - h - 52:.1f} "
          f"L {x:.1f},{by - h - 52:.1f} Z' fill='{MINT}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    for k in range(1, 5):
        sx = x + k * w / 5
        g += f"<line x1='{sx:.1f}' y1='{by - h - 50:.1f}' x2='{sx:.1f}' y2='{by - h + 2:.1f}' stroke='{INK}' stroke-width='3' opacity='.35'/>"
    ww = w * .56
    g += f"<rect x='{x + 22:.1f}' y='{by - h + 34:.1f}' width='{ww:.1f}' height='{h - 90:.1f}' rx='8' fill='#FFF4D6' stroke='{INK}' stroke-width='4'/>"
    g += dog(x + 22 + ww / 2 + 10, by - 70, .62 * w / 320)
    dx = x + 22 + ww + 18
    g += f"<rect x='{dx:.1f}' y='{by - h + 34:.1f}' width='{x + w - 22 - dx:.1f}' height='{h - 34:.1f}' rx='6' fill='{LAV}' stroke='{INK}' stroke-width='4'/>"
    g += f"<circle cx='{dx + 14:.1f}' cy='{by - h / 2 + 30:.1f}' r='5' fill='{INK}'/>"
    return g


def ground(y, x0=0, w=940):
    return f"<rect x='{x0}' y='{y}' width='{w}' height='24' rx='12' fill='{PAW}' stroke='{INK}' stroke-width='4'/>"


def week(x, y, w, h, n, mark=False):
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' rx='14' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
    g += f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='34' rx='14' fill='{MINT if mark else GREY}' stroke='{INK}' stroke-width='4'/>"
    g += label(x + w / 2, y + 26, f"שבוע {n}", INK, 22, 800)
    if mark:
        cx, cy = x + w / 2, y + h / 2 + 18
        g += (f"<path d='M {cx - 26:.1f},{cy:.1f} L {cx - 6:.1f},{cy + 20:.1f} L {cx + 28:.1f},{cy - 22:.1f}' fill='none' "
              f"stroke='{MINT_D}' stroke-width='10' stroke-linecap='round' stroke-linejoin='round'/>")
    else:
        g += f"<line x1='{x + 22:.1f}' y1='{y + h / 2 + 18:.1f}' x2='{x + w - 22:.1f}' y2='{y + h / 2 + 18:.1f}' stroke='{GREY}' stroke-width='6' stroke-linecap='round'/>"
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        g += shop(700, 650, 340, 270)
        g += ground(650)
        g += person(470, 650, 150, MINT_L) + person(400, 650, 130, MINT_L)
        g += heart(435, 450, 1.0, "#FFFFFF", MINT_D)
        # boomerangs flying away (to the left), trails from the shop, no return
        for (x2, y2, rot, d) in ((130, 120, -20, "M 560,300 Q 360,120 150,130"),
                                 (90, 300, 10, "M 520,380 Q 300,280 110,300"),
                                 (180, 470, 25, "M 380,520 Q 270,500 200,478")):
            g += trail(d)
            g += boomerang(x2, y2, .9, rot, GREY)
        g += tag(470, 740, "יצאו מרוצים, ולא חזרו", "#FFFFFF", SUB, 32)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        bw, gap = 132, 18
        x0 = w - 30 - bw
        for i in range(6):
            g += week(x0 - i * (bw + gap), 40, bw, 150, i + 1, mark=(i == 0))
        g += label(x0 + bw / 2, 236, "ביקור", MINT_D, 28, 800)
        g += label(x0 - 3 * (bw + gap) + bw / 2 + 70, 236, "בלי לראות אתכם", GREY_D, 28, 800)
        # customer with a question, choosing between a mint shop seen long ago and a grey shop seen last
        g += person(470, 640, 190, GREY)
        g += qbubble(470, 380, 44, GREY_D)
        g += shop(780, 640, 230, 190)
        g += (f"<rect x='{80:.1f}' y='{450:.1f}' width='230' height='190' rx='10' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>"
              f"<path d='M 64,454 L 326,454 L 310,402 L 80,402 Z' fill='{GREY}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
              f"<rect x='104' y='484' width='120' height='100' rx='8' fill='#F4F5F9' stroke='{INK}' stroke-width='4'/>"
              f"<rect x='240' y='484' width='50' height='156' rx='6' fill='{GREY}' stroke='{INK}' stroke-width='4'/>")
        g += ground(640)
        g += arrow(400, 520, 330, 540, GREY_D, 6)
        g += tag(470, 720, "בתור הבא בוחרים במקום שראו אחרון", "#FFFFFF", GREY_D, 29)
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFF8F2'/><g clip-path='url(#c{cx})'>")
            if good:
                g += shop(cx + 70, 590, 220, 190)
                g += person(cx - 130, 590, 120, MINT) + person(cx - 60, 590, 104, MINT_L)
                g += trail(f"M {cx - 150},440 C {cx - 190},130 {cx + 170},110 {cx + 140},260", MINT_D)
                g += trail(f"M {cx + 140},260 C {cx + 110},320 {cx - 40},300 {cx - 110},300", MINT_D)
                g += boomerang(cx - 150, 300, .7, 15, MINT)
                g += heart(cx + 70, 150, 1.0, MINT_L, MINT_D)
            else:
                g += shop(cx + 80, 590, 200, 180)
                g += person(cx - 110, 590, 112, GREY)
                g += trail(f"M {cx + 20},320 Q {cx - 80},160 {cx - 220},120")
                g += boomerang(cx - 150, 130, .7, -15, GREY)
                g += qbubble(cx - 110, 410, 32, GREY_D)
            g += ground(590, x0, 430) + "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "ראו אתכם פעם אחת ושכחו", "#FFFFFF", GREY_D, 29)
        g += tag(235, 760, "ממשיכים לראות אתכם", "#FFFFFF", MINT_D, 29)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        ys = [90 + i * 160 for i in range(n)]
        bx = [800, 850, 870, 850, 800]
        pts = " ".join(f"{x},{y}" for x, y in zip(bx, ys))
        g += f"<polyline points='{pts}' fill='none' stroke='{MINT_D}' stroke-width='6' stroke-dasharray='3 14' stroke-linecap='round'/>"
        cols = [MINT, MINT, MINT_L, MINT_L, "#FFFFFF"]
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            g += boomerang(bx[i], y + 8, .8, 0, cols[i], dash=last)
            g += f"<circle cx='{bx[i]}' cy='{y - 6}' r='26' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
            g += label(bx[i], y + 5, str(i + 1), INK, 30)
            tw = len(l) * 40 * .56 + 48
            rx = bx[i] - 90 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"10 8\"' if last else ''}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='660' viewBox='0 0 {w} 660'>"
        g += shop(470, 580, 340, 260)
        g += ground(580)
        for x, h, f in ((110, 140, MINT), (215, 124, MINT_L), (730, 130, MINT), (835, 142, MINT_L)):
            g += person(x, 580, h, f)
        g += trail("M 165,420 C 200,90 740,90 780,420", MINT_D)
        g += boomerang(470, 172, .85, 0, MINT)
        return g + "</svg>"
    return ""


def paws(end=False):
    g = ""
    pts = [(45, 440), (1040, 470), (140, 1180), (960, 1140), (520, 1270), (45, 860), (1040, 980), (300, 60), (820, 60)]
    for k, (x, y) in enumerate(pts):
        r = 22
        rot = (k * 37) % 360
        g += (f"<g transform='translate({x},{y}) rotate({rot})' fill='{PAW}'>"
              f"<ellipse cx='0' cy='10' rx='{r}' ry='{r * .8:.1f}'/>"
              + "".join(f"<circle cx='{dx}' cy='{dy}' r='{r * .38:.1f}'/>" for dx, dy in ((-22, -18), (-8, -30), (8, -30), (22, -18)))
              + "</g>")
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.5 if end else .8}'>{g}</svg>"


def ad_boomerang(spec):
    return frame(spec, scene, paws, BG)
