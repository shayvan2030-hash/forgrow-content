"""Extra ad layouts, set 57 (added 2026-12-21).

ad_rotary — carousel on a pale apricot-cream retro wallpaper with a faint pattern of tiny four-petal flowers: a vintage
            ROTARY TELEPHONE with a coiled cord, next to an upholstered ARMCHAIR (new illustration type). Business problem:
            A VETERAN LOCAL BUSINESS WHOSE REPUTATION LIVES OFFLINE. A neighbourhood upholstery shop (fictional, "המחשה")
            has been on the street for 25 years; the old customers know it and once called it, but the new neighbours
            look for services on their phones and have never heard of it. A relevant organic audience = people who live
            and work nearby and may need the service; the route (discover -> follow -> keep seeing -> understand the
            offer -> maybe reach out or buy) is shown as five numbered stations along the stretched coiled phone cord.
            ForGrow only with the approved wording. No numbers about results, no dashboards, no chats, no real brands.
            Original logo on a navy tile (frame from ads_extra31).
"""
import math
from ads_extra28 import tag, label, bubble, person
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#F6E7D8"
FLOWER = "#EBD3BC"
BODY = "#8799DB"
BODY_D = "#5E6FB8"
WOOD = "#C99A62"
WOOD_D = "#A97B47"
OLD = "#C9B49A"
CREAM = "#FFFDF8"


def coil(pts, r=13, turns_per_100=3.2, color=INK, w=5, fill_col=None):
    """Coiled phone cord along a polyline `pts` (list of (x, y)): a projected helix."""
    seg = []
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        L = math.hypot(x2 - x1, y2 - y1)
        seg.append((x1, y1, x2, y2, L))
    total = sum(s[4] for s in seg)
    n = int(total * 1.6)
    d = []
    for i in range(n + 1):
        s = total * i / n
        acc = 0
        for x1, y1, x2, y2, L in seg:
            if s <= acc + L or (x2, y2) == pts[-1]:
                t = (s - acc) / L if L else 0
                t = min(max(t, 0), 1)
                bx, by = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
                nx, ny = -(y2 - y1) / L, (x2 - x1) / L
                tx, ty = (x2 - x1) / L, (y2 - y1) / L
                break
            acc += L
        ph = s / 100 * turns_per_100 * 2 * math.pi
        px = bx + nx * r * math.sin(ph) + tx * r * .55 * math.cos(ph)
        py = by + ny * r * math.sin(ph) + ty * r * .55 * math.cos(ph)
        d.append(f"{px:.1f},{py:.1f}")
    out = ""
    if fill_col:
        out += f"<polyline points='{' '.join(d)}' fill='none' stroke='{INK}' stroke-width='{w + 4}' stroke-linecap='round' stroke-linejoin='round'/>"
    out += (f"<polyline points='{' '.join(d)}' fill='none' stroke='{fill_col or color}' stroke-width='{w}' "
            f"stroke-linecap='round' stroke-linejoin='round'/>")
    return out


def phone(cx, by, s=1.0, col=BODY, ring=False, lifted=False):
    """Vintage rotary telephone, base centred on (cx, by). Returns svg; cord socket at (cx - 120s, by - 30s)."""
    w = 300 * s
    g = (f"<path d='M {cx - w / 2:.1f},{by:.1f} L {cx - w * .36:.1f},{by - 120 * s:.1f} Q {cx:.1f},{by - 150 * s:.1f} {cx + w * .36:.1f},{by - 120 * s:.1f} "
         f"L {cx + w / 2:.1f},{by:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}' stroke-linejoin='round'/>"
         f"<rect x='{cx - w / 2 - 6 * s:.1f}' y='{by - 14 * s:.1f}' width='{w + 12 * s:.1f}' height='{18 * s:.1f}' rx='{8 * s:.1f}' fill='{BODY_D}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>")
    # dial
    dy = by - 66 * s
    g += f"<circle cx='{cx:.1f}' cy='{dy:.1f}' r='{58 * s:.1f}' fill='{CREAM}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>"
    for k in range(10):
        a = math.radians(-60 - k * 26)
        g += (f"<circle cx='{cx + 38 * s * math.cos(a):.1f}' cy='{dy + 38 * s * math.sin(a):.1f}' r='{9 * s:.1f}' "
              f"fill='{BG}' stroke='{INK}' stroke-width='{2.5 * s:.1f}'/>")
    g += f"<circle cx='{cx:.1f}' cy='{dy:.1f}' r='{18 * s:.1f}' fill='{MINT}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
    # handset
    hy = by - 150 * s
    hs = (f"<path d='M {cx - 150 * s:.1f},{hy + 6 * s:.1f} Q {cx - 150 * s:.1f},{hy - 38 * s:.1f} {cx - 96 * s:.1f},{hy - 40 * s:.1f} "
          f"L {cx + 96 * s:.1f},{hy - 40 * s:.1f} Q {cx + 150 * s:.1f},{hy - 38 * s:.1f} {cx + 150 * s:.1f},{hy + 6 * s:.1f} "
          f"L {cx + 104 * s:.1f},{hy + 6 * s:.1f} Q {cx + 100 * s:.1f},{hy - 14 * s:.1f} {cx + 80 * s:.1f},{hy - 14 * s:.1f} "
          f"L {cx - 80 * s:.1f},{hy - 14 * s:.1f} Q {cx - 100 * s:.1f},{hy - 14 * s:.1f} {cx - 104 * s:.1f},{hy + 6 * s:.1f} Z' "
          f"fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}' stroke-linejoin='round'/>"
          f"<rect x='{cx - 156 * s:.1f}' y='{hy:.1f}' width='{58 * s:.1f}' height='{16 * s:.1f}' rx='{6 * s:.1f}' fill='{BODY_D}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>"
          f"<rect x='{cx + 98 * s:.1f}' y='{hy:.1f}' width='{58 * s:.1f}' height='{16 * s:.1f}' rx='{6 * s:.1f}' fill='{BODY_D}' stroke='{INK}' stroke-width='{4 * s:.1f}'/>")
    if lifted:
        hs = f"<g transform='rotate(-14 {cx:.1f} {hy:.1f}) translate(0 {-40 * s:.1f})'>{hs}</g>"
    g += hs
    if ring:
        for k, rr in enumerate((40, 70)):
            for sgn in (-1, 1):
                x0 = cx + sgn * (w / 2 + 20 * s)
                g += (f"<path d='M {x0:.1f},{by - 140 * s - rr * s * .6:.1f} q {sgn * rr * s * .5:.1f},{rr * s * .6:.1f} 0,{rr * s * 1.2:.1f}' "
                      f"fill='none' stroke='{MINT_D}' stroke-width='{6 * s:.1f}' stroke-linecap='round' transform='translate({sgn * k * 26 * s:.1f} 0)'/>")
    return g


def armchair(cx, by, s=1.0, col=OLD, new=False):
    """Upholstered armchair seen from the front."""
    g = (f"<rect x='{cx - 92 * s:.1f}' y='{by - 22 * s:.1f}' width='{14 * s:.1f}' height='{22 * s:.1f}' fill='{WOOD_D}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
         f"<rect x='{cx + 78 * s:.1f}' y='{by - 22 * s:.1f}' width='{14 * s:.1f}' height='{22 * s:.1f}' fill='{WOOD_D}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
         f"<path d='M {cx - 80 * s:.1f},{by - 100 * s:.1f} L {cx - 80 * s:.1f},{by - 200 * s:.1f} Q {cx:.1f},{by - 250 * s:.1f} {cx + 80 * s:.1f},{by - 200 * s:.1f} "
         f"L {cx + 80 * s:.1f},{by - 100 * s:.1f} Z' fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}' stroke-linejoin='round'/>"
         f"<rect x='{cx - 84 * s:.1f}' y='{by - 92 * s:.1f}' width='{168 * s:.1f}' height='{50 * s:.1f}' rx='{14 * s:.1f}' fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}'/>")
    for sgn in (-1, 1):
        x = cx + sgn * 96 * s
        g += (f"<rect x='{x - 26 * s:.1f}' y='{by - 150 * s:.1f}' width='{52 * s:.1f}' height='{132 * s:.1f}' rx='{24 * s:.1f}' "
              f"fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}'/>")
    g += f"<rect x='{cx - 108 * s:.1f}' y='{by - 44 * s:.1f}' width='{216 * s:.1f}' height='{24 * s:.1f}' rx='{8 * s:.1f}' fill='{col}' stroke='{INK}' stroke-width='{5 * s:.1f}'/>"
    if new:
        for k in range(3):
            g += f"<circle cx='{cx + (k - 1) * 40 * s:.1f}' cy='{by - 170 * s:.1f}' r='{5 * s:.1f}' fill='{INK}'/>"
    else:
        # worn patch + loose thread
        g += (f"<path d='M {cx - 30 * s:.1f},{by - 180 * s:.1f} l {24 * s:.1f},{-6 * s:.1f} l {18 * s:.1f},{14 * s:.1f} l {-10 * s:.1f},{22 * s:.1f} l {-28 * s:.1f},{-4 * s:.1f} Z' "
              f"fill='#B39C80' stroke='{INK}' stroke-width='{2.5 * s:.1f}' stroke-dasharray='{5 * s:.1f} {4 * s:.1f}'/>")
    return g


def table(cx, by, w=260, h=150):
    return (f"<rect x='{cx - w / 2:.1f}' y='{by - h:.1f}' width='{w}' height='20' rx='6' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{cx - w / 2 + 20:.1f}' y='{by - h + 20:.1f}' width='16' height='{h - 20}' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{cx + w / 2 - 36:.1f}' y='{by - h + 20:.1f}' width='16' height='{h - 20}' fill='{WOOD_D}' stroke='{INK}' stroke-width='4'/>")


def sign(cx, cy, txt, size=30):
    w = len(txt) * size * .56 + 60
    return (f"<line x1='{cx - w / 3:.1f}' y1='{cy - 56:.1f}' x2='{cx:.1f}' y2='{cy - 84:.1f}' stroke='{INK}' stroke-width='3'/>"
            f"<line x1='{cx + w / 3:.1f}' y1='{cy - 56:.1f}' x2='{cx:.1f}' y2='{cy - 84:.1f}' stroke='{INK}' stroke-width='3'/>"
            f"<circle cx='{cx:.1f}' cy='{cy - 86:.1f}' r='6' fill='{INK}'/>"
            f"<rect x='{cx - w / 2:.1f}' y='{cy - 56:.1f}' width='{w:.1f}' height='{size * 2.2:.1f}' rx='8' fill='{WOOD}' stroke='{INK}' stroke-width='4'/>"
            f"<rect x='{cx - w / 2 + 8:.1f}' y='{cy - 48:.1f}' width='{w - 16:.1f}' height='{size * 2.2 - 16:.1f}' rx='5' fill='none' stroke='{CREAM}' stroke-width='2'/>"
            + label(cx, cy - 56 + size * 1.45, txt, CREAM, size, 900))


def holder(cx, by, h, fill, phone_=True, q=False, op=1, dash=False):
    """Person (from ads_extra28) holding a small smartphone; optional question bubble."""
    g = person(cx, by, h, fill, op, dash)
    if phone_:
        g += (f"<rect x='{cx + h * .12:.1f}' y='{by - h * .5:.1f}' width='{h * .16:.1f}' height='{h * .26:.1f}' rx='{h * .03:.1f}' "
              f"fill='{INK}' stroke='{INK}' stroke-width='2'/>"
              f"<rect x='{cx + h * .14:.1f}' y='{by - h * .48:.1f}' width='{h * .12:.1f}' height='{h * .19:.1f}' rx='{h * .02:.1f}' fill='#E8ECFA'/>")
    if q:
        g += bubble(cx - h * .32, by - h * 1.12, h * .2)
    return g


def building(x, by, w, h, col="#E3E7F6"):
    g = f"<rect x='{x}' y='{by - h}' width='{w}' height='{h}' fill='{col}' stroke='{INK}' stroke-width='4'/>"
    for r in range(int((h - 30) // 70)):
        for c in range(int((w - 20) // 60)):
            g += (f"<rect x='{x + 22 + c * 60}' y='{by - h + 24 + r * 70}' width='32' height='40' rx='3' "
                  f"fill='{'#FFFFFF' if (r + c) % 3 else MINT_L}' stroke='{INK}' stroke-width='3'/>")
    return g


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        g += f"<rect x='0' y='800' width='{w}' height='14' rx='6' fill='{WOOD_D}' opacity='.5'/>"
        g += sign(300, 170, "מאז 2001", 34)
        g += armchair(690, 800, 1.55)
        g += table(300, 800, 330, 230)
        g += phone(300, 568, 1.05, ring=True)
        g += coil([(200, 548), (160, 640), (190, 760), (120, 800)], 11, 4.2, INK, 5)
        return g + "</svg>"
    if k == "quiet":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        g += table(200, 760, 330, 260)
        g += phone(200, 500, 1.1, col="#AEB8E2")
        g += label(200, 210, "...", GREY_D, 80)
        g += building(500, 760, 420, 560)
        g += holder(460, 760, 200, GREY, True, True) + holder(650, 760, 220, "#E8ECFA", True, False) + holder(840, 760, 190, GREY, True, True)
        g += tag(710, 150, "השכנים החדשים", "#FFFFFF", GREY_D, 32)
        return g + "</svg>"
    if k == "near":
        g = f"<svg width='{w}' height='780' viewBox='0 0 {w} 780'>"
        g += table(190, 760, 300, 230)
        g += phone(190, 530, 1.0)
        g += coil([(75, 512), (70, 620), (150, 745), (420, 745), (540, 690)], 12, 3.6, None, 6, MINT)
        g += holder(600, 760, 210, MINT, True) + holder(800, 760, 230, MINT_L, True)
        # thought cloud with the armchair waiting for new upholstery
        g += (f"<circle cx='740' cy='470' r='12' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
              f"<circle cx='760' cy='420' r='18' fill='#FFFFFF' stroke='{INK}' stroke-width='4'/>"
              f"<ellipse cx='700' cy='230' rx='200' ry='150' fill='#FFFFFF' stroke='{INK}' stroke-width='5'/>")
        g += armchair(700, 330, .95, col=OLD)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='900' viewBox='0 0 {w} 900'>"
        pts = [(800, 870 - i * 175) for i in range(n)]
        g += coil(pts, 12, 3.4, None, 6, MINT)
        for i, (l, (x, y)) in enumerate(zip(labels, pts)):
            last = i == n - 1
            y = y - 40
            g += f"<circle cx='{x}' cy='{y}' r='34' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"7 5\"' if last else ''}/>"
            g += label(x, y + 13, str(i + 1), INK, 36)
            tw = len(l) * 38 * .56 + 52
            rx = x - 60 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += f"<rect x='{rx:.1f}' y='{y - 34}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' stroke='{INK}' stroke-width='4'{d}/>"
            g += label(rx + tw / 2, y + 13, l, SUB if last else INK, 38)
        return g + "</svg>"
    if k == "both":
        g = f"<svg width='{w}' height='720' viewBox='0 0 {w} 720'>"
        g += table(220, 690, 300, 170)
        g += phone(220, 520, .95)
        g += coil([(110, 500), (180, 600), (420, 650), (560, 560)], 12, 3.6, None, 6, MINT)
        g += holder(620, 690, 170, MINT, True) + holder(780, 690, 190, MINT_L, True)
        g += heart(700, 400, .9, MINT, INK)
        return g + "</svg>"
    return ""


def wallpaper(end=False):
    g = ""
    for r in range(15):
        for c in range(13):
            x = 30 + c * 86 + (43 if r % 2 else 0)
            y = 40 + r * 92
            g += "".join(f"<circle cx='{x + dx}' cy='{y + dy}' r='7' fill='{FLOWER}'/>" for dx, dy in ((0, -9), (0, 9), (-9, 0), (9, 0)))
            g += f"<circle cx='{x}' cy='{y}' r='4' fill='{BG}'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.55 if end else .9}'>{g}</svg>"


def ad_rotary(spec):
    return frame(spec, scene, wallpaper, BG)
