"""Extra ad layouts, set 50 (added 2026-12-14).

ad_iceberg — carousel on a pale sunrise-cream background with faint periwinkle wave lines: an iceberg in the sea.
            Business problem: the owner judges Instagram (and compares to others) by the one number that is visible,
            the follower count, the tip of the iceberg. What really matters is below the waterline and usually unseen:
            who these people are, whether they are related to the business, and what happened after they followed.
            Two icebergs can show the same tip and hold a completely different crowd below. A relevant organic
            audience fills the depth with a route (discover -> follow -> keep seeing -> understand the offer -> maybe
            reach out or buy), shown as five numbered depth bands, and ForGrow is shown as a lantern lowered from a
            small boat ("and measure what happens next"). No numbers, no dashboards. Fictional ceramics studio,
            labelled "המחשה". Original logo on a navy tile.
"""
from ads_extra28 import person, tag, label, arrow
from ads_extra31 import frame, qbubble, heart, MINT, MINT_L, INK, MINT_D, SUB, GREY, GREY_D

BG = "#FBEEDD"
WAVE = "#C5CBEE"
SEA = "#9DBDEB"
SEA_D = "#5F7FC8"
ICE = "#FFFFFF"
ICE_S = "#D6E6F8"
WOOD = "#B9875A"
LAMP = "#FFE08A"


def sea(x, y, w, h, rid="s"):
    """Water body from waterline y down, gradient light -> deeper, with a wavy surface line."""
    g = (f"<defs><linearGradient id='{rid}' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{SEA}'/>"
         f"<stop offset='1' stop-color='{SEA_D}'/></linearGradient></defs>")
    g += f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='url(#{rid})'/>"
    d = f"M {x},{y}"
    k = 0
    while x + k * 40 < x + w:
        d += f" q 10,-10 20,0 q 10,10 20,0"
        k += 1
    g += f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
    return g


def iceberg(cx, wl, tw=170, th=130, bw=520, depth=430, under=True, tipfill=ICE):
    """Tip above the waterline wl, a much larger (translucent) body below."""
    g = ""
    if under:
        pts = [(cx - tw * .62, wl), (cx - bw * .44, wl + depth * .28), (cx - bw * .5, wl + depth * .62),
               (cx - bw * .3, wl + depth), (cx + bw * .12, wl + depth * .94), (cx + bw * .5, wl + depth * .58),
               (cx + bw * .4, wl + depth * .2), (cx + tw * .62, wl)]
        p = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + " Z"
        g += f"<path d='{p}' fill='{ICE}' opacity='.38' stroke='{INK}' stroke-width='4' stroke-linejoin='round' stroke-dasharray='12 9'/>"
    tip = [(cx - tw * .62, wl), (cx - tw * .36, wl - th * .62), (cx - tw * .1, wl - th), (cx + tw * .16, wl - th * .78),
           (cx + tw * .4, wl - th * .86), (cx + tw * .62, wl)]
    p = "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in tip) + " Z"
    g += f"<path d='{p}' fill='{tipfill}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
    g += (f"<path d='M {cx - tw * .1:.1f},{wl - th:.1f} L {cx + tw * .02:.1f},{wl - th * .3:.1f} L {cx + tw * .62:.1f},{wl:.1f} "
          f"L {cx + tw * .4:.1f},{wl - th * .86:.1f} L {cx + tw * .16:.1f},{wl - th * .78:.1f} Z' fill='{ICE_S}'/>")
    return g


def counter(cx, cy, txt="עוקבים", fs=30):
    """A pill on the tip that stands for the visible follower count (no number shown)."""
    w = len(txt) * fs * .58 + 92
    g = (f"<rect x='{cx - w / 2:.1f}' y='{cy - fs:.1f}' width='{w:.1f}' height='{fs * 1.75:.1f}' rx='{fs * .88:.1f}' fill='{MINT}' "
         f"stroke='{INK}' stroke-width='4'/>")
    # little person icon at the right edge, then the word
    ix = cx + w / 2 - 32
    g += (f"<circle cx='{ix:.1f}' cy='{cy - fs * .3:.1f}' r='{fs * .24:.1f}' fill='{INK}'/>"
          f"<path d='M {ix - fs * .4:.1f},{cy + fs * .5:.1f} Q {ix:.1f},{cy - fs * .1:.1f} {ix + fs * .4:.1f},{cy + fs * .5:.1f} Z' fill='{INK}'/>")
    g += label(cx - 18, cy + fs * .42, txt, INK, fs)
    return g


def flag(cx, wl, tw, th, fs=30, lift=70):
    """Follower-count pill flying on a short pole planted on the iceberg's peak."""
    px, py = cx - tw * .1, wl - th
    cy = py - lift
    return (f"<line x1='{px:.1f}' y1='{py + 4:.1f}' x2='{px:.1f}' y2='{cy:.1f}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
            + counter(px, cy, "עוקבים", fs))


def boat(cx, wl, s=1.0, lamp=False, rope=0):
    """Small rowboat with the (fictional) owner in it; optional lantern lowered on a rope."""
    g = f"<g transform='translate({cx:.1f} {wl:.1f}) scale({s:.2f})'>"
    if lamp:
        g += f"<line x1='-60' y1='-30' x2='-110' y2='-70' stroke='{WOOD}' stroke-width='8' stroke-linecap='round'/>"
        g += f"<line x1='-110' y1='-70' x2='-110' y2='{rope}' stroke='{INK}' stroke-width='3'/>"
    g += person(20, -14, 120, MINT)
    g += (f"<path d='M -100,-30 L 100,-30 L 74,18 L -74,18 Z' fill='{WOOD}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
          f"<line x1='-90' y1='-14' x2='90' y2='-14' stroke='{INK}' stroke-width='3' opacity='.35'/>")
    g += "</g>"
    if lamp:
        lx, ly = cx - 110 * s, wl + rope * s
        g += (f"<defs><linearGradient id='beam' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFF4C2' stop-opacity='.95'/>"
              f"<stop offset='1' stop-color='#FFF4C2' stop-opacity='.15'/></linearGradient></defs>"
              f"<path d='M {lx:.1f},{ly + 20:.1f} L {lx - 240:.1f},{ly + 420:.1f} L {lx + 240:.1f},{ly + 420:.1f} Z' fill='url(#beam)'/>"
              f"<rect x='{lx - 20:.1f}' y='{ly - 8:.1f}' width='40' height='44' rx='8' fill='{LAMP}' stroke='{INK}' stroke-width='4'/>"
              f"<rect x='{lx - 26:.1f}' y='{ly - 16:.1f}' width='52' height='12' rx='4' fill='{INK}'/>")
    return g


def bandlabel(cx, cy, txt, fs=30, color=INK, dash=False, fill="#FFFFFF"):
    w = len(txt) * fs * .56 + 44
    d = " stroke-dasharray='8 6'" if dash else ""
    return (f"<rect x='{cx - w / 2:.1f}' y='{cy - fs * .95:.1f}' width='{w:.1f}' height='{fs * 1.62:.1f}' rx='{fs * .8:.1f}' fill='{fill}' "
            f"stroke='{INK}' stroke-width='4'{d}/>" + label(cx, cy + fs * .3, txt, color, fs))


def scene(sc, w=940):
    k = sc["kind"]
    if k == "intro":
        g = f"<svg width='{w}' height='860' viewBox='0 0 {w} 860'>"
        wl = 300
        g += sea(0, wl, w, 560, "si")
        g += iceberg(470, wl, 240, 170, 640, 480)
        g += flag(470, wl, 240, 170, 34, 80)
        for x, y in ((330, 470), (600, 520), (460, 650)):
            g += qbubble(x, y, 38, GREY_D)
        g += boat(800, wl, .9)
        g += bandlabel(470, 805, "מה שמתחת למים כמעט לא רואים", 30, SUB)
        return g + "</svg>"
    if k == "gap":
        g = f"<svg width='{w}' height='800' viewBox='0 0 {w} 800'>"
        wl = 200
        g += sea(0, wl, w, 600, "sg")
        g += iceberg(470, wl, 200, 100, 760, 580)
        g += flag(470, wl, 200, 100, 30, 62)
        rows = [("מי הם?", 320), ("קשורים לעסק?", 450), ("מה קרה אחרי שעקבו?", 580)]
        for t, y in rows:
            g += bandlabel(470, y, t, 34, GREY_D, dash=True)
            g += qbubble(150 if y != 440 else 790, y - 6, 30, GREY_D)
        g += bandlabel(470, 730, "המספר לא עונה על זה", 30, SUB, fill="#F7FAFE")
        return g + "</svg>"
    if k == "split":
        g = f"<svg width='{w}' height='840' viewBox='0 0 {w} 840'>"
        for cx, good in ((705, False), (235, True)):
            x0 = cx - 215
            wl = 230
            g += (f"<clipPath id='c{cx}'><rect x='{x0}' y='40' width='430' height='640' rx='26'/></clipPath>"
                  f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='#FFFDF8'/><g clip-path='url(#c{cx})'>")
            g += sea(x0, wl, 430, 460, f"sp{cx}")
            g += iceberg(cx, wl, 130, 80, 360, 380)
            g += flag(cx, wl, 130, 80, 24, 52)
            if good:
                for x, y, f in ((cx - 70, 400, MINT), (cx + 60, 380, MINT_L), (cx - 10, 520, MINT), (cx + 90, 540, MINT_L),
                                (cx - 110, 560, MINT_L)):
                    g += person(x, y, 70, f)
                g += heart(cx + 20, 300, .9, "#FFFFFF", MINT_D)
            else:
                for x, y, ex in ((cx - 70, 400, -1), (cx + 80, 470, 1), (cx - 20, 580, -1)):
                    g += person(x, y, 70, GREY, dash=True)
                    g += arrow(x + ex * 40, y - 30, x + ex * 120, y - 30, "#FFFFFF", 5)
                g += qbubble(cx + 30, 330, 28, GREY_D)
            g += "</g>"
            g += f"<rect x='{x0}' y='40' width='430' height='640' rx='26' fill='none' stroke='{INK}' stroke-width='5'/>"
        g += tag(705, 760, "לא קשורים לעסק", "#FFFFFF", GREY_D, 30)
        g += tag(235, 760, "קהל רלוונטי", "#FFFFFF", MINT_D, 30)
        return g + "</svg>"
    if k == "route":
        labels = sc["labels"]; n = len(labels)
        g = f"<svg width='{w}' height='880' viewBox='0 0 {w} 880'>"
        wl = 90
        g += sea(0, wl, w, 790, "sr")
        g += iceberg(470, wl, 180, 80, 860, 780, under=True)
        ys = [190 + i * 150 for i in range(n)]
        # depth gauge on the right: numbered marks going down
        g += f"<line x1='880' y1='{wl + 30}' x2='880' y2='{ys[-1] + 30}' stroke='{INK}' stroke-width='6'/>"
        for i, (y, l) in enumerate(zip(ys, labels)):
            last = i == n - 1
            d = " stroke-dasharray='8 6'" if last else ""
            g += (f"<circle cx='880' cy='{y}' r='34' fill='{'#FFFFFF' if last else MINT}' stroke='{INK}' stroke-width='4'{d}/>"
                  + label(880, y + 13, str(i + 1), INK, 36))
            tw = len(l) * 40 * .56 + 48
            rx = 820 - tw
            g += (f"<rect x='{rx:.1f}' y='{y - 34:.1f}' width='{tw:.1f}' height='68' rx='34' fill='#FFFFFF' "
                  f"stroke='{INK}' stroke-width='4'{d}/>")
            g += label(rx + tw / 2, y + 14, l, SUB if last else INK, 40)
        return g + "</svg>"
    if k == "one":
        g = f"<svg width='{w}' height='700' viewBox='0 0 {w} 700'>"
        wl = 200
        g += sea(0, wl, w, 500, "so")
        g += iceberg(330, wl, 190, 100, 560, 480)
        g += flag(330, wl, 190, 100, 28, 56)
        g += boat(760, wl, .95, lamp=True, rope=200)
        for x, y, f in ((560, 560, MINT), (660, 600, MINT_L), (760, 560, MINT), (610, 470, MINT_L)):
            g += person(x, y, 76, f)
        g += heart(720, 440, .9, "#FFFFFF", MINT_D)
        return g + "</svg>"
    return ""


def waves(end=False):
    g = ""
    for row in range(14):
        y = 60 + row * 100
        d = f"M -20,{y}"
        for k in range(28):
            d += " q 10,-8 20,0 q 10,8 20,0"
        g += f"<path d='{d}' fill='none' stroke='{WAVE}' stroke-width='3' stroke-linecap='round'/>"
    return f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0;opacity:{.45 if end else .6}'>{g}</svg>"


def ad_iceberg(spec):
    return frame(spec, scene, waves, BG)
