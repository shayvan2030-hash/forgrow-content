"""Extra ad layouts, set 62 (added 2026-12-26).

ad_sailboat — carousel on a coral sunset sky over a deep teal sea: a SAILBOAT that is polished on the beach but never launched
          (new illustration type). Business problem: WAITING FOR PERFECT — the owner keeps fixing logo, photos and bio and does not
          start, so people who need the service do not know it exists. A small dog-training business (fictional, "המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five numbered buoys.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on a navy tile.
"""
from render import logo
from ads_extra28 import label, person
from ads_extra31 import heart, qbubble, MINT, MINT_L, INK, GREY

SKY, SKY2 = "#FFB597", "#FFE3C4"
SEA, SEA_L = "#176B84", "#2E8AA3"
SAND, SAND_D = "#F4D49A", "#E2B870"
DARK_MINT = "#064E3D"
SUB = "#2A2F5E"
HULL, WOOD, WHITE = "#E9503F", "#A9693A", "#FFFFFF"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def spark(x, y, s=1.0):
    return f"<path transform='translate({x} {y}) scale({s})' d='M 0,-30 Q 4,-4 30,0 Q 4,4 0,30 Q -4,4 -30,0 Q -4,-4 0,-30 Z' fill='{WHITE}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"


def boat(x, y, s=1.0, sail=WHITE, patch=False, rot=0):
    """Sailboat, bow to the left; (x, y) = bottom of the hull; about 430 wide and 560 tall."""
    g = f"<g transform='translate({x} {y}) rotate({rot}) scale({s})'>"
    g += f"<path d='M 14,-120 V -560' stroke='{INK}' stroke-width='20' stroke-linecap='round'/><path d='M 14,-120 V -560' stroke='{WOOD}' stroke-width='10' stroke-linecap='round'/>"
    g += f"<path d='M 34,-530 Q 170,-360 196,-168 Q 110,-150 34,-164 Z' fill='{sail}' {ST}/>"
    g += f"<path d='M -8,-500 Q -130,-340 -176,-168 Q -90,-150 -8,-164 Z' fill='{MINT}' {ST}/>"
    if patch:
        g += f"<rect x='66' y='-290' width='58' height='52' rx='6' fill='{MINT_L}' stroke='{INK}' stroke-width='4' stroke-dasharray='9 7' transform='rotate(-8 95 -264)'/>"
    g += f"<path d='M 14,-560 L 74,-540 L 14,-518 Z' fill='{MINT}' {ST}/>"
    g += f"<path d='M -236,-120 H 214 Q 206,-30 130,0 H -110 Q -196,-24 -236,-120 Z' fill='{HULL}' {ST}/><path d='M -214,-78 H 202' stroke='{WHITE}' stroke-width='14'/>"
    return g + "</g>"


def trestles(x, y, s=1.0):
    g = f"<g transform='translate({x} {y}) scale({s})'>"
    for cx in (-90, 110):
        g += f"<path d='M {cx - 60},-92 H {cx + 60} M {cx - 34},-92 L {cx - 56},0 M {cx + 34},-92 L {cx + 56},0 M {cx - 46},-40 H {cx + 46}' stroke='{INK}' stroke-width='24' stroke-linecap='round'/>"
        g += f"<path d='M {cx - 60},-92 H {cx + 60} M {cx - 34},-92 L {cx - 56},0 M {cx + 34},-92 L {cx + 56},0 M {cx - 46},-40 H {cx + 46}' stroke='{WOOD}' stroke-width='14' stroke-linecap='round'/>"
    return g + "</g>"


def dog(x, y, s=1.0, fill="#C98B52", flip=False):
    g = f"<g transform='translate({x} {y}) scale({-s if flip else s} {s})'>"
    g += f"<path d='M 58,-66 Q 96,-84 90,-116' fill='none' stroke='{INK}' stroke-width='18' stroke-linecap='round'/><path d='M 58,-66 Q 96,-84 90,-116' fill='none' stroke='{fill}' stroke-width='9' stroke-linecap='round'/>"
    g += f"<path d='M -46,-88 H 44 Q 68,-86 68,-58 V 0 H 44 V -34 H -22 V 0 H -46 Z' fill='{fill}' {ST}/>"
    g += f"<path d='M -40,-150 Q -8,-146 -10,-108 Q -12,-78 -44,-78 H -86 Q -104,-82 -100,-104 L -72,-112 Q -70,-146 -40,-150 Z' fill='{fill}' {ST}/>"
    g += f"<path d='M -32,-150 Q 4,-146 0,-100 Q -22,-98 -30,-124 Z' fill='#7A4A26' {ST}/><circle cx='-58' cy='-120' r='6' fill='{INK}'/><circle cx='-99' cy='-101' r='8' fill='{INK}'/>"
    return g + f"<path d='M -46,-78 H -12' stroke='{MINT}' stroke-width='11'/></g>"


def note(cx, cy, txt, rot=0, w=300):
    return (f"<g transform='translate({cx} {cy}) rotate({rot})'><rect x='{-w / 2}' y='-42' width='{w}' height='84' rx='14' fill='{WHITE}' {ST}/>"
            f"<rect x='{w / 2 - 62}' y='-20' width='40' height='40' rx='8' fill='none' stroke='{INK}' stroke-width='5'/>"
            + label(-26, 14, txt, INK, 38) + "</g>")


def sea(y, h, waves=True):
    g = f"<rect x='-10' y='{y}' width='1100' height='{h}' fill='{SEA}' stroke='{INK}' stroke-width='5'/>"
    if waves:
        for j, yy in enumerate(range(y + 46, y + h - 10, 78)):
            for xx in range(-60 + (j % 2) * 130, 1100, 260):
                g += f"<path d='M {xx},{yy} q 22,-20 44,0 q 22,20 44,0' fill='none' stroke='{SEA_L}' stroke-width='7' stroke-linecap='round'/>"
    return g


def beach(y):
    return f"<path d='M -10,{y + 12} Q 270,{y - 16} 540,{y + 6} T 1090,{y - 4} V 1360 H -10 Z' fill='{SAND}' {ST}/>" + "".join(
        f"<circle cx='{(k * 173) % 1080}' cy='{y + 34 + (k * 47) % 120}' r='4' fill='{SAND_D}'/>" for k in range(26))


def pier(x0, x1, y, down=1212):
    g = "".join(f"<rect x='{x}' y='{y}' width='24' height='{down - y}' fill='{WOOD}' {ST}/>" for x in range(x0 + 40, x1 - 20, 130))
    g += "".join(f"<path d='M {x - 14},{down} q 13,-12 26,0 q 13,12 26,0' fill='none' stroke='{SEA_L}' stroke-width='7' stroke-linecap='round'/>" for x in range(x0 + 40, x1 - 20, 130))
    return g + f"<rect x='{x0}' y='{y}' width='{x1 - x0}' height='34' rx='8' fill='#C98B52' {ST}/>"


def sun(x, y, r=120):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#FFF0C9' opacity='.75'/>"


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = sun(210, 830, 130) + sea(860, 260) + beach(1010) + trestles(420, 1140) + boat(420, 1062, 1.0)
        g += spark(205, 640, 1.1) + spark(660, 720, 1.3) + spark(300, 1010, .8)
        g += person(850, 1160, 290, MINT_L)
        g += f"<path d='M 780,1066 L 654,1000' stroke='{INK}' stroke-width='26' stroke-linecap='round'/><path d='M 780,1066 L 654,1000' stroke='{MINT_L}' stroke-width='17' stroke-linecap='round'/><rect x='614' y='962' width='54' height='56' rx='12' fill='{WHITE}' {ST} transform='rotate(28 641 990)'/>"
        return g
    if k == "fixes":
        g = sea(880, 240) + beach(1010) + trestles(265, 1140, .86) + boat(265, 1073, .86)
        for i, (t, r) in enumerate((("לוגו חדש", 2), ("תמונות יפות יותר", -2), ("ביו מדויק יותר", 1.5), ("ועוד סרטון פתיחה", -1.5))):
            g += note(765, 585 + i * 118, t, r, 450)
        return g + spark(80, 700, 1.0) + spark(450, 660, .9)
    if k == "unknown":
        g = sun(850, 800, 110) + sea(850, 520)
        g += f"<path d='M -10,1110 Q 90,1000 330,1030 Q 430,1050 470,1190 V 1360 H -10 Z' fill='{SAND}' {ST}/>" + trestles(190, 1140, .5) + boat(190, 1100, .5)
        g += pier(560, 1100, 1120)
        for x, h in ((640, 235), (975, 265)):
            g += person(x, 1120, h, GREY) + qbubble(x, 1120 - h - 62, 44)
        return g + dog(808, 1120, .8, GREY)
    if k == "simple":
        g = sun(180, 800, 120) + sea(850, 520) + boat(740, 1110, .98, patch=True, rot=-2)
        g += f"<path d='M 470,1112 q 45,-34 90,0 t 90,0 t 90,0 t 90,0 t 90,0 t 90,0 V 1180 H 470 Z' fill='{SEA}'/><path d='M 470,1112 q 45,-34 90,0 t 90,0 t 90,0 t 90,0 t 90,0 t 90,0' fill='none' stroke='{WHITE}' stroke-width='6' stroke-linecap='round'/>"
        g += pier(-20, 440, 1120)
        g += person(75, 1120, 225, MINT) + person(355, 1120, 235, MINT_L) + dog(210, 1120, .68, flip=True) + heart(212, 945, 1.7, MINT, INK)
        return g
    if k == "route":
        g = sea(400, 960, waves=False)
        for x, yy in ((40, 450), (250, 480), (30, 900), (230, 1230), (480, 1260), (700, 1225), (60, 1160)):
            g += f"<path d='M {x},{yy} q 22,-20 44,0 q 22,20 44,0' fill='none' stroke='{SEA_L}' stroke-width='7' stroke-linecap='round'/>"
        pts = [(900, 500 + i * 152) if i % 2 == 0 else (820, 500 + i * 152) for i in range(5)]
        g += "<path d='M " + " L ".join(f"{x},{y + 30}" for x, y in pts) + f"' fill='none' stroke='{WHITE}' stroke-width='6' stroke-dasharray='4 16' stroke-linecap='round'/>"
        for i, (l, (x, y)) in enumerate(zip(sc["labels"], pts)):
            last = i == 4
            d = " stroke-dasharray='11 8'" if last else ""
            f = WHITE if last else (MINT if i % 2 == 0 else MINT_L)
            g += f"<ellipse cx='{x}' cy='{y + 50}' rx='76' ry='15' fill='{SEA_L}'/><path d='M {x},{y - 78} V {y - 40}' stroke='{INK}' stroke-width='8'/><circle cx='{x}' cy='{y - 80}' r='9' fill='{HULL}' stroke='{INK}' stroke-width='4'/>"
            g += f"<path d='M {x - 36},{y - 44} H {x + 36} L {x + 62},{y + 48} H {x - 62} Z' fill='{f}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'{d}/>" + label(x, y + 26, str(i + 1), INK, 58)
            g += f"<text x='{x - 92}' y='{y + 24}' font-family='Heebo' font-weight='900' font-size='50' text-anchor='start' direction='rtl' fill='{WHITE}'>{l}</text>"
        return g + boat(150, 845, .5, patch=True)
    if k == "both":
        g = sun(880, 800, 120) + sea(850, 520) + boat(290, 1120, .9, patch=True, rot=-2)
        g += f"<path d='M 40,1122 q 45,-34 90,0 t 90,0 t 90,0 t 90,0 t 90,0' fill='none' stroke='{WHITE}' stroke-width='6' stroke-linecap='round'/>"
        g += pier(560, 1100, 1120)
        g += person(650, 1120, 230, MINT_L) + person(800, 1120, 280, MINT) + person(950, 1120, 230, MINT_L) + heart(800, 795, 1.8, MINT, INK)
        return g
    if k == "end":
        return sun(860, 1010, 100) + sea(1080, 280) + boat(255, 1225, .68, patch=True, rot=-2)
    return ""


def ad_sailboat(spec):
    slides = spec["slides"]; n = len(slides); out = []
    tile = lambda h: f"<div style='background:{INK};border-radius:20px;padding:12px 20px;display:inline-flex'>{logo(h)}</div>"
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.sb mark{{color:{DARK_MINT};background:none}}</style><div class='sb' style='position:absolute;inset:0;overflow:hidden;"
                f"color:{INK};background:linear-gradient(180deg,{SKY} 0%,{SKY2} 66%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:100px 90px;display:flex;flex-direction:column;gap:34px'>
              <div>{tile(120)}</div>
              <h2 style='font-size:{s.get('size', 66)}px;line-height:1.2'>{s['head']}</h2>
              <p style='font-size:36px;color:{SUB};font-weight:700;line-height:1.4'>{s['body']}</p>
              <div><div style='display:inline-block;background:{MINT};color:{INK};border:4px solid {INK};font-weight:800;font-size:44px;padding:22px 44px;border-radius:999px'>{s['cta']}</div></div>
              <div><span style='display:inline-block;font-size:28px;font-weight:700;padding:8px 22px;border-radius:999px;border:2px solid {INK};background:{WHITE}'>{s['tag']}</span></div></div></div>""")
            continue
        dots = "".join(f"<i style='flex:1;height:6px;border-radius:3px;background:{DARK_MINT if k <= i else 'rgba(16,27,79,.2)'}'></i>" for k in range(n))
        st = (f"<div style='position:absolute;left:560px;bottom:{s.get('stamp_bottom', 800)}px;transform:rotate(-4deg);background:{MINT};color:{INK};"
              f"border:4px solid {INK};border-radius:10px;padding:8px 30px;font-size:42px;font-weight:900'>{s['stamp']}</div>" if s.get("stamp") else "")
        out.append(wrap + f"""<div style='position:absolute;top:56px;left:80px;right:80px;display:flex;gap:10px'>{dots}</div>
          <div style='position:absolute;top:96px;right:80px;left:80px;display:flex;flex-direction:column;gap:14px'>
            <div style='font-size:32px;font-weight:900;color:{SUB}'>{s['kicker']}</div>
            <h2 style='font-size:{s.get('size', 68)}px;line-height:1.14'>{s['head']}</h2>
            {f"<p style='font-size:36px;color:{SUB};line-height:1.4;font-weight:700'>{s['body']}</p>" if s.get('body') else ''}</div>{st}
          <div style='position:absolute;bottom:26px;right:80px;left:80px;display:flex;justify-content:space-between;align-items:center'>{tile(58)}
            <span style='font-size:26px;font-weight:700;background:{WHITE};border-radius:6px;padding:2px 12px'>{spec.get('note', 'המחשה')}</span></div></div>""")
    return out
