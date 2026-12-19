"""Extra ad layouts, set 55 (added 2026-12-19).

ad_snowglobe — carousel on a pale cocoa-cream background with faint scattered snowflakes: SNOW GLOBES (new illustration
               type: glass domes on wooden bases, each holding a tiny street with a shop). Business problem: OPENING A
               SECOND BRANCH in another area. A small coffee roastery (fictional, "המחשה") opens a new branch; its
               followers live near the first branch, they cheer but will not travel to the new one, and the people who
               live and work near the new branch have not heard of it. A relevant organic audience = people near the new
               branch; the route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is
               shown as five small numbered globes on a shelf. ForGrow only with the approved wording. No numbers, no
               dashboards, no real brands. Original logo on a navy tile.
"""
import math
from ads_extra28 import person, tag, label, arrow, bubble
from ads_extra31 import frame, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#F3E9DF"
FLAKE = "#E2D2C2"
WOOD = "#B9825A"
WOOD_D = "#8E5E3B"
GLASS = "#E9F1F8"
SNOW = "#FFFFFF"
ROOF = "#C9784F"
WALL = "#FFFDF8"
_uid = [0]


def shopfront(cx, by, s=1.0, mint=True, dash=False):
    """Small coffee-roastery front with a striped awning and a cup sign."""
    w, h = 170 * s, 130 * s
    x, y = cx - w / 2, by - h
    d = " stroke-dasharray='8 6'" if dash else ""
    acc = MINT if mint else GREY
    g = f"<rect x='{x:.1f}' y='{y:.1f}' width='{w:.1f}' height='{h:.1f}' fill='{WALL}' stroke='{INK}' stroke-width='{4 * s:.1f}'{d}/>"
    n = 5
    for k in range(n):
        g += (f"<path d='M {x + k * w / n:.1f},{y:.1f} h {w / n:.1f} v {24 * s:.1f} a {w / n / 2:.1f} {w / n / 2:.1f} 0 0 1 {-w / n:.1f} 0 Z' "
              f"fill='{acc if k % 2 == 0 else '#FFFFFF'}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>")
    g += f"<rect x='{x + 14 * s:.1f}' y='{by - 66 * s:.1f}' width='{46 * s:.1f}' height='{66 * s:.1f}' fill='{INK}'/>"
    g += f"<rect x='{x + 76 * s:.1f}' y='{y + 46 * s:.1f}' width='{80 * s:.1f}' height='{50 * s:.1f}' fill='#C9D3E8' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
    # cup sign on the roof
    sx, sy = cx, y - 34 * s
    g += (f"<path d='M {sx - 22 * s:.1f},{sy - 16 * s:.1f} h {44 * s:.1f} l {-5 * s:.1f},{32 * s:.1f} h {-34 * s:.1f} Z' fill='{WOOD}' "
          f"stroke='{INK}' stroke-width='{3 * s:.1f}' stroke-linejoin='round'/>"
          f"<path d='M {sx + 21 * s:.1f},{sy - 8 * s:.1f} q {14 * s:.1f},{2 * s:.1f} {3 * s:.1f},{16 * s:.1f}' fill='none' stroke='{INK}' stroke-width='{3 * s:.1f}'/>"
          f"<line x1='{sx:.1f}' y1='{sy + 16 * s:.1f}' x2='{sx:.1f}' y2='{y:.1f}' stroke='{INK}' stroke-width='{3 * s:.1f}'/>")
    return g


def tree(cx, by, s=1.0):
    return (f"<rect x='{cx - 5 * s:.1f}' y='{by - 22 * s:.1f}' width='{10 * s:.1f}' height='{22 * s:.1f}' fill='{WOOD_D}'/>"
            f"<path d='M {cx:.1f},{by - 92 * s:.1f} L {cx + 30 * s:.1f},{by - 22 * s:.1f} L {cx - 30 * s:.1f},{by - 22 * s:.1f} Z' "
            f"fill='#2FAE7E' stroke='{INK}' stroke-width='{3 * s:.1f}' stroke-linejoin='round'/>"
            f"<path d='M {cx:.1f},{by - 92 * s:.1f} L {cx + 12 * s:.1f},{by - 64 * s:.1f} L {cx - 12 * s:.1f},{by - 64 * s:.1f} Z' fill='#FFFFFF'/>")


def globe(cx, cy, r, inner="", plate=None, plate_c=None, dim=False):
    """Glass dome (circle) on a wooden base. `inner` is drawn in a coordinate system where (0,0) is the globe centre."""
    _uid[0] += 1
    cid = f"g{_uid[0]}"
    g = f"<ellipse cx='{cx:.1f}' cy='{cy + r * 1.22:.1f}' rx='{r * .95:.1f}' ry='{r * .12:.1f}' fill='{INK}' opacity='.12'/>"
    # base
    bw1, bw2, bh = r * 1.3, r * 1.66, r * .5
    by0 = cy + r * .8
    g += (f"<path d='M {cx - bw1 / 2:.1f},{by0:.1f} L {cx + bw1 / 2:.1f},{by0:.1f} L {cx + bw2 / 2:.1f},{by0 + bh:.1f} "
          f"L {cx - bw2 / 2:.1f},{by0 + bh:.1f} Z' fill='{WOOD}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>")
    g += (f"<rect x='{cx - bw2 / 2 - 8:.1f}' y='{by0 + bh - 6:.1f}' width='{bw2 + 16:.1f}' height='{r * .12 + 6:.1f}' rx='6' "
          f"fill='{WOOD_D}' stroke='{INK}' stroke-width='5'/>")
    # glass
    g += f"<clipPath id='{cid}'><circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}'/></clipPath>"
    g += f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='{GLASS if not dim else '#ECEDF1'}'/>"
    g += f"<g clip-path='url(#{cid})'><g transform='translate({cx:.1f} {cy:.1f})'>{inner}</g></g>"
    g += f"<circle cx='{cx:.1f}' cy='{cy:.1f}' r='{r:.1f}' fill='none' stroke='{INK}' stroke-width='5'/>"
    if plate:
        fs = max(22, r * .14)
        pw = len(plate) * fs * .58 + 34
        py = cy + r + (by0 + bh - cy - r - fs * 1.45) / 2 - 2
        g += (f"<rect x='{cx - pw / 2:.1f}' y='{py:.1f}' width='{pw:.1f}' height='{fs * 1.45:.1f}' rx='8' "
              f"fill='{plate_c or '#FFFFFF'}' stroke='{INK}' stroke-width='3'/>"
              + label(cx, py + fs * 1.08, plate, INK, fs, 900))
    a0, a1 = math.radians(200), math.radians(250)
    g += (f"<path d='M {cx + r * .8 * math.cos(a0):.1f},{cy + r * .8 * math.sin(a0):.1f} A {r * .8:.1f} {r * .8:.1f} 0 0 1 "
          f"{cx + r * .8 * math.cos(a1):.1f},{cy + r * .8 * math.sin(a1):.1f}' fill='none' stroke='#FFFFFF' stroke-width='{r * .07:.1f}' "
          f"stroke-linecap='round' opacity='.9'/>")
    return g


def ground(r):
    return f"<ellipse cx='0' cy='{r * .78:.1f}' rx='{r * 1.1:.1f}' ry='{r * .32:.1f}' fill='{SNOW}' stroke='{INK}' stroke-width='3'/>"


def flakes(r, seed=1, n=16, col="#FFFFFF"):
    g = ""
    for k in range(n):
        a = (k * 137.5 + seed * 41) % 360
        d = r * (.25 + .65 * ((k * 53 + seed * 17) % 100) / 100)
        x, y = d * math.cos(math.radians(a)), d * math.sin(math.radians(a)) - r * .1
        if y > r * .45:
            continue
        g += f"<circle cx='{x:.1f}' cy='{y:.1f}' r='{r * .028 + (k % 3):.1f}' fill='{col}' stroke='{GREY_D}' stroke-width='1.2' opacity='.95'/>"
    return g


def scene_inner(r, mode, seed=1):
    """Contents of one globe. mode: 'busy' (first branch with mint fans), 'empty' (new branch, nobody knows),
    'grey' (new branch with grey passers-by), 'lit' (new branch with relevant locals)."""
    base = r * .62
    s = r / 260
    g = ground(r)
    if mode == "busy":
        g += tree(-r * .62, base + 6, s * 1.1) + shopfront(0, base, s * 1.15)
        for x, f in ((-r * .38, MINT), (r * .42, MINT_L), (r * .64, MINT)):
            g += person(x, base + 22 * s, 92 * s, f)
        for x, y, sc in ((-r * .45, -r * .55, 1.2 * s), (-r * .05, -r * .72, 1.4 * s), (r * .38, -r * .5, 1.2 * s)):
            g += heart(x, y, sc, MINT, INK)
    elif mode == "empty":
        g += tree(r * .6, base + 6, s * 1.1) + shopfront(0, base, s * 1.15, mint=True)
        g += bubble(-r * .48, -r * .42, int(40 * s))
    elif mode == "grey":
        g += tree(r * .62, base + 6, s * 1.1) + shopfront(0, base, s * 1.15)
        for x in (-r * .6, -r * .38, r * .42):
            g += person(x, base + 22 * s, 92 * s, "#FFFFFF", .8, True)
        g += bubble(-r * .5, -r * .45, int(38 * s)) + bubble(r * .4, -r * .55, int(32 * s))
    elif mode == "lit":
        g += tree(r * .66, base + 6, s * 1.1) + shopfront(0, base, s * 1.15)
        for x, f in ((-r * .62, MINT), (-r * .4, MINT_L), (r * .42, MINT)):
            g += person(x, base + 22 * s, 92 * s, f)
        g += heart(-r * .4, -r * .55, 1.3 * s, MINT, INK) + heart(r * .32, -r * .62, 1.2 * s, MINT, INK)
    return g + flakes(r, seed)


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        g += globe(690, 360, 220, scene_inner(220, "busy", 1), "הסניף הראשון")
        g += globe(250, 380, 200, scene_inner(200, "empty", 2), "הסניף החדש", MINT_L)
        g += arrow(470, 260, 420, 250, MINT_D, 7, dash=True)
        g += tag(690, 740, "כאן כולם מכירים", "#FFFFFF", MINT_D, 30)
        g += tag(250, 740, "וכאן?", "#FFFFFF", GREY_D, 30)
        return g + "</svg>"
    if k == "far":
        g = f"<svg width='{w}' height='760' viewBox='0 0 {w} 760'>"
        g += globe(690, 290, 220, scene_inner(220, "busy", 3), "הסניף הראשון")
        g += globe(230, 330, 180, scene_inner(180, "grey", 4), "הסניף החדש", MINT_L, dim=True)
        # long dashed road between them
        g += (f"<path d='M 560,640 C 500,700 420,700 360,620' fill='none' stroke='{GREY_D}' stroke-width='6' stroke-dasharray='4 14' "
              f"stroke-linecap='round'/>")
        g += tag(470, 728, "רחוק מדי בשביל העוקבים", "#FFFFFF", GREY_D, 28)
        return g + "</svg>"
    if k == "near":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        g += globe(470, 330, 250, scene_inner(250, "lit", 5), "הסניף החדש", MINT_L)
        g += tag(470, 750, "שכנים ועובדים באזור", "#FFFFFF", MINT_D, 32)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='900' viewBox='0 0 {w} 900'>"
        rh = 166
        for i, l in enumerate(labels):
            last = i == n - 1
            cy = 80 + i * rh
            gx = 830
            r = 52
            inner = ground(r) + f"<circle cx='0' cy='{r * .12:.1f}' r='{r * .2:.1f}' fill='{MINT if not last else '#FFFFFF'}' stroke='{INK}' stroke-width='2'/>"
            g += globe(gx, cy, r, ground(r) + flakes(r, i + 7, 8))
            g += f"<circle cx='{gx}' cy='{cy - 4}' r='30' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'{' stroke-dasharray=\"7 5\"' if last else ''}/>"
            g += label(gx, cy + 8, str(i + 1), INK, 34)
            tw = len(l) * 38 * .56 + 52
            rx = gx - 100 - tw
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<rect x='{rx:.1f}' y='{cy - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, cy + 13, l, SUB if last else INK, 38)
            if i < n - 1:
                g += f"<line x1='{gx}' y1='{cy + 100}' x2='{gx}' y2='{cy + rh - 56}' stroke='{MINT_D}' stroke-width='6' stroke-dasharray='3 11' stroke-linecap='round'/>"
        return g + "</svg>"
    if k == "both":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        g += globe(680, 300, 190, scene_inner(190, "busy", 8), "הסניף הראשון")
        g += globe(250, 300, 190, scene_inner(190, "lit", 9), "הסניף החדש", MINT_L)
        return g + "</svg>"
    return ""


def snowfield(end=False):
    g = ""
    for row in range(9):
        for col in range(7):
            x = 70 + col * 160 + (80 if row % 2 else 0)
            y = 60 + row * 160
            r = 16 + ((row * 7 + col * 3) % 3) * 4
            for a in range(0, 180, 60):
                dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
                g += f"<line x1='{x - dx:.1f}' y1='{y - dy:.1f}' x2='{x + dx:.1f}' y2='{y + dy:.1f}' stroke='{FLAKE}' stroke-width='4' stroke-linecap='round'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.6 if end else 1}'>{g}</svg>"


def ad_snowglobe(spec):
    return frame(spec, scene, snowfield, BG)
