"""Extra ad layouts, set 66 (added 2026-12-30).

ad_alien — carousel on a butter-yellow sky with lime hills: a friendly violet ALIEN technician and a flying saucer
          (new illustration type). Business problem: the content is written in professional JARGON, so the people who need the
          service do not understand it and scroll on. Fictional air-conditioner installer ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five planets.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on navy.
"""
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY

SKY, SKY2, HILL, HILL_D = "#FFE27A", "#FFF3C4", "#B9DB6E", "#94BC48"
VIO, VIO_D, VIO_L = "#9D7FF0", "#7A5AD6", "#D9CCFF"
CORAL, WHITE, SUB = "#FF8B73", "#FFFFFF", "#33407F"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def at(x, y, s, body, a=0):
    return f"<g transform='translate({x} {y}) rotate({a}) scale({s})'>{body}</g>"


def limb(d, c=VIO, w=34):
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 10}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{c}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")


def wrench(x, y, s=1, a=0):
    return at(x, y, s, f"<path d='M -13,70 V -34 Q -40,-52 -34,-92 L -12,-74 H 12 L 34,-92 Q 40,-52 13,-34 V 70 Q 0,84 -13,70 Z' fill='{WHITE}' {ST}/>", a)


def alien(x, y, s=1, mood="ok", up=False, legs=True, tool=True):
    """Friendly alien technician; feet at (x, y), about 430 high."""
    g = ""
    if legs:
        g += limb("M -34,-70 V -14 H -56") + limb("M 34,-70 V -14 H 56")
    g += limb("M -70,-165 Q -130,-190 -140,-262" if up else "M -70,-165 Q -128,-140 -120,-84")
    g += limb("M 70,-165 Q 130,-190 140,-262" if (up or tool) else "M 70,-165 Q 128,-140 120,-84")
    if tool:
        g += wrench(142, -296, .85, 14)
    g += f"<path d='M -78,-60 Q -92,-210 0,-214 Q 92,-210 78,-60 Q 0,-36 -78,-60 Z' fill='{VIO}' {ST}/>"
    # tool belt
    g += f"<path d='M -84,-112 Q 0,-88 84,-112 L 82,-84 Q 0,-58 -82,-84 Z' fill='{CORAL}' {ST}/><rect x='-18' y='-104' width='36' height='32' rx='6' fill='{WHITE}' {ST}/>"
    for d in (-1, 1):
        g += f"<path d='M {d * 44},-372 Q {d * 52},-424 {d * 84},-440' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round'/><circle cx='{d * 88}' cy='-444' r='16' fill='{MINT}' {ST}/>"
    g += f"<path d='M 0,-392 C 118,-392 150,-300 104,-240 C 72,-198 -72,-198 -104,-240 C -150,-300 -118,-392 0,-392 Z' fill='{VIO}' {ST}/>"
    g += f"<path d='M -92,-330 Q -76,-362 -44,-372' fill='none' stroke='{VIO_L}' stroke-width='11' stroke-linecap='round'/>"
    for d in (-1, 1):
        g += f"<ellipse cx='{d * 50}' cy='-300' rx='30' ry='38' fill='{WHITE}' {ST}/><circle cx='{d * 47}' cy='-294' r='16' fill='{INK}'/><circle cx='{d * 47 + 6}' cy='-301' r='6' fill='{WHITE}'/>"
    m = {"ok": "M -24,-244 q 24,26 48,0", "hm": "M -22,-236 q 9,-13 18,0 t 18,0 t 9,-4"}[mood]
    return at(x, y, s, g + f"<path d='{m}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")


def saucer(x, y, s=1, rider=True, mood="ok"):
    g = ""
    if rider:
        g += at(0, 104, .66, alien(0, 0, 1, mood, up=False, legs=False, tool=False))
    g += f"<path d='M -150,-14 Q -140,-226 0,-232 Q 140,-226 150,-14 Z' fill='{WHITE}' opacity='.32'/><path d='M -150,-14 Q -140,-226 0,-232 Q 140,-226 150,-14' fill='none' {ST}/>"
    g += f"<path d='M -96,-150 Q -78,-188 -46,-202' fill='none' stroke='{WHITE}' stroke-width='12' stroke-linecap='round'/>"
    g += f"<ellipse cy='58' rx='110' ry='34' fill='{INK}'/><path d='M -290,22 Q -190,-34 0,-34 Q 190,-34 290,22 Q 190,84 0,84 Q -190,84 -290,22 Z' fill='{CORAL}' {ST}/>"
    g += f"<path d='M -290,22 Q 0,64 290,22' fill='none' stroke='{INK}' stroke-width='5'/>"
    return at(x, y, s, g + "".join(f"<circle cx='{k}' cy='{c}' r='15' fill='{MINT}' {ST}/>" for k, c in ((-190, 12), (-98, 6), (0, 4), (98, 6), (190, 12))))


def beam(x, y, w0, w1, y2):
    return f"<path d='M {x - w0},{y} L {x - w1},{y2} H {x + w1} L {x + w0},{y} Z' fill='{WHITE}' opacity='.62'/>"


def bubble(x, y, w, h, lines, size=42, tail=None, fill=WHITE, dash=False):
    """Speech bubble; (x, y) is the centre, tail = (tip x, tip y) below or above it."""
    g = ""
    d = " stroke-dasharray='13 10'" if dash else ""
    r = f"<rect x='{x - w / 2}' y='{y - h / 2}' width='{w}' height='{h}' rx='34' fill='{fill}' {ST}{d}/>"
    if tail:
        tx, ty = tail; b = y + h / 2 if ty > y else y - h / 2
        bx = max(x - w / 2 + 70, min(x + w / 2 - 70, tx)); k = 0
        g = r + f"<path d='M {bx - 28},{b + k} L {tx},{ty} L {bx + 28},{b + k}' fill='{fill}' {ST}/><path d='M {bx - 25},{b} H {bx + 25}' stroke='{fill}' stroke-width='7'/>"
    else:
        g = r
    y0 = y - (len(lines) - 1) * size * .66 + size * .35
    return g + "".join(label(x, round(y0 + i * size * 1.32), t, INK, size) for i, t in enumerate(lines))


def glyphs(x, y, s=1, c=VIO_D):
    """One row of made-up symbols: text nobody can read."""
    b = ("<circle cx='-120' r='17'/><path d='M -120,-17 V 17'/>" "<path d='M -76,17 L -58,-17 L -40,17 Z'/>" "<path d='M -8,-17 V 17 M -8,0 H 22 M 22,-17 V 17'/>"
         "<path d='M 56,-14 q 34,0 17,16 q -17,16 17,16'/>" "<rect x='112' y='-15' width='30' height='30'/><path d='M 127,-15 V 15'/>")
    return at(x, y, s, f"<g fill='none' stroke='{c}' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'>{b}</g>")


def face(x, by, h, mood="ok"):
    hr = h * .19; cy = by - h + hr
    m = f"M {x - hr * .4:.0f},{cy + hr * .32:.0f} q {hr * .4:.0f},{hr * .4 if mood == 'ok' else -hr * .32:.0f} {hr * .8:.0f},0"
    return "".join(f"<circle cx='{x + d * hr * .38:.1f}' cy='{cy - hr * .06:.1f}' r='{hr * .13:.1f}' fill='{INK}'/>" for d in (-1, 1)) + f"<path d='{m}' fill='none' stroke='{INK}' stroke-width='{max(4, hr * .1):.1f}' stroke-linecap='round'/>"


def folk(x, by, h, fill=MINT, mood="ok"):
    return person(x, by, h, fill) + face(x, by, h, mood)


def blanket(x, by, h):
    """Somebody cold: wrapped in a chequered blanket."""
    w = h * .36
    g = f"<path d='M {x - w},{by} Q {x - w},{by - h * .6} {x},{by - h * .6} Q {x + w},{by - h * .6} {x + w},{by} Z' fill='{CORAL}' {ST}/>"
    g += "".join(f"<path d='M {x + k * w:.0f},{by - 4} V {by - h * t:.0f}' stroke='{WHITE}' stroke-width='9' opacity='.75'/>" for k, t in ((-.6, .42), (-.2, .54), (.2, .54), (.6, .42)))
    g += f"<path d='M {x - w * .95:.0f},{by - h * .16:.0f} H {x + w * .95:.0f} M {x - w * .84:.0f},{by - h * .34:.0f} H {x + w * .84:.0f}' stroke='{WHITE}' stroke-width='9' opacity='.75'/>"
    return g


def house(x, by, s=1, c=WHITE, lit=False):
    return at(x, by, s, f"<rect x='-90' y='-130' width='180' height='130' fill='{c}' {ST}/><path d='M -116,-126 L 0,-222 L 116,-126 Z' fill='{CORAL}' {ST}/>"
              f"<rect x='-62' y='-98' width='50' height='46' fill='{MINT if lit else GREY}' {ST}/><rect x='16' y='-84' width='46' height='84' fill='{VIO_L}' {ST}/>")


def land(y=1130, stars=True):
    g = '' if not stars else "".join(f"<path transform='translate({x} {c}) scale({s})' d='M 0,-18 L 5,-5 L 18,0 L 5,5 L 0,18 L -5,5 L -18,0 L -5,-5 Z' fill='{WHITE}'/>" for x, c, s in ((70, 560, 1.2), (1015, 500, 1.4), (1000, 720, .9), (60, 820, .9)))
    return g + f"<path d='M -10,{y + 30} Q 260,{y - 50} 560,{y + 16} T 1090,{y - 12} V 1360 H -10 Z' fill='{HILL}' {ST}/><path d='M 170,{y + 60} h 54 M 520,{y + 74} h 44 M 860,{y + 58} h 56' stroke='{HILL_D}' stroke-width='9' stroke-linecap='round'/>"


def planet(x, y, r, i, dash=False):
    c = [MINT, VIO_L, CORAL, MINT_L, WHITE][i]
    d = " stroke-dasharray='13 10'" if dash else ""
    g = f"<circle cx='{x}' cy='{y}' r='{r}' fill='{c}' {ST}{d}/>"
    if i in (0, 2):
        g += f"<path d='M {x - r * .98:.0f},{y + r * .18:.0f} C {x - r * 2:.0f},{y + r * .75:.0f} {x + r * .6:.0f},{y + r * .75:.0f} {x + r * .98:.0f},{y - r * .18:.0f} C {x + r * 1.6:.0f},{y - r * .8:.0f} {x + r:.0f},{y - r * .75:.0f} {x + r * .8:.0f},{y - r * .6:.0f}' fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round'/>"
    if i in (1, 3):
        g += "".join(f"<circle cx='{x + a * r:.0f}' cy='{y + b * r:.0f}' r='{r * q:.0f}' fill='{INK}' opacity='.16'/>" for a, b, q in ((-.6, -.4, .16), (.58, .42, .2), (.45, -.62, .1), (-.5, .58, .12)))
    return g + label(x, y + 18, str(i + 1), INK, 52)


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = land(1150) + beam(745, 790, 86, 250, 1186)
        g += folk(745, 1190, 300, GREY, "sad") + qbubble(885, 960, 50)
        g += saucer(745, 735, .98) + bubble(230, 590, 340, 230, sc["jargon"], 44)
        g += f"<path d='M 400,566 L 560,600 L 400,622' fill='{WHITE}' {ST}/><path d='M 400,569 V 619' stroke='{WHITE}' stroke-width='7'/>"
        return g + house(210, 1165, 1.1)
    if k == "gap":
        g = land(1150)
        g += alien(270, 1200, 1.02) + bubble(275, 610, 440, 170, sc["pro"], 44, (262, 742))
        g += person(800, 1200, 400, GREY) + blanket(800, 1202, 400) + face(800, 1200, 400, "sad")
        return g + bubble(800, 620, 400, 150, sc["client"], 48, (800, 762), MINT_L)
    if k == "skip":
        g = land(1150)
        p = f"<rect x='-170' y='-300' width='340' height='600' rx='44' fill='{INK}'/><rect x='-146' y='-258' width='292' height='516' rx='16' fill='{WHITE}'/><rect x='-126' y='-238' width='252' height='210' rx='10' fill='{VIO_L}'/>"
        p += at(0, -48, .42, alien(0, 0, 1, "hm")) + glyphs(0, 20, .78) + at(-6, 84, 1, glyphs(0, 0, .78), 180) + glyphs(4, 148, .78) + at(-2, 212, 1, glyphs(0, 0, .78), 180)
        g += at(540, 880, 1.04, p, -3)
        for x, h in ((150, 300), (930, 320)):
            g += folk(x, 1200, h, GREY, "sad")
        for x1, x2, y in ((300, 60, 800), (800, 1040, 770)):
            q = 1 if x2 > x1 else -1
            g += f"<path d='M {x1},{y} H {x2} M {x2 - q * 28},{y - 24} L {x2},{y} L {x2 - q * 28},{y + 24}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>"
        return g + label(180, 760, "הלאה", INK, 46) + label(920, 730, "הלאה", INK, 46)
    if k == "translate":
        g = land(1190, False)
        for i, (a, b) in enumerate(sc["pairs"]):
            y = 560 + i * 152
            g += bubble(835, y, 330, 116, [a], 42, None, VIO_L) + bubble(330, y, 500, 116, [b], 42, None, MINT)
            g += f"<path d='M 655,{y} H 600 M 620,{y - 20} L 598,{y} L 620,{y + 20}' fill='none' stroke='{INK}' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>"
        g += label(835, 476, "במקום לכתוב", INK, 38) + label(330, 476, "אפשר להסביר", INK, 38)
        return g + alien(540, 1296, .72, up=True, tool=False)
    if k == "reach":
        g = land(1150) + beam(540, 800, 96, 420, 1200)
        g += house(120, 1150, .9, lit=True) + house(965, 1150, .9, lit=True)
        for x, h in ((290, 270), (455, 310), (625, 310), (790, 270)):
            g += folk(x, 1200, h)
        return g + saucer(540, 760, .98)
    if k == "route":
        P = [(900, 490, 56), (800, 640, 56), (900, 795, 58), (800, 950, 56), (900, 1105, 60)]
        g = land(1190) + f"<path d='M {' L '.join(f'{x},{y}' for x, y, _ in P)}' fill='none' stroke='{INK}' stroke-width='6' stroke-dasharray='3 17' stroke-linecap='round'/>"
        for i, ((x, y, r), l) in enumerate(zip(P, sc["labels"])):
            g += planet(x, y, r, i, i == 4) + f"<text x='{x - 104}' y='{y + 19}' font-family='Heebo' font-weight='900' font-size='52' text-anchor='start' direction='rtl' fill='{INK}'>{l}</text>"
        return g + saucer(190, 600, .5) + house(150, 1190, .8, lit=True)
    if k == "both":
        g = land(1150) + alien(540, 1210, 1.2, up=True, tool=False)
        g += heart(345, 800, 2.8, MINT, INK) + heart(735, 800, 2.8, MINT, INK)
        for x, h, f in ((105, 270, MINT_L), (265, 310, MINT), (815, 310, MINT), (975, 270, MINT_L)):
            g += folk(x, 1205, h, f)
        return g
    if k == "end":
        return land(1200, False) + alien(210, 1300, .82, up=True, tool=False) + heart(385, 1090, 2.2, MINT, INK) + saucer(850, 1130, .55, False) + "".join(f"<path d='M {850 + d * 80},1172 L {850 + d * 120},1236' {ST}/>" for d in (-1, 1))
    return ""


def ad_alien(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.al mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='al' style='position:absolute;inset:0;overflow:hidden;color:{INK};background:linear-gradient(180deg,{SKY} 0%,{SKY} 34%,{SKY2} 86%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:90px 80px;display:flex;flex-direction:column;gap:34px'>
              <div><div style='background:{INK};border-radius:28px;padding:20px 32px;display:inline-flex'>{logo(110)}</div></div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.3'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{INK};color:{WHITE};font-weight:900;font-size:46px;padding:24px 46px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:3px solid {INK};color:{INK}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{INK if k <= i else 'rgba(16,27,79,.2)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:90px;top:{s.get('stamp_top', 520)}px;transform:rotate(-4deg);background:{WHITE};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.24'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>
            <div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(58)}</div>
            <span style='font-size:26px;font-weight:700;background:{WHITE};color:{INK};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
