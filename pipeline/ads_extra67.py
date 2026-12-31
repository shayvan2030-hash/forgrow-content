"""Extra ad layouts, set 67 (added 2026-12-31).

ad_robot — carousel on a sky-cyan workshop wall with a navy-tiled floor: a tomato-red retro TOY ROBOT that prints posts
          (new illustration type). Business problem: the owner lets an AI tool write the posts without telling it who the
          customers are, so the text is generic and reaches people it is not relevant for. Fictional gardener ("המחשה").
          Route (discover -> follow -> keep seeing -> understand the offer -> maybe reach out or buy) is five gears.
          ForGrow only with the approved wording. No results, no dashboards, no chats, no real brands. Original logo on navy.
"""
import math

from render import logo
from ads_extra28 import label
from ads_extra31 import heart, MINT, MINT_L, INK, GREY
from ads_extra66 import at, bubble, folk, limb

WALL, WALL2, FLOOR, FLOOR_D = "#8ADCF5", "#D3F3FC", "#8799DB", "#6C80CB"
RED, RED_D, CREAM, YEL = "#F2604B", "#C9412F", "#FFF4DC", "#FFD25E"
GREEN, WHITE, SUB, LAV = "#6CBF6A", "#FFFFFF", "#26336F", "#C5CBEE"
ST = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round' stroke-linecap='round'"


def gear(x, y, r, fill, txt="", dash=False, a=0, size=52):
    pts = []
    n = 10
    for i in range(n):
        for da, k in ((-.30, .82), (-.19, 1), (.19, 1), (.30, .82)):
            t = 2 * math.pi * (i + da) / n
            pts.append(f"{math.sin(t) * r * k:.1f},{-math.cos(t) * r * k:.1f}")
    d = " stroke-dasharray='12 9'" if dash else ""
    g = f"<g transform='translate({x} {y}) rotate({a})'><polygon points='{' '.join(pts)}' fill='{fill}' {ST}{d}/></g>"
    if txt:
        return g + f"<circle cx='{x}' cy='{y}' r='{r * .56:.1f}' fill='{WHITE}' {ST}/>" + label(x, round(y + size * .35), txt, INK, size)
    return g + f"<circle cx='{x}' cy='{y}' r='{r * .34:.1f}' fill='{WHITE}' {ST}/>"


def flower(x, y, s=1, c=YEL):
    p = "".join(f"<circle cx='{math.sin(k * 1.2566) * 17:.1f}' cy='{-math.cos(k * 1.2566) * 17:.1f}' r='13' fill='{c}' stroke='{INK}' stroke-width='4'/>" for k in range(5))
    return at(x, y, s, f"<path d='M 0,80 V 0' stroke='{INK}' stroke-width='7' stroke-linecap='round'/><path d='M 0,58 Q 34,54 38,28 Q 6,28 0,58 Z' fill='{GREEN}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>{p}<circle r='11' fill='{WHITE}' stroke='{INK}' stroke-width='4'/>")


def sheet(x, y, w, h, lines, size=36, a=0, fill=WHITE, pic=True):
    """A printed post, (x, y) = centre: small garden picture on top, text below."""
    g = f"<rect x='{-w / 2}' y='{-h / 2}' width='{w}' height='{h}' rx='12' fill='{fill}' {ST}/>"
    top = -h / 2
    if pic:
        ph = h * .46
        g += f"<rect x='{-w / 2 + 16}' y='{top + 16}' width='{w - 32}' height='{ph}' rx='8' fill='{MINT_L}' stroke='{INK}' stroke-width='4'/>"
        g += flower(0, top + ph * .42, ph / 150)
        top += ph + 16
    mid = (top + h / 2) / 2
    y0 = mid - (len(lines) - 1) * size * .62 + size * .35
    g += "".join(label(0, round(y0 + i * size * 1.24), t, INK, size) for i, t in enumerate(lines))
    return at(x, y, 1, g, a)


def robot(x, y, s=1, mood="ok", up=False, screen=""):
    """Tin toy robot; feet at (x, y), about 560 high."""
    g = ""
    # wind-up key
    g += f"<path d='M 118,-250 H 172' stroke='{INK}' stroke-width='16'/><path d='M 172,-250 C 190,-306 246,-296 232,-250 C 246,-204 190,-194 172,-250 Z' fill='{YEL}' {ST}/>" if not up else ""
    for d in (-1, 1):
        g += f"<rect x='{d * 56 - 24}' y='-112' width='48' height='72' fill='{LAV}' {ST}/><path d='M {d * 56 - 24},-88 h 48 M {d * 56 - 24},-66 h 48' stroke='{INK}' stroke-width='4'/>"
        g += f"<path d='M {d * 56 - 52},0 V -22 Q {d * 56 - 52},-46 {d * 56 - 26},-46 H {d * 56 + 26} Q {d * 56 + 52},-46 {d * 56 + 52},-22 V 0 Z' fill='{RED_D}' {ST}/>"
        g += limb(f"M {d * 118},-300 Q {d * 178},-330 {d * 184},-410" if up else f"M {d * 118},-300 Q {d * 176},-270 {d * 160},-196", LAV, 30)
        hx, hy, ha = (d * 184, -430, 0) if up else (d * 158, -176, 180)
        g += at(hx, hy, 1, f"<path d='M -30,-34 Q -36,14 0,16 Q 36,14 30,-34 L 12,-26 Q 14,-8 0,-8 Q -14,-8 -12,-26 Z' fill='{YEL}' {ST}/>", ha)
    g += f"<rect x='-122' y='-346' width='244' height='244' rx='30' fill='{RED}' {ST}/><path d='M -98,-314 Q -96,-324 -84,-324 H -40' fill='none' stroke='{WHITE}' stroke-width='9' opacity='.6' stroke-linecap='round'/>"
    g += f"<rect x='-86' y='-296' width='172' height='116' rx='16' fill='{CREAM}' {ST}/>"
    if screen == "heart":
        g += heart(0, -230, 2.3, MINT, INK)
    elif screen:
        g += label(0, -210, screen, INK, 84)
    else:
        g += f"<path d='M -58,-262 H 58 M -58,-238 H 58 M -58,-214 H 10' stroke='{INK}' stroke-width='8' opacity='.35'/>"
    g += "".join(f"<circle cx='{k}' cy='-142' r='14' fill='{c}' {ST}/>" for k, c in ((-58, MINT), (0, YEL), (58, WHITE)))
    g += f"<rect x='-30' y='-374' width='60' height='32' fill='{LAV}' {ST}/>"
    g += f"<path d='M 0,-540 V -582' stroke='{INK}' stroke-width='9'/><circle cy='-594' r='18' fill='{MINT}' {ST}/>"
    for d in (-1, 1):
        g += f"<rect x='{d * 122 - 16}' y='-486' width='32' height='62' rx='10' fill='{YEL}' {ST}/>"
    g += f"<rect x='-112' y='-542' width='224' height='172' rx='36' fill='{RED}' {ST}/><rect x='-88' y='-516' width='176' height='120' rx='24' fill='{CREAM}' {ST}/>"
    for d in (-1, 1):
        g += f"<circle cx='{d * 42}' cy='-466' r='25' fill='{WHITE}' {ST}/><circle cx='{d * 42 + (0 if mood == 'ok' else 7)}' cy='{-464 if mood == 'ok' else -474}' r='12' fill='{INK}'/>"
    m = {"ok": "M -30,-424 q 30,22 60,0", "hm": "M -26,-418 h 52"}[mood]
    return at(x, y, s, g + f"<path d='{m}' fill='none' stroke='{INK}' stroke-width='8' stroke-linecap='round'/>")


def room(y=1120):
    g = f"<rect x='-10' y='{y}' width='1100' height='{1360 - y}' fill='{FLOOR}' {ST}/>"
    g += "".join(f"<path d='M {540 + k * 130},{y + 3} L {540 + k * 250},1355' stroke='{FLOOR_D}' stroke-width='5'/>" for k in range(-5, 6))
    return g + f"<path d='M 0,{y + 74} H 1080' stroke='{FLOOR_D}' stroke-width='5'/>"


def yard(x, by, s=1):
    """Small house with a garden: the people the gardener is relevant for."""
    g = f"<rect x='-80' y='-150' width='160' height='150' fill='{WHITE}' {ST}/><path d='M -104,-146 L 0,-236 L 104,-146 Z' fill='{RED}' {ST}/><rect x='-54' y='-112' width='44' height='44' fill='{YEL}' {ST}/><rect x='14' y='-94' width='44' height='94' fill='{LAV}' {ST}/>"
    return at(x, by, s, g) + flower(x - 122 * s, by - 80 * s, s) + flower(x + 122 * s, by - 80 * s, s, WHITE)


def scene(sc):
    k = sc["kind"]
    if k == "intro":
        g = room() + gear(985, 560, 62, LAV, a=8) + gear(905, 640, 44, WHITE)
        g += robot(735, 1200, 1.12, "hm", screen="?")
        return g + sheet(265, 800, 370, 440, sc["post"], 46, -5) + flower(120, 1110, 1.1) + flower(410, 1110, 1.1, WHITE)
    if k == "same":
        g = room()
        g += f"<rect x='-20' y='1010' width='1120' height='70' rx='35' fill='{INK}'/>" + "".join(f"<circle cx='{70 + i * 134}' cy='1045' r='21' fill='{LAV}'/>" for i in range(8))
        g += "".join(f"<path d='M {x},1082 V 1190' stroke='{INK}' stroke-width='22'/>" for x in (170, 910))
        for x, t in zip((880, 540, 200), sc["who"]):
            g += sheet(x, 830, 292, 350, sc["post"], 38)
            g += f"<rect x='{x - 130}' y='530' width='260' height='74' rx='37' fill='{YEL}' {ST}/>" + label(x, 580, t, INK, 38)
            g += f"<path d='M {x},606 V 646' stroke='{INK}' stroke-width='5' stroke-dasharray='8 8'/>"
        return g
    if k == "miss":
        g = room()
        for x, t in zip((880, 540, 200), sc["who"]):
            g += folk(x, 1200, 340, GREY, "sad") + bubble(x, 690, 300, 160, t, 40, (x, 835))
        return g
    if k == "brief":
        g = room(1160)
        for i, (a, b) in enumerate(sc["rows"]):
            y = 520 + i * 148
            g += f"<rect x='80' y='{y - 60}' width='920' height='124' rx='24' fill='{WHITE}' {ST}/>" + gear(925, y + 2, 50, MINT, str(i + 1), size=40)
            g += f"<text x='848' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='46' direction='rtl' text-anchor='start' fill='{INK}'>{a}</text>"
            g += f"<text x='570' y='{y + 17}' font-family='Heebo' font-weight='700' font-size='38' direction='rtl' text-anchor='start' fill='{SUB}'>{b}</text>"
        return g + robot(540, 1290, .62, "ok", up=True, screen="heart")
    if k == "reach":
        g = room() + yard(172, 1130, .96) + yard(908, 1130, .96)
        g += robot(540, 1120, .84, "ok", up=True, screen="heart")
        for x, h in ((352, 300), (728, 300)):
            g += folk(x, 1212, h)
        return g
    if k == "route":
        P = [(890, 480), (800, 622), (890, 764), (800, 906), (890, 1048)]
        g = room(1160)
        for i, ((x, y), l) in enumerate(zip(P, sc["labels"])):
            g += gear(x, y, 86, [MINT, YEL, MINT, YEL, WHITE][i], str(i + 1), i == 4, a=0 if i % 2 == 0 else 18)
            g += f"<text x='{x - 112}' y='{y + 18}' font-family='Heebo' font-weight='900' font-size='52' text-anchor='start' direction='rtl' fill='{INK}'>{l}</text>"
        return g + robot(130, 1222, .42, "ok", screen="heart")
    if k == "both":
        g = room() + robot(540, 1200, 1.0, "ok", up=True, screen="heart")
        for x, h, f in ((110, 280, MINT_L), (270, 320, MINT), (810, 320, MINT), (970, 280, MINT_L)):
            g += folk(x, 1212, h, f)
        return g + heart(190, 800, 2.4, MINT, INK) + heart(890, 800, 2.4, MINT, INK)
    if k == "end":
        return room(1190) + robot(235, 1310, .72, "ok", up=True, screen="heart") + flower(620, 1200, 1.2) + flower(740, 1200, 1.2, WHITE) + flower(860, 1200, 1.2) + flower(980, 1200, 1.2, WHITE)
    return ""


def ad_robot(spec):
    slides = spec["slides"]; n = len(slides); out = []
    for i, s in enumerate(slides):
        end = s.get("layout") == "end"
        sc = {"kind": "end"} if end else s["scene"]
        wrap = (f"<style>.rb mark{{color:{INK};background:{MINT};border-radius:14px;padding:0 16px;-webkit-box-decoration-break:clone;box-decoration-break:clone}}</style>"
                f"<div class='rb' style='position:absolute;inset:0;overflow:hidden;color:{INK};background:linear-gradient(180deg,{WALL} 0%,{WALL} 32%,{WALL2} 84%)'>"
                f"<svg width='1080' height='1350' viewBox='0 0 1080 1350' style='position:absolute;inset:0'>{scene(sc)}</svg>")
        if end:
            out.append(wrap + f"""<div style='position:absolute;inset:0;padding:80px;display:flex;flex-direction:column;gap:32px'>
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
